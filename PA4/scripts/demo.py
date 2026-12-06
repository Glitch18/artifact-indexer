# AI Contribution Weight: 100% AI Generated / 0% Human Refactored at creation.
# Human verification: rehearse this script and check every printed expectation.
"""Ten-minute live demo driver. Prints status codes only; never prints bearer tokens."""
from __future__ import annotations

import sys
from pathlib import Path

import httpx

sys.path.insert(0, str(Path(__file__).resolve().parent))
from attack_harness import ISSUER, NAIVE, SECURE, manual_tokens, issuer_token, wait_for  # noqa: E402

PAYLOAD = {
    "title": "PA4 demo fixture",
    "description": "Fictional local project",
    "members": [{"id": "alice", "role": "student"}],
    "units": [{"type": "course", "id": "CS763"}],
}


def status(label: str, response: httpx.Response, expected: int) -> None:
    mark = "OK" if response.status_code == expected else "UNEXPECTED"
    print(f"  {label:48} -> {response.status_code:3}  expected {expected:3}  {mark}")


def main() -> None:
    print("CS763 PA4 demo: naive baseline vs secure release")
    print("=" * 72)
    with httpx.Client(timeout=120, follow_redirects=True) as client:
        wait_for(client, f"{ISSUER}/health")
        wait_for(client, f"{NAIVE}/healthz")
        wait_for(client, f"{SECURE}/healthz")
        alice = issuer_token(client, "alice")
        bob = issuer_token(client, "bob")
        expired = client.get(f"{ISSUER}/negative", params={"sub": "alice", "other_sub": "bob"}).json()["expired"]["token"]
        manual = manual_tokens(client)
        auth_alice = {"Authorization": f"Bearer {alice}"}
        auth_bob = {"Authorization": f"Bearer {bob}"}

        print("\n1. Naive live target: no authentication boundary")
        created = client.post(f"{NAIVE}/api/v1/projects", json=PAYLOAD)
        status("anonymous POST /api/v1/projects", created, 201)
        pid = created.json()["id"]
        status("anonymous GET project", client.get(f"{NAIVE}/api/v1/projects/{pid}"), 200)
        status("anonymous PUT project", client.put(f"{NAIVE}/api/v1/projects/{pid}",
                                                    json={**PAYLOAD, "title": "changed by anyone"}), 200)
        status("anonymous DELETE project", client.delete(f"{NAIVE}/api/v1/projects/{pid}"), 204)

        print("\n2. Secure release: identity boundary")
        status("anonymous POST /api/v1/projects", client.post(f"{SECURE}/api/v1/projects", json=PAYLOAD), 401)
        created = client.post(f"{SECURE}/api/v1/projects", json=PAYLOAD, headers=auth_alice)
        status("valid Alice token POST project", created, 201)
        pid = created.json()["id"]
        status("valid Bob token GET Alice project", client.get(f"{SECURE}/api/v1/projects/{pid}", headers=auth_bob), 404)
        status("expired token GET Alice project",
               client.get(f"{SECURE}/api/v1/projects/{pid}", headers={"Authorization": f"Bearer {expired}"}), 401)
        status("alg:none token GET Alice project",
               client.get(f"{SECURE}/api/v1/projects/{pid}",
                          headers={"Authorization": f"Bearer {manual['manual_alg_none']['token']}"}), 401)
        status("HS256 key-confusion token GET Alice project",
               client.get(f"{SECURE}/api/v1/projects/{pid}",
                          headers={"Authorization": f"Bearer {manual['manual_hs256_key_confusion']['token']}"}), 401)

        print("\n3. Secure release: revision and resource limits")
        status("PUT without If-Match", client.put(f"{SECURE}/api/v1/projects/{pid}", json=PAYLOAD,
                                                  headers=auth_alice), 428)
        status("PUT with stale If-Match", client.put(f"{SECURE}/api/v1/projects/{pid}", json=PAYLOAD,
                                                     headers={**auth_alice, "If-Match": '"99"'}), 412)
        metadata = client.post(f"{SECURE}/api/v1/projects/{pid}/artifacts/manuscripts/",
                               json={"title": "demo upload"}, headers=auth_alice).json()
        upload = client.post(
            f"{SECURE}/api/v1/projects/{pid}/artifacts/manuscripts/{metadata['id']}/file",
            files={"file": ("oversized.bin", b"A" * (4 * 1024 * 1024 + 1), "application/octet-stream")},
            headers=auth_alice,
        )
        status("4 MiB + 1 byte upload", upload, 413)
        status("anonymous GET /docs", client.get(f"{SECURE}/docs"), 404)
        status("anonymous GET /openapi.json", client.get(f"{SECURE}/openapi.json"), 404)

        print("\n4. Response hardening")
        secure_headers = client.get(f"{SECURE}/healthz").headers
        print("  secure x-content-type-options:", secure_headers.get("x-content-type-options"))
        print("  secure cache-control:", secure_headers.get("cache-control"))
        print("  secure content-security-policy:", secure_headers.get("content-security-policy"))
        print("  naive headers:", dict(client.get(f"{NAIVE}/healthz").headers))

        client.delete(f"{SECURE}/api/v1/projects/{pid}", headers=auth_alice)
        print("\nDemo complete. Run scripts/verify_storage.py for the plaintext/ciphertext comparison.")


if __name__ == "__main__":
    main()
