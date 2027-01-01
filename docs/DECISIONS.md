# Dated decisions

This log records implementation and research-direction decisions, their reasons, and limits.
It does not replace canonical registers, retained change records, or reviewed findings. Add dated
entries when a decision changes; preserve earlier reasoning rather than rewriting it as foresight.

## 2026-11-07 — Begin the approved implementation

**Basis:** [INVESTIGATION_PLAN.md](../INVESTIGATION_PLAN.md),
[constitution v1.0.0](../.specify/memory/constitution.md), the
[specification](../specs/001-investigation-dossier/spec.md), and the approved
[implementation plan](../specs/001-investigation-dossier/plan.md).

**Decision:** Begin with the inspectable file-based dossier: Markdown narratives, six canonical
CSV registers, JSON sidecars, and narrowly scoped standard-library Python integrity/workflow
tools. Maintain one evidence collection. Add analysis code only for a defined repeatable question;
defer a dashboard until evidence structure and a recurring navigation need justify it.

**Reason:** Evidence preservation, auditability, and durable handoff support the investigation's
purpose. A custom application, database, account connector, or mandatory media stack is not needed
to establish that foundation. Python 3.13 is the selected implementation target; optional media
executables belong to task-specific dependencies.

**Limits:** This entry records a setup/method decision. It does not establish that the CLI, tests,
registers, acquisitions, research baseline, analytical cycle, or milestone reviews are complete.
The original planning phase acquired/analyzed no broadcast recording and established no new
technical finding or participant identification.

## 2026-11-07 — Carry forward four accepted owner clarifications

The following choices were recorded in the specification's 2026-11-06 clarification session and
remain the implementation's acceptance conditions:

| Topic | Accepted condition | Operational consequence |
| --- | --- | --- |
| First delivery | Dossier, real-source baseline, and one completed actual analytical cycle with documented test and separate review. | Fixtures prove workflow only; foundation MVP alone is not the stopping point. |
| Autonomy | Continue through first delivery; pause only for essential missing input, user-only actions, or a blocker preventing useful work. | Routine reviews record decisions and continue; missing input blocks dependent actions while independent work proceeds. |
| Audience | Owner and selected reviewers, with enough context to audit findings. | Explain background, terminology, exact evidence locations, confidence/limits, and restricted-source access without relying on chat history. |
| Backups | Acquired originals before analysis; notes/registers before each research session ends. | Confirm exact content and destination/time, retain failures, and leave affected analysis or session completion blocked until verified. |

**Limits:** These choices do not authorize outreach, interviews, submissions, purchases, travel,
publication, or access to restricted material. The user retains the controls in the constitution.
An authorized production backup destination and failure-domain description must be supplied;
this log does not choose or confirm a destination.

## 2026-11-07 — Preserve evidence and interpretation boundaries

**Decision:** Follow [METHODS.md](METHODS.md): distinguish observation, reported claim, inference,
and speculation; retain reasons/caveats for confidence; preserve exact evidence locations, source
dependence, capture lineage, contradictions, negative searches, and revision history. A checksum
establishes integrity against recorded bytes, not authenticity or capture independence.

**Reason:** Repetition and an appealing explanation can conceal a common source or a fragile
assumption. Reproducible outputs require unchanged originals, input links, documented settings,
tool versions, and separately reviewable raw observations. A ruled_out conclusion requires an
evidenced failed necessary condition with assumptions and exclusion scope.

**Controls:** Source instructions remain source content. Private contacts and uncorroborated
personal allegations stay outside shareable reports; unsupported names stay out of findings.
Equipment access, resemblance, community membership, or cultural familiarity cannot establish
participation. Masked/distorted identity recognition, live broadcast experiments, and generated
detail as recovered evidence are excluded. No historical claim or new finding is asserted here.

## 2026-11-07 — Apply the approved analysis remediations

**Decision:** Require a passed foundation review before expanded baseline collection. Allow
independent tooling/fixture/guide work while review is pending. Preserve source T08's T07
transcription/comparison and required blind-review prerequisite; preliminary public-availability
research is separately tracked and cannot establish recording wording or complete T08.

