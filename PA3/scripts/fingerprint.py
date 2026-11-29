# AI Contribution Weight: 100% AI Generated / 0% Human Refactored; review pending.
import hashlib
import ast
import json
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parents[1]
repo = root.parent
if ast.dump(ast.parse((root / "jwt-auth-module/verification.py").read_text())) != ast.dump(ast.parse((root / "secure-codebase/app/auth.py").read_text())):
    raise SystemExit("JWT clip differs from the tested application source")
excluded = {".venv", ".secrets", "obj", "bin", "__pycache__", ".pytest_cache", ".git", "data"}
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

files = []
files += list(root.glob("*.md")) + list((root / ".ai_logs").glob("*.md"))
for folder in (root / "secure-codebase", root / "peer-remediation", root / "scripts", root / "jwt-auth-module"):
    files += [p for p in folder.rglob("*") if p.is_file() and not (set(p.relative_to(root).parts) & excluded) and p.name != "changes.patch"]
manifest = {str(p.relative_to(root)): digest(p) for p in sorted(files)}
manifest["../.github/workflows/pa3.yml"] = digest(repo / ".github/workflows/pa3.yml")
source_names = [str((root / name).relative_to(repo)) if not name.startswith("../") else name[3:] for name in manifest]
ignored = subprocess.run(["git", "check-ignore", "--stdin"], cwd=repo,
                         input="\n".join(source_names) + "\n", capture_output=True, text=True)
if ignored.returncode not in (0, 1):
    raise SystemExit(ignored.stderr)
if ignored.stdout.strip():
    raise SystemExit("Source files would be omitted from a commit:\n" + ignored.stdout)
(root / "evidence/source-sha256.json").write_text(json.dumps(manifest, indent=2) + "\n")
baseline_names = subprocess.check_output(["git", "ls-files", "PA2"], cwd=repo, text=True).splitlines()
baseline = {name: digest(repo / name) for name in baseline_names if (repo / name).is_file()}
changed = subprocess.check_output(["git", "diff", "--name-only", "HEAD", "--", "PA2"], cwd=repo, text=True).splitlines()
if changed:
    raise SystemExit("PA2 baseline changed: " + repr(changed))
(root / "evidence/pa2-preservation.json").write_text(json.dumps({
    "own_repository_head": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo, text=True).strip(),
    "tracked_pa2_changes": changed, "sha256": baseline,
    "peer_repository": "https://github.com/essieanawalt/cs763-resource-hub",
    "peer_tag": "pa2", "peer_tag_object": "62f24bae8462e1ad7e59cf0735396d1ea4263bc9",
    "peer_commit": "5211272c60d66728a851f0402160cfee5c9691ae",
}, indent=2) + "\n")
print(f"Fingerprinted {len(manifest)} PA3 files; {len(baseline)} preserved PA2 files; no tracked PA2 changes.")
