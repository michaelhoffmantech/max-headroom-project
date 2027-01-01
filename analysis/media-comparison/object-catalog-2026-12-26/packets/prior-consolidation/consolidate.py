"""Metadata-only consolidation of AST-0113; no image decoding or web queries."""
import json, hashlib, datetime, platform
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
SRC=ROOT/'analysis/media-comparison/visual-inventory-2026-12-25/observations.json'
raw=SRC.read_bytes(); data=json.loads(raw)
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
# These are provisional feature clusters, not assertions of physical identity.
definitions=[
('face-covering','intrusion-scene','Pale angular face/head covering with swept ridged top','Paired dark eye regions; projecting nose, angular cheek/chin and mouth relief; pale tall swept/ridged top.','Compare outline, ridge arrangement, ear relief and mouth boundary with dated packaging/catalog photos; preserve pose/smear alternatives.'),
('eye-areas','intrusion-scene','Paired dark eye areas / eyewear candidate','Two dark lens-like shapes joined over nose region; light rims in WGN descriptions.','Can separate eyewear versus integrated covering be resolved? No manufacturer from general sunglasses resemblance.'),
('outer-garment','intrusion-scene','Lapelled outer garment and pale collar','Brown/orange/tan/pink casts; broad shoulders/lapel-like edges and pale triangular collar.','Which seam/lapel/collar features survive source processing? No fabric, brand or store attribution.'),
('neck-strip','intrusion-scene','Dark necktie-like strip','Narrow dark central strip beneath pale collar, particularly clear prior WTTW-029.','Is full silhouette stable in denser views? Generic garment likely has weak public-source discrimination.'),
('banded-backdrop','intrusion-scene','Alternating light/dark banded background','Parallel broad bands varying orientation; angular bends/chevrons near upper edge, uneven bright patches.','Do folds, edge/support and relative motion distinguish flat patterned sheet, ridged panel or another structure? Material and drive mechanism unresolved.'),
('main-figure','intrusion-scene','Primary upper-body figure/presentation','Head and shoulders/torso framing, leaning/cropping; clothing/head-covering presentation.','Catalog staging continuity without person identity, gender or participation inference.'),
('hands','intrusion-scene','Hands/forearms associated spatially with presentation','Raised/open/curled or overlapping pale digit/hand shapes near head and chest.','Separate hand outlines from dark foreground and prospective held objects; gesture meaning unresolved.'),
('dark-occlusion','unresolved-scene-or-image','Dark merged face/chest region','Dark image-left lower-face/chest shape; indistinct boundary, often merged with garment.','Shadow, occluder, garment/hand or image degradation? Do not call a glove/can/microphone without diagnostic contour.'),
('foreground-form','unresolved-scene-or-image','Unclassified foreground form','Dark rounded/irregular form with pale curved edge at lower-left/center in WTTW-038.','Could be object, hand/garment overlap or processing; denser views needed before product research.'),
('second-figure','intrusion-scene','Additional partial figure at image right','Separate torso/forearm geometry at right in late selected WTTW frames.','Determine spatial visibility only; no gender, identity or role inference.'),
('patterned-garment','intrusion-scene','Additional figure dark/light patterned upper garment','Broad contrasting light/dark areas on right torso/sleeve.','Can motif repeat, cuff/hem or cut be resolved? Generic pattern and distorted copy may defeat brand comparison.'),
('handled-item','intrusion-scene','Long narrow shaft with flattened end candidate','Slender/wavy shaft from right-hand area toward flat oval/paddle-like end; later smeared.','Compare shaft/end geometry in denser frames; flyswatter/paddle resemblance remains provisional, with contact/action unresolved.'),
('exposed-body-region','intrusion-scene','Limited exposed hip/buttock region','Rounded exposed contour between garment boundaries in late WTTW samples.','Retain minimum clinical staging description; no identity, gender, motive or contact inference.'),
('program-person','incidental-program-context','Unmasked program-context person/face','Initial head/upper torso and late dim face in different scene.','Program-context isolation; person identification is outside assignment.'),
('program-high-collar','incidental-program-context','Light high folded/ribbed collar garment','Tall folded collar with pronounced parallel ribs in first two WTTW samples.','Keep outside intrusion prop/wardrobe catalog; fiber, brand and original color unknown.'),
('program-panel','incidental-program-context','Rectangular scene/set panel or structure','Pale upper panel, curved top/irregular protrusion; lower horizontally ridged/slatted section in late WTTW context.','Chair-back/set or equipment-like alternatives remain; no intrusion equipment inference.'),
('program-branches','incidental-program-context','Branch-like upright scene forms','Irregular narrow upright/branch-like contours in late WTTW context.','Actual vegetation versus set form unresolved; contextual only.'),
('program-rounded-form','incidental-program-context','Rounded dark far-right scene form','Rounded contour with small bright highlights in late WTTW context.','Device/function/material unresolved; contextual only.'),
('program-dim-patches','incidental-program-context','Dim background patches in opening context','Soft brown rectangular patch left and small bright irregular patches right in WTTW-002.','No secure object type; contextual only.'),
('watermark','recording-overlay','www.FuzzyMemories.TV overlay','Bright lower-left white lettering in WGN selected images.','Copy overlay insertion history unknown; exclude physical scene-product inference.'),
('dark-field','image-state','Near-black/dark field and faint marks','Dark field with faint shading, dashes or colored/noisy marks in selected WGN/WTTW images.','Scene content, recording, editing, copying and encoding causes remain open; not an interval-wide absence or historical outage measurement.'),
('image-distortion','image-artifact','Smearing/waviness/color/boundary disturbances','Horizontal softness/streaking, color casts, displaced edges, strong waviness or breakup.','Stage of origin unresolved; do not treat processed fine texture as recovered material detail.')]
catalog={k:dict(provisional_key=k,category=c,label=l,descriptive_features=f,research_question=q,occurrences=[],prior_labels=[]) for k,c,l,f,q in definitions}
mapping={}
def add(keys,labels):
 for label in labels: mapping[label]=keys
