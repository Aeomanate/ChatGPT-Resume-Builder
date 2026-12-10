# ChatGPT Resume Builder

A compact, editable DOCX resume project. Use **AeoCurResumeBuilder/** for normal resume work.

## Build

Requires Python 3.10+; the generator uses only the standard library.

- Windows: run `AeoCurResumeBuilder/build.bat`.
- Linux/macOS: run `./AeoCurResumeBuilder/build.sh`.

The builder reads `AeoCurResumeBuilder/definitions/content.json` and writes `AeoCurResumeBuilder/output/resume.docx`. Generated output and verification reports are ignored by Git.

## Tailor to a vacancy

1. Read `AGENTS.md` and `AeoCurResumeBuilder/README.md`.
2. Edit only relevant text in `AeoCurResumeBuilder/definitions/content.json`.
3. Check every claim against the resume and supplied experience notes.
4. Generate and inspect the DOCX; render to PDF when possible.

## Repository contents

- `AeoCurResumeBuilder/`: the sole maintained generator.
- `MyCurrentResume.docx`: published example output, tracked with Git LFS.
- `AGENTS.md`: evidence and resume-tailoring rules.
- `PROJECT_MAP.md`: architecture and data flow.

The abandoned first implementation and its duplicate definitions, reconstruction, inventories, and verification dumps are intentionally excluded. Generated reports and build outputs do not belong in version control.

## Structure data

`definitions/document_structure.json` is an extracted OOXML model consumed at runtime to preserve paragraph/run structure, hyperlinks, bookmarks, tabs, and direct formatting. It is not a generated build artifact: deleting or ignoring it without replacing the serializer would make the generator fail. It is retained as a unique runtime input; routine tailoring edits only `content.json`.

## Git LFS

`MyCurrentResume.docx` is a sample, not a runtime dependency. Track and upload it with Git LFS; see `LFS_MIGRATION.md`.

## Publishing

Run `./publish.sh` from a machine with Git, Git LFS, and GitHub authentication. It publishes one commit to `add-resume-builder-project`; open or update the PR into `main`.
