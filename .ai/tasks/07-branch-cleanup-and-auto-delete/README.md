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

See [the 2026-12-24 branch inventory](artefacts/branch-inventory-2026-12-24.md). It records 44 refs, 19 safely classifiable cleanup candidates, 20 branches with unique unmerged content, and the persistent/active exceptions.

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

### Follow-up plan — guarded cleanup execution

- [x] Plan guarded one-time cleanup workflow | Record exact-ref, reachability, open-PR and protected-pattern checks.
- [x] Review stale Harness pin branches | Confirm four branches only change .harness and their pins are ancestors of the current pin.
- [x] Implement guarded one-time cleanup workflow | Delete only the exact manifest refs after live safety checks.
- [ ] Verify cleanup workflow output | Confirm approved refs are removed and persistent/unique refs remain.
- [ ] Verify branch deletion workflow | Confirm approved refs are removed and protected/unique refs remain.

**Execution dependency:** consumer `main` is at `22d268adf851f03d6175f385893753f570900194` and `dev` is at `b7c139bc43e81dfedccf8541be06b0b332a5f8fe`; the refs have diverged (main has 2 commits not in dev; dev has 3 commits not in main). Merge the main-to-dev synchronization PR before merging this feature PR.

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
- Superseded Harness-pin branches may be deleted only when `.harness` is their sole changed path and their exact old pin is an ancestor of the current stable pin.
- The one-time cleanup workflow runs only on a `dev` push that changes the approved manifest; it has no manual dispatch trigger.
- Before deletion, the workflow rechecks the exact expected branch SHA, absence of an open PR, protected-name rules and ancestry from `main`/`dev`.
- The workflow is idempotent, fails closed on changed refs or uncertain ancestry, and logs every deletion/skip.
- No unmerged unique commit, vacancy history, active PR head or uncertain work is lost.
- Final branch list and deleted branch list are verified from GitHub after cleanup.
- Record any branches retained and why; record any connector limitation that prevents deletion.

### Ordered subtasks

- [ ] Record dead-branch cleanup request | Preserve this request and define safe deletion criteria.
- [x] Record requested dead-branch cleanup | Preserve the exact subtask label used by the first task-capture commit.
- [x] Refresh current branch inventory | Compare every branch with main/dev and active PRs.
- [x] Classify branches by reachability and purpose | Separate safe integrated refs from unique or protected work.
- [ ] Delete verified dead branches | Delete only inactive refs fully represented in main/dev.
- [ ] Verify final branch inventory | Re-fetch refs and confirm protected/active branches remain.
- [x] Review cleanup automation | Identify a safe repeatable cleanup script or settings change without deleting persistent branches.

## Current execution findings

- Repository setting `delete_branch_on_merge` is already `true`; ordinary merged PR head branches are automatically deleted.
- Ruleset `MainProtect` protects the default branch and `dev` against deletion and non-fast-forward updates. It does not include `resume-fit` or `resume-tailoring/*`; persistent-branch deletion protection remains outstanding.
- No open PRs were present during the 2026-12-24 inventory.
- The connected GitHub interface exposes branch listing/comparison and ref updates, but no branch deletion action. The plan is to use a one-time, manifest-limited workflow on the next approved `dev` push; it will recheck exact heads, open PRs, reachability and protected names before deleting.
- No branch has been deleted yet.

### Guarded cleanup implementation

- Main-to-dev synchronization PR [#45](https://github.com/Aeomanate/ChatGPT-Resume-Builder/pull/45) merged as `4f6ef6c07a2477bd609b45c951f9bcd1587d2c9a` after full consumer CI and Windows package inspection passed.
- Added a one-time cleanup workflow triggered only by a `dev` push that changes the exact approved manifest; there is no manual dispatch.
- The manifest contains 15 branches already reachable from `dev` and four obsolete Harness-pin branches whose only target diff is `.harness`; all four old pins were verified as ancestors of the current stable Harness pin.
- The runner preflights every candidate before deleting any: exact branch head, no open PR, protected branch patterns, integrated ancestry or the stricter superseded-pin proof. It rechecks head and open PR immediately before each deletion.
- Added Node built-in tests for integrated refs, changed heads, open PRs, unmerged work, protected branches, superseded pins, idempotent missing refs, duplicate manifest entries and event restrictions.
- Branch deletion executes only after this PR is reviewed and merged into `dev`; no refs have been deleted yet.

### Exact-head fast validation

- Consumer CI [run 51531889579](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51531889579) passed the commit-subject gate, workflow validation, Harness baseline checks, branch cleanup safety tests, fast repetition review and isolated target checks.
- Full target inventory/build and the Windows resume build were skipped while the PR was draft. Ready-for-review CI is required before merge.
