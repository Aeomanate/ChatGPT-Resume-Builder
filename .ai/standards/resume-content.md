# Resume content and document policy

## Authoritative baseline

- AeoCurResumeBuilder/definitions/content.json is the authoritative source for the headline, summary, experience and skills.
- The baseline is a general software-engineering resume, not a game-development-only profile or vacancy-targeted version. Its positioning stays broad across product development, systems, tooling, automation and AI engineering.
- Keep the baseline detailed and preserve its general experience order. It has no fixed page target; never permanently trim it to fit one page.
- Use additional-knowledge notes as supporting evidence; they do not replace the semantic baseline.

## Evidence and confidentiality

- Do not invent employers, dates, job titles, seniority, technologies, proficiency, project scope, metrics, shipped products or outcomes.
- Preserve existing numerical claims unless the user explicitly requests a change.
- Preserve proficiency qualifiers such as basic, introductory and limited. Never turn exposure or personal use into professional experience.
- Treat client identity, client product names, internal project names and client-specific identifiers as confidential. Never include them in resume content, generated documents, examples, documentation, rules, commit messages, branch names, PR metadata, logs or test fixtures; describe the engagement generically.

## Vacancy relevance

- Tailored resumes are relevance-first. One page is an optional optimization target, not a mandatory rule.
- Remove genuinely irrelevant skills, technologies, bullets and even entire roles when they do not strengthen the application.
- Omit Python when the vacancy neither requires it nor benefits from it; omit teaching roles when the target has no teaching, mentoring, coaching or directly relevant people-development responsibilities.
- Keep the general experience order while adjusting detail and emphasis. For game-development vacancies, summarize systems work where appropriate; for systems/software vacancies, summarize game-development work where appropriate.
- Compress wording and merge related evidence without distorting retained claims or removing relevant metrics, responsibilities, technologies, qualifiers, contributions or outcomes.

## Summary quality

- The summary is a three-paragraph opening value proposition. Keep exactly three distinct paragraphs in this order; do not merge them or add a fourth summary paragraph.
- Paragraph 1 — **Who I am:** state the candidate's professional identity, target-relevant specialization and verified experience level/duration where useful. Lead with the role identity, not a generic adjective or a bare years-of-experience claim.
- Paragraph 2 — **Why hire me:** connect the strongest one or two documented proof points to the vacancy's main needs and state the concrete contribution those experiences enable. Include the calculated vacancy keyword-coverage percentage in this paragraph, clearly labelled as keyword coverage.
- Paragraph 3 — **Skills and adjacent experience:** summarize the most relevant skill groups in natural prose without reproducing the skills section. Briefly mention selected roles or experience omitted/compressed elsewhere when they provide transferable value for plausible adjacent or future assignments; explain the relevance rather than restoring a full career chronology.
- Keep the three paragraphs concise, readable and vacancy-specific. The summary must complement—not duplicate—the skills rows and experience bullets.
- Select evidence by strength and relevance: prefer demonstrated ownership, scope, outcomes and technical problems solved. A claim must be supported by the baseline or corroborated supporting material, with its original proficiency qualifier.
- Do not invent generic traits, clichés, self-praise, unsupported claims, tool inventories or empty phrases such as "bring [list of skills]". Do not copy vacancy wording as if it were candidate evidence.
- The third paragraph is not a dumping ground for every omitted item. Mention only adjacent experience that could credibly broaden the candidate's usefulness; keep unrelated omissions in the tailoring report with reasons.

## Vacancy keyword coverage

- The percentage is a transparent, evidence-based coverage estimate, not an ATS score, overall suitability rating, hiring probability or claim that the candidate meets every requirement.
- Extract distinct, material criteria from the vacancy and group duplicates and equivalent terms so the same requirement is not counted more than once. Include required qualifications, core responsibilities and preferred qualifications; exclude generic wording and incidental company language.
- Weight each must-have qualification at 2 points, each core responsibility at 1.5 points and each preferred qualification at 1 point.
- Score each criterion as 1.0 when directly supported by documented experience or a well-established equivalent term, 0.5 when only partially supported by adjacent evidence, and 0 when unsupported or unknown. Do not count a keyword merely because it appears in a source; evidence must support the underlying capability.
- Calculate: earned weighted points divided by total possible weighted points, multiplied by 100; round to the nearest whole percent. Preserve the category breakdown and evidence/gap mapping in the tailoring report.
- Keep the percentage consistent between the summary and tailoring report. Explain material gaps separately; a high coverage percentage must not conceal a missing mandatory requirement.
- If the vacancy does not distinguish must-have, responsibility and preferred criteria, classify conservatively from its wording. Ask the user when a material classification or evidence level cannot be resolved from available sources.

## Document style and layout

- Preserve the established document style. Ordinary vacancy tailoring edits semantic content and uses existing named styles; it does not change page geometry, margins, typography, colors, spacing, indentation, numbering or table layout.
- Use AeoCurResumeBuilder/definitions/content.json for semantic content and AeoCurResumeBuilder/definitions/formatting.json for named styles and page layout.
- Keep every skill category label concise and on one line. Never split a category name to preserve a long label.
- Keep the measured label column within 30% of available content width. Prefer shortening a label over reducing value text or widening the column.
- Reject skill-table rows whose final visual line occupies less than 50% of the complete row width; when label and value share the first line, measure both cells together. Apply the same 50% minimum to final lines of headline, summary, experience headings, bullets and education paragraphs.
- Reject single-line skill values occupying more than 90% of the available value-column width to preserve rendering headroom. Shorten redundant wording while preserving relevant technologies and proficiency qualifiers; do not widen columns or reduce font size.
- When a final line is sparse, regroup related skill terms within a row or compact the paragraph without filler, font reduction, page-geometry changes or column widening. Add a separate skill row only for a meaningful category.
- Do not delete relevant bullets solely to improve row count.

## Generated documents

- The user reviews generated documents. Do not automatically render, extract text from, count elements in or visually inspect generated DOCX/PDF files.
- Do not patch generated OOXML manually as a substitute for editing semantic content and rebuilding.
- A visual issue identified by the user is corrected in the generator, then the document is regenerated.
## Document style and layout

- Preserve the established document style. Ordinary vacancy tailoring edits semantic content and uses existing named styles; it does not change page geometry, margins, typography, colors, spacing, indentation, numbering or table layout.
- Use AeoCurResumeBuilder/definitions/content.json for semantic content and AeoCurResumeBuilder/definitions/formatting.json for named styles and page layout.
- Keep every skill category label concise and on one line. Never split a category name to preserve a long label.
- Keep the measured label column within 30% of available content width. Prefer shortening a label over reducing value text or widening the column.
- Reject skill-table rows whose final visual line occupies less than 50% of the complete row width; when label and value share the first line, measure both cells together. Apply the same 50% minimum to final lines of headline, summary, experience headings, bullets and education paragraphs.
- Reject single-line skill values occupying more than 90% of the available value-column width to preserve rendering headroom. Shorten redundant wording while preserving relevant technologies and proficiency qualifiers; do not widen columns or reduce font size.
- When a final line is sparse, regroup related skill terms within a row or compact the paragraph without filler, font reduction, page-geometry changes or column widening. Add a separate skill row only for a meaningful category.
- Do not delete relevant bullets solely to improve row count.

## Generated documents

- The user reviews generated documents. Do not automatically render, extract text from, count elements in or visually inspect generated DOCX/PDF files.
- Do not patch generated OOXML manually as a substitute for editing semantic content and rebuilding.
- A visual issue identified by the user is corrected in the generator, then the document is regenerated.
