# AI Contribution Weight: 100% AI Generated / 0% Human Refactored; review pending.
"""Local test fixtures only. Never an identity provider; no network endpoints."""
import json
import os
from pathlib import Path
import secrets
import sys
import time

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa, ec
import jwt

root = Path(__file__).resolve().parents[1]
directory = root / ".secrets"


def initialize():
    if directory.exists():
        raise SystemExit(".secrets already exists; refusing to rotate keys or database credentials")
    directory.mkdir(mode=0o700)
    os.umask(0o077)
    jwks = {"keys": []}
    for kid, algorithm, key in [("rsa-local", "RS256", rsa.generate_private_key(public_exponent=65537, key_size=2048)),
                                 ("ec-local", "ES256", ec.generate_private_key(ec.SECP256R1()))]:
        (directory / f"{kid}.pem").write_bytes(key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()))
        cls = jwt.algorithms.RSAAlgorithm if algorithm == "RS256" else jwt.algorithms.ECAlgorithm
        jwks["keys"].append({**json.loads(cls.to_jwk(key.public_key())), "kid": kid, "alg": algorithm, "use": "sig"})
    (directory / "jwks.json").write_text(json.dumps(jwks))
    (directory / "encryption.key").write_bytes(os.urandom(32))
    admin, password = secrets.token_hex(24), secrets.token_hex(24)
    (directory / "postgres-password").write_text(admin)
    (directory / "runtime.env").write_text(f"PA3_DB_PASSWORD={password}\n")
    (directory / "db-init.sql").write_text(
        f"CREATE ROLE indexer LOGIN PASSWORD '{password}' NOSUPERUSER NOCREATEDB NOCREATEROLE;\n"
        "GRANT CONNECT ON DATABASE pa3 TO indexer;\nGRANT USAGE, CREATE ON SCHEMA public TO indexer;\n")
    # Docker's non-root users need to read individual bind-mounted files.
    # The enclosing host directory stays 0700; private signing keys stay 0600.
    for name in ("jwks.json", "encryption.key", "postgres-password", "db-init.sql"):
        (directory / name).chmod(0o644)
    print("Created ignored local fixture keys and credentials; no secrets printed.")


def issue(subject, key_id="rsa-local", claims=None, headers=None):
    stamp = int(time.time())
    algorithm = "ES256" if key_id == "ec-local" else "RS256"
    key = serialization.load_pem_private_key((directory / f"{key_id}.pem").read_bytes(), password=None)
    payload = {"iss": "http://localhost:9000", "aud": "cs763-api", "sub": subject,
               "iat": stamp, "nbf": stamp, "exp": stamp + 600, "roles": ["user"]}
    payload.update(claims or {})
    return jwt.encode(payload, key, algorithm=algorithm, headers={"kid": key_id, **(headers or {})})


if __name__ == "__main__":
    if len(sys.argv) == 1:
        initialize()
    elif sys.argv[1] == "token" and len(sys.argv) == 3:
        print(issue(sys.argv[2]))
    else:
        raise SystemExit("Usage: init_local.py [token SUBJECT]")
