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

- [x] Record task and scope | Capture the general-resume publishing requirement and acceptance criteria.
- [x] Add release workflow | Build and publish the general resume PDF for each main commit.
- [ ] Extract release notes from dev PR | Use the first changes table as the release notes.
- [ ] Validate release execution | Confirm the first main push creates a release with the expected PDF asset and notes.

## Pull-request allocation

- PR #15: general resume release publishing and dev-merge release notes.
