"""Read-only check of selected-frame coverage, metadata, current PNG hashes and required fields."""
from pathlib import Path
import datetime, hashlib, json, sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
started = datetime.datetime.now(datetime.timezone.utc).isoformat()
packet = json.loads((HERE / 'observations.json').read_text(encoding='utf-8'))
index = json.loads((ROOT / 'analysis/media-comparison/visual-inventory-2026-12-25/frame-index.json').read_text(encoding='utf-8'))
expected = {x['frame_id']: x for x in index if x['station'] == 'WTTW'}
rows = packet['rows']
errors = []
if len(rows) != 50 or len({x['frame_id'] for x in rows}) != 50:
    errors.append('row count/unique ID mismatch')
if {x['frame_id'] for x in rows} != set(expected):
    errors.append('frame-set mismatch')
checks = []
for row in rows:
    e = expected[row['frame_id']]
    for k in ('asset_id', 'input_asset_id', 'path', 'sha256', 'youtube_seconds', 'source_id', 'byte_count'):
        if row[k] != e[k]: errors.append(f"{row['frame_id']}: {k} mismatch")
    p = ROOT / row['path']
    h = hashlib.sha256(p.read_bytes()).hexdigest()
    ok = h == row['sha256'] and p.stat().st_size == row['byte_count']
    if not ok: errors.append(f"{row['frame_id']}: current PNG hash/size mismatch")
    if row['speech_status'] != 'unavailable: video-only; no transcription':
        errors.append(f"{row['frame_id']}: speech status mismatch")
    for k in ('observations', 'objects', 'visible_text', 'interpretations', 'confidence', 'confidence_reasons', 'limitations', 'questions', 'inspection'):
        if k not in row: errors.append(f"{row['frame_id']}: missing {k}")
    for obj in row['objects']:
        if obj['confidence'] not in ('high','moderate','low','unassessed'):
            errors.append(f"{row['frame_id']}: unsupported confidence")
    checks.append({'frame_id':row['frame_id'], 'sha256':h, 'byte_count':p.stat().st_size, 'matches':ok})
logs = json.loads((HERE / 'inspection-log.json').read_text(encoding='utf-8'))['entries']
if len(logs) != 50 or {x['frame'] for x in logs} != set(range(1,51)):
    errors.append('inspection-log coverage mismatch')
if any(x['status'] != 'success' for x in logs): errors.append('unsuccessful image view')
result = {'started_at':started,'finished_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
          'method':'read-only SHA-256/current byte count and metadata/coverage validation; no media decode or authenticity assessment',
          'python':sys.version,'rows':len(rows),'direct_image_log_entries':len(logs),'errors':errors,'checks':checks,
          'observation_file_sha256':hashlib.sha256((HERE/'observations.json').read_bytes()).hexdigest(),
          'inspection_log_sha256':hashlib.sha256((HERE/'inspection-log.json').read_bytes()).hexdigest()}
(HERE / 'verification.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k != 'checks'}))
sys.exit(bool(errors))
