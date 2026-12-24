# General resume publishing

## Original task

“Each change to main publishes a new PDF with the current general resume.”

## Severity

Substantial

## Context and constraints

- Publish the canonical general resume, not a vacancy-tailored branch.
- Accumulate ordinary changes on `dev`; the only planned release boundary is the `dev`-to-`main` pull request.
- Generate the PDF from the authoritative general-resume content and existing generator.
- Derive release notes from the first Markdown changes table in the merged `dev`-to-`main` PR body.
- Do not change resume content, generator behavior or formatting as part of this task.

## Acceptance criteria

- A workflow runs only on pushes to `main`, so merges into `dev` do not publish releases.
- The main-push workflow identifies the merged `dev`-to-`main` PR associated with the triggering commit.
- Release notes contain the first changes table from that PR body, without substituting generic placeholder notes.
- The workflow runs generator tests, builds and validates the DOCX, renders the PDF with the embedded fonts, and verifies the PDF exists.
- The workflow creates or updates one uniquely tagged release for the triggering main commit and uploads the PDF.
- The workflow uses the repository's built-in GitHub token and does not require manual dispatch or extra secrets.

## Subtasks

- [x] Record task and scope | Capture the general-resume publishing requirement and release boundary.
- [x] Add release workflow | Publish the general PDF with the dev PR changes table.
- [x] Extract release notes from dev PR | Use the first changes table as the release notes.
- [x] Validate release execution | Confirm the first main push creates a release with the expected PDF asset and notes.
- [x] Add release-note requirement | Preserve the original task's explicit no-placeholder release-note requirement.

## Pull-request allocation

- PR #15: original publisher proposal; closed unmerged.
- PR #16: merged general resume release publishing and dev-merge release notes.
- PR #57: current publisher validation and general-resume-5 release publication.

## Historical commit mappings

| Commit SHA | Original task | Subtask label | Reason |
|---|---|---|---|
| 74473973a5868e85e8f36c6fbec5dafb50218786 | General resume publishing | Record task and scope | Original request capture and acceptance criteria. |
| 5ed4cd380cae39f7740b85882ea3dfc54dc60132 | General resume publishing | Add release workflow | Adds the main-only PDF publisher. |
| a67dc353e55564f7f4bb60ce9de0a15dd9046ec5 | General resume publishing | Add release workflow | Records completion of the main-commit publisher implementation. |
| f8e718d91ac8175cfdfb19657cf35942ad7c425e | General resume publishing | Add release-note requirement | Adds the dev-to-main PR changes-table release-note requirement. |
| 1450e8595669b932ba3077d3d3cbb96849e41a7f | General resume publishing | Add release workflow | Finalizes publishing the PDF with the dev PR changes table. |

## Current validation evidence

- The current publisher runs only on pushes to `main`, builds the canonical DOCX, verifies the embedded Nunito Sans font, converts to PDF and publishes `resume.pdf`.
- The publisher validates that every PR number in the first release table is merged while allowing editorial summaries.
- Main-only publisher [run 51585420709](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51585420709) passed and published [general-resume-5](https://github.com/Aeomanate/ChatGPT-Resume-Builder/releases/tag/general-resume-5) with `resume.pdf` and release summaries for merged PRs #55 and #56.

- Task-history recovery PR #62 exact-head CI [run 51587434838](https://github.com/Aeomanate/ChatGPT-Resume-Builder/actions/runs/51587434838) passed all five jobs, including task/commit validation; Windows was skipped for task-only changes.
