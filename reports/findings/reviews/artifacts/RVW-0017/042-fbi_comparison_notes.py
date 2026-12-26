from fbi_comparison_session import *
import shutil
analyst=ROOT/'work/investigators/research_analyst/fbi-release-comparison-2026-12-26'
shutil.copytree(analyst,OUT/'analyst-packet',dirs_exist_ok=False)
scripts=OUT/'session-scripts-original';scripts.mkdir()
for name in ['fbi_comparison_session.py','fbi_comparison_acquire.py','fbi_comparison_start.py','fbi_comparison_register.py','fbi_comparison_correct.py']:
 shutil.copy2(ROOT/'work'/name,scripts/name)
(scripts/'README.md').write_text('These are preserved copies of the actual mutation/session scripts executed under work/. Their original paths and project-root resolution apply to that execution; do not rerun these scripts as a reproduction. The render_compare.py and compare_rasters.py scripts one directory above are read-only-input analysis reproductions.\n',encoding='utf-8')
def append(path,text):
 p=ROOT/path
 with p.open('a',encoding='utf-8',newline='\n') as f:f.write('\n'+text+'\n')
append('reports/records/inventory.md','''## 2026-12-26 official-release comparison

[The complete comparison](fbi-release-comparison-2026-12-26.md) adds directly downloaded/protected SRC-0031 / AST-0114 (BAK-0017). Official PDFp1 is a deleted-page information sheet for FOI/PA1759592-000, total1, Page3 labeled Referral/Direct. PDFp2–6 correspond to retained AST-0011p1/2/5/4/3. This is administrative context, not an additional substantive report or an identification of the excluded page. It must not be conflated with the2023 letter's FOIPA1612675-000 or current PDFp3. Official landscape pages5/6 clip content retained in old pages4/3; preserve both. No changed legible overlapping wording/redaction coverage identified, with clipped margins and handwriting limits. July20 letter, Q1/prints, complete agency file and online-capture linkage remain unavailable. FND-0002/CLM0026–28 carry fixed evidence and separate review readiness; final session protection remains independently checked.''')
append('docs/DECISIONS.md','''## 2026-12-26 — official FBI release comparison

Owner authorized comparison for inconsistencies, gaps and release context. Preserved official download before analysis. CYC-0003 preflight blocked an erroneous dependency on its own unfinished output task; no content test occurred. Retired that plan without changing it, then froze CYC-0004 with completed records inventory prerequisite before inspecting pages. All16 pages displayed individually to Lead/Analyst/separate Reviewer. Retain the official deletion-sheet context and fuller old landscape pages; do not replace either source or claim independent corroboration. The two release request numbers are distinct, Page3 is not mapped to current pagination, and no missing-page content is inferred. Separate reviewer requested corrected current source-inspection wording and inclusion of the separate2023 letter in the finding's evidence basis; both retained corrections applied before acceptance. No hypothesis status, original T067/T068 closure, outreach or publication authorization changed. See comparison report and durable packets for exact scope. SES-0008 closure requires matching final review, exact-byte backup and mirrored control.''')
append('reports/milestones/workstreams.md','''## 2026-12-26 records evidence increment

Workstream E's inventory, gaps and source-linked notes now include [the official-release comparison](../records/fbi-release-comparison-2026-12-26.md) through the inventory link above. FND-0002 is a bounded records comparison, not a solution to the crime. Other available products retain their previous scope; B spoken transcript and D verified period-reference catalog remain deferred under the owner's original task closures. No new broadcast media, listening, product identification, mechanism or suspect inference occurred. Existing request/interview drafts remain unsent.''')
append('reports/milestones/delivery-review.md','''## 2026-12-26 official FBI release comparison increment

The owner authorized comparing the directly hosted FBI release with retained copies for inconsistencies, omissions and provenance. New original AST-0114/SRC-0031 was acquired unchanged, backed up as BAK-0017 and passed protected-input preflight before page inspection. CYC-0003's blocked self-dependent planning attempt is retained/retired; CYC-0004's corrected prerequisite and same alternatives were frozen before actual inspection. The earlier retrieval remains logged under CYC-0003, not backdated as a new CYC-0004 search.

All16 PDF pages (six official, five retained records, five separate letter/addenda) were individually displayed to Lead, Analyst and actual distinct Reviewing Investigator. [Comparison report](../records/fbi-release-comparison-2026-12-26.md) maps the five records, official order2→old1,3→2,4→5,5→4,6→3. Extra officialp1 documents one deleted Page3 tagged Referral/Direct under1759592-000; this is distinct from the2023 letter1612675-000 and identifies no unseen record's contents. Official landscape clipping preserves a reason to keep the fuller old copy. FND-0002 and CLM0026–28 express the bounded result. The reviewer requested traceability corrections to current source-inspection wording and the separate-letter evidence basis; those were applied with history before acceptance.

The original FND-0001, prior accepted visual inventory and hypothesis states remain unchanged. This adds release-processing context and official-host provenance, not independent corroboration, a complete agency case file, a mask/suspect/mechanism finding or a claim of historical novelty. Dense visual and product branches remain future work; original T067/T068 remain administratively closed/unperformed. All five workstreams remain accounted for in workstreams.md; only E receives this evidence increment. Q1, prints, July20 letter, full case file, posting/processing/copy history and excluded-page identity remain gaps. No outreach, spending or publication occurred.

The current matching final milestone review must inspect this increment and its fixed relied-on basis. Earlier milestone reviews remain historical. Final readiness additionally requires SES-0008 exact-content protection, matching receipt and coherently mirrored committed control, then delivery --verify-files. Same-C: separate-directory protection remains the authorized arrangement and cannot protect against losing the drive.''')
p=ROOT/'INVESTIGATION_PLAN.md';old=p.read_text(encoding='utf-8')
p.write_text('> **Current checkpoint — 2026-12-26:** Official FBI release comparison adds a specific deleted-page processing entry and shows fuller landscape context in the retained copy. See [comparison](reports/records/fbi-release-comparison-2026-12-26.md) and [current status](docs/STATUS.md). It establishes no unseen-page contents, complete case file or suspect/mechanism conclusion. Earlier checkpoints remain historical; T067/T068 retain their owner-directed closed/unperformed disposition. SES-0008 final review/protection is checked separately.\n\n'+old,encoding='utf-8')
status='''# Investigation status

Last updated: 2026-12-26
Current milestone: Official FBI release comparison; SES-0008 protected handoff
Current bounded question: What does the official FBI release add or change relative to the retained records and separate release letter?

## Supported results

- FND-0002 r2, moderate overall confidence: [official-release comparison](../reports/records/fbi-release-comparison-2026-12-26.md). Five identifiable laboratory records recur in reordered form; the additional official page is an administrative deleted-page information sheet. CLM-0026/27/28 r2 preserve exact statement, mapping and clipping observations with high confidence in those visible details. Current accepted review readiness is determined by matching RVW records, not this note alone.
- Official sheet FOI/PA1759592-000 states one deleted Page3, tagged Referral/Direct. This is not current PDFp3, a recovered deleted page, or an identified July20 letter. Retained2023 response belongs to FOIPA1612675-000. Keep their processing contexts distinct.
- Official landscape pages5/6 clip content preserved in retained AST-0011p4/3. Keep both copies; no global text/redaction equivalence or direct scan lineage is claimed.
- FND-0001 r2 remains unchanged: bounded, moderate-confidence selected WGN file-return-context result. No historical intrusion duration, capture authentication or mechanism follows.
- The [78-still inventory](../reports/media/visual-inventory-2026-12-25.md), AST-0113 and prior native-page/frame reviews remain supporting evidence within their recorded source/processing/sampling limits. This session did not reperform video analysis.

## Completed work and preservation

TASK-0013 records the comparison output and actual separate review. New original AST-0114/SRC-0031 was downloaded directly from FBI Vault; BAK-0017 protected it before CYC-0004 analysis. Sixteen page renders AST-0115–0130 link all3 originals and actual methods/hashes. Retained originals/receipts were checked before use. Analyst and distinct reviewer displayed all16 individual page images; identity/exposure and scope are saved with the comparison. They are not independent historical corroborators.

CYC-0003 froze the initial plan before retrieval but preflight blocked its mistaken self-dependency on TASK-0013. No content test occurred. That plan is retained/retired. CYC-0004 froze the same alternatives with completed prior inventory prerequisite before all rendering/inspection; prior indexed excerpts and earlier acquisition exposure are disclosed. Reviewer requested two traceability corrections; revised source/claim/finding records retain the earlier versions. No HYP status changed.

SES-0008 requires matching final review, exact-byte session backup and mirrored publication. Effective completion is derived from those records and read-only delivery --verify-files. No advance claim of closure is made here. Owner-selected backup is a separate C: directory: separate copies, not protection against drive loss.

## Missing evidence and limits

Deleted-page identity/destination/disposition; specific response letter for1759592-000; complete agency file; cited July20,1988 letter; Q1 and six prints; scan/custody history and link between Q1 and online recordings remain unresolved. The two copies preserve the existing8/11 receipt versus8/10 delivery/acknowledgment statements without resolving them. A tape label is not a demonstrated capture date. Unknown/absent records are not evidence of destruction or any mechanism exclusion.

No new historical novelty, perpetrator profile, material/product/store identification, location, motive or RF verdict is established. Local Git tracks research; remote visibility is unverified. Nothing was staged, committed, pushed or externally published. Existing request and interview drafts remain UNSENT; no outreach, fees or travel occurred.

## Task dispositions

T067/T068 and TASK-0007/0008 remain CLOSED at owner direction, with original listening/blind transcription/period-cultural research UNPERFORMED. [Published transcript references](../derived/transcripts/web-transcript-references.md) are attributed leads only. TASK-0012 selected-still inventory remains complete within its selected-frame scope. Neither branch is silently upgraded by this document comparison.

## Next three owned actions

1. AI Lead and analyst: check existing public release references for FOI/PA1759592-000/Page3 processing context; depends on a bounded search and identifiable public records. Do not infer the missing page's identity in advance.
2. AI Lead and reviewer: compare mask/eyewear/backdrop diagnostic features in less-processed or denser sequences; depends on protected suitable video-only inputs and a frozen question.
3. AI Lead and analyst: test a specific mask/product availability candidate against dated packaging/catalogs/advertisements; depends on stable diagnostic features. Owner decides any restricted access, outreach or spending.

## Stopping and reopening

Stop this comparison after complete page accounting, separately reviewed bounded findings and protected handoff. Reopen for a clearer/full-edge scan, additional release pages, a concrete mismatch or processing/disposition evidence identifying the excluded page. Preserve both copies and prior revisions. Disputed speech reopens only if consequential to a future finding and its required evidence/listener is available.
'''
(ROOT/'docs/STATUS.md').write_text(status,encoding='utf-8')
print('Durable analyst packet and current notes prepared; final review/closure still pending')
