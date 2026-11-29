# AI Contribution Weight: 100% AI Generated / 0% Human Refactored; review pending.
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
import base64
import io
import json
import logging
import hmac
import hashlib
import time
import zipfile

from cryptography.hazmat.primitives import serialization
from fastapi.testclient import TestClient
import jwt
import pytest
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.main import create_app
from app.models import Artifact


@pytest.mark.parametrize("key_id", ["rsa", "ec"])
def test_asymmetric_algorithms(client, token, key_id):
    assert client.get("/api/v1/projects", headers={"Authorization": "Bearer " + token(key_id=key_id)}).status_code == 200


@pytest.mark.parametrize("claims", [
    {"exp": 1}, {"nbf": 4102444800}, {"iat": 4102444800}, {"iss": "attacker"},
    {"aud": "other-api"}, {"sub": ""}, {"roles": "admin"}, {"exp": "9999999999"}, {"sub": "alice\nadmin"},
])
def test_invalid_claims(client, token, claims):
    assert client.get("/api/v1/projects", headers={"Authorization": "Bearer " + token(claims=claims)}).status_code == 401


@pytest.mark.parametrize("claim", ["exp", "iss", "aud", "sub"])
def test_required_claims(client, token, signing_keys, claim):
    claims = jwt.decode(token(), options={"verify_signature": False})
    del claims[claim]
    signed = jwt.encode(claims, signing_keys["rsa"][1], algorithm="RS256", headers={"kid": "rsa"})
    assert client.get("/api/v1/projects", headers={"Authorization": "Bearer " + signed}).status_code == 401


@pytest.mark.parametrize("headers", [{"kid": "unknown"}, {"jku": "http://attacker/keys"},
    {"jwk": {"kty": "RSA"}}, {"x5u": "http://attacker/cert"}, {"crit": ["custom"]}])
def test_key_injection_headers(client, token, headers):
    assert client.get("/api/v1/projects", headers={"Authorization": "Bearer " + token(headers=headers)}).status_code == 401


def test_malformed_none_hmac_ps256_tampered(client, token, signing_keys):
    claims = jwt.decode(token(), options={"verify_signature": False})
    rsa_key = signing_keys["rsa"][1]
    public = rsa_key.public_key().public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)
    encode = lambda data: base64.urlsafe_b64encode(data).rstrip(b"=").decode()
    signing_input = encode(b'{"alg":"HS256","kid":"rsa"}') + "." + encode(json.dumps(claims).encode())
    confused = signing_input + "." + encode(hmac.new(public, signing_input.encode(), hashlib.sha256).digest())
    bad_tokens = ["malformed", "a" * 9000, jwt.encode(claims, key=None, algorithm="none", headers={"kid": "rsa"}),
                  confused,
                  jwt.encode(claims, rsa_key, algorithm="PS256", headers={"kid": "rsa"})]
    original = token()
    head, body, sig = original.split(".")
    replacement = base64.urlsafe_b64encode(json.dumps({**claims, "sub": "mallory"}).encode()).rstrip(b"=").decode()
    bad_tokens += [f"{head}.{replacement}.{sig}", original[:-10] + "AAAAAAAAAA"]
    for bad in bad_tokens:
        assert client.get("/api/v1/projects", headers={"Authorization": "Bearer " + bad}).status_code == 401


def test_audience_array(client, token):
    assert client.get("/api/v1/projects", headers={"Authorization": "Bearer " + token(claims={"aud": ["other", "cs763-api"]})}).status_code == 200


def test_missing_auth_and_spoofed_header(client, payload):
    client.headers.pop("Authorization")
    assert client.post("/api/v1/projects", json=payload, headers={"X-User-Id": "alice"}).status_code == 401
    assert client.get("/healthz").status_code == 200


def test_cross_user_every_nested_route(client, project, manuscript, token):
    pid = project["id"]
    bob = {"Authorization": "Bearer " + token("bob")}
    assert client.get("/api/v1/projects", headers=bob).json() == []
    routes = [f"/api/v1/projects/{pid}", f"/api/v1/projects/{pid}/artifacts", manuscript,
              manuscript + "/file", f"/api/v1/projects/{pid}/artifacts/manuscripts/download"]
    for path in routes:
        assert client.get(path, headers=bob).status_code == 404
    assert client.put(manuscript, json={"title": "stolen"}, headers=bob).status_code == 404
    assert client.delete(manuscript, headers=bob).status_code == 404
    assert client.post(manuscript + "/file", files={"file": ("x.pdf", b"x")}, headers=bob).status_code == 404
    assert client.delete(manuscript + "/file", headers=bob).status_code == 404
    assert client.delete(f"/api/v1/projects/{pid}", headers=bob).status_code == 404


def test_membership_escalation(client, project, payload, token):
    path = f"/api/v1/projects/{project['id']}"
    malicious = {**payload, "members": [{"id": "alice", "role": "faculty"}]}
    assert client.put(path, json=malicious, headers={"If-Match": '"1"'}).status_code == 403
    changed = {**payload, "members": payload["members"] + [{"id": "bob", "role": "student"}]}
    assert client.put(path, json=changed, headers={"If-Match": '"1"'}).status_code == 200
    assert client.put(path, json=payload, headers={"Authorization": "Bearer " + token("bob"), "If-Match": '"2"'}).status_code == 403
    assert client.delete(path, headers={"Authorization": "Bearer " + token("bob")}).status_code == 403


