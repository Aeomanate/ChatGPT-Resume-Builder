# Global paragraph spacing

## Original request

Historical reconstruction from the user's request on 2026-12-14: set paragraph spacing after to zero globally for skills, experience and summary content; retain intentional spacing before sections; compress content rather than cutting source facts.

## Severity

Fixes

## Context and constraints

- Apply `after: 0` to every paragraph style, not only selected content kinds.
- Keep intentional `before` spacing unchanged so section starts remain distinct.
- Preserve all source-supported content; the spacing change is not permission to shorten or remove evidence.
- Keep the rule in the canonical formatting configuration and cover it with regression tests.

## Acceptance criteria

- Every paragraph style has zero spacing after.
- Tests reject any paragraph style with nonzero spacing after.
- Repository documentation states the global rule and preserves the distinction between spacing before and after content.

## Subtasks

- [x] Set zero spacing after every paragraph style | Apply the global formatting change to all paragraph styles.
- [x] Test zero spacing after every paragraph style | Add regression coverage for every configured style.
- [x] Document spacing and content-preservation rule | Document the global rule while retaining the user's content-preservation constraint.

## Historical commit mappings

| Commit SHA | Original task | Subtask label | Reason |
|---|---|---|---|
| cb7e8d008b0104140965a3bc4d46932c9874e56a | Global paragraph spacing | Set zero spacing after every paragraph style | Changes all paragraph-style after-spacing values to zero. |
| 993437d5b51ea77577f87dab952b774d301f8864 | Global paragraph spacing | Test zero spacing after every paragraph style | Adds a regression test covering every configured paragraph style. |
| 5397caafb98508ccfae9c6204a01e3e489bc22ce | Global paragraph spacing | Document spacing and content-preservation rule | Records the explicit spacing exception and preserves intentional before-spacing. |
| 0d9b0bd95e1ad820c5e403e57f94d2e6fc3bc544 | Global paragraph spacing | Document spacing and content-preservation rule | Documents the global zero-after rule in the generator README. |
| 48b758f79c8337f23e5c2d01883fbb8c5d39fc31 | Global paragraph spacing | Document spacing and content-preservation rule | Keeps the global spacing rule aligned with the user's instruction to compress rather than cut content. |
