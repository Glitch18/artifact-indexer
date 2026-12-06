# AI Contribution Weight: 100% AI Generated / 0% Human Refactored at creation.
# Human verification: compare the generated paths with PA3/app/main.py routes.
"""Export the secure PA3 app's OpenAPI document for ZAP API scanning.

PA3 deliberately disables /docs, /redoc and /openapi.json at runtime. Build the
app object with inert settings and call app.openapi() directly; no server starts.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SECURE = ROOT.parent / "PA3" / "secure-codebase"
sys.path.insert(0, str(SECURE))

from app.config import Settings  # noqa: E402
from app.main import create_app  # noqa: E402


def main() -> None:
    settings = Settings(
        database_url="sqlite://",
        storage_dir=Path("/tmp/pa4-openapi-storage"),
        jwks_path=Path("/tmp/pa4-openapi-jwks.json"),
        encryption_key_path=Path("/tmp/pa4-openapi-key"),
    )
    app = create_app(settings)
    document = app.openapi()
    document["info"]["title"] = "Secure Project Artifact Indexer - PA3 release"
    out = ROOT / "runtime" / "openapi-secure.json"
    out.write_text(json.dumps(document, indent=2) + "\n")
    print(f"Wrote {out} ({len(document.get('paths', {}))} paths)")


if __name__ == "__main__":
    main()
