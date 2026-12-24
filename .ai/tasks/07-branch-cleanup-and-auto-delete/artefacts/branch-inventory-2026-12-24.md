# Branch inventory — 2026-12-24

## Snapshot

- Repository: `Aeomanate/ChatGPT-Resume-Builder`
- `main`: `22d268adf851f03d6175f385893753f570900194`
- `dev`: `b7c139bc43e81dfedccf8541be06b0b332a5f8fe`
- Branch refs: 44
- Open PRs: 0
- Compare method: each branch tip compared against current `dev` and `main`; no clone or inferred ancestry.
- `main`/`dev` are diverged: main has 2 commits not in dev; dev has 3 commits not in main.

## Safe cleanup candidates — fully reachable from dev

These 15 branch tips had zero commits ahead of current `dev`. They have no open PRs and are not protected/persistent names.

| Branch | Exact head |
|---|---|
| `automation/bump-harness-1-2` | `b1c85c622fb865ddfa3a5b4fafdf0fb54664b816` |
| `automation/bump-harness-1-3` | `5bab562f9c6e8445764bb1e52588cd67e203157d` |
| `baseline-enrichment` | `164d24479562fced476d9e57f60ed2de812a4088` |
| `dev-release-policy` | `f01da99282fc0f31792b3dc16ae2948b91d583b6` |
| `general-resume-final` | `64cccb4dafe54fd6c4feac2c2720918cce322e75` |
| `general-resume-publishing` | `0d1f09d181302f4de8647f43978adfbede4aed1e` |
| `harness/consumer-integration-20261216` | `502ff8171165f58647d5ed282b43898ad4b566c7` |
| `harness/integration-date-policy` | `e5f55043f94e458b39ddb558ed2db7c04781e553` |
| `harness-bump-fix` | `17bf6ec3e2b4a9262848b5d4812f0e367be4660f` |
| `pr-stack-policy` | `ccea2b3ed6638fc9e5234bcbd0bd4c678d1ee5f3` |
| `release-task-records` | `9243acb10bba883a9d62f67917db7aef3aefc867` |
| `resume-artifact-quality-review` | `b6091c6b68596ca7dbedbd29f7db9a9baf4d639a` |
| `resume-summary-guidance` | `66074246ad208af387d5830a329fc3d1ba03b9c7` |
| `summary-policy-dev` | `2fcc4151b128a0de8a6deb310425bf3219d27efb` |
| `strict-commit-validation` | `70d735fdae4db4e88ac0d96b42e0539217503cf1` |

## Superseded Harness-pin branches

Each branch has exactly one commit ahead of `dev`; the only changed path is `.harness`. The old submodule pin is an ancestor of the current consumer pin `141dd06f51d374377086e6ef2e4e0bc8e29f18d5` in the Harness repository.

| Branch | Target branch head | Old Harness pin |
|---|---|---|
| `automation/bump-harness` | `3714b10b3c05318b9a3e25a86ec0e75f25599684` | `1974d3477733cd3f7e4c5cac813e5b676761b1ad` |
| `automation/bump-harness-1-4` | `a22a153a752296815d100a336387061741dc2d66` | `14637c9871b1c8b66a225bf6ea73c335c7ad9b32` |
| `automation/bump-harness-1-9-4-dev` | `0f859cc2188d3def0d1cfa3c781ec4b29214a089` | `568f498255428c55a5988e0acb4ca7124af2e269` |
| `automation/bump-harness-1-10-0` | `56379faa35f12d147a7cc58328053cfd310e13c5` | `b2e59b6f90dd3e7d961f2b82ee4fbb60ce18348d` |

The Harness compare confirmed all four old pins are ancestors of the current pin (zero commits ahead). A guarded cleanup workflow may delete these only after it verifies that `.harness` is the sole changed path and the old pin remains an ancestor of the exact current pin.

## Unique branches — preserve pending review

All branches below contain commits not reachable from either `main` or `dev`. Their file diffs include resume content, formatting/tests, publishing workflows, task history or release policy. Do not delete them by age or because they have no open PR.

| Branch | Commits ahead of dev |
|---|---:|
| `backlog/branch-cleanup` | 2 |
| `backlog/vacancy-branch-lifecycle` | 2 |
| `branch-cleanup-backlog` | 2 |
| `branch-cleanup-policy-v2` | 1 |
| `branch-cleanup-policy-v3` | 1 |
| `general-resume-fidelity` | 3 |
| `general-resume-marketing-clean` | 15 |
| `general-resume-marketing-final` | 5 |
| `general-resume-marketing-fix` | 1 |
| `general-resume-marketing-review` | 2 |
| `general-resume-releases` | 1 |
| `general-resume-releases-clean` | 5 |
| `general-resume-source-fidelity` | 3 |
| `layout-spacing` | 8 |
| `release-batching` | 5 |
| `resume-summary-contract` | 3 |
| `resume-summary-policy` | 9 |
| `resume-summary-policy-clean` | 11 |
| `vacancy-branch-lifecycle` | 1 |
| `vacancy-branch-lifecycle-backlog` | 1 |

## Preserve

- `main` and `dev`: release/integration branches.
- `resume-fit`: existing branch ref; 133 commits ahead of current `dev`, but not an approved working or persistent branch pattern.
- `resume/globallogic-python-ai-irc310427`: existing active ref; 4 commits ahead of current `dev`, but not an approved pattern for new work.
- `task/cleanup-dead-branches-20261224`: active cleanup work; 1 commit ahead of current `dev`.

## Repository settings and safety

