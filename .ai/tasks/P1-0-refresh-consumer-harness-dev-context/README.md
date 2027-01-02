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
- Promote the consumer update through a focused reviewed PR against `dev`; take its pin from the live Harness branch.
- The single consumer CI entrypoint checks its recorded revisions against live Harness `dev` before invoking reusable CI.
- Preserve the single CI entrypoint, Linux-only resume build, isolated target image, DOCX/PDF artifact handoff, and main-only publishing.
- Add daily scheduled scans and a consumer `dev` push scan. A local pin failure on these scan events must still allow the reusable workflow's stale-PR scan to run.
- No mutable `@stable`, `@main`, branch refs, auto-update-pin automation, generated pin PRs, `workflow_dispatch`, manual workflow triggering or silent pin mutation.
- After the dev refresh merges, allow existing feature PRs to receive Harness freshness failures. Do not refresh feature branches before their post-merge failure is observed.
- The MWDN vacancy PR #75 is intentionally draft. Its branch must be refreshed only after the consumer-dev update merges and the resulting Harness freshness failure is observed.
- The unmerged branch `task/enable-harness-auto-refresh` has three unique commits and no associated PR. Its mutable `@stable` and automatic pin-update proposal conflicts with the user's explicit manual-refresh requirement; preserve it and do not reuse or merge it.
- At task capture, the repository ruleset protected `main` and `dev` without required status-check entries. The current configuration is recorded in the 2027-01-02 review follow-up below.
- The repository default branch is `main`. GitHub schedule events run from the default branch, so the daily scan becomes active after this CI entrypoint is promoted to `main`. The immediate post-refresh stale-PR scan is provided by the `dev` push trigger; release promotion remains user-controlled.
- Do not merge PRs or change PRs from draft to ready without the user's explicit direction.

## Acceptance criteria

- The submodule pointer and every reusable caller resolve to one SHA selected from current Harness `dev`.
- `ci.yml` checks the gitlink and all caller refs against live Harness dev before invoking reusable CI.
- The caller keeps one Harness invocation, Linux-only target checks, target image pin and resume DOCX/PDF artifact paths.
- CI includes branch pushes, PR opened/synchronize/reopened/ready events and a daily schedule; it contains no manual dispatch or automatic pin update.
- A failed local freshness gate still allows the reusable workflow to perform scan-only stale-PR checks on consumer dev pushes and scheduled runs.
- Task 06 and Task 11 describe the current dev-first refresh and CI ownership contracts.
- Focused behavior tests cover correct pins, stale gitlinks, stale workflow callers, missing callers and invalid revisions.
- The exact dev-refresh PR head passes fast validation and full non-draft validation when the user authorizes readiness.
- The consumer ruleset must require `Harness freshness` for PRs targeting `dev`; owner configuration remains pending.
- After merge, PR #75 receives the expected freshness failure before its branch is updated. Its work context is then rebuilt from the exact head/current Harness dev, shared instructions are reread and the resume work resumes.

## Subtasks

- [x] Capture Harness dev-first refresh request | Record the current contract, user constraints and dependent PR sequence.
- [x] Update Task 06 refresh policy | Replace the historical same-PR pin rule with the current reviewed dev-first sequence.
- [x] Update Task 11 CI contract | Record the exact current dev pin and local freshness-gate ownership.
- [x] Record completed policy updates | Link the current dev-first policy from Task 06 and the single CI entrypoint contract from Task 11.
- [x] Implement local Harness pin checker | Validate the gitlink and all reusable workflow caller refs against a supplied current SHA.
- [x] Add local pin-checker regression tests | Cover valid, stale, missing and malformed pin/caller states.
- [x] Refresh consumer dev references | Apply the selected revision to the submodule and CI callers.
- [x] Include merge-deleter caller in pin refresh | Align the separate reusable merge-deleter caller with the same exact Harness dev SHA.
- [x] Add daily and dev-push freshness scans | Preserve stale-PR scanning after a failed local pin gate.
- [x] Update PR review instructions | Replace same-PR pin guidance with the current dev-first refresh sequence.
- [x] Record schedule activation boundary | Document default-main scheduling and the immediate dev-push scan.
- [x] Validate consumer refresh PR | Pass fast checks and full validation after the user's ready transition.
- [x] Record fast validation evidence | Record the exact-head push run, 34 passing tests and both current-dev caller checks.
- [x] Resolve PR validation findings | Repair the Task 06 link and map the original task-capture commit.
- [x] Map legacy task commits | Add exact SHA mappings for the original commits with unbracketed subjects.
- [x] Normalize historical SHA mappings | Match the exact SHA table format consumed by the Harness checker.
- [x] Polish task evidence and mappings | Keep validation evidence in the PR handoff and shorten mapping reasons.
- [x] Reduce task-record repetition | Clarify scope and acceptance wording while retaining required commit mappings.
- [x] Configure required Harness freshness check | Require the check for PRs targeting dev.
- [x] Observe stale feature PR failures | Verify #75 fails after the dev refresh merge before changing its branch.
- [x] Rebuild feature work context | Refresh #75 only after its failure and reread the changed shared instructions.
- [x] Record final refresh outcome | Link exact CI evidence and remaining user-owned settings action.

