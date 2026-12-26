# Official FBI release compared with retained copies

Date: 2026-12-26. Audience: owner and selected reviewers. This is a bounded document comparison, not a complete case-file review. Review readiness is determined by the matching separate review records.

The official six-page Vault PDF contains the same five identifiable laboratory records as the retained five-page MuckRock package, in a different order, plus a deleted-page information sheet. No additional substantive laboratory report was identified. The sheet adds specific release-processing context absent from the two retained PDFs: it records one deleted page under a different FOI/PA request number. Two official landscape pages also clip content that remains visible in the retained copy. Keep both copies.

## Inputs and method

- Official: SRC-0031 / AST-0114, [unchanged PDF](../../evidence/originals/AST-0114/fbi-vault-max-headroom.pdf), downloaded directly from the [FBI Vault endpoint](https://vault.fbi.gov/max-headroom-incident-on-november-22-1987/max-headroom-incident-on-november-22-1987-final/at_download/file). SHA-256 `4536541929f6e486b6858cdeacd92486376c6de6272c4ede69acad16726b99a2`, 4,123,689 bytes. BAK-0017 confirmed before analysis.
- Retained records: SRC-0018 r3 / AST-0011, [five-page lab package](../../evidence/originals/AST-0011/muckrock-lab-report.pdf), SHA-256 `5a38af2d759f2a2f927de8fbef71f3ce049f7c4a372f065da21e00f59e919e69`, 189,887 bytes, BAK-0006.
- Retained administrative context: SRC-0019 r3 / AST-0012, [five-page release letter/addenda](../../evidence/originals/AST-0012/muckrock-release-letter.pdf), SHA-256 `8c3c6819455674a63fd1af2371d263c1b5cd23f984596eb6d94b49fb833b9f72`, 269,177 bytes, BAK-0007. This is a separate document, not five more historical investigation pages.

The Lead displayed every page of all three PDFs through 160 dpi RGB PNG renders, with no OCR or enhancement. The assigned Analyst and distinct Reviewing Investigator separately inspect the same complete page set; their actual scope/exposure and decisions are retained separately. Embedded-text extraction was logged only as an auxiliary output, not used as a substitute for reading the scans. Renderer: existing local PyMuPDF 2.1; Poppler was unavailable on PATH. [Reproduction script](../../analysis/records/fbi-release-comparison-2026-12-26/render_compare.py), [render manifest](../../derived/frames/fbi-release-comparison-2026-12-26/manifest.json), [acquisition response metadata](../../analysis/records/fbi-release-comparison-2026-12-26/acquisition.json).

CYC-0003 froze alternatives before retrieval. Its preflight correctly blocked a mistakenly self-dependent unfinished output task; no document content was inspected. That plan is retained as retired. CYC-0004 froze the same alternatives with the completed prior inventory as prerequisite, then passed protected-input preflight before rendering/inspection. The earlier retrieval belongs to CYC-0003; it is inherited acquisition for CYC-0004, not a new prospective search. Prior discovery exposed catalog/indexed excerpts and known report conclusions, so this comparison is not blind.

## Complete page crosswalk

All page numbers below are physical PDF pages, not inferred file pagination.

| Official AST-0114 | Retained AST-0011 | Record and comparison |
| --- | --- | --- |
| 1 | No counterpart | Deleted-page information sheet: FOI/PA 1759592-000; total deleted pages 1; identifies Page 3 with the label `Referral/Direct`. This sheet is absent from AST-0011 and AST-0012. It is not the deleted page itself. |
| 2 | 1 | FBI work sheet. Matching visible file 95-284429, lab 80810015 E QE, referring number 1130A, July 20, 1988 reference letter, specimen Q1 and receipt field 8/11/88. |
| 3 | 2 | Video worksheet dated 8/30/88. Matching visible identifiers, U-Matic selection, tape description, processing diagram, second-generation note and print notes. Some handwriting remains uncertain and is not newly interpreted here. |
| 4 | 5 | December 7, 1988 laboratory report. Matching visible identifiers, August 10 delivery statement, Q1 description, negative enhancement result, illustrative prints, at-least-second-generation assessment and November 29 return statement. |
| 5 | 4 | Evidence acknowledgment. Matching visible central contents and August 10 date; the official presentation clips side content. Retained page preserves fuller form text and margins. |
| 6 | 3 | Return invoice. Matching visible incident heading, Q1 tape/six-print contents and file/lab numbers. Official presentation clips side content, including part of the right-side room/initials area visible in the retained page. |

AST-0012 pages 1–5 have no direct page counterparts in the official PDF. They are the December 13, 2023 response letter, continuation/signature and standard addenda/exemptions. Its request number is 1612675-000, distinct from 1759592-000 on the official sheet. The letter's first selected paragraph says prior processed records were supplied and additional responsive records may exist. Other transfer, destruction and referral alternatives are unchecked. The letter's five enclosed record pages are accounted for by AST-0011; the letter does not certify an exhaustive historical file.

## Differences and their significance

**Release context:** Official page 1 documents one excluded page in the release processing represented by that sheet. Its Page 3 label must not be mapped to current PDF page 3, which is the video worksheet. The sheet does not identify the excluded page's title, date, author, contents, destination or subsequent disposition. `Referral/Direct` alone does not establish that the missing page is the July 20 FCC letter, identify the receiving agency, or prove that it is obtainable. That is a precise retrieval question, not an answer already contained in the release.

**Ordering and presentation:** Official order is worksheet, video worksheet, report, acknowledgment, invoice after the administrative sheet. Retained order is worksheet, video worksheet, invoice, acknowledgment, report. The official landscape acknowledgment/invoice contain clipped left/right text; the retained versions preserve more context. Official hosting therefore improves our download provenance but does not make every page the best reading copy. No change in legible overlapping wording or redaction coverage was identified. Clipped margins and uncertain handwriting prevent a complete equivalence claim. We did not recover or infer any redacted text.

**Digital identity and source dependence:** The PDFs have different bytes, image packaging and page geometry. [Geometry observations](../../analysis/records/fbi-release-comparison-2026-12-26/page-geometry.json) and [decoded scan comparison](../../analysis/records/fbi-release-comparison-2026-12-26/embedded-raster-comparison.json) document that the paired raster arrays are not identical under tested right-angle rotations. Pixel disagreement does not by itself identify a substantive edit. Matching forms, handwriting, stamps and identifiers support corresponding copies of the same records; they are not independent corroboration of historical assertions. Exact scan-production history and direction of copying remain unknown.

**Dates:** The existing 8/11/88 receipt field versus August 10 delivery/acknowledgment difference persists in both copies; it was not introduced by one host. Distinct recorded/worksheet/report/return dates are retained as separate administrative fields. This comparison does not resolve the one-day discrepancy. The 2/17/88 marking is a reported tape label, not an established recording date. A subject heading describing microwave jamming is not an independent engineering demonstration of the intrusion mechanism.

## Gaps, confidence and next action

Both packages still lack the cited July 20, 1988 letter, Q1 cassette, six illustrative prints and a demonstrated link between Q1 and any online recording. The new deletion sheet does not establish whether any of those items is its excluded page, whether further records survive, or whether this is the complete agency case file. The official PDF also lacks the retained 2023 release letter; the two request numbers must not be conflated.

Confidence is high in the page identification and the sheet's legible administrative fields, moderate in the bounded absence of other substantive differences because of clipping/handwriting and unknown processing. This is a source-provenance and release-context improvement. No perpetrator, location, motive or broadcast-mechanism conclusion follows, and no historical novelty is claimed. It is new context for this project, not a discovery that other investigators necessarily missed.

Next: retain both copies and, if the owner later chooses records outreach, ask specifically for the processing/disposition context of the page designated Page 3 in FOI/PA 1759592-000, separately from the already identified July 20 letter/Q1/prints. First check existing public release references for that request number. No contact, request submission, payment or publication occurred. Reopen on additional/clearer pages, a specific mismatch, or release-processing records that identify the excluded page.
