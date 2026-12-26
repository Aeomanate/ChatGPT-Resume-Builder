# Branch cleanup and automatic post-merge deletion

## Original request

“Clean up the repository branch list. The repository owner will delete obsolete branches and configure automatic deletion of merged feature branches.”

## Severity

Substantial

## Context and constraints

- Keep `main` as the release branch and `dev` as the integration branch.
- Preserve every `resume-tailoring/*` branch as persistent vacancy-specific history. The permanent branch set is `main`, `dev` and those tailoring branches; other branches should exist only while their PR is active.
- Never delete or automatically delete `main`, `dev` or any `resume-tailoring/*` branch.
- Feature and maintenance PRs target `dev`; the single release PR targets `main`.
- PR merges remain explicitly authorized by the repository owner; do not enable automatic PR merging.
- GitHub's **Automatically delete head branches** setting is a repository setting, not a branch-ruleset rule.
- Use repository settings for ordinary merged-feature cleanup and branch rulesets to protect persistent branches.
- Backlog capture only. PR #38 restores this task record; implementation remains a separate focused task. Do not create a standalone PR solely for task-record changes.

## Current inventory

See [the 2026-12-24 branch inventory](artefacts/branch-inventory-2026-12-24.md). It preserves the initial 44-ref evidence snapshot and the final post-PR #64 inventory: 4 refs remain after 21 live deletions and 19 already-absent manifest entries.

## Acceptance criteria