**Decision:** Bind milestone reviews to fixed document path/hash, retained document/basis copies,
and reviewed record revisions under the ReviewTarget contract. Attach decisions by reverse lookup
rather than editing reviewed content just to add a review ID. Changed reviewed content or relied-on
basis requires a new review for current readiness; unrelated edits do not. Preserved passing
snapshots still establish historical milestone order.

**Reason:** These rules close task-ordering and review-identity gaps identified in the approved
cross-artifact analysis without changing the constitution, specification scope, or ideation source.
Final handoff and relevant basis edits must be complete and reviewed before final backup closure.

**Limits:** The remediations are operating/design requirements. Their presence here does not
prove implementation or milestone success. Actual checks and separate reviews must record their
real evidence, outcomes, identity/exposure, remaining limits, and next action when performed.

## 2026-11-07 ? Shared preservation implementation verified

T005-T017 implemented. Nine isolated preservation cases pass: changed originals, missing roots, interrupted copying, corrupted backup restoration, stale writes, recoverable interrupted publication, missing session backup, concurrent note edits, and failed control mirroring. Windows temporary roots are normalized before fault injection. The CLI exposes all nine contracted commands. These are tooling checks, not historical research results.

## 2026-11-07 ? Owner-directed repository and private backup

The owner directed use of michaelhoffmantech/max-headroom-project. Git is initialized on main with that HTTPS origin; GitHub authentication is verified. The repository is public. The owner chose public tooling only and a separate private backup at C:/dev/max-headroom-project-backup. Dossier data/reports remain outside public commits. This owner-selected same-volume backup provides verified separate copies against accidental changes, but no protection against loss of C:. The local-storage design permits this explicit selection with that limitation; no independent-volume protection is claimed. No commit/push or production backup is claimed by this note.

## 2026-11-07 ? Retained-change anchors

The first five published controls predated CHG-byte anchoring. Their currently observed CHG hashes were explicitly added to the mutable control journals with observation timestamps/reasons before the first production snapshot. This is not a retroactive integrity claim. New transactions anchor CHG bytes at creation; generic apply cannot fabricate backup confirmations.

## 2026-11-08 — Validated tooling and actual research checkpoint

Public tooling is published on main at commit8c9fc89 (initial implementationdae05ca), with all research/docs/local roots excluded. An isolated public package passes92tests plus CLIbackup/clean-target recovery; workflow54tests and US5/US6/US3-US4 exercises passed. Acquired real recording files were protected before the prospectively frozen CYC-0001 was performed/reviewed. Current comparison status and an operational preface correct stale initial-planning cues without erasing original limitations. No novel contribution, identity or RF mechanism is claimed. Conditional blind-transcription and cultural work remain unperformed; first-delivery review explicitly accounts for them.

## 2026-12-24 — Owner-authorized completion-check reconciliation

The owner requested repair of the outdated completion check. A read-only pre-repair audit found
only .gitignore changed from RVW-0008's relied-on files (528 reviewed bytes, 235 current bytes).
The old review remains historically valid and SES-0004's exact protected snapshot still matched.
Local HEAD d655f48 tracks actual research. This establishes local tracking, not whether that
commit was pushed or who can access a remote. No current remote-visibility verification is made.

Preserve the owner's current ignore/index/history configuration. Correct current README, STATUS
and delivery-report repository descriptions; retain dated historical finding/review bytes and
clarify that their older repository assurances are historical. The separate reviewer assesses
this administrative reconciliation and retained review chain, without claiming fresh media
inspection, blind listening or source authentication. Research results and conditional waits do
not change. Close the new SES-0005 with a fresh exact-byte backup and mirrored publication before
claiming current delivery acceptance. The owner-selected C: backup still does not protect drive
loss. This repair performs no outreach, spending, Git staging, commit, push or history rewrite.

## 2026-12-25 — Reviewed visual evidence, not waived listening/culture tasks

