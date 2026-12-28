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
- [x] Map legacy task commits | Add exact SHA mappings for the original commits with unbracketed subjects.
- [x] Normalize historical SHA mappings | Match the exact SHA table format consumed by the Harness checker.
- [ ] Configure required Harness freshness check | User-owned repository ruleset change; require the check for PRs targeting dev.
- [ ] Observe stale feature PR failures | Verify #75 fails after the dev refresh merge before changing its branch.
- [ ] Rebuild feature work context | Refresh #75 only after its failure and reread the changed shared instructions.
- [ ] Record final refresh outcome | Link exact CI evidence and remaining user-owned settings action.

## PR allocation

- This task: consumer dev-first Harness refresh and target CI contract.
- Dependent PR #75: MWDN Linux Software Developer tailoring; its feature branch remains stale until the dev refresh is merged and its freshness failure is observed.

## Historical commit mappings

| Commit SHA | Original task | Subtask label | Reason |
|---|---|---|---|
| 07e0785c38edde5365a00df267c71160ff6c82e2 | Refresh consumer Harness dev context | Capture Harness dev-first refresh request | The initial task-capture commit omitted the required task-title delimiters; multiple late task entries require an exact SHA mapping. |
| d8bf7b0910227784cf9840d190ba428026f9d405 | Refresh consumer Harness dev context | Update Task 06 refresh policy | This commit replaces Task 06's historical same-PR pin rule with the reviewed dev-first sequence. |
| 86428381cc2b3565411c953dee96a4b4a90108cc | Refresh consumer Harness dev context | Update Task 11 CI contract | This commit updates the single consumer CI entrypoint contract for exact Harness dev pins. |
| 69c1460a2a898fadc1d31c6e487493e5ecc28138 | Refresh consumer Harness dev context | Record completed policy updates | This commit records completion and cross-links the Task 06 and Task 11 policy updates. |
| a7d74973adcd2ad62fe461755dc69251175a6a5d | Refresh consumer Harness dev context | Implement local Harness pin checker | This commit adds the checker for the gitlink and every reusable workflow caller. |
| 46724c16a882095e1782b1173022ceed5040c9da | Refresh consumer Harness dev context | Add local pin-checker regression tests | This commit adds focused tests for exact, stale, missing and malformed pin inputs. |
| c541e10896bfa676a9b2d4853111b47eb99c2d8d | Refresh consumer Harness dev context | Refresh consumer dev references | This commit updates the consumer CI reusable-workflow caller to current Harness dev. |
| 31ebe35592fefb2e3577eb4d33f648dfae4db821 | Refresh consumer Harness dev context | Refresh consumer dev references | This commit updates the .harness gitlink to the exact current Harness dev SHA. |
| 68a6a226757e6928fa4a04ce04a901b9f20a6e05 | Refresh consumer Harness dev context | Implement local Harness pin checker | This task-history commit records completion of the checker, regression tests and exact dev references. |
| 0dffcd88e994f6d62e85f454a887a5ff77ede83d | Refresh consumer Harness dev context | Add daily and dev-push freshness scans | This empty task-progress commit records the scan-routing implementation under its exact task subtask. |
| 37a7ee886e170076a4ff52cae38812a955946940 | Refresh consumer Harness dev context | Include merge-deleter caller in pin refresh | This commit aligns the merge-deleter reusable caller with current Harness dev. |
| ff869e3c78e2eb98a4284fcbc5f6b9ad334a9d6b | Refresh consumer Harness dev context | Include merge-deleter caller in pin refresh | This commit records the merge-deleter caller as part of the exact pin-refresh scope. |
| 54cd48a8965685d8665ce223fd50c6c9e9b8a0e9 | Refresh consumer Harness dev context | Add daily and dev-push freshness scans | This commit adds scheduled and consumer-dev push freshness scans. |
| 6d8d4c0039ebf982056254a569c299da86ae8599 | Refresh consumer Harness dev context | Update PR review instructions | This commit replaces same-PR pin guidance with the reviewed dev-first sequence. |
| c162cbd256c95e9a8b44d67f9f8d45b5f8059bfb | Refresh consumer Harness dev context | Record schedule activation boundary | This commit records the default-main schedule and immediate dev-push scan behavior. |
| 2a812a6d74c211ac1661a8a3efae8d9b9cfb667e | Refresh consumer Harness dev context | Record fast validation evidence | This commit records successful fast push checks and exact current dev pins. |


## Fast validation evidence

- Branch push run [52321836630](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/52321836630) completed successfully.
- Repository utility regression tests: 34 passed, 0 failed, including all eight Harness pin checker tests.
- Harness pin freshness: passed. The runner resolved current Harness dev as `9e2c2e8c4b70c44e03951afa6e7aa8435ef8c871`; the committed `.harness` gitlink and both reusable callers (consumer CI and merge-deleter) matched.
- The push event correctly skipped duplicate reusable validation because PR #76 owns the branch. The PR event run is pending with no jobs started; full non-draft validation has not run.
- The `Harness freshness` ruleset requirement remains a user-owned settings action.
