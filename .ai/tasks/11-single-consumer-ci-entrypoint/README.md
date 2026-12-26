# Single consumer CI entry point

## Original request

“Single workflow should be for the CIs. Agents may have as many as need workflows. Don't mix them. Each workflow consist of rules and workflow itself. Ensure you revert your "smart" changes properly. Ensure the agent workflow calls only one CI workflow.”

## Severity

Substantial

## Context and constraints

- The single-workflow requirement applies to GitHub Actions CI, not agent workflow documents.
- Keep resume generation and pull-request/release review as separate agent workflows. Each owns its own rules and procedure.
- The consumer has one CI entrypoint: `.github/workflows/ci.yml`.
- That caller invokes Harness reusable CI exactly once for fast and full validation.
- Target Linux tests, DOCX/PDF generation and artifact output run through the Harness full adapter and artifact handoff.
- The Windows-specific build is a job in the same `ci.yml`; a lightweight Ubuntu classifier gates non-draft PRs by changed paths and fails closed.
- Do not create a second consumer CI workflow or manually dispatch Actions.
- Skip the caller's pin-freshness check on branch pushes already covered by an open PR; the PR event owns validation for that revision.
- Keep `publish-general-resume.yml` separate because it is a release publisher, not CI.

## Acceptance criteria

- `.ai/workflows/resume-generation.md` and `.ai/workflows/pull-request-review.md` remain separate and are both indexed.
- Each agent workflow contains its own rules and procedure; neither absorbs the other's domain.
- `.github/workflows/ci.yml` is the only consumer CI workflow.
- `ci.yml` calls the Harness reusable workflow exactly once. Pin the exact merged Harness PR #51 commit `2bf0dd10a4b6ba3a89e36478e7b7398e514068b9`, which contains the required container inputs. Do not switch to `@main` until that workflow contract is promoted there and validated.
- Fast target checks run through Harness on branch pushes and draft PRs.
- Full Linux tests/build/PDF conversion run through the Harness full adapter on non-draft PRs.
- Harness uploads DOCX/PDF artifacts after full target checks.
- The Windows build runs for non-draft PRs that touch `AeoCurResumeBuilder/**` or `.github/workflows/ci.yml`; unrelated changes skip only the Windows runner.
- `.github/workflows/resume-builder.yml` is removed only after its checks have moved.
- Agent instructions identify `.github/workflows/ci.yml` as the sole CI entrypoint and never ask to dispatch workflows manually.
- The main-only publishing workflow remains separate.

## Subtasks

- [x] Restore separate agent workflow documents | Restore resume generation and PR review documents.
- [x] Restore workflow navigation | Keep both documents indexed and update entrypoint links.
- [x] Route full Linux checks through Harness | Populate the target full adapter.
- [x] Preserve DOCX/PDF artifacts | Pass output paths to Harness artifact handoff.
- [x] Move Windows validation into the CI caller | Add a gated job to `ci.yml`.
- [x] Remove duplicate CI workflow | Delete `resume-builder.yml` after migration.
- [x] Update agent CI instructions | Point to the single `ci.yml` entrypoint.
- [x] Update CI documentation | Point the README at the sole caller and remove duplicated CI policy from resume-generation.
- [x] Build isolated runtime image | Include LibreOffice, fontconfig and bundled Nunito Sans.
- [x] Publish immutable runtime image | Publish the GHCR image and record its digest.
- [x] Enable public image pulls | GHCR package visibility confirmed public by the user; anonymous pull is verified by the isolated CI run.
- [x] Smoke test isolated image | Run DOCX/PDF conversion and verify embedded Nunito Sans under non-root read-only settings.
- [x] Verify isolated full CI | PR #51 candidate passed with anonymous image pull, network-disabled execution, PDF rendering, embedded fonts and DOCX/PDF artifacts.
- [x] Verify CI behavior | Validate fast/full routing and artifact outputs on a real runner.
- [x] Avoid duplicate pin checks | Skip caller pin freshness when an open PR owns branch validation.

### Follow-up — path-aware Windows build gating

**Continuation authorization:** The user said “Continue” after the handoff recommended path-aware Windows build gating as the next task. This authorizes implementing that recommendation; it is not a new quoted product requirement.

**Observed problem:** The current `windows-build` job runs for every non-draft pull request, including changes limited to task records, documentation or CI-independent metadata.

**Scope:** Keep the single CI entrypoint and existing Harness fast/full validation unchanged. Add a lightweight Ubuntu path-classification job that decides whether the Windows runner is needed.

