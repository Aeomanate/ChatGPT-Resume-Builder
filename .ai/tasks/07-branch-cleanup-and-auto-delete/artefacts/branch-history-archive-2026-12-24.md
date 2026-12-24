# Non-resume branch history archive — 2026-12-24

## Preservation method

The archive commit uses the current `dev` commit as its first parent and every branch head below as an additional parent. Its tree contains only the current `dev` tree plus the canonical Task 05 recovery, Task 07 execution record, this manifest and the guarded cleanup manifest update. Historical branch trees are not merged into the working tree.

After the archive PR merges, every listed head is an ancestor of `dev`. The existing cleanup workflow then verifies the exact ref SHA, absence of an open PR and ancestry before deleting each branch. This preserves all commit objects and parent relationships without keeping their branch names.

## Branches archived

| Branch | Exact head | Category | Preservation decision |
|---|---|---|---|
| `backlog/branch-cleanup` | `fcd35c04fab52e825579363eee40d72f1d38faf2` | Task/backlog history | Retain complete commit history as an additional parent; do not import its tree. |
| `backlog/vacancy-branch-lifecycle` | `cb612787325b5b0fd340a1135a6d1a070be14e37` | Task/backlog history | Retain complete commit history as an additional parent; do not import its tree. |
| `branch-cleanup-backlog` | `11901117cef4d8df2193f50db807ffbf3359bb82` | Task/backlog history | Retain complete commit history as an additional parent; do not import its tree. |
| `branch-cleanup-policy-v2` | `57845c2cf52e320c7bc47636fe40eba4073cf868` | Task/backlog history | Retain complete commit history as an additional parent; do not import its tree. |
| `branch-cleanup-policy-v3` | `5cd430b682ff499034441f953e50b4696fbe9cd3` | Task/backlog history | Retain complete commit history as an additional parent; do not import its tree. |
| `general-resume-fidelity` | `65643af1f15cb63cab9453421e59f1b69d9cb1ed` | Historical resume content | Retain complete commit history as an additional parent; do not import its tree. |
| `general-resume-marketing-clean` | `148f290d334b5b3f2cae40abaf9b90d06ec95119` | Historical resume content | Retain complete commit history as an additional parent; do not import its tree. |
| `general-resume-marketing-final` | `f02c5f3d72f490100d93d294f5d8c484224d1d2a` | Historical resume content | Retain complete commit history as an additional parent; do not import its tree. |
| `general-resume-marketing-fix` | `8b12cb672d9dd43584e491fede8458b0caf5943f` | Historical resume content | Retain complete commit history as an additional parent; do not import its tree. |
| `general-resume-marketing-review` | `362c419eb496922e6513c30b30895c5dfb4618db` | Historical resume content | Retain complete commit history as an additional parent; do not import its tree. |
| `general-resume-releases` | `e1dce9f0c8197a0c1d95925144855c4c054c7bb1` | Publisher history | Retain complete commit history as an additional parent; do not import its tree. |
| `general-resume-releases-clean` | `1450e8595669b932ba3077d3d3cbb96849e41a7f` | Publisher history | Retain complete commit history as an additional parent; do not import its tree. |
| `general-resume-source-fidelity` | `7641514db47edbdc2e2efc3fc09c4b5d908019ad` | Historical resume content | Retain complete commit history as an additional parent; do not import its tree. |
| `layout-spacing` | `aa63df9fb673ba39fde3e115669780da8253824e` | Historical generator/layout work | Retain complete commit history as an additional parent; do not import its tree. |
| `release-batching` | `50a73d6878671c0f8a97f078b7206e01dcdae846` | Release/task history | Retain complete commit history as an additional parent; do not import its tree. |
| `resume-summary-contract` | `cf5de95de2a5d7b0121f5a01a60c8f73e2f739ce` | Summary policy history | Retain complete commit history as an additional parent; do not import its tree. |
| `resume-summary-policy` | `8b4237803ee6a194625f2aafa7e6b882683f7541` | Summary policy history | Retain complete commit history as an additional parent; do not import its tree. |
| `resume-summary-policy-clean` | `0dd0767794f484b110a19cc4d1a0e7edecb591c9` | Summary policy history | Retain complete commit history as an additional parent; do not import its tree. |
| `task/recover-general-resume-publishing-history-20261224` | `ecb7ed8f599b89e42c4333e2b1d4f5285c8f8c16` | Task-history PR #62 | Retain complete commit history as an additional parent; do not import its tree. |
| `vacancy-branch-lifecycle` | `b114e2b5b1592f8ff6206cc238e1e08b78e91f99` | Vacancy lifecycle task history | Retain complete commit history as an additional parent; do not import its tree. |
| `vacancy-branch-lifecycle-backlog` | `e18d986266e1c6ce5bcbcb411f61443d0e6ad435` | Vacancy lifecycle task history | Retain complete commit history as an additional parent; do not import its tree. |

## Content review decisions

- **Task/backlog branches:** Task 03, 04, 06 and 07 canonical records already exist on dev. Task 05's missing PR #15 allocation, no-placeholder release-note requirement and five exact commit mappings are copied into the canonical Task 05 record. All source branch histories remain reachable.
- **Resume-content branches:** The branches contain historical resume content snapshots and intermediate editorial states. Some pairs share identical content blobs, while other snapshots differ. None is copied over the current canonical resume; each remains recoverable from its original commit.
- **Summary-policy branches:** Their historical task, standard and workflow versions remain available in the commit graph. The current three-paragraph summary policy on dev is retained unchanged.
- **Layout-spacing branch:** Its historical formatting rules include constraints that conflict with the current resume QA policy. Its generator, test and documentation commits remain preserved but are not applied.
- **Release-batching branch:** Current release and integration policy on dev remains authoritative. The branch's exact task and workflow history remains available.
- **Publisher branches:** Current main-only publisher remains authoritative. Task 05 is restored to the canonical task directory before its source branch is retired.
- **Vacancy lifecycle branches:** Their task history remains reachable. Persistent vacancy work stays on `resume-fit` and active `resume/*` branches.

## Safety

- No existing commit was amended, rebased, reset or force-pushed.
- No resume content or generator behavior was changed.
- The cleanup workflow remains fail-closed and unchanged; only exact, now-integrated branch heads are added to its manifest.
- The open Task 05 recovery PR #62 is closed only after its head and Task 05 content are included in the archive PR's commit ancestry/tree.
- `main`, `dev`, `resume-fit` and `resume/globallogic-python-ai-irc310427` are excluded from the archive/deletion manifest.
