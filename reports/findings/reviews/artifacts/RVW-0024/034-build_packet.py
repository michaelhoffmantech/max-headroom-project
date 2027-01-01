"""Persist analyst annotations and exact existing frame references; no media processing."""
from pathlib import Path
import json, hashlib, datetime
ROOT=Path('C:/dev/max-headroom-project')
OUT=Path(__file__).resolve().parent
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
mp=ROOT/'derived/frames/object-catalog-survey-retry-2026-12-26/manifest.json'
m=json.loads(mp.read_text()); s=next(x for x in m['sets'] if x['asset']=='AST-0034')
assert s['frame_count']==199 and len(s['contact_sheets'])==17
frames={int(x['frame_id'].split('S')[-1]):x for x in s['frames']}
native=[48,47,66,139,147,149,151,159,167,162,181,1,7,15,112,152,14,183,194,49,93,8,199]
page_notes=[
'S0001–0007: light high ribbed collar/upper torso in dark program scene; increasing whole-image zigzag disturbance at 2.5025/3.003. S0008–0012: pale angular mask, dark paired lenses, lapelled garment/pale collar appear against parallel banded backdrop. First mask survey sample3.5035; preceding3.003 program torso remains recognizable.',
'S0013–0024: main costume and rotating/reorienting parallel background; head leans and dips. S0014 has large dark curved crescent at image left with thin yellow edge, transient against adjacent views. Candidate requires dense check before physical-object label.',
'S0025–0036: head dips far down/left and partially out of crop, leaving shoulder/backdrop; rises at17.017. Large changing background angle is visible; material and support remain unestablished.',
'S0037–0048: repeated bends/return; S0046 whole-image dark/displaced interference. At23.023/23.523 (S0047/48), hand holds a short red/pale cylindrical item with pale top beside image-left head.',
'S0049–0060: pale open hand beside head at24.024/24.5245; main figure leans forward and arm extends off image right at26.5265–27.027; returns to low left crop by29.029. No distinct new object inferred from the dark occlusion.',
'S0061–0072: rises31.031, circular-topped cylinder visible near chest/right at31.531–33.033; fingers manipulate near lower face/chest. S0071 severe line displacement at35.035. Cylinder and hands leave lower crop.',
'S0073–0084: rapid head dips and returns. Main costume/backdrop remain; no additional coherent separate foreground item recognized in these reduced samples.',
'S0085–0096: similar main costume/backdrop; hand near lower face at45.5455; S0093 has severe horizontal tearing, duplicated/displaced face/backdrop strips. Do not catalog repeated strips as objects.',
'S0097–0108: front and tilted head views, main lapels/light collar/dark neck strip. No readable branding or additional stable foreground item recognized.',
'S0109–0120: head dips at54.054; severe color/displacement at54.5545; straighter upper body55.055–57.057 clearly exposes pale collar and dark necktie-shaped strip.',
'S0121–0132: main costume/backdrop persists, head tilts/leans. Changes in fine surface texture follow pervasive zigzag artifacts; no material identification.',
'S0133–0144: head dips66.5665–67.5675; at69.069 long pale lobed horizontal foreground form and grasping hand rise in front of chest/face; lowers or becomes occluded by70s. Needs dense check extending before70.',
'S0145–0156: repeated manipulation of pale/dark finger-like forms in front of mouth/chest72.072–75.075. Pale open palm raised75.5755; hand touches hair ridge76.076. S0155 contains backdrop with figure below crop77.077. Glove/hand-covering remains candidate, not material fact.',
'S0157–0168: frontal view78.078 then much larger side head left and cropped patterned torso/right hand at78.5785, persistent near-horizontal backdrop; slender pale handled item extends diagonally from right with flatter tip. Left body bends away81.5815; exposed rounded hip/buttock and garment edge by82.5825. At83.083 right hand raises handled item.',
'S0169–0180: bent garment/exposed hip remains left, patterned torso/arm right; handled-item/forearm changes height across samples. Mask/head briefly low left86.086–86.5865. No continuous-motion/contact count inferred from half-second samples.',
'S0181–0192: late scene at90.09/90.5905, near-black from91.091 to95.5955, including brighter gray horizontal-field samples94.5945/95.095. No scene object recognized in dark samples; no RF or editing cause inferred.',
'S0193–0199: different dark program/set scene96.096–99.099, with rough branch-like structures left, slatted rectangular prop center/right, pale rounded-top rectangular panel above, glossy round knob-like form far right, and partially visible reclining face low left. Separated from intrusion objects.'
]
obs=[]
def add(label,nums,features,interpretation,uncertainty,comparison,priority='descriptive'):
    refs=[dict(frames[n]) for n in nums]
    obs.append(dict(provisional_label=label,evidence=refs,observed_features=features,interpretation=interpretation,uncertainty=uncertainty,prior_inventory_comparison=comparison,proposed_priority=priority))
