# Legacy Harness commit validation

## Original request

“Add to the harness and this repo a new ci option: ignore harness for the commits. So all existing old PRs would be merges as is but with possible checks. Thus, we can make for old prs before the harness integration a warning-only mode.”

## Severity

Additive

## Context and constraints

- Harness PR #12 adds `commit-check-mode` to reusable consumer CI with `enforce` (default), `warn` and `ignore`.
- This consumer must use warning-only mode only for pull requests created before Harness adoption; new PRs remain strict.
- Warning mode relaxes only commit-subject enforcement. Harness baseline checks, repetition checks, work-context evidence and resume-builder builds remain blocking.
- The caller must continue using the reusable workflow from `@main`; do not point it at the feature branch.
- The current open legacy PRs are #5 and #9. Use a temporary PR-number cutoff of 9 and remove it after both are merged.

## Acceptance criteria

- PRs #5 and #9 run the full commit-subject check and report violations as GitHub warnings.
- Other Harness and target CI checks remain blocking.
- PRs numbered above 9 use strict commit-subject enforcement.
- The selected mode and commit-check log are preserved in Harness CI evidence.
- The temporary cutoff is removed after legacy PRs #5 and #9 are merged.

## Subtasks

- [ ] Configure legacy PR mode | Set warning-only mode for PRs up to #9 and strict mode for later PRs.
- [ ] Validate consumer warning mode | Confirm commit violations warn while all other checks remain blocking.
- [ ] Remove legacy cutoff | Restore default strict enforcement after PRs #5 and #9 merge.

## Pull-request allocation

- PR #9: consumer caller configuration and migration record.
- PR #5: receives the lower-branch update through a merge commit; no vacancy content changes.
- Dependency: Harness PR #12 must merge to `main` before the caller can pass the new input.