add(['face-covering'],['pale face covering with tall swept hair-like top','character-style mask/head covering','profile of mask/head covering','cropped head-covering or neck portion','obscured masked head','top/back of head covering','low tilted mask/head covering'])
add(['face-covering','eye-areas'],['severely distorted mask/head and eyewear presentation'])
add(['eye-areas'],['dark sunglasses-shaped eye areas with light rims','dark sunglasses-style eyewear','partial eyewear component'])
add(['outer-garment'],['jacket-like upper garment and light collar','lapelled jacket','partial outer garment/shoulder','partial outer garment','outer garment fragment'])
add(['neck-strip'],['necktie'])
add(['banded-backdrop'],['alternating light and dark striped background','banded backdrop','distorted banded backdrop'])
add(['hands'],['raised open hand','hands','hands near face/chest','raised hands','extended forearm/hand'])
add(['second-figure'],['second visible figure']);add(['patterned-garment'],['patterned upper-body garment'])
add(['handled-item'],['flyswatter/paddle-like handled item','blurred handled-item candidate'])
add(['exposed-body-region'],['exposed buttock/hip','partial exposed buttock/hip'])
add(['foreground-form'],['unclassified foreground form']);add(['program-high-collar'],['turtleneck/polo-neck garment'])
add(['program-panel'],['rectangular scene panel candidate','scene/set structure; possible chair-back or equipment-like prop'])
add(['program-person'],['visible face']);add(['program-branches'],['branch-like set/scene forms']);add(['program-rounded-form'],['unclassified rounded scene form'])
crosswalk=[]
for r in data['rows']:
 e=r['evidence']; loc=r['supporting_evidence_ref']['locator']
 ref=dict(frame_id=r['frame_id'],asset_id=r['asset_id'],asset_revision=r['asset_revision'],source_id=r['source_id'],source_revision=r['source_revision'],input_asset_id=r['input_asset_id'],input_asset_revision=r['input_asset_revision'],path=e['path'],sha256=e['sha256'],file_relative_pts_seconds=loc['file_seconds'],time_base=loc['time_base'])
 associations={}
 def associate(k,basis,original=None):
  associations.setdefault(k,[]).append(dict(basis=basis,original_object=original))
 for o in r['objects']:
  label=o.get('label',o.get('candidate_label'))
  assert label in mapping,label
  for k in mapping[label]:associate(k,'prior object array',o)
 text=' '.join(r['observations']).lower(); fid=r['frame_id']; num=int(fid.split('-')[1])
 if (r['station']=='WGN' and 6<=num<=21) or (r['station']=='WTTW' and 3<=num<=46):associate('main-figure','prior observation text / scene grouping')
 if r['station']=='WGN':associate('watermark','prior visible_text and overlay descriptions')
 if (r['station']=='WGN' and (num<=5 or num>=22)) or (r['station']=='WTTW' and num in [47,48]):associate('dark-field','prior observation text')
 if r['station']=='WTTW' and num in [1,2,49,50]:
  if num in [1,2,50]:associate('program-person','prior observation text')
  if num==2:associate('program-dim-patches','prior observation text')
 if ('dark' in text and any(s in text for s in ['region covers','region obscures','region merges','region extends','merge into','merges into','merged region','foreground/shadow','foreground region','dark patch','dark irregular area','dark irregular region','dark area crosses','dark area merges','dark merged region','lower face lie in a connected dark area','left face and chest merge'])):associate('dark-occlusion','prior observation text; unresolved grouping, not physical-object assertion')
 if any(s in text for s in ['distort','waviness','wavy','smear','streak','color casts','colour casts','blur','displaced','break lines','softness','color fringes']):associate('image-distortion','prior observation text')
 for k,bases in associations.items():
  catalog[k]['occurrences'].append(dict(**ref,prior_row_confidence=r['confidence'],prior_confidence_reasons=r['confidence_reasons'],associations=bases,prior_questions=r['questions']))
  for b in bases:
   if b['original_object']:
    label=b['original_object'].get('label',b['original_object'].get('candidate_label'))
    if label not in catalog[k]['prior_labels']:catalog[k]['prior_labels'].append(label)
 crosswalk.append(dict(**ref,provisional_keys=list(associations),prior_observations=r['observations'],prior_interpretations=r['interpretations'],prior_objects=r['objects'],prior_questions=r['questions'],prior_confidence=r['confidence'],prior_limitations=r['limitations'],prior_visible_text=r['visible_text'],prior_inspection=r['inspection'],new_image_inspection=False))
