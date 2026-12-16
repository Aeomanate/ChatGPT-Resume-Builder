# Legacy Harness commit validation

## Original request

“Add to the harness and this repo a new ci option: ignore harness for the commits. So all existing old PRs would be merges as is but with possible checks. Thus, we can make for old prs before the harness integration a warning-only mode.”

## Severity

Additive

## Context and constraints

- Harness PR #12 is merged; reusable consumer CI now supports `enforce` (default), `warn` and `ignore`.
- This consumer uses warning-only mode only for pull requests created before Harness adoption; new PRs remain strict.
- Warning mode relaxes only commit-subject enforcement. Harness baseline checks, repetition checks, work-context evidence and resume-builder builds remain blocking.
- The caller continues using the reusable workflow from `@main`; do not point it at a feature branch.
- The current legacy PRs are #5 and #9. Use a temporary PR-number cutoff of 9 and remove it after both are merged.
- Warning mode records the commit-check output and continues only for commit-subject violations; the Harness workflow, baseline, repetition, work-context and target checks remain blocking.
- The range checker currently stops at the first invalid subject. Aggregating every legacy violation is tracked separately in Harness Task 08; do not rewrite the existing PR history.
- PR #5's Harness run 49844921309 failed before validation because the base branch is another open PR: GitHub supplied the lower PR's synthetic merge commit as the base parent, while the workflow expected the lower branch head. The resume-builder workflow passed on that head. The immediate stack path is to merge PR #9, merge the resulting main into `resume-fit`, then retarget PR #5 to `main`.

## Acceptance criteria

- PRs #5 and #9 run the full commit-subject check and report violations as GitHub warnings.
- Other Harness and target CI checks remain blocking.
- PRs numbered above 9 use strict commit-subject enforcement.
- The selected mode and commit-check log are preserved in Harness CI evidence.
- The temporary cutoff is removed after PRs #5 and #9 are merged.

## Subtasks

- [x] Configure legacy PR mode | Set warning-only mode for PRs up to #9 and strict mode for later PRs.
- [x] Validate consumer warning mode | PR #9 run 49841487143 used `warn`, emitted a commit-subject warning, and passed workflow validation, Harness baseline, repetition review, work-context packaging and target checks.
- [ ] Remove legacy cutoff | Restore default strict enforcement after PRs #5 and #9 merge.
- [ ] Validate top PR after lower merge | After PR #9 merges, merge the resulting `main` into `resume-fit`, retarget PR #5 to `main`, and rerun full CI.

## Pull-request allocation

- PR #9: consumer caller configuration and migration record.
- PR #5: receives the lower-branch update through a merge commit; no vacancy content changes.
- Dependency: Harness PR #12 is merged to `main`; PR #9 run 49841487143 validated the caller against Harness 1.2 from `main` while the committed gitlink remains pinned to 1.1.

## Validation evidence

- [x] Warning-only behavior | Harness consumer CI run [49841487143](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/49841487143) selected `commit-check-mode: warn`, emitted a GitHub warning for the legacy commit-subject violation, and passed workflow validation, Harness baseline, changed-file repetition review, work-context packaging, target adapter and aggregate enforcement. The evidence artifact was uploaded.
- [ ] Aggregate legacy diagnostics | Harness Task 08 tracks reporting all invalid authored commits rather than stopping at the first failure.
- [ ] Remove legacy cutoff | After PRs #5 and #9 merge, restore strict commit validation for all PRs.

## Follow-up backlog

- [ ] Support stacked PR base merge refs | Harness consumer CI should validate PRs targeting an open lower PR branch without assuming the synthetic merge ref's first parent equals the lower branch head. Evidence: PR #5 run 49844921309. Current workaround: merge the lower PR before retargeting the top PR.
- [ ] Aggregate commit-range diagnostics | Harness Task 08 should report every invalid authored subject in warning mode instead of stopping at the first. Preserve the six legacy subjects; do not rewrite history.
- [ ] Configure bump automation token | Follow .ai/tasks/02-configure-harness-bump-token/README.md.
- [ ] Remove the temporary warning cutoff | After PRs #5 and #9 merge, make strict enforcement the only consumer mode.
