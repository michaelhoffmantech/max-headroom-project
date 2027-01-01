from pathlib import Path
import sys,json,copy,urllib.request,datetime
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import dossier as d
ds=d.Dataset(ROOT)
OUT=ROOT/'analysis/records/fbi-release-comparison-2026-12-26'
OUT.mkdir(parents=True,exist_ok=True)
def save(name,obj):
    (OUT/name).write_bytes(d.json_bytes(obj))
def row(entity,identifier,**kw):
    r={k:({} if k in d.OBJECT_CELLS else [] if k.endswith('_json') else 'unknown') for k in d.HEADERS[entity]}
    r.update(id=identifier,revision=1,retired=False,legacy_aliases_json=[],unknowns_json={})
    r.update(kw)
    for k,v in r.items():
        if isinstance(v,str) and v in d.UNKNOWN:r['unknowns_json'][k]='Not established for this bounded comparison.'
    return r
def create(entity,r):return dict(op='create',entity_type=entity,id=r['id'],fields=r)
def update(entity,identifier,**fields):return dict(op='update',entity_type=entity,id=identifier,expected_revision=ds.records()[identifier][1]['revision'],fields=fields)
def apply(reason,ops):
    c=dict(schema_version=1,actor='/root',reason=reason,expected_dataset_manifest=ds.manifest(),operations=ops)
    save('latest-proposed-change.json',c)
    result=ds.apply(c)
    print(json.dumps({k:result.get(k) for k in ['status','changed_ids','transaction_id']}))
def prepare():
    records=ds.records()
    save('bootstrap-records.json',{k:[r for e,r in records.values() if e==k] for k in d.FIELDS})
    for entity in d.FIELDS:
        print(entity,[(r['id'],r.get('status',r.get('title',r.get('proposition',r.get('event',r.get('question','')))))) for e,r in records.values() if e==entity])
    ids={e:ds._id(e) for e in ['sources','cycles','sessions','tasks']};save('assignment-ids.json',ids)
    src=row('sources',ids['sources'],creator='Federal Bureau of Investigation, FBI Vault',title='Max Headroom Incident on November 22, 1987 — official Vault PDF',
      event_date='1987-11-22',access_date=datetime.date.today().isoformat(),
      date_precision_json={'publication_date':{'precision':'unknown','basis':'Vault posting date not established'},'event_date':{'precision':'day','basis':'Catalog subject date; records may have later administrative dates'}},
      source_locator='https://vault.fbi.gov/max-headroom-incident-on-november-22-1987/max-headroom-incident-on-november-22-1987-final/at_download/file',source_type='Agency-hosted released records PDF',
      account_status_json={'firsthand':'mixed','retrospective':'mixed','limits':'Agency document copy; historical record content not yet inspected in this comparison'},
      retrieval_status='not_attempted',inspection_json={'text':'Previous public discovery saw catalog/indexed excerpts, not complete pages','linked_media':'Not applicable; no linked recording inspected','underlying_records':'Uninspected PDF pages; Q1 and prints unavailable','limits':'Catalog previously reports six pages; must verify after protected acquisition'},
      completeness='unknown',restrictions='Owner and selected reviewers; no external publication',provenance_limits='Official-host provenance to be documented; release history, completeness and relationship to retained MuckRock copy require comparison. Prior discovery exposed report identifiers and indexed excerpts; not blind.')
    actions=[{'owner':'AI Lead and reviewer','output':'Complete protected official-versus-retained FBI page comparison','dependencies':['Official PDF intake and confirmed backup','Prospective cycle']},{'owner':'AI Lead and analyst','output':'Continue bounded mask feature and dated-product checks','dependencies':['Stable diagnostic video features','Protected suitable inputs']},{'owner':'Owner, assisted by AI Lead','output':'Consider targeted retrieval of specifically identified missing agency records','dependencies':['Comparison identifies a useful gap','Owner authorization for any contact or fees']}]
    session=d.sidecar('sessions',ids['sessions'],actor='/root',current_milestone='Official FBI release comparison',current_question='Does the agency-hosted release add, omit or alter records compared with retained third-party copies?',started_at=d.utcnow(),findings=[],completed_task_outputs=[],disagreements=[],gaps=['Completeness and page relationship uninspected'],hypothesis_changes=[],next_actions=actions,waits=[],deferred_branches=['Suspect attribution and RF mechanism require other evidence'],closed_branches=[],stopping_condition='All pages crosswalked with independent review and protected handoff',reopening_condition='New agency pages, clearer scans or discrepancy evidence',intended_state='active')
    task=row('tasks',ids['tasks'],question=session['current_question'],owner='AI Lead with Research Analyst and separate Reviewing Investigator',priority='P1',dependencies_json=[{'id':'TASK-0009'}],method='Freeze alternatives; acquire/register/protect official PDF; visually compare every page to AST-0011 and release context AST-0012; exact crosswalk, image/text/redaction and missing-record checks; separate review',expected_output='Page-by-page comparison report and reproducible manifest',completion_condition='Every page accounted for; factual readings checked; substantive versus packaging differences distinguished; separate review and final preservation',effort_timebox='One bounded session; reassess on inaccessible or illegible pages',external_wait='None for public PDF retrieval',status='active',result='Authorized comparison begun; not yet performed',next_action='Protected acquisition and page comparison',reopening_condition='New or clearer official records or discrepancy')
    cycle=d.sidecar('cycles',ids['cycles'],actor='/root',question=session['current_question'],alternatives=['Same five substantive records plus administrative or blank page','Substantive added or omitted records, changed wording/redactions or other document differences','Apparent differences caused by scanning, ordering, cropping or legibility; historical relationship unresolved'],necessary_conditions=['Exact downloaded and retained originals unchanged and protected','Complete visual page inspection rather than OCR-only comparison'],predictions=['Same-content alternative predicts one-to-one matching record pages and administrative explanation for unmatched pages','Substantive difference predicts legible unmatched content or changed visible wording/redaction coverage','Scan alternative predicts matching identifiers and text despite pixel/layout differences'],evidence_needs=['Agency-hosted PDF and acquisition headers','AST-0011 five-page lab package and AST-0012 five-page release letter','Existing source/release context'],dependencies=[{'id':ids['tasks']}],expected_output='Reviewed page crosswalk, differences/gaps report and retained processing manifest',timebox='One session; stop with named access/legibility limits if unresolved',planned_by='/root',search_ids=[],input_assets=[],input_claims=[],method={},limitations=['Prior indexed excerpts and existing dossier exposed; no blind novelty claim','Official host does not establish complete case file','Do not infer missing records destroyed or that Q1 matches online videos'],strongest_alternative='Any extra page may be administrative; any apparent text difference may be scanning',source_dependence='Potential copies of same released documents, not independent historical corroboration',hidden_assumptions=['Equal content is not equal scan bytes or a full custody chain'],reversal_evidence=['An unmatched substantive page or legible discrepancy'],hypothesis_changes=[],finding_ids=[],stopping_condition='Every page crosswalked or specifically unresolved',reopening_condition='Additional or clearer records',state='planned')
    apply('Owner-authorized prospective official FBI release comparison; prior discovery exposure disclosed',[create('sources',src),create('sessions',session),create('tasks',task),create('cycles',cycle)])
if __name__=='__main__':prepare()