def test_revision_required_and_concurrent(client, project, payload):
    path = f"/api/v1/projects/{project['id']}"
    assert client.put(path, json=payload).status_code == 428
    def update(number):
        return client.put(path, json={**payload, "title": f"edit {number}"}, headers={"If-Match": '"1"'}).status_code
    with ThreadPoolExecutor(max_workers=2) as pool:
        statuses = list(pool.map(update, [1, 2]))
    assert statuses.count(200) == 1, statuses
    assert any(s in (409, 412) for s in statuses)
    assert client.get(path).json()["revision"] == 2


@pytest.mark.parametrize("kind,metadata", [("repositories", {"repo_url": "file:///etc/passwd"}),
    ("repositories", {"repo_url": "https://example.org", "total_commit_count": -1}),
    ("repositories", {"repo_url": "https://example.org", "latest_commit_timestamp": "2026-11-01T00:00:00"}),
    ("videos", {"video_url": "https://example.org", "duration": -1}),
    ("manuscripts", {"title": "paper", "year": 999}), ("manuscripts", {"title": "paper", "extra": True})])
def test_metadata_validation(client, project, kind, metadata):
    assert client.post(f"/api/v1/projects/{project['id']}/artifacts/{kind}/", json=metadata).status_code == 422


def test_encryption_roundtrip_and_tamper(client, app, manuscript, settings):
    data = b"%PDF-1.4 confidential manuscript"
    response = client.post(manuscript + "/file", files={"file": ("../../paper.pdf", data)})
    assert response.status_code == 200, response.text
    assert response.json()["file"]["filename"] == "paper.pdf"
    with Session(app.state.engine) as session:
        a = session.scalar(select(Artifact).where(Artifact.id == manuscript.split("/")[-1]))
        assert b"Private paper" not in a.encrypted_data
        stored = settings.storage_dir / a.blob_id
        assert data not in stored.read_bytes()
        envelope = stored.read_bytes()
    assert client.get(manuscript + "/file").content == data
    stored.write_bytes(envelope[:-1] + bytes([envelope[-1] ^ 1]))
    response = client.get(manuscript + "/file")
    assert response.status_code == 500
    assert data not in response.content


def test_object_bound_metadata_encryption(client, app, manuscript, project):
    root = f"/api/v1/projects/{project['id']}/artifacts/manuscripts/"
    second = client.post(root, json={"title": "Other paper"}).json()
    with Session(app.state.engine) as session:
        a = session.get(Artifact, manuscript.split("/")[-1])
        b = session.get(Artifact, second["id"])
        b.encrypted_data = a.encrypted_data
        session.commit()
    assert client.get(root + second["id"]).status_code == 500


def test_limits_and_replacement_cleanup(client, manuscript, settings):
    path = manuscript + "/file"
    assert client.post(path, files={"file": ("paper.pdf", b"a" * 1024)}).status_code == 200
    before = {p.name for p in settings.storage_dir.iterdir()}
    assert client.post(path, files={"file": ("paper.pdf", b"a" * 1025)}).status_code == 413
    assert {p.name for p in settings.storage_dir.iterdir()} == before
    assert client.get(path).content == b"a" * 1024
    assert client.post(path, files={"file": ("paper.pdf", b"new")}).status_code == 200
    assert len(list(settings.storage_dir.iterdir())) == 1
    assert before.isdisjoint({p.name for p in settings.storage_dir.iterdir()})
    assert client.post(path, content=b"x" * 4097, headers={"Content-Type": "application/octet-stream"}).status_code == 413


def test_quota_archive_and_cleanup(client, project, manuscript, settings):
    assert client.post(manuscript + "/file", files={"file": ("paper.pdf", b"a" * 1024)}).status_code == 200
    root = f"/api/v1/projects/{project['id']}/artifacts/manuscripts"
    second = client.post(root + "/", json={"title": "second"}).json()
    second_file = root + "/" + second["id"] + "/file"
    assert client.post(second_file, files={"file": ("paper.pdf", b"b" * 513)}).status_code == 413
    assert client.post(second_file, files={"file": ("paper.pdf", b"b" * 512)}).status_code == 200
    response = client.get(root + "/download")
    with zipfile.ZipFile(io.BytesIO(response.content)) as archive:
        assert len(archive.namelist()) == 2
        assert sum(len(archive.read(name)) for name in archive.namelist()) == 1536
    assert client.delete(f"/api/v1/projects/{project['id']}").status_code == 204
    assert list(settings.storage_dir.iterdir()) == []


def test_commit_failure_leaves_old_blob(client, app, manuscript, settings, monkeypatch):
    assert client.post(manuscript + "/file", files={"file": ("paper.pdf", b"old")}).status_code == 200
    old = {p.name for p in settings.storage_dir.iterdir()}
    def fail(_):
        raise RuntimeError("injected commit failure")
    with monkeypatch.context() as scoped:
        scoped.setattr(Session, "commit", fail)
        with pytest.raises(RuntimeError, match="injected"):
            client.post(manuscript + "/file", files={"file": ("paper.pdf", b"replacement")})
    assert {p.name for p in settings.storage_dir.iterdir()} == old
    assert client.get(manuscript + "/file").content == b"old"


def test_audit_excludes_secrets(client, token, caplog):
    with caplog.at_level(logging.INFO, logger="pa3.audit"):
        response = client.get("/api/v1/projects")
    assert response.status_code == 200
    assert '"actor": "alice"' in caplog.text
    assert "Bearer" not in caplog.text
    assert token() not in caplog.text


def test_fail_closed(settings):
    settings.encryption_key_path.write_bytes(b"short")
    with pytest.raises(ValueError, match="exactly 32"):
        with TestClient(create_app(settings)):
            pass
