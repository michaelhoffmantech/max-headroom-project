from object_catalog_common import *
import csv,shutil,collections
oldpath=ROOT/'work/investigators/research_analyst/object-catalog-2026-12-26/object-catalog-consolidated.json'
c=d.load_json(oldpath);new=d.load_json(ROOT/'work/investigators/research_analyst/objects-resumed-2026-12-31/updated-observations.json')
review=ROOT/'work/investigators/reviewing_investigator/objects-resumed-2026-12-31/visual-observations-frozen.md'
for role,folder,name in [('research_analyst','object-catalog-2026-12-26','prior-consolidation'),('research_analyst','wttw-object-survey-2026-12-26','prior-wttw-survey'),('reviewing_investigator','object-catalog-2026-12-26','prior-review-incomplete'),('research_analyst','objects-resumed-2026-12-31','resumed-analyst'),('reviewing_investigator','objects-resumed-2026-12-31','resumed-reviewer')]:
 source=ROOT/'work/investigators'/role/folder;dest=OUT/'packets'/name
 if source.exists():shutil.copytree(source,dest,dirs_exist_ok=True)
manifests=[];frames=[]
for name in ['object-catalog-survey-retry-2026-12-26','object-catalog-dense-2026-12-26','object-catalog-extra-2026-12-26','object-catalog-resumed-2026-12-31']:
 path=ROOT/'derived/frames'/name/'manifest.json';m=d.load_json(path)
 manifests.append({'path':path.relative_to(ROOT).as_posix(),**d.hash_file(path),'sets':[{k:s[k] for k in ['label','asset','window','frame_count','max_observed_sample_gap_seconds']} for s in m['sets']]})
 for s in m['sets']:
  for f in s['frames']:
   assert d.hash_file(ROOT/f['native_png'])=={k:f[k] for k in ['sha256','byte_count']}
   frames.append({**f,'manifest_path':path.relative_to(ROOT).as_posix(),'set_label':s['label'],'source_revision':4,'time_base':'Original input video decoded PTS seconds; not broadcast clock'})
unique=collections.defaultdict(set)
for f in frames:unique[f['input_asset_id']].add(round(f['source_pts_seconds'],6))
save('new-frame-index.json',{'created_at':d.utcnow(),'sample_entries':len(frames),'unique_source_pts_counts':{k:len(v) for k,v in unique.items()},'duplicate_note':'Repeated frames across extraction sets are aliases, not new evidence/captures. PTS equality rounded to6decimals for counting only; original recorded values retained.','frames':frames})
byid={f['frame_id']:f for f in frames}
keymap={'can-like-cylinder':'can-shaped-cylinder','hand-covering-forms':'hand-covering-candidate','final-handled-item':'handled-item','patterned-garment-and-scene':'patterned-garment','backdrop':'banded-backdrop','transient-crescent':'distortion-associated-crescent','mixed-return-transition':'dark-field'}
groups={o['provisional_key']:copy.deepcopy(o) for o in c['catalog']}
for key,label,category,question in [('can-shaped-cylinder','Can-shaped cylindrical container','intrusion-scene','Do any adjacent less-processed frames resolve stable lettering, graphics, rim/opening geometry or scale? No brand from a transcript.'),('hand-covering-candidate','Glove-like / soft held form or overlapping hands','unresolved-scene-or-image','Can a separate palm/cuff/seam be tracked without distortion; is a covering held or worn?'),('distortion-associated-crescent','Transient curved shape during image-wide deformation','image-artifact-associated-unresolved','Does a less-processed copy separate an object from severe picture deformation? No physical-prop identity established.')]:
 groups[key]={'provisional_key':key,'category':category,'label':label,'descriptive_features':'See dense visual supplement below','research_question':question,'occurrences':[],'prior_labels':[]}
for o in new['observations']:
 key=keymap[o['label']];g=groups[key];g.setdefault('dense_visual_supplements',[]).append(copy.deepcopy(o))
 for f in o['evidence']:
  g['occurrences'].append({'frame_id':f['frame_id'],'source_id':f['source_id'],'source_revision':4,'input_asset_id':f['input_asset_id'],'path':f['native_png'],'sha256':f['sha256'],'file_relative_pts_seconds':f['source_pts_seconds'],'time_base':'Source video decoded PTS seconds','basis':'Resumed actual analyst native/dense inspection','confidence':o['confidence']})
 if key in ['can-shaped-cylinder','hand-covering-candidate','distortion-associated-crescent']:g['descriptive_features']=o['observation']
 # Body/second-figure late framing shares these specific samples, without asserting identity linkage.
 if key=='patterned-garment':groups['second-figure'].setdefault('dense_visual_supplements',[]).append(copy.deepcopy(o))
