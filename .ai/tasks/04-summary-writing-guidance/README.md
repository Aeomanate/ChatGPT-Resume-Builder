# Summary writing guidance

## Original request

“The latest resume generation produced visually well-composed skills and experience. But the summary isn't so nit. Ensure that summary rules explicitly say what to do with the summary. Provide fixes in workflow and/or rules.”

## Severity

Substantial

## Context and constraints

- The previous guidance left paragraph count flexible and did not define vacancy keyword scoring or adjacent-experience disclosure.
- PR #5 owns vacancy-specific resume content. This task changes reusable resume-content policy and generation procedure only.
- Preserve the complete general experience baseline. Do not change vacancy-specific resume content, generator implementation, formatting definitions or document layout in this policy task.
- The summary must have exactly three ordered paragraphs, include evidence-based keyword coverage, and selectively surface omitted experience that could support adjacent work.
- The percentage must link directly to its calculation paragraph.

## Acceptance criteria

- The resume-content standard requires exactly three paragraphs: candidate identity; evidence-based hiring case and keyword coverage; relevant skills and adjacent experience.
- The standard defines reproducible weighted vacancy keyword coverage, evidence scoring, formula and limitations.
- The summary percentage is a clickable link to the exact keyword-coverage calculation section in the resume-content standard.
- The generation workflow requires complete vacancy and baseline review, supporting-source review, criterion-to-evidence mapping, targeted questions and an explicit no-generation gate for unresolved material gaps.
- The workflow requires a tailoring report for retained, compressed and omitted content, criterion-level coverage, material gaps and adjacent experience surfaced in the summary.
- The standard and workflow require a final marketing-quality review that removes self-disqualifying gap commentary from resume content while preserving factual accuracy; gap analysis stays in the tailoring report.
- No resume content, generator implementation, formatting definitions or document layout is changed.

## Subtasks

- [x] Enforce three-paragraph summary | Define fixed paragraph order and required content.
- [x] Define vacancy keyword coverage | Specify criteria, weights, evidence scores, formula and limitations.
- [x] Link keyword coverage | Require the percentage run to link directly to the calculation paragraph.
- [x] Document source review and questions | Require complete baseline/supporting-source review and targeted clarification before generation.
- [x] Remove self-disqualifying language | Keep vacancy-gap analysis outside the marketing resume and add a final quality gate.
- [x] Validate documentation and target checks | Markdown links, English policy, semantic inputs, changed-document repetition and CI.
- [x] Stack beneath resume-fit | Keep reusable policy as the lower PR and preserve PR #5 as the vacancy-specific top PR.

## Pull-request allocation

- PR #14: reusable three-paragraph summary and vacancy keyword-coverage policy.
- PR #5: vacancy-specific resume-fit top PR; it must target the policy branch and integrate the policy before merging.
