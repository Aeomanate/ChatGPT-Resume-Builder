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
- [x] Review unique work | Review 20 retained branches; the two additional ahead refs are protected/active resume branches.
- [ ] Remove obsolete branches | Delete behind-only and confirmed-superseded refs after owner authorization and tool access.
- [ ] Protect persistent branches | Add deletion and force-push protection for main, dev, resume-fit and resume-tailoring/*.
- [ ] Configure feature cleanup | Enable automatic deletion only after persistent-branch protection is verified.
- [x] Verify final branch inventory | Confirm only permanent and active-PR branches remain.

### Follow-up plan — guarded cleanup execution

- [x] Plan guarded one-time cleanup workflow | Record exact-ref, reachability, open-PR and protected-pattern checks.
- [x] Review stale Harness pin branches | Confirm four branches only change .harness and their pins are ancestors of the current pin.
- [x] Implement guarded one-time cleanup workflow | Delete only the exact manifest refs after live safety checks.
- [x] Verify cleanup workflow output | Confirm approved refs are removed and persistent/unique refs remain.
- [x] Verify branch deletion workflow | Confirm approved refs are removed and protected/unique refs remain.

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

- [x] Record dead-branch cleanup request | Preserve this request and define safe deletion criteria.
- [x] Record requested dead-branch cleanup | Preserve the exact subtask label used by the first task-capture commit.
- [x] Refresh current branch inventory | Compare every branch with main/dev and active PRs.
- [x] Classify branches by reachability and purpose | Separate safe integrated refs from unique or protected work.
- [x] Delete verified dead branches | Delete only inactive refs fully represented in main/dev.
- [x] Verify final branch inventory | Re-fetch refs and confirm protected/active branches remain.
- [x] Review cleanup automation | Identify a safe repeatable cleanup script or settings change without deleting persistent branches.

## Current execution findings

- Repository setting `delete_branch_on_merge` is already `true`; ordinary merged PR head branches are automatically deleted.
- Ruleset `MainProtect` protects the default branch and `dev` against deletion and non-fast-forward updates. It does not include `resume-fit` or `resume-tailoring/*`; persistent-branch deletion protection remains outstanding.
- No open PRs were present during the 2026-12-24 inventory.
- The connected GitHub interface exposes no direct branch-deletion action; the approved one-time GitHub Actions workflow performed the deletion after PR #46 merged to `dev`.
- Cleanup workflow [run 51532945159](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51532945159) succeeded and deleted all 19 manifest entries; no candidate was already absent and no safety check was bypassed.

### Guarded cleanup implementation

- Main-to-dev synchronization PR [#45](https://github.com/Aeomanate/ChatGPT-Resume-Builder/pull/45) merged as `4f6ef6c07a2477bd609b45c951f9bcd1587d2c9a` after full consumer CI and Windows package inspection passed.
- Added a one-time cleanup workflow triggered only by a `dev` push that changes the exact approved manifest; there is no manual dispatch.
- The manifest contains 15 branches already reachable from `dev` and four obsolete Harness-pin branches whose only target diff is `.harness`; all four old pins were verified as ancestors of the current stable Harness pin.
- The runner preflights every candidate before deleting any: exact branch head, no open PR, protected branch patterns, integrated ancestry or the stricter superseded-pin proof. It rechecks head and open PR immediately before each deletion.
- Added Node built-in tests for integrated refs, changed heads, open PRs, unmerged work, protected branches, superseded pins, idempotent missing refs, duplicate manifest entries and event restrictions.
- PR #46 merged into `dev` as `6b9c3e6b7c683dd5955634a402b16df2fa1566bc`; cleanup workflow [run 51532945159](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51532945159) deleted the 19 approved refs.

### Exact-head fast validation

- Consumer CI [run 51531889579](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51531889579) passed the commit-subject gate, workflow validation, Harness baseline checks, branch cleanup safety tests, fast repetition review and isolated target checks.
- Full target inventory/build and the Windows resume build were skipped while the PR was draft. Ready-for-review CI is required before merge.

### Cleanup execution result

- [Detailed deletion and remaining-branch report](artefacts/branch-cleanup-results-2026-12-24.md).
- The repository now has 24 branch refs: 20 unique unmerged-work branches, `main`, `dev`, persistent `resume-fit`, and active vacancy branch `resume/globallogic-python-ai-irc310427`.
- The cleanup PR head was also removed automatically by the existing `delete_branch_on_merge=true` repository setting.
- Main is now an ancestor of dev; `main...dev` reports 13 commits ahead and 0 behind.
- Remaining follow-ups: review the 20 unique branches before any further deletion, and add deletion protection for `resume-fit` and `resume-tailoring/*` because `MainProtect` currently covers only main/dev.


## Review remaining unique-work branches (#3)

**Continuation request (2026-12-24):** Continue the approved dead-branch cleanup by reviewing the 20 branches retained because they appeared to contain unique unmerged work.

### Problem

The first cleanup removed 19 safely integrated refs, but retained 20 branches with unique commits or unclear ownership. Their continued existence is not proof that they are still useful; each needs a current content and history review.

### Scope and constraints

- Review the 20 branches in the 2026-12-24 cleanup report, plus any new nonpersistent inactive branches discovered in the refreshed inventory.
- Compare each branch against current `main` and `dev`; inspect its closed PR, task records and unique file changes.
- Preserve user resume content, active vacancy work, persistent branches and anything with unclear ownership.
- Delete only branches whose entire useful content is already integrated or explicitly superseded by a later merged change, with evidence recorded.
- Do not delete merely because a PR is closed unmerged, because a branch is behind, or because another branch has a similar name.
- Use the existing guarded cleanup manifest/workflow; no manual dispatch and no direct branch deletion.
- Do not change repository settings or protection rules in this subtask.

### Acceptance criteria

- Refresh exact branch heads, PR associations and current main/dev ancestry.
- Classify each candidate as protected/active, already integrated, demonstrably superseded, unique work to preserve, or manual review required.
- For every deletion candidate, record the exact head SHA, relevant PR/task evidence and why no unique content is lost.
- Add only proven-safe refs to a separate cleanup manifest update; retain every uncertain branch.
- Run the guarded cleanup workflow through its approved dev-push path and verify all results.
- Update the dated inventory and preserve all branch history; no rebasing, force-pushing or rewriting.

### Ordered subtasks

- [x] Review remaining branches | Capture exact branch heads and preserve unique work before cleanup.
- [x] Refresh branch and PR inventory | Capture current refs, exact heads, PR states and main/dev ancestry.
- [x] Review each retained branch | Compare unique commits, file changes, task ownership and superseding merged work.
- [x] Classify deletion candidates | Require positive evidence that useful content is already represented elsewhere.
- [ ] Update guarded cleanup manifest | Include only exact verified heads and preserve uncertain refs.
- [ ] Validate and execute cleanup | Use the existing workflow and confirm every deletion/skip.
- [x] Update branch inventory and evidence | Record exact outcomes and remaining manual-review items.


## Historical commit mappings

| Commit SHA | Original task | Subtask label | Reason |
|---|---|---|---|
| ec47424e726facea3a29923b314b9d85cb703808 | Branch cleanup and automatic post-merge deletion | Refresh branch and PR inventory | The initial request/plan commit used a non-canonical subject; preserve it and map it to the inventory review task. |


### Remaining-branch review result

- [Detailed retained-branch review with exact heads and evidence](artefacts/retained-branch-review-2026-12-24.md).
- Current snapshot: 25 refs; 20 retained unique-work branches; permanent `main`/`dev`, persistent `resume-fit`, active `resume/globallogic-python-ai-irc310427`, and this review branch.
- All 20 retained candidates have commits not reachable from current `dev`; no candidate meets the existing cleanup workflow's integrated-branch deletion rule.
- No cleanup manifest update and no deletion were performed. The existing workflow was not weakened to accept non-ancestor branches.
- Keep `general-resume-releases-clean` until Task 05's original publishing request and acceptance history is recovered into the canonical task records.
- Keep both fidelity branches and both vacancy-lifecycle branches until their distinct task/standard history is reconciled, despite matching content blobs in some files.
- Outstanding admin work: extend persistent-branch deletion/force-push protection to `resume-fit` and `resume-tailoring/*`.
| 15ebe7e36c8ff9ecd83d9df41e6b721ae977cd85 | Branch cleanup and automatic post-merge deletion | Review each retained branch | Adds the exact-head branch review artefact and classification evidence for this task. |


### Post-review verification after PR #59 (2026-12-24)

- Branch-review PR [#59](https://github.com/Aeomanate/ChatGPT-Resume-Builder/pull/59) merged into `dev` as `00cbdfa90a6c11f278759d5180b6fef8a5996578`.
- Exact-head CI [run 51586388344](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51586388344) passed all five jobs; task/commit validation passed all six authored commits.
- Main-to-dev synchronization PR [#58](https://github.com/Aeomanate/ChatGPT-Resume-Builder/pull/58) merged as `dcaa4f36a99f8153f458963a07c839ad6b43ab8a`.
- Main `d997f7f627e1edd383e72a01960805d3b27bd8fa` is an ancestor of dev `00cbdfa90a6c11f278759d5180b6fef8a5996578`; dev is 10 commits ahead and 0 behind.
- Final branch inventory: 24 refs, zero open PRs, 20 retained unique-work branches, plus main/dev, persistent `resume-fit` and active vacancy branch `resume/globallogic-python-ai-irc310427`.
- The 20 retained branches remain untouched because none is fully reachable from main/dev. No cleanup manifest change or deletion was made.
- Post-merge consumer CI [run 51586589245](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51586589245) passed Harness pin freshness, repository utility tests and Harness/target validation; Windows was correctly skipped for the task-only changes.


## Recover Task 05 publishing history (#5)

**Trigger:** Review of `general-resume-releases-clean` found that its publisher workflow is byte-identical to current `dev`, but the branch contains the fuller original Task 05 publishing history. Canonical Task 05 already exists on `dev`; it lacks the original PR #15 allocation and exact five-commit mapping table.

### Problem

The publisher is active and has successfully produced stable releases, but its original task record is stranded on a retained branch. Deleting that branch without reconciling the missing history would lose the original PR #15 allocation, explicit no-placeholder release-note criterion and exact source commit ownership.

### Scope and constraints

- Recover only `.ai/tasks/05-general-resume-publishing/README.md` into the canonical task directory.
- Preserve the original request wording, scope, constraints and subtask history.
- Record the exact five original PR #15 commit SHAs and their task/subtask ownership.
- Mark release-note extraction and release validation complete only with current publisher evidence.
- Do not change `.github/workflows/publish-general-resume.yml`, resume content or release assets.
- Do not delete `general-resume-releases-clean`; its original commits remain unmerged and must be preserved until a separate safe retirement decision.

### Acceptance criteria

- Task 05 exists on `dev` with the original request and acceptance criteria.
- Historical commit SHAs from PR #15 are preserved in an exact mapping table.
- The task record reflects the current publisher behavior and the successful general-resume-5 publication.
- Consumer CI passes task/commit validation and all required checks.
- No existing commit is rewritten and no branch is deleted.

### Ordered subtasks

- [x] Recover Task 05 task history | Preserve the original publisher request, acceptance criteria and five source commit mappings.
- [x] Validate recovered task history | Confirm commit mapping and task ownership checks pass in consumer CI.
- [x] Record the recovery result | Link the PR, exact CI run and general-resume-5 release evidence.

### Task 05 recovery result

- [PR #62](https://github.com/Aeomanate/ChatGPT-Resume-Builder/pull/62) restores the original PR #15 allocation, explicit no-placeholder release-note criterion and exact five source commit mappings in the existing Task 05 record.
- Exact-head CI [run 51587434838](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51587434838) passed all five jobs, including task/commit validation for all four authored commits.
- The current publisher workflow and general-resume-5 release assets were not changed; the source branch remains retained because its commits are not reachable from dev.
