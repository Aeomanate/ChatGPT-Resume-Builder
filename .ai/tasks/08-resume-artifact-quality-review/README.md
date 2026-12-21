# Add final resume artifact quality review

## Original task

“Did you scan it additionally and did you find any silly places like that? Add this step before sending me a result.”

## Severity

Substantial

## Context and constraints

- Resume output is a candidate-facing marketing document, not an ATS audit or private vacancy-gap report.
- The semantic resume source remains authoritative; correct content or layout there and rebuild rather than patching generated OOXML.
- Preserve factual accuracy and proficiency qualifiers. Marketing review must not inflate experience or conceal material facts through fabrication.
- The QA gate applies to both general and vacancy-tailored resumes and runs before any files are sent to the user.
- Resume claims must match source corrections from the user; remove unverified technical specifics and derived metrics rather than preserving unsupported wording.
- Keep the procedure in the resume-generation workflow; the content standard defines the requirement and links to that procedure.
- Skill-table sizing is a build-time invariant for both general and vacancy-tailored resumes: prefer one visual line per cell, cap cells at two lines, require each row's final line to occupy strictly more than 50% of the complete row, and cap single-line values at 90% of the value column.

## Acceptance criteria

- Every resume delivery requires inspection of both generated DOCX and PDF, including every rendered PDF page.
- The final text receives a candidate-facing marketing review for negative gap language, internal analysis, weak/unsupported skill claims, awkward phrasing and irrelevant low-value details.
- Skills are checked for concrete evidence, meaningful competency content and accurate proficiency qualifiers; unsupported generic claims are removed.
- The skills table uses compact single spacing, one-line cells where practical, no cell beyond two visual lines, row-tail occupancy strictly above 50%, and single-line values no wider than 90% of the value column.
- Generator validation enforces skill-table constraints on every build, including general resumes when vacancy-only paragraph tail-fill checks are disabled.
- Layout review catches broken page flow, clipping, awkward wrapping, orphaned headings, sparse/crowded rows, inconsistent formatting and incorrect page-count claims.
- Any defect triggers correction in the semantic source or generator, a rebuild of both formats and a repeat of the full QA gate.
- The delivery report states what was inspected, page count, issues found and resolution; skipped checks are not reported as passed.

## Subtasks

- [x] Add final artifact QA gate | Require candidate-facing and rendered-file inspection before delivery.
- [x] Align generated-document policy | Remove the blanket inspection prohibition and point to the workflow gate.
- [x] Validate workflow wording | Check ownership, links, consistency and PR validation.
- [x] Record source-fidelity review | Compare generated content against the user's latest attached resume.
- [x] Reconcile source evidence | Restore supported wording and remove unsupported metrics, tools and Windows-specific claims.
- [x] Fix keyword coverage link | Point the percentage reference to the published calculation heading on main.
- [x] Prevent orphaned role headings | Keep each experience heading with its first bullet across page breaks.
- [x] Correct skill evidence | Keep supported concurrency, build, Python and Windows claims; remove unverified specifics.
- [x] Correct skill row balance | Keep evidence-supported values above the strict 50% final-line threshold.
- [x] Balance content rows | Reflow the summary and experience bullets to satisfy the strict final-line fill rule without adding unsupported claims.
- [x] Polish experience wording | Improve teaching, automation and gameplay bullets without changing their claims.
- [x] Compact the skills table | Merge related categories, remove generic practice filler and tighten cell spacing.
- [x] Correct summary and headline | Replace generic self-praise with evidence-led proof points and one general identity.
- [x] Remove duplicate stack runs | Keep each teacher role stack exactly once.
- [x] Scope vacancy coverage | Exempt the general baseline from vacancy-derived percentages and links.
- [x] Recheck rendered pages | Final exact-head CI produced a clean one-page PDF; DOCX/PDF integrity, embedded fonts and page flow were verified.
- [x] Enforce skill-table sizing | Validate cell line count, row-tail fill and single-line value width on every build.
- [x] Test general-build enforcement | Verify that disabling vacancy-only checks does not bypass skill-table constraints.

## Final artifact evidence

- Exact-head PR validation: [build run 50792250420](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/50792250420) and [Harness target run 50792250783](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/50792250783) both passed.
- Preserved artifact `current-resume` (artifact 17433569436): `resume.docx` passed ZIP integrity; `resume.pdf` is one page at the existing 10 × 14 inch layout.
- PDF embeds Nunito Sans Regular, Bold and Italic; DejaVu Sans is also embedded. The unsupported-claim scan is clean.
- The page is naturally balanced after removing unsupported claims and duplicate stack text. No font-size or margin reduction was used to force a one-page result.

## Pull-request allocation

- This task: final DOCX/PDF quality gate and matching document policy.
