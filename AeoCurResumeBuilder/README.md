# AeoCurResumeBuilder

A semantic, standard-library-only DOCX resume generator. It creates a new Word document from editable content and named styles; it does not load, clone, or patch an existing DOCX.

## Build

Python 3.10+; no third-party dependencies.

- Windows: run build.bat.
- Linux/macOS: run ./build.sh.
- Output: output/resume.docx.

The build runs unit tests, generates the DOCX, and validates content, structure, lists, tabs, bookmarks, hyperlinks, page geometry, and embedded fonts. CI also renders with LibreOffice and checks the supplied two-page baseline.

## Edit the resume

- definitions/content.json is the authoritative document content and semantic paragraph order.
- definitions/formatting.json is the authoritative page, paragraph-style, run-style, numbering, and font configuration.
- definitions/assets/fonts/ contains the four embedded Nunito Sans font faces.

Each paragraph has a stable ID, semantic kind, named paragraph style, and ordered inline elements. Text runs refer to named character styles; tabs and line breaks are explicit elements; hyperlinks store their destination; list items identify a semantic list group. No numeric run references or XML-node paths are used.

Change text in the relevant runs[].text values. Change layout in formatting.json. Add a paragraph by adding one semantic paragraph object and selecting existing or new named styles.

## Design rules

- Content and formatting are independent inputs.
- Paragraph styles own spacing, alignment, indentation, and keep-with-next behavior.
- Character styles own font, size, color, bold, italic, and underline.
- Lists are real Word numbering paragraphs, not typed bullet glyphs.
- Skills use real Word tab elements.
- Hyperlinks and bookmarks are generated from semantic document metadata.
- Page geometry and margins are generated from named settings.
- Nunito Sans font faces are embedded in the DOCX.
- The source DOCX is not required for a clean build.

## Validation

verify.py validates generated output against semantic definitions. Binary identity with a source file is intentionally not checked: this generator creates a valid editable document rather than reproducing another document's internal XML bytes.

Run python3 -m unittest discover -s tests -v, then python3 verify.py output/resume.docx.
