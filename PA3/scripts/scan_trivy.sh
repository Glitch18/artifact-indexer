#!/usr/bin/env bash
# AI Contribution Weight: 100% AI Generated / 0% Human Refactored; review pending.
set -euo pipefail
pa3_root="$(cd "$(dirname "$0")/.." && pwd)"
scanner='aquasec/trivy@sha256:790fd66d1697395d8693d1acaa1ea702406a20f109b6fc7bac8db623eca6c06c'
archive="$pa3_root/evidence/scan-image.tar"
trap 'rm -f "$archive"' EXIT
for item in own peer; do
  if [ "$item" = own ]; then image=cs763-artifact-indexer:pa3; source_dir="$pa3_root/secure-codebase";
  else image=cs763-resource-hub:pa3-peer; source_dir="$pa3_root/peer-remediation/secure-codebase"; fi
  docker save "$image" -o "$archive"
  python3 - "$archive" "$image" "$pa3_root/evidence/scan-$item-identity.json" <<'PY'
import hashlib,json,subprocess,sys,tarfile
archive,image,destination=sys.argv[1:]
with tarfile.open(archive) as tar:
    manifest=json.load(tar.extractfile('manifest.json'))
    entry=next(e for e in manifest if image in e.get('RepoTags',[]))
    config=tar.extractfile(entry['Config']).read()
identity={'image':image,'docker_index_id':subprocess.check_output(['docker','image','inspect',image,'--format','{{.Id}}'],text=True).strip(),
          'archive_config_id':'sha256:'+hashlib.sha256(config).hexdigest()}
open(destination,'w').write(json.dumps(identity,indent=2)+'\n')
PY
  docker run --rm -v "$source_dir:/src:ro" -v "$pa3_root/evidence:/out" -v cs763-pa3-trivy-cache:/root/.cache/ \
    "$scanner" fs --scanners vuln --skip-dirs /src/.venv --skip-dirs /src/src/ResourceHub.Api/obj \
    --format json --output "/out/trivy-$item-dependencies.json" /src > "$pa3_root/evidence/trivy-$item-dependencies.log" 2>&1
  docker run --rm -v "$pa3_root/evidence:/out" -v cs763-pa3-trivy-cache:/root/.cache/ \
    "$scanner" image --input /out/scan-image.tar --scanners vuln \
    --format json --output "/out/trivy-$item-image.json" > "$pa3_root/evidence/trivy-$item-image.log" 2>&1
done
python3 - "$pa3_root/evidence" <<'PY'
import json,sys
from pathlib import Path
root=Path(sys.argv[1])
for kind in ('own','peer'):
    identity=json.loads((root/f'scan-{kind}-identity.json').read_text())
    report=json.loads((root/f'trivy-{kind}-image.json').read_text())
    assert identity['archive_config_id']==report['Metadata']['ImageID'], (kind,'scan/image identity mismatch')
print('Both image scans match their recorded archive configuration hashes.')
PY
