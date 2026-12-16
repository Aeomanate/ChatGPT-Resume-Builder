# AeoCurResumeBuilder

A semantic, standard-library-only DOCX resume generator. It creates a new Word document from editable content and named styles; it does not load, clone, or patch an existing DOCX.

## Source of truth

- definitions/content.json is the authoritative, comprehensive professional-experience baseline and semantic paragraph order.
- definitions/formatting.json is the authoritative page, paragraph-style, run-style, numbering, table, and font configuration.
- definitions/assets/fonts/ contains the four Nunito Sans font faces used by the generator.

Keep the repository baseline complete and detailed; it is not optimized for one vacancy and has no fixed page target. Vacancy-specific output is relevance-first, and one page is an optional optimization target. It is valid to omit irrelevant skills, technologies, bullets, or entire roles from the generated copy while leaving the baseline untouched. For example, omit Python when it does not support the vacancy, and omit teaching roles when the position has no teaching, mentoring, coaching, or related people-development responsibilities. Compress and combine relevant evidence without distorting it. A single summary paragraph is optional, not preferred by default. Compare the result with the baseline and vacancy, classify retained/compressed/omitted material, and justify meaningful omissions.

## Pull-request stack

- All source, test, workflow, rule, agent-instruction, and documentation changes go through PRs; never commit directly to `main`.
- Stack focused PRs bottom-up: first to `main`, each next PR to the previous PR branch, with `resume-fit` always at the top.
- CI runs for every push and PR target, including intermediate stack branches. Merge lower PRs bottom-up only after their own checks pass; retest the next PR after its base advances.
- Before vacancy work, merge latest `main` and all lower stack branches into the existing `resume-fit` using merge commits; never rebase, reset, or force-push.
- Keep generic facts and reusable engineering changes below; keep vacancy-specific resume content on `resume-fit`. Retarget the top PR to `main` only after all lower PRs have merged.

## Vacancy-tailoring workflow

1. Read the vacancy and identify its responsibilities, project targets, required qualifications, and ATS terms.
2. Tailor headline, summary, skills emphasis, and role-specific wording for that vacancy. The summary must state both why the candidate fits and what concrete capabilities and outcomes they can contribute to the team; substantiate proposed contributions with experience rather than generic claims.
3. Prioritize experience and skills by relevance. Remove unrelated technologies and roles when they do not strengthen the application; teaching experience is optional and should be omitted when the target role has no teaching, mentoring, coaching, or related responsibilities.
4. Use one page when requested or strategically appropriate, but do not force it by deleting relevant evidence. A one-paragraph summary is only one possible layout choice.
5. Preserve accurate claims and proficiency qualifiers. Never invent experience or overstate proficiency.
6. Generate DOCX and PDF. Include a separate tailoring report listing retained, compressed/combined, and omitted content with reasons, plus whether the one-page target was achieved.
7. Prepare a concise cover letter only when explicitly requested. The cover letter is plain text in ordinary Word paragraphs with untouched default Word settings: no title/headline, name or contact block, address/date, subject line, header/footer, tables, logos, decorative styling, or separate signature block; include only the letter body and do not customize fonts, margins, or paragraph spacing.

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
- Skills use a borderless two-column Word table. The label column is measured from the embedded Nunito Sans glyph metrics; the value column uses the remaining page content width. The generator reports final-line occupancy for summary and experience paragraphs plus each complete skill-table row, rejects any final line below 50% of its available row width, and rejects single-line skill values above 90% of their value-cell width to preserve rendering headroom. For skill rows, the label and value cells are combined when they share the first visual line; related skill categories may be grouped into one row to avoid short, isolated entries.
- Hyperlinks and bookmarks are generated from semantic document metadata.
- Page geometry and margins are generated from named settings.
- Embedded TrueType fonts use OOXML font obfuscation, font keys, and matching package relationships.
- Preserve the established document style during ordinary vacancy tailoring.

## Input validation

Formatting and semantic input are validated before generation. Unsupported numbering levels, malformed list references, missing styles, invalid links, incomplete font definitions, and malformed page/style settings fail early with actionable errors.

Unit tests cover generator structures, input failures, OOXML relationships, numbering, bookmarks, hyperlinks, and embedded-font packaging. There are no rendered-document checks or extracted-text/element-count comparisons.