**Constraints:**
- Do not add a second CI workflow or manually dispatch Actions.
- Do not use workflow-level path filters; they would skip the Harness checks for documentation-only PRs.
- Use the GitHub Connector API to enumerate all changed PR files, including pagination and rename source paths.
- Fail closed: if the file list cannot be read or classified, do not silently skip the Windows build.
- Run Windows validation for every change under `AeoCurResumeBuilder/` and for changes to `.github/workflows/ci.yml`; the latter exercises the gate itself.
- Leave push behavior, Harness reusable CI, Linux target checks, publishing and branch cleanup unchanged.

#### Acceptance criteria

- Non-draft PRs always retain the existing Harness validation, regardless of changed paths.
- A small Ubuntu job classifies changed PR paths without allocating a Windows runner.
- The Windows build runs when any changed path is under `AeoCurResumeBuilder/` or is `.github/workflows/ci.yml`.
- Task-only, documentation-only and unrelated repository changes skip only the Windows job.
- Renames are classified using both current and previous paths.
- API errors, missing PR context or malformed file data fail closed and produce an actionable log.
- A file list at GitHub's 3,000-file API cap fails closed because the result may be truncated.
- Unit tests cover build-input paths, workflow changes, unrelated docs, renames, empty lists and malformed inputs.
- The Windows job skips only when classification succeeds and the output is explicitly `false`; missing or unexpected outputs run Windows as a fail-closed fallback.
- Exact-head ready-for-review CI proves both a skip case and a required-build case, without weakening other CI gates.

#### Ordered subtasks

- [x] Record path-aware Windows gating plan | Capture scope, dependencies and acceptance criteria before implementation.
- [x] Implement reusable Windows path classifier | Classify changed paths and fail closed on invalid input.
- [x] Add classifier regression tests | Cover build paths, workflow paths, docs, renames and malformed inputs.
- [x] Gate the Windows runner | Add the Ubuntu classifier dependency to the existing CI entrypoint.
- [x] Validate both routing outcomes | Prove Windows skip and run cases while Harness checks remain enabled.
- [x] Record PR file-list limit handling | Capture the GitHub API truncation limit and safe fallback.
- [x] Review CI resource impact | Confirm unrelated PRs avoid Windows runner allocation and record any further workflow improvements.
- [x] Record missing-output fail-closed rule | Require an explicit false output before skipping Windows validation.
- [x] Fail closed on missing classifier output | Run Windows unless the classifier explicitly returns false.
- [x] Record implementation PR allocation | Link PR #52 and its exact branch/head.


#### Implementation result

- Added `.github/scripts/windows-build-scope.js` and nine Node built-in regression tests.
- The classifier examines every changed PR path and both sides of renames. It requires Windows validation for `AeoCurResumeBuilder/**` and `.github/workflows/ci.yml`.
- The Ubuntu gate fetches all changed PR files through the paginated GitHub API and runs the regression tests.
- The classifier rejects responses containing 3,000 or more entries because GitHub's endpoint may have truncated the list; the fail-closed Windows fallback still runs.
- If classification fails, the gate fails and the Windows job runs as a fail-closed fallback; the overall workflow remains failed until the classifier issue is fixed.
- The Windows job now skips only for an explicit `false` output; a successful classifier with a missing/unexpected output also runs the build. A regression test guards this condition.
- The implementation commit's task label was appended after review exposed the missing-output edge case; the exact label now maps that existing commit without rewriting history.
- Local test result: 9 passed, 0 failed. Ready-for-review routing and full target validation passed; see the exact-head run below.


#### Exact-head ready-for-review validation

- Ready-for-review CI [run 51566474065](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51566474065) passed all jobs.
- Follow-up exact-head CI [run 51566756652](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51566756652) also passed all jobs after the validation result was recorded.
- The path classifier enumerated all four PR files and returned `required=true` because `.github/workflows/ci.yml` changed.
- All nine classifier tests passed, including the task/documentation-only false result, the explicit-false job condition and the 3,000-file fail-closed case.
- Windows build and generated DOCX ZIP integrity inspection passed.
- Harness workflow validation, baseline checks, full repetition inventory and isolated target checks passed; artifact preservation completed.
- A separate live documentation-only PR was not created merely to observe a skipped Windows runner. The skip branch is covered by the exact-head Node test suite and the job consumes that classifier output directly.
- Final exact-head CI [run 51567434455](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51567434455) passed all jobs after the missing-output fallback correction; the classifier selected Windows validation and both the Windows build and DOCX package inspection passed.
- Expected resource effect: non-draft PRs without resume-generator or CI-entrypoint changes no longer allocate `windows-latest`; the Ubuntu classifier remains inexpensive and preserves all Harness gates.

