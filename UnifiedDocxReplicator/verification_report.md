# Reverse-engineering and verification report

## Result

**PASS — the generator independently reconstructs the canonical DOCX byte-for-byte.**

- Original SHA-1: `30c6fd0603fef980fb3512d8ea361fa9b7b8cea9`
- Generated SHA-1: `30c6fd0603fef980fb3512d8ea361fa9b7b8cea9`
- Binary comparison: `cmp` — identical (exit status 0)
- Original and generated package size: **214,702 bytes**
- Independent rebuild: repeated with the original DOCX temporarily unavailable; output remained byte-identical. The packaged deliverables were then extracted into a clean directory and rebuilt without the source DOCX; `cmp` and SHA-1 passed again. The generator also verifies its expected SHA-1 before reporting success.

## Package inventory

The package contains 14 ZIP entries, all using Deflate (method 8), DOS timestamp `2026-12-09 08:53:06`, UTF-8 and data-descriptor flags `0x0808`, ZIP version 2.0, no extra fields/comments, and zero external attributes. The order below is significant and is preserved by the generator.

| Entry (ZIP order) | Compressed bytes | Uncompressed bytes | CRC-32 | Method | Timestamp |
|---|---:|---:|---|---|---|
| word/numbering.xml | 779 | 12,488 | `196a5ef4` | 8 (Deflate) | 2026-12-09 08:53:06 |
| word/settings.xml | 591 | 2,152 | `375e42b5` | 8 (Deflate) | 2026-12-09 08:53:06 |
| word/fontTable.xml | 524 | 2,140 | `9179dccb` | 8 (Deflate) | 2026-12-09 08:53:06 |
| word/_rels/fontTable.xml.rels | 218 | 727 | `7f06f71d` | 8 (Deflate) | 2026-12-09 08:53:06 |
| word/styles.xml | 957 | 5,571 | `58044578` | 8 (Deflate) | 2026-12-09 08:53:06 |
| word/document.xml | 5,497 | 69,640 | `0745218b` | 8 (Deflate) | 2026-12-09 08:53:06 |
| word/_rels/document.xml.rels | 353 | 1,843 | `28b671f6` | 8 (Deflate) | 2026-12-09 08:53:06 |
| _rels/.rels | 177 | 298 | `22cf682d` | 8 (Deflate) | 2026-12-09 08:53:06 |
| word/fonts/NunitoSans-bold.ttf | 48,738 | 106,792 | `c301fd03` | 8 (Deflate) | 2026-12-09 08:53:06 |
| word/fonts/NunitoSans-italic.ttf | 52,174 | 109,516 | `ac16684a` | 8 (Deflate) | 2026-12-09 08:53:06 |
| word/theme/theme1.xml | 1,580 | 7,643 | `84a25a21` | 8 (Deflate) | 2026-12-09 08:53:06 |
| word/fonts/NunitoSans-regular.ttf | 49,144 | 106,700 | `d0d64ad7` | 8 (Deflate) | 2026-12-09 08:53:06 |
| word/fonts/NunitoSans-boldItalic.ttf | 51,684 | 109,512 | `8376cf2d` | 8 (Deflate) | 2026-12-09 08:53:06 |
| [Content_Types].xml | 328 | 1,235 | `d193c02d` | 8 (Deflate) | 2026-12-09 08:53:06 |

The archive has no ZIP comment. Each entry has no local extra field. The generator uses a non-seekable ZIP stream to reproduce data descriptors, then writes the source UTF-8 flag and zero external attributes. Deflate streams are reproduced with zlib level 6 (verified runtime: Python 3.13.5 / zlib 1.3.1). The generator checks the expected package SHA-1 and fails explicitly if another Python/zlib runtime produces different bytes.

## OOXML structure

- XML parts: 10 — `[Content_Types].xml`, `word/document.xml`, `word/styles.xml`, `word/numbering.xml`, `word/settings.xml`, `word/fontTable.xml`, `word/theme/theme1.xml`, root relationships, document relationships, and font-table relationships.
- Main document: 52 paragraphs, 113 runs, 6 hyperlinks, 9 tab elements, 5 explicit line breaks, and 5 bookmark start/end pairs.
- Word lists: 30 actual numbered paragraphs across `numId` 1–5. Five `abstractNum` definitions each contain nine bullet levels; level 0 uses `●`, with `○` and `■` alternating at deeper levels. Indents increase by 720 twips per level, with 360-twip hanging indents.
- Styles: 11 definitions — TableNormal, Normal, Heading1–Heading6, Title, Subtitle, and TableofFigures.
- Relationships: root package relationship to `word/document.xml`; document relationships to theme, settings, font table, numbering, styles, and six external hyperlink relationships; font table relationships to four embedded font files.
- No tables, drawings, pictures, headers, footers, or `docProps` parts are present.
- Section: portrait A4 (`w=11906`, `h=16838` twips), page margins top/left `566.9291338582677`, right `540`, bottom `975`; header/footer distances `720`; page numbering starts at 1.
- Settings: embedded TrueType fonts enabled; default tab stop `720` twips; compatibility mode `15`.

## Fonts and resources

The document declares Arial and Nunito Sans. Nunito Sans is embedded in four separate TTF resources: regular (106,700 bytes), bold (106,792), italic (109,516), and bold italic (109,512). The font table and all four font resources are reproduced byte-for-byte. The theme part is also preserved exactly.

## Formatting model

The complete paragraph/run formatting is retained in `definitions/document_structure.json`; text nodes are separated into `definitions/content.json`. Style definitions, numbering, settings, font table, and theme are separate structured files under `definitions/formatting/`. Package content types, relationships, entry order, timestamps, compression settings, and ZIP metadata are stored separately under `definitions/package/` and `definitions/package_manifest.json`.

The paragraph-level inventory is `paragraph_inventory.json`; relationship and style/numbering summaries are `relationship_inventory.txt` and `format_inventory.txt`. Exact structured XML trees are the source definitions; no source XML or DOCX byte stream is embedded in the Python generator.

## Automated verification

All checks passed:

| Check | Result |
|---|---|
| Extracted text | Exact |
| Paragraph sequence | Exact |
| Paragraph properties | Exact |
| Run properties | Exact |
| Numbering definitions | Exact |
| Styles | Exact |
| Relationships | Exact |
| Embedded resources | Exact |
| XML package parts | Exact, all 10 |
| ZIP entries and order | Exact |
| ZIP metadata | Exact |
| SHA-1 | Exact |
| Binary `cmp` | Exact |

The detailed machine-readable results are in `verification.json`.

## LibreOffice rendering

Both DOCX files were rendered independently with LibreOffice 25.2.3.2.

- Page count: **2** for both.
- Page size: **A4**, `595.304 × 841.89 pt` for both.
- `pdftotext -layout`: identical.
- Raster comparison at 144 DPI: page 1 **0 differing pixels**; page 2 **0 differing pixels**.

The canonical source is two pages; the generator preserves those two pages rather than changing the content or forcing a one-page layout. Rendering is supplementary; binary package identity is the primary acceptance criterion.

## Generator architecture

`generate_resume.py` uses only the Python standard library. It reads five separate categories of input: resume text, document structure, formatting/styling definitions, package relationships/content types, and font assets. It serializes OOXML from the structured trees and constructs the ZIP archive from scratch. The canonical DOCX is not read during generation.
