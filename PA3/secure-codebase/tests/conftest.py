# AI Contribution Weight: 100% AI Generated / 0% Human Refactored; review pending.
from dataclasses import replace
import json
import os
from pathlib import Path
import time

from cryptography.hazmat.primitives.asymmetric import rsa, ec
from fastapi.testclient import TestClient
import jwt
import pytest

from app.config import Settings
from app.main import create_app


@pytest.fixture(scope="session")
def signing_keys():
    return {"rsa": ("RS256", rsa.generate_private_key(public_exponent=65537, key_size=2048)),
            "ec": ("ES256", ec.generate_private_key(ec.SECP256R1()))}


@pytest.fixture
def token(signing_keys):
    def issue(subject="alice", roles=None, key_id="rsa", claims=None, headers=None):
        algorithm, key = signing_keys[key_id]
        timestamp = int(time.time())
        payload = {"iss": "http://localhost:9000", "aud": "cs763-api", "sub": subject,
                   "iat": timestamp, "nbf": timestamp, "exp": timestamp + 600, "roles": roles or ["user"]}
        payload.update(claims or {})
        return jwt.encode(payload, key, algorithm=algorithm, headers={"kid": key_id, **(headers or {})})
    return issue


@pytest.fixture
def settings(tmp_path, signing_keys):
    jwks = {"keys": []}
    for kid, (algorithm, key) in signing_keys.items():
        cls = jwt.algorithms.RSAAlgorithm if algorithm == "RS256" else jwt.algorithms.ECAlgorithm
        jwks["keys"].append({**json.loads(cls.to_jwk(key.public_key())), "kid": kid, "alg": algorithm, "use": "sig"})
    jwks_path = tmp_path / "jwks.json"
    jwks_path.write_text(json.dumps(jwks))
    encryption = tmp_path / "encryption.key"
    encryption.write_bytes(os.urandom(32))
    return Settings(os.getenv("PA3_TEST_DATABASE_URL", f"sqlite:///{tmp_path}/test.db"), tmp_path / "files", jwks_path, encryption,
                    max_file_bytes=1024, max_project_bytes=1536, max_archive_bytes=1536, max_body_bytes=4096, max_artifacts=4)


@pytest.fixture
def app(settings):
    return create_app(settings)


@pytest.fixture
def client(app, token):
    with TestClient(app) as c:
        c.headers["Authorization"] = "Bearer " + token()
        yield c
        # Every test uses an isolated database, or cleans only Alice's own fixtures.
        c.headers["Authorization"] = "Bearer " + token()
        for p in c.get("/api/v1/projects").json():
            c.delete(f"/api/v1/projects/{p['id']}")


@pytest.fixture
def payload():
    return {"title": "Research catalog", "description": "Robotics",
            "members": [{"id": "alice", "role": "student"}],
            "units": [{"type": "course", "id": "CS763"}]}


@pytest.fixture
def project(client, payload):
    response = client.post("/api/v1/projects", json=payload)
    assert response.status_code == 201, response.text
    return response.json()


@pytest.fixture
def manuscript(client, project):
    root = f"/api/v1/projects/{project['id']}/artifacts/manuscripts"
    response = client.post(root + "/", json={"title": "Private paper"})
    assert response.status_code == 201, response.text
    return root + "/" + response.json()["id"]
