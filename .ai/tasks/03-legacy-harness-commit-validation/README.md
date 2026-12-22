# Legacy Harness commit validation

## Original request

“Add to the harness and this repo a new ci option: ignore harness for the commits. So all existing old PRs would be merges as is but with possible checks. Thus, we can make for old prs before the harness integration a warning-only mode.”

## Severity

Additive

## Context and constraints

- Harness PR #12 introduced explicit `enforce`, `warn` and `ignore` modes. Harness PR #15 adds automatic per-commit integration-date handling.
- The consumer records the first Harness integration timestamp in `.github/harness/ci.json`: `2026-12-16T13:50:53Z`.
- Commits authored strictly before that timestamp are still checked; commit-subject violations warn by default. Commits at or after the timestamp remain blocking.
- Set `commit_validation.pre_integration_mode` to `enforce` to make pre-integration violations blocking. The caller uses `auto`; no PR-number cutoff is used.
- Warning-only behavior relaxes only commit-subject enforcement. Harness baseline checks, repetition checks, work-context evidence and resume-builder checks remain blocking.
- The caller continues using the reusable workflow from `@main`; do not point it at a feature branch.
- PR #5 was closed without merging when the user submitted an updated resume; its `resume-fit` branch is retained. PR #9 is merged.

## Acceptance criteria

- The consumer config contains the exact UTC integration timestamp and defaults pre-integration handling to `warn`.
- The reusable workflow caller selects `auto`.
- Every commit authored before integration receives the full subject and duplicate checks; violations warn by default.
- Every commit authored at or after integration remains blocking.
- Changing `pre_integration_mode` to `enforce` makes legacy violations blocking without weakening any other CI gate.
- Warning output and the selected policy are preserved in CI evidence.

## Subtasks

- [x] Configure legacy PR mode | Set warning-only mode for PRs up to #9 and strict mode for later PRs.
- [x] Validate consumer warning mode | PR #9 run 49841487143 used `warn` and passed the remaining CI gates.
- [x] Remove legacy cutoff | Restore strict enforcement after PR #5 closed without merging.
- [x] Record closed vacancy PR | Preserve the `resume-fit` branch while closing its obsolete PR without merge.
- [x] Configure integration-date policy | Record the exact UTC integration timestamp and default warning mode.
- [x] Validate integration-date behavior | Test warning mode, the enforce override and the exact timestamp boundary.
- [x] Aggregate legacy diagnostics | Report every warning-only commit-subject violation in the selected range.

## Pull-request allocation

- PR #9: original consumer caller configuration and migration record; merged.
- PR #5: vacancy-specific resume-fit; closed without merging, branch retained.
- Current change: consumer integration timestamp, automatic commit policy and migration record; targets `dev`.
- Harness dependency: PR #15 adds the timestamp-aware checker and automatic main-only version publication.

## Validation evidence

- [x] Historical warning-only behavior | Harness consumer CI run [49841487143](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/49841487143) used `commit-check-mode: warn`, emitted a GitHub warning and passed the remaining CI gates.
- [x] Timestamp behavior | Harness PR #15 CI run [50050865077](https://github.com/Aeomanate/Harness-for-free-ChatGPT/actions/runs/50050865077) passed the complete Harness suite, including pre-integration warning, enforce override and boundary regression tests.
- [x] Consumer integration validation | PR #33 Harness run [50119340972](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/50119340972) selected `auto`, loaded the integration timestamp and passed commit-subject validation on the tested PR revision.

## Follow-up backlog

- [ ] Support stacked PR base merge refs | Harness consumer CI should validate PRs targeting an open lower PR branch without assuming the synthetic merge ref's first parent equals the lower branch head. Evidence: PR #5 run 49844921309.