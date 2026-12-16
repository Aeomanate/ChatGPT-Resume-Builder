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

## Acceptance criteria

- The Harness is pinned as a direct .harness gitlink and the canonical integration contract is followed.
- Target instruction ownership and reading order are explicit without copying Harness standards or workflows.
- CI calls the reusable Harness consumer workflow, runs target adapter checks and preserves exact-revision work-context/review evidence.
- Reviewers can run Harness link, English, PR-body, commit-range, repetition and adapter checks against this repository.
- Existing resume-builder Ubuntu/PDF and Windows checks remain active.

## Subtasks

- [ ] Install Harness submodule | Pin the canonical Harness repository as a gitlink.
- [ ] Organize target instructions | Separate resume policy, generation workflow and PR review workflow.
- [ ] Wire reusable Harness CI | Add the caller and target-owned adapter overlay.
- [ ] Expose review utilities | Document exact commands for reusable PR review checks.
- [x] Preserve build coverage | Keep Ubuntu PDF and Windows build validation.
- [ ] Validate integration | Verify links, task metadata, CI definitions and stack topology.

## Pull-request allocation

- PR: Harness consumer integration (lower stack; targets main).