## PR allocation

- This task: consumer dev-first Harness refresh and target CI contract.
- Dependent PR #75: MWDN Linux Software Developer tailoring; its feature branch remains stale until the dev refresh is merged and its freshness failure is observed.

## Historical commit mappings

| Commit SHA | Original task | Subtask label | Reason |
|---|---|---|---|
| 07e0785c38edde5365a00df267c71160ff6c82e2 | Refresh consumer Harness dev context | Capture Harness dev-first refresh request | Initial task capture; the commit subject lacks task metadata. |
| d8bf7b0910227784cf9840d190ba428026f9d405 | Refresh consumer Harness dev context | Update Task 06 refresh policy | Updated Task 06's consumer refresh sequence. |
| 86428381cc2b3565411c953dee96a4b4a90108cc | Refresh consumer Harness dev context | Update Task 11 CI contract | Aligned Task 11's CI ownership with the shared caller. |
| 69c1460a2a898fadc1d31c6e487493e5ecc28138 | Refresh consumer Harness dev context | Record completed policy updates | Recorded completion and cross-links for both policy owners. |
| a7d74973adcd2ad62fe461755dc69251175a6a5d | Refresh consumer Harness dev context | Implement local Harness pin checker | Implemented the live pin comparison for the consumer caller set. |
| 46724c16a882095e1782b1173022ceed5040c9da | Refresh consumer Harness dev context | Add local pin-checker regression tests | Covered exact, stale, absent and malformed pin inputs. |
| c541e10896bfa676a9b2d4853111b47eb99c2d8d | Refresh consumer Harness dev context | Refresh consumer dev references | Moved the consumer CI caller to the selected dev revision. |
| 31ebe35592fefb2e3577eb4d33f648dfae4db821 | Refresh consumer Harness dev context | Refresh consumer dev references | Recorded the selected dev revision as the submodule gitlink. |
| 68a6a226757e6928fa4a04ce04a901b9f20a6e05 | Refresh consumer Harness dev context | Implement local Harness pin checker | Marked the checker, tests and caller refresh complete. |
| 0dffcd88e994f6d62e85f454a887a5ff77ede83d | Refresh consumer Harness dev context | Add daily and dev-push freshness scans | Empty progress commit for scheduled and dev-push routing. |
| 37a7ee886e170076a4ff52cae38812a955946940 | Refresh consumer Harness dev context | Include merge-deleter caller in pin refresh | Changed the merge-deleter reusable ref. |
| ff869e3c78e2eb98a4284fcbc5f6b9ad334a9d6b | Refresh consumer Harness dev context | Include merge-deleter caller in pin refresh | Added its refresh subtask to the owning task record. |
| 54cd48a8965685d8665ce223fd50c6c9e9b8a0e9 | Refresh consumer Harness dev context | Add daily and dev-push freshness scans | Added scheduled and consumer-dev push triggers. |
| 6d8d4c0039ebf982056254a569c299da86ae8599 | Refresh consumer Harness dev context | Update PR review instructions | Aligned target review guidance with the dev-first policy. |
| c162cbd256c95e9a8b44d67f9f8d45b5f8059bfb | Refresh consumer Harness dev context | Record schedule activation boundary | Documented when the daily schedule becomes active. |
| 2a812a6d74c211ac1661a8a3efae8d9b9cfb667e | Refresh consumer Harness dev context | Record fast validation evidence | Captured the fast-check outcome and exact pins. |
| 5480d8a375523758039a4fa25fba02f668c5ed81 | Refresh consumer Harness dev context | Record the latest Harness dev advance | The request-capture commit omitted the required colon-separated subtask/detail boundary; preserve its exact authored history and map it to the unique request-capture item. |
| 6e93b860c8944b60f164649c58ce187677224a21 | Refresh consumer Harness dev context | Refresh consumer dev references | The implementation commit's task tree repeats this legacy label; the current record preserves one canonical item and maps the exact commit to it. |
| f20305455b075d4f7f2cf7a1fcd2179706558167 | Refresh consumer Harness dev context | Obtain exact-head CI work context | The progress commit reuses a prior task label; the current follow-up reuses the existing unique context-verification item. |


