# Development release batching

## Original task

“Let's have a dev branch: here we'll have all current changes for the main. The resume-fit would be based on the dev too. As soon as the dev is ready to merge, we'll merge it with all accumulated changes. From the dev PR to main you'll form the release notes. Actually, the first table of changes would be a release note directly; it's already designed well. Ensure the harness is ready for it and will work as it does now.”

## Severity

Substantial

## Context and constraints

- `main` is the published release branch; `dev` is the integration branch for the next release.
- Feature and maintenance PRs target `dev`. Preserve the existing `resume-fit` branch on `dev`; future vacancy fits use the `resume-tailoring/` tree.
- Only one `dev`-to-`main` PR represents a release batch.
- Its first changes table is the canonical release-note content.
- Keep Harness reusable CI and target checks operating on all branches and PR bases; do not add a parallel CI path.
- The existing consumer CI checks the `.harness` gitlink against the latest numeric stable Harness release tag on every push and PR; supported tags have two or three numeric components (for example, `1.10.0`).
- When the pin is stale, update `.harness` on the same feature/maintenance PR being validated. Do not create submodule-only bump PRs. A dedicated automation maintenance PR is allowed only when the freshness gate itself needs correction and the repository owner has enabled/approved Actions PR creation; it must include both the gate correction and the pin update.

## Acceptance criteria

- A persistent `dev` branch exists from `main`.
- Target PR guidance preserves `resume-fit`, defines the `resume-tailoring/` tree for future fits, and keeps the dev-to-main release boundary.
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
- [x] Validate latest stable pin | Confirm consumer CI accepts the exact `1.10.0` tag commit after Actions approval.
- [x] Validate Harness CI on dev | Confirm branch and PR checks retain the existing reusable workflow.
- [ ] Validate release boundary | Confirm only dev-to-main publishes one release with the first changes table.
- [x] Define vacancy branch lifecycle | Use one persistent tree branch per company/vacancy and preserve its history.

## Follow-up requirements

- Every vacancy fit gets its own persistent branch; do not stack multiple companies or vacancies on one branch.
- Branch shape: `resume-tailoring/<company-domain>/<company-name>/<vacancy-name>`.
- Before branch creation, follow the [domain catalogue's selection and approval process](../../resume-tailoring/domains.md#selection-and-approval); propose any new tag for user approval before adding it.
- Closing a vacancy PR must not delete its tailoring branch. Only ordinary feature branches are eligible for cleanup; never delete `main`, `dev`, `resume-fit` or any `resume-tailoring/*` branch.
- After the user submits a resume for a new cycle, close the previous vacancy PR without merging, preserve its branch, and review the current `dev` state.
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
