# ChatGPT Resume Builder

A semantic, editable DOCX resume generator. The maintained implementation is AeoCurResumeBuilder/.

## Source of truth

- AeoCurResumeBuilder/definitions/content.json is the complete, detailed professional-experience baseline and authoritative editable content.
- AeoCurResumeBuilder/definitions/formatting.json defines named styles, page geometry, numbering, tables, and fonts.
- Additional experience notes supplied by the user provide supporting evidence; they do not replace the semantic baseline.

The repository baseline is not tailored to one vacancy. Keep its general experience order and preserve its detail.

## Vacancy-specific workflow

1. Read the vacancy and identify its responsibilities, project targets, qualifications, and ATS terms.
2. Tailor the headline, summary, skills emphasis, and role-specific wording for that vacancy.
3. Keep the general experience order while changing emphasis and detail. Summarize SoftServe for game-development roles where appropriate; summarize game-development work for systems roles where appropriate.
4. Preserve relevant evidence and technical terms. Do not invent experience or overstate proficiency.
5. Generate the tailored DOCX. Create a PDF from it for the requested deliverable.
6. Prepare a concise cover letter only when explicitly requested.

There is no fixed page target for the repository baseline. Tailored resume length depends on the vacancy and the relevance of the available experience.

## Build

Requires Python 3.10+; standard library only.

- Windows: run AeoCurResumeBuilder/build.bat.
- Linux/macOS: run ./AeoCurResumeBuilder/build.sh.
- Output: AeoCurResumeBuilder/output/resume.docx.

The build runs unit tests and generates the DOCX. GitHub Actions runs the generator tests and DOCX build on Ubuntu and Windows, then checks the generated DOCX ZIP package for integrity on both platforms. Neither the generator nor CI renders generated documents, extracts their text, or performs visual or page-count checks. The user reviews generated documents; visual issues are addressed by changing the generator.

## Repository contents

- AeoCurResumeBuilder/: maintained generator, definitions, tests, and embedded fonts.
- AGENTS.md: evidence, baseline, tailoring, style, and engineering requirements.
- PROJECT_MAP.md: architecture and data flow.

The generator creates a new OOXML document from semantic content and named styles.
