# Summary writing guidance

## Original request

“The latest resume generation produced visually well-composed skills and experience. But the summary isn't so nit. Ensure that summary rules explicitly say what to do with the summary. Provide fixes in workflow and/or rules.”

## Severity

Substantial

## Context and constraints

- The previous guidance left paragraph count flexible and did not define vacancy keyword scoring or adjacent-experience disclosure.
- PR #5 owns vacancy-specific resume content. This task changes reusable summary policy and generation procedure, and includes the requested career-direction sentence in the authoritative general baseline.
- Preserve the complete general experience baseline; update only its summary paragraph. Do not change vacancy-specific resume content, generator implementation, formatting definitions or document layout.
- The summary must have exactly three ordered paragraphs, include evidence-based keyword coverage, selectively surface omitted experience that could support adjacent work, and include the candidate's stated career direction in paragraph 3.
- The percentage must link directly to its calculation paragraph.

## Acceptance criteria

- The resume-content standard requires exactly three paragraphs: candidate identity; evidence-based hiring case and keyword coverage; relevant skills, adjacent experience and the candidate's stated career direction.
- The authoritative general resume summary includes a concise career-direction sentence about long-term engineering work, production-scale system design, increasing technical ownership and a credible path toward Lead Engineer or Software Architect responsibilities.
- The standard defines reproducible weighted vacancy keyword coverage, evidence scoring, formula and limitations.
- The summary percentage is a clickable link to the exact keyword-coverage calculation section in the resume-content standard.
- The generation workflow requires complete vacancy and baseline review, supporting-source review, criterion-to-evidence mapping, targeted questions and an explicit no-generation gate for unresolved material gaps.
- The workflow requires a tailoring report for retained, compressed and omitted content, criterion-level coverage, material gaps and adjacent experience surfaced in the summary.
- The standard and workflow require a final marketing-quality review that removes self-disqualifying gap commentary from resume content while preserving factual accuracy; gap analysis stays in the tailoring report.
- The general baseline summary changes only to include the requested career direction; vacancy-specific content, generator code, formatting definitions and document layout remain unchanged.

## Subtasks

- [x] Record historical summary-quality commits | Preserve exact ownership of earlier commits for audit history only; this does not restore previous resume content, layout rules or generator behavior.

- [x] Record task and scope | Capture the summary policy and generation requirements.
- [x] Enforce three-paragraph summary | Define fixed paragraph order and required content.
- [x] Define vacancy keyword coverage | Specify criteria, weights, evidence scores, formula and limitations.
- [x] Link keyword coverage | Require the percentage run to link directly to the calculation paragraph.
- [x] Document source review and questions | Require complete baseline/supporting-source review and targeted clarification before generation.
- [x] Remove self-disqualifying language | Keep vacancy-gap analysis outside the marketing resume and add a final quality gate.
- [x] Add career direction to the baseline summary | Require one positive, goal-framed sentence in paragraph 3 and preserve the distinction between aspiration and experience.
- [x] Fix workflow step numbering | Keep the tailoring procedure's ordered steps sequential.
- [x] Validate documentation and target checks | Markdown links, English policy, semantic inputs, changed-document repetition and CI.
- [x] Record task scope and allocation | Capture the original summary-policy request, acceptance criteria and PR allocation.
- [x] Stack policy beneath resume-fit | Preserve the dependency order between reusable summary policy and vacancy-specific content.
- [x] Track new summary contract | Record acceptance criteria and review steps.

## Follow-up request

The user asked: “Fix that. And the repo rules. Make them produce the best available summary always without my additional question”. This extends the existing summary-policy task; the implementation is included in PR #68 alongside the vacancy-specific summary refinement.

### Follow-up subtasks

- [x] Improve best-summary selection | Require complete-source evidence synthesis and autonomous selection of the strongest available summary without user prompting.

## Historical commit mappings

| Commit SHA | Original task | Subtask label | Reason |
|---|---|---|---|
| 0cc63cf8cc6b202273bc49592b6601c4b4363876 | Summary writing guidance | Record historical summary-quality commits | C++ summary rewrite from the earlier vacancy-tailoring iteration; provenance only. This mapping preserves provenance only and does not reinstate prior behavior. |
| 3cf6072e9448dbb932d249fbb0782b68f5f7bc8f | Summary writing guidance | Record historical summary-quality commits | Separated positioning and contribution evidence in the earlier summary iteration; provenance only. This mapping preserves provenance only and does not reinstate prior behavior. |
| be4ab80d655fb6c71c5ed64b6ec3f34a16b547a0 | Summary writing guidance | Record historical summary-quality commits | Restored the summary task record without unrelated changes; provenance only. This mapping preserves provenance only and does not reinstate prior behavior. |
| 7c6b55cdbc757783b72efdebc377657e9847df8a | Summary writing guidance | Record historical summary-quality commits | Adjusted summary paragraph layout in the earlier iteration; provenance only. This mapping preserves provenance only and does not reinstate prior behavior. |
| d6efb8807bce17f7d5afbb4f878cc5b50890e5e3 | Summary writing guidance | Record historical summary-quality commits | Rebalanced summary paragraphs in the earlier iteration; provenance only. This mapping preserves provenance only and does not reinstate prior behavior. |
| 85da4927ee691b8a52b33469d97064ed5d1be805 | Summary writing guidance | Record historical summary-quality commits | Tightened MedTech summary proof points and coverage layout; provenance only. This mapping preserves provenance only and does not reinstate prior behavior. |
| 77f1c89d4d5d5b2ab6de3f6d4abb4a8143c217cb | Summary writing guidance | Add career direction to the baseline summary | Records the approved career-direction policy in the owning task before applying it to the baseline. |
| 0dd0767794f484b110a19cc4d1a0e7edecb591c9 | Summary writing guidance | Add career direction to the baseline summary | Adds the approved career-direction sentence to the authoritative general resume content. |
| 480f194fe6acee27feb1f6ce764a76d00cbf56ad | Summary writing guidance | Add career direction to the baseline summary | Adds the requested career-direction sentence to the authoritative general resume summary. |
| f12c819446c6cd48fc7daa6902c11cc1ef43a1db | Summary writing guidance | Add career direction to the baseline summary | Updates the generation workflow to require the same career-direction sentence. |

## Pull-request allocation

- PR #18: reusable summary policy, generation workflow and concise general-baseline career direction.
- PR #68: follow-up summary-selection rule requiring the best evidence-led summary to be produced automatically; implementation is shared with the NVIDIA tailoring update.
- PR #5: vacancy-specific resume-fit remains separate and is retargeted to dev after this policy PR merges.
