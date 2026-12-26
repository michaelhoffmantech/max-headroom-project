from fbi_comparison_session import *
ids=d.load_json(OUT/'assignment-ids.json')
old=ds.records()[ids['cycles']][1]
newid=ds._id('cycles')
new=d.sidecar('cycles',newid,**{k:v for k,v in old.items() if k not in {'schema_version','id','revision','actor','created_at','unknowns','plan','frozen_at','frozen_plan_sha256'}})
new['dependencies']=[{'id':'TASK-0009','note':'Existing records inventory is available; TASK-0013 tracks the outcome and is not a prerequisite'}]
new['search_ids']=[]
new['limitations'].append('CYC-0003 was frozen before retrieval but preflight blocked because its dependency mistakenly named its own unfinished output task. No PDF content was inspected. This replacement plan retains alternatives after acquisition, before any content test; retrieval remains logged under CYC-0003.')
apply('Retain blocked prospective plan; correct self-dependent prerequisite through a fresh cycle without changing frozen history',[dict(op='retire',entity_type='cycles',id=old['id'],expected_revision=old['revision'],fields={'limitations':old['limitations']+['Preflight blocked before inspection: TASK-0013 is outcome work, not a prerequisite. Replaced by '+newid+' with existing completed records inventory dependency.'],'result':'No test performed; dependency-planning correction only'}),create('cycles',new)])
ids['blocked_cycle']=old['id'];ids['cycles']=newid;save('assignment-ids.json',ids)
save('analysis-start-result.json',ds.start_analysis(newid))
print(json.dumps(ids))
