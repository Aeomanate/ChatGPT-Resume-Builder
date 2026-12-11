"""Requirement-focused DOCX validation; binary identity is not a requirement."""
from __future__ import annotations
import argparse
import zipfile
from pathlib import Path
import xml.etree.ElementTree as ET
from formatting import FormattingSet
from resume_content import ResumeDocument
W="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
REQUIRED={"[Content_Types].xml","_rels/.rels","word/document.xml","word/styles.xml","word/numbering.xml","word/settings.xml","word/fontTable.xml","word/_rels/document.xml.rels","word/_rels/fontTable.xml.rels","word/theme/theme1.xml"}
def paragraph_text(paragraph: ET.Element) -> str:
    out=[]
    for node in paragraph.iter():
        if node.tag==W+"t": out.append(node.text or "")
        elif node.tag==W+"tab": out.append("\t")
        elif node.tag==W+"br": out.append("\n")
    return "".join(out)
def validate_docx(path: Path,content_path: Path,formatting_path: Path) -> dict:
    fmt=FormattingSet.load(formatting_path)
    doc=ResumeDocument.load(content_path,fmt.data)
    with zipfile.ZipFile(path) as archive:
        bad=archive.testzip()
        if bad: raise ValueError(f"Corrupt ZIP member: {bad}")
        names=set(archive.namelist()); missing=REQUIRED-names
        if missing: raise ValueError(f"Missing DOCX parts: {sorted(missing)}")
        for name in names:
            if name.endswith((".xml",".rels")): ET.fromstring(archive.read(name))
        root=ET.fromstring(archive.read("word/document.xml"))
        body=root.find("./"+W+"body")
        actual_text=[]
        for child in body:
            if child.tag==W+"p":
                actual_text.append(paragraph_text(child))
            elif child.tag==W+"tbl":
                for row in child.findall(W+"tr"):
                    cells=row.findall(W+"tc")
                    actual_text.append("".join(paragraph_text(p) for cell in cells for p in cell.findall(W+"p")))
        if actual_text!=doc.plain_text(): raise ValueError("Document content/order differs from semantic content")
        paragraphs=list(root.iter(W+"p"))
        lists=sum(p.find("./"+W+"pPr/"+W+"numPr") is not None for p in paragraphs)
        expected_lists=sum("list" in p.data for p in doc.paragraphs)
        if lists!=expected_lists: raise ValueError(f"Word list count mismatch: {lists} != {expected_lists}")
        tabs=sum(1 for _ in root.iter(W+"tab"))
        expected_tabs=sum(x.get("type")=="tab" for p in doc.paragraphs
                          for field in (("label","value") if p.data.get("kind")=="skill" else ("runs",))
                          for x in p.data[field])
        breaks=sum(1 for _ in root.iter(W+"br"))
        expected_breaks=sum(x.get("type")=="break" for p in doc.paragraphs
                            for field in (("label","value") if p.data.get("kind")=="skill" else ("runs",))
                            for x in p.data[field])
        bookmarks=sum(1 for _ in root.iter(W+"bookmarkStart")); expected_bookmarks=sum(len(p.data.get("bookmarks",[])) for p in doc.paragraphs)
        links=sum(1 for _ in root.iter(W+"hyperlink"))
        expected_links=sum(bool(x.get("link")) for p in doc.paragraphs
                           for field in (("label","value") if p.data.get("kind")=="skill" else ("runs",))
                           for x in p.data[field])
        if (tabs,breaks,bookmarks,links)!=(expected_tabs,expected_breaks,expected_bookmarks,expected_links): raise ValueError("Inline element counts differ from semantic content")
        fonts=[n for n in names if n.startswith("word/fonts/") and n.endswith(".ttf")]
        if len(fonts)!=4: raise ValueError(f"Expected four embedded font faces, found {len(fonts)}")
        styles=ET.fromstring(archive.read("word/styles.xml"))
        style_ids={s.get(W+"styleId") for s in styles.findall(W+"style")}
        for p in doc.paragraphs:
            expected="P"+"".join(part.capitalize() for part in p.data["style"].split("_"))
            if expected not in style_ids: raise ValueError(f"Missing paragraph style: {expected}")
        section=root.find("./"+W+"body/"+W+"sectPr")
        if section is None or section.find(W+"pgSz") is None or section.find(W+"pgMar") is None: raise ValueError("Page geometry or margins missing")
    return {"valid_zip":True,"package_parts":len(names),"paragraphs":len(doc.paragraphs),"word_list_paragraphs":lists,"tab_elements":tabs,"line_breaks":breaks,"bookmarks":bookmarks,"hyperlinks":links,"embedded_font_files":len(fonts),"page_geometry":"present","content_matches":True}
def main() -> None:
    root=Path(__file__).resolve().parent
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("docx",nargs="?",type=Path,default=root/"output"/"resume.docx")
    args=parser.parse_args()
    result=validate_docx(args.docx,root/"definitions"/"content.json",root/"definitions"/"formatting.json")
    for key,value in result.items(): print(f"[verify] {key}: {value}")
if __name__=="__main__": main()
