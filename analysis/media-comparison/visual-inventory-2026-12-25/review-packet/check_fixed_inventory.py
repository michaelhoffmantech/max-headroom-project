"""Read-only comparison of fixed inventory, reviewed analyst packets and rendering."""
import csv, hashlib, json, runpy
from pathlib import Path

root = Path(__file__).resolve().parents[4]
data_dir = root / 'analysis/media-comparison/visual-inventory-2026-12-25'
data = json.loads((data_dir / 'observations-draft.json').read_text(encoding='utf-8'))
frame_index = {r['frame_id']:r for r in json.loads((data_dir / 'frame-index.json').read_text(encoding='utf-8'))}
analysts = {}
for relative in ['work/investigators/research-analyst/wgn-still-review-2026-12-25/observations.json', 'work/investigators/research_analyst/wttw-still-review-2026-12-25/observations.json']:
    analysts.update({r['frame_id']:r for r in json.loads((root / relative).read_text(encoding='utf-8'))['rows']})
human = runpy.run_path(str(data_dir / 'render_inventory.py'))['human']
report = (root / 'reports/media/visual-inventory-2026-12-25.md').read_text(encoding='utf-8')
with (data_dir / 'observations-draft.csv').open(encoding='utf-8',newline='') as handle:
    flat_rows = {r['frame_id']:r for r in csv.DictReader(handle)}
changes, problems = [], []
fields = ['observations','objects','interpretations','confidence','confidence_reasons','limitations','questions','visible_text','visible_text_details']
for row in data['rows']:
    fid = row['frame_id']; prior = analysts[fid]; evidence = row['evidence']; frame = frame_index[fid]
    for key in fields:
        if row.get(key) != prior.get(key):
            changes.append({'frame_id':fid,'field':key,'before':prior.get(key),'after':row.get(key)})
    for key in ['asset_id','input_asset_id','path','sha256','byte_count','source_id','youtube_seconds']:
        if evidence[key] != frame[key]: problems.append(f'{fid}: evidence {key}')
    image_bytes = (root / evidence['path']).read_bytes()
    if hashlib.sha256(image_bytes).hexdigest() != evidence['sha256'] or len(image_bytes) != evidence['byte_count']:
        problems.append(f'{fid}: native image integrity')
    if json.loads(flat_rows[fid]['analyst_record_json']) != row:
        problems.append(f'{fid}: CSV embedded record')
    block = report.split(f'## {fid}\n',1)[1].split('\n## ',1)[0]
    for key in fields + ['speech_status']:
        if key in row and human(row[key]) not in block: problems.append(f'{fid}: rendered {key}')
counts = {}
for change in changes:
    key = change['frame_id'].split('-')[0] + ':' + change['field']
    counts[key] = counts.get(key,0) + 1
distinct_changes = [change for change in changes if not (change['frame_id'].startswith('WGN-') and change['field'] in ('limitations','visible_text_details'))]
print(json.dumps({'row_count':len(data['rows']),'csv_count':len(flat_rows),'native_image_hashes_rechecked':len(data['rows']),'problems':problems,'changed_field_counts':counts,'other_changes':distinct_changes},ensure_ascii=False))
