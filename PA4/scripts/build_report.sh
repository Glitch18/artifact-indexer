#!/usr/bin/env bash
# AI Contribution Weight: 100% AI Generated / 0% Human Refactored at creation.
# Human verification: open the PDF and confirm page 1 and the evidence tables.
set -euo pipefail
cd "$(dirname "$0")/.."
uv run --with markdown python scripts/render_report.py
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
if [[ ! -x "$CHROME" ]]; then
  echo "Google Chrome not found at $CHROME" >&2
  exit 1
fi
"$CHROME" --headless --disable-gpu --no-sandbox --no-pdf-header-footer \
  --print-to-pdf="$PWD/Final-report.pdf" "file://$PWD/Final-report.html"
echo "Wrote $PWD/Final-report.pdf"
