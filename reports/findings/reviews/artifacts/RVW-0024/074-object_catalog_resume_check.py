from object_catalog_common import *
cycle=ds.records()['CYC-0005'][1]
ds._cycle_inputs_verified(cycle)
checked=[]
for name in ['object-catalog-survey-retry-2026-12-26','object-catalog-dense-2026-12-26','object-catalog-extra-2026-12-26']:
 path=ROOT/'derived/frames'/name/'manifest.json';m=d.load_json(path)
 for s in m['sets']:
  for f in s['frames']:
   assert d.hash_file(ROOT/f['native_png'])=={k:f[k] for k in ['sha256','byte_count']}
  for c in s['contact_sheets']:
   assert d.hash_file(ROOT/c['path'])=={k:c[k] for k in ['sha256','byte_count']}
 checked.append({'manifest':path.relative_to(ROOT).as_posix(),**d.hash_file(path),'frames':sum(len(s['frames']) for s in m['sets']),'contacts':sum(len(s['contact_sheets']) for s in m['sets'])})
save('resumption-check-2026-12-31.json',{'checked_at':d.utcnow(),'cycle':'CYC-0005','session':'SES-0009','inputs_verified':True,'manifests':checked,'notes':'Resume interrupted authorized session; Dec26 extraction/inspection dates retained; new work dated actualDec31. No fresh acquisition or backdated start.'})
print(json.dumps({'inputs_verified':True,'frames':sum(x['frames'] for x in checked),'contacts':sum(x['contacts'] for x in checked)}))
