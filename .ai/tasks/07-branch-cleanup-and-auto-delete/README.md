# Branch cleanup and automatic post-merge deletion

## Original request

Clean up the repository branch list. The repository owner will delete obsolete branches and configure automatic deletion of merged feature branches.

## Context and constraints

- Keep `main` as the release branch and `dev` as the integration branch. Preserve `resume-fit` and every `resume-tailoring/*` branch as persistent vacancy-specific history.
- Never delete or automatically delete `main`, `dev`, `resume-fit` or any `resume-tailoring/*` branch.
- Feature and maintenance PRs target `dev`; the single release PR targets `main`.
- PR merges remain explicitly authorized by the repository owner. Do not enable automatic PR merging.
- GitHub's **Automatically delete head branches** setting is a repository setting, not a branch-ruleset rule. Use it for merged feature branches, and use a branch ruleset to protect persistent branches from deletion and force-pushes.

## Branches identified for owner cleanup

Merged into `dev` and safe to delete after final confirmation:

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

Superseded or closed work; delete after final confirmation that no work needs recovery:

- `automation/bump-harness`
- `general-resume-releases`
- `general-resume-releases-clean`
- `release-batching`
- `resume-summary-contract`
- `resume-summary-policy`
- `resume-summary-policy-clean`

Needs a separate preservation decision; do not delete as part of the bulk cleanup:

- `layout-spacing` — it contains eight commits ahead of `dev`, including resume formatting, generator tests and documentation changes. Review whether any unique work should be retained or cherry-picked before deletion.

## Acceptance criteria

- [ ] Repository owner deletes the ten merged branches listed above.
- [ ] Repository owner confirms the seven superseded branches contain no work worth retaining, then deletes them.
- [ ] Review and resolve `layout-spacing` separately.
- [ ] Keep `main`, `dev`, `resume-fit` and every `resume-tailoring/*` branch present and protected from deletion.
- [ ] Limit automatic post-merge deletion to ordinary feature branches; confirm tailoring branches are excluded by branch protection/ruleset.
- [ ] Enable GitHub repository setting **Automatically delete head branches** only after persistent-branch protections are verified; use it for ordinary feature branches.
- [ ] Add/update a branch ruleset covering `main`, `dev` and `resume-fit`: prevent deletion and force-pushes; require PR-based changes to `main` and `dev`.
- [ ] Do not enable auto-merge; each PR merge still requires explicit owner authorization.
- [ ] Verify the final branch list retains all persistent release/integration and vacancy-tailoring branches, plus currently active feature branches.

## Subtasks

- [ ] Protect persistent branches | Add branch ruleset protection for main, dev, resume-fit and resume-tailoring/*.

## Scope boundary

- Per-company/per-vacancy branch naming and domain-tag selection are owned by the Development release batching task; this task owns deletion protection only.

## Evidence

Branch inventory and PR history reviewed on 2026-12-16. The cleanup list excludes the open `dev → main` PR #22 and open `resume-fit → dev` PR #5.
