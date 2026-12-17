# Single agent workflow entry point

## Original request

“The consumer must use one workflow as well as the harness. It speed up the overall time.”

## Severity

Substantial

## Context and constraints

- The consumer has one canonical target-specific agent workflow: `.ai/workflows/WORKFLOW.md`.
- That workflow contains both resume generation and target PR/release procedures; Harness shared procedures remain mandatory and are not copied into the consumer.
- GitHub Actions workflow files are not agent workflow documents. Keep the main-only resume publisher separate from CI.
- `.github/workflows/ci.yml` calls the reusable Harness consumer CI from `@main`.
- Harness selects `fast` for branch pushes and draft PRs, and `full` for non-draft PRs. The target adapter receives the same mode.
- Current `.github/harness/ci.json` has fast semantic/link/language checks but an empty `full` list. Long Linux tests, DOCX/PDF generation and the Windows build currently run in the separate `.github/workflows/resume-builder.yml` on every push and PR.
- Harness PR #17 adds optional `target-artifact-paths` support. Consumer CI migration depends on that PR being merged and the new Harness release being available; the consumer must keep calling `@main` and update its pinned submodule on this same PR.
- Do not duplicate long builds or lose the generated DOCX/PDF artifact. Do not weaken the Harness baseline, pin freshness or resume QA requirements.

## Acceptance criteria

- `.ai/workflows/WORKFLOW.md` is the only consumer workflow document listed by `.ai/workflows/README.md`.
- Resume generation and target PR/release procedures remain complete in their respective sections.
- Consumer `ci.yml` continues to call Harness reusable CI for fast and full modes; no parallel consumer CI entry point is introduced.
- Fast target checks run through Harness on pushes and draft PRs. Until the PR #17 dependency is available, the separate long-build workflow runs only on non-draft PRs; the final state moves those checks into Harness full mode.
- Full mode runs generator tests, strict DOCX build, package inspection and PDF conversion.
- The Windows build is gated to full non-draft PR validation rather than every push/draft update.
- DOCX/PDF outputs remain available as CI artifacts through Harness `target-artifact-paths`.
- The duplicate `resume-builder.yml` is removed after its checks and artifact handling move to the Harness CI path.
- `publish-general-resume.yml` remains a separate main-only release publisher.
- Existing vacancy branches remain protected and use the tree-based naming rules owned by Task 06.

## Subtasks

- [x] Consolidate agent workflows | Combine resume generation and PR review into WORKFLOW.md.
- [x] Update workflow navigation | Point AGENTS, README, standards and task links to WORKFLOW.md.
- [ ] Populate fast/full target checks | Move long Linux tests and builds into the Harness full adapter.
- [x] Gate interim long checks | Run the separate build workflow only for non-draft PR events.
- [x] Record PR allocation | Record the active PR and dependent Harness CI migration.
- [ ] Preserve generated artifacts | Pass target output paths to Harness after PR #17 is merged.
- [ ] Gate Windows build | Run the Windows build only for full non-draft PR validation.
- [ ] Remove duplicate build workflow | Delete resume-builder.yml after migration.
- [ ] Verify Harness CI routing | Confirm fast/full behavior and artifacts on real runner events.

## Pull-request allocation

- PR #38: consumer agent-workflow consolidation, stacked on PR #33.
- Follow-up within this task: CI migration after Harness PR #17 is merged and its new release is available.
