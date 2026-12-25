# Resume generation

## Intake and source review

1. Resolve the active target branch, PR and exact head. Follow the repository's complete mandatory reading order before editing.
2. Read the complete vacancy, not only its title or a short recruiter summary. Capture the role title, seniority, responsibilities, must-have qualifications, preferred qualifications, working context and explicit ATS terms. Use the vacancy text or a source link supplied by the user; do not reconstruct a missing vacancy from a PR title.
3. Read the full authoritative baseline at `AeoCurResumeBuilder/definitions/content.json`. A vacancy-tailored branch or previously generated document is comparison material, never a replacement for the complete baseline.
4. Read supporting user-provided sources available in the current project/session:
   - `My-additional-knowledge-out-of-resume.txt` for supplementary experience not yet represented in the baseline; preserve stated limits such as basic proficiency.
   - `My-cover-letters.txt` for the candidate's motivations, preferred positioning and additional self-reported context. Treat aspirations and self-assessments as context, not proof of professional proficiency unless independently supported.
   - Read any newer user-provided resume notes or corrections that supersede these sources. Do not assume an attachment exists when it is not available.
5. Read `.ai/standards/resume-content.md` and this workflow. Inspect `formatting.json` and generator documentation/code only when layout, formatting or build behavior is in scope; ordinary tailoring changes semantic content only.
6. Build an evidence map from each material vacancy criterion to the exact supporting candidate evidence and its proficiency level. Mark each as direct, partial/adjacent, unsupported or unknown.
7. Ask targeted questions before editing/generating when a material requirement is unclear, only partially evidenced, or could change the keyword score, summary, skills or role selection. Ask about the exact missing fact and required depth (for example, professional vs personal use, duration, ownership, standard/version or proficiency). Do not ask for facts already established by the sources and do not turn aspirations into experience.
8. Do not generate until the user answers material questions or explicitly authorizes proceeding with the documented gaps. If the vacancy itself is missing or incomplete, request its full text or link first.

## Tailoring

1. Start from the complete general baseline. Never use a vacancy-tailored branch as the source for another vacancy.
2. Tailor the headline, summary, skills emphasis and role-specific wording according to the vacancy and resume-content standard.
3. Calculate vacancy keyword coverage using the exact criteria, weights and evidence scores defined in the [resume-content standard](../standards/resume-content.md). Keep a criterion-to-evidence table, category totals, unsupported/partial gaps and final percentage in the tailoring report.
4. Synthesize the strongest available three-paragraph summary automatically, using the complete baseline, all available supporting user sources/corrections and the vacancy. Follow the [resume-content standard](../standards/resume-content.md#summary); do not wait for the user to ask for a stronger version or choose between drafts.
   - Review evidence across all relevant roles and independent projects. Select complementary examples that show professional breadth, ownership, technical judgment, implementation/verification and measurable impact; do not default to the latest role or most recently edited wording.
   - Make paragraph 1 a coherent professional identity and experience story; paragraph 2 the strongest evidence-based employer case; paragraph 3 the user's established Team Lead/Tech Lead/Architect direction and production/customer focus.
   - Compare the draft against the full source inventory and resume before finalizing. Check relevance, differentiation, balance across roles, factual accuracy, qualifiers, metrics and redundancy.
   - Make editorial choices autonomously when the evidence is sufficient. Do not ask for preference/approval on summary wording; ask only about material factual ambiguity that cannot be resolved from available sources. If a fact remains uncertain and is not essential, omit it or use conservative wording and continue.
5. Keep the hiring case evidence-based and in the candidate's established voice. Avoid empty marketing slogans, generic self-praise, unsupported claims and exaggerated promises; do not remove the employer-facing interpretation of documented evidence.
7. Keep gap analysis and unsupported/partial criterion details in the tailoring report, never in the resume. Do not invent or inflate qualifications; preserve proficiency qualifiers and resolve material ambiguity with the user before generation.
8. Compare a semantic inventory against the complete baseline and vacancy. Classify each meaningful item as retained, compressed/combined or omitted; every meaningful omission needs a vacancy-based reason. Identify adjacent omitted experience worth surfacing only when it is genuinely relevant.
9. Treat one page as optional. Never remove relevant evidence merely to meet a page target.
10. Read the complete layout diagnostic and resolve skill-table issues. Keep skill cells within two visual lines. Do not enforce artificial row-tail or single-line occupancy percentages; preserve all source-supported skill terms.

## Final artifact QA (mandatory before delivery)

Run this gate after the final build and before sending any resume files or claiming the result is ready. It applies to both general and vacancy-tailored resumes.

1. Inspect the generated DOCX and PDF, not only the semantic JSON or build log. Extract DOCX text/structure to confirm content and ordering; render the PDF and inspect every page at normal reading size. When DOCX rendering is available, compare its rendered pages with the delivered PDF.
2. Cross-check both formats against the final semantic content: no missing, duplicated, truncated or stale paragraphs; correct dates, titles, metrics, links, section order and proficiency qualifiers. Verify any vacancy keyword-coverage link and visible percentage.
3. Perform a factual and editorial review of the complete document: headline, summary, every skill row, every experience bullet and education. Reject unsupported claims, internal notes, placeholders, keyword stuffing, awkward fragments, duplicated claims and wording that distorts the candidate's actual experience. In the summary, reject selling/marketing framing, persuasion language and generic self-praise.
4. Review skill claims as actual competencies, not labels or keyword lists. Keep basic/introductory qualifiers where relevant; remove generic claims that are unsupported or too broad.
5. Inspect every rendered page for clipping, overflow, broken links, awkward wrapping, crowded rows, inconsistent bullets, isolated headings, orphaned role headings, bad page breaks, excessive blank space and inconsistent typography. Skill values must remain within two visual lines; follow the layout limits in the resume-content standard. Page count is descriptive, not a quality score; a two-page general resume is not a defect.
6. If any issue is found, fix the canonical semantic content or generator/layout source, rebuild both formats and repeat the complete QA gate. Do not patch generated OOXML as a shortcut.
7. Include a short QA result in the handoff: both formats inspected, PDF page count, material issues found and whether they were resolved. Do not claim checks that were skipped.

## Delivery

- Deliver the generated resume in both DOCX and PDF.
- Include a concise tailoring report outside the resume: overall section/role structure; keyword-coverage percentage and weighted criterion breakdown; strongest matched evidence and material gaps; content retained; wording compressed or combined; skills/technologies removed; roles/bullets omitted and reasons; and any adjacent experience surfaced in the summary. State whether a one-page target was explicitly used; claim page count only when the generated PDF confirms it.
- Prepare a cover letter only when explicitly requested. It must contain only the letter body in ordinary Word paragraphs with untouched default Word settings: no title, contact block, address/date, subject, header/footer, tables, logos, decorative elements or separate signature block; do not customize fonts, margins or paragraph spacing.

## Build commands

Run from the repository root:

~~~sh
AeoCurResumeBuilder/build.sh
~~~

For explicit validation from the generator directory:

~~~sh
python3 verify.py
python3 -m unittest discover -s tests -v
python3 generate_resume.py
~~~