add('wttw-cylinder',[47,48,66],[
'At23.023/23.523, short cylinder held beside image-left temple; pale oval/circular top has dark elongated opening/tab-like shape; red/orange side areas and broad pale vertical region.',
'At32.5325, cylinder-like top at lower chest faces camera and has a dark narrow slot; side is dark/red and occluded by fingers/crop.',
'No letter sequence read; geometry survives neighboring samples47/48 despite line tearing.'],
'Beverage-can-shaped cylinder is a supported broad descriptive category. Same physical item at both moments is plausible but unverified.',
'Original color/material/brand/content unknown; restored/upscaled source, finger occlusion and source artifacts. No scale or dimensional measurement.',
'Prior WTTW-013 at24.024 identifies raised open hand; WTTW-01732.032 identifies hands. Those selected times skip the clearest23-second cylinder; object should be added without rewriting accurate selected-frame observations.',
'high: dense22–25.5 and31–34, then feature freeze before dated packaging research')
add('wttw-mask-and-eyewear',[8,15,112,159],[
'Pale angular face form, swept ridged hair relief, deep cheek/nose relief and dark mouth/tooth-like marks; paired dark lens regions linked across nose.',
'Light frame-shaped rims around paired dark lenses are prominent at79.079; frontal and side views retain general geometry.'],
'Character-style mask/head covering and sunglasses-style eyewear; separate removable eyewear versus integrated component unresolved.',
'No maker, wearer identity, original color or physical composition established. Known project labels are exposure, not fresh identification.',
'Existing broad categories confirmed in expanded sampled views; no distinct manufacturing diagnostic established.','medium: existing Lead product branch')
add('wttw-main-garments',[15,112],[
'Brown/orange outer garment with broad folded lapels, pale pointed collar and dark narrow knot/strip below chin; longer dark strip visible55.5555.',
'Image texture varies strongly with zigzag interference.'],
'Lapelled jacket, pale collared shirt and necktie-shaped strip are supported categories.',
'Fabric, leather, maker, size, date and true color unestablished; clothing movement does not establish body identity.',
'Confirms prior garment categories; clearer neck strip presentation55–57 is a useful locator.','low: generic unless diagnostic feature emerges')
add('wttw-banded-backdrop',[15,14,159,162],[
'Repeated alternating parallel light/dark bands with irregular bright patches near upper area; orientation ranges from shallow to steep diagonals in first scene.',
'Late scene retains near-horizontal bands with a dark outer border visible at right; no support hardware resolved.'],
'Banded backdrop; slats, corrugated sheet or other striped constructions remain alternatives.',
'Reflectance, physical rotation, construction, size, mounting and location unresolved; image-wide distortions alter line geometry.',
'Confirms existing backdrop; distinguish first reorienting presentation from late near-horizontal view.','medium: construction comparison requires less-processed copy')
add('wttw-transient-crescent',[14],[
'At6.5065 a broad dark curved region enters from image left, with narrow yellowish curved line inside its edge; head/costume at right remain recognizable.',
'Immediately adjacent survey images6.006/7.007 lack the broad crescent.'],
'Unclassified transient foreground/artifact candidate.',
'Physical prop versus whole-image distortion unresolved from one survey frame; do not call it cable, hoop or equipment.',
'Not represented as a distinct object in prior selected stills.','high: local dense6–7 to eliminate false object')
add('wttw-hand-forms',[139,147,149,151,152,49],[
'At69.069 a pale horizontally extended lobed form crosses lower face/chest while a hand grasps at right.',
'At73.073/74.074/75.075 pale and dark finger-like shapes overlap in front of mouth/chest; some surfaces show dark crease-like lines.',
'Open palm with separated fingers raised beside hair at75.5755; comparable open hand appears24.024.'],
'Glove/hand-covering-shaped form is a bounded candidate; actual hands and motion/processing blur remain strong alternatives for individual contours.',
'No glove material, brand, count, putting-on/removal action or relationship to speech established. Cannot use transcripts to resolve image ambiguity.',
'Prior WTTW-038 already retains unclassified foreground form74.074. Expanded views supply earlier69.069 lead and neighboring manipulation locators, not a new verified product.','high: dense69–76 then reassess category')
add('wttw-late-patterned-garment',[159,162,167,181],[
'At78.5785 onward right edge contains cropped torso/arm with irregular high-contrast dark/light pattern and short-sleeve-like boundary; exposed forearm and hand visible.',
'Face and full body outside crop.'],
'Patterned upper-body garment on an additional visible body segment in the late scene.',
'No gender, identity, body-to-earlier-figure linkage or total participant count. Pattern is too blurred for textile/product identification.',
'Existing prior category confirmed; no distinct pattern match established.','low: generic/descriptive')
add('wttw-late-handled-item',[159,162,167,181],[
'Pale narrow elongated item extends from grasping right hand diagonally up/left to broader flattened end; in survey some shaft regions appear kinked/displaced.',
'At83.083 item is raised near-vertical, tip partly outside crop; at90.09 upper item/arm blur and lower hand near left body are visible.'],
'Flyswatter/paddle-like handled item remains appropriate broad candidate.',
'Tip mesh, construction, dimensions, exact stroke/contact and manufacturer unresolved; shaft kink may follow copying/encoding or motion.',
'Confirms prior handled-item category; neighboring views provide orientation/handling sequence.','medium: dense79–91 before any dated product comparison')
add('wttw-late-body-and-garment-state',[167,181],[
'Bent brown/orange garment fills left; exposed rounded pale hip/buttock area below garment edge visible82.5825 onward; dark/light band at lower edge.',
'Head/mask appears low left in some86-second samples while patterned torso/right arm remain at right.'],
'Pose/garment state change; no additional physical object required.',
'Participant identity/count, body linkage and contact event count cannot be established from cropped samples.',
'Existing prior body/garment observations retained; this survey adds temporal brackets.','descriptive')
add('wttw-program-context',[1,7,194,199],[
'Initial scene: dark background and light high ribbed folded collar/upper torso.',
'Final scene: rough branching forms, rectangular slatted prop, pale rounded-top panel, round glossy form and partial reclining face.'],
'Surrounding program/set content, excluded from intrusion object catalog.',
'Program attribution derives from dossier context; no episode, set designer, exact prop or performer identification attempted.',
'Prior initial/final program rows already exist; stronger separation avoids false scene-object additions.','exclude from intrusion research')
add('wttw-artifacts-dark-field',[7,8,93,183],[
'Zigzag/moire-like texture overlays initial torso, mask, garment and background; severe horizontal displacement duplicates image strips at46.046.',
'Near-black sample91.091 contains faint warmer left edge and tiny light mark at bottom; no coherent scene item.'],
'Image/capture-chain appearances, not historical RF diagnosis or recovered details.',
'Cannot locate artifact generation in original reception/copy/encoding/restoration chain; dark sample alone does not prove interruption length or absent action.',
'Existing artifact limits apply to all new product interpretations.','exclude as physical objects unless coherent neighboring-frame evidence')
log=dict(analyst='/root/wttw_object_survey',role='research_analyst',inspection_interval_utc={'first_image_batch_started':'2026-12-26T19:14:07.6882094Z','recorded_after_inspection':now(),'precision':'Actual first-batch shell timestamp; subsequent per-image timestamps were not separately captured. Tool-call order is preserved below; no invented per-image times.'},
contact_pages=[dict(x,inspection='all labelled thumbnails displayed and visually assessed',note=page_notes[i]) for i,x in enumerate(s['contact_sheets'])],
contact_tool_batches=[[1,2],[3,4],[5,6],[7,8],[9,10],[11,12],[13,14],[15,16],[17]],
initial_render_barrier='First call requested pages1–3 but tool output discarded third image at limit; page3 re-opened next batch. No page3 inspection credited from discarded image.',
native_tool_order=[dict(frames[n],inspection='entire native PNG displayed through view_image and visually assessed') for n in native],
native_count=len(native),thumbnails_count=199,continuous_playback=False,audio_listened=False,
actual_query_log=[dict(repository='local workspace',query='Get-Content protocol, research-analyst SKILL and role TOML; plan/constitution/status/methods/spec/workstream/delivery documents; local register/asset/cycle discovery',filters='Relevant assignment CYC-0005/TASK-0014/SRC-0017/AST-0034/AST-0113',time='2026-12-26 before19:14:07Z',time_precision='Approximate execution period; individual exact command times unavailable',result='CYC0005 freeze19:10:46.800357 precedes start-analysis19:11:18.025527; protected input preflight status ok. Prior50 WTTW selected rows supplied category context. Broad bootstrap command output truncated; do not claim every returned document fully inspected.'),dict(repository='local survey manifest',query='Select AST-0034 set and display contacts001–017; open native frame indices listed in native_tool_order',filters='Whole0–99.265834s requested window, sampled every30 native frames',time='2026-12-26T19:14:07Z onward',result='All17 pages/199 thumbnails +23 native frames actually displayed; no web searches performed')])
for x in log['contact_pages']+log['native_tool_order']:
    p=ROOT/x.get('path',x.get('native_png',''))
    x['current_sha256_verified']=sha(p)==x['sha256']
