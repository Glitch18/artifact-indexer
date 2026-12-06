#!/usr/bin/env bash
# AI Contribution Weight: 100% AI Generated / 0% Human Refactored at creation.
# Human verification: inspect the raw ZAP reports and scan-metadata.json.
set -euo pipefail
cd "$(dirname "$0")/.."
../PA3/secure-codebase/.venv/bin/python scripts/run_dast.py
