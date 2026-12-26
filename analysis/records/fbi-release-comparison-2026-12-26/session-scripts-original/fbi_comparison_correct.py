from fbi_comparison_session import *
ids=d.load_json(OUT/'assignment-ids.json');records=ds.records()
src=records[ids['sources']][1]
account=dict(src['account_status_json']);account['limits']='Released agency-generated administrative/laboratory records; all six PDF pages visually inspected as copies. No original historical paper, Q1 tape, prints or full case file inspected.'
ops=[update('sources',src['id'],account_status_json=account)]
newrev=src['revision']+1
for identifier in ids['claims']:
 c=records[identifier][1];evs=copy.deepcopy(c['supporting_evidence_json'])
 for ev in evs:
  if ev['source_id']==src['id']:ev['source_revision']=newrev
 ops.append(update('claims',identifier,supporting_evidence_json=evs))
f=records[ids['finding']][1];evs=copy.deepcopy(f['evidence'])
for ev in evs:
 if ev['source_id']==src['id']:ev['source_revision']=newrev
evs.append({'source_id':'SRC-0019','source_revision':3,'asset_id':'AST-0012','locator':{'kind':'page','value':'1–5; particularly p1 request number/date and checked first prior-release paragraph; p1–2 unchecked alternatives','precision':'Physical PDF page numbers; complete160dpi page inspection','description':'December13,2023 letter for1612675-000 and separate release/checkbox context'},'role':'Supports distinction between official deletion-sheet processing request and retained2023 response; qualified possible additional records only','limits':'Third-party letter copy; no basis to assign official sheet to this request or treat generic/unselected clauses as determinations'})
ops.append(update('findings',f['id'],claims=[{'id':identifier,'revision':records[identifier][1]['revision']+1} for identifier in ids['claims']],evidence=evs))
apply('Apply separate reviewer traceability corrections: actual source-inspection account scope and complete release-letter finding basis',ops)
print(json.dumps({i:{'revision':ds.records()[i][1]['revision'],'record_sha256':d.record_hash(ds.records()[i][1])} for i in [src['id'],*ids['claims'],f['id']]}))
