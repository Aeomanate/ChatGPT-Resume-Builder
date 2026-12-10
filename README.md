# ChatGPT Resume Builder

A semantic, editable DOCX resume generator. The maintained implementation is AeoCurResumeBuilder/.

## Build

Requires Python 3.10+; standard library only.

- Windows: run AeoCurResumeBuilder/build.bat.
- Linux/macOS: run ./AeoCurResumeBuilder/build.sh.

The generator reads semantic content and named formatting definitions and writes AeoCurResumeBuilder/output/resume.docx. It does not need the original DOCX.

## Tailor to a vacancy

1. Read AGENTS.md and AeoCurResumeBuilder/README.md.
2. Edit relevant text in AeoCurResumeBuilder/definitions/content.json.
3. Check every claim against the resume and supplied experience notes.
4. Run the build and inspect the DOCX; render to PDF when possible.

## Repository contents

- AeoCurResumeBuilder/: maintained generator, definitions, tests, and embedded fonts.
- MyCurrentResume.docx: published sample, not a build input.
- AGENTS.md: evidence, layout, and engineering requirements.
- PROJECT_MAP.md: architecture and data flow.

The generator creates a new OOXML document from semantic content and named styles. It contains no source-document snapshot or copied package manifest.
