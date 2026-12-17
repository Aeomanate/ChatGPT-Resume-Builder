# AeoCurResumeBuilder

A standard-library-only DOCX generator that creates a new OOXML document from semantic content and named styles. It does not load, clone or patch an existing DOCX.

## Inputs

- definitions/content.json: stable paragraph IDs, semantic kinds, ordered inline runs, skill label/value runs, tabs, line breaks, links, bookmarks and list groups.
- definitions/formatting.json: page geometry, paragraph styles, character styles, numbering, tables and font configuration.
- definitions/assets/fonts/: the four embedded Nunito Sans TrueType faces and their glyph metrics.

## Build and validation

Run from this directory:

- python3 verify.py validates semantic content and formatting definitions without inspecting generated documents.
- python3 -m unittest discover -s tests -v runs generator tests.
- python3 generate_resume.py builds the DOCX and emits layout diagnostics.
- python3 generate_resume.py --strict-layout enables strict vacancy-layout constraints.

The repository-level build scripts run tests before generating the DOCX. The user reviews generated documents; the generator and CI do not render them, extract their text, count their elements or perform visual/page-count checks.

## Engineering boundaries

- Python 3.10+; standard library only unless a dependency is approved.
- Keep semantic content, formatting definitions, OOXML serialization and package creation separate.
- Validate input schemas and references before generation, with actionable errors.
- Tests cover generator behavior, invalid inputs, OOXML relationships, numbering, bookmarks, hyperlinks and embedded-font packaging. Do not add rendered-document checks or text/element-count assertions.

## Generator design

- Content and formatting are independent inputs.
- Paragraph styles own spacing, alignment, indentation and keep-with-next behavior.
- Character styles own font, size, color, bold, italic and underline.
- Lists are real Word numbering paragraphs, not typed bullet glyphs.
- Skills use a borderless two-column Word table. The label column is measured from embedded Nunito Sans glyph metrics; the value column uses the remaining content width.
- Layout diagnostics report final-line occupancy for summary and experience paragraphs plus complete skill-table rows. Every build enforces skill cells at no more than two visual lines, table-row tails strictly above 50%, and single-line values at no more than 90% of their value-cell width. Vacancy-only paragraph tail-fill checks remain controlled by strict-layout mode.
- Hyperlinks and bookmarks are generated from semantic document metadata.
- Embedded TrueType fonts use OOXML font obfuscation, font keys and matching package relationships.
- Input schemas and references are validated before generation; unsupported numbering levels, malformed list references, missing styles, invalid links and incomplete font definitions fail with actionable errors.

Project-wide content and document policy lives in the root standards index. Vacancy intake and tailoring procedure lives in the root workflow index.

## Semantic editing

Each paragraph has a stable ID, semantic kind and named paragraph style. Ordinary paragraphs contain ordered inline runs; skill rows store label and value runs separately. Text runs refer to named character styles; tabs and line breaks are explicit elements; hyperlinks store their destination; list items identify a semantic list group.

Edit ordinary paragraph text in `runs[].text` and skill text in `label[].text` or `value[].text`. Do not edit formatting definitions for ordinary vacancy tailoring. Add a paragraph only when needed to represent relevant evidence, using existing or deliberately defined semantic and named styles.
