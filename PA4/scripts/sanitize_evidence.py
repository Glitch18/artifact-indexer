# AI Contribution Weight: 100% AI Generated / 0% Human Refactored at creation.
# Human verification: inspect the diff of generated reports before committing.
"""Redact local bearer tokens and JWT-shaped strings from committed evidence."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXT_SUFFIXES = {".html", ".json", ".md", ".log", ".txt", ".xml", ".csv"}
JWT = re.compile(r"eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]*")
# Only redact values that look like credentials, never the prose word "tokens".
BEARER = re.compile(
    r"Bearer\s+(?:eyJ[A-Za-z0-9._-]{20,}|[A-Za-z0-9._~+/=-]{40,})",
    re.IGNORECASE,
)
TOKEN_FILE = ROOT / ".secrets" / "zap-token"


def main() -> None:
    exact = TOKEN_FILE.read_text().strip() if TOKEN_FILE.exists() else ""
    replacements = 0
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        if ".secrets" in path.parts or ".build" in path.parts or "tools" in path.parts:
            continue
        text = path.read_text(errors="replace")
        original = text
        if exact:
            text = text.replace(exact, "<REDACTED-JWT>")
        text = JWT.sub("<REDACTED-JWT>", text)
        text = BEARER.sub("Bearer <REDACTED-JWT>", text)
        if text != original:
            path.write_text(text)
            replacements += 1
            print(f"redacted {path.relative_to(ROOT)}")
    print(f"sanitized {replacements} file(s)")


if __name__ == "__main__":
    main()
