# AI Contribution Weight: 100% AI Generated / 0% Human Refactored at creation.
# Human verification: inspect the JSON output and confirm the target commits.
"""Assert that the PA4 build contexts are the exact final PA2/PA3 release trees."""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
OUT = ROOT / "evidence" / "runtime"


def git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(REPO), *args], text=True).strip()


def check(tag: str, path: str) -> dict:
    commit = git("rev-parse", f"{tag}^{{commit}}")
    diff = subprocess.run(
        ["git", "-C", str(REPO), "diff", "--quiet", tag, "--", path],
        text=True,
        capture_output=True,
    )
    return {
        "tag": tag,
        "commit": commit,
        "path": path,
        "tree_matches_tag": diff.returncode == 0,
        "diff_exit_code": diff.returncode,
    }


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    checks = [
        check("assignment-2-v1.0.0", "PA2/functional-codebase"),
        check("assignment-3-v1.0.0", "PA3/secure-codebase"),
    ]
    report = {
        "head": git("rev-parse", "HEAD"),
        "branch": git("branch", "--show-current"),
        "targets": checks,
    }
    (OUT / "targets.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    if not all(c["tree_matches_tag"] for c in checks):
        raise SystemExit("PA2/PA3 build context does not match its release tag")


if __name__ == "__main__":
    main()
