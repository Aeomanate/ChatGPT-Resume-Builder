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
- The existing consumer CI checks the `.harness` gitlink against the latest numeric Harness release tag on every push and PR.
- When the pin is stale, update `.harness` on the same feature/maintenance PR being validated. Never create a standalone bump branch or PR; no bot write token is required.

## Acceptance criteria

- A persistent `dev` branch exists from `main`.
- Target PR guidance defines feature-to-dev, resume-fit-on-dev and dev-to-main release flow.
- Consumer CI compares the tested revision's `.harness` gitlink with the latest numeric `major.minor` Harness tag and fails with the expected tag/SHA when stale.
- The required pin update is committed to the same PR as its main purpose; no separate bump workflow, branch, PR or automation token exists.
- Pushes and PRs targeting `dev` continue to use the existing Harness consumer CI and resume-builder checks.
- Only a merged `dev`-to-`main` PR triggers the main-only release workflow; its first changes table supplies release notes.
- Existing branch history is preserved; no rebase, reset or force-push is used.

## Subtasks

- [x] Record task and scope | Capture the release-batching request and branch constraints.
- [x] Create dev integration branch | Create dev from the current main head.
- [x] Route feature PRs through dev | Make dev the integration base and release boundary.
- [x] Keep resume-fit based on dev | Retarget the vacancy-specific PR after its lower policy PR merges.
- [x] Route Harness bumps to dev | Keep automated pin updates out of main.
- [x] Refresh Harness pin | Keep the active consumer PR pinned to the latest immutable Harness release (1.4).
- [x] Use same-PR pin updates | Add a blocking latest-release check to consumer CI and retire standalone bump PR automation.
- [x] Validate Harness CI on dev | Confirm branch and PR checks retain the existing reusable workflow.
- [ ] Validate release boundary | Confirm only dev-to-main publishes one release with the first changes table.

## Pull-request allocation

- This task: target branch policy and same-PR Harness pin freshness enforcement.
- PR #37: historical standalone Harness 1.3 bump; merged before PR #33 and retired as a workflow pattern. PR #33 carries the 1.4 pin update alongside its resume work.
- PR #16: main-only PDF release workflow and release-note extraction.
- PR #17: dev integration and single-release-boundary guidance.
- PR #18: reusable summary policy and baseline career direction.
- PR #19: former versioned Harness bump-branch detection; superseded by the same-PR CI gate.
- PR #20: Harness 1.2 pin update.
- PR #5: vacancy-specific resume-fit; retargeted to dev and remains open.

## Validation evidence

- [x] Latest-release gate | Harness consumer CI run [50119128047](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/50119128047) passed the pin freshness check against Harness 1.4.
- [x] Same-PR correction | PR #33 updated `.harness` to 1.4 (`14637c9871b1c8b66a225bf6ea73c335c7ad9b32`) after CI identified the stale 1.3 pin.
- [x] Consumer validation | Harness CI [50119128047](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/50119128047) and resume-builder CI [50119126958](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/50119126958) passed all jobs.
