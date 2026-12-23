# Branch inventory — 2026-12-17

Source: GitHub branch refs, open PR list and per-branch comparison against `dev`, inspected on 2026-12-17.

## Desired permanent state

- `main`
- `dev`
- `resume-fit` (legacy vacancy branch; preserve)
- Every `resume-tailoring/*` branch (persistent per-company/per-vacancy history)

No `resume-tailoring/*` branch exists yet. The current branch `resume-fit` is the only persistent vacancy branch.

## Active PR branches

| Branch | PR | Base | Disposition |
|---|---:|---|---|
| `general-resume-fidelity-v2` | #33 | `dev` | Keep while PR #33 is open |
| `workflow/single-entrypoint` | #38 | `general-resume-fidelity-v2` | Keep while stacked PR #38 is open |

These are temporary feature branches, not permanent exceptions. After merge/closure, they should be deleted unless the branch becomes a protected resume-tailoring branch.

## Behind-only candidates

Compared with `dev`, these branches have no commits ahead and no unique file changes in the comparison. They are candidates for deletion after confirming no open PR or external dependency:

| Branch | Ahead | Behind |
|---|---:|---:|
| `automation/bump-harness-1-2` | 0 | 39 |
| `automation/bump-harness-1-3` | 0 | 25 |
| `baseline-enrichment` | 0 | 103 |
| `dev-release-policy` | 0 | 56 |
| `general-resume-final` | 0 | 1 |
| `general-resume-publishing` | 0 | 63 |
| `harness/consumer-integration-20261216` | 0 | 71 |
| `harness/integration-date-policy` | 0 | 27 |
| `harness-bump-fix` | 0 | 41 |
| `pr-stack-policy` | 0 | 90 |
| `release-task-records` | 0 | 36 |
| `resume-artifact-quality-review` | 0 | 34 |
| `resume-summary-guidance` | 0 | 66 |
| `strict-commit-validation` | 0 | 31 |
| `summary-policy-dev` | 0 | 48 |

## Branches with unique commits requiring review

These 22 branches are ahead of `dev`. Do not delete them until their unique changes are confirmed as superseded or transferred.

| Branch | Ahead / behind | Unique paths or concern |
|---|---:|---|
| `automation/bump-harness` | 1 / 70 | `.harness` points to Harness 1.3; stale relative to PR #33's 1.4 pin |
| `automation/bump-harness-1-4` | 1 / 0 | `.harness` points to the same 1.4 commit as PR #33; likely redundant |
| `backlog/branch-cleanup` | 2 / 33 | Task 07 record; restored in PR #38 |
| `backlog/vacancy-branch-lifecycle` | 2 / 33 | Task 06 record; restored in PR #38 |
| `branch-cleanup-backlog` | 2 / 35 | Task 07 record variant; compare before deletion |
| `branch-cleanup-policy-v2` | 1 / 33 | Task 07 record variant; compare before deletion |
| `branch-cleanup-policy-v3` | 1 / 33 | Task 07 record variant; its protection subtask is represented in PR #38 |
| `general-resume-fidelity` | 3 / 33 | Resume standard, Task 08 and `content.json`; content differs from PR #33 |
| `general-resume-marketing-clean` | 15 / 33 | Task 09 and `content.json`; compare unique resume claims |
| `general-resume-marketing-final` | 5 / 33 | Task 09 and `content.json`; compare unique resume claims |
| `general-resume-marketing-fix` | 1 / 33 | Task 09 and `content.json`; compare unique resume claims |
| `general-resume-marketing-review` | 2 / 33 | Task 09 and `content.json`; compare unique resume claims |
| `general-resume-releases` | 1 / 65 | Main resume publishing workflow |
| `general-resume-releases-clean` | 5 / 65 | Task 05 and main resume publishing workflow |
| `general-resume-source-fidelity` | 3 / 33 | Resume standard, Task 08 and `content.json`; content differs from PR #33 |
| `layout-spacing` | 8 / 115 | README, `formatting.json` and generator tests; preserve pending technical review |
| `release-batching` | 5 / 65 | Tasks 03/06, PR review workflow and obsolete Harness bump workflow |
| `resume-summary-contract` | 3 / 65 | Resume standard, Task 04 and resume-generation workflow |
| `resume-summary-policy` | 9 / 65 | Resume standard, Task 04 and resume-generation workflow |
| `resume-summary-policy-clean` | 11 / 65 | Resume standard, Task 04, resume-generation workflow and `content.json` |
| `vacancy-branch-lifecycle` | 1 / 33 | Task 06 record; requirements restored in PR #38 |
| `vacancy-branch-lifecycle-backlog` | 1 / 33 | Task 06 record; requirements restored in PR #38 |

## Repository protection and cleanup settings

- Repository default branch: `main`.
- Active ruleset: `MainProtect`, scoped only to the default branch; it blocks deletion and non-fast-forward updates and requires PRs.
- No ruleset currently protects `dev`, `resume-fit` or future `resume-tailoring/*` branches.
- Repository setting `delete_branch_on_merge` is currently `false`.
- PR auto-merge remains disabled.
- The available GitHub Connector supports branch/ruleset reads but exposes no branch-deletion, ruleset-write or repository-settings-write action. No branch was deleted and no protection/auto-delete setting was changed.

## Next actions

1. Review the 22 unique-work branches, starting with `layout-spacing` and the resume-content/policy branches.
2. Confirm the backlog branches contain no requirements beyond the records restored in PR #38.
3. Delete the 15 behind-only candidates and confirmed-superseded unique branches after owner authorization and tool access.
4. Protect `main`, `dev`, `resume-fit` and `resume-tailoring/*` against deletion/force-push.
5. Enable automatic head-branch deletion only after persistent-branch protection is in place.
6. Recheck the final inventory; only permanent branches and active PR branches should remain.
