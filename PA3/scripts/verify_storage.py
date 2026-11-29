# AI Contribution Weight: 100% AI Generated / 0% Human Refactored; review pending.
"""Verify only our fictional PA3 fixtures, suppressing secrets and ciphertext."""
import json
from pathlib import Path
import subprocess
import sys
from uuid import UUID

import httpx

sys.path.insert(0, str(Path(__file__).resolve().parent))
from init_local import issue

root = Path(__file__).resolve().parents[1]


def peer_sql(sql):
    return subprocess.check_output(["docker", "compose", "--env-file", "../.secrets/runtime.env", "exec", "-T", "db", "psql", "-U", "postgres", "-d", "pa3", "-tA", "-c", sql], cwd=root / "peer-remediation", text=True).strip()


def own_python(code):
    return subprocess.check_output(["docker", "compose", "--env-file", ".secrets/runtime.env", "exec", "-T", "api", "python", "-c", code], cwd=root, text=True).strip()


result = {}
ticket = str(UUID(json.loads((root / "evidence/peer-ticket-fixture.json").read_text())["ticket_id"]))
deleted, events = peer_sql(f'''SELECT "Deleted", (SELECT count(*) FROM ticket_events WHERE "TicketId"='{ticket}') FROM tickets WHERE "Id"='{ticket}';''').split("|")
assert deleted == "t" and int(events) >= 2
result["peer_soft_delete_retains_events"] = {"deleted": True, "event_count": int(events)}
asset = str(UUID(json.loads((root / "evidence/peer-license-fixture.json").read_text())["asset_id"]))
row = json.loads(peer_sql(f'''SELECT row_to_json(k) FROM (SELECT "Id", "EncryptedKey", "KeyFingerprint" FROM license_keys WHERE "AssetId"='{asset}' ORDER BY "Id" LIMIT 1) k;'''))
assert row["EncryptedKey"].startswith("v1:") and "PA3-CONFIDENTIAL" not in row["EncryptedKey"]
assert len(row["KeyFingerprint"]) == 64
result["peer_license_encrypted_at_rest"] = True
# Alter only the fixture's authentication tag; restore even if the assertion fails.
import base64
envelope = bytearray(base64.b64decode(row["EncryptedKey"][3:]))
envelope[-1] ^= 1
changed = "v1:" + base64.b64encode(envelope).decode()
try:
    peer_sql(f'''UPDATE license_keys SET "EncryptedKey"='{changed}' WHERE "Id"='{row['Id']}';''')
    response = httpx.get("http://127.0.0.1:8004/api/v1/assets/allocations", params={"courseId": "10000000-0000-4000-8000-000000000001"}, headers={"Authorization": "Bearer " + issue("40000000-0000-4000-8000-000000000001")})
    assert response.status_code == 500
    assert "PA3-CONFIDENTIAL" not in response.text
    result["peer_ciphertext_tamper_rejected"] = True
finally:
    peer_sql(f'''UPDATE license_keys SET "EncryptedKey"='{row['EncryptedKey']}' WHERE "Id"='{row['Id']}';''')
result["peer_app_role_non_superuser"] = peer_sql("SELECT NOT rolsuper AND NOT rolcreatedb AND NOT rolcreaterole FROM pg_roles WHERE rolname='indexer';") == "t"
assert result["peer_app_role_non_superuser"]

with httpx.Client(base_url="http://127.0.0.1:8003", timeout=30, headers={"Authorization": "Bearer " + issue("alice")}, follow_redirects=True) as client:
    response = client.post("/api/v1/projects", json={"title": "Storage verification fixture", "members": [{"id": "alice", "role": "student"}], "units": [{"type": "course", "id": "CS763"}]})
    assert response.status_code == 201
    project = "/api/v1/projects/" + response.json()["id"]
    try:
        created = client.post(project + "/artifacts/manuscripts/", json={"title": "Secret fixture metadata"}).json()
        aid = str(UUID(created["id"]))
        file_path = project + "/artifacts/manuscripts/" + aid + "/file"
        assert client.post(file_path, files={"file": ("paper.pdf", b"Secret fixture manuscript")}).status_code == 200
        code = f'''import os,json
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from app.models import Artifact
with Session(create_engine(os.environ['DATABASE_URL'])) as s:
 a=s.get(Artifact, '{aid}')
 p=Path(os.environ['STORAGE_DIR'])/a.blob_id
 data=p.read_bytes()
 assert b'Secret fixture metadata' not in a.encrypted_data
 assert b'Secret fixture manuscript' not in data
 p.with_suffix('.verification-backup').write_bytes(data)
 p.write_bytes(data[:-1]+bytes([data[-1]^1]))
 print(json.dumps({{'encrypted_metadata':True,'encrypted_file':True,'db_user':str(s.connection().exec_driver_sql('SELECT current_user').scalar())}}))
'''
        result["own_storage"] = json.loads(own_python(code))
        response = client.get(file_path)
        assert response.status_code == 500 and b"Secret fixture" not in response.content
        result["own_ciphertext_tamper_rejected"] = True
        own_python(f'''import os
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from app.models import Artifact
with Session(create_engine(os.environ['DATABASE_URL'])) as s:
 a=s.get(Artifact,'{aid}')
 p=Path(os.environ['STORAGE_DIR'])/a.blob_id
 backup=p.with_suffix('.verification-backup')
 p.write_bytes(backup.read_bytes()); backup.unlink()
''')
        assert client.get(file_path).content == b"Secret fixture manuscript"
    finally:
        assert client.delete(project).status_code == 204
(root / "evidence/storage-verification.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
