#!/usr/bin/env bash
# AI Contribution Weight: 100% AI Generated / 0% Human Refactored; review pending.
set -euo pipefail
pa3_root="$(cd "$(dirname "$0")/.." && pwd)"
docker run --rm -v "$pa3_root:/src:ro" -v "$pa3_root/evidence:/out" -w /src \
  semgrep/semgrep@sha256:451b3d875c00dac7ed5db5293e584a07de11449a409c10b3c2d2652f429630b6 \
  semgrep scan --config p/python --config p/csharp --config p/security-audit --metrics=off --disable-version-check \
  --exclude '**/obj/**' --exclude '**/bin/**' --exclude '**/Migrations/**' \
  --json --output /out/semgrep.json secure-codebase/app peer-remediation/secure-codebase/src \
  > "$pa3_root/evidence/semgrep.log" 2>&1
python3 - "$pa3_root/evidence/semgrep.json" <<'PY'
import json,sys
r=json.load(open(sys.argv[1]))
print('Findings:',len(r.get('results',[])), 'Errors:',len(r.get('errors',[])))
if r.get('errors'):
    raise SystemExit('Scanner errors require investigation; see raw report')
PY
