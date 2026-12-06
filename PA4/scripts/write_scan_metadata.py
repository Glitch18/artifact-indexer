# AI Contribution Weight: 100% AI Generated / 0% Human Refactored at creation.
# Human verification: confirm the commit, image IDs and report hashes.
"""Write provenance metadata for the DAST reports."""
from __future__ import annotations

import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dast-scan-results" / "scan-metadata.json"


def cmd(*args: str) -> str:
    return subprocess.check_output(args, cwd=ROOT, text=True).strip()


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    files = sorted(
        p for p in (ROOT / "dast-scan-results").rglob("*")
        if p.is_file() and p.name != "scan-metadata.json"
    )
    data = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "git_head": cmd("git", "rev-parse", "HEAD"),
        "git_branch": cmd("git", "branch", "--show-current"),
        "targets": {
            "naive": "assignment-2-v1.0.0 / PA2/functional-codebase",
            "secure": "assignment-3-v1.0.0 / PA3/secure-codebase",
        },
        "zap_image": "zaproxy/zap-stable:latest",
        "zap_image_id": subprocess.run(
            ["docker", "image", "inspect", "zaproxy/zap-stable:latest", "--format", "{{.Id}}"],
            cwd=ROOT, text=True, capture_output=True,
        ).stdout.strip() or "image not inspected",
        "docker_version": subprocess.run(
            ["docker", "version", "--format", "{{.Server.Version}}"],
            cwd=ROOT, text=True, capture_output=True,
        ).stdout.strip(),
        "reports": [
            {"path": str(p.relative_to(ROOT)), "bytes": p.stat().st_size, "sha256": digest(p)}
            for p in files
        ],
    }
    OUT.write_text(json.dumps(data, indent=2) + "\n")
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
