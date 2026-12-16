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

- Treat the summary as the resume's opening value proposition for the target role, not as a profile label, chronological career recap or compressed skills list.
- Open with a clear professional identity and the specialization most relevant to the vacancy. Years of experience may support the positioning when accurate and useful, but must not be the whole opening message.
- Select only the strongest one or two evidence points from the experience section. Prefer concrete scope, ownership, results or technical problems solved when documented; connect that evidence to what the vacancy needs.
- Make the candidate's likely contribution explicit and specific to the role. Explain what the demonstrated experience enables the candidate to deliver rather than appending a list of capabilities.
- Write natural, confident, complete prose. Avoid generic traits, clichés, self-praise, unsupported claims, tool inventories, empty phrases such as "bring [list of skills]", and wording copied from the skills section or experience bullets.
- Keep the summary concise, usually two or three sentences across one or two compact paragraphs. Choose paragraph breaks for clarity; neither a single paragraph nor a fixed sentence count is mandatory.
- Every tailored summary must explain both why the candidate fits and what concrete value they can bring, supported by experience rather than generic traits.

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
