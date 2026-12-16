# Summary writing guidance

## Original request

“The latest resume generation produced visually well-composed skills and experience. But the summary isn't so nit. Ensure that summary rules explicitly say what to do with the summary. Provide fixes in workflow and/or rules.”

## Severity

Substantial

## Context and constraints

- The existing policy required tailored summaries to explain candidate fit and concrete value, but did not define a practical writing or review method.
- PR #5 owns vacancy-specific resume content. This task changes reusable resume-content policy and generation procedure only.
- Do not change the current resume content, generator implementation, formatting definitions or document layout.

## Acceptance criteria

- The resume-content standard defines the summary's purpose, evidence selection, role-specific value, prose quality and common failure patterns.
- The generation workflow gives a clear drafting sequence and an independent summary review gate.
- The guidance preserves flexibility in paragraph count and does not force a rigid template.
- The change leaves resume content and document formatting untouched.

## Subtasks

- [x] Inspect existing summary guidance | Confirm the gap between the fit/value requirement and the missing writing method.
- [x] Implement summary writing guidance | Add summary quality policy and a practical drafting/review sequence.
- [x] Remove duplicate summary guidance | Keep quality criteria in the standard and make the workflow procedural.
- [x] Validate documentation and target checks | Markdown links, English policy, semantic inputs, changed-document repetition and PR CI passed.
- [x] Stack beneath resume-fit | PR #5 targets this lower branch through a merge commit; its vacancy-specific diff remains separate.
- [x] Record actual PR allocation | Point the task record to the created lower PR #11.

## Pull-request allocation

- PR #11: summary policy and generation workflow; PR #5 remains the vacancy-specific top PR and depends on this branch.
