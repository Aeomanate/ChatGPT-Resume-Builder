# Project Instructions for AI Agents

## Required workflow

1. For every vacancy, inspect the complete vacancy and ask targeted questions about unclear, missing, partially evidenced, or proficiency-dependent requirements before editing or generating. Do not generate until the user answers or explicitly authorizes proceeding with documented gaps.


1. Read this repository and its instructions before preparing a resume.
2. Use the provided vacancy to tailor the complete professional-experience baseline through the existing generator.
3. Prepare a cover letter only when explicitly requested. Keep it concise, grounded in documented experience, and in the user's direct style. The cover letter must be plain body text in ordinary Word paragraphs using untouched default Word document settings. Do not add a title/headline, name or contact block, address/date block, subject line, header/footer, tables, logos, decorative elements, or a separate signature block; include only the letter text. Do not customize fonts, margins, paragraph spacing, or other Word defaults.
4. Deliver the generated resume in both DOCX and PDF. Deliver a cover letter separately only when requested.

## Pull-request stack and integration

- All changes to source, tests, CI workflows, repository rules, agent instructions, and project documentation must be made on a branch and delivered through a pull request. Never commit these changes directly to `main`.
- Stack focused PRs bottom-up. The first PR targets `main`; each subsequent PR targets the immediately preceding lower PR branch. Keep the active `resume-fit` branch at the top.
- CI must run on every push and every pull request, including PRs targeting intermediate stack branches. Never use a workflow to delete branches or mutate repository refs.
- Merge lower PRs into `main` from the bottom upward, only after each lower PR's own checks pass. Rerun the next PR's checks after its base advances.
- Before vacancy work, merge the latest `main` and every lower stack branch into the existing `resume-fit` branch using merge commits. Never rebase, reset, or force-push.
- Keep generic experience facts and reusable engineering changes in lower PRs; keep vacancy-specific resume content on `resume-fit`.
- After all lower PRs are merged, retarget the top `resume-fit` PR to `main`. Merge it only after its own checks pass.
- Do not delete or recreate the ongoing `resume-fit` branch between vacancies. Reuse it and keep it synchronized with the complete lower stack.

## Complete experience baseline

- AeoCurResumeBuilder/definitions/content.json is the authoritative source for resume content, including the headline, summary, experience, and skills.
- The baseline is a general software-engineering resume, not a game-development-only profile or a vacancy-targeted version. Keep its positioning broad across product development, systems, tooling, automation, and AI engineering.
- Keep the baseline detailed and preserve its general experience order. Never permanently trim the baseline to fit one page.
- **Tailored resumes are relevance-first.** For a specific vacancy, one page is an optional optimization target, not a mandatory rule. When the user requests one page or the vacancy makes brevity appropriate, remove genuinely irrelevant skills, technologies, bullets, and even entire roles; do not preserve material merely because it exists in the baseline.
- Examples: omit Python from the headline, skills, and role stacks when the vacancy neither requires it nor benefits from it; omit teaching roles when the target position has no teaching, mentoring, coaching, or directly relevant people-development responsibilities. Keep teaching when it provides evidence relevant to the vacancy.
- Compress wording and merge related evidence where useful, but never distort retained claims, inflate proficiency, or remove a relevant metric, responsibility, technology, qualifier, contribution, or outcome. A single summary paragraph is one layout option, not a default or requirement; use multiple paragraphs when they communicate the target fit more clearly.
- Before and after tailoring, compare a semantic inventory against the complete baseline and vacancy. Classify each material item as retained, compressed/combined, or omitted; every omission must have a vacancy-based relevance reason. Treat accidental loss of relevant evidence as a regression, but do not restore intentionally omitted irrelevant material.
- Do not delete relevant bullets solely to improve row count. Remove or merge bullets only when the remaining resume still presents the strongest relevant evidence clearly.
- Use the supplied additional-knowledge notes as evidence for relevant details; do not invent employers, dates, job titles, seniority, technologies, proficiency, project scope, metrics, shipped products, or outcomes. Preserve existing numerical claims unless the user explicitly requests a change.
- Treat client identity, client product names, internal project names, and client-specific identifiers as confidential. Never include them in resume content, generated documents, examples, documentation, rules, commit messages, branch names, PR metadata, logs, or test fixtures. Describe the engagement generically.

## Vacancy-specific tailoring

- When tailoring, remove irrelevant segments from the general baseline headline and adjust the remaining emphasis to the vacancy. Do not replace the comprehensive baseline headline with a vacancy-specific title.
- Keep the general experience order while adjusting the amount of detail and emphasis.
- For game-development vacancies, summarize SoftServe where appropriate and emphasize game-development work.
- For systems/software vacancies, summarize game-development work where appropriate and emphasize SoftServe.
- Identify responsibilities, project targets, qualifications, and ATS terms before editing. Preserve relevant terms and verify the final content against the vacancy.
- **Make every tailored summary contribution-focused.** It must explain both why the candidate fits the vacancy and what concrete value they can bring to the team. Lead with relevant capabilities and likely contributions, then substantiate them with evidence from the candidate's experience. Do not merely restate years of experience, technologies, or personal traits. Use multiple paragraphs when needed to make fit and contribution clear.
- One-page optimization may remove low-relevance material, including whole teaching or technical roles, unrelated technologies, and secondary project details. Keep the baseline untouched; make these cuts only in the vacancy-specific generated copy.
- Do not assume every listed skill belongs in every resume. Include only skills supported by the vacancy or that materially strengthen the application; retain accurate proficiency qualifiers.
- Every generated resume must be accompanied by a concise tailoring report (outside the resume document): overall section/role structure, key content retained, wording compressed or combined, skills/technologies removed, roles/bullets omitted, and a short reason for each meaningful omission. State whether the one-page target was used and whether it was achieved. Do not claim a page count unless the generated PDF confirms it.
- Preserve proficiency qualifiers such as basic, introductory, and limited. Never turn exposure or personal use into professional experience.

## Document style and generator

- Preserve the established document style. Edit semantic content and use existing named styles; do not change page geometry, margins, typography, colors, spacing, indentation, numbering, or table layout for ordinary vacancy tailoring.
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
