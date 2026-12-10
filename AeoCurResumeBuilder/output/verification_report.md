# Resume generator verification

## Canonical reconstruction

| Check | Result |
|---|---|
| Original SHA-1 | `30c6fd0603fef980fb3512d8ea361fa9b7b8cea9` |
| Generated SHA-1 | `30c6fd0603fef980fb3512d8ea361fa9b7b8cea9` |
| Binary `cmp` | PASS — byte-identical |
| ZIP entries and order | PASS — 14/14 |
| ZIP metadata, CRCs and payload sizes | PASS |
| XML and relationship payloads | PASS — 10/10 |
| Embedded font resources | PASS — 4/4 |
| Extracted paragraph sequence/text | PASS — 52/52 |
| Paragraph and run properties | PASS — `word/document.xml` byte-identical |
| Styles and numbering | PASS — byte-identical |
| Relationships | PASS — all relationship parts byte-identical |
| All package entry payloads | PASS — no differences |

## Editable content and structure

| Element | Count |
|---|---:|
| Paragraphs | 52 |
| Actual Word list paragraphs | 30 |
| Text fragments / `w:t` references | 112 |
| Skills rows | 7 |
| Actual inline Word tab elements | 9 |
| Directly formatted Word runs | 113 |
| Named styles | 11 |
| Numbering definitions / levels | 5 / 45 |
| Font families / embedded Nunito Sans faces | 2 / 4 |
| Theme and explicit color values exposed | 112 |

Skills alignment uses real Word tabs and paragraph tab stops. Experience bullets use actual Word numbering paragraphs and numbering definitions.

## Rendering

Original and generated documents were independently rendered with LibreOffice and compared at 144 DPI.

| Check | Original | Generated | Difference |
|---|---:|---:|---:|
| Pages | 2 | 2 | 0 |
| Page size | A4 | A4 | identical |
| Page 1 pixel differences | — | — | 0 |
| Page 2 pixel differences | — | — | 0 |

## Editable-output smoke test

A temporary copy of `definitions/content.json` was edited and supplied with `--content`. The generator produced a valid DOCX containing the changed text and a different SHA-1. The bundled canonical content was not modified. No special content-change flag is required.

## Runtime and packaging

- Python 3.13.5; standard library only.
- No `pip install` step or third-party Python dependency.
- Generation does not read or require the original DOCX.
- No original DOCX, Base64 document payload, or document backup is included.
- The four embedded font files are genuine font resources required by the document.
