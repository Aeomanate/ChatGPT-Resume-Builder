# AeoCurResumeBuilder

The finished, plug-and-play DOCX generator. Use this folder for all normal resume work. The original DOCX is not required at build time.

## Build

Requirement: Python 3.10+; standard library only.

- Windows: double-click `build.bat` or run `py -3 generate_resume.py`.
- Linux/macOS: run `./build.sh` or `python3 generate_resume.py`.

Default output: `output/resume.docx`. Every build uses the current `definitions/content.json`; edited content is expected and needs no special flag.

```sh
python3 generate_resume.py --output output/resume.docx
python3 generate_resume.py --content /path/to/content.json --output /path/to/tailored.docx
```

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

Use `paragraph.edit_fragment(ref, text)` for rich paragraphs with multiple styled or linked fragments. `set_value()` updates skill text while retaining the actual Word tab alignment.

## Important structure

- `definitions/content.json`: editable text, paragraph identity, actual Word list classification, and skills references.
- `definitions/document_structure.json`: OOXML hierarchy, hyperlinks, bookmarks, tabs, line breaks, direct formatting, and section properties.
- `definitions/formatting/`: fonts, colors, theme, Word styles, numbering, and document settings.
- `definitions/package/`: content types and relationships.
- `definitions/assets/fonts/`: four embedded Nunito Sans font resources.
- `definitions/package_manifest.json`: ZIP entry order and package metadata.
- `formatting.py`: typed formatting models.
- `resume_content.py`: editable content model and text-edit helpers.
- `ooxml.py`, `xml_parts.py`, `package_builder.py`: serialization and package construction.

Ordinary vacancy tailoring should change only `definitions/content.json`.

## Validation

The generator validates the ZIP package, paragraph text, real Word list paragraphs, tab elements, core OOXML parts, and embedded fonts on every build.

Exact-original comparison is optional and requires the canonical original file supplied separately:

```sh
python3 verify.py /path/to/original.docx output/resume.docx --report output/original-comparison.json
```

A tailored resume is expected to differ from the original. The original hash is not a generation gate.

## Inspect formatting

```sh
python3 inspect_formatting.py
```

Prints font, theme, style, color, direct-formatting, numbering, and page-layout details.
