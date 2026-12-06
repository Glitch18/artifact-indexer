# AI Contribution Weight: 100% AI Generated / 0% Human Refactored at creation.
# Human verification: inspect PA4/evidence/storage-verification.json and the
# corresponding SQLite/PostgreSQL rows. This checks selected fields, not all data.
"""Compare plaintext storage in the naive target with ciphertext in the secure target."""
from __future__ import annotations

import json
import subprocess
import time
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "evidence" / "storage-verification.json"
ISSUER = "http://127.0.0.1:9000"
NAIVE = "http://127.0.0.1:8012"
SECURE = "http://127.0.0.1:8013"
MARKER = "PA4-PLAINTEXT-MARKER-7f3c"
PAYLOAD = {
    "title": "PA4 storage fixture",
    "description": "Fictional local project",
    "members": [{"id": "alice", "role": "student"}],
    "units": [{"type": "course", "id": "CS763"}],
}


def wait_for(client: httpx.Client, url: str) -> None:
    for _ in range(90):
        try:
            if client.get(url).status_code == 200:
                return
        except httpx.HTTPError:
            pass
        time.sleep(1)
    raise SystemExit(f"Timed out waiting for {url}")


def token(client: httpx.Client) -> str:
    response = client.post(f"{ISSUER}/token", data={"sub": "alice", "roles": "user", "ttl": "3600"})
    response.raise_for_status()
    return response.json()["access_token"]


def compose_exec(service: str, *args: str) -> str:
    result = subprocess.run(
        ["docker", "compose", "--env-file", ".secrets/runtime.env", "exec", "-T", service, *args],
        cwd=ROOT,
        check=True,
        text=True,
        capture_output=True,
    )
    return result.stdout.strip()


def sql(service: str, database: str, user: str, statement: str) -> str:
    return compose_exec(service, "psql", "-U", user, "-d", database, "-Atc", statement)


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with httpx.Client(timeout=60, follow_redirects=True) as client:
        wait_for(client, f"{ISSUER}/health")
        wait_for(client, f"{NAIVE}/healthz")
        wait_for(client, f"{SECURE}/healthz")
        alice = token(client)

        naive_project = client.post(f"{NAIVE}/api/v1/projects", json=PAYLOAD).json()
        naive_artifact = client.post(
            f"{NAIVE}/api/v1/projects/{naive_project['id']}/artifacts/manuscripts/",
            json={"title": MARKER},
        ).json()
        naive_upload = client.post(
            f"{NAIVE}/api/v1/projects/{naive_project['id']}/artifacts/manuscripts/{naive_artifact['id']}/file",
            files={"file": ("marker.txt", MARKER.encode(), "text/plain")},
        )

        secure_project = client.post(
            f"{SECURE}/api/v1/projects", json=PAYLOAD, headers={"Authorization": f"Bearer {alice}"}
        ).json()
        secure_artifact = client.post(
            f"{SECURE}/api/v1/projects/{secure_project['id']}/artifacts/manuscripts/",
            json={"title": MARKER},
            headers={"Authorization": f"Bearer {alice}"},
        ).json()
        secure_upload = client.post(
            f"{SECURE}/api/v1/projects/{secure_project['id']}/artifacts/manuscripts/{secure_artifact['id']}/file",
            files={"file": ("marker.txt", MARKER.encode(), "text/plain")},
            headers={"Authorization": f"Bearer {alice}"},
        )

        try:
            naive_row = sql(
                "naive-db",
                "pa2",
                "indexer",
                f"SELECT data::text FROM artifacts WHERE id='{naive_artifact['id']}';",
            )
            secure_row = sql(
                "secure-db",
                "pa3",
                "postgres",
                f"SELECT encode(encrypted_data,'hex') FROM artifacts WHERE id='{secure_artifact['id']}';",
            )
            secure_blob = sql(
                "secure-db",
                "pa3",
                "postgres",
                f"SELECT blob_id FROM artifacts WHERE id='{secure_artifact['id']}';",
            )
            naive_file = compose_exec(
                "naive-api",
                "python",
                "-c",
                f"from pathlib import Path; print(Path('/data/manuscripts/{naive_artifact['id']}').read_bytes()[:64])",
            )
            secure_file = compose_exec(
                "secure-api",
                "python",
                "-c",
                f"from pathlib import Path; print(Path('/data/manuscripts/{secure_blob}').read_bytes()[:64].hex())",
            )

            report = {
                "naive": {
                    "project_id": naive_project["id"],
                    "artifact_id": naive_artifact["id"],
                    "upload_status": naive_upload.status_code,
                    "db_metadata_contains_marker": MARKER in naive_row,
                    "db_metadata_sample": naive_row[:300],
                    "file_read": naive_file,
                    "file_contains_marker": MARKER in naive_file,
                },
                "secure": {
                    "project_id": secure_project["id"],
                    "artifact_id": secure_artifact["id"],
                    "upload_status": secure_upload.status_code,
                    "db_ciphertext_hex_prefix": secure_row[:64],
                    "db_metadata_contains_marker": MARKER in secure_row,
                    "db_metadata_contains_marker_hex": MARKER.encode().hex() in secure_row,
                    "db_envelope_prefix": secure_row[:8],
                    "blob_id": secure_blob,
                    "file_read_hex": secure_file,
                    "file_contains_marker": MARKER.encode().hex() in secure_file,
                },
            }
            report["pass"] = (
                naive_upload.status_code == 200
                and secure_upload.status_code == 200
                and report["naive"]["db_metadata_contains_marker"]
                and report["naive"]["file_contains_marker"]
                and not report["secure"]["db_metadata_contains_marker_hex"]
                and not report["secure"]["file_contains_marker"]
                and secure_row.startswith("50413301")
            )
            OUT.write_text(json.dumps(report, indent=2) + "\n")
            print(json.dumps(report, indent=2))
            if not report["pass"]:
                raise SystemExit("Storage comparison did not produce the expected plaintext/ciphertext split")
        finally:
            client.delete(f"{NAIVE}/api/v1/projects/{naive_project['id']}")
            client.delete(
                f"{SECURE}/api/v1/projects/{secure_project['id']}",
                headers={"Authorization": f"Bearer {alice}"},
            )


if __name__ == "__main__":
    main()
