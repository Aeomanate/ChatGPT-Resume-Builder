# Project Instructions for AI Agents

## Required workflow

1. Read this repository and its instructions before preparing a resume.
2. Use the provided vacancy to tailor the complete professional-experience baseline through the existing generator.
3. Prepare a cover letter in the user's style only when explicitly requested. Keep it concise and grounded in documented experience.
4. Deliver the generated resume in both DOCX and PDF. Deliver a cover letter separately only when requested.

## Complete experience baseline

- AeoCurResumeBuilder/definitions/content.json is the authoritative, comprehensive record of professional experience and editable resume content.
- Keep the repository baseline detailed. Do not optimize it for one vacancy or compress it to a one-page document. The baseline headline is `Forward Deployed Engineer | AI-Native | AI-First | C++ | Python | Unreal Engine | Game Development`; it represents the broad professional profile, not a target role.
- Preserve the existing general experience order.
- Do not remove experience, technologies, proficiency qualifiers, responsibilities, or outcomes from the baseline merely to meet a page target.
- Use the supplied additional-knowledge notes as evidence for relevant details; do not invent employers, dates, job titles, seniority, technologies, proficiency, project scope, metrics, shipped products, or outcomes. Preserve existing numerical claims unless the user explicitly requests a change.
- Treat client identity, client product names, internal project names, and client-specific identifiers as confidential. Never include them in resume content, generated documents, examples, documentation, rules, commit messages, branch names, PR metadata, logs, or test fixtures. Describe the engagement generically.

## Vacancy-specific tailoring

- When tailoring, remove irrelevant segments from the general baseline headline and adjust the remaining emphasis to the vacancy. Do not replace the comprehensive baseline headline with a vacancy-specific title.
- Keep the general experience order while adjusting the amount of detail and emphasis.
- For game-development vacancies, summarize SoftServe where appropriate and emphasize game-development work.
- For systems/software vacancies, summarize game-development work where appropriate and emphasize SoftServe.
- Identify responsibilities, project targets, qualifications, and ATS terms before editing. Preserve relevant terms and verify the final content against the vacancy.
- Cut or summarize only information that is less relevant to the specific vacancy; do not alter the comprehensive baseline to make a tailored output fit one page.
- Preserve proficiency qualifiers such as basic, introductory, and limited. Never turn exposure or personal use into professional experience.

## Document style and generator

- Preserve the established document style. Edit semantic content and use existing named styles; do not change page geometry, margins, typography, colors, spacing, indentation, numbering, or table layout for ordinary vacancy tailoring.
- Use AeoCurResumeBuilder/definitions/content.json for semantic content and AeoCurResumeBuilder/definitions/formatting.json for named styles and page layout.
- Generate DOCX with AeoCurResumeBuilder/. Create PDF from the generated DOCX only as part of the requested resume deliverable.
- The user reviews generated documents. Do not automatically render, extract text from, count elements in, or visually inspect generated DOCX/PDF files. If the user identifies a visual issue, fix the generator and regenerate.
- Do not patch generated OOXML manually as a substitute for editing semantic content and rebuilding.

## Engineering

- Python 3.10+; standard library only unless a dependency is approved.
- Keep semantic content, formatting definitions, OOXML serialization, and package creation separate.
- Validate input schemas and references before generation, with actionable errors.
- Add tests for generator behavior, invalid inputs, OOXML relationships, numbering, bookmarks, hyperlinks, and embedded-font packaging. Do not add rendered-document checks or text/element-count assertions.
- Leave CI architecture and harness integration to a separate PR.
