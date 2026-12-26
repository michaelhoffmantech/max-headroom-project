from fbi_comparison_session import *
import shutil
scratch=ROOT/'work/investigators/reviewing_investigator/fbi-release-comparison-2026-12-26'
assessment=d.load_json(scratch/'final-milestone-assessment.json')
assert assessment['decision'] in ['continue','accepted','accepted_with_limits','narrow']
for p in scratch.iterdir():
 if p.is_file():
  target=OUT/'reviewer-packet'/p.name
  if target.exists():assert target.read_bytes()==p.read_bytes(),'Reviewer altered preserved packet'
  else:shutil.copy2(p,target)
ids=d.load_json(OUT/'assignment-ids.json')
basis=d.load_json(OUT/'final-review-basis.json')
rvwid=ds._id('reviews')
def retained(path,n):return {'alias':'project','relative_path':f'reports/findings/reviews/artifacts/{rvwid}/{n:03}-{Path(path).name}','access_limit':'Owner and selected reviewers'}
target={'kind':'milestone_document','milestone':'review','document':basis['document']['file'],**{k:basis['document'][k] for k in ['sha256','byte_count']},'reviewed_copy':retained(basis['document']['file']['relative_path'],0),'basis_records':[{'id':r['id'],'revision':r['revision']} for r in basis['basis_records']],'basis_files':[]}
assert d.hash_file(ds.resolve(target['document']))=={'sha256':target['sha256'],'byte_count':target['byte_count']}
for n,f in enumerate(basis['basis_files'],1):
 assert d.hash_file(ds.resolve(f['file']))=={'sha256':f['sha256'],'byte_count':f['byte_count']}
 target['basis_files'].append({**f,'reviewed_copy':retained(f['file']['relative_path'],n)})
current_records=ds.records()
for r in basis['basis_records']:
 current=current_records[r['id']][1]
 assert current['revision']==r['revision'] and d.record_hash(current)==r['sha256']
review=d.sidecar('reviews',rvwid,actor='/root',review_type='milestone',target=target,author_identity='/root',author_type='AI Lead Investigator',reviewer_identity='/root/fbi_release_review',reviewer_type='Actual separate AI Reviewing Investigator; generalist',reviewer_instance='/root/fbi_release_review',preferred_theory_exposure='not_blind final-milestone review after independently frozen page observations',exposure_rationale='Same actual reviewer as RVW0013–16. Independently inspected16 pages before Lead draft, then checked corrections and fixed claim/finding targets; final stage reads current notes, prior review chains and complete pinned basis. Not a fresh reader, specialist or independent factual corroborator.',evidence_inspected=[{'path':'analysis/records/fbi-release-comparison-2026-12-26/reviewer-packet/final-milestone-assessment.json',**d.hash_file(OUT/'reviewer-packet/final-milestone-assessment.json')},{'path':'analysis/records/fbi-release-comparison-2026-12-26/final-review-basis.json',**d.hash_file(OUT/'final-review-basis.json'),'scope':'183 fixed files including target;323 current records. Exact verification scope in actual reviewer assessment.'}],findings=assessment,unresolved_specialist_questions=['Bounded document comparison needs no RF specialist. Full records completeness, excluded-page identity/custody and mechanism questions remain unresolved. Final session protection checked separately.'],reviewed_at=assessment.get('reviewed_at',assessment.get('created_at',d.utcnow())),decision=assessment['decision'],superseded_review_id='RVW-0012')
apply('Publish actual separate final milestone review for official FBI comparison and current handoff',[create('reviews',review)])
shutil.copy2(Path(__file__),OUT/'session-scripts-original'/Path(__file__).name)
print(json.dumps({'review_id':rvwid,'ready_for_close':True}))
