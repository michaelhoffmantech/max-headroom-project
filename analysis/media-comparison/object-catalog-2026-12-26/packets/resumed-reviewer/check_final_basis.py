from pathlib import Path
import json,sys,hashlib
from datetime import datetime,timezone,timedelta
root=Path('C:/dev/max-headroom-project');sys.path.insert(0,str(root))
from tools.dossier import Dataset,record_hash
out=root/'work/investigators/reviewing_investigator/objects-resumed-2026-12-31'
base=root/'analysis/media-comparison/object-catalog-2026-12-26'
def h(p):
 b=p.read_bytes();return {'sha256':hashlib.sha256(b).hexdigest(),'byte_count':len(b)}
basis=json.loads((base/'final-review-basis.json').read_text())
files=[basis['document']]+basis['basis_files'];file_errors=[]
for x in files:
 p=root/x['file']['relative_path']
 if not p.exists():file_errors.append({'path':str(p),'error':'missing'});continue
 actual=h(p)
 if any(actual[k]!=x[k] for k in actual):file_errors.append({'path':str(p),'actual':actual,'expected':x})
records=Dataset(root).records();record_errors=[]
for x in basis['basis_records']:
 r=records.get(x['id'])
 if not r:record_errors.append({'id':x['id'],'error':'missing'});continue
 if r[1]['revision']!=x['revision'] or record_hash(r[1])!=x['sha256']:record_errors.append({'id':x['id'],'revision':r[1]['revision'],'sha256':record_hash(r[1])})
frames=[];contacts=[];frame_errors=[]
for n in ['object-catalog-survey-retry-2026-12-26','object-catalog-dense-2026-12-26','object-catalog-extra-2026-12-26','object-catalog-resumed-2026-12-31']:
 m=json.loads((root/'derived/frames'/n/'manifest.json').read_text())
 for s in m['sets']:
  for f in s['frames']:
   frames.append(f);actual=h(root/f['native_png'])
   if any(actual[k]!=f[k] for k in actual):frame_errors.append({'frame_id':f['frame_id'],'actual':actual})
  for c in s['contact_sheets']:
   contacts.append(c);actual=h(root/c['path'])
   if any(actual[k]!=c[k] for k in actual):frame_errors.append({'path':c['path'],'actual':actual})
chg=json.loads((root/'evidence/metadata/changes/CHG-0106.json').read_text())
cycle_op=next(o for o in chg['operations'] if o.get('proposed',{}).get('id')=='CYC-0005')
cycprev=cycle_op['previous'];cycnew=cycle_op['proposed']
changedkeys=[k for k in set(cycprev)|set(cycnew) if cycprev.get(k)!=cycnew.get(k)]
rvws=[];review_basis_errors=[]
for i in range(18,24):
 r=records[f'RVW-{i:04}'][1]
 for b in r['reviewed_basis']:
  rr=records[b['id']][1]
  if rr['revision']!=b['revision'] or record_hash(rr)!=b['sha256']:review_basis_errors.append({'review':r['id'],'ref':b})
 rvws.append({k:r[k] for k in ['id','revision','target','review_type','decision','reviewer_instance','preferred_theory_exposure']})
raw=(root/'work/object-catalog-records-validation.json').read_bytes()
v=json.loads(raw.decode('utf-16') if raw[:2] in [b'\xff\xfe',b'\xfe\xff'] else raw.decode('utf-8-sig'))
repros=[]
for n in ['cylinder','backdrop']:
 p=base/(n+'-reproduction-check.json');r=json.loads(p.read_text());destination=Path(r['command'][-1]);actual=h(destination)
 repros.append({'record':str(p.relative_to(root)),'record_sha256':h(p)['sha256'],'expected':r['expected'],'logged_actual':r['actual'],'output_actual_now':actual,'output_matches':actual==r['expected'],'independently_rerun':False})
result={'reviewer_instance':'/root/objects_resumed_review','checked_at_utc':datetime.now(timezone.utc).isoformat(),'checked_at_chicago':datetime.now(timezone(timedelta(hours=-6))).isoformat(),'target':basis['document'],'basis_manifest':h(base/'final-review-basis.json'),'basis_files_including_target':len(files),'basis_file_errors':file_errors,'basis_records':len(basis['basis_records']),'basis_record_errors':record_errors,'native_png_entries':len(frames),'unique_input_pts':len({(f['input_asset_id'],f['source_pts_seconds']) for f in frames}),'contact_pngs':len(contacts),'frame_or_contact_hash_errors':frame_errors,'cycle_transition':{'from_revision':cycprev['revision'],'to_revision':cycnew['revision'],'from_state':cycprev['state'],'to_state':cycnew['state'],'changed_keys':sorted(changedkeys),'state_revision_only':set(changedkeys)=={'state','revision'},'frozen_plan_sha256':cycnew['frozen_plan_sha256']},'reviews':rvws,'review_basis_errors':review_basis_errors,'task14':records['TASK-0014'][1],'session9':records['SES-0009'][1],'validation_log':{'path':'work/object-catalog-records-validation.json','bytes':h(root/'work/object-catalog-records-validation.json'),'command':v.get('command'),'status':v.get('status'),'checks':v.get('checks'),'blockers':v.get('blockers'),'errors':v.get('errors'),'readiness':v.get('readiness'),'rerun':False},'reproduction_checks':repros,'inspection_limit':'This is byte/record comparison, not fresh pixel interpretation or independent reproduction execution. Source visual/text review remains bounded by earlier own logs; historical source reviews inherited.'}
(out/'final-basis-check.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k not in ['task14','session9','reviews']},ensure_ascii=True))
