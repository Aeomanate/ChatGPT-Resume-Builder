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
- The Windows-specific build is a job in the same `ci.yml`, gated to non-draft PR validation.
- Do not create a second consumer CI workflow or manually dispatch Actions.
- Keep `publish-general-resume.yml` separate because it is a release publisher, not CI.

## Acceptance criteria

- `.ai/workflows/resume-generation.md` and `.ai/workflows/pull-request-review.md` remain separate and are both indexed.
- Each agent workflow contains its own rules and procedure; neither absorbs the other's domain.
- `.github/workflows/ci.yml` is the only consumer CI workflow.
- `ci.yml` calls `Aeomanate/Harness-for-free-ChatGPT/.github/workflows/consumer-ci.yml@main` exactly once.
- Fast target checks run through Harness on branch pushes and draft PRs.
- Full Linux tests/build/PDF conversion run through the Harness full adapter on non-draft PRs.
- Harness uploads DOCX/PDF artifacts after full target checks.
- The Windows build runs as a job in the same `ci.yml` for non-draft PRs.
- `.github/workflows/resume-builder.yml` is removed only after its checks have moved.
- Agent instructions identify `.github/workflows/ci.yml` as the sole CI entrypoint and never ask to dispatch workflows manually.
- The main-only publishing workflow remains separate.

## Subtasks

- [ ] Restore separate agent workflow documents | Restore resume generation and PR review documents.
- [ ] Restore workflow navigation | Keep both documents indexed and update entrypoint links.
- [ ] Route full Linux checks through Harness | Populate the target full adapter.
- [ ] Preserve DOCX/PDF artifacts | Pass output paths to Harness artifact handoff.
- [ ] Move Windows validation into the CI caller | Add a gated job to `ci.yml`.
- [ ] Remove duplicate CI workflow | Delete `resume-builder.yml` after migration.
- [ ] Update agent CI instructions | Point to the single `ci.yml` entrypoint.
- [ ] Verify CI behavior | Validate fast/full routing and artifact outputs on a real runner.

## Pull-request allocation

- PR #38: restore the consumer agent workflow split and establish the single CI entrypoint, stacked on PR #33.
