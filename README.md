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

The automated build runs on Ubuntu 24.04, checks DOCX package integrity and converts the DOCX to PDF. It does not visually inspect rendered pages; the user-facing QA workflow owns that review.

## CI

- .github/workflows/ci.yml runs shared repository checks, target adapter checks, repetition review and exact-revision work-context packaging.
- .github/workflows/resume-builder.yml runs the complete automated build on Ubuntu 24.04, including PDF conversion and DOCX package integrity. No Windows CI build is run.
