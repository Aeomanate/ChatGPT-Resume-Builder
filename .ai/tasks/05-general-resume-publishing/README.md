# General resume publishing

## Original task

“Each change to main publishes a new PDF with the current general resume.”

## Severity

Substantial

## Context and constraints

- Publish the canonical general resume, not a vacancy-tailored branch.
- Generate the PDF from the repository's authoritative semantic content and existing generator.
- Publish one uniquely tagged GitHub Release for each push to main, attaching the generated PDF.
- Do not change resume content, generator behavior or formatting as part of this task.

## Acceptance criteria

- A workflow runs on every push to main.
- The workflow runs generator tests, builds and validates the DOCX, renders the PDF with the embedded fonts, and verifies the PDF exists.
- A separate publishing job creates a unique release for the triggering main commit and uploads the PDF.
- The workflow uses the repository's built-in GitHub token and does not require manually triggered runs or extra secrets.

## Subtasks

- [x] Record task and scope | Capture the general-resume publishing requirement and acceptance criteria.
- [x] Add release workflow | Build and publish the general resume PDF for each main commit.
- [ ] Validate release execution | Confirm the first main push creates a release with the expected PDF asset.

## Pull-request allocation

- PR #15: general resume release publishing.
