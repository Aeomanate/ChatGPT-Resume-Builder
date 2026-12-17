# Branch cleanup and automatic post-merge deletion

## Original request

“Clean up the repository branch list. The repository owner will delete obsolete branches and configure automatic deletion of merged feature branches.”

## Severity

Substantial

## Context and constraints

- Keep `main` as the release branch and `dev` as the integration branch.
- Preserve `resume-fit` and every `resume-tailoring/*` branch as persistent vacancy-specific history. The user's desired permanent branch set is `main`, `dev` and those resume branches; other branches should exist only while their PR is active.
- Never delete or automatically delete `main`, `dev`, `resume-fit` or any `resume-tailoring/*` branch.
- Feature and maintenance PRs target `dev`; the single release PR targets `main`.
- PR merges remain explicitly authorized by the repository owner; do not enable automatic PR merging.
- GitHub's **Automatically delete head branches** setting is a repository setting, not a branch-ruleset rule.
- Use repository settings for ordinary merged-feature cleanup and branch rulesets to protect persistent branches.
- Backlog capture only. PR #38 restores this task record; implementation remains a separate focused task. Do not create a standalone PR solely for task-record changes.

## Branches identified for owner cleanup

Merged into `dev`; delete only after final confirmation:

- `automation/bump-harness-1-2`
- `baseline-enrichment`
- `dev-release-policy`
- `general-resume-publishing`
- `harness/consumer-integration-20261216`
- `harness-bump-fix`
- `pr-stack-policy`
- `release-task-records`
- `resume-summary-guidance`
- `summary-policy-dev`

Superseded or closed work; verify no recovery value before deletion:

- `automation/bump-harness`
- `general-resume-releases`
- `general-resume-releases-clean`
- `release-batching`
- `resume-summary-contract`
- `resume-summary-policy`
- `resume-summary-policy-clean`

Requires a separate preservation decision:

- `layout-spacing` — eight commits ahead of `dev`, including resume formatting, generator tests and documentation changes. Review unique work before any deletion.

## Acceptance criteria

- [ ] Confirm and delete the ten merged branches listed above.
- [ ] Review the seven superseded branches for unique work, then delete only those with no recovery value.
- [ ] Review `layout-spacing` and preserve or transfer unique work before deciding its fate.
- [ ] Keep `main`, `dev`, `resume-fit` and every `resume-tailoring/*` branch present and protected from deletion.
- [ ] Configure branch protections against deletion and force-pushes for persistent branches.
- [ ] Enable **Automatically delete head branches** only after persistent-branch protection is verified.
- [ ] Verify automatic cleanup applies only to ordinary feature branches.
- [ ] Require PR-based changes to `main` and `dev`; do not enable auto-merge.
- [ ] Verify the final branch inventory retains all persistent branches and active feature branches.

## Subtasks

- [ ] Inventory and classify branches | Confirm merged, superseded, active and preservation-required branches.
- [ ] Protect persistent branches | Add deletion and force-push protection for main, dev, resume-fit and resume-tailoring/*.
- [ ] Configure feature cleanup | Enable automatic deletion only after persistent-branch protection is verified.
- [ ] Verify final branch inventory | Confirm persistent and active branches remain intact.

## Scope boundary

- Per-company/per-vacancy branch naming and domain-tag selection belong to the Development release batching task.
- This task owns branch cleanup, deletion protection and automatic post-merge deletion only.
- Repository settings and destructive branch deletion require explicit owner authorization at execution time.

## Evidence

Branch inventory and PR history reviewed on 2026-12-17. The recorded branch list is a prior snapshot, not the current complete inventory. Refresh the branch list and compare every non-resume branch against `dev`; preserve unique work before deletion. The `MainProtect` ruleset currently protects `main`; `dev` and resume-branch protection still require verification.
