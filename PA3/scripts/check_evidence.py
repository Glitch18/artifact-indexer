# AI Contribution Weight: 100% AI Generated / 0% Human Refactored; review pending.
import hashlib
import json
from pathlib import Path
import re
import subprocess
from xml.etree import ElementTree

root = Path(__file__).resolve().parents[1]
evidence = root / "evidence"
for name, expected in (("sqlite", 43), ("postgres", 43), ("live", 38)):
    tree = ElementTree.parse(evidence / f"pytest-{name}.xml")
    suites = list(tree.getroot().iter("testsuite"))
    assert sum(int(s.get("tests", 0)) for s in suites) == expected
    assert all(int(s.get("failures", 0)) == 0 and int(s.get("errors", 0)) == 0 and int(s.get("skipped", 0)) == 0 for s in suites)
semgrep = json.loads((evidence / "semgrep.json").read_text())
assert not semgrep.get("errors")
assert not semgrep.get("results")
for kind in ("own", "peer"):
    dependencies = json.loads((evidence / f"trivy-{kind}-dependencies.json").read_text())
    assert not any(r.get("Vulnerabilities") for r in dependencies.get("Results", []))
    identity = json.loads((evidence / f"scan-{kind}-identity.json").read_text())
    report = json.loads((evidence / f"trivy-{kind}-image.json").read_text())
    assert identity["archive_config_id"] == report["Metadata"]["ImageID"]
storage = json.loads((evidence / "storage-verification.json").read_text())
assert storage["peer_soft_delete_retains_events"]["event_count"] >= 2
assert all(storage[k] is True for k in ("peer_license_encrypted_at_rest", "peer_ciphertext_tamper_rejected", "peer_app_role_non_superuser", "own_ciphertext_tamper_rejected"))
assert storage["own_storage"]["encrypted_metadata"] and storage["own_storage"]["encrypted_file"]
assert storage["own_storage"]["db_user"] == "indexer"
for name, digest in json.loads((evidence / "source-sha256.json").read_text()).items():
    assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest, name
assert not json.loads((evidence / "pa2-preservation.json").read_text())["tracked_pa2_changes"]
# Check only prospective submission files: never read or print the ignored keys.
names = subprocess.check_output(["git", "ls-files", "--cached", "--others", "--exclude-standard", "PA3", ".github/workflows/pa3.yml"], cwd=root.parent, text=True).splitlines()
for name in names:
    path = root.parent / name
    if not path.is_file():
        continue
    assert ".secrets" not in path.parts
    text = path.read_text(errors="replace")
    assert not re.search(r"-----BEGIN (?:RSA |EC )?PRIVATE KEY-----", text), name
    assert not re.search(r"eyJ[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{12,}", text), name
print("PASS: 43 SQLite, 43 PostgreSQL, 38 live; storage, scan identity, source hashes, PA2 preservation and submission-secret checks.")
