# Retained branch review — 2026-12-24

## Snapshot

- Repository: `Aeomanate/ChatGPT-Resume-Builder`
- Snapshot taken after PR #57 merged and published `general-resume-5`, before PR #58 main-to-dev synchronization.
- `main`: `d997f7f627e1edd383e72a01960805d3b27bd8fa`
- `dev`: `01c6d26a68923537ff1c4a5aefeab2c484f017fd`
- Branch refs: 25
- Open PRs: 0 at the branch inventory snapshot; PR #58 was created immediately afterwards for the required main-to-dev synchronization.
- `main` was one commit ahead of `dev`; PR #58 owns that merge-only synchronization.
- 20 retained nonpersistent branches were compared against current `dev`. All 20 have at least one commit not reachable from `dev`; none qualifies for the existing integrated-branch cleanup workflow.

## Branch-by-branch classification

| Branch | Exact head | Ahead of dev | PR / evidence | Classification |
|---|---|---:|---|---|
| `backlog/branch-cleanup` | `fcd35c04fab52e825579363eee40d72f1d38faf2` | 1 | Task 07 record only | Preserve task history |
| `backlog/vacancy-branch-lifecycle` | `cb612787325b5b0fd340a1135a6d1a070be14e37` | 1 | Task 06 record only | Preserve task history |
| `branch-cleanup-backlog` | `11901117cef4d8df2193f50db807ffbf3359bb82` | 2 | PR #23 closed unmerged; Task 07 record | Preserve task history |
| `branch-cleanup-policy-v2` | `57845c2cf52e320c7bc47636fe40eba4073cf868` | 1 | PR #34 closed unmerged; Task 07 record | Preserve task history |
| `branch-cleanup-policy-v3` | `5cd430b682ff499034441f953e50b4696fbe9cd3` | 1 | PR #35 closed unmerged; Task 07 record | Preserve task history |
| `general-resume-fidelity` | `65643af1f15cb63cab9453421e59f1b69d9cb1ed` | 3 | PR #30 closed unmerged; resume content + standards/task changes | Preserve resume content |
| `general-resume-marketing-clean` | `148f290d334b5b3f2cae40abaf9b90d06ec95119` | 15 | PR #28 closed unmerged; resume content + task record | Preserve resume content |
| `general-resume-marketing-final` | `f02c5f3d72f490100d93d294f5d8c484224d1d2a` | 5 | PR #27 closed unmerged; resume content + task record | Preserve resume content |
| `general-resume-marketing-fix` | `8b12cb672d9dd43584e491fede8458b0caf5943f` | 1 | PR #26 closed unmerged; resume content + task record | Preserve resume content |
| `general-resume-marketing-review` | `362c419eb496922e6513c30b30895c5dfb4618db` | 2 | PR #25 closed unmerged; resume content + task record | Preserve resume content |
| `general-resume-releases` | `e1dce9f0c8197a0c1d95925144855c4c054c7bb1` | 1 | PR #13 closed unmerged; earlier publisher workflow | Manual review; workflow superseded but commit not integrated |
| `general-resume-releases-clean` | `1450e8595669b932ba3077d3d3cbb96849e41a7f` | 5 | PR #15 closed unmerged; publisher workflow matches current dev, Task 05 exists on dev but lacks PR #15 allocation and exact five-commit mapping | Preserve missing Task 05 history |
| `general-resume-source-fidelity` | `7641514db47edbdc2e2efc3fc09c4b5d908019ad` | 3 | Resume content blob matches `general-resume-fidelity`; task/standard commits differ | Preserve pending exact comparison |
| `layout-spacing` | `aa63df9fb673ba39fde3e115669780da8253824e` | 8 | PR #6 closed unmerged; generator formatting/tests/docs | Preserve generator work |
| `release-batching` | `50a73d6878671c0f8a97f078b7206e01dcdae846` | 5 | Task 03/06, review workflow and Harness bump workflow changes | Preserve policy/task history |
| `resume-summary-contract` | `cf5de95de2a5d7b0121f5a01a60c8f73e2f739ce` | 3 | Summary standard, generation workflow and Task 04 | Preserve policy history |
| `resume-summary-policy` | `8b4237803ee6a194625f2aafa7e6b882683f7541` | 9 | PR #12 closed unmerged; summary standard/workflow/task changes | Preserve policy history |
| `resume-summary-policy-clean` | `0dd0767794f484b110a19cc4d1a0e7edecb591c9` | 11 | PR #14 closed unmerged; summary standard/workflow/content changes | Preserve policy history |
| `vacancy-branch-lifecycle` | `b114e2b5b1592f8ff6206cc238e1e08b78e91f99` | 1 | PR #31 closed unmerged; Task 06 lifecycle record | Preserve task history |
| `vacancy-branch-lifecycle-backlog` | `e18d986266e1c6ce5bcbcb411f61443d0e6ad435` | 1 | Task 06 lifecycle record; same file blob as the sibling branch, different commit | Preserve task history |

## Findings

1. **No safe deletion candidates.** Every retained branch has commits not reachable from `dev`; the guarded cleanup workflow correctly refuses to delete them.
2. **Resume-content branches are not disposable.** The marketing and fidelity branches contain distinct content snapshots and task records. Their similarity is not sufficient proof of equivalence.
3. **Fidelity pair:** `general-resume-fidelity` and `general-resume-source-fidelity` contain the same `content.json` blob, but their task/standard changes and commit histories differ. Preserve both until a deliberate content-and-history reconciliation.
4. **Vacancy lifecycle pair:** the two branches contain the same Task 06 file blob but have different commits. Preserve both until their exact history is reconciled.
5. **Release publisher recovery:** `general-resume-releases-clean` has a publisher workflow byte-identical to current `dev`, but its Task 05 original request/acceptance record is absent from `dev`. Recover that task history before considering the branch disposable.
6. **Protection-policy branches:** `branch-cleanup-backlog` and policy v2/v3 carry unmerged Task 07 history. The current repository ruleset still does not protect `resume-fit` or `resume-tailoring/*`; retain their records until an administrator applies and verifies that protection.
7. `layout-spacing`, `release-batching` and the summary-policy branches contain independent generator, workflow, policy or task history. Preserve them for a separate relevance review.

## Deletion decision

- No branch was added to the cleanup manifest.
- No branch was deleted.
- Do not broaden the cleanup workflow to delete non-ancestor branches merely because their changes look superseded.
- Next useful preservation task: recover Task 05 from `general-resume-releases-clean` into the canonical task history, then separately decide whether its branch can be retired.
- Persistent protection remains an administrator action: add `resume-fit` and `resume-tailoring/*` to a deletion/force-push protection ruleset before relying on global auto-delete.


## Post-review verification

- PR #59 merged into dev as `00cbdfa90a6c11f278759d5180b6fef8a5996578`.
- PR #58 main-to-dev synchronization is complete; `main` is an ancestor of `dev`.
- Final refs: 24 total; 20 unique-work branches remain; no open PRs.
- No branch was deleted because all 20 retained candidates still have commits not reachable from current main/dev.
- The earlier snapshot and branch heads above remain the evidence basis for the classification; this section records the final post-merge state.