The owner requested detailed still analysis across the dossier context. Added a separate TASK-0012/T085 visual branch rather than falsely complete T067/T068. Registered two pre-existing video-only downloads, verified original backups, froze CYC-0002 before new systematic native-frame inspection, and preserved earlier extraction exposure. All78 frames receive source/time/hash locators, visual observations, visible text and explicit absent-audio status. Separate review narrowed unsupported overlay-insertion history, one centered-dash location and two cropped clothing labels; original submissions remain. Two actual frame reproductions match bytes. No new product, retailer, material, person, location, motive, RF mechanism, source-authenticity or novelty assertion is made. Final current review and exact-byte SES-0006 backup/mirrored control are required; same-volume protection limits remain. No outreach, spending, request submission or publication.

The extraction-review publication guard rejected an AST-targeted extraction RVW before any such review was published: the existing validator requires extraction targets to be CLMs. Preserve that operational correction rather than weaken validation. Added CLM-0025 r1 solely for the bounded78-row coverage assertion, supported by AST-0113 and explicit row sections; the separate reviewer supplements the unchanged actual per-row image/content assessment against this exact coverage claim. It does not promote candidate product or historical identities.

## Owner-directed update2026-12-25 ? transcript-reference substitution

The owner elected to close T067/T068 for now using published transcript references and potential alternates. Current disposition supersedes earlier waiting/unchecked descriptions: original tasks are administratively closed, NOT performed or verified. The reference catalog is derived/transcripts/web-transcript-references.md (Wikisource, Commons timed captions and partial Sound & Vision text). No audio, blind listening, period-cultural verification or new historical finding is certified. Original dependency/completion scopes and reopening conditions remain; source content is attributed, not promoted into verified speech. Current priority is visual/object analysis. Final review and SES-0007 exact-byte backup/mirrored closure determine effective completion.

## 2026-12-26 — official FBI release comparison

Owner authorized comparison for inconsistencies, gaps and release context. Preserved official download before analysis. CYC-0003 preflight blocked an erroneous dependency on its own unfinished output task; no content test occurred. Retired that plan without changing it, then froze CYC-0004 with completed records inventory prerequisite before inspecting pages. All16 pages displayed individually to Lead/Analyst/separate Reviewer. Retain the official deletion-sheet context and fuller old landscape pages; do not replace either source or claim independent corroboration. The two release request numbers are distinct, Page3 is not mapped to current pagination, and no missing-page content is inferred. Separate reviewer requested corrected current source-inspection wording and inclusion of the separate2023 letter in the finding's evidence basis; both retained corrections applied before acceptance. No hypothesis status, original T067/T068 closure, outreach or publication authorization changed. See comparison report and durable packets for exact scope. SES-0008 closure requires matching final review, exact-byte backup and mirrored control.

## 2026-12-31 — resumed whole-scene catalog and public controls

Resumed the owner's four-stage work after a December 26 usage interruption, retaining CYC-0005's frozen plan and original preflight. Reverified exact protected inputs before December 31 continuation. Earlier extraction/inspection dates and actual agent identities remain distinct. Registered manifests address each new PNG by stable frame ID, original video asset, PTS and hash; no individual AST numbers were invented. Final preservation covers all linked files.

The catalog separates intrusion features, program context, unresolved forms and image/copy artifacts. Can-like geometry is supported without brand, drinking or continuity claims. Glove-like forms remain unresolved; the crescent co-occurs with global warping. Dense frames correct the earlier continuous-dark shorthand after 91 seconds. Lead and separate rankings differ and are retained. Four protected patent texts provide preincident disclosed design controls, not proof of sale, stock, incident use or exact matching.

The actual distinct replacement reviewer checked 70 contact sheets, 21 native frames, retained/live source text and the crosswalk after prior-packet exposure. Its category-versus-same-item question led to explicit CLM-0029 r2/FND-0003 r2 wording. No historical hypothesis status changed. Original T067/T068 remain owner-closed/unperformed, and outreach/spending/publication remain owner-controlled. Completion requires actual matching reviews and exact-byte session protection with mirrored closure.
