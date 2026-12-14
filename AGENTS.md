# Project Instructions for AI Agents

## Required workflow

1. Read this repository and its instructions before preparing a resume.
2. Use the provided vacancy to tailor the complete professional-experience baseline through the existing generator.
3. Prepare a cover letter in the user's style only when explicitly requested. Keep it concise and grounded in documented experience.
4. Deliver the generated resume in both DOCX and PDF. Deliver a cover letter separately only when requested.

## Branch and integration workflow

- All vacancy-specific work must be done on the single reusable branch `resume-fit`. Never create a vacancy-named branch or another temporary work branch.
- At the start of each task, fetch the latest `main` and inspect the current `resume-fit` state. If `resume-fit` does not exist, create it from the latest `main`; otherwise update the existing branch.
- Before editing, merge the latest `origin/main` into `resume-fit` with a merge commit: `git merge --no-ff origin/main`. Never rebase, reset, or force-push to synchronize with `main`.
- Keep all task changes on `resume-fit`; open or update a pull request from `resume-fit` to `main`.
- Integrate the pull request with GitHub's merge-commit method. Never squash or rebase this branch.
- CI must reject vacancy work pushed from any branch other than `resume-fit`, while still allowing validation pushes to `main`.
- Do not delete or recreate `resume-fit` between vacancies. Reuse it and merge the newest `main` before starting the next task.

## Complete experience baseline

- AeoCurResumeBuilder/definitions/content.json is the authoritative source for resume content, including the headline, summary, experience, and skills.
- The baseline is a general software-engineering resume, not a game-development-only profile or a vacancy-targeted version. Keep its positioning broad across product development, systems, tooling, automation, and AI engineering.
- Keep the baseline detailed and preserve the general experience order. Do not compress it to fit a fixed page count.
- **Compress wording, never the evidence.** Page/layout targets are not permission to delete, omit, or weaken any source fact, skill, technology, qualifier, responsibility, project contribution, metric, or outcome.
- Rephrase, remove duplicated wording, combine tightly related clauses, and consolidate paragraphs only when every distinct claim remains explicit and accurate. A single summary paragraph is preferred when it preserves the complete scope and passes layout validation.
- Before and after every content edit, compare a semantic inventory of the source and result: every role, responsibility, technology, qualifier, project contribution, metric, and outcome must remain represented. Treat a missing item as a regression; restore it before accepting layout results.
- Do not delete bullets to improve row count. Merge bullets only when all distinct actions and outcomes remain clearly represented and the combined bullet stays readable.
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

- Preserve the established document style for ordinary vacancy tailoring. The dedicated global-spacing change is an explicit exception: every paragraph style must use `after: 0`, including section headings, summaries, skill rows, experience headings, list-item endings, and education. Keep intentional `before` spacing unchanged so section starts remain distinct.
- Use AeoCurResumeBuilder/definitions/content.json for semantic content and AeoCurResumeBuilder/definitions/formatting.json for named styles and page layout.
- Generate DOCX with AeoCurResumeBuilder/. Create PDF from the generated DOCX only as part of the requested resume deliverable.
- The CI PDF conversion must use the repository's embedded Nunito Sans font files, not a system substitute. The workflow installs and verifies the regular face before LibreOffice conversion; treat a font-resolution failure as a build failure because it invalidates layout comparisons.
- The user reviews generated documents. Do not automatically render, extract text from, count elements in, or visually inspect generated DOCX/PDF files. If the user identifies a visual issue, fix the generator and regenerate.
- Do not patch generated OOXML manually as a substitute for editing semantic content and rebuilding.

## Skill-row layout

- Keep every skill category label concise and on a single line; never split a category name across multiple lines to preserve a long label.
- Keep the measured label column within 30% of the available content width so the values retain most of the row.
- Prefer shortening a category label over reducing the value text or widening the label column. Preserve the listed skills and technologies.
- The generator rejects explicit line breaks in labels and labels that exceed the width budget; auto-tests cover both constraints.
- Reject skill-table rows whose final visual line occupies less than 50% of the complete table-row width, counting the label and value cells together when they share the first line. Apply the same 50% minimum to final lines of headline, summary, experience-heading, bullet, and education paragraphs. A paragraph or table row that technically fits the allowed line count can still be visually defective when its last line is almost blank.
- Also reject single-line skill values that occupy more than 90% of the available value-column width; leave rendering headroom so font/layout differences cannot create a nearly empty overflow line.
- When a crowded value is reported, shorten redundant wording while preserving every relevant technology and proficiency qualifier. Do not widen the column or reduce the font to force a pass.
- When a sparse final line is reported, regroup closely related skill terms within a table row or compact/rephrase the paragraph without losing relevant skills, evidence, or proficiency qualifiers; preserve the label-column budget. Do not add filler text, shrink fonts, alter page geometry, or widen the label column to hide the problem. Add a separate skill row only when it represents a meaningful category.
- Run the generator and read the complete `[layout]` diagnostic before delivering documents. Resolve every reported paragraph ID; do not treat a successful unit-test run or DOCX/PDF conversion as proof that skill rows are balanced.

## Engineering

- Python 3.10+; standard library only unless a dependency is approved.
- Keep semantic content, formatting definitions, OOXML serialization, and package creation separate.
- Validate input schemas and references before generation, with actionable errors.
- Add tests for generator behavior, invalid inputs, OOXML relationships, numbering, bookmarks, hyperlinks, and embedded-font packaging. Do not add rendered-document checks or text/element-count assertions.
- Keep branch-policy enforcement and stale-branch cleanup in the repository workflow; do not duplicate these rules in vacancy-specific instructions.
