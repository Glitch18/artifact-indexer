# AI Contribution Weight: 100% AI Generated / 0% Human Refactored at creation.
# Human verification: run this script, then confirm the generated files are ignored
# and that no secret is printed. See PA4/.ai_logs/dast_journal.md.
"""Create ignored PA4 local fixture credentials and application key material.

This is local course infrastructure, not an identity provider. The professor's
mock token issuer owns the signing keys; this script only creates the secure
API's database password and AES-GCM application key.
"""
from __future__ import annotations

import argparse
import os
import secrets
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SECRETS = ROOT / ".secrets"


def write(path: Path, data: str, mode: int = 0o600) -> None:
    path.write_text(data)
    path.chmod(mode)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--force", action="store_true", help="rotate local fixture credentials")
    args = parser.parse_args()

    SECRETS.mkdir(mode=0o700, exist_ok=True)
    existing = [p for p in SECRETS.iterdir() if p.is_file()]
    if existing and not args.force:
        print("PA4/.secrets already contains files; refusing to rotate. Use --force to replace.")
        return

    os.umask(0o077)
    app_password = secrets.token_hex(24)
    admin_password = secrets.token_hex(24)

    write(SECRETS / "postgres-password", admin_password + "\n", 0o644)
    write(SECRETS / "runtime.env", f"PA4_DB_PASSWORD={app_password}\n", 0o600)
    write(
        SECRETS / "db-init.sql",
        "CREATE ROLE indexer LOGIN PASSWORD '"
        + app_password
        + "' NOSUPERUSER NOCREATEDB NOCREATEROLE;\n"
        + "GRANT CONNECT ON DATABASE pa3 TO indexer;\n"
        + "GRANT USAGE, CREATE ON SCHEMA public TO indexer;\n",
        0o644,
    )
    key = secrets.token_bytes(32)
    (SECRETS / "encryption.key").write_bytes(key)
    (SECRETS / "encryption.key").chmod(0o644)

    print("Created ignored PA4 fixture credentials and a 32-byte AES-GCM key; no secrets printed.")
    print("Run: docker compose --env-file .secrets/runtime.env up --build -d --wait")


if __name__ == "__main__":
    main()
