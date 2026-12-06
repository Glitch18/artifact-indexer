#!/usr/bin/env bash
# AI Contribution Weight: 90% AI Generated / 10% Human Reviewed.
# Human verification: inspect the raw ZAP reports and scan-metadata.json.
set -euo pipefail
cd "$(dirname "$0")/.."
../PA3/secure-codebase/.venv/bin/python scripts/run_dast.py
