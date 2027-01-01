from object_catalog_common import *
status='''# Investigation status

Last updated: 2026-12-31
Current milestone: Whole-scene object catalog and public-source research; SES-0009 handoff
Current question: Which objects and staging features in the chosen WGN/WTTW intervals can be described reliably and investigated further?

## Results and outputs

- [The report](../reports/media/object-and-scene-catalog-2026-12-31.md), [catalog JSON](../analysis/media-comparison/object-catalog-2026-12-26/object-catalog.json), CSV, frame index and coverage manifest account for all 78 earlier selected-frame records and 25 feature groups. The groups include scene features, program context, unresolved shapes and recording artifacts. They are not a count of physical objects or people.
- FND-0003 r2 and its five claims record the bounded result: can-shaped appearances at two moments, a distortion-associated crescent, dated design controls and catalog coverage. The same physical can across moments, brand, contents, drinking, glove construction and exact handled-item product remain unestablished. Current matching RVW records determine review readiness.
- The review covers 764 extracted sample entries at 708 unique source-video timestamps. All 70 contact sheets were displayed, with additional native-frame checks recorded separately. WGN scope is the owner's [30,57) second window; WTTW scope is the complete [0,99.265834) second silent file. Survey samples are at most 0.5005 seconds apart inside the interval, supplemented by named dense windows. This is sampled coverage, not continuous viewing or inspection of every encoded frame throughout.
- Four patent texts, SRC-0032 through SRC-0035, provide designs disclosed before 1987. Unchanged HTML captures AST-0131 through AST-0134 were protected by BAK-0019 through BAK-0022 before local text extraction. They do not prove manufacture, sale, Chicago stock or use in the incident. Drawings were not visually inspected. Backdrop and handled-item research produced controls, not exact matches. Mask/eyewear remains one promising candidate among several; different research rankings are preserved.
- Earlier FND-0001 r2 (selected WGN files' program-return context) and FND-0002 r2 (official FBI release comparison) remain unchanged, with their moderate confidence and source limits. The prior 78-still dataset AST-0113 remains intact. No new historical discovery, perpetrator profile or mechanism conclusion is claimed.

## Work and review history

The owner authorized all four stages, rather than a mask-only investigation. CYC-0005 was frozen and its protected-input preflight passed on December 26 before extraction. A usage interruption left SES-0009 active. The December 31 resumption verified the retained inputs and hashes, then continued the same cycle. Original and resumed work retain their actual dates and agent identities.

The preceding analysts reviewed the 253 survey samples. The resumed analyst inspected 48 dense/adaptive contact sheets and 12 native PNGs. A distinct replacement reviewer inspected all 70 contacts and 21 native PNGs, after exposure to the previous reviewer's saved notes. Its visual observations were frozen before reading the new catalog. Review agreement is not independent historical corroboration, specialist expertise or blind listening.

TASK-0014 tracks the four outputs and actual separate review. Registered manifest assets AST-0135 through AST-0138 identify every new PNG/contact by stable frame ID, original video asset, timestamp and SHA-256. AST-0139 binds the public-text derivatives; AST-0140 binds the catalog and its inputs. New PNGs are addressed through those manifests, rather than given individual AST numbers. All linked files enter final preservation.

The reviewer requested explicit wording separating a shared can-like category from one continuous physical item; CLM-0029 r2 and FND-0003 r2 retain the correction. Dense samples also correct the earlier shorthand of uninterrupted darkness after 91 seconds: WTTW contains mixed program-like, dark and noisy imagery. The crescent and shaft zigzags do not establish a physical prop or manufactured construction. Earlier extraction failure logs and all superseded packets remain available.

Hypothesis statuses are unchanged. Original T067/T068 and TASK-0007/0008 remain CLOSED at owner direction, with their original speech, blind-listening and period-cultural work UNPERFORMED. This preliminary object-design research does not complete those deferred outputs.

## Remaining gaps

WTTW restoration, capture, feed, generation and independence remain unknown. No audio or lip reading was assessed. Short actions or objects may fall between samples. Better evidence would retain diagnostic labels, edges, profiles, seams or packaging details. Generic appearance cannot identify a manufacturer, store, material, participant, crew size, location, motive or RF mechanism.

The FBI excluded page's identity/disposition, its specific response letter, the July 20, 1988 letter, Q1 cassette and six prints, complete agency file and link to online recordings remain unavailable. Existing records-request and interview drafts are UNSENT. No outreach, fees, travel, Git staging/commit/push or publication occurred. Local Git tracks research; remote visibility remains unverified.

## Next three actions

1. AI Lead and analyst: obtain an attainable, less-processed copy or a specific diagnostic marking/edge/profile for one catalog candidate. Requires protected input and a frozen question. Stop repeating generic searches without new distinguishing evidence.
2. AI Lead and reviewer: compare dated mask/eyewear packaging or another exact prop candidate against several stable features. Requires inspectable period evidence and explicit mismatch/reversal criteria; familiarity does not identify a participant.
3. Owner, assisted by AI Lead: consider a targeted request for existing records only if worthwhile, including the excluded-page processing context for FBI request 1759592-000. Any contact, fee or travel requires the owner's decision and verified access.

## Preservation and reopening

Close this increment only after matching extraction, finding and milestone reviews, an exact-byte session backup and coherently mirrored SES-0009 publication. Effective completion comes from those records and delivery --verify-files, not this note alone. The authorized backup is a separate C: directory; it protects separate copies, not loss of the drive.

Reopen for a clearer frame/copy, overlooked object, stable identifier or contradictory dated source. Preserve earlier states. Identification and novelty are possible outcomes, not requirements for success.
'''
(ROOT/'docs/STATUS.md').write_text(status,encoding='utf-8')
sections={
'reports/milestones/delivery-review.md':('## 2026-12-31 whole-scene catalog increment','''## 2026-12-31 whole-scene catalog increment

The owner authorized four stages: consolidate earlier observations, review both chosen intervals with denser object/scene checks, rank leads, and research the strongest ones. CYC-0005 was frozen and passed protected-input preflight on December 26. A usage interruption left SES-0009 active; the December 31 resumption verified the same exact inputs and retained manifests. Dates and agent identities were not backfilled.

[The report](../media/object-and-scene-catalog-2026-12-31.md) links 25 feature groups and all 78 prior rows (279 object-array entries and 38 labels), plus 764 extracted samples at 708 unique source timestamps. WGN scope is [30,57) seconds of its 97.3973-second file; WTTW scope is its full [0,99.265834) second silent file. All 253 survey samples and 511 dense/adaptive sample cells were displayed through 70 contact sheets, with native checks logged separately. This is sampled coverage of the complete chosen spans, not continuous or every-frame viewing throughout. Only the short crescent/terminal windows select every encoded frame.

AST-0135 through AST-0138 register manifests for every new native PNG and contact sheet, with frame ID, original video asset, PTS, path and hash. AST-0139 binds public-text derivatives; AST-0140 binds the catalog and all inputs. PNGs are addressed by those manifests, without individual new AST numbers, and all linked files require final snapshot protection. Earlier failed extraction logs and all prior packets remain.

The catalog adds explicit can-shaped appearances and unresolved glove-like/soft-form candidates alongside costume, backdrop, staging and program/context features. Physical sameness of the can across moments is unestablished. The early crescent co-occurs with picture-wide deformation; shaft zigzags do not establish manufactured bends. Program-like, dark and noisy imagery mixes after about 91 seconds, correcting earlier coarse shorthand. Neither sample PTS nor file runtime is a historical broadcast clock or event duration.

The Lead's research ranking preceded targeted queries. Separate analysts/reviewers ranked mask geometry higher; differing criteria remain visible. Backdrop and handled-item branches each examined two dated, preincident disclosed designs in SRC-0032 through SRC-0035. Their current HTML originals AST-0131 through AST-0134 were protected by BAK-0019 through BAK-0022 before local text extraction. Live HTML and retained text were checked; drawings were not visually inspected. These controls establish no actual manufacture, retail stock, incident use or exact match. No match in this small source set is not proof of rarity or custom construction.

The actual replacement reviewer /root/objects_resumed_review is separate from the Lead and earlier incomplete /root/object_catalog_review. Prior-packet exposure is disclosed. It inspected all 70 contacts and 21 natives, checked the source/crosswalk basis, and requested explicit category-versus-physical-item wording in CLM-0029 r2/FND-0003 r2. Exact-target decisions and the final milestone review are preserved independently.

FND-0001, FND-0002 and all hypothesis statuses retain their earlier scope. Original T067/T068 remain owner-closed and unperformed. Workstreams account for preliminary object research without upgrading the deferred spoken/cultural outputs. No person, product, retailer, material, location, motive, mechanism or historical novelty is identified. Final readiness additionally requires matching current milestone review, exact SES-0009 protection, mirrored committed control and delivery --verify-files. The separate-C:-directory backup limitation and owner control over contact, spending and publication remain.
'''),
'reports/milestones/workstreams.md':('## 2026-12-31 whole-scene object research increment','''## 2026-12-31 whole-scene object research increment

[The whole-scene report](../media/object-and-scene-catalog-2026-12-31.md), 25-group catalog, 78-row crosswalk, 764-sample index and four public technical controls supplement B's comparison/lineage and D's preliminary object-design questions. Original annotated speech and verified period-cultural outputs remain deferred under the owner's T067/T068 closures. A, C and E retain their earlier scope. Patent disclosure is not proof of an incident product or retail availability; program-context items remain excluded from intrusion prop matching.
'''),
'docs/DECISIONS.md':('## 2026-12-31 — resumed whole-scene catalog and public controls','''## 2026-12-31 — resumed whole-scene catalog and public controls

Resumed the owner's four-stage work after a December 26 usage interruption, retaining CYC-0005's frozen plan and original preflight. Reverified exact protected inputs before December 31 continuation. Earlier extraction/inspection dates and actual agent identities remain distinct. Registered manifests address each new PNG by stable frame ID, original video asset, PTS and hash; no individual AST numbers were invented. Final preservation covers all linked files.

The catalog separates intrusion features, program context, unresolved forms and image/copy artifacts. Can-like geometry is supported without brand, drinking or continuity claims. Glove-like forms remain unresolved; the crescent co-occurs with global warping. Dense frames correct the earlier continuous-dark shorthand after 91 seconds. Lead and separate rankings differ and are retained. Four protected patent texts provide preincident disclosed design controls, not proof of sale, stock, incident use or exact matching.

The actual distinct replacement reviewer checked 70 contact sheets, 21 native frames, retained/live source text and the crosswalk after prior-packet exposure. Its category-versus-same-item question led to explicit CLM-0029 r2/FND-0003 r2 wording. No historical hypothesis status changed. Original T067/T068 remain owner-closed/unperformed, and outreach/spending/publication remain owner-controlled. Completion requires actual matching reviews and exact-byte session protection with mirrored closure.
''')}
for path,(heading,text) in sections.items():
 p=ROOT/path;old=p.read_text(encoding='utf-8');assert heading in old
 p.write_text(old.split(heading)[0]+text,encoding='utf-8')
print('Readable current handoff and new milestone/decision sections prepared; earlier dated sections retained')
