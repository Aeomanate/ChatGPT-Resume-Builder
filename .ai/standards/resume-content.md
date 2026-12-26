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

## Summary

- The general baseline uses exactly three summary paragraphs.
- Paragraph 1 connects the candidate's professional identity and major career stages into one concise engineering story.
- Paragraph 2 makes the employer-facing hiring case through concrete, documented contributions, technical decisions, ownership and outcomes. Interpret the evidence; do not merely repeat role bullets or the skills list.
- Paragraph 3 states the candidate's long-term direction: growing toward Team Lead/Tech Lead or Software Architect, with broad knowledge of production systems and the ability to select effective solutions for customers. This is a stable part of the general resume, not vacancy-specific filler.
- A vacancy-tailored summary preserves the underlying career direction while adjusting its emphasis and relevance to the role.
- Always produce the strongest available summary as part of normal resume work; do not wait for the user to ask whether it could be better or to request another revision.
- Build the summary from the complete authoritative baseline, all available supporting user sources and corrections, and the current vacancy. Do not let the latest role, latest project or most recently edited paragraph dominate by default.
- Select evidence across the candidate's career that best differentiates the candidate for the target: scope/ownership, technical judgment, complexity, implementation/verification and measurable outcomes. Prefer a few complementary examples over a dense list of tools or repeated claims.
- Paragraph 1 must communicate the candidate's professional identity and coherent experience breadth, with exact commercial/C++ tenure distinctions where useful.
- Paragraph 2 must make the strongest evidence-based hiring case. Synthesize representative achievements across relevant roles; connect actions to technical problems and outcomes. Do not merely restate the newest role or copy experience bullets.
- Paragraph 3 must retain the candidate's stated long-term Team Lead/Tech Lead or Software Architect direction, broad production-systems knowledge and effective customer solutions. Vacancy emphasis may change, but the career direction must not be replaced with an invented aspiration.
- Before finalizing, compare the draft against the source evidence and full resume: check that it represents the candidate's strongest relevant strengths, includes complementary evidence where it improves the case, avoids over-weighting one employer, preserves qualifiers and metrics, and adds no unsupported claim.
- Make the best-supported editorial choices autonomously. Do not ask the user to choose between summary drafts or request confirmation when the evidence is sufficient. Ask only when a material factual ambiguity cannot be resolved from available sources; otherwise use conservative wording and proceed.
- Keep all three paragraphs factual and in the candidate's voice. Avoid generic self-praise, unsupported claims, exaggerated promises and empty marketing language; an evidence-based hiring case is required, not a sales slogan.
- Do not put vacancy-gap analysis, missing-qualification disclosures, apologies, defensive explanations or self-disqualifying commentary in the resume.
- Keep unsupported or partially supported criteria in the private tailoring analysis/report for the user, not in the resume. Do not invent or inflate experience; preserve factual accuracy and required proficiency qualifiers.
- The general baseline has no vacancy denominator and must not contain a vacancy keyword-coverage percentage or link.
- A vacancy-tailored resume may include a keyword-coverage percentage in its summary only when the active tailoring task explicitly requires it. Label it accurately and keep its calculation/evidence breakdown in the tailoring report.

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
- The general baseline uses the established 10 × 14-inch custom page size (14400 × 20160 twips). Preserve its page geometry during ordinary vacancy tailoring; do not substitute A4 or change dimensions to force a one-page layout.
- Keep every skill category label concise and on one line. Never split a category name to preserve a long label.
- Use a compact standard bullet glyph (`•`) rather than a heavy filled-circle glyph. Keep bullet marks visually subordinate to body text and use left-aligned list paragraphs so word spacing remains natural.
- Keep the measured label column within 30% of available content width. Prefer shortening a label over reducing value text or widening the column.
- Limit skill values to two visual lines. Do not require minimum final-line occupancy or cap single-line values by an arbitrary fill percentage. Natural wrapping is acceptable when it preserves readable content.
- Do not delete relevant bullets solely to improve row count or page count.

## Generated documents

- The user reviews generated documents. Before delivery, the resume-generation workflow requires a final factual/editorial and rendered-artifact QA pass on both DOCX and PDF; follow that workflow for the exact procedure.
- Do not patch generated OOXML manually as a substitute for editing semantic content and rebuilding.
- A visual or content issue identified during QA or by the user is corrected in the canonical semantic source or generator, then both formats are rebuilt and rechecked.