#### PR allocation

- [PR #52](https://github.com/Aeomanate/ChatGPT-Resume-Builder/pull/52) targets `dev`; implementation is recorded in the exact PR head.

## Runtime image evidence

- Validated immutable image: `ghcr.io/aeomanate/chatgpt-resume-builder-ci@sha256:bb9c30878f56c09b8a66547de2d3affead3a6d7f4b514470eb801ae3b2655c08`.
- Final build/publish/sandbox smoke-test run: [50782516118](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/50782516118) passed. It generated DOCX, converted PDF under a non-root read-only/network-off container, and `pdffonts` confirmed embedded Nunito Sans.
- Superseded baseline image: `ghcr.io/aeomanate/chatgpt-resume-builder-ci@sha256:5e465b9cb7a919884ee5a55c4f216c84b3146f781094fa722aceeb75637ae1fa`.
- Build/publish run: [50779622595](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/50779622595) passed.
- Full consumer run with DOCX/PDF artifact handoff: [50779633570](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/50779633570) passed and uploaded `target-build-6f2d86c86240fad8bf4167a94b3931ed6d720161`.
- Baseline image digest `sha256:5e465b9cb7a919884ee5a55c4f216c84b3146f781094fa722aceeb75637ae1fa` predates the hardened smoke test and is superseded; do not use it.
- Hardened build [run 50780917287](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/50780917287) published digest `sha256:03ff670c1d020d149630795356d2cc79fd58c1f3b78980a7f201d1a5acd24fa0`, but the smoke test failed because LibreOffice could not create its default profile with a read-only root. Do not use this digest.
- Follow-up build [run 50781379125](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/50781379125) used an explicit writable profile but failed when pulling the just-published tag (`manifest unknown`). Do not use its digest `sha256:1c2e66d8be14858c2f21961aaaecf7708fe16f342623152d73eddde5bbb3d268`.
- Follow-up [run 50781724828](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/50781724828) passed the isolated smoke test and pushed the image, but digest extraction failed because Docker prefixes the digest line with the image tag. The push returned `sha256:84c56cd7dc3490b874dc7539fed45342274fcd20bb0e94d7df3b285bddbc3399`; the workflow did not report it, so it is not the accepted release reference.
- Fixes: use `/tmp/libreoffice-profile` on writable tmpfs, build locally and smoke-test before pushing, then parse the third field of Docker's `tag: digest: sha256:...` output. This removes the registry pull race and prevents publishing an unverified image.
- Residual reproducibility risk: the Dockerfile uses the mutable `ubuntu:24.04` base tag and resolves apt packages at build time; the consumer pins the resulting image digest. Pinning the base manifest and apt versions would improve rebuild reproducibility but adds update/maintenance work.
- GHCR package visibility was confirmed public by the user on 2026-12-21. Anonymous pull was verified in full CI run [50786082847](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/50786082847).
- Isolated full-CI acceptance: [run 50786082847](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/50786082847) used Harness PR #51 commit `2a500a886faa2260ad9b09b019b76157f4943bad` and the pinned image digest above. Docker pulled the image anonymously; target execution used `--network none`, `--cap-drop ALL`, `--security-opt no-new-privileges`, `--read-only`, a workspace-only bind mount and writable `/tmp` tmpfs. Container probes confirmed GitHub tokens, runtime tokens, command files and private Harness evidence were unavailable.
- The full resume-builder adapter completed 4 checks with 0 skipped and 0 failed. PDF conversion passed the embedded Nunito Sans check. Windows build and Harness baseline validation also passed.
- Artifacts: [DOCX/PDF build](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/50786082847) (`target-build-61e13d36e913b6f3ca20b1e4c0a36f36151c5501`); Harness evidence (`harness-evidence-61e13d36e913b6f3ca20b1e4c0a36f36151c5501`). The downloaded DOCX ZIP passed integrity checks; the two-page PDF embeds Nunito Sans Bold, Regular and Italic.

## Pull-request allocation

- PR #38: restore the consumer agent workflow split and establish the single CI entrypoint, stacked on PR #33.


### Follow-up — Linux-only CI

**User decision:** The user explicitly corrected the previous Windows-build requirement: resume generation and CI must use Linux only. The Windows build and its classifier are no longer part of the requested workflow.

**Scope:** Remove Windows runner allocation and its path-classification machinery. Keep the single Harness CI entrypoint, Linux fast/full checks, DOCX/PDF generation, artifact handoff and main-only publishing.

**Acceptance criteria:**
- No Windows runner, Windows build script invocation or Windows path classifier remains in consumer CI.
- The one consumer CI entrypoint continues to call Harness reusable CI exactly once.
- Linux fast checks remain on pushes and draft PRs; full Linux generation and PDF artifact upload remain on non-draft PRs.
- Repository documentation and PR-review instructions describe Linux-only CI.
- Regression tests prove the workflow has no Windows job and retains its Linux Harness invocation.
- No manual workflow dispatch is introduced.

**Ordered subtasks:**
- [x] Remove Windows build | Delete the Windows runner and classifier from the sole CI entrypoint.
- [x] Align CI documentation | Remove Windows-build claims from repository guidance.
- [x] Verify Linux-only workflow | Test workflow structure and run exact-head Linux full CI with PDF artifact handoff.


#### Validation evidence

- PR #72 exact-head full CI [run 51802812738](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51802812738) passed all three jobs.
- Linux Harness validation completed the full repetition inventory, isolated target checks and target artifact preservation; no Windows job exists in the updated workflow.
- Artifact `target-build-ed81fa5f764565017d53d6843ca552a774311678` contains the generated DOCX/PDF outputs.

## Follow-up — automatic stable Harness refresh (2026-12-26)

**Original user request:** “Ensure you've updated to the latest harness.”

**Observed state:** Harness stable 1.15.0 is published and the mutable `stable` channel points to it. The consumer's `ci.yml` still calls a fixed Harness SHA, lacks the scheduled refresh and automated dispatch triggers, and has no caller permissions for the pin updater. Its local numeric-tag pin job predates the generated stable-channel pin PR contract.

### Scope and constraints

- Keep `.github/workflows/ci.yml` as the sole consumer CI entrypoint and retain Linux-only target validation and artifact handoff.
- Perform the one-time migration of the consumer-ci caller to `@stable`; do not use `@main`, a numbered tag or a fixed SHA.
- Grant the reusable caller `contents: write`, `pull-requests: write`, `checks: write`, `issues: write` and `actions: write`.
- Include `push` coverage for `dev`, `pull_request` with `synchronize`, a daily `schedule` and `workflow_dispatch`. The dispatch trigger exists for Harness automation of generated pin PR validation; agents must not manually dispatch Actions.
- Set `pin-update-base: dev`. Scheduled runs and `dev` pushes maintain the generated pin PR and scan older PRs; the pin updater is deferred during ordinary PR validation so the one-time migration can land before the base branch satisfies its own updater contract.
- Remove the target's legacy numeric-tag pin job; the stable reusable workflow owns stable pin maintenance and Harness freshness. Keep target-specific regression tests and the Linux adapter.
- The generated pin PR is draft-only and changes only the gitlink and reusable-workflow refs. The owner reviews and merges it; CI never merges it.
- Once the pin PR reaches `dev`, older open PRs must receive Harness freshness failures when their merge base lacks changed Harness-owned paths. Update those branches from current `dev`, reread changed shared instructions/scripts and rerun validation before continuing.
- Harness freshness is path-scoped. Unrelated application changes on `dev` must not stale a PR.
- Do not merge PRs or change PRs from draft to ready without explicit user direction.

### Acceptance criteria

- The only consumer CI workflow calls Harness `consumer-ci.yml@stable`.
- The caller meets all required trigger and permission checks; generated pin updates target `dev`.
- The obsolete local numeric pin gate is removed without weakening Harness baseline, commit, repetition, target or artifact checks.
- The merge-deleter caller uses `@stable` when its existing PR is refreshed.
- Scheduled and `dev`-push runs create/update the generated draft pin PR and scan stale open PRs; the generated branch receives its own automated validation dispatch.
- Older PRs are returned to draft and fail `Harness freshness` when shared Harness-owned paths change; unrelated application-only changes remain non-blocking.
- The exact-head consumer CI validates the migration and generated pin PR path. No manual Actions dispatch or automated merge occurs.

### Ordered subtasks

- [x] Record stable Harness refresh migration | Capture the new stable-channel contract and bootstrap constraints.
- [ ] Migrate sole consumer CI caller to stable | Add the required triggers, permissions and dev pin-update base.
- [ ] Remove obsolete local pin gate | Delegate stable pin updates and freshness to reusable Harness CI.
- [ ] Align consumer pin policy | Replace the historical same-PR rule with the generated stable pin PR policy.
- [ ] Add stable refresh regression assertions | Guard the stable caller contract, required triggers, permissions and scan-only routing.
- [ ] Validate automatic refresh and stale-PR flow | Verify scheduled/dev refresh, generated PR validation and path-scoped freshness.
- [ ] Refresh older consumer PRs | Update affected branches from dev, reread changed shared rules/scripts and rerun validation.
