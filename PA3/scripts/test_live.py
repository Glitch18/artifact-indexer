# AI Contribution Weight: 100% AI Generated / 0% Human Refactored; review pending.
"""Bounded tests against only our localhost containers. No tokens in reports."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import hashlib
import io
import json
import sys
import subprocess
import time
import zipfile

import httpx
import jwt
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from init_local import issue, directory

CHEN = "40000000-0000-4000-8000-000000000001"
OKAFOR = "40000000-0000-4000-8000-000000000002"
DIRECTOR = "40000000-0000-4000-8000-000000000005"
ADMIN = "40000000-0000-4000-8000-000000000006"
COURSE = "10000000-0000-4000-8000-000000000001"


def headers(subject, **kwargs):
    return {"Authorization": "Bearer " + issue(subject, **kwargs)}


@pytest.fixture(params=["own", "peer"])
def target(request):
    own = request.param == "own"
    with httpx.Client(base_url="http://127.0.0.1:8003" if own else "http://127.0.0.1:8004", timeout=30, follow_redirects=True) as client:
        yield client, "alice" if own else CHEN, "/api/v1/projects" if own else "/api/v1/assets/"


@pytest.mark.parametrize("key_id", ["rsa-local", "ec-local"])
def test_live_valid_asymmetric(target, key_id):
    client, subject, path = target
    assert client.get(path, headers=headers(subject, key_id=key_id)).status_code == 200


@pytest.mark.parametrize("case", ["missing", "spoofed_header", "expired", "future", "future_iat", "wrong_issuer", "wrong_audience", "unknown_kid", "jku", "none", "malformed", "missing_exp", "tampered"])
def test_live_invalid_identity(target, case):
    client, subject, path = target
    if case == "missing":
        auth = {}
    elif case == "spoofed_header":
        auth = {"X-User-Id": ADMIN}
    elif case == "expired":
        auth = headers(subject, claims={"exp": 1})
    elif case == "future":
        auth = headers(subject, claims={"nbf": 4102444800})
    elif case == "future_iat":
        auth = headers(subject, claims={"iat": 4102444800})
    elif case == "wrong_issuer":
        auth = headers(subject, claims={"iss": "attacker"})
    elif case == "wrong_audience":
        auth = headers(subject, claims={"aud": "another-api"})
    elif case == "unknown_kid":
        auth = headers(subject, headers={"kid": "unknown"})
    elif case == "jku":
        auth = headers(subject, headers={"jku": "http://127.0.0.1:1/attacker-keys"})
    elif case == "none":
        auth = {"Authorization": "Bearer " + jwt.encode({"sub": subject, "iss": "http://localhost:9000", "aud": "cs763-api", "exp": int(time.time()) + 600}, None, algorithm="none", headers={"kid": "rsa-local"})}
    elif case == "missing_exp":
        claims = {"sub": subject, "iss": "http://localhost:9000", "aud": "cs763-api"}
        auth = {"Authorization": "Bearer " + jwt.encode(claims, (directory / "rsa-local.pem").read_bytes(), algorithm="RS256", headers={"kid": "rsa-local"})}
    elif case == "tampered":
        encoded = issue(subject)
        auth = {"Authorization": "Bearer " + encoded[:-12] + "AAAAAAAAAAAA"}
    else:
        auth = {"Authorization": "Bearer malformed"}
    response = client.get(path, headers=auth)
    assert response.status_code == 401, (case, response.status_code)


def test_live_audience_array(target):
    client, subject, path = target
    assert client.get(path, headers=headers(subject, claims={"aud": ["another-api", "cs763-api"]})).status_code == 200


def test_live_own_lifecycle_resources_and_concurrency():
    with httpx.Client(base_url="http://127.0.0.1:8003", timeout=30, headers=headers("alice"), follow_redirects=True) as c:
        payload = {"title": "PA3 live validation", "members": [{"id": "alice", "role": "student"}], "units": [{"type": "course", "id": "CS763"}]}
        response = c.post("/api/v1/projects", json=payload)
        assert response.status_code == 201, response.text
        path = "/api/v1/projects/" + response.json()["id"]
        try:
            assert c.get(path, headers=headers("bob")).status_code == 404
            def update(i):
                return c.put(path, json={**payload, "title": f"Live edit {i}"}, headers={"If-Match": '"1"'}).status_code
            with ThreadPoolExecutor(2) as pool:
                statuses = list(pool.map(update, [1, 2]))
            assert sorted(statuses) == [200, 412], statuses
            root = path + "/artifacts/manuscripts"
            a = c.post(root + "/", json={"title": "Live private manuscript"}).json()
            file_path = root + "/" + a["id"] + "/file"
            content = b"%PDF-1.4 " + b"x" * (4 * 1024 * 1024 - 9)
            upload = c.post(file_path, files={"file": ("paper.pdf", content)})
            assert upload.status_code == 200, upload.text
            assert upload.json()["file"]["sha256"] == hashlib.sha256(content).hexdigest()
            assert c.get(file_path).content == content
            assert c.get(file_path, headers=headers("bob")).status_code == 404
            assert c.post(file_path, files={"file": ("paper.pdf", content + b"x")}).status_code == 413
            archive = c.get(root + "/download")
            with zipfile.ZipFile(io.BytesIO(archive.content)) as z:
                assert z.read(a["id"] + "/paper.pdf") == content
            assert c.get(root + "/download", headers=headers("bob")).status_code == 404
        finally:
            assert c.delete(path).status_code == 204


@pytest.fixture
def peer_client():
    with httpx.Client(base_url="http://127.0.0.1:8004", timeout=30, follow_redirects=True) as client:
        yield client


def asset_body(kind="physical"):
    body = {"name": "PA3 security test kit", "type": kind, "category": "PA3 validation", "departmentProgram": "Computer Science"}
    if kind == "license":
        body["licenseKeys"] = ["PA3-CONFIDENTIAL-LICENSE-A", "PA3-CONFIDENTIAL-LICENSE-B"]
    else:
        body.update(units=3, defaultLoanDays=14)
    return body


def test_peer_role_and_object_policy(peer_client):
    c = peer_client
    assert c.post("/api/v1/assets/", json=asset_body(), headers=headers(CHEN)).status_code == 403
    # Even a signed role claim does not override authoritative local user roles.
    assert c.post("/api/v1/assets/", json=asset_body(), headers=headers(CHEN, claims={"roles": ["admin"]})).status_code == 403
    response = c.post("/api/v1/assets/", json=asset_body(), headers=headers(ADMIN))
    assert response.status_code == 201, response.text
    aid = response.json()["id"]
    ticket_response = c.post("/api/v1/assets/tickets/", json={"courseId": COURSE, "notes": "PA3 confidential requester notes", "items": [{"assetId": aid, "quantity": 1}]}, headers=headers(CHEN))
    assert ticket_response.status_code == 201, ticket_response.text
    tid = ticket_response.json()["id"]
    (Path(__file__).resolve().parents[1] / "evidence/peer-ticket-fixture.json").write_text(json.dumps({"ticket_id": tid, "asset_id": aid}))
    path = "/api/v1/assets/tickets/" + tid
    assert c.get(path, headers=headers(OKAFOR)).status_code == 404
    listing = c.get("/api/v1/assets/tickets/", headers=headers(OKAFOR)).json()
    assert tid not in {t["id"] for t in listing["items"]}
    assert c.put(path, json={"status": "approved"}, headers=headers(CHEN)).status_code == 403
    assert c.delete(path, headers=headers(OKAFOR)).status_code == 403
    assert c.get("/api/v1/assets/allocations", params={"courseId": COURSE}, headers=headers(OKAFOR)).status_code == 403
    assert c.delete(path, headers=headers(CHEN)).status_code == 204
    assert c.get(path, headers=headers(CHEN)).status_code == 404
    assert c.delete("/api/v1/assets/" + aid, headers=headers(ADMIN)).status_code in (204, 409)


def test_peer_encrypted_license_lifecycle(peer_client):
    c = peer_client
    response = c.post("/api/v1/assets/", json=asset_body("license"), headers=headers(ADMIN))
    assert response.status_code == 201, response.text
    aid = response.json()["id"]
    response = c.post("/api/v1/assets/tickets/", json={"courseId": COURSE, "items": [{"assetId": aid, "quantity": 1}]}, headers=headers(CHEN))
    assert response.status_code == 201, response.text
    path = "/api/v1/assets/tickets/" + response.json()["id"]
    assert c.put(path, json={"status": "approved"}, headers=headers(DIRECTOR)).status_code == 200
    allocated = c.post(path + "/allocate", headers=headers(ADMIN))
    assert allocated.status_code == 200, allocated.text
    assert allocated.json()["allocations"][0]["licenseKeys"][0].startswith("PA3-CONFIDENTIAL-LICENSE-")
    active = c.get("/api/v1/assets/allocations", params={"courseId": COURSE}, headers=headers(CHEN))
    assert active.status_code == 200
    assert any(row["assetId"] == aid for row in active.json()["allocations"])
    assert c.get(path, headers=headers(OKAFOR)).status_code == 404
    (Path(__file__).resolve().parents[1] / "evidence/peer-license-fixture.json").write_text(json.dumps({"asset_id": aid}))


def test_peer_input_and_body_limits(peer_client):
    c = peer_client
    assert c.post("/api/v1/assets/", json={**asset_body(), "units": -1}, headers=headers(ADMIN)).status_code == 400
    assert c.post("/api/v1/assets/", content=b"x" * (1024 * 1024 + 1), headers={**headers(ADMIN), "Content-Type": "application/json"}).status_code == 413


def test_peer_physical_return_and_log_redaction(peer_client):
    c = peer_client
    response = c.post("/api/v1/assets/", json=asset_body(), headers=headers(ADMIN))
    assert response.status_code == 201
    aid = response.json()["id"]
    response = c.post("/api/v1/assets/tickets/", json={"courseId": COURSE, "items": [{"assetId": aid, "quantity": 1}]}, headers=headers(CHEN))
    assert response.status_code == 201
    ticket = "/api/v1/assets/tickets/" + response.json()["id"]
    assert c.put(ticket, json={"status": "approved"}, headers=headers(DIRECTOR)).status_code == 200
    allocated = c.post(ticket + "/allocate", headers=headers(ADMIN))
    assert allocated.status_code == 200
    device_token = allocated.json()["allocations"][0]["devices"][0]["token"]
    assert c.post(f"/api/v1/assets/{aid}/return", json={"token": device_token}, headers=headers(CHEN)).status_code == 403
    assert c.post(f"/api/v1/assets/{aid}/return", json={"token": device_token}, headers=headers(ADMIN)).status_code == 200
    assert c.post(f"/api/v1/assets/{aid}/return", json={"token": device_token}, headers=headers(ADMIN)).status_code == 409
    logs = subprocess.check_output(["docker", "compose", "--env-file", "../.secrets/runtime.env", "logs", "--no-color", "api"], cwd=Path(__file__).resolve().parents[1] / "peer-remediation", text=True)
    assert device_token not in logs


def test_peer_voucher_lifecycle(peer_client):
    c = peer_client
    body = {"name": "PA3 voucher", "type": "voucher", "category": "PA3 validation", "departmentProgram": "Computer Science", "balance": 100}
    response = c.post("/api/v1/assets/", json=body, headers=headers(ADMIN))
    assert response.status_code == 201
    aid = response.json()["id"]
    response = c.post("/api/v1/assets/tickets/", json={"courseId": COURSE, "items": [{"assetId": aid, "amount": 25}]}, headers=headers(CHEN))
    assert response.status_code == 201
    ticket = "/api/v1/assets/tickets/" + response.json()["id"]
    assert c.put(ticket, json={"status": "approved"}, headers=headers(DIRECTOR)).status_code == 200
    response = c.post(ticket + "/allocate", headers=headers(ADMIN))
    assert response.status_code == 200
    assert response.json()["allocations"][0]["amount"] == 25
    assert c.put(ticket, json={"status": "closed"}, headers=headers(ADMIN)).status_code == 200
