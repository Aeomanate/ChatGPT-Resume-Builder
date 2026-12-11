#!/usr/bin/env python3
"""Build an editable DOCX from semantic content and named formatting styles."""
from __future__ import annotations
import argparse
from pathlib import Path
from formatting import FormattingSet
from ooxml import build_parts
from package_builder import build_package
from resume_content import ResumeDocument
from verify import validate_docx
ROOT=Path(__file__).resolve().parent
DEFINITIONS=ROOT/"definitions"
DEFAULT_OUTPUT=ROOT/"output"/"resume.docx"
def build(output: Path,content_path: Path=DEFINITIONS/"content.json") -> dict:
    formatting=FormattingSet.load(DEFINITIONS/"formatting.json")
    document=ResumeDocument.load(content_path,formatting.data)
    fonts={face:DEFINITIONS/"assets"/"fonts"/filename for face,filename in formatting.data["fonts"].items()}
    for path in fonts.values():
        if not path.is_file(): raise FileNotFoundError(f"Embedded font missing: {path}")
    parts,_=build_parts(document,formatting.data,fonts)
    result=build_package(parts,{path.name:path for path in fonts.values()},output)
    result["validation"]=validate_docx(output,content_path,DEFINITIONS/"formatting.json")
    print(f"[build] DOCX: {output} ({result['size']} bytes)")
    v=result["validation"]
    print(f"[build] Validated {v['paragraphs']} paragraphs, {v['word_list_paragraphs']} Word list items, {v['tab_elements']} tabs, {v['embedded_font_files']} embedded fonts")
    return result

def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-o","--output",type=Path,default=DEFAULT_OUTPUT)
    parser.add_argument("--content",type=Path,default=DEFINITIONS/"content.json")
    args=parser.parse_args()
    build(args.output.resolve(),args.content.resolve())
if __name__=="__main__": main()
