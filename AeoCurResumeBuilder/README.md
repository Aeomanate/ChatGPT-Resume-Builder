# AeoCurResumeBuilder

A semantic, standard-library-only DOCX resume generator. It creates a new Word document from editable content and named styles; it does not load, clone, or patch an existing DOCX.

## Source of truth

- definitions/content.json is the authoritative, comprehensive professional-experience baseline and semantic paragraph order.
- definitions/formatting.json is the authoritative page, paragraph-style, run-style, numbering, table, and font configuration.
- definitions/assets/fonts/ contains the four Nunito Sans font faces used by the generator.

Keep the repository baseline complete and detailed. It is not optimized for one vacancy and has no fixed page target. The general summary should cover professional scope, team contribution, and evidence-backed soft skills such as proactive ownership, initiative, adaptability, clear communication, feedback receptiveness, and international/multicultural collaboration. A third summary row may be added only to a vacancy-specific copy for the candidate's short motivation/expectations and an evidence-based fit estimate; never store vacancy-specific words, cuts, scores, or expectations in the baseline.

## Pull-request stack

- All changes to source, tests, workflows, rules, agent instructions, and documentation go through pull requests; never commit them directly to `main`.
- Stack focused PRs bottom-up: the first targets `main`, each subsequent PR targets the preceding PR branch, and the active `resume-fit` branch stays at the top.
- Run CI on every push and every PR target branch, including stacked PRs. Merge lower PRs into `main` only after their own checks pass, bottom-up; then retest the next PR.
- Before vacancy work and before generating a resume, merge the latest `main` and all lower stack branches into the existing `resume-fit` branch using merge commits. Never rebase, reset, or force-push it.
- Keep generic facts in the baseline and vacancy-specific edits on `resume-fit`. After lower PRs merge, retarget the top PR to `main`; do not merge it until all lower changes and its own checks are green.

## Vacancy-tailoring workflow

1. Read the full vacancy and identify responsibilities, project targets, required qualifications, and ATS terms.
2. For every vacancy, ask the user targeted questions about unclear, missing, partially evidenced, or proficiency-dependent requirements before editing or generating. This checkpoint is mandatory even for apparently straightforward vacancies. Record answers and keep unconfirmed requirements marked as gaps; do not generate until the user answers or explicitly authorizes proceeding with those gaps.
3. Add newly confirmed transferable experience to the general baseline. Keep vacancy-specific wording, cuts, motivation, and fit estimates only in the tailored copy.
4. Tailor headline, summary, skills emphasis, and role-specific wording for that vacancy. The summary must explain both candidate fit and concrete team contribution, backed by evidence. A third row may briefly state the candidate's motivation/expectations and a transparent weighted fit estimate; it belongs only in the vacancy-specific copy and is not a hiring probability.
5. Preserve the general experience order. Summarize SoftServe for game-development roles where appropriate; summarize game-development experience for systems/software roles where appropriate.
6. Keep relevant evidence and terminology. Do not invent experience or overstate proficiency.
7. Generate DOCX. Create PDF from the generated DOCX for the requested deliverable.
8. Prepare a concise cover letter only when explicitly requested.

## Build

Python 3.10+; no third-party dependencies.

- Windows: run build.bat.
- Linux/macOS: run ./build.sh.
- Output: output/resume.docx.

The build runs unit tests and generates the DOCX. The user reviews generated documents. Do not automatically render, extract text from, count elements in, or visually inspect generated DOCX/PDF files. If the user identifies a visual issue, adjust the generator and rebuild.

## Semantic content

Each paragraph has a stable ID, semantic kind, and named paragraph style. Ordinary paragraphs contain ordered inline runs; skill rows store label and value runs separately. Text runs refer to named character styles; tabs and line breaks are explicit elements; hyperlinks store their destination; list items identify a semantic list group and supported numbering level.

Edit ordinary paragraph text in runs[].text and skill text in label[].text or value[].text. Do not edit formatting definitions for ordinary vacancy tailoring. Add a paragraph only when needed to represent relevant evidence, using existing or deliberately defined semantic and named styles.

## Design rules

- Content and formatting are independent inputs.
- Paragraph styles own spacing, alignment, indentation, and keep-with-next behavior.
- Character styles own font, size, color, bold, italic, and underline.
- Lists are real Word numbering paragraphs, not typed bullet glyphs.
- Skills use a borderless two-column Word table. The label column is measured from the embedded Nunito Sans glyph metrics; the value column uses the remaining page content width.
- Hyperlinks and bookmarks are generated from semantic document metadata.
- Page geometry and margins are generated from named settings.
- Embedded TrueType fonts use OOXML font obfuscation, font keys, and matching package relationships.
- Preserve the established document style during ordinary vacancy tailoring.

## Input validation

Formatting and semantic input are validated before generation. Unsupported numbering levels, malformed list references, missing styles, invalid links, incomplete font definitions, and malformed page/style settings fail early with actionable errors.

Unit tests cover generator structures, input failures, OOXML relationships, numbering, bookmarks, hyperlinks, and embedded-font packaging. There are no rendered-document checks or extracted-text/element-count comparisons.
