# Harness consumer integration

## Original request

Integrate the Harness into this repository so pull-request reviews can use its reusable procedures and scripts wherever applicable.

## Severity

Substantial

## Context and constraints

- Consume Aeomanate/Harness-for-free-ChatGPT as a Git submodule at .harness/; never copy Harness files into the target.
- Keep resume-domain requirements and target-specific checks in this repository.
- Preserve the existing Ubuntu/PDF and Windows build coverage.
- Keep the active resume-fit branch at the top of the PR stack; this integration PR is a lower, reusable repository change.
- Do not rewrite existing commit history to retrofit new Harness commit conventions.
- Harness releases do not trigger consumer repositories; each consumer owns its scheduled version check and bump PR.

## Acceptance criteria

- The Harness is pinned as a direct .harness gitlink at the current published release and the canonical integration contract is followed.
- Target instruction ownership and reading order are explicit without copying Harness standards or workflows.
- CI calls the reusable Harness consumer workflow, runs target adapter checks and preserves exact-revision work-context/review evidence.
- Reviewers can run Harness link, English, PR-body, commit-range, repetition and adapter checks against this repository.
- Existing resume-builder Ubuntu/PDF and Windows build checks remain active.
- Consumer-owned CI checks for new numeric Harness release tags daily and after pushes to main.
- A new release updates one stable automation branch and creates or updates one consumer PR containing only the .harness gitlink change; it never commits the bump directly to main.
- The bump workflow uses HARNESS_BUMP_TOKEN when configured and falls back to GITHUB_TOKEN otherwise. Without the optional secret, GitHub may require approval before CI runs on the generated PR.

## Subtasks

- [x] Install Harness submodule | Pin the canonical Harness repository as a gitlink.
- [x] Organize target instructions | Separate resume policy, generation workflow and PR review workflow.
- [x] Wire reusable Harness CI | Add the caller and target-owned adapter overlay.
- [x] Expose review utilities | Document exact commands for reusable PR review checks.
- [x] Preserve build coverage | Keep Ubuntu PDF and Windows build validation.
- [x] Automate release bumps | Schedule consumer-owned CI to create or update a single gitlink-bump PR.
- [x] Validate integration | Verify links, task metadata, CI definitions and stack topology.

## Pull-request allocation

- PR: Harness consumer integration (lower stack; targets main).
