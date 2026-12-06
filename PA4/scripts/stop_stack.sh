#!/usr/bin/env bash
# AI Contribution Weight: 100% AI Generated / 0% Human Refactored at creation.
# Human verification: confirm the stack is stopped; add --volumes only for a reset.
set -euo pipefail
cd "$(dirname "$0")/.."
if [[ "${1:-}" == "--volumes" ]]; then
  docker compose --env-file .secrets/runtime.env down --volumes
else
  docker compose --env-file .secrets/runtime.env down
fi