assert all(x['current_sha256_verified'] for x in log['contact_pages']+log['native_tool_order'])
packet=dict(schema_version=1,provisional=True,canonical_changes_applied=False,question='What objects, scene changes and ambiguous foreground forms are visible in the complete WTTW survey interval, including missed opportunities in prior still inventory?',
scope='Stage2 WTTW survey and candidate detail for Lead; no public product research yet',
assignment=dict(owner='Lead /root',analyst='/root/wttw_object_survey',task='TASK-0014',session='SES-0009',cycle='CYC-0005 r2',timebox='15 minutes after input ready',input_ready_observed='2026-12-26T19:14:07Z',dependencies=['Complete WTTW survey manifest','Lead protected-input preflight','Later dense checks and frozen feature ranking before webresearch','Distinct reviewing investigator before promotion']),
source=dict(asset='AST-0034 r1',source='SRC-0017 r4',sha256=s['input_sha256'],path='evidence/originals/AST-0034/V01Dv_TcxTI-video-only.mp4',protection='Lead reports BAK0014 and preflight result ok; analyst does not certify production backup',source_limits='Silent restored/upscaled hosted derivative; capture, digitization, restoration methods and historical independence unknown'),
prior=dict(asset='AST-0113 r1',path='analysis/media-comparison/visual-inventory-2026-12-25/observations.json',sha256='62df76f658994506c00ca23c89ba11aca76a5b4f2e6ba150a00909889b3477ed',inspection='Read selected-row text/categories, not re-display of all prior native PNGs; prior labels known before this survey'),
method=dict(visual_tool='functions.tools.view_image',pixel_processing='None by analyst',parent_manifest_path=mp.relative_to(ROOT).as_posix(),parent_manifest_sha256=sha(mp),extraction=s['command'],tool=m['tool'],manifest_snapshot='survey-manifest.json',hashes='SHA256 verified for17 contacts and23 natives after inspection; no source-original rehash by analyst',coordinate_convention='Image-left/right, native1440x1080; no measured crop coordinates claimed'),
coverage=dict(window=s['window'],first_pts=s['frames'][0]['source_pts_seconds'],last_pts=s['frames'][-1]['source_pts_seconds'],max_sample_gap=s['max_observed_sample_gap_seconds'],terminal_unrepresented_seconds=99.265834-s['frames'][-1]['source_pts_seconds'],sampled_not_every_frame=True,contact_pages=17,thumbnails=199,natives=len(native)),
observations=obs,
scene_brackets=[dict(before=frames[a],after=frames[b],event=e) for a,b,e in [(7,8,'Initial program torso to recognizable masked/backdrop scene'),(157,158,'Frontal main scene to large side head/second cropped torso and handled item'),(182,183,'Late scene to near-black'),(192,193,'Near-black to recognizable program/set scene')]],
alternatives=['Familiar brand/glove labels prompted by transcript exposure rather than visible diagnostic features','Apparent details from restoration/upscale/copy/encoding','Generic category visible but manufacturer/material/location not identifiable','Similar items in separate moments need not be the same physical object'],
confidence='High for displayed broad geometry and actual coverage; moderate for cylinder broad category; low/unresolved for glove, transient crescent and specific products. No historical authenticity or identity conclusion.',
proposed_dense_windows=[dict(start=22,end=25.5,reason='cylinder raised beside head; missed by2s prior selection'),dict(start=31,end=34,reason='cylinder top/handling'),dict(start=6,end=7,reason='transient dark crescent versus artifact'),dict(start=69,end=76,reason='hand/covering forms and state changes'),dict(start=78,end=91.2,reason='scene transition/handled item and end bracket'),dict(start=2.5,end=4,reason='initial transition'),dict(start=95.5,end=96.5,reason='program return bracket')],
proposed_changes=['Add cylinder category to consolidated catalog with exact evidence refs','Retain hand-covering and crescent as unresolved candidates until dense checks','Split intrusion/program/dark/artifact scene classes','Update source inspection scope to199 sampled thumbnails+23 natives only after Lead integration','No finding/hypothesis/task completion proposed from this packet alone'],
next_action='Lead to inspect requested dense windows, combine WGN coverage, freeze stable features/ranking and then research dated public sources for the strongest supported object leads.',
stop_reopen='Stop specific-product branch if no stable diagnostic detail or only derivative speculation; reopen with clearer/less-processed copy, coherent dense frames or dated source supplying multiple discriminating features.',
query_log_file='inspection-log.json',dependencies_remaining=['Dense candidate adjudication','Separate review','Lead canonical ingestion/protection of packet if relied on'],created_at=now())
for name,data in [('survey-manifest.json',m),('inspection-log.json',log),('packet.json',packet)]:
    (OUT/name).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({'created_at':now(),'output':str(OUT),'objects':len(obs),'contacts':17,'thumbnails':199,'natives':len(native),'all_display_hashes_verified':True}))
