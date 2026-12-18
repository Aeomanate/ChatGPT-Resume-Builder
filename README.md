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

The user reviews generated documents. Automated checks do not render or inspect generated DOCX/PDF content.

## CI

- .github/workflows/ci.yml runs shared repository checks, target adapter checks, repetition review and exact-revision work-context packaging.
- .github/workflows/resume-builder.yml builds on Ubuntu and Windows and verifies PDF conversion and DOCX package integrity.
