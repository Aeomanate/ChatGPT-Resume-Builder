# Resume generation

## Intake and source review

1. Resolve the active target branch, PR and exact head. Follow the repository's complete mandatory reading order before editing.
2. Read the complete vacancy, not only its title or a short recruiter summary. Capture the role title, seniority, responsibilities, must-have qualifications, preferred qualifications, working context and explicit ATS terms. Use the vacancy text or a source link supplied by the user; do not reconstruct a missing vacancy from a PR title.
3. Read the full authoritative baseline at `AeoCurResumeBuilder/definitions/content.json`. A vacancy-tailored branch or previously generated document is comparison material, never a replacement for the complete baseline.
4. Read supporting user-provided sources available in the current project/session:
   - `My-additional-knowledge-out-of-resume.txt` for supplementary experience not yet represented in the baseline; preserve stated limits such as basic proficiency.
   - `AeoCurResumeBuilder/definitions/reference/cover-letter-examples.md` is the canonical, NDA-safe reference set for the candidate's voice, tone, motivations and preferred positioning. Read the complete file before drafting any cover letter. Select examples relevant to the vacancy and record which examples informed the draft. Use them as voice/positioning references; verify every factual claim against the authoritative baseline and supporting evidence.
   - Read `My-cover-letters.txt` when the original user attachment is available in the current project/session, to identify newer examples or corrections. The attachment is a source for review, never a repository copy target. Any material incorporated into repository content must be sanitized for client identity, client product names, internal project names, confidential identifiers and platform-brand references explicitly excluded by the user.
   - Read any newer user-provided resume notes or corrections that supersede these sources. Do not assume an attachment exists when it is not available.
5. Read `.ai/standards/resume-content.md` and this workflow. Inspect `formatting.json` and generator documentation/code only when layout, formatting or build behavior is in scope; ordinary tailoring changes semantic content only.
6. Build an evidence map from each material vacancy criterion to the exact supporting candidate evidence and its proficiency level. Mark each as direct, partial/adjacent, unsupported or unknown.
7. Ask targeted questions before editing/generating when a material requirement is unclear, only partially evidenced, or could change the keyword score, summary, skills or role selection. Ask about the exact missing fact and required depth (for example, professional vs personal use, duration, ownership, standard/version or proficiency). Do not ask for facts already established by the sources and do not turn aspirations into experience.
8. Do not generate until the user answers material questions or explicitly authorizes proceeding with the documented gaps. If the vacancy itself is missing or incomplete, request its full text or link first.

## Tailoring

1. Start from the complete general baseline. Never use a vacancy-tailored branch as the source for another vacancy.
2. Tailor the headline, summary, skills emphasis and role-specific wording according to the vacancy and resume-content standard.
3. Calculate vacancy keyword coverage using the exact criteria, weights and evidence scores defined in the [resume-content standard](../standards/resume-content.md). Keep a criterion-to-evidence table, category totals, unsupported/partial gaps and final percentage in the tailoring report.
4. Preserve the three-paragraph summary contract in the [resume-content standard](../standards/resume-content.md#summary). The standard owns paragraph purpose, long-term career direction and the optional keyword-coverage display rule; tailoring may adjust emphasis and wording but must not change the underlying direction.
5. Keep the hiring case evidence-based and in the candidate's established voice. Avoid empty marketing slogans, generic self-praise, unsupported claims and exaggerated promises; do not remove the employer-facing interpretation of documented evidence.
6. Keep gap analysis and unsupported/partial criterion details in the tailoring report, never in the resume. Do not invent or inflate qualifications; preserve proficiency qualifiers and resolve material ambiguity with the user before generation.
7. Compare a semantic inventory against the complete baseline and vacancy. Classify each meaningful item as retained, compressed/combined or omitted; every meaningful omission needs a vacancy-based reason. Identify adjacent omitted experience worth surfacing only when it is genuinely relevant.
8. Treat one page as optional. Never remove relevant evidence merely to meet a page target.
9. Read the complete layout diagnostic and resolve skill-table issues. Keep skill cells within two visual lines. Do not enforce artificial row-tail or single-line occupancy percentages; preserve all source-supported skill terms.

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

- Deliver the generated resume as a PDF. Do not paste raw resume text or attach the intermediate DOCX; provide DOCX only when the user explicitly requests it.
- Keep the tailoring report in the task artefacts as the detailed evidence record. Do not send a separate report by default; summarize or share it only when the user asks or when a specific decision requires it.
- Report the confirmed PDF page count and the mandatory QA outcome. Never infer page count from the DOCX or a previous build.
- Prepare a cover letter only when explicitly requested. Before drafting, read the complete canonical reference set at `AeoCurResumeBuilder/definitions/reference/cover-letter-examples.md`; record the specific examples consulted in the task's private tailoring report. Preserve the candidate's direct, personal voice and vacancy-appropriate motivation while keeping claims grounded in the baseline and evidence map. Never transfer vacancy-specific facts or claims from an example into a new application without independent support. If the canonical reference set is missing or inaccessible, stop cover-letter drafting and report the exact missing source.
- A cover letter must contain only the letter body in ordinary Word paragraphs with untouched default Word settings: no title, contact block, address/date, subject, header/footer, tables, logos, decorative elements or separate signature block; do not customize fonts, margins or paragraph spacing.

## Post-delivery correction checkpoint

After delivering a vacancy-tailored PDF, pause the resume workflow. Do not start another vacancy, create another tailored variant or silently modify the general baseline while the current result is awaiting the user's review.

When the user supplies corrections:

1. Classify each correction before editing:
   - **General factual update:** a durable fact about a role, dates, responsibilities, technologies, proficiency, metrics or education. Confirm source support, then update the complete general baseline through a focused PR to `dev`.
   - **Vacancy-specific correction:** emphasis, wording, skill selection, role/bullet inclusion or ordering that applies only to the current vacancy. Apply it only on the current vacancy branch; do not promote it into the general baseline.
   - **Global document preference:** a durable layout or presentation preference. Update its canonical standard/formatting owner through a focused PR only when the user clearly intends it to apply to future resumes.
2. If a correction's scope or factual meaning is ambiguous, ask one targeted question before changing content. Do not silently choose a baseline update or propagate vacancy-specific wording.
3. Rebuild DOCX and PDF internally after the corrections, then repeat the complete factual/editorial, package, hyperlink and rendered-page QA gate. Deliver the corrected PDF; provide DOCX only on explicit request.
4. Keep the current vacancy branch isolated. Do not use its tailored content as the source for another vacancy.

Start the next vacancy variant only after the user has supplied and the workflow has applied their corrections, or the user explicitly says to proceed without corrections. Before creating that next variant, merge any approved general-baseline update into `dev`, review the current `dev` state, then close the previous vacancy PR without merging and preserve its `resume-tailoring/*` branch. Create the new vacancy branch from the complete updated general baseline on `dev`, never from the previous tailored branch.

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
