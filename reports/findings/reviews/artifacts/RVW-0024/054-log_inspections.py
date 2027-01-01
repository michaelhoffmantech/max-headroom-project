import json, hashlib
from pathlib import Path
from datetime import datetime, timezone
root=Path('C:/dev/max-headroom-project')
out=root/'work/investigators/reviewing_investigator/objects-resumed-2026-12-31'
names=['object-catalog-survey-retry-2026-12-26','object-catalog-dense-2026-12-26','object-catalog-extra-2026-12-26','object-catalog-resumed-2026-12-31']
natives={names[0]:{'wgn':[15],'wttw':[112,48,67,147,158,170,14,1,194]},names[1]:{'wttw-final':[29,91],'wttw-return':[33],'wttw-start':[18]},names[2]:{'wgn-start':[6],'wgn-end':[10]},names[3]:{'wttw-crescent':[18,19],'wttw-hand-early':[11],'wttw-terminal':[6],'wgn-terminal':[3]}}
def digest(p):
 b=(root/p).read_bytes();return {'path':p,'sha256':hashlib.sha256(b).hexdigest(),'byte_count':len(b)}
contacts=[];native=[];manifests=[]
for name in names:
 p=f'derived/frames/{name}/manifest.json';m=json.loads((root/p).read_text());manifests.append(digest(p))
 for s in m['sets']:
  for c in s['contact_sheets']:
   d=digest(c['path']);d.update(inspected='Displayed contact sheet; reduced panel images, not individual native inspection',manifest_sha256=c['sha256'],matches=d['sha256']==c['sha256'],frame_ids=c['frame_ids']);contacts.append(d)
  for i in natives.get(name,{}).get(s['label'],[]):
   f=s['frames'][i-1];d=digest(f['native_png']);d.update(inspected='Individually displayed native PNG',manifest_sha256=f['sha256'],matches=d['sha256']==f['sha256'],frame_id=f['frame_id'],source_pts_seconds=f['source_pts_seconds'],input_asset_id=f['input_asset_id'],input_sha256=f['input_sha256'],source_id=f['source_id']);native.append(d)
packet={'reviewer_instance':'/root/objects_resumed_review','recorded_at':datetime.now(timezone.utc).isoformat(),'preferred_wording_exposure':'Read prior reviewer initial observations and category assignment before own displays; new Lead catalog/ranking not read before visual freeze','method':'tools.view_image displays; no audio or continuous playback; hashes recomputed from displayed files, not authentication','contact_count':len(contacts),'native_count':len(native),'manifests':manifests,'contacts':contacts,'native_frames':native,'frozen_observations':digest(str((out/'visual-observations-frozen.md').relative_to(root)).replace('\\','/'))}
(out/'inspection-log.json').write_text(json.dumps(packet,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'contacts':len(contacts),'native':len(native),'all_hashes_match':all(d['matches'] for d in contacts+native),'freeze':packet['frozen_observations']}))
