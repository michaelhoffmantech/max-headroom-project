from pathlib import Path
import copy,csv,json,shutil,sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import dossier as d
D=d.Dataset(ROOT)
WORK=ROOT/'work/visual-inventory-2026-12-25'
WORK.mkdir(exist_ok=True)
DEST=ROOT/'derived/frames/visual-inventory-2026-12-25'
DOCS=ROOT/'analysis/media-comparison/visual-inventory-2026-12-25'
def save(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(d.json_bytes(x))
def apply(ops,reason):
    c={'schema_version':1,'actor':'/root','reason':reason,'expected_dataset_manifest':D.manifest(),'operations':ops}
    save(WORK/'latest-change.json',c)
    r=D.apply(c);print(json.dumps({'changed':r['changed_ids'],'change':r['transaction_id']}));return r
def create(entity,r):return {'op':'create','entity_type':entity,'id':r['id'],'fields':r}
def update(entity,id,fields):return {'op':'update','entity_type':entity,'id':id,'expected_revision':D.records()[id][1]['revision'],'fields':fields}
def sref(path):return {'alias':'project','relative_path':path,'access_limit':'Owner and selected reviewers; source restrictions remain'}

mode=sys.argv[1]
if mode=='setup':
    records=D.records();session=copy.deepcopy(records['SES-0005'][1]);sid=D._id('sessions')
    session.update(id=sid,revision=1,actor='/root',created_at=d.utcnow(),started_at=d.utcnow(),
        current_milestone='Evidence-linked visual still inventory',current_question='Which directly visible observations and text can be verified in every selected WGN and restored WTTW still?',
        completed_task_outputs=[],hypothesis_changes=[],disagreements=[],gaps=['Silent inputs cannot support speech transcription','Restoration/capture history unverified','Sparse samples omit intermediate frames'],
        intended_state='active',intended_completion_at=None,final_handoff=None,closure_snapshot_id=None,reserved_receipt_id=None,
        stopping_condition='Review all78 selected stills; publish traceable observations with separate checking; close exact final backup',
        reopening_condition='Audio, less-processed WTTW copy, denser samples or product primary evidence may refine the inventory')
    session['unknowns']={k:'Pending actual close-session' for k in ['intended_completion_at','final_handoff','closure_snapshot_id','reserved_receipt_id']}
    task=copy.deepcopy(records['TASK-0011'][1]);tid=D._id('tasks')
    task.update(id=tid,revision=1,legacy_aliases_json=[],unknowns_json={},question='Create and independently verify a visual observation and visible-text record for each selected still',
        owner='Lead with separate Research Analysts and Reviewing Investigator',priority='P1',dependencies_json=[{'id':'TASK-0004'}],
        method='Inspect each native PNG; exact timestamp/hash/source lineage; separate appearance from identification and visible text from unavailable speech',
        expected_output='78-row evidence-linked JSON/CSV and readable report, review coverage, preserved frames and manifests',
        completion_condition='Every selected still has inspected source location, observations, text/audio status, uncertainty and separate reviewer disposition; exact evidence preserved',
        output_refs_json=[],effort_timebox='One bounded visual-inventory session; each analyst 60 minutes then report gaps',external_wait='Speech requires audio-bearing source; cultural attribution requires dated primary evidence',
        status='active',result='In progress; no new historical finding',next_action='Protect inputs, freeze review plan then inspect all selected stills',reopening_condition='Reopen on new copies/audio or corrected visual reading')
    if 'SES-0006' in records and records['SES-0006'][1]['current_milestone']=='Evidence-linked visual still inventory':
        sid='SES-0006';tid='TASK-0012'
    else:
        apply([create('sessions',session),create('tasks',task)],'Open actual visual-inventory session and separate scoped task; do not waive original T07/T08 dependencies')
    inputs=[]
    specs=[('WGN','SRC-0014','work/youtube-stills-trial','manifest-final.json','dKnwhokvgxE-video-only.mp4','frames-030-057'),
           ('WTTW','SRC-0017','work/wttw-youtube-stills-trial','manifest.json','V01Dv_TcxTI-video-only.mp4','frames-every-2s')]
    for station,src,trial,mf,filename,framesdir in specs:
        p=ROOT/trial;m=json.loads((p/mf).read_text(encoding='utf-8'));metadata=json.loads((p/'source-metadata.json').read_text(encoding='utf-8'))
        existing=[r for e,r in D.records().values() if e=='assets' and r['kind']=='acquired_original' and r['source_id']==src and r['sha256']==d.hash_file(p/filename)['sha256']]
        if existing:
            aid=existing[-1]['id'];receipts=[r for e,r in D.records().values() if e=='backups' and aid in r['covered_ids'] and r['result']=='confirmed']
            if not receipts:raise ValueError('Resume input lacks protection')
            b={'receipt_id':receipts[-1]['id']}
        else:
            a=D.ingest(src,p/filename,{'capture_date':None,'receiver_feed':None,'tape_generation':None,
            'original_media_history':'Unknown physical capture and tape lineage; existing uploader/repository account only',
            'digitization_history':f'Previously retrieved video-only YouTube stream {metadata["format_id"]}; first trial retrieval {metadata.get("trial_retrieved_at")}; copied and formally registered now, not a new historical capture',
            'completeness':'complete selected video-only stream; no audio; historical capture completeness unknown',
            'known_edits':['YouTube encoding; earlier processing unknown']+(['Uploader title labels restoration/upscale/CC; methods unverified'] if station=='WTTW' else ['Visible uploader watermark']),
            'restrictions':'Owner and selected reviewers; no republishing authorization or licensing conclusion',
            'provenance_limits':'Unchanged acquired digital copy, not an authenticated1987 original. No audio stream; apparent detail/colour may reflect processing.'},sid)
            aid=a['asset_id'];b=D.backup(aid)
        print(json.dumps({'station':station,'original':aid,'receipt':b['receipt_id']}))
        inputs.append({'station':station,'source_id':src,'asset_id':aid,'receipt_id':b['receipt_id'],'trial':trial,'manifest':mf,'framesdir':framesdir})
    cyc=d.sidecar('cycles',D._id('cycles'),question='Which directly visible text and object features are supportable in each selected WGN/WTTW still, and which remain indeterminate?',
        alternatives=['Repeated visible features support limited descriptive observations','Apparent details are ambiguous, frame-specific or processing-dependent and cannot support identification'],
        necessary_conditions=['Exact frame/source identity and integrity','Actual image inspection plus separate review for each row'],
        predictions=['Clear features recur in more than one selected view; single-frame/blurred readings remain qualified','Visible overlays can be distinguished from scene content; silent frames cannot establish speech','Restored appearance alone does not identify original materials, products, people or locations'],
        evidence_needs=['All78 existing trial stills, exact manifests and protected video-only inputs','Existing dossier analyses as context only; no new product-history claims'],
        dependencies=[{'id':'TASK-0004'}],expected_output='78-row reviewed visual inventory and report; task coverage and explicit unperformed audio/culture work',
        timebox='One session; analysts60minutes each and independent review; stop on unavailable image or unsupported reading',planned_by='/root',
        search_ids=[],input_assets=[{'id':x['asset_id'],'revision':1} for x in inputs],input_claims=[],method=None,result=None,
        limitations=['Prior trial extraction/contact sheets already seen; this plan prospectively bounds new systematic per-frame review, not earlier acquisition'],
        strongest_alternative='Similar-looking features may be restoration, copying or sampling artefacts',source_dependence='Different hosted files do not establish independent capture lineages',
        hidden_assumptions=['Decoded appearance may differ from original physical object'],reversal_evidence=['Less-processed or denser frames contradict a reading'],hypothesis_changes=[],finding_ids=[],
        stopping_condition='All78 frames accounted with checked or unresolved decisions',reopening_condition='New audio/copy/frame/primary product evidence',state='planned')
    apply([create('cycles',cyc)],'Freeze new systematic visual-review plan after explicitly disclosed prior extraction exposure')
    r=D.start_analysis(cyc['id']);print(json.dumps({'analysis_start':r['status'],'cycle':cyc['id']}))
    DOCS.mkdir(parents=True,exist_ok=True);DEST.mkdir(parents=True,exist_ok=True)
    ops=[];mapping=[];last=int(D._id('assets').split('-')[1])
    for x in inputs:
        p=ROOT/x['trial'];m=json.loads((p/x['manifest']).read_text(encoding='utf-8'))
        target=DEST/x['station'].lower();target.mkdir(exist_ok=False)
        for row in m['frames']:
            src=p/x['framesdir']/row['filename'];dest=target/row['filename'];shutil.copy2(src,dest)
            integrity=d.hash_file(dest)
            if integrity!={k:row[k] for k in ('sha256','byte_count')}:raise ValueError('Frame manifest mismatch')
            aid=f'AST-{last:04d}';last+=1
            proc={'method':'Preserved pre-existing mechanical PNG extraction; no new image enhancement',
                'settings':{'youtube_seconds':row['youtube_seconds'],'selection_filter':m.get('selection_filter'),'source_dimensions':[m['width'],m['height']]},
                'tool_version':m.get('ffmpeg_version') or m.get('ffmpeg',{}).get('version'),
                'arguments':m['commands'][0]['arguments'],'executable':'FFmpeg','output_sha256':integrity['sha256'],
                'time_base':'File-relative decoded PTS seconds; not broadcast clock','stream_notes':'Silent video input; retain offered decoded dimensions; upstream processing not undone',
                'generative':False,'claimed_as_recovered_evidence':False,
                'limits':'Existing extraction predates this formal per-frame analysis; hashes and old manifests retained; original inputs now protected',
                'script_preserved_copy':f'analysis/media-comparison/visual-inventory-2026-12-25/{x["station"].lower()}-extract.py'}
            asset=d.sidecar('assets',aid,kind='derivative',source_id=None,acquired_at=d.utcnow(),storage=sref(dest.relative_to(ROOT).as_posix()),**integrity,
                capture_date=None,receiver_feed=None,tape_generation=None,original_media_history=None,digitization_history='Mechanical PNG extraction from selected encoded stream',
                completeness='single sampled decoded frame',known_edits=[],restrictions='Owner and selected reviewers',provenance_limits='Appearance only; capture authenticity/independence unverified; WTTW is restored',
                input_asset_ids=[x['asset_id']],input_locators=[{'asset_id':x['asset_id'],'file_seconds':row['youtube_seconds']}],processing=proc)
            ops.append(create('assets',asset));mapping.append({'frame_id':f'{x["station"]}-{row["sequence"]:03d}','station':x['station'],'source_id':x['source_id'],
                'input_asset_id':x['asset_id'],'asset_id':aid,'youtube_seconds':row['youtube_seconds'],'path':dest.relative_to(ROOT).as_posix(),**integrity})
        shutil.copy2(p/x['manifest'],DOCS/f'{x["station"].lower()}-trial-manifest.json')
        shutil.copy2(p/'source-metadata.json',DOCS/f'{x["station"].lower()}-source-metadata.json')
        shutil.copy2(p/'extract_stills.py',DOCS/f'{x["station"].lower()}-extract.py')
        if x['station']=='WGN':shutil.copy2(p/'refine_endpoint.py',DOCS/'wgn-refine-endpoint.py')
    apply(ops,'Register all78 existing PNG derivatives with protected input lineage and exact file-time/hash references')
    save(DOCS/'frame-index.json',mapping)
    save(WORK/'state.json',{'session_id':sid,'task_id':tid,'cycle_id':cyc['id'],'inputs':inputs,'frame_index':str((DOCS/'frame-index.json').relative_to(ROOT))})
    print(json.dumps({'session':sid,'task':tid,'cycle':cyc['id'],'frames':len(mapping),'frame_index':str(DOCS/'frame-index.json')}))
elif mode=='context':
    idx=json.loads((DOCS/'frame-index.json').read_text(encoding='utf-8'))
    # Endpoint PNG used a distinct FFmpeg command; retain the exact producing command.
    endpoint=next(x for x in idx if x['frame_id']=='WGN-028')
    old=D.records()[endpoint['asset_id']][1]
    original=json.loads((ROOT/'work/youtube-stills-trial/manifest-final.json').read_text(encoding='utf-8'))
    proc=copy.deepcopy(old['processing'])
    proc['arguments']=next(c['arguments'] for c in original['commands'] if c['log']=='endpoint.log')
    proc['settings']['selection_filter']="select='between(t,56.98,57)'"
    proc['script_preserved_copy']='analysis/media-comparison/visual-inventory-2026-12-25/wgn-refine-endpoint.py'
    apply([update('assets',old['id'],{'processing':proc})],'Correct explicit endpoint-producing command; frame identity/bytes and lineage unchanged')
    paths=['INVESTIGATION_PLAN.md','specs/001-investigation-dossier/tasks.md','specs/001-investigation-dossier/spec.md',
        '.specify/memory/constitution.md','docs/STATUS.md','docs/METHODS.md','docs/DECISIONS.md',
        'analysis/chronology/timeline.md','analysis/chronology/contradictions.md','analysis/chronology/source-map.md',
        'analysis/engineering/assumptions.md','analysis/engineering/signal-paths.md','analysis/engineering/explanation-comparison.md',
        'analysis/media-comparison/recording-inventory.md','analysis/media-comparison/comparison-report.md',
        'analysis/culture/reference-catalog.md','derived/transcripts/README.md','reports/milestones/workstreams.md',
        'reports/milestones/delivery-review.md','reports/findings/FND-0001.md','reports/records/inventory.md']
    before={'created_at':d.utcnow(),'purpose':'Preserved pre-session context; hashes identify the dated saved state considered, not fresh authentication of linked sources',
        'documents':[{'path':p,**d.hash_file(ROOT/p)} for p in paths],
        'canonical_records':D.manifest(),'task_assessment':{'T067':'Cannot complete: silent inputs; no actual timecoded speech/blind transcription',
        'T068':'Cannot complete: T067/sourceT07 unmet and no dated primary product/reference research; no dependency waiver'},
        'scope':'All78 existing sampled stills; native-frame visual observations only. No inference about unsampled intervals.'}
    save(DOCS/'context-before-review.json',before)
    for station,trial in [('wgn','youtube-stills-trial'),('wttw','wttw-youtube-stills-trial')]:
        p=ROOT/'work'/trial
        for name in ['frames.log','overview.log','overview-labelled.log','endpoint.log','overviews.log','intake.log']:
            if (p/name).exists():shutil.copy2(p/name,DOCS/f'{station}-{name}')
        for name in (['overview-labelled-030-057.png'] if station=='wgn' else ['overview-restored-01.png','overview-restored-02.png']):
            shutil.copy2(p/name,DEST/f'{station}-{name}')
    print('Preserved source/method context, extraction logs and overviews')
elif mode=='assemble':
    packets=[ROOT/'work/investigators/research-analyst/wgn-still-review-2026-12-25/observations.json',
        ROOT/'work/investigators/research_analyst/wttw-still-review-2026-12-25/observations.json']
    index=json.loads((DOCS/'frame-index.json').read_text(encoding='utf-8'));byid={x['frame_id']:x for x in index}
    rows=[];records=D.records()
    def narrow(value):
        if isinstance(value,list):return [narrow(x) for x in value]
        if isinstance(value,dict):return {k:narrow(v) for k,v in value.items()}
        if not isinstance(value,str):return value
        return value.replace('later uploader watermark/overlay','www.FuzzyMemories.TV branding overlay in the acquired copy; insertion history unverified').replace(
            'Uploader watermark is a later overlay, not an incident-origin physical object. No claim of novelty or distinctiveness.',
            'Branding overlay is visible in the acquired copy; insertion history is unverified. It does not identify a physical scene object. No claim of novelty or distinctiveness.').replace(
            'A small pale horizontal dash is visible slightly left of center at about x480,y301;',
            'A small pale horizontal dash is visible near horizontal center at about x480,y301;')
    for packet in packets:
        data=json.loads(packet.read_text(encoding='utf-8'))
        items=data if isinstance(data,list) else data['rows']
        for row in items:
            r=narrow(copy.deepcopy(row));fid=r['frame_id'];r['evidence']=copy.deepcopy(byid[fid])
            r['evidence']['asset_revision']=records[r['evidence']['asset_id']][1]['revision']
            r['evidence']['video_sha256']=records[r['evidence']['input_asset_id']][1]['sha256']
            r['analyst_identity']=data.get('analyst_identity',data.get('author','See preserved analyst packet'))
            r['supporting_evidence_ref']={'source_id':r['evidence']['source_id'],'source_revision':2,'asset_id':r['evidence']['asset_id'],
                'locator':{'kind':'frame','value':fid,'precision':'Exact selected decoded frame with retained PNG hash',
                    'description':r['evidence']['path'],'time_base':'File-relative decoded PTS seconds','file_seconds':r['evidence']['youtube_seconds']},
                'role':'Raw visual observation extraction','limits':'Appearance of selected encoded-copy frame only; upstream restoration/capture history unverified; audio unavailable'}
            r['speech_status']='Unavailable in video-only input; not transcribed or lip-read'
            r['review_status']='Resolve separate extraction RVW and row-review packet against the final observation JSON asset/hash; no inline self-certification'
            rows.append(r)
        shutil.copy2(packet,DOCS/('wgn-analyst-observations.json' if packet==packets[0] else 'wttw-analyst-observations.json'))
        for log in packet.parent.glob('*log*.json'):
            shutil.copy2(log,DOCS/(( 'wgn-' if packet==packets[0] else 'wttw-')+log.name))
    rows.sort(key=lambda r:(0 if r['frame_id'].startswith('WGN') else 1,r['frame_id']))
    if len(rows)!=78 or {r['frame_id'] for r in rows}!=set(byid):raise ValueError('Per-frame coverage mismatch')
    data={'schema_version':1,'inventory_id':'VIS-2026-12-25','cycle_id':'CYC-0002','task_id':'TASK-0012',
        'scope':'Raw visual observations of selected stills; not a parallel claim register or authenticated historical findings',
        'source_limits':['Two encoded video-only streams; audio absent','WTTW restored/upscaled with unknown methods','Sparse stills do not establish continuity or interval absence'],
        'rows':rows}
    save(DOCS/'observations-draft.json',data)
    print(json.dumps({'rows':len(rows),'draft':str(DOCS/'observations-draft.json')}))
elif mode=='register':
    final=DOCS/'observations.json';draft=DOCS/'observations-draft.json'
    if final.exists():raise ValueError('Final observation file already exists; do not overwrite')
    shutil.copy2(draft,final)
    data=json.loads(final.read_text(encoding='utf-8'))
    index=json.loads((DOCS/'frame-index.json').read_text(encoding='utf-8'))
    aid=D._id('assets')
    asset=d.sidecar('assets',aid,kind='derivative',source_id=None,acquired_at=d.utcnow(),storage=sref(final.relative_to(ROOT).as_posix()),**d.hash_file(final),
        capture_date=None,receiver_feed=None,tape_generation=None,original_media_history=None,digitization_history='Structured AI-authored visual annotations of individually inspected selected stills',
        completeness='All78 selected stills; not all frames of either video',known_edits=[],restrictions='Owner and selected reviewers; no publication authorization',
        provenance_limits='Raw descriptive extraction, not physical source authentication or independent historical corroboration; speech absent',
        input_asset_ids=[x['asset_id'] for x in index],input_locators=[{'asset_id':x['asset_id'],'frame_id':x['frame_id'],'file_seconds':x['youtube_seconds']} for x in index],
        processing={'method':'Merge individually authored per-frame visual inspection packets, preserving original submissions and applying separately requested wording corrections',
            'settings':{'frames':78,'ai_authored_annotations':True,'pixel_processing':'none in this annotation operation'},
            'tool_version':'Python '+sys.version.split()[0]+'; actual analyst/reviewer identities in preserved packets',
            'arguments':['python','work/visual_inventory_session.py','assemble'],'executable':'Python standard library / separate visual agent inspection',
            'output_sha256':d.hash_file(final)['sha256'],'stream_notes':'Visual/text observations only; no source audio or generated image enhancement',
            'time_base':'Exact selected PNG locators in frame-index; file-relative decoded seconds',
            'generative':False,'claimed_as_recovered_evidence':False},
        unknowns={'source_id':'Not applicable: multi-input derivative; source lineage comes from all78 frame inputs'})
    ops=[create('assets',asset)]
    for sid,station,n in [('SRC-0014','WGN',28),('SRC-0017','WTTW',50)]:
        source=D.records()[sid][1];inspection=copy.deepcopy(source['inspection_json'])
        inspection.update(text='Preserved YouTube title/format/uploader metadata plus retained prior metadata scope',
            linked_media=f'{n} exact selected native PNGs visually inspected separately by analyst and reviewer; no continuous playback or audio listening',
            underlying_records='Physical capture, original tape, historical feed and restoration provenance unverified',
            limits='Earlier blocked/metadata-only scope retained in revisions. Current scope is sampled silent video appearance only; upstream processing and independence unknown.',
            inherited_only=False,inspected_by='/root plus actual separate analysts and /root/visual_inventory_review',
            visual_inventory='reports/media/visual-inventory-2026-12-25.md')
        ops.append(update('sources',sid,{'retrieval_status':'partial','access_date':'2026-12-25','inspection_json':inspection}))
    task=D.records()['TASK-0012'][1]
    ops.append(update('tasks',task['id'],{'status':'done','result':'All78 selected native stills individually inspected and separately row-checked; exact source/hash/time/text/uncertainty records preserved. No speech transcript or product attribution.',
        'output_refs_json':['reports/media/visual-inventory-2026-12-25.md','analysis/media-comparison/visual-inventory-2026-12-25/observations.json',{'id':aid,'revision':1}],
        'next_action':'Use exact frame evidence in new bounded questions; obtain less-processed copies/audio or dated primary product evidence as needed'}))
    t7=D.records()['TASK-0007'][1]
    ops.append(update('tasks','TASK-0007',{'result':'Protected prior comparison plus78-frame visual inventory performed; actual full spoken transcription and unprimed second listening remain unperformed',
        'output_refs_json':t7['output_refs_json']+['reports/media/visual-inventory-2026-12-25.md'],
        'next_action':'Obtain audio-bearing suitable inputs and unprimed listener before adopting disputed words; visible text/appearance inventory is not spoken transcription'}))
    ops.append(update('cycles','CYC-0002',{'state':'tested','test_performed':True,
        'method':{'question_test':'Per-frame distinguish visible descriptive features/text from ambiguous or unsupported identification',
            'input_protection':['BAK-0013','BAK-0014'],'observations_asset_id':aid,'frame_index':'analysis/media-comparison/visual-inventory-2026-12-25/frame-index.json',
            'actual_inspection':'Each78 PNG displayed individually to assigned analyst and actual separate reviewer; no contact-sheet-only certification',
            'reproduction':'Two selected frames separately re-extracted byte-identically; all78 PNG hashes verified',
            'completed_at':d.utcnow()},
        'result':'All78 selected stills accounted for as scoped visual observations with confidence/limits and visible text status; unresolvable labels retained as candidates. No spoken transcript, mask maker/store/material, location, mechanism, identity or novelty established.',
        'limitations':['Silent acquired streams do not support speech transcription','Restored/upscaled WTTW methods unverified','Sparse samples omit intermediate motion; no continuous event/boundary inference','Earlier extraction predates this systematic review plan; exposure disclosed'],
        'hypothesis_changes':[]}))
    apply(ops,'Preserve verified raw visual-observation derivative, current source inspection scope and honest task/cycle outcomes')
    state=json.loads((WORK/'state.json').read_text(encoding='utf-8'));state['observations_asset_id']=aid;save(WORK/'state.json',state)
    print(json.dumps({'observations_asset':aid,'source_task':'TASK-0012 r2','T067_T068':'remain unchecked'}))
elif mode=='notes':
    state=json.loads((WORK/'state.json').read_text(encoding='utf-8'));aid=state['observations_asset_id']
    status='''# Investigation status

Last updated: 2026-12-25
Current milestone: Reviewed visual evidence inventory; SES-0006 final protected handoff
Current bounded question: Which directly visible observations and text can each selected WGN and restored WTTW still support?

## Evidence and supported scope

- [78-still report](../reports/media/visual-inventory-2026-12-25.md), [observation JSON](../analysis/media-comparison/visual-inventory-2026-12-25/observations.json), CSV and frame index provide one record for each of28 WGN and50 WTTW selected native PNGs. Actual separate analysts and reviewer individually inspected the selected images. This is raw visual evidence extraction for future claims, not a new claim register or source authentication.
- Protected video-only inputs AST-0033/SRC-0014 and AST-0034/SRC-0017 have receipts BAK-0013/0014. PNGs AST-0035 through AST-0112 retain source/time/hash lineage. The observation dataset is registered as OBSERVATION_ASSET. Two actual frame re-extractions were byte-identical; all78 retained PNG hashes checked.
- FND-0001 r2 remains moderate-confidence and unchanged: a qualified prior selected-file return-context result. The present inventory makes no manufacturer, retailer, original material, location, mechanism, identity or novelty finding. H1-H7 and HYP-0008/0009 statuses are unchanged.

## Review corrections and gaps

The branding text is an overlay in the acquired WGN copy; its insertion history is unverified. Two cropped WTTW rows were narrowed to partial shoulder/garment descriptions. A WGN small dash location was corrected to near horizontal center. Original analyst submissions and actual review dialogue are preserved; accepted observations keep interpretations and uncertainty separate.

Inputs contain no audio. Visible text can be recorded, but speech was not transcribed or lip-read. Sparse samples cannot establish continuity, absence in unsampled intervals, historical clocks or precise broadcast duration. WTTW is restored/upscaled with unknown methods; apparent fine detail needs less-processed comparison. Capture/feed/generation/independence and the existing historical engineering/agency gaps remain unresolved.

## Tasks

TASK-0012 / supplemental T085 records completion of the78-row visual inventory. Original T067/sourceT07 still needs actual time-coded speech transcription and unprimed second listening. T068/sourceT08 still needs T07 plus dated primary period-reference evidence. Both original checkboxes remain unchecked. [Task assessment](../reports/media/visual-inventory-2026-12-25.md#plan-task-and-prior-analysis-checks) explains the plan/workstream crosswalk.

## Next three owned actions

1. AI Lead and reviewer — compare candidate mask/eyewear/backdrop features with a less-processed WTTW copy and denser selected windows — depends on protected suitable inputs and a new prospectively bounded question.
2. Owner with an unprimed listener, assisted by AI — obtain actual time-coded speech and independent blind transcription if wording is used — depends on audio-bearing suitable recordings and preferred readings withheld.
3. AI Lead and analyst — investigate a bounded mask/product availability question using dated primary catalogs, advertisements or packaging — depends on verified visible diagnostic features; keep uncertain matches preliminary.

## Waits and owner-only decisions

T067/T068 remain waiting for audio/listener and dated primary evidence. The prior narrow FBI request remains UNSENT, optional and owner-controlled; no contact, submission, fee or travel is authorized by this inventory. No remote publication or repository-visibility verification was performed. Local Git tracks research; intended access is the owner and selected reviewers, not proof of external access controls.

## Stopping and reopening conditions

The78 selected-still inventory is bounded and complete once its matching extraction/final review and final protected handoff validate. Reopen a row for a less-processed copy, denser frames, changed bytes, overlooked visible text or a documented contradictory reading. Do not overwrite earlier versions. Product/material/history interpretations require new evidence and canonical claim/review work.

SES-0005's prior completion was intact before this session. Current completion is derived from the matching final milestone review, SES-0006's confirmed exact-byte receipt and coherently mirrored published control journal. Run the read-only delivery gate with --verify-files. Any later covered-note change requires another backup. The owner-selected separate C: directory protects separate copies, not loss of the drive.
'''.replace('OBSERVATION_ASSET',aid)
    (ROOT/'docs/STATUS.md').write_text(status,encoding='utf-8',newline='\n')
    plan=ROOT/'INVESTIGATION_PLAN.md';text=plan.read_text(encoding='utf-8')
    text=text.replace('> **Current checkpoint — 2026-12-24:**','> **Historical checkpoint — 2026-12-24:**',1)
    text='> **Current checkpoint — 2026-12-25:** A78-selected-still WGN/WTTW visual evidence inventory now links exact native images, source/input/derivative IDs, file-relative timestamps, visible observations/text and separate review. Speech is unavailable in the video-only inputs; T067/T068 remain waiting. See [visual report](reports/media/visual-inventory-2026-12-25.md) and [current status](docs/STATUS.md). Effective session completion requires the matching review, SES-0006 final receipt/mirrored control and file-verifying delivery gate.\n\n'+text
    text+='''
### 2026-12-25 — Selected-still visual evidence inventory

The owner authorized an analysis of each selected still in context of the plan, tasks, analysis,
docs, evidence and reports. Formal video-only acquisitions AST-0033/0034 and confirmed original
backups precede CYC-0002's new systematic review. Earlier trial extraction/exposure is disclosed,
not retroactively made prospective. All78 selected PNGs have registered lineage and actual
analyst/separate-reviewer inspection. Report/JSON/CSV preserve visible text, object features,
interpretations, confidence and limits with exact file-time/hash references. The review narrowed
unsupported overlay-insertion and cropped-clothing wording. No audio, product/store/material,
location, mechanism, identity, motive or novelty conclusion follows. Original T067/T068 remain
unchecked; supplemental T085/TASK-0012 accounts for this separate completed visual branch.
Next: less-processed/dense feature checks, actual audio/blind listening where needed, and bounded
dated primary product-availability research. Preserve final notes through SES-0006 closure;
read-only file verification determines current completion.
'''
    plan.write_text(text,encoding='utf-8',newline='\n')
    for relative,append in {
        'docs/METHODS.md':'''\n## 2026-12-25 — Per-still visual evidence inventory\n\nUse the78-row report and JSON/CSV under analysis/media-comparison/visual-inventory-2026-12-25/. Each chosen native still has its own frame ID, registered AST and input lineage, actual file-relative timestamp, PNG hash, image-specific observations, visible-text status, candidate interpretations and uncertainty. Actual analysts and a distinct reviewer inspect each selected image. A source URL or hash check alone is not content inspection. Keep raw analyst submissions and review corrections. Audio-free images do not supply a spoken transcript; no lip-reading or caption import counts as blind listening. Do not infer interval continuity from samples or authenticate restored detail. Future findings cite exact row/AST/source locations and use the canonical CLM/FND/review workflow. `analysis/media-comparison/reproduce_still.py` checks protected inputs and reconstructs one chosen frame into a new file.\n''',
        'docs/DECISIONS.md':'''\n## 2026-12-25 — Reviewed visual evidence, not waived listening/culture tasks\n\nThe owner requested detailed still analysis across the dossier context. Added a separate TASK-0012/T085 visual branch rather than falsely complete T067/T068. Registered two pre-existing video-only downloads, verified original backups, froze CYC-0002 before new systematic native-frame inspection, and preserved earlier extraction exposure. All78 frames receive source/time/hash locators, visual observations, visible text and explicit absent-audio status. Separate review narrowed unsupported overlay-insertion history, one centered-dash location and two cropped clothing labels; original submissions remain. Two actual frame reproductions match bytes. No new product, retailer, material, person, location, motive, RF mechanism, source-authenticity or novelty assertion is made. Final current review and exact-byte SES-0006 backup/mirrored control are required; same-volume protection limits remain. No outreach, spending, request submission or publication.\n''',
        'analysis/media-comparison/recording-inventory.md':'''\n## 2026-12-25 — Formal selected-still intake\n\nExact YouTube WGN dKnwhokvgxE stream is now AST-0033/SRC-0014, video-only960x720 with BAK-0013. Restored WTTW V01Dv_TcxTI stream is AST-0034/SRC-0017, video-only1440x1080 with BAK-0014. Acquired original means unchanged encoded download, not original1987 master. Original capture/feed/tape/digitization and capture independence remain unknown; WTTW restoration/upscaling methods are unverified. The78 native PNG derivatives AST-0035–0112 and their file-time/hash index are in visual-inventory-2026-12-25/. Source revisions retain earlier metadata-only/blocked scope and record the current sampled-image inspection without pretending full audiovisual playback. No new capture family/independence or best-master ranking follows.\n''',
        'analysis/media-comparison/comparison-report.md':'''\n## 2026-12-25 visual-inventory extension\n\nA separate reviewed78-selected-still evidence inventory is in ../../reports/media/visual-inventory-2026-12-25.md, with JSON/CSV and exact registered PNG/input lineage. It does not revise FND-0001 or measure intrusion duration. It supplies detailed visual/visible-text candidates for later questions; speech and capture/restoration independence remain unresolved.\n''',
        'reports/milestones/workstreams.md':'''\n## 2026-12-25 supporting visual evidence\n\n[The78-still report](../media/visual-inventory-2026-12-25.md) adds checked visual observations and visible-text status with native source/hash/time lineage. It supports B's comparison/lineage products and future D questions. The annotated-spoken-transcript and reference-catalog statuses above remain waiting; no output is silently upgraded by this supplementary inventory.\n''',
        'reports/milestones/delivery-review.md':'''\n## 2026-12-25 selected-still evidence increment\n\nThe owner authorized a78-selected-still visual inventory across the plan/tasks and saved analysis/docs/evidence/reports. The new report is reports/media/visual-inventory-2026-12-25.md, with observation JSON/CSV, protected video-only inputs AST-0033/0034 (BAK-0013/0014), registered PNGs AST-0035–0112, inspection logs, original analyst submissions and actual separate row-review corrections. The structured observation JSON is a multi-input derivative with extraction review; future claims cite exact rows/ASTs rather than inherit a candidate identification as fact.\n\nThis increment preserves the earlier FND-0001 and reviewed historical baseline/cycle. It does not reauthenticate them. All78 selected stills were individually displayed to analysts and the actual separate reviewer; a pair of selected frames also re-extracted byte-identically. Source inspection scope is updated without erasing earlier limits. Only supplemental T085/TASK-0012 is completed. Original T067/T068 remain waiting: silent inputs cannot supply speech/blind listening, and no dated primary product/reference verification occurred. Current plan/status preserve the next three owned actions and missing-evidence limits. No source authenticity, physical material, mask maker/store, participant, location, mechanism, motive or novelty conclusion is introduced.\n\nThe matching final review must bind this updated report and relied-on basis before SES-0006's final snapshot. Effective completion remains conditional on confirmed exact-byte backup, coherent mirrored publication and read-only delivery --verify-files acceptance. Historical SES-0004/0005 references above remain dated milestones. Local Git research tracking/current remote uncertainty and owner-only external-action controls are unchanged.\n'''
    }.items():
        p=ROOT/relative;p.write_text(p.read_text(encoding='utf-8')+append,encoding='utf-8',newline='\n')
    support=ROOT/'derived/transcripts/visual-annotation-support.md'
    support.write_text('''# Visual annotation support — not a spoken transcript

The [78-selected-still report](../../reports/media/visual-inventory-2026-12-25.md) records visible text and visual action candidates for each exact PNG. Both new input streams contain video only. No spoken words were transcribed or lip-read, and no unprimed second listener was obtained. This file does not complete T067/sourceT07. Use the report and JSON row locators to align future audio-bearing evidence only after independently verifying the file relationship and timing. Do not invent words from a still or import existing online transcripts as verified source speech.
''',encoding='utf-8',newline='\n')
    tasks=ROOT/'specs/001-investigation-dossier/tasks.md'
    tasks.write_text(tasks.read_text(encoding='utf-8')+'''\n## Supplemental owner-authorized visual evidence work — 2026-12-25\n\n- [X] T085 Create and separately verify the78-selected-still visual inventory in reports/media/visual-inventory-2026-12-25.md and analysis/media-comparison/visual-inventory-2026-12-25/ with exact source/input/PNG AST lineage, timestamps/hashes, visible-text and absent-speech status, original analyst drafts, row-level review and reproducibility checks; register TASK-0012 for the separate scoped visual branch. This does not complete or waive T067/T068, which remain unchecked for their actual audio/blind-listener and dated-reference dependencies.\n''',encoding='utf-8',newline='\n')
    actions=[{'owner':'AI Lead and separate reviewer','output':'Compare mask/eyewear/backdrop features with less-processed WTTW and denser selected frames','dependencies':['Protected suitable inputs','New bounded prospective question']},
        {'owner':'Owner with unprimed listener and AI assistance','output':'Actual time-coded speech and blind second transcription if words are used','dependencies':['Audio-bearing suitable sources','Preferred words withheld','TASK-0007']},
        {'owner':'AI Lead and analyst','output':'Bounded mask/product availability check against dated primary catalogs/ads/packaging','dependencies':['Verified diagnostic visual features','TASK-0012']}]
    apply([update('sessions','SES-0006',{'completed_task_outputs':[{'result':'78 selected native images individually described and separately checked','output_refs':['reports/media/visual-inventory-2026-12-25.md',{'id':aid,'revision':1}]},{'result':'All78 PNG hashes matched; two selected frames reproduced byte-identically','output_refs':['analysis/media-comparison/visual-inventory-2026-12-25/reproduction-checks.json']}],
        'next_actions':actions,'waits':['T067 actual audio and unprimed listener','T068 completedT07 and dated primary reference evidence','Optional owner-only unsent records request'],
        'disagreements':['Earlier overlay insertion-history and cropped garment wording was narrowed after separate review'],
        'hypothesis_changes':[]})], 'Save current visual-inventory handoff, honest original task waits and next three owned research actions')
    print('Final plan/status/method/task/workstream/delivery notes written; now obtain matching final review before closure')
elif mode=='extraction-review':
    source=ROOT/'work/investigators/reviewing-investigator/visual-inventory-2026-12-25/row-review.json'
    if d.hash_file(source)['sha256']!='4b792961a2f08af4fd4ba21f94fee682fb3f0e36c68ec7aaaa71f1dd43fa7fef':raise ValueError('Reviewer packet changed')
    packet=json.loads(source.read_text(encoding='utf-8'))
    supplement_source=source.with_name('coverage-claim-review.json')
    if d.hash_file(supplement_source)['sha256']!='b15cf5b72d4e88f957512604c560b78e008afeb8aa5c4b81adde7bedf228d0fe':raise ValueError('Supplement changed')
    supplement=json.loads(supplement_source.read_text(encoding='utf-8'))
    if len(packet['rows'])!=78 or packet['decision']!='accepted_with_limits':raise ValueError('Incomplete review')
    final=DOCS/'observations.json'
    if d.hash_file(final)['sha256']!=packet['target']['sha256']:raise ValueError('Reviewed data mismatch')
    shutil.copy2(source,DOCS/'row-review.json')
    shutil.copy2(supplement_source,DOCS/'coverage-claim-review.json')
    reviewdir=DOCS/'review-packet';reviewdir.mkdir(exist_ok=True)
    for p in source.parent.iterdir():
        if p.is_file():shutil.copy2(p,reviewdir/p.name)
    rid=D._id('reviews')
    record=d.sidecar('reviews',rid,review_type='extraction',target={'kind':'record','id':'CLM-0025','revision':1},
        author_identity='/root',author_type='AI Lead integrating separate analysts; actual analyst identities preserved in dataset',
        reviewer_identity=packet['reviewer_identity'],reviewer_type=packet['reviewer_type'],reviewer_instance=packet['reviewer_instance'],
        preferred_theory_exposure='not_blind',exposure_rationale=json.dumps(packet['actual_exposure'],ensure_ascii=False)+' '+supplement['preferred_theory_exposure'],
        evidence_inspected=packet['reviewed_basis']+supplement['basis']+[{'frame_id':r['frame_id'],'asset_id':r['asset_id'],'sha256':r['png_sha256'],'inspection':'Actual individual native image inspected and substantive row compared'} for r in packet['rows']],
        findings=[supplement['assessment'],'All78 selected native stills individually inspected and all fixed observation rows accepted with stated limits.',
            *[x['adopted'] for x in packet['corrections']],
            'No source authentication, speech transcript, blind listening or product/material/person/location attribution established.'],
        unresolved_specialist_questions=packet['remaining_uncertainty']+packet['specialist_needs'],
        reviewed_at=supplement['reviewed_at_utc'],decision=supplement['decision'],superseded_review_id=None)
    apply([create('reviews',record),update('cycles','CYC-0002',{'state':'reviewed'})],
        'Publish actual separate78-frame extraction review against fixed observation asset and preserve reviewed cycle outcome')
    state=json.loads((WORK/'state.json').read_text(encoding='utf-8'));state['extraction_review_id']=rid;save(WORK/'state.json',state)
    print(json.dumps({'review':rid,'observation_asset':'AST-0113','rows':78}))
elif mode=='milestone-target':
    paths=['README.md','.gitignore','INVESTIGATION_PLAN.md','docs/STATUS.md','docs/METHODS.md','docs/DECISIONS.md',
        'specs/001-investigation-dossier/tasks.md','specs/001-investigation-dossier/spec.md','.specify/memory/constitution.md',
        'reports/milestones/workstreams.md','reports/media/visual-inventory-2026-12-25.md',
        'analysis/media-comparison/recording-inventory.md','analysis/media-comparison/comparison-report.md',
        'analysis/media-comparison/reproduce_still.py','derived/transcripts/visual-annotation-support.md',
        'analysis/media-comparison/visual-inventory-2026-12-25/observations.json',
        'analysis/media-comparison/visual-inventory-2026-12-25/observations.csv',
        'analysis/media-comparison/visual-inventory-2026-12-25/frame-index.json',
        'analysis/media-comparison/visual-inventory-2026-12-25/row-review.json',
        'analysis/media-comparison/visual-inventory-2026-12-25/coverage-claim-review.json',
        'analysis/media-comparison/visual-inventory-2026-12-25/coverage-claim.json',
        'analysis/media-comparison/visual-inventory-2026-12-25/context-before-review.json',
        'analysis/media-comparison/visual-inventory-2026-12-25/reproduction-checks.json']
    paths += [p.relative_to(ROOT).as_posix() for p in D.path('reviews').glob('RVW-*.json')]
    # Bind actual observations and all native stills, while relying on retained prior historical source reviews.
    idx=json.loads((DOCS/'frame-index.json').read_text(encoding='utf-8'));paths += [r['path'] for r in idx]
    rid=D._id('reviews');document='reports/milestones/delivery-review.md'
    target={'kind':'milestone_document','milestone':'review','document':sref(document),**d.hash_file(ROOT/document),
        'reviewed_copy':sref(f'reports/findings/reviews/artifacts/{rid}/document.md'),
        'basis_files':[{'file':sref(p),**d.hash_file(ROOT/p),'reviewed_copy':sref(f'reports/findings/reviews/artifacts/{rid}/basis/{p}')} for p in dict.fromkeys(paths)],
        'basis_records':[{'id':r['id'],'revision':r['revision']} for e,r in D.records().values() if e not in ['sessions','backups']]}
    save(WORK/'final-milestone-target.json',target)
    print(json.dumps({'review_id':rid,'basis_files':len(target['basis_files']),'basis_records':len(target['basis_records']),'target':str(WORK/'final-milestone-target.json')}))