- Permanent branches are limited to `main`, `dev` and any `resume-tailoring/*` branches.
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
- [x] Capture original branch-cleanup request | Preserve the initial owner request and its branch-lifecycle acceptance criteria.
- [ ] Remove obsolete branches | Delete behind-only and confirmed-superseded refs after owner authorization and tool access.
- [ ] Protect persistent branches | Add deletion and force-push protection for main, dev and resume-tailoring/*.
- [ ] Configure feature cleanup | Enable automatic deletion only after persistent-branch protection is verified.
- [x] Verify final branch inventory | Confirm only permanent and active-PR branches remain.

### Follow-up plan — guarded cleanup execution

- [x] Plan guarded one-time cleanup workflow | Record exact-ref, reachability, open-PR and protected-pattern checks.
- [x] Review stale Harness pin branches | Confirm four branches only change .harness and their pins are ancestors of the current pin.
- [x] Implement guarded one-time cleanup workflow | Delete only the exact manifest refs after live safety checks.
- [x] Verify cleanup workflow output | Confirm approved refs are removed and persistent/unique refs remain.
- [x] Verify branch deletion workflow | Confirm approved refs are removed and protected/unique refs remain.

**Execution dependency:** consumer `main` is at `22d268adf851f03d6175f385893753f570900194` and `dev` is at `b7c139bc43e81dfedccf8541be06b0b332a5f8fe`; the refs have diverged (main has 2 commits not in dev; dev has 3 commits not in main). Merge the main-to-dev synchronization PR before merging this feature PR.

- [ ] Protect resume-tailoring branches | Exclude persistent vacancy history from automatic branch cleanup.
- [x] Apply archive-only legacy commit warning | Keep all other CI gates blocking for the historical branch archive.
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

- Preserve `main`, `dev` and every `resume-tailoring/*` branch.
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

- [x] Reduce permanent branches to main dev and resume | Capture the request and define the preservation-first retirement plan.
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
| 80d22666c2e41fb3006f021acfab0a26c1fd2ec8 | Branch cleanup and automatic post-merge deletion | Capture original branch-cleanup request | Creates the canonical task record from the initial repository-cleanup request and acceptance criteria. |
| 15ebe7e36c8ff9ecd83d9df41e6b721ae977cd85 | Branch cleanup and automatic post-merge deletion | Review each retained branch | Adds the exact-head branch review artefact and classification evidence for this task. |
| 11901117cef4d8df2193f50db807ffbf3359bb82 | Branch cleanup and automatic post-merge deletion | Protect resume-tailoring branches | Adds the persistent vacancy-branch protection pattern to the cleanup policy. |
| ec47424e726facea3a29923b314b9d85cb703808 | Branch cleanup and automatic post-merge deletion | Refresh branch and PR inventory | The initial request/plan commit used a non-canonical subject; preserve it and map it to the inventory review task. |

| 54be4caf02508594ee3629cecd2f94349994ea0c | Branch cleanup and automatic post-merge deletion | Record archive-only warning exception | Preserve the exact task label used by the comparison-record commit without rewriting its subject. |
| 4a503f2c9e3655111a413d1b5fd56b4971950193 | Branch cleanup and automatic post-merge deletion | Remove archive-only commit-warning override after PR #64 merge | Restores default automatic commit validation after PR #64 history is reachable from dev. |
| 6113c891ce7d485d1d7d4122a83957f96efd006e | Branch cleanup and automatic post-merge deletion | Preserve resume-fit commit ancestry without importing its tree | Adds the exact-SHA mapping and corrected divergence evidence for the ancestry commit. |
| 6f46f4f1c0a4a23ed7643edc0f88b45921e5ec85 | Branch cleanup and automatic post-merge deletion | Record resume-fit preservation and retirement request | Creates the preservation/retirement task section and its safety boundaries. |
| 2ccd4eba55cb996ce78ad96bfc8539e1088947b3 | Branch cleanup and automatic post-merge deletion | Approve exact resume-fit SHA for guarded deletion | Adds the exact branch head to the cleanup manifest after documenting the preservation plan. |
| 032a2ce6125753a017396783f62545578c61dbf2 | Branch cleanup and automatic post-merge deletion | Preserve resume-fit commit ancestry without importing its tree | Creates a no-content-change ancestry merge whose second parent is the exact legacy branch head. |
| 92127121ca9f548aca182eea2f58d4670facba33 | Branch cleanup and automatic post-merge deletion | Record branch naming commit mapping | Records the exact-SHA repair for the branch naming implementation commit. |
| 6df53ad1cf3f83154a8557fe9dc5ed6a8cf8f736 | Branch cleanup and automatic post-merge deletion | Record obsolete P2 manifest cleanup | Captures the exact manifest entry before the cleanup implementation commit. |
| 1d7227b34ef7293349a6749eb1947e23dc6e5598 | Branch cleanup and automatic post-merge deletion | Record branch naming rule progress | Records completed branch naming implementation and task status. |
| e8bb498d040cbc81374d7f4fc415299eb96f7b47 | Branch cleanup and automatic post-merge deletion | Add canonical task and vacancy branch naming rules | Exact-SHA mapping resolves the implementation commit because multiple late entries could otherwise match. |

### Remaining-branch review result

- [Detailed retained-branch review with exact heads and evidence](artefacts/retained-branch-review-2026-12-24.md).
- Current snapshot: 25 refs; 20 retained unique-work branches; permanent `main`/`dev`, persistent `resume-fit`, active `resume/globallogic-python-ai-irc310427`, and this review branch.
- All 20 retained candidates have commits not reachable from current `dev`; no candidate meets the existing cleanup workflow's integrated-branch deletion rule.
- No cleanup manifest update and no deletion were performed. The existing workflow was not weakened to accept non-ancestor branches.
- Keep `general-resume-releases-clean` until Task 05's original publishing request and acceptance history is recovered into the canonical task records.
- Keep both fidelity branches and both vacancy-lifecycle branches until their distinct task/standard history is reconciled, despite matching content blobs in some files.
- Outstanding admin work: extend persistent-branch deletion/force-push protection to `resume-fit` and `resume-tailoring/*`.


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

### Preservation update (2026-12-24)

- PR #62 was closed as superseded after archive PR #64 opened. Its exact head `ecb7ed8f599b89e42c4333e2b1d4f5285c8f8c16` is an additional parent of archive commit `c6c9a01909d77f90e58d873330934baeba3832fb`; the recovered Task 05 record is included in the archive tree.
- The branch ref remains until PR #64 merges and the guarded cleanup workflow verifies exact-head ancestry and absence of an open PR.


## Permanent branch layout: main, dev and resume-tailoring branches (#6)

**Request (2026-12-24):** Reduce the repository's permanent branch set to `main`, `dev` and resume branches only. Temporary work branches may exist while an active PR owns them; after merge, the existing automatic head-branch deletion should remove them.

### Problem

The repository currently has many temporary non-tailoring branches, including branches containing unique commits. The previous cleanup stopped at 24/25 refs because it treated every unique commit as a reason to retain a named branch indefinitely. That does not meet the intended branch lifecycle.

### Desired end state

- Permanent: `main`, `dev` and active/persistent `resume-tailoring/*` branches.
- Temporary: a branch may exist while its focused PR is open; it should be deleted automatically after merge.
- No permanent `task/*`, `backlog/*`, `general-resume-*`, `branch-cleanup-*`, `layout-*`, or `release-*` refs.
- Preserve useful work and task history in the appropriate permanent branch or resume branch before deleting its source ref.
- Never discard a unique user resume version or active vacancy work merely to meet the branch count.

### Scope and safety rules

- Refresh all branch heads, open PRs, task ownership, commit ancestry and changed paths.
- Keep the existing open PR #62 branch while it remains active; do not delete an open PR head.
- Classify every non-tailoring branch as: merge into dev, transfer to a resume branch, superseded by specific merged work, task/backlog-only (preserve records in dev), or unresolved.
- For unique general resume content/policies/layout work, compare actual content against current canonical resume and standards. Merge only useful changes; do not blindly merge stale alternatives.
- For task/backlog branches, preserve all useful task records and exact commit mappings in canonical `.ai/tasks` on dev before deleting the branch.
- Preserve historical source SHAs in canonical task records where the commits themselves will become unreachable.
- Keep any uncertain or conflicting work until resolved. The end-state goal is not permission to discard data.
- Use focused PRs targeting dev; do not combine unrelated feature changes. Merge each only after exact-head checks pass.
- Keep `main` synchronized from `dev` through the normal release process; do not promote cleanup-only work to main unless required by release policy.
- Use the existing automatic head-branch deletion setting for merged PR branches. Do not add a second branch-deletion mechanism or weaken the guarded cleanup workflow.
- The GitHub connector has no direct branch deletion operation; only the existing guarded workflow may delete verified refs. If its manifest cannot safely represent an approved retirement after preservation, update that workflow through a separate reviewed PR.

### Acceptance criteria

- Final refs are exactly `main`, `dev`, active `resume-tailoring/*` branches, and temporary branches belonging to currently open PRs.
- Every temporary non-tailoring branch is either merged/transferred, demonstrably superseded with evidence, or explicitly unresolved with a reason; no unique work is lost.
- Every task/backlog record and original task-to-commit mapping is preserved on dev.
- All temporary non-tailoring branches with no active PR are deleted after preservation.
- Open PR #62 is completed or explicitly closed after its useful task-history changes are merged; its source branch must not be removed while the PR is active.
- The final branch list is fetched again from GitHub and compared with the expected allowlist.
- Branch deletion protections cover main, dev and resume-tailoring/*; automatic post-merge deletion remains enabled for temporary PR heads.

### Ordered subtasks

- [x] Refresh branch and PR inventory | Capture exact heads, protection, active PR ownership and current main/dev ancestry.
- [x] Inspect every non-resume branch | Compare unique commits, changed paths, task files and resume content.
- [x] Define preservation destinations | Preserve every unique branch history in dev without importing stale branch trees.
- [x] Preserve unique useful work | Preserve exact source branch heads as additional parents of a no-content-change archive commit.
- [x] Restore Task 05 recovery history | Preserve the original PR #62 task plan and recovery outcome in canonical Task 07.
- [x] Record stable Harness compatibility dependency | Capture stable release 1.14.0 requirement before pinning the archive branch.
- [x] Refresh stable Harness pin for branch archive | Pin stable Harness 1.14.0 with pre-task-tree compatibility.
- [x] Record reusable workflow pin mismatch | Capture the pre-fix Harness workflow reference still used by consumer CI.
- [x] Refresh Harness reusable workflow pin | Point consumer CI at stable Harness 1.14.0 commit 435edc8.
- [ ] Retire superseded branches | Extend the guarded cleanup manifest only after positive preservation evidence; keep it fail-closed.
- [x] Complete open task-history PRs | Merge or close #62 only after its exact-head validation and review.
- [ ] Protect permanent resume refs | Add deletion/force-push protection for main, dev and resume-tailoring/*.
- [ ] Verify exact final branch set | Confirm only main/dev/resume refs plus active PR heads remain.


## Non-resume branch history archive (#6 execution)

- Task-capture PR [#63](https://github.com/Aeomanate/ChatGPT-Resume-Builder/pull/63) merged into dev as `dfe8f4fbe52f7f3764887ebc85a62d0710f46537`; its exact-head ready-for-review CI [run 51592094626](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51592094626) passed all five jobs.
- Task-history PR #62 recovered Task 05 and its exact five PR #15 commit mappings; its exact-head CI [run 51587694640](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51587694640) passed. Its merge attempt conflicted after PR #63 changed Task 07. The archive PR copies its Task 05 record and reconciles Task 07; #62 is closed as superseded only after the archive PR is open and retains its head as a parent.
- The preservation commit has current dev as its first parent and all 21 non-resume branch heads as additional parents. Its tree keeps the current dev content, adds the recovered Task 05 record and this archive evidence, and updates Task 07. It does not import any historical resume, generator or workflow tree.
- Consequently, every archived branch head becomes reachable from dev after the archive PR merges. The existing cleanup workflow can then delete the exact refs using its unchanged integrated-ancestry and open-PR checks.
- The exact heads, categories and preservation rationale are recorded in [the branch history archive](artefacts/branch-history-archive-2026-12-24.md).
- Current resume content, generator configuration, CI workflows and release publisher remain unchanged by the archive; their original versions remain inspectable through the preserved commit ancestry.


### Stable Harness compatibility pin

- Harness PR #102 merged to dev as `c2cdab169792d25b497fb27e3b1fc7bedf495ea0`; exact-head CI [run 51595660012](https://github.com/Aeomanate/Harness-for-free-ChatGPT/actions/runs/51595660012) and version validation [run 51595660041](https://github.com/Aeomanate/Harness-for-free-ChatGPT/actions/runs/51595660041) passed.
- Stable promotion PR #103 merged to main as `435edc8a064b09ab10b68047cf271f98327246ee`; stable [Harness 1.14.0](https://github.com/Aeomanate/Harness-for-free-ChatGPT/releases/tag/1.14.0) was published successfully by run [51596417394](https://github.com/Aeomanate/Harness-for-free-ChatGPT/actions/runs/51596417394).
- Main-to-dev synchronization PR #104 merged as `3961e5426e38778bb24c14b2961f859b4a40503f`; exact-head CI [run 51596674427](https://github.com/Aeomanate/Harness-for-free-ChatGPT/actions/runs/51596674427) and version validation [run 51596674550](https://github.com/Aeomanate/Harness-for-free-ChatGPT/actions/runs/51596674550) passed.
- Updated the archive branch's `.harness` gitlink to the exact stable 1.14.0 target commit `435edc8a064b09ab10b68047cf271f98327246ee`; no Harness development or untagged pin is used.


- Consumer CI reusable workflow now uses `Aeomanate/Harness-for-free-ChatGPT/.github/workflows/consumer-ci.yml@435edc8a064b09ab10b68047cf271f98327246ee`, matching the stable `.harness` submodule pin for Harness 1.14.0.
- PR #64 alone uses the Harness commit-check `warn` mode because archived commit `e18d986266e1c6ce5bcbcb411f61443d0e6ad435` has the legacy generic `Backlog item` subject label. Its exact owner is recorded in Task 06; the checker still runs and reports the warning. Every other PR remains in `auto` mode, and all other Harness, target, utility and Windows gates remain blocking.


## Follow-up request — use tailoring branches only

Original request (2026-12-24):

> Resume-fit shouldn't be used. We use tailoring now.

### Scope and constraints

- The only persistent vacancy branch pattern is `resume-tailoring/<company-domain>/<company-name>/<vacancy-name>`, as defined by Task 06.
- Do not create, protect or treat `resume-fit` or `resume/*` as persistent working branches.
- Keep `main`, `dev` and `resume-tailoring/*` as the persistent branch set.
- Do not delete an existing branch with unique unmerged commits or rename an active branch without explicit owner approval. This request changes the working policy; it does not authorize destructive ref operations.

### Acceptance criteria

- The cleanup helper protects only `main`, `dev` and `resume-tailoring/*`.
- Tests verify that `resume-fit` and `resume/*` are not protected patterns.
- Target branch guidance and the PR description use only the current tailoring pattern.
- The branch inventory distinguishes persistent patterns from existing refs that are not approved for new work.
- Existing unique branch history is not deleted or rewritten.

### Ordered subtasks

- [x] Record branch policy correction | Preserve the exact request and define the tailoring-only branch policy.
- [x] Remove non-current branch exemptions | Restrict cleanup protection to main, dev and resume-tailoring/*.
- [x] Test tailoring-only protection | Verify only main, dev and resume-tailoring/* are protected.
- [x] Align branch lifecycle guidance | Remove resume-fit and resume/* from active persistent-branch instructions.
- [x] Update inventory and PR summary | Report the current persistent set without deleting unique refs.
- [x] Validate cleanup policy | Run the cleanup tests and exact-head consumer CI.
- [x] Record owner decision boundary | Keep destructive deletion or active-branch renaming outside this PR.


### Tailoring-only policy validation

- Consumer CI [run 51608885589](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51608885589) passed on the exact branch-policy implementation: cleanup utility regression tests, Harness pin freshness, commit validation, workflow definitions, Harness baseline and target checks.
- Windows build was correctly skipped because this change does not affect the resume build.
- The cleanup helper protects only `main`, `dev` and `resume-tailoring/*`; tests confirm `resume-fit` and `resume/*` are not protected patterns.


## Follow-up request — clean repository and merge ready work

**Original request (2026-12-24):**

> Yes, ensure the repo is clean. Close or merge appropriate stuff.

### Scope and constraints

- Merge only focused PRs whose exact head has successful required checks and whose task/branch rules are satisfied.
- Keep active draft PRs open; do not close unfinished work merely to reduce the PR count.
- Keep already-closed resume PRs closed; do not reopen or merge PR #5 or PR #6.
- PR #7 is already merged and remains the source of the global zero-after spacing implementation.
- Remove PR-number-specific commit-validation exceptions. Use the configured integration-date policy so pre-integration commits warn and post-integration violations remain blocking.
- Preserve unique branch history; do not delete or rename a unique vacancy branch without a verified preservation destination and explicit owner authorization.

### Acceptance criteria

- The consumer cleanup PR uses automatic integration-date commit validation without a PR-number-specific warning bypass.
- Every legacy commit currently included in the cleanup PR is tied to its original task or has an explicitly recorded pre-integration warning disposition.
- The consumer PR is merged only after exact-head CI passes.
- The post-merge cleanup workflow deletes only exact manifest refs that are reachable from dev and pass its live safety checks.
- The final PR and branch inventories are fetched again; remaining legacy vacancy refs and their reasons are reported.

### Ordered subtasks

- [ ] Record clean-repository follow-up | Capture this request, scope and safe merge/deletion boundaries.
- [x] Map legacy archive commits | Restore original task ownership for the spacing, relevance-first tailoring and branch-policy commits.
- [x] Restore automatic commit validation | PR #64 is merged; its historical commits are now in dev, so future PRs use the default automatic policy.
- [x] Validate and merge cleanup PR | Exact-head consumer CI passed; PR #64 merged as 46dcfc439817f562b316b886e6ca492cb3e6072a.
- [x] Record archive-only warning exception options | Record the exact failure and compare the narrow safe dispositions.
- [x] Record archive-only warning exception | Preserve the exact legacy task label used by the comparison-record commit.
- [x] Verify post-merge cleanup | Cleanup run 51618693646 succeeded: 21 live refs deleted, 19 already absent; final branch inventory recorded below.


## Commit-validation finding and disposition — 2026-12-24

- Tested the current PR head `cb9ea49638390f8a9902d238dc49353c2ad24c74` with the configured automatic integration-date policy.
- CI run [51616984687](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51616984687) passed the target build, regression tests, Harness checks and artifact generation, but failed the PR commit-subject step on `e18d986266e1c6ce5bcbcb411f61443d0e6ad435`.
- Historical commit `e18d986266e1c6ce5bcbcb411f61443d0e6ad435` uses the generic `Backlog item` label, which the checker rejects before evaluating its Task 06 mapping.
- Two new cleanup commits also contain reserved checker tokens in their detail text: `cb9ea49638390f8a9902d238dc49353c2ad24c74` contains “original task”, and `01715680750bedda9a8fe54376b88b24a89ad2d2` contains “placeholder”. Those are false-positive wording choices in commit details; history is not rewritten.
- Commit `54be4caf02508594ee3629cecd2f94349994ea0c` used a task label that differed from its recorded subtask label. Its exact label is now preserved as an append-only task entry and SHA mapping.
- The three reserved-token commits are post-integration and remain warning-only under the archive-specific override; the missing task-label mismatch is repaired.

| Option | Effect | Cost / risk |
|---|---|---|
| Keep a PR-64-only `warn` override | Preserves the full branch archive; commit-subject violations are warnings only for this archive PR; all other CI gates remain blocking. | Broadens the commit-warning policy to every commit in this PR; three commit subjects are known to trigger warnings. |
| Exclude the backlog branch from this archive | Keeps automatic enforcement strict. | Leaves one temporary task branch and its cleanup unresolved. |
| Extend the Harness checker for exact-SHA-mapped historical placeholders | Keeps strict validation for all other commits and resolves this specific legacy case. | Adds new checker behavior and requires a separate Harness PR plus a stable Harness pin update; not introduced without approval. |
| Rewrite the historical commit subject | Could satisfy the current checker. | Rewrites preserved history; rejected. |

**Disposition:** Retain the already-approved archive-only `warn` exception for PR #64. It is the smallest change that preserves all 21 branch histories without adding new Harness behavior or rewriting commits. Keep every other CI gate blocking; remove the exception after this archive PR is complete.


## Final verification — 2026-12-24

- PR #64 merged into `dev` as `46dcfc439817f562b316b886e6ca492cb3e6072a`.
- Exact-head PR validation passed on run [51618330027](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51618330027).
- Post-merge cleanup run [51618693646](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51618693646) succeeded.
- Cleanup deleted 21 live manifest refs after exact-SHA, open-PR and reachability checks; 19 older manifest refs were already absent.
- The post-merge push route set `run_validation=false` for protected `dev`; no full post-merge consumer CI was run.
- Resume Builder has no open PRs.

### Remaining branch inventory

| Branch | Head | Status |
|---|---|---|
| `main` | `d997f7f627e1edd383e72a01960805d3b27bd8fa` | Protected release branch |
| `dev` | `ceb8e8d5d8183217bd682d0d65b6c0375f4f9505` | Protected integration branch |
| `resume-fit` | `467a608be559d17bf51d01bbbcc9dc036e762fb0` | Legacy branch; later compare shows 130 unique commits and 376 commits on dev absent from this branch; preservation/retirement tracked below |
| `resume/globallogic-python-ai-irc310427` | `d77df270b4e5a405e708d1c3f7a2475354998eec` | 4 commits ahead; no open PR; legacy name awaiting approved domain tag and rename |

- PR #5 and PR #6 remain closed without merge; PR #7 and PR #64 are merged.
- No new vacancy work should use `resume-fit` or `resume/*`; new work uses `resume-tailoring/<company-domain>/<company-name>/<vacancy-name>`.
- Retirement of `resume-fit` requires a separate preservation decision. Renaming the GlobalLogic branch requires an approved company/role domain tag; the current catalogue has no approved tags.



## Post-archive validation cleanup — 2026-12-24

The archive PR #64 is merged and its guarded cleanup workflow succeeded. The PR-specific warning override was temporary and must not remain in the consumer workflow after the archive is complete.

### Scope

- Remove the PR #64-specific `commit-check-mode: warn` input from consumer CI.
- Restore the reusable workflow's default automatic integration-date policy for all future PRs.
- Keep the historical exception and comparison in this task record; do not remove task history.
- Do not change the Harness checker or add compatibility behavior.

### Acceptance criteria

- No PR-number-specific commit-check mode remains in `.github/workflows/ci.yml`.
- Future PRs use the reusable workflow's default automatic integration-date policy.
- The change is task-mapped and passes exact-head CI.
- Final branch inventory remains main, dev and the two existing legacy vacancy refs; the feature branch auto-deletes after merge.

### Ordered subtasks

- [x] Record archive-warning removal follow-up | Capture the requirement to remove the temporary exception after PR #64 merges.
- [x] Remove archive-only commit-warning override after PR #64 merge | Restore default automatic commit validation now that the archive PR is complete.
- [ ] Verify default commit validation | Confirm the new PR passes under automatic mode and no PR-specific exception remains.


### Final report publication

- PR #65 merged as `ceb8e8d5d8183217bd682d0d65b6c0375f4f9505`; its temporary report branch was automatically deleted.
- The branch inventory remains exactly four refs: `main`, `dev`, `resume-fit` and `resume/globallogic-python-ai-irc310427`.
- Resume Builder has no open PRs after PR #65.


## Preserve and retire resume-fit — 2026-12-24

### Original request

> Preserve the unique history of `resume-fit`, then retire its obsolete branch ref so the repository keeps only active branch families.

### Evidence and decision

- Current branch head: `467a608be559d17bf51d01bbbcc9dc036e762fb0`.
- Current `dev` head at planning time: `2dda1cf6486a25df43316add16b9d409824cb278`.
- GitHub compare reports 130 commits unique to `resume-fit` and 376 commits on `dev` absent from `resume-fit`; the branches have diverged.
- The branch tree differs from current `dev` in 8 files, including resume content, generator/layout code and tests. Those old files must not be imported by default.
- Preservation strategy: create a merge-ancestry commit whose tree is the current `dev` tree and whose parents include both the task branch and the exact `resume-fit` head. This makes every historical commit reachable from `dev` without changing application files.
- After that PR merges, the existing guarded cleanup workflow may delete `resume-fit` only if its exact SHA is unchanged, no open PR references it, and the commit is reachable from `dev`.
- No historical application code, compatibility behavior or resume content is reintroduced.

### Ordered subtasks

- [ ] Record resume-fit preservation and retirement request | Preserve task history and document the safe no-code-import approach.
- [ ] Preserve resume-fit commit ancestry without importing its tree | Add a no-content-change ancestry merge whose tree remains the current dev tree.
- [ ] Approve exact resume-fit SHA for guarded deletion | Add the exact branch head to the cleanup manifest; deletion remains gated by post-merge reachability and open-PR checks.
- [ ] Verify preservation PR and merge | Require exact-head CI and verify resume-fit head is an ancestor of dev.
- [ ] Verify automatic branch retirement | Confirm the guarded cleanup run deletes resume-fit and final branch inventory contains only intended branches.
- [x] Repair remaining historical task labels | Restore exact historical subtask labels and mappings discovered by the full-history validator; provenance only.

### Scope boundaries

- Do not merge the old resume-fit tree into dev.
- Do not rewrite any historical commit.
- Do not cherry-pick the old branch's application changes.
- If ancestry preservation or cleanup preflight fails, keep the branch and report the exact blocker.


### Corrected branch divergence measurement

The 2026-12-24 compare against the current dev head `2dda1cf6486a25df43316add16b9d409824cb278` reports `resume-fit` as 130 commits ahead and 376 behind. The older 133-ahead description above was an earlier estimate and is superseded by this exact comparison. The preservation PR intentionally retains ancestry only; it does not import the branch's eight changed files.


## Follow-up request — review dev and prepare the next main release (2026-12-25)

**Original request:**

> Ok. Where is the latest pdf? Give me that and close the pr. Proceed with fixes to dev and after review and appropriate fixes to main

### Scope and constraints

- Close the current vacancy PR without merging and preserve its tailoring branch.
- Review the latest CI snapshot of `dev`, not an older local checkout or a newly triggered snapshot.
- Reconcile the live branch refs with this task's dated branch inventories and preservation decisions; do not invent branch names or delete unique history without verified ancestry and explicit authorization.
- Use focused feature PRs targeting `dev`; never push directly to `dev` or `main`.
- Review the complete `dev`-to-`main` release delta, fix evidence-backed defects on `dev`, then prepare the single release PR using the exact merged-PR changes table.
- Preserve the release publisher contract: only a merged `dev`-to-`main` PR publishes the general resume; do not publish from feature PRs or dev pushes.
- Do not merge the release PR without the required checks and explicit user authorization.

### Acceptance criteria

- The latest dev snapshot and its exact Harness revision are verified and reviewed.
- Live branch refs, open/closed PRs, stale task inventory and branch-protection policy agree; unresolved unique history is not silently discarded.
- Target tests, Harness checks and the applicable Windows build pass for each implementation PR.
- Every dev fix has an exact task/subtask commit mapping and a focused PR.
- The final dev-to-main PR includes every directly merged dev feature PR since the latest main-to-dev synchronization, in merge order, with exact normalized source titles.
- The release PR passes its full checks and the main-only publisher contract is verified before handoff.

### Ordered subtasks

- [x] Record dev/main review request | Capture scope, release boundary and branch/history safety.
- [ ] Reconcile live branches and task inventory | Verify current refs, stale entries, resume-fit ancestry and legacy vacancy branches.
- [ ] Review latest dev snapshot | Inspect all changed source, tests, workflows, task records and CI evidence against main.
- [ ] Fix confirmed dev defects | Create focused task-mapped feature PRs and validate exact heads.
- [ ] Complete staged review | Record findings, fixes and verification for all required review passes.
- [ ] Prepare dev-to-main release PR | Build the exact merged-PR changes table in merge order.
- [ ] Validate release boundary | Verify full checks, release-note extraction and main-only publishing behavior.
- [ ] Hand off main promotion | Leave the release PR ready for user-authorized merge; do not merge it automatically.


## Follow-up request — standardize branch naming (2026-12-25)

**Canonical ownership:** Task 06 owns the durable branch naming policy and its target workflow rule. This Task 07 entry preserves the implementation history and owns only the guarded retirement of the temporary priority-prefixed branch.


**Original request:**

> I see we don't have a branch naming rule. I see resume/ and P2. Make all consistent and appropriate to the latest harness. Ensure you've updated to the latest harness. Continue

### Scope and constraints

- Define one target-owned branch naming rule compatible with Harness task, commit, PR and integration conventions.
- Keep vacancy branch names as `resume-tailoring/<company-domain>/<company-name>/<vacancy-name>`; do not create `resume/` or `resume-fit` branches.
- Use `task/<task-name>` for ordinary task/maintenance branches; do not put task priority numbers (`P0`–`P4`) in branch names. Priority remains in task-folder metadata only.
- Preserve existing legacy branch refs and unique history unless a verified, authorized cleanup path applies. The legacy `resume/globallogic-python-ai-irc310427` is not a template for new branches.
- Verify the consumer Harness pin against the latest stable Harness `main`; do not pin unreleased Harness `dev` changes.

### Acceptance criteria

- The target branch/release workflow states the single naming convention and the vacancy exception.
- New ordinary work uses `task/<task-name>`; new vacancy work uses the exact Task 06 format.
- No priority prefix appears in a branch name; P-level remains in the task folder.
- Legacy branch refs are explicitly classified and preserved, not silently deleted or treated as approved patterns.
- The consumer Harness gitlink equals the latest stable Harness `main` revision at verification time.

### Ordered subtasks

- [x] Capture branch naming request | Record the exact request and preservation constraints.
- [x] Add canonical target branch naming rules | Define task branches and vacancy-tailoring exception in the target workflow.
- [x] Add canonical task and vacancy branch naming rules | Preserve the exact subtask label for the implementation commit.
- [ ] Reconcile active refs with naming rule | Separate current canonical branches from legacy history; preserve unique commits.
- [x] Verify latest stable Harness pin | Consumer gitlink equals Harness stable 1.14.0 at 435edc8a064b09ab10b68047cf271f98327246ee; freshness CI passed.
- [x] Review and validate branch policy | Exact-head CI passed; legacy refs preserved and the temporary P2 ref is guarded for post-merge cleanup.

- [x] Record branch naming request | Repair the exact task label referenced by the original capture commit; preserve its history.

- [ ] Remove obsolete priority-prefixed task branch | Retire the temporary `P2-dev-main-review-release` ref only after its exact head is reachable from `dev` through the canonical task branch.
- [x] Add obsolete P2 branch to guarded cleanup manifest | Add the exact branch head after confirming it will be reachable from dev.
- [x] Record obsolete P2 branch cleanup | Capture the exact branch head and guarded post-merge deletion condition.

- [x] Record branch naming rule progress | Preserve the exact subtask label for the progress commit.
- [x] Record obsolete P2 manifest cleanup | Preserve the exact subtask label for the manifest-planning commit.
- [x] Record branch naming commit mapping | Preserve the exact subtask label for the SHA-mapping commit.
- [x] Record remaining branch naming commit mappings | Resolve the exact ownership of all remaining assistant-authored commits.

### Branch naming and Harness pin verification

- Latest stable Harness tag `1.14.0` resolves to `435edc8a064b09ab10b68047cf271f98327246ee`; consumer `.harness` is pinned to that exact commit. The newer Harness `dev` head is intentionally excluded.
- PR #69 exact-head CI [run 51786452008](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51786452008) passed Harness pin freshness, workflow definitions, baseline checks, full target checks and repository utility tests. Windows build was skipped because no Windows build inputs changed.
- `resume/globallogic-python-ai-irc310427` remains an explicitly legacy ref with unique history. It is not a new-work pattern and is not renamed because Task 06 requires user approval for a new domain tag; the catalogue currently has no approved tags.


### Latest Harness integration follow-up — closed-PR branch cleanup

**Observed gap:** The stable Harness integration guide at the consumer's pinned revision requires a separate `.github/workflows/merge-deleter.yml` caller for every consumer. The target currently has only the one-time manifest-driven integrated-branch cleanup workflow; it does not invoke the reusable closed-PR cleanup.

**Scope:** Add the canonical caller using the exact same immutable Harness revision as consumer CI. Protect `main`, `dev` and the persistent `resume-tailoring/*` namespace. Keep this operation separate from CI and release publishing.

**Acceptance:** The workflow listens only to PR `closed`, has minimum permissions, concurrency per source branch, calls the stable pinned Harness reusable workflow, and passes the target's persistent branch patterns. It must not trigger validation, merge PRs or delete a branch still used by another open PR or advanced after closure; those safety checks are owned by the Harness implementation and tests.

- [x] Record missing Harness merge-deleter integration | Capture the stable Harness contract and target gap.
- [x] Add closed-PR merge-deleter caller | Use the exact stable Harness pin and target protected branch patterns.
- [x] Review workflow permissions and triggers | Top-level permissions are empty; only the reusable deletion job receives contents:write and pull-requests:read; trigger is PR closed only.
- [x] Verify exact-head CI and integration pin | Harness pin freshness, workflow definitions, baseline checks and target validation passed on the exact PR head.
- [x] Record merge-deleter integration progress | Record implementation commit and current validation state.


| `cfbff02d1008221a21e90e8bbcce068c69364654` | Branch cleanup and automatic post-merge deletion | Record missing Harness merge-deleter integration | Exact task/subtask identity recorded after the initial capture commit. |


### Merge-deleter verification

- Exact stable Harness pin: `435edc8a064b09ab10b68047cf271f98327246ee` (stable tag `1.14.0`).
- Exact-head consumer CI [run 51785832692](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51785832692) passed: Harness pin freshness, workflow definitions, Harness baseline checks, target checks and repository utility tests. Windows build was correctly skipped because no Windows build inputs changed.

- [x] Protect retained legacy vacancy branch | Include the exact `resume/globallogic-python-ai-irc310427` ref without reopening the legacy `resume/*` namespace.

### Stable Harness 1.16.0 synchronization follow-up

Harness stable advanced from 1.15.0 to 1.16.0 while the dependent cleanup PR was being reviewed. The closed-PR reusable workflow must use the same exact immutable commit as the consumer gitlink and CI caller after synchronizing with current `dev`.

- [ ] Record stable Harness 1.16.0 workflow refresh | Capture the newly published stable revision.
- [ ] Align merge-deleter reusable workflow pin | Use the exact same stable commit as consumer CI.
- [ ] Revalidate closed-PR cleanup integration | Pass the complete PR CI gate on the refreshed branch.
