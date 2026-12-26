"""Capture exact relied-on metadata copies and hash this analyst handoff."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]

def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))

def sha(data):
    return hashlib.sha256(data).hexdigest()

method = read(OUT / "method-log.json")
verification = read(OUT / "verification.json")
targets = method["metadata_inputs"] + verification["sidecar_basis"]
captured, changed = [], []
for target in targets:
    path = ROOT / target["path"]
    data = path.read_bytes()
    actual = sha(data)
    if actual != target["sha256"]:
        changed.append({"path":target["path"], "assembly_sha256":target["sha256"], "current_sha256":actual})
        continue
    dest = OUT / "basis" / target["path"]
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    captured.append({"path":str(dest.relative_to(OUT)).replace("\\","/"),"sha256":actual,"bytes":len(data)})
metadata = {"captured_at":datetime.now(timezone.utc).isoformat(),"copies":captured,"changed_before_copy":changed,"limits":"Metadata snapshots, not new acquired media or independent evidence. No original PNG/media copied or changed by analyst. Changed-after-assembly targets are explicitly reported, never silently substituted."}
(OUT/"basis-manifest.json").write_text(json.dumps(metadata,indent=2)+"\n",encoding="utf-8")
files = []
for path in sorted(OUT.rglob("*")):
    if path.is_file() and path.name != "output-manifest.json":
        data=path.read_bytes()
        files.append({"path":str(path.relative_to(OUT)).replace("\\","/"),"sha256":sha(data),"bytes":len(data)})
(OUT/"output-manifest.json").write_text(json.dumps({"created_at":datetime.now(timezone.utc).isoformat(),"files":files,"limits":"Scratch handoff hash inventory; not a backup receipt or canonical record. Manifest excludes its own hash."},indent=2)+"\n",encoding="utf-8")
print(json.dumps({"captured_metadata_files":len(captured),"changed_metadata_files":len(changed),"handoff_files_hashed":len(files),"observations_sha256":sha((OUT/"observations.json").read_bytes()),"report_sha256":sha((OUT/"report.md").read_bytes())}))
