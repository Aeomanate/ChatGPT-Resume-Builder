# Project Instructions for AI Agents

## Required workflow

1. Read this repository and its instructions before preparing a resume.
2. For every vacancy, inspect the complete vacancy and build a requirement/evidence matrix. Before editing or generating any resume, ask the user targeted questions about vacancy requirements that are unclear, missing, only partially evidenced, or dependent on proficiency level. Ask even when the vacancy appears straightforward; do not skip this checkpoint between vacancies. Record the answers and mark unconfirmed items as gaps. Do not generate until the user has answered the checkpoint questions or explicitly tells you to proceed with the recorded gaps.
3. Use the provided vacancy to tailor the complete professional-experience baseline through the existing generator. Keep newly confirmed experience details in the general baseline; keep vacancy-specific wording, cuts, motivation, and fit estimates only in the tailored copy.
4. Prepare a cover letter in the user's style only when explicitly requested. Keep it concise and grounded in documented experience.
5. Deliver the generated resume in both DOCX and PDF. Deliver a cover letter separately only when requested.

## Pull-request stack and integration

- All changes to source, tests, CI workflows, repository rules, agent instructions, and project documentation must be made on a branch and delivered through a pull request. Never commit these changes directly to `main`.
- Use a bottom-up PR stack. Every lower PR targets `main` or the immediately preceding lower PR branch; the next PR targets the previous PR's head branch. Keep each PR focused and independently testable.
- The active `resume-fit` branch is always the top of the stack. Before starting or updating vacancy work, merge the latest `main` and every lower stack branch into `resume-fit` using merge commits; never rebase, reset, or force-push.
- Keep vacancy-specific resume edits on `resume-fit`; generic experience facts belong in the baseline. Infrastructure, workflow, rules, and generator changes belong in separate lower PRs.
- Run CI for every PR, including PRs targeting another PR branch. Do not merge a lower PR until its own checks pass. Merge lower PRs into `main` from the bottom upward, rerunning the next PR's checks after its base advances. Merge `resume-fit` only after all lower PRs are merged and its checks pass.
- After lower PRs merge, update the `resume-fit` PR base to `main`; keep the branch history as merge commits so the top PR contains only its vacancy-specific delta.
- Do not delete or recreate the ongoing `resume-fit` branch between vacancies. Reuse it and synchronize it with the complete lower stack before the next vacancy.

## Complete experience baseline

- AeoCurResumeBuilder/definitions/content.json is the authoritative source for resume content, including the headline, summary, experience, and skills.
- The baseline is a general software-engineering resume, not a game-development-only profile or a vacancy-targeted version. Keep its positioning broad across product development, systems, tooling, automation, and AI engineering.
- Keep the baseline detailed and preserve the general experience order. Do not compress it to fit a fixed page count.
- Do not remove experience, technologies, proficiency qualifiers, responsibilities, or outcomes from the baseline merely to meet a page target.
- Use the supplied additional-knowledge notes and user-confirmed vacancy answers as evidence for relevant details; add newly confirmed transferable experience to the general baseline. Do not invent employers, dates, job titles, seniority, technologies, proficiency, project scope, metrics, shipped products, or outcomes. Preserve existing numerical claims unless the user explicitly requests a change.
- Treat client identity, client product names, internal project names, and client-specific identifiers as confidential. Never include them in resume content, generated documents, examples, documentation, rules, commit messages, branch names, PR metadata, logs, or test fixtures. Describe the engagement generically.

## Vacancy-specific tailoring

- When tailoring, remove irrelevant segments from the general baseline headline and adjust the remaining emphasis to the vacancy. Do not replace the comprehensive baseline headline with a vacancy-specific title.
- Keep the general experience order while adjusting the amount of detail and emphasis.
- For game-development vacancies, summarize SoftServe where appropriate and emphasize game-development work.
- For systems/software vacancies, summarize game-development work where appropriate and emphasize SoftServe.
- Identify responsibilities, project targets, qualifications, and ATS terms before editing. Preserve relevant terms and verify the final content against the vacancy.
- Every tailored summary must explain both why the candidate fits and what concrete value they can bring, with claims tied to evidence.
- A third summary row may express the candidate's motivation and expectations in their own concise voice and include a transparent, evidence-based vacancy-fit percentage. State the scoring basis and treat the percentage as a requirement-match estimate, never a hiring probability. Keep this row only in the tailored copy.
- Provide a concise tailoring comparison outside the resume: retained, compressed/combined, and omitted evidence, with vacancy-based reasons for meaningful omissions.
- Cut or summarize only information that is less relevant to the specific vacancy; do not alter the comprehensive baseline to make a tailored output fit one page.
- Preserve proficiency qualifiers such as basic, introductory, and limited. Never turn exposure or personal use into professional experience.

## Document style and generator

- Preserve the established document style. Edit semantic content and use existing named styles; do not change page geometry, margins, typography, colors, spacing, indentation, numbering, or table layout for ordinary vacancy tailoring.
- Use AeoCurResumeBuilder/definitions/content.json for semantic content and AeoCurResumeBuilder/definitions/formatting.json for named styles and page layout.
- Generate DOCX with AeoCurResumeBuilder/. Create PDF from the generated DOCX only as part of the requested resume deliverable.
- The user reviews generated documents. Do not automatically render, extract text from, count elements in, or visually inspect generated DOCX/PDF files. If the user identifies a visual issue, fix the generator and regenerate.
- Do not patch generated OOXML manually as a substitute for editing semantic content and rebuilding.

## Skill-row layout

- Keep every skill category label concise and on a single line; never split a category name across multiple lines to preserve a long label.
- Keep the measured label column within 30% of the available content width so the values retain most of the row.
- Prefer shortening a category label over reducing the value text or widening the label column. Preserve the listed skills and technologies.
- The generator rejects explicit line breaks in labels and labels that exceed the width budget; auto-tests cover both constraints.

## Engineering

- Python 3.10+; standard library only unless a dependency is approved.
- Keep semantic content, formatting definitions, OOXML serialization, and package creation separate.
- Validate input schemas and references before generation, with actionable errors.
- Add tests for generator behavior, invalid inputs, OOXML relationships, numbering, bookmarks, hyperlinks, and embedded-font packaging. Do not add rendered-document checks or text/element-count assertions.
- Leave CI architecture and harness integration to a separate PR.
