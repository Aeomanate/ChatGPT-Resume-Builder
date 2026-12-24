# Branch cleanup results — 2026-12-24

## Execution

- Cleanup PR: [#46](https://github.com/Aeomanate/ChatGPT-Resume-Builder/pull/46)
- Merge commit: `6b9c3e6b7c683dd5955634a402b16df2fa1566bc`
- Workflow: [run 51532945159](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51532945159)
- Result: success; 19 deleted; 0 already absent; no safety failures.
- The cleanup PR head branch was separately removed by `delete_branch_on_merge=true`.
- Repository branch count after cleanup: 24.

## Deleted — 15 already integrated into dev

- `automation/bump-harness-1-2`
- `automation/bump-harness-1-3`
- `baseline-enrichment`
- `dev-release-policy`
- `general-resume-final`
- `general-resume-publishing`
- `harness/consumer-integration-20261216`
- `harness/integration-date-policy`
- `harness-bump-fix`
- `pr-stack-policy`
- `release-task-records`
- `resume-artifact-quality-review`
- `resume-summary-guidance`
- `summary-policy-dev`
- `strict-commit-validation`

## Deleted — 4 superseded Harness pin branches

- `automation/bump-harness`
- `automation/bump-harness-1-4`
- `automation/bump-harness-1-9-4-dev`
- `automation/bump-harness-1-10-0`

Each had exactly one commit ahead of dev, only changed `.harness`, and pointed to a Harness commit that was an ancestor of the current stable consumer pin. The cleanup workflow verified those conditions before deletion.

## Retained — 20 branches with unique unmerged work

- `backlog/branch-cleanup`
- `backlog/vacancy-branch-lifecycle`
- `branch-cleanup-backlog`
- `branch-cleanup-policy-v2`
- `branch-cleanup-policy-v3`
- `general-resume-fidelity`
- `general-resume-marketing-clean`
- `general-resume-marketing-final`
- `general-resume-marketing-fix`
- `general-resume-marketing-review`
- `general-resume-releases`
- `general-resume-releases-clean`
- `general-resume-source-fidelity`
- `layout-spacing`
- `release-batching`
- `resume-summary-contract`
- `resume-summary-policy`
- `resume-summary-policy-clean`
- `vacancy-branch-lifecycle`
- `vacancy-branch-lifecycle-backlog`

These branches have closed unmerged PRs or unique task/content/workflow changes. They remain until their contents are reviewed and either recovered or explicitly retired.

## Retained — permanent and active refs

- `main`
- `dev`
- `resume-fit`
- `resume/globallogic-python-ai-irc310427`

The cleanup workflow also protects `resume-tailoring/*` and `resume/*` patterns, even though no `resume-tailoring/*` branch existed in this snapshot.

## Outstanding settings issue

- `delete_branch_on_merge=true` is enabled globally.
- Ruleset `MainProtect` covers only the default branch and `dev`; it does not cover `resume-fit` or `resume-tailoring/*`.
- Add a separate deletion-protection ruleset for persistent resume branches before relying on automatic deletion for those refs.
