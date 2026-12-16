# Development release batching

## Original task

“Let's have a dev branch: here we'll have all current changes for the main. The resume-fit would be based on the dev too. As soon as the dev is ready to merge, we'll merge it with all accumulated changes. From the dev PR to main you'll form the release notes. Actually, the first table of changes would be a release note directly; it's already designed well. Ensure the harness is ready for it and will work as it does now.”

## Severity

Substantial

## Context and constraints

- `main` is the published release branch; `dev` is the integration branch for the next release.
- Feature and maintenance PRs target `dev`; the ongoing `resume-fit` branch is based on `dev`.
- Only one `dev`-to-`main` PR represents a release batch.
- Its first changes table is the canonical release-note content.
- Keep Harness reusable CI and target checks operating on all branches and PR bases; do not add a parallel CI path.
- Harness pin automation must target `dev`, not bypass the release boundary by opening PRs to `main`.
- Current repository settings deny GITHUB_TOKEN pull-request creation; complete Task 02 (enable the Actions permission or configure HARNESS_BUMP_TOKEN) before the next automatic bump PR.

## Acceptance criteria

- A persistent `dev` branch exists from `main`.
- Target PR guidance defines feature-to-dev, resume-fit-on-dev and dev-to-main release flow.
- When repository Actions permission allows PR creation or HARNESS_BUMP_TOKEN is configured, Harness bump automation compares the actual `dev` gitlink and opens a version-specific PR against `dev`, even when an older automation branch already has the latest pin.
- Pushes and PRs targeting `dev` continue to use the existing Harness consumer CI and resume-builder checks.
- Only a merged `dev`-to-`main` PR triggers the main-only release workflow; its first changes table supplies release notes.
- Existing branch history is preserved; no rebase, reset or force-push is used.

## Subtasks

- [x] Record task and scope | Capture the release-batching request and branch constraints.
- [x] Create dev integration branch | Create dev from the current main head.
- [x] Route feature PRs through dev | Make dev the integration base and release boundary.
- [x] Keep resume-fit based on dev | Retarget the vacancy-specific PR after its lower policy PR merges.
- [x] Route Harness bumps to dev | Keep automated pin updates out of main.
- [x] Refresh Harness pin | Map bot-authored submodule update commits to this task.
- [x] Validate Harness CI on dev | Confirm branch and PR checks retain the existing reusable workflow.
- [ ] Validate release boundary | Confirm only dev-to-main publishes one release with the first changes table.
- [ ] Define vacancy branch lifecycle | Use one persistent branch per company/vacancy under the approved domain taxonomy; keep feature branches disposable.

## Follow-up requirements

- Every vacancy fit gets its own persistent branch; do not stack multiple companies or vacancies on one branch.
- Branch shape: `resume-tailoring/<company-domain>/<company-name>/<vacancy-name>`.
- Before branch creation, check the company's business and the vacancy's actual role domain, then propose the domain tag for user approval.
- Maintain a short domain catalogue with descriptions and selection guidance; add a new tag only after proposing it.
- Closing a vacancy PR must not delete its tailoring branch. Only ordinary feature branches are eligible for cleanup; never delete `main`, `dev`, `resume-fit` or any `resume-tailoring/*` branch.
- After the user submits a resume for a new cycle, close the previous vacancy PR without merging, preserve its branch, and review the current `dev` state.
- Changes intended for `dev` always go through focused feature PRs; never push directly to `dev`. Accumulate accepted feature PRs in `dev`, then update the existing `dev → main` release PR.
- Check active and archived task records before creating a task; prefer adding a subtask to this branch/release workflow task when scope matches.

## Pull-request allocation

- This task: target branch policy and Harness bump routing.
- PR #16: main-only PDF release workflow and release-note extraction.
- PR #17: dev integration and single-release-boundary guidance.
- PR #18: reusable summary policy and baseline career direction.
- PR #19: versioned Harness bump-branch detection.
- PR #20: Harness 1.2 pin update.
- PR #5: vacancy-specific resume-fit; retargeted to dev and remains open.
