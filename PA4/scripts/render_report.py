# AI Contribution Weight: 100% AI Generated / 0% Human Refactored at creation.
# Human verification: read the rendered PDF and confirm the AI Usage Log is page 1.
"""Render Final-report.md to styled HTML for Chrome's PDF printer."""
from __future__ import annotations

from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "Final-report.md"
TARGET = ROOT / "Final-report.html"
CSS = """
@page { size: A4; margin: 18mm 16mm 18mm 16mm; }
body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
       font-size: 10.5pt; line-height: 1.42; color: #111; max-width: 100%; }
h1 { font-size: 22pt; border-bottom: 2px solid #222; padding-bottom: 6px; }
h2 { font-size: 15pt; margin-top: 22px; border-bottom: 1px solid #bbb; padding-bottom: 3px;
     page-break-after: avoid; }
h3 { font-size: 12pt; margin-top: 16px; page-break-after: avoid; }
table { border-collapse: collapse; width: 100%; margin: 10px 0 14px; font-size: 9pt;
        page-break-inside: avoid; }
th, td { border: 1px solid #999; padding: 4px 6px; vertical-align: top; text-align: left; }
th { background: #eee; }
code, pre { font-family: "SFMono-Regular", Menlo, Consolas, monospace; font-size: 8.7pt; }
pre { background: #f5f5f5; padding: 8px; overflow-wrap: anywhere; white-space: pre-wrap; }
blockquote { border-left: 4px solid #999; margin-left: 0; padding-left: 12px; color: #333; }
.pagebreak { page-break-before: always; }
.small { font-size: 9pt; color: #444; }
"""


def main() -> None:
    body = markdown.markdown(
        SOURCE.read_text(),
        extensions=["tables", "fenced_code", "sane_lists", "toc"],
    )
    html = f"""<!doctype html>
<html><head><meta charset="utf-8"><title>CS763 PA4 Final Report</title>
<style>{CSS}</style></head><body>{body}</body></html>"""
    TARGET.write_text(html)
    print(f"Wrote {TARGET}")


if __name__ == "__main__":
    main()
