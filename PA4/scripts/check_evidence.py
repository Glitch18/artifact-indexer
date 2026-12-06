# AI Contribution Weight: 100% AI Generated / 0% Human Refactored at creation.
# Human verification: run before tagging; resolve every reported issue.
"""Pre-release gate for PA4 required files, placeholders and accidental secrets."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "exploit-validation-log.md",
    "Final-report.md",
    "Final-report.pdf",
    "code_AI_history.md",
    ".ai_logs/prompt-history.md",
    ".ai_logs/dast_journal.md",
    ".ai_logs/native-session.json",
    "dast-scan-results/naive/zap-baseline.json",
    "dast-scan-results/naive/zap-api-scan.json",
    "dast-scan-results/secure/zap-baseline.json",
    "dast-scan-results/secure/zap-api-scan.json",
    "evidence/token-matrix.json",
    "evidence/attack-results.json",
    "evidence/storage-verification.json",
    "evidence/runtime/targets.json",
]
PLACEHOLDERS = [
    "student completion required",
    "student review questions",
    "agent-authored brief",
    "not supplied",
    "TODO",
    "TBD",
    "pending",
]
SECRET_PATTERNS = [
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]*"),
    re.compile(r"PA4_DB_PASSWORD=[0-9a-f]{16,}"),
]


def main() -> None:
    issues: list[str] = []
    for relative in REQUIRED:
        if not (ROOT / relative).exists():
            issues.append(f"missing required file: {relative}")

    for path in ROOT.rglob("*.md"):
        if ".secrets" in path.parts or ".build" in path.parts:
            continue
        if "tools" in path.parts or "dast-scan-results" in path.parts:
            # Vendored upstream prose and raw scanner output are not PA4 prose.
            continue
        if path.name == "prompt-history.md":
            # Verbatim prompt transcript: it quotes historical grading feedback.
            continue
        text = path.read_text(errors="replace")
        lower = text.lower()
        for marker in PLACEHOLDERS:
            if re.search(rf"\b{re.escape(marker.lower())}\b", lower):
                issues.append(f"{path.relative_to(ROOT)} contains placeholder text: {marker}")

    for path in ROOT.rglob("*"):
        if not path.is_file() or ".secrets" in path.parts or ".build" in path.parts:
            continue
        if path.suffix.lower() not in {".md", ".py", ".json", ".yml", ".yaml", ".sh", ".txt", ".log", ".html"}:
            continue
        text = path.read_text(errors="replace")
        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                issues.append(f"{path.relative_to(ROOT)} matches secret pattern: {pattern.pattern}")

    if issues:
        print("PA4 evidence gate failed:")
        for issue in issues:
            print(f"  - {issue}")
        sys.exit(1)
    print("PA4 evidence gate passed")


if __name__ == "__main__":
    main()
