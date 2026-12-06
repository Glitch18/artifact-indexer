#!/usr/bin/env bash
# AI Contribution Weight: 90% AI Generated / 10% Human Reviewed.
# Human verification: run this script once and confirm the printed target commits.
set -euo pipefail
cd "$(dirname "$0")/.."
../PA3/secure-codebase/.venv/bin/python scripts/init_runtime.py
../PA3/secure-codebase/.venv/bin/python scripts/check_targets.py
docker compose --env-file .secrets/runtime.env up --build -d --wait --wait-timeout 240
docker compose --env-file .secrets/runtime.env ps
