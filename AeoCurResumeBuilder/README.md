# AeoCurResumeBuilder

The sole maintained, plug-and-play DOCX generator. The original DOCX is not required at build time.

## Build

Requirement: Python 3.10+; standard library only.

- Windows: run `build.bat`.
- Linux/macOS: run `./build.sh`.

Default output: `output/resume.docx`. Generated DOCX files and verification reports are ignored by Git.

## Edit the resume

Edit `definitions/content.json`. It contains 52 paragraphs, stable paragraph IDs, semantic kinds, and text fragments matching the original Word runs. Change text values while preserving IDs, fragment references, list metadata, and skill references.

For programmatic edits, import `ResumeContent`:

```python
from pathlib import Path
from resume_content import ResumeContent

path = Path("definitions/content.json")
content = ResumeContent.load(path)
content.by_id("p04").replace_text("Updated summary paragraph.")
content.skills[0].set_value(content, "C++, Python, SQL, Bash, Luau, ...")
content.save(path)
```

Use `paragraph.edit_fragment(ref, text)` for rich paragraphs. `set_value()` retains actual Word tab alignment.

## Runtime definitions

- `definitions/content.json`: editable text, paragraph identity, list classification, and skill references.
- `definitions/document_structure.json`: required OOXML model for hyperlinks, bookmarks, tabs, line breaks, direct formatting, and section properties. It is extracted data, but it is a runtime input—not a disposable build output. Do not delete or ignore it unless the generator is redesigned to replace this model.
- `definitions/formatting/`: required font, color, theme, styles, numbering, and settings definitions.
- `definitions/package/` and `definitions/package_manifest.json`: required package relationships, entry order, and metadata.
- `definitions/assets/fonts/`: embedded Nunito Sans font resources.

Ordinary vacancy tailoring changes only `definitions/content.json`.

## Validation

The generator validates the ZIP package, paragraph text, real Word list paragraphs, tab elements, core OOXML parts, and embedded fonts. Optional exact-original comparison requires an external canonical DOCX.

```sh
python3 verify.py /path/to/original.docx output/resume.docx --report output/original-comparison.json
```

Generated output and reports are not committed.

## Inspect formatting

Run `python3 inspect_formatting.py` to inspect font, theme, style, color, direct-formatting, numbering, and page-layout details.
