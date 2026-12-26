"""Render the fixed raw-observation dataset into a readable report and flat CSV."""
import argparse,csv,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
def human(value):
    if isinstance(value,str):return value
    if isinstance(value,list):return '; '.join(human(x) for x in value) or 'None recorded; not proof of absence.'
    if isinstance(value,dict):return '; '.join(f'{k}: {human(v)}' for k,v in value.items())
    return str(value)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--data',default=str(Path(__file__).with_name('observations.json')))
    p.add_argument('--report',default=str(ROOT/'reports/media/visual-inventory-2026-12-25.md'))
    a=p.parse_args();data_path=Path(a.data);data=json.loads(data_path.read_text(encoding='utf-8'))
    rows=data['rows'];output=Path(a.report);output.parent.mkdir(parents=True,exist_ok=True)
    report=['# Visual inventory of the selected WGN and restored WTTW stills','',
        'Date: 2026-12-25. Audience: owner and selected reviewers. Cycle CYC-0002; scoped source task TASK-0012.','',
        'This report records raw visual observations of **78 selected stills**, not every video frame. Each row links an exact native PNG to its registered derivative, protected video-only input and source. Descriptions are separate from possible identifications. This is evidence extraction for future claims, not a new claim register or an authentication of the1987 events.','',
        '**Speech transcript: unavailable in these video-only inputs.** Visible text is transcribed below where legible; absent or unreadable text is explicitly distinguished. No lip-reading or copied popular transcript substitutes for audio. T067 and T068 remain unchecked.','',
        '## Source and preservation basis','',
        '| Selected recording | Source | Protected encoded input | Selected stills | Limits |',
        '| --- | --- | --- | --- | --- |',
        '| [WGN upload](https://www.youtube.com/watch?v=dKnwhokvgxE) | SRC-0014 | AST-0033; BAK-0013 | WGN-001–028, 30.030–56.990267s, 960×720 | Roughly one-second samples plus endpoint; branding overlay (insertion history unverified) and upstream processing; no audio |',
        '| [Restored WTTW upload](https://www.youtube.com/watch?v=V01Dv_TcxTI) | SRC-0017 | AST-0034; BAK-0014 | WTTW-001–050, 0–98.098s, 1440×1080 | Roughly two-second samples; restoration/upscaling methods unknown; no audio |','',
        'Times are file-relative decoded positions, not historical station clocks. Native means dimensions of the offered encoded stream, not recovered1987 resolving detail. Original capture/feed/generation and capture independence remain unknown. Different hosted files and AI agreement do not create independent corroboration.','',
        'Both input streams were formally ingested and backed up before this new systematic per-frame review. The pre-existing trial extraction and earlier contact-sheet exposure are disclosed in CYC-0002; its frozen plan does not retroactively cover those earlier operations.','',
        '## How to use and reproduce the evidence','',
        '- [Observation JSON](../../analysis/media-comparison/visual-inventory-2026-12-25/observations.json), [flat CSV](../../analysis/media-comparison/visual-inventory-2026-12-25/observations.csv), and [source/frame index](../../analysis/media-comparison/visual-inventory-2026-12-25/frame-index.json).',
        '- [Two actual byte-identical reproduction checks](../../analysis/media-comparison/visual-inventory-2026-12-25/reproduction-checks.json); all78 PNGs also have exact registered hashes.',
        '- Reproduce one still into a **new** output path: `python analysis/media-comparison/reproduce_still.py --frame WGN-008 --output work/new-wgn-check.png`. The helper verifies protected inputs and compares exact output bytes.',
        '- Separate row review: [review packet](../../analysis/media-comparison/visual-inventory-2026-12-25/row-review.json). The extraction RVW targets CLM-0025 r1, the narrowly scoped inventory-coverage observation. Its evidence includes registered AST-0113 and the full native-image chain; resolve the fixed dataset hash and separate row-review packet, not a claimed historical object identification. Attaching a review does not edit the observations.',
        '- Cite a frame ID, derivative AST/revision, source/input AST, actual seconds, and exact PNG hash. For a case conclusion, create a canonical CLM and FND through the dossier workflow and obtain the appropriate content review. Do not cite a speculative identification as an observed fact.','',
        '## Plan, task and prior-analysis checks','',
        '| Existing objective | Application here | Remaining limit |',
        '| --- | --- | --- |',
        '| Plan B: provenance/audiovisual comparison | Exact source lineage, unchanged PNGs, processing manifests, appearance/object/text inventory and separate visual checking | Not continuous playback, audio continuity, complete transcription or independent capture authentication |',
        '| Plan D: period culture/objects | Preserve visible feature candidates and questions for dated product/catalog research | No manufacturer, store, material, pre-incident availability or insider-knowledge conclusion |',
        '| Chronology analyses | Retain black/obscured frames and file-relative sample positions | No historical event-boundary or duration measurement from sparse samples |',
        '| Engineering analyses | Respect unknown receiver/link/monitoring architecture and separate performance set from transmission site | No RF mechanism, equipment capability or location deduction |',
        '| Records reports | Existing agency/release/custody gaps remain context | No new authentication of records or recordings; no outreach or submission |',
        '| T067 / source T07 | Visual annotation support only | Actual speech transcript and unprimed second listening remain unperformed; task stays open |',
        '| T068 / source T08 | Future reference questions can use exact frame locators | T07 dependency and dated primary evidence remain unmet; task stays open |',
        '| Supplemental TASK-0012 / T085 | All78 selected stills are individually described and separately checked | This scoped task does not waive the two original open tasks |','',
        'The dated saved-state documents and hashes considered are listed in [context-before-review.json](../../analysis/media-comparison/visual-inventory-2026-12-25/context-before-review.json). It covers the plan/spec/tasks, docs, chronology/source map, engineering assumptions, media comparison, culture scaffold, transcripts guide, prior finding, workstreams/delivery and institutional-record inventory. Reading those products does not mean fresh inspection of every historical source linked from them.','',
        '## Supported scope and next tests','',
        'Only row-level visible appearance/text that survives separate checking is accepted as an observation. Confidence applies to the described image feature, not physical composition, identity or historical authenticity. Dark image regions are not automatically hands, microphones or props; apparent texture may be copying/restoration artefact.','',
        'Useful follow-up questions are: which mask features persist in less-processed views; whether the apparent eyewear is integral or separate; what seams/edges and support are visible in the striped background; and which briefly visible object shapes can be resolved with denser sampling. Product and retailer matching requires dated independent primary evidence before it can support a finding. No participant inference follows.','',
        '## Frame index','',
        '| Frame | File seconds | PNG asset | Open image |',
        '| --- | ---: | --- | --- |']
    for r in rows:
        e=r['evidence'];report.append(f'| [{r["frame_id"]}](#{r["frame_id"].lower()}) | {e["youtube_seconds"]:.6f} | {e["asset_id"]} | [PNG](../../{e["path"]}) |')
    fields=['frame_id','station','youtube_seconds','source_id','input_asset_id','asset_id','asset_revision','sha256','byte_count','png_path',
        'observations','objects','visible_text','speech_status','interpretations','confidence','confidence_reasons','limitations','questions','analyst_record_json']
    csvpath=data_path.with_suffix('.csv')
    with csvpath.open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader()
        for r in rows:
            e=r['evidence'];flat={k:e.get(k) for k in ['station','youtube_seconds','source_id','input_asset_id','asset_id','asset_revision','sha256','byte_count']}
            flat.update(frame_id=r['frame_id'],png_path=e['path'],analyst_record_json=json.dumps(r,ensure_ascii=False))
            for key in fields[10:-1]:flat[key]=human(r.get(key,'Not separately recorded; inspect full analyst record.'))
            writer.writerow(flat)
    for r in rows:
        e=r['evidence']
        report+=['',f'## {r["frame_id"]}','',f'[Open native PNG](../../{e["path"]}) — **{e["youtube_seconds"]:.6f}s**; {e["source_id"]} → {e["input_asset_id"]} → {e["asset_id"]} r{e.get("asset_revision",1)}.',
            '',f'SHA-256: `{e["sha256"]}`. Bytes: {e["byte_count"]}.','']
        for key,label in [('observations','Visible observations'),('objects','Objects / feature labels'),('visible_text','Visible-text transcript'),
            ('speech_status','Speech transcript'),('interpretations','Interpretations / alternatives'),('confidence','Observation confidence'),
            ('confidence_reasons','Confidence reasons'),('limitations','Limits'),('questions','Questions / next test')]:
            report.append(f'**{label}:** {human(r.get(key,"Not separately recorded; see JSON analyst record."))}\n')
        for key in ['visible_text_details','object_details','additional_findings']:
            if r.get(key):report.append(f'**{key.replace("_"," ").capitalize()}:** {human(r[key])}\n')
        report.append('**Verification:** separate row disposition is in row-review.json under this exact frame ID and reviewed dataset hash. Reviewer agreement is not independent historical corroboration.\n')
    output.write_text('\n'.join(report)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({'report':str(output),'rows':len(rows),'csv':str(csvpath)}))
if __name__=='__main__':main()
