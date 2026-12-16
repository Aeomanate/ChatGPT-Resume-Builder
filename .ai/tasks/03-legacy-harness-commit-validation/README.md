# Legacy Harness commit validation

## Original request

“Add to the harness and this repo a new ci option: ignore harness for the commits. So all existing old PRs would be merges as is but with possible checks. Thus, we can make for old prs before the harness integration a warning-only mode.”

## Severity

Additive

## Context and constraints

- Harness PR #12 is merged; reusable consumer CI supports `enforce` (default), `warn` and `ignore`.
- Warning-only mode is retained only for the pre-Harness PR #5; PR #9 is merged.
- Warning mode relaxes only commit-subject enforcement. Harness baseline checks, repetition checks, work-context evidence and resume-builder builds remain blocking.
- The caller continues using the reusable workflow from `@main`; do not point it at a feature branch.
- The temporary PR-number cutoff of 9 remains until PR #5 is merged; all newer PRs use strict enforcement.
- The range checker records the first invalid subject. Aggregating every legacy violation remains tracked in Harness Task 08; do not rewrite existing PR history.
- PR #5 was stacked on the policy branch from PR #14. Clean-history replacement PR #18 has now merged into `dev`; retarget PR #5 to `dev` and rerun full CI. Do not merge vacancy-specific content directly to `main`.
- PR #5's earlier stacked-base CI failure was caused by GitHub's synthetic merge ref not matching the lower PR branch head; merging the lower PR into `dev` before retargeting avoids that stack dependency.

## Acceptance criteria

- PR #5 reports legacy commit-subject violations as warnings.
- Other Harness and target CI checks remain blocking.
- PRs numbered above 9 use strict commit-subject enforcement.
- The selected mode and commit-check log are preserved in Harness CI evidence.
- The temporary cutoff is removed after PR #5 merges into `dev`.

## Subtasks

- [x] Configure legacy PR mode | Set warning-only mode for PRs up to #9 and strict mode for later PRs.
- [x] Validate consumer warning mode | PR #9 run 49841487143 used `warn` and passed the remaining CI gates.
- [ ] Remove legacy cutoff | Restore default strict enforcement after PR #5 merges into dev.
- [ ] Validate top PR after lower merge | After PR #18 merged into dev, retarget PR #5 to dev and rerun full CI.

## Pull-request allocation

- PR #9: consumer caller configuration and migration record; merged.
- PR #5: vacancy-specific resume-fit; retarget to `dev` after PR #14 merges.
- Dependency: Harness PR #12 is merged to `main`; PR #9 run 49841487143 validated the caller against Harness 1.2 while the committed gitlink remains pinned to 1.1.

## Validation evidence

- [x] Warning-only behavior | Harness consumer CI run [49841487143](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/49841487143) selected `commit-check-mode: warn`, emitted a GitHub warning for the legacy commit-subject violation, and passed workflow validation, Harness baseline, changed-file repetition review, work-context packaging, target adapter and aggregate enforcement.
- [ ] Aggregate legacy diagnostics | Harness Task 08 tracks reporting all invalid authored commits rather than stopping at the first failure.
- [ ] Remove the temporary warning cutoff | After PR #5 merges into dev, make strict commit validation the only consumer mode.

## Follow-up backlog

- [ ] Support stacked PR base merge refs | Harness consumer CI should validate PRs targeting an open lower PR branch without assuming the synthetic merge ref's first parent equals the lower branch head. Evidence: PR #5 run 49844921309. Current target workflow instead merges the lower PR into dev before retargeting the top PR.
- [ ] Aggregate commit-range diagnostics | Harness Task 08 should report every invalid authored subject in warning mode instead of stopping at the first. Preserve the six legacy subjects; do not rewrite history.
- [ ] Configure bump automation token | Follow .ai/tasks/02-configure-harness-bump-token/README.md.
- [ ] Remove the temporary warning cutoff | After PR #5 merges into dev, make strict enforcement the only consumer mode.
