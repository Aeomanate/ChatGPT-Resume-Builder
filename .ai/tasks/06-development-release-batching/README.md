# Development release batching

## Original task

“Let's have a dev branch: here we'll have all current changes for the main. The resume-fit would be based on the dev too. As soon as the dev is ready to merge, we'll merge it with all accumulated changes. From the dev PR to main you'll form the release notes. Actually, the first table of changes would be a release note directly; it's already designed well. Ensure the harness is ready for it and will work as it does now.”

## Severity

Substantial

## Context and constraints

- `main` is the published release branch; `dev` is the integration branch for the next release.
- Feature and maintenance PRs target `dev`. All vacancy work uses the `resume-tailoring/` tree; do not create or preserve `resume-fit` as a working branch.
- Only one `dev`-to-`main` PR represents a release batch.
- Its first changes table is the canonical release-note content.
- Keep Harness reusable CI and target checks operating on all branches and PR bases; do not add a parallel CI path.
- The existing consumer CI checks the `.harness` gitlink against the latest numeric stable Harness release tag on every push and PR; supported tags have two or three numeric components (for example, `1.10.0`).
- When the pin is stale, update `.harness` on the same feature/maintenance PR being validated. Do not create submodule-only bump PRs. A dedicated automation maintenance PR is allowed only when the freshness gate itself needs correction and the repository owner has enabled/approved Actions PR creation; it must include both the gate correction and the pin update.

## Acceptance criteria

- A persistent `dev` branch exists from `main`.
- Target PR guidance uses only the `resume-tailoring/` tree for vacancy branches and keeps the dev-to-main release boundary.
- The domain catalogue contains only user-approved tags, each with a concise description and selection guidance.
- Consumer CI compares the tested revision's `.harness` gitlink with the latest numeric stable Harness tag using two- or three-component version numbers, and fails with the expected tag/SHA when stale.
- A stale pin is updated on the feature/maintenance PR under validation. A dedicated automation PR is permitted only for a freshness-gate correction and must include that correction plus the pin update; submodule-only bump PRs remain prohibited.
- Pushes and PRs targeting `dev` continue to use the existing Harness consumer CI and resume-builder checks.
- Only a merged `dev`-to-`main` PR triggers the main-only release workflow; its first changes table supplies release notes.
- Existing branch history is preserved; no rebase, reset or force-push is used.

## Subtasks

- [x] Record task and scope | Capture the release-batching request and branch constraints.
- [x] Create dev integration branch | Create dev from the current main head.
- [x] Route feature PRs through dev | Make dev the integration base and release boundary.
- [x] Keep resume-fit based on dev | Retarget the vacancy-specific PR after its lower policy PR merges.
- [x] Route Harness bumps to dev | Keep automated pin updates out of main.
- [x] Refresh Harness pin | Keep the consumer pinned to the latest immutable numeric stable Harness release.
- [x] Use same-PR pin updates | Add a blocking latest-release check to consumer CI and retire submodule-only bump PR automation.
- [x] Recognize current stable tags | Include three-component numeric stable tags such as `1.10.0` in version selection.
- [x] Refresh stable Harness 1.12.0 pin | Update `.harness` to the exact immutable commit for the latest stable release after Harness promotion; validate the consumer CI freshness gate and Windows build/package checks.
- [x] Align reusable workflow revision with stable pin | Update the consumer `uses:` SHA to the exact Harness stable commit so CI runs the same release as `.harness`.
- [x] Record user-requested Harness 1.12.0 pin refresh | Capture the explicit pin-update request and acceptance plan before changing the gitlink.
- [x] Refresh Harness stable pin | Move `.harness` to the exact published stable commit and preserve the original pin-update commit.
- [x] Validate latest stable pin | Confirm consumer CI accepts Harness stable `1.12.0` at `141dd06f51d374377086e6ef2e4e0bc8e29f18d5`.
- [x] Validate Harness CI on dev | Confirm branch and PR checks retain the existing reusable workflow.
- [x] Validate release boundary | Confirm only dev-to-main publishes one release with the first changes table.
- [x] Define vacancy branch lifecycle | Use one persistent tree branch per company/vacancy and preserve its history.
- [x] Complete open-PR readiness review | Review all open consumer PRs, correct task/PR-format/readiness defects, and preserve the release boundary.
- [x] Record stable pin and release validation | Close the 1.12.0 pin/workflow alignment and dev-to-main release cycle with exact CI and release evidence.

## Follow-up requirements