## Evidence

- Exact-head validation runs, summaries and the immutable work-context artifact are linked from [PR #76's Handoff](https://github.com/Aeomanate/ChatGPT-Resume-Builder/pull/76).


## Previous refresh outcome — PR #76

- Consumer refresh PR #76 merged into `dev`; its exact-head full validation and merge are recorded in [PR #76](https://github.com/Aeomanate/ChatGPT-Resume-Builder/pull/76).
- The post-merge `dev` scan published the required Harness freshness failure for MWDN PR #75. The subsequent refreshed MWDN head passed full CI and generated a complete work-context artifact; its exact revisions and evidence are recorded in [PR #75](https://github.com/Aeomanate/ChatGPT-Resume-Builder/pull/75).
- PR #75 was closed unmerged on 2027-01-01. Its vacancy branch remains preserved. No feature-branch refresh is pending for that closed PR.
- At the time PR #76 merged, `MainProtect` had no required status-check rule. The owner action remained pending at that time.

## Follow-up request (2027-01-02) — refresh after Harness dev advance

**User request:** “Continue. You also could use ci to get the full repo snapshot.”

**Scope:** Refresh the consumer's `dev` integration again because Harness `dev` advanced after PR #76. Obtain the current paired work-context package from a meaningful task-branch push through the existing CI workflow; do not use manual dispatch or an evidence-only commit.

**Current state:**

- Target `dev`: `666e3ead9f300e2c61945c476f10f1cffedf21ec`.
- Harness `dev`: `7404c047160a8d4adb0f62ada144bc9fc78568a3` (development release `1.23.25-dev`, published after Harness PR #230).
- This branch refreshes the target gitlink and both reusable-workflow callers to exact current Harness `dev` `7404c047160a8d4adb0f62ada144bc9fc78568a3`.
- The earlier CI work-context package is complete and integrity-verified, but its Harness revision predates the current `dev` head. This branch's next CI push must produce a new paired package before preflight evidence is accepted.

**Constraints:**

- Update the target `dev` branch through one focused, reviewed PR. Do not write directly to `dev`.
- Set the `.harness` gitlink, the sole `consumer-ci.yml` caller and the `merge-deleter-reusable.yml` caller to the exact current Harness `dev` SHA.
- Preserve the single consumer CI entrypoint, Linux-only target checks, isolated target image, DOCX/PDF artifact handoff and manual pin ownership.
- Keep all unrelated resume, cover-letter, branch-policy and general-resume changes in separate PRs.
- Do not refresh any vacancy branch before the consumer-`dev` refresh merges and a new freshness failure is observed.
- The user has authorized progressing the requested PRs through validation and merge. The active `MainProtect` ruleset now requires both `Harness freshness` and `harness / Refresh Harness and validate target` for PRs targeting `dev`; both required contexts are successful on this PR head.

**Acceptance criteria:**

- The gitlink and every reusable Harness workflow caller match the exact current Harness `dev` SHA.
- The consumer caller grants `statuses: write` at workflow and Harness-job scope, matching the current reusable workflow's freshness-status publication contract.
- The task branch push produces a CI work-context artifact whose manifest matches the exact target commit, selected Harness workflow commit and committed gitlink.
- The generated package index and manifest are verified first; the paired preflight completes against the exact artifact.
- `INDEX.md` exposes mandatory sources as Markdown links, including paired `.harness/` links, and the root `.gitignore` excludes generated `/snapshot/` receipts.
- Focused checks and full non-draft PR validation pass, with no actionable in-scope review findings.
- The PR targets `dev`; merge waits for the required `Harness freshness` status check to be configured in the active ruleset.
- After merge, verify the consumer `dev` head and stale-feature scan. Do not refresh a feature branch before its failure is observed.

**Ordered subtasks:**

- [x] Capture current Harness dev refresh request | Record exact revisions and the CI snapshot recovery path.
- [x] Refresh consumer gitlink and workflow callers | Align the submodule and both immutable workflow refs to current Harness dev `7404c047160a8d4adb0f62ada144bc9fc78568a3`; preserve status permissions.
- [x] Obtain exact-head CI work context | Verify artifact identity and every manifest entry.
- [x] Run paired preflight and fast validation | Use the Markdown-linked target index and snapshot ignore rule; read both current instruction sets from the exact package.
- [x] Review and fully validate refresh PR | Fix findings and pass the exact-head non-draft gate.
- [x] Merge after required status-check configuration | Integrate the reviewed refresh through the protected dev PR.
- [x] Verify post-merge freshness scan | Confirm dependent feature branches receive the expected checks.
- [x] Record current refresh outcome | Reconcile task status and remaining owner action.

## Follow-up review correction (2027-01-02)

The final PR review found that newly added utility tests asserted literal source text in INDEX.md and .gitignore. The Harness test standard requires observable behavior checks rather than source-presence assertions. The paired preflight and exact-head CI provide the appropriate verification for the mandatory-source links, receipt handling and reusable workflow permissions.

- Consumer refresh PR #77 merged after `MainProtect` required both status checks. Its final exact-head validation passed, and post-merge dev scan [run #1362](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/53305675874) succeeded after inspecting zero open consumer PRs.

### Subtasks

- [x] Resolve final PR review findings | Remove source-presence assertions and reconcile the live required-check configuration.
- [x] Revalidate exact PR head | Pass paired preflight and full non-draft CI after the review correction.

## Follow-up request (2027-01-02) — refresh after Harness dev advanced again

**User request:** “Continue.”

**Scope:** Continue the current target-repository work. Harness `dev` advanced after consumer PR #77 merged, so refresh consumer `dev` through another focused PR before resuming the dependent cover-letter PR. Use the existing CI work-context artifact path to obtain the full exact-head paired snapshot.

**Observed starting state:**

- Consumer `dev` is `af5fab5f93114632696ae7bc5aabd1c1aad26c12` and pins Harness `7404c047160a8d4adb0f62ada144bc9fc78568a3` in `.harness/`, `ci.yml` and `merge-deleter.yml`.
- Current Harness `dev` is `fe04db497dd33819ac42229d2f5b7f5306dddf47`.
- Stable Harness release remains `1.23.0`; the consumer integration contract is dev-first, so use the live dev SHA rather than the stable tag.
- Cover-letter PR #79 has an exact-head freshness failure because its current Harness pin is stale. Do not refresh that feature branch until this consumer-dev refresh is integrated and the post-merge freshness failure is observed.

### Constraints

- Work only in this consumer repository and its declared Harness submodule dependency.
- Update consumer `dev` through a focused reviewed PR. Never push directly to `dev`.
- Align `.harness`, the `consumer-ci.yml` caller and the `merge-deleter-reusable.yml` caller to the exact same live Harness `dev` SHA.
- Preserve the single consumer CI entrypoint, daily and dev-push stale scans, Linux-only target checks, isolated target image and DOCX/PDF artifact handoff.
- Keep cover-letter references and GoITeens general-resume changes in separate PRs.
- Do not refresh PR #79 before its post-merge Harness freshness failure is observed.
- Use the existing CI workflow to obtain the exact-head work-context artifact; no manual workflow dispatch or no-op/evidence-only commits.

### Acceptance criteria

- The consumer gitlink and both reusable workflow callers match the exact current Harness `dev` SHA.
- A meaningful task-branch push produces a work-context package for the exact target and Harness revisions.
- Verify artifact identity and manifest, then run paired preflight for both repositories and the active task.
- Freshness, fast checks, full exact-head PR validation, task/commit mapping and review checks pass.
- Merge the focused refresh PR to `dev`, verify its merge and resulting dev head, and confirm the stale-feature scan reports PR #79 before refreshing it.
- Rebuild PR #79's work context at its exact updated head and current Harness revision, reread changed shared sources, then resume its validation.

### Subtasks

- [x] Record the latest Harness dev advance | Capture the current consumer and Harness revisions and dependent PR sequence.
This follow-up reuses the existing completed `Refresh consumer dev references` and `Obtain exact-head CI work context` subtasks above; no duplicate checklist labels are introduced.

- [x] Run paired preflight | Read the exact target/Harness package and active task with fresh receipts.
- [x] Validate and merge consumer refresh | Pass exact-head full CI and integrate through the protected dev PR.
- [x] Observe dependent freshness failure | PR #79 received the expected failure after PR #80 merged and before its branch refresh.
- [x] Refresh and resume cover-letter PR | PR #79 was refreshed, passed exact-head validation and merged into dev.

## Follow-up request (2027-01-02) — refresh after Harness stable-policy implementation advanced dev

**User request:** “Continue.”

**Scope:** Refresh this consumer's existing legacy development-channel pin because Harness `dev` advanced after the stable-release policy implementation merged. Keep the refresh in this repository, through a separate reviewed PR to `dev`, then resume the open GoITeens general-resume PR only after its post-refresh freshness failure is observed.

**Verified starting state:**

- Consumer `dev`: `115fcd7dc2562559be8395e5c52b12ef75ad5484`.
- Consumer `.harness` gitlink: `fe04db497dd33819ac42229d2f5b7f5306dddf47`.
- Both reusable workflow callers currently use `fe04db497dd33819ac42229d2f5b7f5306dddf47`.
- Current Harness `dev`: `230b0845a4bf0d0a24a67fe2ec9662ed2cc067b4`.
- Latest stable Harness release: `1.23.0` at `bebbe6cc6cafc7ce20c0856790eca2e029eba093`; its consumer policy marker is absent. The current policy therefore keeps existing consumers on the legacy `dev` baseline until the first policy-bearing stable release.
- Open PR #81 is the GoITeens general-resume update. Its freshness check failed because the selected Harness `dev` revision advanced beyond the consumer pin. Do not refresh PR #81 until the consumer-dev refresh merges and the post-merge scan publishes its freshness failure.
- The active `MainProtect` ruleset requires both `Harness freshness` and `harness / Refresh Harness and validate target` for PRs targeting `dev`.

**Constraints:**

- Update the consumer gitlink, `.github/workflows/ci.yml` reusable-workflow caller and `.github/workflows/merge-deleter.yml` caller to the exact same current Harness `dev` SHA.
- Preserve the single consumer CI entrypoint, daily and dev-push stale scans, Linux-only target checks, isolated target image and DOCX/PDF artifact handoff.
- Keep the GoITeens general-resume changes and any feature-branch refresh separate from this integration refresh.
- Do not change Harness or any other repository; use the current Harness revision only as the declared submodule dependency.
- Obtain the exact-head paired work-context artifact through the existing CI push workflow; do not use manual dispatch or evidence-only commits.
- Merge only after exact-head full validation and the configured required checks pass.

**Acceptance criteria:**

- The target gitlink and both reusable callers match `230b0845a4bf0d0a24a67fe2ec9662ed2cc067b4`.
- The meaningful task-branch push produces a CI work-context package for the exact target and Harness revisions.
- Verify every manifest entry, read the package index/manifest first and complete paired target/Harness preflight.
- Fast and full non-draft PR validation, repetition review, task mapping and PR-scope review pass.
- Merge the focused refresh PR into `dev`; verify the merge and resulting target head.
- Confirm the post-merge stale-PR scan publishes the expected failure for PR #81 before refreshing that feature branch.
- Refresh PR #81 from the current `dev` base and active Harness baseline, rebuild its exact work context, reread changed sources and rerun validation.

**Ordered subtasks:**

- [ ] Capture third Harness dev refresh request | Record the current target/Harness revisions and legacy baseline.
- [ ] Align third consumer pin set | Update the gitlink and both reusable workflow callers to current Harness dev.
- [ ] Obtain third exact-head work context | Verify the artifact and every manifest-listed file.
- [ ] Complete third paired preflight and validation | Read both current instruction sets and pass exact-head full CI.
- [ ] Merge third consumer refresh PR | Integrate the focused pin refresh through protected dev.
- [ ] Observe PR #81 freshness failure | Confirm the post-merge dev scan before refreshing its branch.
- [ ] Refresh and resume PR #81 | Merge current dev into the feature branch, rebuild context and validate the exact head.

