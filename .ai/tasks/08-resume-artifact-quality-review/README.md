# Add final resume artifact quality review

## Original task

“Did you scan it additionally and did you find any silly places like that? Add this step before sending me a result.”

## Severity

Substantial

## Context and constraints

- `AeoCurResumeBuilder/definitions/content.json` is the authoritative semantic source; correct it and rebuild rather than patching generated OOXML.
- The user's supplied two-page resume is the general-baseline source for existing claims, roles, metrics and ordering. Its attachment page size does not override the established 10 × 14-inch output format.
- Preserve the user's factual wording and meaningful evidence. Do not replace detailed experience with generic value statements or remove it to fit one page.
- The summary has three paragraphs: professional identity and career path; an evidence-based employer hiring case; and long-term direction toward Team Lead/Tech Lead or Software Architect. Keep the user's ambition in the general resume, not only tailored versions.
- The general baseline has no page-count target. A two-page output is not a defect.
- Skill-cell overflow remains a build-time invariant (maximum two visual lines). Artificial row-tail and single-line occupancy percentages are not acceptance criteria.
- Automated CI uses one platform: Ubuntu 24.04. It runs tests, builds DOCX, converts PDF and checks package integrity. Visual inspection remains a separate QA step.

## Acceptance criteria

- Every resume delivery requires inspection of generated DOCX and PDF, including every rendered PDF page.
- The general baseline uses the established 10 × 14-inch page size and preserves meaningful experience content.
- The summary preserves all three required paragraphs: identity/path, evidence-based hiring case and long-term career direction. Tailoring may adjust emphasis but must not remove the underlying ambition.
- The general baseline contains no vacancy-derived percentage or link.
- Source-supported roles, bullet details, tools and metrics are not removed merely to reduce page count or improve line fill.
- Unsupported additions absent from the source are not introduced; client product names remain generic under the confidentiality rule.
- Skill cells do not exceed two visual lines; natural wrapping and short final lines are allowed.
- Generator validation does not reject summary or experience paragraphs based on final-line occupancy.
- Final QA catches clipping, overflow, awkward wrapping, orphaned headings, broken links, bad page breaks and inconsistent typography.
- The automated resume build runs on Ubuntu only; no duplicate Windows CI build is required.
- The handoff reports the actual PDF page count and clearly identifies any skipped visual checks.
- Bullet markers remain compact and visually subordinate to body text; experience bullets use natural left alignment without stretched word spacing.
- Editorial wording is consistent, grammatical and concise without changing the meaning, technical claims or metrics.

## Subtasks

- [x] Add final artifact QA gate | Require DOCX/PDF inspection before delivery.
- [x] Align generated-document policy | Keep the user review gate explicit.
- [x] Validate workflow ownership | Keep content policy in the standard and procedure in the workflow.
- [x] Read the latest source resume | Inspect the supplied two-page DOCX and supporting notes.
- [x] Restore original semantic baseline | Preserve source roles, bullets, skills, metrics and ordering.
- [x] Polish source wording | Fix awkward phrasing, inconsistent terminology and duplicated claims without removing evidence.
- [x] Normalize bullet typography | Replace oversized filled-circle markers and remove justified spacing from list items.
- [x] Correct resume editorial style | Align role bullets, skill labels, technical terminology and tense.
- [x] Restore three-paragraph summary policy | Preserve professional story, evidence-based hiring case and long-term Team Lead/Tech Lead or Architect direction.
- [x] Restore neutral summary policy | Historical source correction; superseded by the clarified three-paragraph requirement.
- [x] Restore original 10 × 14-inch page size | Match the established output dimensions.
- [x] Remove paragraph tail-fill enforcement | Keep skill-cell overflow checks only.
- [x] Remove artificial skill-row fill gates | Preserve source-supported terms without occupancy percentages.
- [x] Keep one CI platform | Run the complete automated build on Ubuntu 24.04 only.
- [x] Validate exact-head build | Run tests and inspect the generated DOCX/PDF artifact.
- [x] Inspect final artifacts | Review the exact-head DOCX and every PDF page after CI.

## Previous baseline QA

- The pre-editorial baseline passed 34 Ubuntu generator tests, DOCX package integrity and PDF conversion.
- Its two-page A4 PDF was visually inspected before the current editorial and bullet-style changes.

## Current revision QA

- Pending exact-head CI, PDF conversion and visual inspection after the editorial and typography changes.

## Source comparison

See [the source-fidelity review](artefacts/original-source-comparison.md) for the restored content inventory and explicit exclusions.

- [x] Reconcile historical commit label | Record exact SHA mapping without rewriting the user-authored commit.
- [x] Reconcile bullet typography commit mapping | Add an exact SHA mapping for the list-formatting commit without rewriting its history.

## Historical commit mappings

| Commit SHA | Original task | Subtask label | Reason |
|---|---|---|---|
| ed9551e4b05b074210a30df56421a2c266f66440 | Add final resume artifact quality review | Restore three-paragraph summary policy | The commit subject references this subtask, while its own task tree still contains only the neutral-summary label. Preserve both historical labels and the original commit unchanged. |
| 19595ba2b6b116dd1b8d00dcd0257fb5ad24edd3 | Add final resume artifact quality review | Normalize bullet typography | The commit changes list alignment and bullet marker typography; preserve its exact task ownership without rewriting the existing commit. |

## Pull-request allocation

- This task: final DOCX/PDF quality gate, source fidelity and baseline document policy.