- Every vacancy fit gets its own persistent branch; do not stack multiple companies or vacancies on one branch.
- Branch shape: `resume-tailoring/<company-domain>/<company-name>/<vacancy-name>`.
- Before branch creation, follow the [domain catalogue's selection and approval process](../../resume-tailoring/domains.md#selection-and-approval); propose any new tag for user approval before adding it.
- Closing a vacancy PR must not delete its tailoring branch. Only ordinary feature branches are eligible for cleanup; never delete `main`, `dev` or any `resume-tailoring/*` branch.
- Keep each `resume-tailoring/*` PR limited to that vacancy's tailored resume and requested vacancy-specific deliverables; its task record, tailoring report and QA artefacts are allowed. Keep shared/general/project changes in separate `task/<slug>` PRs to `dev`, following the canonical scope boundary in the [PR-review workflow](../../workflows/pull-request-review.md#branch-and-release-flow).
- After the user reviews the delivered PDF and supplies corrections, apply them through the correction checkpoint in `resume-generation.md`. Only when the user explicitly starts the next cycle, close the previous vacancy PR without merging, preserve its branch, review current `dev`, and create the next variant from the updated general baseline.
- Changes intended for `dev` always go through focused feature PRs; never push directly to `dev`. Accumulate accepted feature PRs in `dev`, then update the existing `dev → main` release PR.
- Check active and archived task records before creating a task; prefer adding a subtask to this branch/release workflow task when scope matches.

## Pull-request allocation

- This task: target branch policy and same-PR Harness pin freshness enforcement.
- PR #37: historical standalone Harness 1.3 bump; merged before PR #33 and retired as a workflow pattern. PR #33 carries the 1.4 pin update alongside its resume work.
- PR #16: main-only PDF release workflow and release-note extraction.
- PR #17: dev integration and single-release-boundary guidance.
- PR #18: reusable summary policy and baseline career direction.
- PR #19: former versioned Harness bump-branch detection; superseded by the same-PR CI gate.
- PR #20: Harness 1.2 pin update.
- PR #5: vacancy-specific MedTech fit; closed without merge, with `resume-fit` preserved.
- PR #38: restore and define the tree-based vacancy branch lifecycle requirements.
- PR #40: correct stable-tag selection to include `1.10.0` and align the consumer gitlink with that exact stable tag; this is the documented freshness-gate correction exception.

## Validation evidence

- [x] Latest-release gate | Harness consumer CI run [50119128047](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/50119128047) passed the pin freshness check against Harness 1.4.
- [x] Same-PR correction | PR #33 updated `.harness` to 1.4 (`14637c9871b1c8b66a225bf6ea73c335c7ad9b32`) after CI identified the stale 1.3 pin.
- [x] Consumer validation | Harness CI [50119128047](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/50119128047) and resume-builder CI [50119126958](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/50119126958) passed all jobs.
- [x] Stable pin correction | PR #40 exact-head consumer CI [51199950986](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51199950986) passed the numeric stable-tag freshness check against Harness 1.10.0, commit validation, workflow definitions, Harness baseline and full repetition checks, isolated target checks and the Windows build.


## Follow-up request (2026-12-23)

> Continue obvious work until you have no new findings after review passes. Make all requested prs ready.

### Review plan

- [x] Inventory every open consumer PR; record its base/head, draft state, dependency chain and exact-head checks.
- [x] Review each PR diff, task ownership, commit subjects, body structure, mergeability, reviews and unresolved review threads.
- [x] Fix evidence-backed PR defects without pushing directly to dev or main, rewriting user-authored commits or merging without authorization.
- [x] Keep .harness aligned with the latest numeric stable Harness tag required by this task; do not substitute a development pre-release.
- [x] Re-run exact-head checks after changes; keep PRs blocked or draft when required checks need user approval or prerequisites are not integrated.
- [x] Record final readiness and remaining user-action blockers.

### Task-state correction

- The latest automation commit 64393243f48ce20217fe17da2807140c0d66d527 changed .harness from the validated stable pin to the Harness development head 85670eea8bdb89288a003b57093fe8d2127a9081 (tagged 1.10.5-dev). This conflicts with the stable-tag freshness contract above. The earlier stable-pin validation [run 51199950986](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51199950986) applies to commit 0440e9c02608b78f6ca3fb57e261069eb5e9782b, not the current head.
- Latest numeric stable tag is 1.10.0, resolving to commit b2e59b6f90dd3e7d961f2b82ee4fbb60ce18348d; the current branch pin must be restored to that commit before it can pass the stable-pin gate.


## Review results (2026-12-23)

- Consumer PR #40 is ready. Its current head restores .harness to stable tag 1.10.0 at b2e59b6f90dd3e7d961f2b82ee4fbb60ce18348d. Exact-head CI [run 51332840199](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51332840199) passed the stable-pin check, Harness and target workflow validation, full target repetition inventory, isolated target checks and Windows build/package inspection.
- Consumer PR #41 is ready. Exact-head CI [run 51304222860](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51304222860) passed Harness pin freshness, full target repetition inventory, target validation and Windows build/package inspection.
- Consumer release PR #39 remains draft because the history mapping from #41 and the new Harness SHA-specific history validator from #89 are not yet integrated into the required shared branches. Re-run its exact-head checks after those integrations; do not merge without user authorization.
- No consumer shared branch was modified directly and no PR was merged.


## User-approved follow-up — stable pin refresh (2026-12-23)

- The user explicitly requested a dedicated PR to update the consumer pin when no such PR is open. PR #40 corrected the stable-tag matcher and the 1.10.0 pin, but it is merged and predates Harness stable 1.12.0. No open pin-update PR exists.
- Create a focused PR from `dev` to update only the `.harness` gitlink to Harness stable 1.12.0 at `141dd06f51d374377086e6ef2e4e0bc8e29f18d5`.
- This user-directed exception supersedes the same-PR-only pin update preference for this release. Preserve the existing task history and use a new commit; do not rewrite history.
- Acceptance: exact `.harness` gitlink SHA matches stable tag 1.12.0; consumer CI passes stable-pin freshness, Harness workflow validation, target checks, and Windows build/package inspection; PR targets `dev` and remains separate from release PR #39.


### Append-only commit validation repair

- The task-record commit `0dd938487e160d3da4e9abb7f8e507ba9de90680` and pin commit `f37139fad2bb2173ca8be6819acdd7d5050e51e1` were created before the exact commit-subject labels were cross-checked. Their subjects are preserved; the two completed checklist labels above provide the unique exact task/subtask resolution required by Harness late-repair validation.
- Exact-SHA mappings below disambiguate both assistant-authored commits because their subjects contain non-canonical labels; they preserve the original commit subjects and task ownership without rewriting history.
- No commit was amended, rebased, reset or force-pushed. The correction is a new task-record commit.

## Historical commit mappings

| Commit SHA | Original task | Subtask label | Reason |
|---|---|---|---|
| 0dd938487e160d3da4e9abb7f8e507ba9de90680 | Development release batching | Record user-requested Harness 1.12.0 pin refresh | The task capture was committed with a non-canonical subject label; preserve the commit and identify its exact request-capture subtask. |
| f37139fad2bb2173ca8be6819acdd7d5050e51e1 | Development release batching | Refresh Harness stable pin | The gitlink update was committed with a non-canonical subject label; preserve the commit and identify its exact pin-refresh subtask. |
| 00845686e33e0098e005f249276d3066b562faeb | Development release batching | Record merged-PR-only release table validation | Task capture for PR #56; the request and plan were recorded before implementation. |
| 7f6b69bc9107ff42bc35ef992190b559149f4652 | Development release batching | Add merged-PR release table checker | Introduces the standalone checker for merged PR-number validation. |
| 2e52ae3d815c9fcb3a23d6dbd3b6da0ba0864a04 | Development release batching | Test merged-PR release table validation | Adds offline regression tests for merge status and editorial summaries. |
| e18d986266e1c6ce5bcbcb411f61443d0e6ad435 | Development release batching | Define vacancy branch lifecycle | Legacy subject used the generic “Backlog item” label; this exact commit adds the vacancy branch lifecycle requirements to this subtask. |
| 8f792f6818c46c9734839eb980bef5c01ae58fcf | Development release batching | Accept plain PR numbers in release table | Extends accepted PR-number cell syntax without adding description checks. |
| ce62e1ead11347b3f442166428550c0b064b3b25 | Development release batching | Validate merged PR numbers before publishing release notes | Integrates the check into the main-only publisher. |
| ecef061840d2482234a63dfe94c7d4d80693e500 | Development release batching | Support linked and plain PR number cells | Repairs parser handling for both linked and plain PR-number cells. |
| 9328067e3a22230f0cd0843b72848801d7b3f0d4 | Development release batching | Run release table checker tests in consumer CI | Runs the new offline checker tests in the existing CI utility-test job. |
| c66182bc4b7ea586500443b5c50b6b745630ab9a | Development release batching | Clarify that release summaries are unrestricted | Aligns the task record with the user's clarification that summary text is unrestricted. |
| c07a4b69f17a38ed67830c3c1555390b0fdb0ef2 | Development release batching | Record exact commit mappings for PR #56 | Repairs task metadata for the preceding append-only mapping commit. |


| 12e7c085b58ec2a3afe49974f243ceaaf5583d13 | Development release batching | Keep resume-fit based on dev | This historical commit adds the former vacancy-branch workflow and its synchronization constraints; retain the original ownership without restoring that policy as current guidance. |

### Reusable workflow revision alignment

- The current consumer workflow still references Harness reusable workflow commit `2bf0dd10a4b6ba3a89e36478e7b7398e514068b9` (baseline 1.4), even after `.harness` is pinned to stable 1.12.0. The reusable workflow deliberately checks out its own referenced SHA before running commit validation, so the old reference bypasses the 1.12.0 append-only task repair behavior and fails the pin PR's task-subject validation.
- Acceptance: `.github/workflows/ci.yml` references `Aeomanate/Harness-for-free-ChatGPT/.github/workflows/consumer-ci.yml@141dd06f51d374377086e6ef2e4e0bc8e29f18d5`; workflow contract validation passes; the PR commit checker uses the 1.12.0 task-repair behavior; all existing caller inputs remain supported.


## Stable Harness 1.12.0 and release completion (2026-12-23)

- PR #42 merged to consumer `dev` as `60382bc64f6e8f75892571d14e76ee8b49ca6537`. It updated `.harness` to stable 1.12.0 at `141dd06f51d374377086e6ef2e4e0bc8e29f18d5` and aligned `.github/workflows/ci.yml` to the same reusable-workflow commit.
- PR #42 exact-head full CI [51413343658](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51413343658) passed pin freshness, commit subjects, workflow definitions, Harness baseline, full repetition inventory, isolated target checks and Windows build/package inspection.
- PR #43 merged to consumer `dev` as `aec0f408cc7aa8f81bcf9c47fafea3ee3e5e31db`; it added exact-SHA mappings for 15 authored PR #33 commits without rewriting history. Exact-head full CI [51414759230](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51414759230) passed all gates, including Windows build/package inspection.
- Release PR #39 merged to `main` as `22d268adf851f03d6175f385893753f570900194`. Its first Changes table listed all ten direct feature PRs merged into `dev` since common commit `1114f9422c126804f583d85a2fc76045468a0f85`, in merge order.
- The main-only publisher [run 51415736380](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51415736380) passed generator tests, DOCX build, PDF conversion, release-note extraction and release creation. It published stable release [`general-resume-2`](https://github.com/Aeomanate/ChatGPT-Resume-Builder/releases/tag/general-resume-2) with `resume.pdf`.
- Main-push consumer CI [run 51415737133](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51415737133) passed Harness pin freshness, workflow definitions, Harness baseline, fast repetition review and isolated target checks.
- Immediately after PR #39 merged, `main` and `dev` had identical Git trees; the main merge commit had the prior `main` and `dev` release heads as its two parents.

## Stable Harness 1.13.0 pin refresh (2026-12-24)

**Trigger:** Harness stable 1.13.0 was promoted to `main` at commit `c4457c1cccee15c17b9fe28d2e9086e0f09f8944`, while consumer `dev` still points to stable 1.12.0 at `141dd06f51d374377086e6ef2e4e0bc8e29f18d5`.

**Original requirement:** Keep the consumer pinned to the latest immutable numeric stable Harness release, and keep the reusable workflow SHA aligned with the `.harness` gitlink.

### Acceptance criteria

- `.harness` points to exact stable Harness 1.13.0 commit `c4457c1cccee15c17b9fe28d2e9086e0f09f8944`.
- `.github/workflows/ci.yml` references the reusable `consumer-ci.yml` at that same exact commit.
- No development pre-release or mutable tag is used.
- Task-first capture and implementation commits are preserved; no history rewriting.
- Exact-head consumer CI passes pin freshness, workflow validation, commit/task checks, target checks and the single required platform build.

### Ordered subtasks

- [x] Record Harness 1.13.0 pin refresh request | Capture the stable promotion dependency and exact target SHA before implementation.
- [x] Update stable Harness pin and reusable workflow SHA | Align `.harness` and the `uses:` reference to the exact 1.13.0 commit.
- [x] Validate exact-head consumer CI | Confirm latest stable pin freshness and all required consumer checks.

### Pin implementation

- Harness release [1.13.0](https://github.com/Aeomanate/Harness-for-free-ChatGPT/releases/tag/1.13.0) resolves to immutable commit `c4457c1cccee15c17b9fe28d2e9086e0f09f8944`.
- The consumer `.harness` gitlink and reusable `consumer-ci.yml` reference are updated to that exact SHA in the same commit.
- The 1.12.0 pin remains in the historical release record above; no existing commit or task mapping is rewritten.

### Exact-head validation result

- Consumer CI [run 51535024564](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51535024564) passed stable Harness 1.13.0 pin freshness, task/commit validation, workflow definitions, full target repetition inventory, isolated target checks, Windows build and package inspection.
- The tested `.harness` gitlink and reusable workflow SHA both equal `c4457c1cccee15c17b9fe28d2e9086e0f09f8944`.

## Consumer main-to-dev synchronization after general-resume-3 (2026-12-24)

**Original requirement:** After every stable consumer promotion, merge `main` back into `dev` before starting the next feature batch.

**Trigger:** Consumer release PR #49 published `general-resume-3` from main commit `472296eb437cffa7d3c62c43a03fc0ecad40574e`.

### Acceptance criteria

- Use a merge-only PR from the exact main head into dev; preserve both histories.
- Verify main is an ancestor of dev after merge.
- Keep the consumer pinned to stable Harness 1.13.0 at `c4457c1cccee15c17b9fe28d2e9086e0f09f8944`.
- Preserve the 24-branch inventory and do not re-run the one-time cleanup manifest.

### Ordered subtasks

- [x] Record consumer main-to-dev sync | Capture the stable-release synchronization requirement and exact main head.
- [x] Merge main into dev after general-resume-3 | Merge PR #50 without rebasing or rewriting history.
- [x] Verify consumer synchronization | Confirm main is an ancestor of dev and the stable Harness pin remains 1.13.0.

### Synchronization result

- PR #50 merged as `b2929db28ec8c59a8c822e56a77380366ad69bb0`.
- Exact-head CI [run 51536268099](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51536268099) passed pin freshness, branch-cleanup safety tests, workflow validation, full target repetition inventory, isolated target checks and Windows build/package inspection.
- `main...dev` now reports 1 commit ahead and 0 behind; main is an ancestor of dev.
- `.harness` remains pinned to stable Harness 1.13.0 at `c4457c1cccee15c17b9fe28d2e9086e0f09f8944`.

## Consumer main-to-dev synchronization after general-resume-4 (2026-12-24)

**Original requirement:** After every stable consumer promotion, merge `main` back into `dev` before starting the next feature batch.

**Trigger:** Promotion PR #53 published [general-resume-4](https://github.com/Aeomanate/ChatGPT-Resume-Builder/releases/tag/general-resume-4) from main commit `8453302b1bae90765c5b5f016f4f7dc586655383`.

### Acceptance criteria

- Use a merge-only PR from the exact main head into dev; preserve both histories.
- Verify main is an ancestor of dev after merge.
- Keep the consumer pinned to stable Harness 1.13.0 at `c4457c1cccee15c17b9fe28d2e9086e0f09f8944`.
- Do not rerun the one-time branch cleanup manifest.

### Ordered subtasks

- [x] Merge main into dev after general-resume-4 | Merge PR #54 without rebasing or rewriting history.
- [x] Verify consumer synchronization | Confirm main is an ancestor of dev and the stable Harness pin remains 1.13.0.
- [x] Record main-to-dev sync after general-resume-4 | Capture PR #54, release and exact CI evidence.

### Synchronization result

- PR #54 merged as `e4f18e02cbc4cab04edd06ac7082bdd2afafd8e2`.
- Exact-head CI [run 51568653911](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51568653911) passed all Harness checks. The classifier inspected zero changed files, returned `required=false`, and the Windows job was skipped.
- `main` is an ancestor of `dev`; the comparison reports 1 development merge commit ahead and 0 commits behind.
- `.harness` remains pinned to stable Harness 1.13.0 at `c4457c1cccee15c17b9fe28d2e9086e0f09f8944`.


## Consumer release-table merged-PR validation (#18)

**User clarification (2026-12-24):** The release-table checker must validate only that each listed PR number refers to a merged PR. A description may be a concise PR summary; it must not be compared with the source PR title or body.

### Problem

The main-only publisher extracts the first Markdown table from the merged dev-to-main PR. A typo, closed-unmerged PR, open PR or unrelated PR number can therefore be presented as part of the stable release notes. Descriptions are intentionally editorial summaries and must remain flexible.

### Scope and constraints

- Add one focused checker for the first release table in the dev-to-main PR body.
- Validate each listed PR number against GitHub and require `merged_at != null`.
- Do not require the PR title, description, summary or body text to match the source PR.
- Do not enforce exact wording, summary quality, PR ordering, source branch, or a particular set of expected PRs.
- Preserve the existing table structure and release-note extraction behavior.
- Fail with a concise actionable error identifying the invalid PR number and its merge status.
- Keep the checker testable without live GitHub API access; use a small fixture or injected lookup interface.
- Do not add another workflow. Run the checker in the existing main-only publisher before release creation.
- Do not block release-table rows whose descriptions are rewritten summaries.

### Acceptance criteria

- Every non-header data row with a PR reference is checked for a valid PR number and merged state.
- A PR that is open, closed without merge, missing, malformed or inaccessible is rejected.
- A merged PR with any non-empty human-written summary is accepted, even when it differs from the PR title/body.
- The description cell is not compared with source PR metadata; its wording is entirely editorial.
- Tests cover merged PR with rewritten summary, open PR, closed-unmerged PR, missing PR, malformed number and GitHub lookup failure.
- Publisher runs this validation before release-note extraction/publication; existing PDF build and release behavior remains unchanged.
- No commit history is rewritten.

### Ordered subtasks

- [x] Implement a focused release-table PR-number checker | Validate only that referenced PRs exist and are merged; keep summary text editorial.
- [x] Add offline regression tests | Cover merged, open, closed-unmerged, missing, malformed and lookup-failure cases.
- [x] Integrate checker into main-only publisher | Fail before release creation when a listed PR is not merged.
- [x] Validate with representative release-table fixtures and CI | Confirm summaries can differ from source PR titles.
- [x] Record exact implementation and validation evidence | Preserve task-to-commit traceability.
- [x] Record exact commit mappings for PR #56 | Map the authored request, implementation and repair commits without rewriting them.
- [x] Record merged-PR-only release table validation | Preserve this exact subtask label for the associated PR #56 commit.
- [x] Add merged-PR release table checker | Preserve this exact subtask label for the associated PR #56 commit.
- [x] Test merged-PR release table validation | Preserve this exact subtask label for the associated PR #56 commit.
- [x] Accept plain PR numbers in release table | Preserve this exact subtask label for the associated PR #56 commit.
- [x] Validate merged PR numbers before publishing release notes | Preserve this exact subtask label for the associated PR #56 commit.
- [x] Support linked and plain PR number cells | Preserve this exact subtask label for the associated PR #56 commit.
- [x] Run release table checker tests in consumer CI | Preserve this exact subtask label for the associated PR #56 commit.
- [x] Clarify that release summaries are unrestricted | Preserve this exact subtask label for the associated PR #56 commit.

### Design decision

The checker answers one question: **“Was this PR merged?”** It does not answer whether the summary is accurate or well-written. That distinction is deliberate and is part of the acceptance criteria.


### Implementation result — PR #56

- [PR #56](https://github.com/Aeomanate/ChatGPT-Resume-Builder/pull/56) implements the merged-PR-only release table check.
- The publisher extracts the first table as before, then validates each PR number with the GitHub API and requires a non-null `merged_at`.
- Summary cells remain editorial: no source title/body comparison, wording check, ordering check, branch check or expected-set check is performed.
- Eight offline regression cases cover linked/plain PR numbers, merged PRs with rewritten summaries, open PRs, closed-unmerged PRs, missing PRs, malformed numbers and API failures.
- The existing consumer CI utility-test job runs the checker tests.
- Exact-head ready-for-review CI [run 51583828221](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51583828221) passed all five jobs: utility regression tests, Harness pin freshness, Harness/target validation, Windows path classification and Windows build.
- Task/commit validation passed after append-only SHA mapping repairs; no commit was rewritten.


## Consumer main-to-dev synchronization after general-resume-5 (#19)

**Original requirement:** After every stable consumer promotion, merge `main` back into `dev` before starting the next feature batch.

**Trigger:** Promotion PR #57 published [general-resume-5](https://github.com/Aeomanate/ChatGPT-Resume-Builder/releases/tag/general-resume-5) from main commit `d997f7f627e1edd383e72a01960805d3b27bd8fa`.

### Acceptance criteria

- Use a merge-only PR from the exact main head into dev; preserve both histories.
- Verify main is an ancestor of dev after merge.
- Keep the consumer pinned to stable Harness 1.13.0 at `c4457c1cccee15c17b9fe28d2e9086e0f09f8944`.
- Do not rerun the one-time branch cleanup manifest.

### Ordered subtasks

- [x] Merge main into dev after general-resume-5 | Merge PR #58 without rebasing or rewriting history.
- [x] Verify consumer synchronization | Confirm main is an ancestor of dev and the stable Harness pin remains 1.13.0.
- [x] Record main-to-dev sync after general-resume-5 | Capture PR #58, release and exact CI evidence.

### Synchronization result

- PR #58 merged as `dcaa4f36a99f8153f458963a07c839ad6b43ab8a`.
- Exact-head CI [run 51585676116](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51585676116) passed all five jobs. The zero-file synchronization correctly skipped Windows while retaining Harness and utility checks.
- Main-push consumer CI [run 51585421471](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51585421471) passed Harness and repository utility validation; Windows was skipped for the release-only merge.
- Main-only publisher [run 51585420709](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51585420709) passed and published `general-resume-5` with `resume.pdf`; the live release-table checker accepted merged PRs #55 and #56.
- `main` is an ancestor of `dev`; the comparison reports 1 development merge commit ahead and 0 commits behind.
- `.harness` remains pinned to stable Harness 1.13.0 at `c4457c1cccee15c17b9fe28d2e9086e0f09f8944`.


## Follow-up request (2026-12-24) — use tailoring branches only

> Resume-fit shouldn't be used. We use tailoring now.

### Scope and constraints

- Use `resume-tailoring/<company-domain>/<company-name>/<vacancy-name>` for every new vacancy branch.
- Do not create or repurpose `resume-fit` or use the `resume/*` prefix for new vacancy work.
- Keep the existing `resume-tailoring/*` lifecycle: one branch per company/vacancy, based on the current `dev` state, with its own PR and preserved history.
- The existing `resume-fit` ref contains unique commits not reachable from `dev`; this request does not authorize deleting that ref or renaming an active vacancy branch.

### Acceptance criteria

- Current branch guidance names only `resume-tailoring/*` as the persistent vacancy branch pattern.
- Cleanup protection and tests match that pattern; no `resume-fit` or `resume/*` exemption remains.
- Existing vacancy lifecycle, domain approval and per-vacancy isolation remain unchanged.
- No existing branch is deleted or renamed by this documentation/policy correction.

### Ordered subtasks

- [x] Record tailoring-only branch request | Preserve the exact request and define the current branch pattern.
- [x] Update vacancy branch guidance | Make resume-tailoring the only new-work pattern.
- [x] Align cleanup protection | Protect only main, dev and resume-tailoring/*.
- [x] Validate branch lifecycle | Confirm tests and consumer CI pass without changing active vacancy content.


- Tailoring-only branch policy validation passed in consumer CI [run 51608885589](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51608885589); the cleanup regression tests and Harness baseline/target checks passed.


## Follow-up request (2026-12-25) — resume correction checkpoint

**User request:** “Ensure that I'll take new resume variant after my corrections.”

**Scope:** Make the post-delivery feedback cycle explicit and ensure a later vacancy variant starts from the corrected general baseline, never from the previous tailored branch.

**Acceptance criteria:**
- After a tailored PDF is delivered, pause and wait for the user's corrections before starting another vacancy variant.
- Do not silently change the general baseline with vacancy-specific wording or assumptions.
- Classify each correction as a general factual update, a vacancy-specific change, or a global document-style preference; ask one targeted question when ownership is unclear.
- Apply general facts to the complete baseline through a focused PR to `dev`; apply vacancy-specific changes only to the current vacancy branch.
- Rebuild DOCX/PDF internally and repeat the full artifact QA after corrections. Deliver the PDF only by default; provide DOCX only when explicitly requested.
- Start the next vacancy branch from the corrected general baseline after the relevant baseline PR is merged to `dev`.
- Close the previous vacancy PR without merging only when the user explicitly starts the next cycle; preserve its tailoring branch.

**Ordered subtasks:**
- [x] Wait for user corrections before next variant | Define the post-delivery pause, correction classification, baseline update and next-variant source.

## Follow-up request — persist the approved systems domain (2026-12-25)

The NIX tailoring task records the user's approval of the `systems` branch domain, but the shared domain catalogue still says that no tags are approved. Persist the existing approval so future vacancy intake can reuse the approved tag instead of asking again.

### Subtasks

- [x] Record approved systems domain | Capture the existing user approval and the mismatch with the shared catalogue.
- [x] Add systems tag to the approved catalogue | Describe the domain and its selection guidance without broadening its meaning.

## Follow-up request — refresh the latest stable Harness pin (2026-12-26)

Ready-for-review validation of PR #74 found that the consumer still pins Harness 1.4 while the latest numeric stable Harness release is 1.15.0. Keep the pin and reusable workflow revision aligned on this same PR branch, as required by the existing same-PR freshness policy.

### Subtasks

- [x] Refresh latest stable Harness 1.15.0 pin | Update the .harness gitlink to the exact immutable release commit.
- [x] Align reusable workflow with stable pin | Point consumer-ci.yml to the same 1.15.0 commit.
- [x] Validate the corrected PR head | Pass the complete non-draft consumer CI gate before merge.

### Permission compatibility follow-up

The final-head workflow startup failure followed the Harness 1.15.0 upgrade. The reusable workflow declares write permissions for contents, pull requests, checks, issues and Actions; the consumer caller previously granted only contents read and pull-requests write. Scope the required write permissions to the reusable Harness job, not the independent utility-test job.

- [x] Grant Harness CI permissions at job scope | Match the reusable workflow's declared permissions without broadening unrelated jobs.
- [x] Revalidate final PR head | Confirm the reusable workflow starts and all required checks pass.

### Preserve same-PR pin maintenance

Harness 1.15.0's optional automatic pin-PR helper requires manual dispatch and scheduled triggers. This consumer's established policy is to avoid manual workflow triggering and update stale Harness pins on the same feature/maintenance PR. Disable only the generated pin-PR helper; retain the blocking stable-pin freshness gate and reusable validation.

- [x] Disable automatic Harness pin PR creation | Keep pin updates on the current feature or maintenance PR.
- [x] Validate the final integration | Confirm the pin gate, workflow definitions, Harness checks and target checks pass.

- Final exact-head PR validation passed on 1813f5cc4d4d4cafb1542c62508052d03ecc4f58 (run [51949337444](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51949337444)): stable pin freshness, reusable workflow and target workflow definitions, commit subjects, Harness baseline, fast and full repetition reviews, isolated target checks, and artifact preservation.
- Automatic pin-PR generation remained disabled, preserving the same-PR pin policy and avoiding manual workflow dispatch.

## Follow-up request (2026-12-25) — standardize task and vacancy branch names

**Original request:**

> I see we don't have a branch naming rule. I see resume/ and P2. Make all consistent and appropriate to the latest harness. Ensure you've updated to the latest harness. Continue

### Scope and constraints

- This task owns the target's branch and release policy; it is the canonical owner of branch naming.
- Ordinary task, maintenance, CI, documentation and repository-policy branches use `task/<task-name>` with a lowercase kebab-case slug.
- Vacancy branches use `resume-tailoring/<company-domain>/<company-name>/<vacancy-name>` and follow the existing domain approval and per-vacancy lifecycle.
- Task priority and subpriority remain in task-folder metadata only; never put `P0`–`P4` or subpriority numbers in branch names.
- Existing out-of-pattern refs are legacy history, not templates. Preserve unique work and active PR heads; use the guarded cleanup workflow only after exact-head, open-PR and reachability checks.
- Keep the consumer pinned to the latest stable Harness release. The `.harness` gitlink and reusable `consumer-ci.yml` caller must reference the same immutable stable commit; do not pin unreleased Harness `dev`.

### Acceptance criteria

- The target PR workflow defines the canonical ordinary-task and vacancy branch patterns.
- New ordinary work uses `task/<lowercase-kebab-case>`; new vacancy work uses the exact `resume-tailoring/<domain>/<company>/<vacancy>` pattern.
- Priority values appear only in task-folder metadata, never branch names.
- Legacy `resume/*`, priority-prefixed and other out-of-pattern refs are explicitly classified and preserved or retired only through verified cleanup.
- The consumer's `.harness` gitlink and reusable workflow SHA match the latest stable Harness release.

### Ordered subtasks

- [x] Record branch naming request | Preserve the request and constraints in this canonical task owner.
- [x] Define canonical task branch format | Use task/<slug> for ordinary work.
- [x] Preserve vacancy branch format | Use resume-tailoring/<domain>/<company>/<vacancy>.
- [x] Verify latest stable Harness pin | Confirm gitlink and reusable workflow match stable 1.14.0.
- [x] Reconcile legacy branch refs | Preserve active and unique history; retire temporary refs only through guarded cleanup.

### Current branch classification (2026-12-26)

| Branch | Classification | Handling |
|---|---|---|
| `main`, `dev` | Permanent protected branches | Preserve. |
| `resume-tailoring/networking-systems/nvidia/senior-c-c-cpp-software-engineer` | Canonical vacancy branch | Preserve as active vacancy history. |
| `resume-tailoring/systems/nix/middle-cpp-developer` | Canonical vacancy branch | Preserve as active vacancy history. |
| `task/dev-main-review-release` | Canonical task branch; PR #69 | Preserve until PR closure/merge. |
| `task/merge-deleter-integration` | Canonical task branch; PR #70 | Preserve until PR closure/merge. |
| `feature/approved-systems-domain` | Pre-policy active legacy branch; PR #74 | Preserve unchanged while its PR is open; do not use as a new-work pattern. |
| `resume/globallogic-python-ai-irc310427` | Legacy vacancy branch with unique history | Preserve; protected explicitly by the merge-deleter caller. |
| `P2-dev-main-review-release` | Obsolete priority-prefixed temporary branch | Exact head is in the guarded cleanup manifest; delete only after PR #69 merges and cleanup verifies reachability and no open PR. |

## Follow-up request — refresh stable Harness 1.16.0 pin (2026-12-26)

The Harness stable release advanced to 1.16.0 while PR #69 was under validation. Its release updates `.ai/workflows/TASKS_AND_COMMITS.md`, so the prior 1.15.0 work context is stale. Update the consumer gitlink and reusable workflow to the exact 1.16.0 commit on this same PR branch, then rerun the full freshness gate.

### Ordered subtasks

- [x] Record latest stable Harness 1.16.0 refresh | Capture the newly published stable revision and changed shared instruction.
- [x] Refresh consumer Harness gitlink and workflow | Keep both references on the exact stable commit.
- [ ] Revalidate PR after Harness refresh | Pass the complete freshness and consumer CI gates.


## Follow-up request (2026-12-28) — dev-first Harness refresh

**User request:** “Ensure you've updated to the latest harness.”

**Current contract:** Harness 1.23.0 changes consumer refresh to an explicit, reviewed dev-first sequence. The exact current Harness dev commit at task capture is `9e2c2e8c4b70c44e03951afa6e7aa8435ef8c871`. This follow-up supersedes the earlier numeric-stable, same-feature-PR pin rule above.

### Scope and constraints

- First update consumer `dev` through a focused reviewed PR. Set the `.harness` gitlink and every reusable Harness workflow caller to the exact same current Harness `dev` SHA.
- After the consumer-dev refresh merges, allow the dev-push scan to publish Harness freshness failures on open feature PRs. Do not update feature PR branches before their failure is observed.
- After each feature PR fails, stop implementation on that PR, read the failure and changed-path list, then update its gitlink and all reusable workflow callers to the exact current Harness `dev` SHA.
- Rebuild that PR's work-context package, verify its target/base/Harness revisions, and reread both repositories' changed shared instructions, workflows, scripts and integration files before resuming.
- Keep updates manual, explicit and reviewed. Do not use `@stable`, `@main`, mutable branch refs, auto-update pin automation, generated pin PRs or `workflow_dispatch`.
- Keep the single consumer CI entrypoint and Linux-only resume checks. Add a local gate that compares the committed gitlink and every Harness workflow caller against live Harness `dev`.
- Keep daily scheduled scans and a consumer `dev` push scan. These events must still invoke the reusable workflow in scan-only mode after a local pin failure so stale feature PRs receive explicit failures.
- Require the `Harness freshness` status check for PRs targeting `dev`; the repository owner must configure this in the ruleset.
- The MWDN vacancy PR #75 remains draft until the dev refresh merges and its post-merge freshness failure is observed.

### Acceptance criteria

- Consumer `dev` has an exact current Harness dev gitlink and matching reusable workflow caller.
- Consumer CI verifies both values against live Harness dev before invoking the reusable workflow.
- Scheduled and dev-push scans preserve stale-PR reporting when the local gate fails.
- Feature PRs are refreshed only after their Harness freshness failures.
- Work-context manifests prove exact target, target-base, Harness workflow and gitlink revisions.
- The user retains ready-for-review and merge authority; no pin changes occur silently.

### Ordered subtasks

- [ ] Record dev-first refresh request | Capture the updated Harness integration contract and feature-PR dependency order.
- [ ] Refresh consumer dev pin and caller | Update both references to the exact current Harness dev commit in a focused PR.
- [ ] Add live Harness dev freshness gate | Validate the gitlink and every reusable workflow caller before reusable CI.
- [ ] Preserve scheduled and dev-push scans | Run stale-PR scanning after a local pin failure.
- [ ] Require Harness freshness for dev PRs | Record the repository ruleset requirement and owner action.
- [ ] Refresh stale feature PRs after failure | Apply the exact current dev pin only after each failure is observed.
- [ ] Rebuild and reread feature work contexts | Verify exact revisions and apply changed shared instructions before resuming.

The focused implementation and evidence are tracked in [Refresh consumer Harness dev context](../P1-0-refresh-consumer-harness-dev-context/README.md). The separate unmerged `task/enable-harness-auto-refresh` branch proposes mutable `@stable` and automated pin updates; it remains preserved and is excluded from this manual dev-first implementation.

## Follow-up request (2027-01-02) — isolate vacancy-tailoring branch scope

**User request (reconstructed from the current conversation):** Restrict resume-tailoring branches to vacancy-specific tailoring derived from the general resume. Move shared cover-letter examples out of the MWDN tailoring branch into a separate PR, and put every other shared, general or project-wide addition/change in its own PR targeting dev.

### Scope and constraints

- A vacancy branch starts from the current general-resume baseline on dev and owns only that vacancy's tailored resume content and deliverables.
- The vacancy's own task record, tailoring report and QA artefacts may remain with the vacancy work because they document that specific application.
- Shared reference examples, general-resume facts, domain catalogue changes, reusable documentation, standards/workflows, generator code, tests, tooling and CI changes are not vacancy-specific and must not be added to a resume-tailoring branch.
- Each shared/general/project-wide outcome gets its own task record, ordinary task branch and focused PR targeting dev. General factual corrections follow the baseline-update checkpoint in resume-generation.md.
- Preserve existing branch histories. This rule governs new work; do not rewrite closed or legacy vacancy branches as part of this policy change.

### Acceptance criteria

- The canonical PR-review workflow explicitly defines the permitted content of resume-tailoring branches and PRs.
- Shared/general/project changes are required to use separate task branches and focused PRs targeting dev.
- Vacancy-specific resume content, requested vacancy-specific cover letters, tailoring reports, QA artefacts and the vacancy task record remain allowed.
- The rule is linked to the existing resume-generation correction checkpoint and does not duplicate or weaken it.
- Existing branches and closed PR histories remain unchanged.

### Subtasks

- [x] Enforce vacancy-branch scope isolation | Define allowed vacancy content and route every shared/general change to a separate dev PR.
- [ ] Validate branch-scope guidance | Review canonical links, PR scope and exact-head CI.