result=dict(schema_version='provisional-object-catalog-1',created_at_utc=now,analyst_identity='/root/object_catalog_analyst',scope='Metadata-only consolidation; all78 prior observation rows read. No new image displayed/decoded, no public queries.',assignment='TASK-0014 delegated consolidation + later WGN supplement',cycle_session='Await Lead IDs; prior rows belong to CYC-0002',input=dict(asset_id='AST-0113',revision=1,path=str(SRC.relative_to(ROOT)).replace('\\','/'),sha256=hashlib.sha256(raw).hexdigest()),grouping_limit='Keys cluster descriptive features across samples, not proof that the same physical item/person appears across stations. Category assignments are provisional analyst organization.',method=dict(command='python work/investigators/research_analyst/object-catalog-2026-12-26/consolidate.py',python=platform.python_version(),pixels_processed=False,queries_executed=[]),catalog=list(catalog.values()),row_crosswalk=crosswalk,counts=dict(rows=len(crosswalk),catalog_entries=len(catalog),prior_object_instances=sum(len(r['objects']) for r in data['rows']),prior_label_variants=len(mapping)),dependencies=['Lead frozen cycle/session and protected-input preflight before new visual testing','Lead supplied survey/dense manifests before WGN image inspection','Final feature ranking frozen before any targeted public search','Lead canonical integration and actual distinct review'],limits=['No manufacturer/material/store, gender/identity/location/mechanism, speech or historical duration conclusion','Prior image records inherit encoded/restored source and unknown capture lineage limitations','Missing object arrays are not absence evidence; observations-derived supplements carry separate basis','Initial bootstrap combined output was truncated; relevant row observation text was subsequently read in untruncated batches; full retained revisions/review packet not independently re-audited'])
assert len(crosswalk)==78 and len({x['frame_id'] for x in crosswalk})==78
OUT.mkdir(parents=True,exist_ok=True)
(OUT/'object-catalog-consolidated.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
lines=['# Provisional object catalog: metadata consolidation','',f'Created {now}. Analyst /root/object_catalog_analyst.','',f'All78 prior rows crosswalked into {len(catalog)} feature clusters. Read prior annotations; no new image inspection, decoding, public search or product conclusion. Input AST-0113 r1 SHA-256 '+result['input']['sha256']+'.','','Each JSON occurrence retains exact PNG, asset/source revision, input video, PTS, prior confidence, question and original object record. The row crosswalk retains all observation/interpretation/object/limitation/text/inspection fields. Keys are local provisional feature clusters; shared keys across stations do not prove physical identity.','','| Key | Category | Prior rows | Feature / next question |','|---|---|---:|---|']
for c in catalog.values():lines.append(f"| {c['provisional_key']} | {c['category']} | {len(c['occurrences'])} | {c['descriptive_features']} {c['research_question']} |")
lines+=['','## Coverage and dependencies','','Prior sample spans: WGN 30.030–56.990267 file seconds (28 rows); WTTW 0–98.098 file seconds (50 rows). These are selected stills, leaving temporal gaps. New interval survey/dense testing awaits Lead preflight and manifests. No historical broadcast-clock times inferred.','','The public-search agenda is deliberately pending final visual feature ranking. Plausible candidates to assess after survey: banded background/staging, flattened-end handled item, face covering/eye areas, additional figure patterned garment. Generic outer garment/tie likely has weak discrimination; unresolved foreground form needs image resolution first. This list is provisional planning, not a frozen research ranking.','','Recommended next action: Lead supplies protected WGN survey and dense frame manifest under the new frozen cycle; analyst inspects those exact PNGs, then returns a separate supplement and proposed ranked candidates. Stop this phase after reproducible78-row accounting; reopen for a missed/misclassified row or new contradictory visual evidence.','','No canonical changes, downloads, contact, spending or publication. Lead owns integration and separate review.']
(OUT/'packet-consolidation.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps(result['counts']))
