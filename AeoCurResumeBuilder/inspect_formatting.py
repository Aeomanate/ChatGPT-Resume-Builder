#!/usr/bin/env python3
"""Print a compact inventory of the typed formatting model."""
from pathlib import Path
from formatting import FormattingSet
from resume_content import ResumeContent
ROOT = Path(__file__).resolve().parent
fmt = FormattingSet.load(ROOT / "definitions")
content = ResumeContent.load(ROOT / "definitions/content.json")
print(f"Font table: {len(fmt.fonts)} faces; embedded files: {sum(len(x.embedded) for x in fmt.fonts)}")
for font in fmt.fonts:
    print(f"  {font.name}: {len(font.embedded)} embedded face relationships")
print(f"Theme font schemes: {', '.join(fmt.theme_fonts)}")
print(f"Styles: {len(fmt.styles)}; direct paragraph records: {len(fmt.direct_paragraphs)}; direct runs: {sum(len(x.runs) for x in fmt.direct_paragraphs.values())}")
print(f"Theme/explicit colors: {len(fmt.colors.colors)}; settings properties: {len(fmt.settings.properties)}")
print(f"Numbering definitions: {len(fmt.numbering)}; levels: {sum(len(x.levels) for x in fmt.numbering.values())}")
print(f"Page: {fmt.page.width} x {fmt.page.height} twips; margins: {fmt.page.margins}")
print(f"Content: {len(content.paragraphs)} paragraphs; {sum(p.kind == 'list_item' for p in content.paragraphs)} list items; {len(content.skills)} skill rows; {sum(p.tab_count for p in content.paragraphs)} inline tabs")
