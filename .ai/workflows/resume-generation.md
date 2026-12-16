# Resume generation

## Intake

1. Read the complete vacancy and identify responsibilities, project targets, qualifications and ATS terms.
2. Ask targeted questions about unclear, missing, partially evidenced or proficiency-dependent requirements before editing or generating.
3. Do not generate until the user answers or explicitly authorizes proceeding with documented gaps.

## Tailoring

1. Use the existing generator and authoritative baseline to prepare the complete professional-experience baseline for the vacancy.
2. Tailor the headline, summary, skills emphasis and role-specific wording according to the resume content and document policy.
3. Draft the summary as a role-specific value proposition:
   - Identify the target-relevant professional identity and specialization; include experience duration only when it adds useful, verified context.
   - Choose the strongest one or two documented proof points that match the vacancy's responsibilities or problems.
   - Connect those proof points to the contribution the candidate can make in the target role.
   - Synthesize the evidence into natural prose; do not turn the summary into a list of skills, tools, employers or achievements.
4. Review the summary independently before finalizing it. A reader should be able to answer, from the summary alone: what role the candidate fits, what evidence makes the fit credible, and what value the candidate can contribute. Confirm that each claim is supported by the baseline, that the wording is specific rather than generic, and that it does not merely repeat the skills rows or experience bullets.
5. Keep the summary concise, usually two or three sentences across one or two compact paragraphs. Use paragraph breaks when they improve the argument; do not force a fixed template or paragraph count. Rewrite any years-only opener, generic trait statement, empty "bring" list or disconnected capability inventory.
6. Compare a semantic inventory against the complete baseline and vacancy. Classify each material item as retained, compressed/combined or omitted; every meaningful omission needs a vacancy-based relevance reason.
7. Treat one page as optional. Do not remove relevant evidence merely to meet a page target.
8. Read the complete [layout] diagnostic from the generator and resolve every reported paragraph ID. Passing unit tests or converting DOCX to PDF does not prove skill rows are balanced.

## Delivery

- Deliver the generated resume in both DOCX and PDF.
- Include a concise tailoring report outside the resume: overall section/role structure, key content retained, wording compressed or combined, skills/technologies removed, roles/bullets omitted and reasons for meaningful omissions. State whether a one-page target was used and achieved; claim page count only when the generated PDF confirms it.
- Prepare a cover letter only when explicitly requested. It must contain only the letter body in ordinary Word paragraphs with untouched default Word settings: no title, contact block, address/date, subject, header/footer, tables, logos, decorative elements or separate signature block; do not customize fonts, margins or paragraph spacing.

## Build commands

Run from the repository root:

~~~sh
AeoCurResumeBuilder/build.sh
~~~

On Windows:

~~~bat
AeoCurResumeBuilder/build.bat
~~~

For explicit validation from the generator directory:

~~~sh
python3 verify.py
python3 -m unittest discover -s tests -v
python3 generate_resume.py
~~~
