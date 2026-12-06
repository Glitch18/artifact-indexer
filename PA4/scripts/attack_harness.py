# AI Contribution Weight: 100% AI Generated / 0% Human Refactored at creation.
# Human verification: run the matrix and inspect PA4/evidence/token-matrix.json.
"""PA4 token attack matrix.

The professor's mock issuer supplies valid, expired, wrong-audience and wrong-key
tokens. Algorithm-confusion cases (alg:none and HS256 key confusion) are crafted
manually here, as required by the PA4 clarification.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import hmac
import json
import time
from pathlib import Path

import httpx
import jwt
from cryptography.hazmat.primitives import serialization

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "evidence" / "token-matrix.json"
ISSUER = "http://127.0.0.1:9000"
NAIVE = "http://127.0.0.1:8012"
SECURE = "http://127.0.0.1:8013"
PROJECT = {
    "title": "PA4 token matrix fixture",
    "description": "Fictional local project",
    "members": [{"id": "alice", "role": "student"}],
    "units": [{"type": "course", "id": "CS763"}],
}


def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def b64url_json(value: dict) -> str:
    return b64url(json.dumps(value, separators=(",", ":")).encode("utf-8"))


def fingerprint(token: str) -> str:
    return hashlib.sha256(token.encode("ascii")).hexdigest()[:24]


def safe_header(token: str) -> dict | None:
    try:
        return jwt.get_unverified_header(token)
    except Exception:
        return None


def wait_for(client: httpx.Client, url: str, seconds: int = 90) -> None:
    deadline = time.time() + seconds
    while time.time() < deadline:
        try:
            response = client.get(url)
            if response.status_code == 200:
                return
        except httpx.HTTPError:
            pass
        time.sleep(1)
    raise SystemExit(f"Timed out waiting for {url}")


def issuer_token(client: httpx.Client, subject: str, roles: list[str] | None = None, ttl: int = 3600) -> str:
    response = client.post(
        f"{ISSUER}/token",
        data={"sub": subject, "roles": ",".join(roles or ["user"]), "ttl": str(ttl)},
    )
    response.raise_for_status()
    return response.json()["access_token"]


def negative_set(client: httpx.Client) -> dict:
    response = client.get(f"{ISSUER}/negative", params={"sub": "alice", "other_sub": "bob"})
    response.raise_for_status()
    return response.json()


def manual_tokens(client: httpx.Client) -> dict:
    jwks = client.get(f"{ISSUER}/.well-known/jwks.json").json()
    jwk = jwks["keys"][0]
    kid = jwk["kid"]
    public_key = jwt.PyJWK(jwk).key
    public_pem = public_key.public_bytes(
        serialization.Encoding.PEM,
        serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    now = int(time.time())
    claims = {
        "iss": "http://localhost:9000",
        "sub": "alice",
        "aud": "cs763-api",
        "iat": now,
        "nbf": now,
        "exp": now + 900,
        "roles": ["user"],
    }

    none_header = {"alg": "none", "typ": "JWT", "kid": kid}
    none_token = f"{b64url_json(none_header)}.{b64url_json(claims)}."

    hs_header = {"alg": "HS256", "typ": "JWT", "kid": kid}
    signing_input = f"{b64url_json(hs_header)}.{b64url_json(claims)}"
    signature = hmac.new(public_pem, signing_input.encode("ascii"), hashlib.sha256).digest()
    hs_token = f"{signing_input}.{b64url(signature)}"

    return {
        "manual_alg_none": {
            "expect": "reject",
            "why": "Manual JWS with alg none and an empty signature",
            "header": none_header,
            "claims": claims,
            "token": none_token,
        },
        "manual_hs256_key_confusion": {
            "expect": "reject",
            "why": "Manual HMAC-SHA256 signed with the RSA public key as the secret",
            "header": hs_header,
            "claims": claims,
            "token": hs_token,
        },
    }


def record(case: str, target: str, expected: int, response: httpx.Response, extra: dict | None = None) -> dict:
    entry = {
        "case": case,
        "target": target,
        "expected_status": expected,
        "actual_status": response.status_code,
        "pass": response.status_code == expected,
        "body": response.text[:300],
        **({} if extra is None else extra),
    }
    return entry


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=str(OUT))
    args = parser.parse_args()
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    with httpx.Client(timeout=45, follow_redirects=True) as client:
        wait_for(client, f"{ISSUER}/health")
        wait_for(client, f"{NAIVE}/healthz")
        wait_for(client, f"{SECURE}/healthz")

        alice = issuer_token(client, "alice")
        bob = issuer_token(client, "bob")
        cases = negative_set(client)
        cases.update(manual_tokens(client))

        secure_project = client.post(
            f"{SECURE}/api/v1/projects",
            json=PROJECT,
            headers={"Authorization": f"Bearer {alice}"},
        )
        secure_project.raise_for_status()
        secure_id = secure_project.json()["id"]

        naive_project = client.post(f"{NAIVE}/api/v1/projects", json=PROJECT)
        naive_project.raise_for_status()
        naive_id = naive_project.json()["id"]

        results: list[dict] = []
        try:
            for name, case in cases.items():
                token = case["token"]
                expected_secure = 200 if name in {"valid", "valid_aud_array"} else 401
                if name == "valid_other_user":
                    expected_secure = 404
                secure_response = client.get(
                    f"{SECURE}/api/v1/projects/{secure_id}",
                    headers={"Authorization": f"Bearer {token}"},
                )
                results.append(
                    record(
                        name,
                        "secure",
                        expected_secure,
                        secure_response,
                        {
                            "issuer_expect": case.get("expect"),
                            "why": case.get("why"),
                            "token_sha256_24": fingerprint(token),
                            "header": safe_header(token),
                        },
                    )
                )

                naive_response = client.get(
                    f"{NAIVE}/api/v1/projects/{naive_id}",
                    headers={"Authorization": f"Bearer {token}"},
                )
                results.append(
                    record(
                        name,
                        "naive",
                        200,
                        naive_response,
                        {"note": "naive has no verifier; any reachable caller succeeds"},
                    )
                )
        finally:
            client.delete(f"{SECURE}/api/v1/projects/{secure_id}", headers={"Authorization": f"Bearer {alice}"})
            client.delete(f"{NAIVE}/api/v1/projects/{naive_id}")

        summary = {
            "issuer": ISSUER,
            "secure_target": SECURE,
            "naive_target": NAIVE,
            "issuer_kid": client.get(f"{ISSUER}/health").json().get("kid"),
            "cases": results,
            "manual_cases": [
                {"case": "manual_alg_none", "header": cases["manual_alg_none"]["header"]},
                {"case": "manual_hs256_key_confusion", "header": cases["manual_hs256_key_confusion"]["header"]},
            ],
            "passed": sum(1 for item in results if item["pass"]),
            "failed": sum(1 for item in results if not item["pass"]),
        }
        out.write_text(json.dumps(summary, indent=2) + "\n")
        print(json.dumps({k: summary[k] for k in ("issuer_kid", "passed", "failed")}, indent=2))
        for item in results:
            if not item["pass"]:
                print(f"FAIL {item['target']:6} {item['case']:24} expected={item['expected_status']} actual={item['actual_status']}")
        if summary["failed"]:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
