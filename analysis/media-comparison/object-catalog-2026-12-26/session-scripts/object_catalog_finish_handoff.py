from object_catalog_common import *
import shutil
scratch=ROOT/'work/investigators/reviewing_investigator/objects-handoff-2026-12-31'
assessment=d.load_json(scratch/'final-milestone-assessment.json')
assert assessment['decision'] in ['continue','accepted','accepted_with_limits','narrow']
destination=OUT/'packets/handoff-review';shutil.copytree(scratch,destination,dirs_exist_ok=False)
basis=d.load_json(OUT/'final-review-basis.json');rvwid=ds._id('reviews')
def retained(path,n):return {'alias':'project','relative_path':f'reports/findings/reviews/artifacts/{rvwid}/{n:03}-{Path(path).name}','access_limit':'Owner and selected reviewers'}
target={'kind':'milestone_document','milestone':'review','document':basis['document']['file'],**{k:basis['document'][k] for k in ['sha256','byte_count']},'reviewed_copy':retained(basis['document']['file']['relative_path'],0),'basis_records':[{'id':r['id'],'revision':r['revision']} for r in basis['basis_records']],'basis_files':[]}
assert d.hash_file(ds.resolve(target['document']))=={k:target[k] for k in ['sha256','byte_count']}
for n,f in enumerate(basis['basis_files'],1):
 assert d.hash_file(ds.resolve(f['file']))=={k:f[k] for k in ['sha256','byte_count']}
 target['basis_files'].append({**f,'reviewed_copy':retained(f['file']['relative_path'],n)})
records=ds.records()
for r in basis['basis_records']:
 current=records[r['id']][1];assert current['revision']==r['revision'] and d.record_hash(current)==r['sha256']
review=d.sidecar('reviews',rvwid,actor='/root',review_type='milestone',target=target,author_identity='/root',author_type='AI Lead Investigator',reviewer_identity='/root/objects_handoff_review',reviewer_type='Actual separate AI generalist final handoff reviewer; relies on prior accepted evidence reviews',reviewer_instance='/root/objects_handoff_review',preferred_theory_exposure='not_blind; final scope/administrative review with full saved report and previous reviewer assessments',exposure_rationale='This distinct final reviewer read current notes and fixed basis, checked their state and relied explicitly on actual /root/objects_resumed_review pixel/text reviews RVW0018–0023 and saved final-basis check. It does not claim its own fresh pixel/source inspection, blind listening, specialist credentials or historical corroboration.',evidence_inspected=[{'path':'analysis/media-comparison/object-catalog-2026-12-26/packets/handoff-review/final-milestone-assessment.json',**d.hash_file(destination/'final-milestone-assessment.json')},{'path':'analysis/media-comparison/object-catalog-2026-12-26/final-review-basis.json',**d.hash_file(OUT/'final-review-basis.json')},{'path':'analysis/media-comparison/object-catalog-2026-12-26/packets/resumed-reviewer/final-basis-check.json',**d.hash_file(OUT/'packets/resumed-reviewer/final-basis-check.json')}],findings=assessment,unresolved_specialist_questions=['No new specialist or factual source review by final handoff reviewer. Existing bounded visual/text review limits remain; original artifact cause, material/manufacture/retail, identity and mechanism are unresolved. Final exact-byte protection is command-owned and separate.'],reviewed_at=assessment.get('reviewed_at',assessment.get('created_at',d.utcnow())),decision=assessment['decision'],superseded_review_id='RVW-0017')
apply('Publish actual distinct final handoff review relying on preserved accepted visual/text assessments; no manufactured reviewer continuity',[create('reviews',review)])
shutil.copy2(Path(__file__),OUT/'session-scripts'/Path(__file__).name)
print(json.dumps({'review_id':rvwid,'ready_for_close':True}))
