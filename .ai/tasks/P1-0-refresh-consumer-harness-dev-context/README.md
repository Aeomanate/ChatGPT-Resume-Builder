# Refresh consumer Harness dev context

## Original request

> Ensure you've updated to the latest harness.

The current MWDN resume request continues under that instruction. The latest Harness dev integration contract requires an exact dev pin and a reviewed dev-first refresh.

## Severity

Substantial

## Priority

P1 — The consumer's Harness context is stale and blocks all current PR validation and implementation until the shared CI contract is refreshed.

## Context and constraints

- Consumer repository: `Aeomanate/ChatGPT-Resume-Builder`.
- Harness current dev at task capture: `9e2c2e8c4b70c44e03951afa6e7aa8435ef8c871`.
- Harness 1.23.0 changed the consumer refresh contract to an agent-managed dev-first sequence. The consumer's current Task 06 and PR-review instructions still describe a same-PR numeric-stable-pin policy.
- Update consumer `dev` first through a focused reviewed PR. The `.harness` gitlink and every reusable Harness workflow caller must use the exact same current Harness dev SHA.
- The single consumer CI entrypoint must perform a local freshness check against live Harness `dev`, checking the committed gitlink and every reusable workflow caller.
- Preserve the single CI entrypoint, Linux-only resume build, isolated target image, DOCX/PDF artifact handoff, and main-only publishing.
- Add daily scheduled scans and a consumer `dev` push scan. A local pin failure on these scan events must still allow the reusable workflow's stale-PR scan to run.
- No mutable `@stable`, `@main`, branch refs, auto-update-pin automation, generated pin PRs, `workflow_dispatch`, manual workflow triggering or silent pin mutation.
- After the dev refresh merges, allow existing feature PRs to receive Harness freshness failures. Do not refresh feature branches before their post-merge failure is observed.
- The MWDN vacancy PR #75 is intentionally draft. Its branch must be refreshed only after the consumer-dev update merges and the resulting Harness freshness failure is observed.
- The unmerged branch `task/enable-harness-auto-refresh` has three unique commits and no associated PR. Its mutable `@stable` and automatic pin-update proposal conflicts with the user's explicit manual-refresh requirement; preserve it and do not reuse or merge it.
- The repository ruleset currently protects `main` and `dev` but has no required status-check entries. The current Harness integration requires `Harness freshness` to be required for PRs targeting `dev`; the available GitHub connector cannot edit ruleset requirements, so record this as a user-owned settings action.
- The repository default branch is `main`. GitHub schedule events run from the default branch, so the daily scan becomes active after this CI entrypoint is promoted to `main`. The immediate post-refresh stale-PR scan is provided by the `dev` push trigger; release promotion remains user-controlled.
- Do not merge PRs or change PRs from draft to ready without the user's explicit direction.

## Acceptance criteria

- The target's `.harness` gitlink and every reusable Harness workflow caller point to the exact current Harness dev commit.
- `ci.yml` checks the gitlink and all caller refs against live Harness dev before invoking reusable CI.
- The caller keeps one Harness invocation, Linux-only target checks, target image pin and resume DOCX/PDF artifact paths.
- CI includes branch pushes, PR opened/synchronize/reopened/ready events and a daily schedule; it contains no manual dispatch or automatic pin update.
- A failed local freshness gate still allows the reusable workflow to perform scan-only stale-PR checks on consumer dev pushes and scheduled runs.
- Task 06 and Task 11 describe the current dev-first refresh and CI ownership contracts.
- Focused behavior tests cover correct pins, stale gitlinks, stale workflow callers, missing callers and invalid revisions.
- The exact dev-refresh PR head passes fast validation and full non-draft validation when the user authorizes readiness.
- The consumer ruleset requires the `Harness freshness` status check for PRs targeting `dev`; this remains pending the repository owner's settings action.
- After merge, PR #75 receives the expected freshness failure before its branch is updated. Its work context is then rebuilt from the exact head/current Harness dev, shared instructions are reread and the resume work resumes.

## Subtasks

- [x] Capture Harness dev-first refresh request | Record the current contract, user constraints and dependent PR sequence.
- [x] Update Task 06 refresh policy | Replace the historical same-PR pin rule with the current reviewed dev-first sequence.
- [x] Update Task 11 CI contract | Record the exact current dev pin and local freshness-gate ownership.
- [x] Record completed policy updates | Link the current dev-first policy from Task 06 and the single CI entrypoint contract from Task 11.
- [x] Implement local Harness pin checker | Validate the gitlink and all reusable workflow caller refs against a supplied current SHA.
- [x] Add local pin-checker regression tests | Cover valid, stale, missing and malformed pin/caller states.
- [x] Refresh consumer dev references | Update the gitlink and every reusable workflow caller to the exact Harness dev SHA.
- [x] Include merge-deleter caller in pin refresh | Align the separate reusable merge-deleter caller with the same exact Harness dev SHA.
- [x] Add daily and dev-push freshness scans | Preserve stale-PR scanning after a failed local pin gate.
- [x] Update PR review instructions | Replace same-PR pin guidance with the current dev-first refresh sequence.
- [x] Record schedule activation boundary | Document default-main scheduling and the immediate dev-push scan.
- [ ] Validate consumer refresh PR | Pass fast checks and full validation after the user's ready transition.
- [x] Record fast validation evidence | Record the exact-head push run, 34 passing tests and both current-dev caller checks.
- [x] Resolve PR validation findings | Repair the Task 06 link and map the original task-capture commit.
- [ ] Configure required Harness freshness check | User-owned repository ruleset change; require the check for PRs targeting dev.
- [ ] Observe stale feature PR failures | Verify #75 fails after the dev refresh merge before changing its branch.
- [ ] Rebuild feature work context | Refresh #75 only after its failure and reread the changed shared instructions.
- [ ] Record final refresh outcome | Link exact CI evidence and remaining user-owned settings action.

## PR allocation

- This task: consumer dev-first Harness refresh and target CI contract.
- Dependent PR #75: MWDN Linux Software Developer tailoring; its feature branch remains stale until the dev refresh is merged and its freshness failure is observed.

## Historical commit mappings

| Commit SHA | Original task title | Subtask label | Reason |
|---|---|---|---|
| `07e0785c38edde5365a00df267c71160ff6c82e2` | Refresh consumer Harness dev context | Capture Harness dev-first refresh request | The initial task-capture commit omitted the required task-title delimiters; multiple late task entries require an exact SHA mapping. |


## Fast validation evidence

- Branch push run [52321836630](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/52321836630) completed successfully.
- Repository utility regression tests: 34 passed, 0 failed, including all eight Harness pin checker tests.
- Harness pin freshness: passed. The runner resolved current Harness dev as `9e2c2e8c4b70c44e03951afa6e7aa8435ef8c871`; the committed `.harness` gitlink and both reusable callers (consumer CI and merge-deleter) matched.
- The push event correctly skipped duplicate reusable validation because PR #76 owns the branch. The PR event run is pending with no jobs started; full non-draft validation has not run.
- The `Harness freshness` ruleset requirement remains a user-owned settings action.
