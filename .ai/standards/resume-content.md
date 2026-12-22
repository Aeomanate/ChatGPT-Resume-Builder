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
- Paragraph 2 — **Why hire me:** connect the strongest one or two documented proof points to the role's main needs and state the concrete contribution those experiences enable. Include a calculated vacancy keyword-coverage percentage only for vacancy-tailored resumes; the general baseline has no vacancy denominator and must not include a percentage or link.
- Paragraph 3 — **Skills, adjacent experience and career direction:** summarize the most relevant skill groups in natural prose without reproducing the skills section. Briefly mention selected roles or experience omitted/compressed elsewhere when they provide transferable value for plausible adjacent or future assignments; explain the relevance rather than restoring a full career chronology. When the candidate has a stated career-direction preference, this paragraph must also contain one concise, positive sentence expressing it. For this baseline, communicate interest in long-term engineering work, learning how different teams design, evolve and operate production-scale systems, and gradually taking greater technical ownership toward Lead Engineer or Software Architect responsibilities. Present this strictly as a goal, never as experience or authority already held; do not mention fear of layoffs or job insecurity.
- Keep the three paragraphs concise, readable and vacancy-specific. The summary must complement—not duplicate—the skills rows and experience bullets.
- Select evidence by strength and relevance: prefer demonstrated ownership, scope, outcomes and technical problems solved. A claim must be supported by the baseline or corroborated supporting material, with its original proficiency qualifier.
- Do not invent generic traits, clichés, self-praise, unsupported claims, tool inventories or empty phrases such as "bring [list of skills]". Do not copy vacancy wording as if it were candidate evidence.
- Treat the resume as a marketing document whose purpose is to persuade the employer to interview and hire the candidate. Use confident, positive, role-specific language that leads with demonstrated value.
- Never put vacancy-gap analysis, missing-qualification disclosures, apologies, defensive explanations or self-disqualifying commentary in the resume. Examples to reject include "6+ years of C++ and regulated-medical experience remain gaps", "I do not meet the experience requirement" and "I lack direct industry experience".
- Keep unsupported or partially supported criteria in the private tailoring analysis/report for the user, not in the resume. In the resume, select the strongest relevant evidence and credible transferable value; omit a weakness rather than advertising it when no truthful positive framing exists.
- This is not permission to fabricate or inflate experience. Preserve factual accuracy and required proficiency qualifiers; never convert partial exposure into professional expertise. If a material evidence gap needs clarification, resolve it with the user before generation rather than disclosing it as a resume sentence.
- For vacancy-tailored resumes, label the percentage as keyword coverage. The general baseline has no vacancy-derived percentage or link. Never append a caveat listing unmet requirements or frame a percentage as a reason not to hire the candidate.
- The third paragraph is not a dumping ground for every omitted item. Mention only adjacent experience that could credibly broaden the candidate's usefulness; keep unrelated omissions in the tailoring report with reasons.

## Vacancy keyword coverage

- This calculation applies only to vacancy-tailored resumes. The general baseline has no vacancy or reference profile; do not calculate or display a percentage or link.

- The percentage is a transparent, evidence-based coverage estimate, not an ATS score, overall suitability rating, hiring probability or claim that the candidate meets every requirement.
- Extract distinct, material criteria from the vacancy and group duplicates and equivalent terms so the same requirement is not counted more than once. Include required qualifications, core responsibilities and preferred qualifications; exclude generic wording and incidental company language.
- Weight each must-have qualification at 2 points, each core responsibility at 1.5 points and each preferred qualification at 1 point.
- Score each criterion as 1.0 when directly supported by documented experience or a well-established equivalent term, 0.5 when only partially supported by adjacent evidence, and 0 when unsupported or unknown. Do not count a keyword merely because it appears in a source; evidence must support the underlying capability.
- Calculate: earned weighted points divided by total possible weighted points, multiplied by 100; round to the nearest whole percent. Preserve the category breakdown and evidence/gap mapping in the tailoring report.
- Keep the percentage consistent between the summary and tailoring report. Explain material gaps separately; a high coverage percentage must not conceal a missing mandatory requirement.
- For vacancy-tailored resumes, make the keyword-coverage percentage itself a clickable hyperlink to the canonical calculation paragraph: `https://github.com/Aeomanate/ChatGPT-Resume-Builder/blob/main/.ai/standards/resume-content.md#vacancy-keyword-coverage`. In the semantic content, put the URL in the percentage run's `link` field; do not link the whole paragraph or use a generic rules landing page.
- If the vacancy does not distinguish must-have, responsibility and preferred criteria, classify conservatively from its wording. Ask the user when a material classification or evidence level cannot be resolved from available sources.

## Document style and layout

- Preserve the established document style. Ordinary vacancy tailoring edits semantic content and uses existing named styles; it does not change page geometry, margins, typography, colors, spacing, indentation, numbering or table layout.
- Use AeoCurResumeBuilder/definitions/content.json for semantic content and AeoCurResumeBuilder/definitions/formatting.json for named styles and page layout.
- The general baseline uses A4 page geometry and the original source margins. Do not change it to a large custom page to force one page.
- Keep every skill category label concise and on one line. Never split a category name to preserve a long label.
- Keep the measured label column within 30% of available content width. Prefer shortening a label over reducing value text or widening the column.
- Reject skill-table rows whose final visual line occupies 50% or less of the complete row width; when label and value share the first line, measure both cells together. Enforce this for general and vacancy-tailored builds. Do not apply final-line fill thresholds to headlines, summary paragraphs, experience headings, bullets or education.
- Prefer one-line skill cells and reject any skill cell that wraps beyond two visual lines. Use compact 1.0 line spacing for skill cells. Reject single-line skill values occupying more than 90% of the available value-column width to preserve rendering headroom. Shorten redundant wording while preserving relevant technologies and proficiency qualifiers; do not widen columns or reduce font size.
- When a final line is sparse, regroup related skill terms within a row or compact the paragraph without filler, font reduction, page-geometry changes or column widening. Add a separate skill row only for a meaningful category.
- Do not delete relevant bullets solely to improve row count or page count.

## Generated documents

- The user reviews generated documents. Before delivery, the resume-generation workflow requires a final content, marketing and rendered-artifact QA pass on both DOCX and PDF; follow that workflow for the exact procedure.
- Do not patch generated OOXML manually as a substitute for editing semantic content and rebuilding.
- A visual or content issue identified during QA or by the user is corrected in the canonical semantic source or generator, then both formats are rebuilt and rechecked.