- `delete_branch_on_merge=true`: future merged PR heads are automatically deleted.
- Ruleset `MainProtect` matches the default branch and `dev`, with deletion and non-fast-forward protection.
- `MainProtect` covers `main` and `dev`. Additional protection is required only for the current persistent vacancy pattern, `resume-tailoring/*`.
- No branches were deleted during inventory. The cleanup workflow must fail closed on a changed head, open PR, protected name, failed ancestry check or non-matching superseded-pin diff.


## Branch policy correction (2026-12-24)

The inventory above is a dated evidence snapshot. The current persistent branch allowlist is `main`, `dev` and `resume-tailoring/*` only.

- `resume-fit` is not a working or persistent branch pattern. Its existing ref has 133 commits ahead of `dev`, is not in the cleanup manifest and is not deleted by this PR. Deleting it requires an explicit decision because it contains unique unmerged history.
- `resume/globallogic-python-ai-irc310427` is an existing active ref, not a pattern for new work. New vacancy branches use `resume-tailoring/<company-domain>/<company-name>/<vacancy-name>`.
- The persistent-branch protection request applies to `main`, `dev` and `resume-tailoring/*` only. No `resume-fit` or `resume/*` protection exemption remains in the cleanup helper.


## Final inventory after PR #64 — 2026-12-24

### Snapshot

- Repository: `Aeomanate/ChatGPT-Resume-Builder`
- `main`: `d997f7f627e1edd383e72a01960805d3b27bd8fa`
- `dev`: `ceb8e8d5d8183217bd682d0d65b6c0375f4f9505`
- Branch refs after cleanup: 4 (main, dev and two legacy vacancy refs).
- Open PRs: 0.
- `main...dev`: dev is 17 commits ahead and 0 behind; main is an ancestor of dev.
- The temporary branch `task/verify-branch-cleanup-20261224` is used only for this final inventory report and is expected to auto-delete after its PR merges.

### Cleanup execution

- PR #64 merged as `46dcfc439817f562b316b886e6ca492cb3e6072a`.
- Exact-head CI passed on run [51618330027](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51618330027).
- Guarded cleanup workflow [run 51618693646](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51618693646) succeeded.
- Deleted 21 live branch refs after exact-head, no-open-PR and reachability preflight checks.
- Skipped 19 manifest refs that were already absent.
- The cleanup PR head was removed automatically by `delete_branch_on_merge=true`.
- The post-merge consumer CI push route set `run_validation=false` for protected `dev`; no full post-merge consumer CI ran.

### Deleted live branches

| Branch | Result |
|---|---|
| `backlog/branch-cleanup` | Deleted |
| `backlog/vacancy-branch-lifecycle` | Deleted |
| `branch-cleanup-backlog` | Deleted |
| `branch-cleanup-policy-v2` | Deleted |
| `branch-cleanup-policy-v3` | Deleted |
| `general-resume-fidelity` | Deleted |
| `general-resume-marketing-clean` | Deleted |
| `general-resume-marketing-final` | Deleted |
| `general-resume-marketing-fix` | Deleted |
| `general-resume-marketing-review` | Deleted |
| `general-resume-releases` | Deleted |
| `general-resume-releases-clean` | Deleted |
| `general-resume-source-fidelity` | Deleted |
| `layout-spacing` | Deleted |
| `release-batching` | Deleted |
| `resume-summary-contract` | Deleted |
| `resume-summary-policy` | Deleted |
| `resume-summary-policy-clean` | Deleted |
| `task/recover-general-resume-publishing-history-20261224` | Deleted |
| `vacancy-branch-lifecycle` | Deleted |
| `vacancy-branch-lifecycle-backlog` | Deleted |

### Already-absent manifest refs

`automation/bump-harness-1-2`, `automation/bump-harness-1-3`, `baseline-enrichment`, `dev-release-policy`, `general-resume-final`, `general-resume-publishing`, `harness/consumer-integration-20261216`, `harness/integration-date-policy`, `harness-bump-fix`, `pr-stack-policy`, `release-task-records`, `resume-artifact-quality-review`, `resume-summary-guidance`, `summary-policy-dev`, `strict-commit-validation`, `automation/bump-harness`, `automation/bump-harness-1-4`, `automation/bump-harness-1-9-4-dev`, `automation/bump-harness-1-10-0`.

### Remaining refs and pending decisions

| Branch | Exact head | Current evidence | Disposition |
|---|---|---|---|
| `main` | `d997f7f627e1edd383e72a01960805d3b27bd8fa` | Release branch | Protected |
| `dev` | `46dcfc439817f562b316b886e6ca492cb3e6072a` | Integration branch | Protected |
| `resume-fit` | `467a608be559d17bf51d01bbbcc9dc036e762fb0` | 133 commits ahead of dev; unique historical vacancy work; no open PR | Do not use for new work. Retirement requires a separate preservation decision. |
| `resume/globallogic-python-ai-irc310427` | `d77df270b4e5a405e708d1c3f7a2475354998eec` | 4 commits ahead of dev; no open PR | Legacy name. Rename only after an approved company/role domain tag is added to the catalogue. |

- PR #5 and #6 remain closed without merge; PR #7 and #64 are merged.
- The approved persistent pattern for future vacancies is `resume-tailoring/<company-domain>/<company-name>/<vacancy-name>`.
- The domain catalogue has no approved tags yet; no tag was invented.
- `MainProtect` currently protects main/dev only. Owner action is still required to protect `resume-tailoring/*` against deletion and force-push.

- PR #65 merged the final inventory report as `ceb8e8d5d8183217bd682d0d65b6c0375f4f9505`; it did not change the four-branch inventory.
