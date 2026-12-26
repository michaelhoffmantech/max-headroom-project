from fbi_comparison_session import *
a=d.load_json(ROOT/'derived/frames/fbi-release-comparison-2026-12-26/manifest.json')
b=d.load_json(ROOT/'work/fbi-page-render-reproduction-2026-12-26/manifest.json')
checks=[]
for x,y in zip(a['items'],b['items']):
 assert x['asset_id']==y['asset_id'] and x['input_sha256']==y['input_sha256']
 for p,q in zip(x['pages'],y['pages']):
  match=p['render_hash']==q['render_hash'] and p['embedded_text_hash']==q['embedded_text_hash']
  checks.append({'asset':x['asset_id'],'page':p['number'],'render_and_text_byte_identical':match})
assert len(checks)==16 and all(c['render_and_text_byte_identical'] for c in checks)
result={'checked_at':d.utcnow(),'method':'Re-render all16 original PDF pages into a new work directory using the retained script, compare SHA256/bytecounts for all PNGs and auxiliary embedded-text files','checks':checks,'all_passed':True}
(ROOT/'work/fbi-page-render-reproduction-2026-12-26/reproduction-check.json').write_bytes(d.json_bytes(result))
print(json.dumps({'all_passed':True,'pages':len(checks)}))