priorities={x['key']:x for x in d.load_json(OUT/'lead-ranking-before-search-2026-12-31.json')['leads']}
for n,g in enumerate(groups.values(),1):
 g['catalog_id']=f'VISOBJ-{n:03}';g['scope']='Feature cluster, not counted physical object or unique person/item'
 g['uncertainties']=['Original material/color, maker, dimensions, retailer and location unverified; similarity does not establish same physical item across copies.','Sparse/denser sampled images can omit actions; source restoration/capture/encoding history remains unknown.']
 if g['category'].startswith('incidental'):g['uncertainties']=['Program-context feature excluded from intrusion prop/wardrobe research; no performer or prop identity inferred.']
 if g['category'] in ['image-state','image-artifact','recording-overlay','image-artifact-associated-unresolved']:g['uncertainties']=['Image/copy feature or unresolved distortion-associated shape; no physical scene object, cause or equipment inferred.']
 g['confidence_scope']='Prior occurrence confidences preserved; new supplement confidence applies only to described appearance. No automatic product-identification confidence.'
 if g['provisional_key']=='can-shaped-cylinder':g['current_assessment']='Moderate confidence can-like category; low/unassessed brand, contents, capacity, drinking or physical sameness across moments.'
 elif g['provisional_key']=='hand-covering-candidate':g['current_assessment']='Coherent glove-like/soft-form candidate; exact covering, wearing/holding state and material unresolved.'
 elif g['provisional_key']=='distortion-associated-crescent':g['current_assessment']='Shape co-occurs with abrupt frame-wide warping; physical-prop interpretation unsupported. Cause unresolved.'
 else:g['current_assessment']='Descriptive prior category retained with exact occurrence limits; no new identification.'
 if g['provisional_key']=='banded-backdrop':g['public_research']='SRC-0032/0033 dated disclosed-design controls; no material/product match or retail availability proof.'
 elif g['provisional_key']=='handled-item':g['public_research']='SRC-0034/0035 disclosed flyswatter constructions; required joint/lattice/handle features not resolved; no exact match.'
 elif g['provisional_key'] in ['face-covering','eye-areas']:g['public_research']='Prior licensed-merchandise/collector leads retained as unverified product candidates; this cycle does not identify a maker.'
 else:g['public_research']='No targeted product search warranted without stronger diagnostic features; retained in catalog.'
catalog={'schema_version':1,'created_at':d.utcnow(),'cycle_id':'CYC-0005','task_id':'TASK-0014','session_id':'SES-0009','scope':'Consolidated object-and-feature catalog from all78 prior rows plus new interval/dense observations. Group count is not physical object/participant count.','prior_input':{'asset_id':'AST-0113','revision':1,**d.hash_file(ROOT/'analysis/media-comparison/visual-inventory-2026-12-25/observations.json')},'counts':{'prior_rows':78,'prior_object_array_instances':279,'prior_label_variants':38,'feature_groups':len(groups),'new_sample_entries':len(frames),'unique_new_source_pts':sum(len(v) for v in unique.values())},'catalog':list(groups.values()),'row_crosswalk':c['row_crosswalk'],'new_frame_index':'analysis/media-comparison/object-catalog-2026-12-26/new-frame-index.json','manifests':manifests,'lead_ranking':'lead-ranking-before-search-2026-12-31.json','other_ranking':'packets/resumed-analyst/ranked-features-frozen.json','actual_review_basis':'packets/resumed-reviewer/visual-observations-frozen.md','sampling_limit':'WGN[30,57), WTTW[0,99.265834); survey max interiorgap0.5005s plus selected dense/native windows. Not continuous/everyencodedframe viewing. Some dense windows overlap.','prior_revision_limit':'Prior row source_revision2 retained as historic annotation; new video observations cite unchanged current SRC14/17r4. No prior observation overwritten.','corrections':['After~91s WTTW mixes dark/noise/program-like frames; not uninterrupted darkness through95.5s. No exact historical program-return boundary.','Curved region6.5s kept distortion-associated/unresolved, not distinct physical prop.','Final handled-item shaft zigzags coincide with picture displacement; no manufactured bend/segment inference.'],'limits':['Silent files; no audio, lip reading, words or music assessed','Restored/upscaled WTTW; no new recovered fine detail','No identity, gender, location, motive, original equipment or RF mechanism inference','Patents establish preincident disclosures only, not manufacturing/sale/Chicagostock/incidentuse']}
save('object-catalog.json',catalog)
with (OUT/'object-catalog.csv').open('w',encoding='utf-8',newline='') as f:
 fields=['catalog_id','key','category','label','features','assessment','uncertainties','question','exact_frame_ids','public_research'];writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader()
 for g in groups.values():writer.writerow(dict(catalog_id=g['catalog_id'],key=g['provisional_key'],category=g['category'],label=g['label'],features=g['descriptive_features'],assessment=g['current_assessment'],uncertainties=' | '.join(g['uncertainties']),question=g['research_question'],exact_frame_ids='; '.join(o['frame_id'] for o in g['occurrences']),public_research=g['public_research']))
# Every new frame remains independently addressable via the index, exact source PTS and SHA, including overlaps.
coverage={'created_at':d.utcnow(),'manifests':manifests,'new_entries':len(frames),'unique_source_pts_counts':{k:len(v) for k,v in unique.items()},'prior_rows':78,'prior_rows_crosswalked':len(catalog['row_crosswalk']),'inspection_scope':'Actual prior analysts reviewed22surveycontacts; resumed analyst48dense/resumedcontacts; actual distinct replacementreviewer70contacts plusnativechecks. Exact logs in preserved packets. Reduced samples are not continuous playback.','windows':[]}
for m in manifests:
 for s in m['sets']:coverage['windows'].append(s)
save('coverage.json',coverage)
print(json.dumps({'groups':len(groups),'new_samples':len(frames),'unique_pts':sum(len(v) for v in unique.values()),'catalog_sha256':d.hash_file(OUT/'object-catalog.json')['sha256']}))
