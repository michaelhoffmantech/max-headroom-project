from pathlib import Path
import json,hashlib
root=Path('C:/dev/max-headroom-project')
base=root/'analysis/media-comparison/object-catalog-2026-12-26'
c=json.loads((base/'object-catalog.json').read_text())
old=json.loads((root/'analysis/media-comparison/visual-inventory-2026-12-25/observations.json').read_text())['rows']
idx={r['frame_id']:r for r in c['row_crosswalk']}
fields={'objects':'prior_objects','observations':'prior_observations','interpretations':'prior_interpretations','confidence':'prior_confidence','questions':'prior_questions','limitations':'prior_limitations','visible_text':'prior_visible_text','inspection':'prior_inspection'}
discrepancies=[]
for r in old:
 x=idx.get(r['frame_id'])
 if x is None: discrepancies.append([r['frame_id'],'missing']);continue
 for a,b in fields.items():
  val=r.get(a,r.get('youtube_seconds',r.get('evidence_locator',{}).get('file_seconds')) if a=='file_relative_seconds' else None)
  if val!=x[b]:discrepancies.append([r['frame_id'],a,val,x[b]])
 for a,b in [('file_relative_seconds','file_relative_pts_seconds'),('source_id','source_id'),('source_revision','source_revision'),('asset_id','asset_id')]:
  val=r.get(a,r.get('youtube_seconds',r.get('evidence_locator',{}).get('file_seconds')) if a=='file_relative_seconds' else None)
  if val!=x[b]:discrepancies.append([r['frame_id'],a,val,x[b]])
 if r['evidence']['sha256']!=x['sha256']:discrepancies.append([r['frame_id'],'hash'])
frames=[]
for name in ['object-catalog-survey-retry-2026-12-26','object-catalog-dense-2026-12-26','object-catalog-extra-2026-12-26','object-catalog-resumed-2026-12-31']:
 frames.extend(f for s in json.loads((root/'derived/frames'/name/'manifest.json').read_text())['sets'] for f in s['frames'])
result={'reviewer_instance':'/root/objects_resumed_review','scope':'Read-only metadata/crosswalk equality, not a repeat inspection of prior78 PNGs or decoded video','catalog_sha256':hashlib.sha256((base/'object-catalog.json').read_bytes()).hexdigest(),'prior_rows':len(old),'crosswalk_rows':len(idx),'prior_object_instances':sum(len(r['objects']) for r in old),'feature_groups':len(c['catalog']),'new_frame_entries_from_manifests':len(frames),'unique_asset_pts':len({(f['input_asset_id'],f['source_pts_seconds']) for f in frames}),'crosswalk_discrepancies':discrepancies}
(root/'work/investigators/reviewing_investigator/objects-resumed-2026-12-31/catalog-check.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
