from object_catalog_common import *
import shutil
previous=d.load_json(ROOT/'reports/findings/reviews/RVW-0017.json')['target']
files={x['file']['relative_path'] for x in previous['basis_files']}
document='reports/milestones/delivery-review.md'
files.update(['docs/STATUS.md','reports/media/object-and-scene-catalog-2026-12-31.md','reports/milestones/workstreams.md','docs/DECISIONS.md','INVESTIGATION_PLAN.md'])
for path in OUT.rglob('*'):
 if path.is_file() and '__pycache__' not in path.parts and path.name not in ['assignment-ids.json','final-review-basis.json']:
  files.add(path.relative_to(ROOT).as_posix())
for name in ['object-catalog-survey-retry-2026-12-26','object-catalog-dense-2026-12-26','object-catalog-extra-2026-12-26','object-catalog-resumed-2026-12-31']:
 m=d.load_json(ROOT/'derived/frames'/name/'manifest.json');files.add('derived/frames/'+name+'/manifest.json')
 for s in m['sets']:
  files.add(str(Path(s['frames'][0]['native_png']).parent/'ffmpeg.log').replace('\\','/'))
  for c in s['contact_sheets']:files.add(c['path'])
review=d.load_json(OUT/'packets/resumed-reviewer/inspection-log.json')
# Native-evidence coverage is in the registered bundle/index; pin all individual natives cited in report and reviewer log without duplicating every non-relied-on sample.
catalog=d.load_json(OUT/'object-catalog.json')
for g in catalog['catalog']:
 for o in g.get('dense_visual_supplements',[]):
  for f in o['evidence']:files.add(f['native_png'])
for s in d.load_json(OUT/'public-source-snapshots.json'):
 asset=ds.records()[s['asset_id']][1];files.add(ds.resolve(asset['storage']).relative_to(ROOT).as_posix());files.add('evidence/metadata/backups/'+s['receipt_id']+'.json')
for p in (ROOT/'work').glob('object_catalog_*.py'):
 target=OUT/'session-scripts'/p.name;shutil.copy2(p,target);files.add(target.relative_to(ROOT).as_posix())
files.discard(document)
ref=lambda p:{'alias':'project','relative_path':p,'access_limit':'Owner and selected reviewers'}
records=ds.records()
basis={'created_at':d.utcnow(),'document':{'file':ref(document),**d.hash_file(ROOT/document)},'basis_files':[{'file':ref(p),**d.hash_file(ROOT/p)} for p in sorted(files)],'basis_records':[{'id':r['id'],'revision':r['revision'],'sha256':d.record_hash(r)} for e,r in records.values() if e not in ['sessions','backups','changes']]}
save('final-review-basis.json',basis)
print(json.dumps({'files_including_target':len(files)+1,'records':len(basis['basis_records']),'path':str(OUT/'final-review-basis.json')}))
