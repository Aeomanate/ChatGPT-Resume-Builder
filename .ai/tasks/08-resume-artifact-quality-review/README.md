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
- Keep the procedure in the resume-generation workflow; the content standard defines the requirement and links to that procedure.

## Acceptance criteria

- Every resume delivery requires inspection of both generated DOCX and PDF, including every rendered PDF page.
- The final text receives a candidate-facing marketing review for negative gap language, internal analysis, weak/unsupported skill claims, awkward phrasing and irrelevant low-value details.
- Skills are checked for concrete evidence, meaningful competency content and accurate proficiency qualifiers.
- Layout review catches broken page flow, clipping, awkward wrapping, orphaned headings, sparse/crowded rows, inconsistent formatting and incorrect page-count claims.
- Any defect triggers correction in the semantic source or generator, a rebuild of both formats and a repeat of the full QA gate.
- The delivery report states what was inspected, page count, issues found and resolution; skipped checks are not reported as passed.

## Subtasks

- [x] Add final artifact QA gate | Require candidate-facing and rendered-file inspection before delivery.
- [x] Align generated-document policy | Remove the blanket inspection prohibition and point to the workflow gate.
- [x] Validate workflow wording | Check ownership, links, consistency and PR validation.
- [x] Record source-fidelity review | Compare generated content against the user's latest attached resume.
- [x] Preserve baseline evidence | Restore project-size metrics and verified tool stack; remove unsupported C++ range and low-value Linux row.
- [x] Fix keyword coverage link | Point the percentage reference to the existing calculation heading on dev.
- [x] Prevent orphaned role headings | Keep each experience heading with its first bullet across page breaks.

## Pull-request allocation

- This task: final DOCX/PDF quality gate and matching document policy.
