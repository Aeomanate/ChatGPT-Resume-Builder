# ChatGPT Resume Builder

A small, editable DOCX resume project. The current builder keeps the document's Word formatting intact while letting an AI assistant tailor the content to a vacancy.

## Start here

Use **`AeoCurResumeBuilder/`**. `UnifiedDocxReplicator/` is the preserved first implementation and is kept as a reference for people interested in reconstructing DOCX files.

### Build your resume

Requirements: Python 3.10 or newer. The finished builder uses only the Python standard library; no `pip install` is required.

- **Windows:** double-click `AeoCurResumeBuilder/build.bat`.
- **Linux/macOS:** run `./AeoCurResumeBuilder/build.sh` from the repository root, or run `python3 AeoCurResumeBuilder/generate_resume.py`.

The builder reads `AeoCurResumeBuilder/definitions/content.json` and writes `AeoCurResumeBuilder/output/resume.docx` by default. It does not need the original DOCX to generate a tailored resume.

### Tailor it to a vacancy

1. Give the vacancy text and your instructions to your AI assistant.
2. Ask it to read the root `AGENTS.md` and the builder's `README.md` first.
3. Ask it to update only relevant text in `AeoCurResumeBuilder/definitions/content.json`.
4. Ask it to check every claim against your experience and additional knowledge; no invented skills, dates, employers, metrics, or responsibilities.
5. Run the build script and review the resulting DOCX.
6. If the vacancy requires a cover letter, ask for one separately.

`content.json` is the editable source of truth. Preserve paragraph IDs, run references, list metadata, and skill references. Rich paragraphs may contain multiple fragments with different formatting or hyperlinks; edit the relevant fragment instead of flattening the paragraph.

### Current resume example

`MyCurrentResume.docx` is the example output corresponding to the current content definition. It is included as a sample document; replace it only when you intentionally publish a new current version.

## Project layout

| Path | Purpose |
|---|---|
| `AeoCurResumeBuilder/` | Finished, plug-and-play generator; use this for normal work. |
| `UnifiedDocxReplicator/` | First reconstruction attempt, preserved as a technical reference. |
| `MyCurrentResume.docx` | Example resume generated from the current content definition. |
| `AGENTS.md` | Project-wide rules for AI-assisted resume tailoring and maintenance. |
| `PROJECT_MAP.md` | Mind map and architecture guide for future AI work. |

## Formatting guarantees

The finished builder preserves the OOXML structure, real Word list paragraphs, tab-based skill alignment, Nunito Sans embedded fonts, styles, colors, page layout, and package relationships. It validates the generated DOCX structure on every build. The optional exact-original comparison is a separate development check; modified content is normal and does not require a special flag.

## Privacy

This repository is public. `MyCurrentResume.docx` contains personal contact and employment information. Keep it public only while you intentionally want it to serve as a public example. Do not add vacancy-specific resumes, cover letters, private correspondence, or credentials to this repository.

## Git LFS for the example file

Before the first push, follow [`LFS_MIGRATION.md`](LFS_MIGRATION.md) to track `MyCurrentResume.docx` with Git LFS. Do not replace it with a pointer manually; Git LFS must upload the corresponding object.

## Publish to GitHub

To publish this prepared project from a machine with Git, Git LFS, and GitHub authentication configured, run `./publish.sh` (Git Bash/WSL on Windows also works). It fetches the existing `main` history and the `add-resume-builder-project` feature branch, stages the project, tracks `MyCurrentResume.docx` with Git LFS, creates one commit, and pushes the feature branch. Then open a pull request from `add-resume-builder-project` into `main`. Review the script before running it if you want a different commit identity or branch.
