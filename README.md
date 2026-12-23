# ChatGPT Resume Builder

A semantic, editable DOCX resume generator. The maintained implementation is AeoCurResumeBuilder/.

## Start here

- Read INDEX.md before repository work.
- .ai/standards/resume-content.md owns baseline, evidence, confidentiality and document-style requirements.
- .ai/workflows/resume-generation.md owns vacancy intake, tailoring and delivery.
- .ai/workflows/pull-request-review.md composes the reusable Harness review process with target-specific checks.

## Source of truth

- AeoCurResumeBuilder/definitions/content.json is the complete professional-experience baseline and authoritative semantic content.
- AeoCurResumeBuilder/definitions/formatting.json defines named styles, page geometry, numbering, tables and fonts.
- AeoCurResumeBuilder/definitions/assets/fonts/ contains the embedded Nunito Sans font faces.

See PROJECT_MAP.md and AeoCurResumeBuilder/README.md for architecture.

## Build

Requires Python 3.10+ and no third-party Python dependencies.

- Windows: AeoCurResumeBuilder/build.bat
- Linux/macOS: AeoCurResumeBuilder/build.sh
- Output: AeoCurResumeBuilder/output/resume.docx

The user reviews generated documents. Automated CI checks validate the DOCX package, render the PDF and verify embedded fonts; they do not visually inspect rendered pages or assess the document's content.

## CI

- `.github/workflows/ci.yml` is the sole consumer CI entrypoint. It calls the reusable Harness workflow for fast and full validation; non-draft PRs also run the Windows build in this same caller.
- The Harness full adapter generates DOCX/PDF outputs and uploads both artifacts after successful checks.
- `publish-general-resume.yml` is a separate main-only release publisher, not a CI workflow.
