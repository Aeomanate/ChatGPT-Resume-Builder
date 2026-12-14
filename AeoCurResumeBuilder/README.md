# AeoCurResumeBuilder

A semantic, standard-library-only DOCX resume generator. It creates a new Word document from editable content and named styles; it does not load, clone, or patch an existing DOCX.

## Source of truth

- definitions/content.json is the authoritative, comprehensive professional-experience baseline and semantic paragraph order.
- definitions/formatting.json is the authoritative page, paragraph-style, run-style, numbering, table, and font configuration.
- definitions/assets/fonts/ contains the four Nunito Sans font faces used by the generator.

Keep the repository content complete and detailed. It is not optimized for one vacancy and has no fixed page target. Compress wording, not content: preserve every distinct skill, qualifier, responsibility, contribution, metric, and outcome. Merge related statements only when all source claims remain explicit; verify a before/after semantic inventory and restore any omitted detail.

## Vacancy-tailoring workflow

1. Read the vacancy and identify its responsibilities, project targets, required qualifications, and ATS terms.
2. Tailor headline, summary, skills emphasis, and role-specific wording for that vacancy.
3. Preserve the general experience order. Summarize SoftServe for game-development roles where appropriate; summarize game-development experience for systems/software roles where appropriate.
4. Keep relevant evidence and terminology. Do not invent experience or overstate proficiency.
5. Generate DOCX. Create PDF from the generated DOCX for the requested deliverable.
6. Prepare a concise cover letter only when explicitly requested.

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
- Paragraph styles own spacing, alignment, indentation, and keep-with-next behavior. Global paragraph spacing below content is zero (`after: 0`) for every paragraph style; intentional spacing above sections remains controlled by `before`.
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
