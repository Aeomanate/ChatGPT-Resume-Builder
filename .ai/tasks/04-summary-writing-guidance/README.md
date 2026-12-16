# Summary writing guidance

## Original request

“The latest resume generation produced visually well-composed skills and experience. But the summary isn't so nit. Ensure that summary rules explicitly say what to do with the summary. Provide fixes in workflow and/or rules.”

## Severity

Substantial

## Context and constraints

- The existing policy explained fit and value but left paragraph structure flexible; the user now explicitly requires exactly three ordered paragraphs.
- PR #5 owns vacancy-specific resume content. This task changes reusable resume-content policy and generation procedure only.
- Preserve the complete generic experience baseline. Do not change the current vacancy-specific resume content, generator implementation, formatting definitions or document layout as part of this policy change.
- The three-paragraph summary must include a transparent vacancy keyword-coverage percentage and selectively surface omitted experience that may support adjacent or future delegated work.
- The current PR #5 description identifies a MedTech vacancy, but the complete vacancy text is not present in the repository work context. Do not generate another version until the user supplies the full vacancy or a link and material evidence questions are resolved.

## Acceptance criteria

- The resume-content standard requires exactly three summary paragraphs with fixed roles: candidate identity; evidence-based hiring case plus keyword coverage; skills plus relevant adjacent/omitted experience.
- The standard defines a reproducible, evidence-based keyword-coverage calculation and its limitations; the summary percentage links directly to the calculation paragraph.
- The generation workflow identifies mandatory source files, evidence classification, targeted questions and a no-generation gate.
- The workflow requires a tailoring report that explains retained, compressed and omitted content, keyword coverage and adjacent experience surfaced in the summary.
- Resume content, generator implementation, formatting definitions and document layout remain unchanged.

## Subtasks

- [x] Inspect existing summary guidance | Confirmed that paragraph count, keyword scoring and adjacent-experience disclosure were not enforced.
- [x] Record task scope and allocation | Updated acceptance criteria and assigned the policy change beneath resume-fit.
- [x] Enforce three-paragraph summary | Define the fixed paragraph order and required content.
- [x] Define vacancy keyword coverage | Specify evidence mapping, weights, formula and limitations.
- [x] Link keyword coverage | Require the percentage run to link directly to the calculation paragraph.
- [x] Document source review and questions | Require baseline/supporting-source review and targeted clarification before generation.
- [x] Validate documentation and target checks | Run link, language, repetition and relevant target checks; inspect the final diff.
- [x] Stack policy beneath resume-fit | Keep reusable policy in a lower PR and preserve resume-fit as the top branch.
- [ ] Integrate merged policy into resume-fit | After PR #12 merges, merge main into resume-fit and rerun top-PR checks.

## Pull-request allocation

- PR #11: original summary guidance, merged into main.
- PR #12: this reusable three-paragraph summary and keyword-coverage policy; draft, targeting main.
- PR #5: vacancy-specific resume-fit top PR; currently targets the PR #12 branch.
