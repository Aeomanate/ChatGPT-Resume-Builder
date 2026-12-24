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

## Current inventory

See [the 2026-12-17 branch inventory](artefacts/branch-inventory-2026-12-17.md). It records 42 branches, the persistent and active-PR exceptions, 15 behind-only candidates and 22 branches with unique commits requiring review.

## Acceptance criteria

- Permanent branches are limited to `main`, `dev`, `resume-fit` and any `resume-tailoring/*` branches.
- Temporary feature branches exist only while an active PR owns them.
- All 22 branches with commits ahead of `dev` are reviewed; unique useful work is preserved or transferred before deletion.
- All 15 behind-only candidates and confirmed-superseded branches are deleted after owner authorization.
- Persistent branches are protected against deletion and force-pushes.
- Automatic head-branch deletion applies only to ordinary merged feature branches.
- PR merges remain explicit owner decisions; auto-merge is disabled.
- Final branch inventory contains only permanent branches and active PR branches.

## Subtasks

- [x] Inventory and classify branches | Snapshot 42 refs and compare every nonpersistent branch with `dev`.
- [ ] Review unique work | Review 22 ahead branches, including resume content, policies, release changes and layout-spacing.
- [ ] Remove obsolete branches | Delete behind-only and confirmed-superseded refs after owner authorization and tool access.
- [ ] Protect persistent branches | Add deletion and force-push protection for main, dev, resume-fit and resume-tailoring/*.
- [ ] Configure feature cleanup | Enable automatic deletion only after persistent-branch protection is verified.
- [ ] Verify final branch inventory | Confirm only permanent and active-PR branches remain.

## Scope boundary

- Per-company/per-vacancy branch naming and domain-tag selection belong to the Development release batching task.
- This task owns branch cleanup, deletion protection and automatic post-merge deletion only.
- Repository settings and destructive branch deletion require explicit owner authorization at execution time.

## Evidence

Branch inventory and PR history reviewed on 2026-12-17; see the dated artefact. No branches were deleted. `MainProtect` covers only `main`; `delete_branch_on_merge` is false. The connector currently exposes no branch deletion, ruleset-write or repository-settings-write action.


## Follow-up request — clean up dead branches

Original request (2026-12-24):

> Proceed with cleanup of dead branches.

### Scope and constraints

- Preserve `main`, `dev`, `resume-fit` and every `resume-tailoring/*` branch.
- Preserve branches with an open PR, unmerged unique commits, active vacancy work or unclear ownership.
- Delete only branches whose complete commit history is already reachable from the current `main` or `dev` and whose purpose is not a persistent user workflow.
- Do not delete a branch merely because it is behind `dev`; verify its commits are represented in a protected branch and that it has no unique useful state.
- Branch deletion is destructive but explicitly authorized by this request for safely classified dead branches. Do not change repository settings or protection rules without a separate reviewed implementation.
- Update the stale inventory from current refs; preserve a dated evidence report with classifications and exact heads.

### Acceptance criteria

- Current branch inventory is captured from the latest repository state.
- Every nonpersistent branch is classified as protected, active, safely integrated, or requiring manual review.
- Only safely integrated, inactive branches are deleted.
- No unmerged unique commit, vacancy history, active PR head or uncertain work is lost.
- Final branch list and deleted branch list are verified from GitHub after cleanup.
- Record any branches retained and why; record any connector limitation that prevents deletion.

### Ordered subtasks

- [ ] Record dead-branch cleanup request | Preserve this request and define safe deletion criteria.
- [ ] Refresh current branch inventory | Compare every branch with main/dev and active PRs.
- [ ] Classify branches by reachability and purpose | Separate safe integrated refs from unique or protected work.
- [ ] Delete verified dead branches | Delete only inactive refs fully represented in main/dev.
- [ ] Verify final branch inventory | Re-fetch refs and confirm protected/active branches remain.
- [ ] Review cleanup automation | Identify a safe repeatable cleanup script or settings change without deleting persistent branches.
