#!/usr/bin/env python3
"""Generate an editable DOCX from definitions/content.json and preserved OOXML definitions."""
from __future__ import annotations
import argparse
import hashlib
import json
import zipfile
from pathlib import Path
import xml.etree.ElementTree as ET

from formatting import FormattingSet
from package_builder import build_package
from resume_content import ResumeContent
from xml_parts import load_part

ROOT = Path(__file__).resolve().parent
DEFINITIONS = ROOT / "definitions"
DEFAULT_OUTPUT = ROOT / "output" / "resume.docx"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def paragraph_text(element: ET.Element) -> str:
    result = []
    for node in element.iter():
        if node.tag == W + "t":
            result.append(node.text or "")
    return "".join(result)


def validate_output(output: Path, content: ResumeContent, expected_entries: list[dict]) -> dict:
    """Validate the generated package against editable content and structural definitions."""
    with zipfile.ZipFile(output) as archive:
        bad_member = archive.testzip()
        if bad_member:
            raise RuntimeError(f"Corrupt ZIP member: {bad_member}")
        actual_names = [item.filename for item in archive.infolist()]
        expected_names = [item["name"] for item in expected_entries]
        if actual_names != expected_names:
            raise RuntimeError("Generated ZIP entries/order differ from package definitions")
        document = ET.fromstring(archive.read("word/document.xml"))
        paragraphs = [paragraph_text(item) for item in document.iter(W + "p")]
        expected_paragraphs = [item.text for item in content.paragraphs]
        if paragraphs != expected_paragraphs:
            raise RuntimeError("Generated paragraph text does not match definitions/content.json (excluding structural tabs and line breaks)")
        list_count = sum(1 for item in document.iter(W + "p") if item.find("./" + W + "pPr/" + W + "numPr") is not None)
        expected_list_count = sum(1 for item in content.paragraphs if item.kind == "list_item")
        if list_count != expected_list_count:
            raise RuntimeError(f"Word list paragraph count mismatch: {list_count} != {expected_list_count}")
        tabs = sum(1 for item in document.iter(W + "tab"))
        expected_tabs = sum(item.tab_count for item in content.paragraphs)
        if tabs != expected_tabs:
            raise RuntimeError(f"Word tab count mismatch: {tabs} != {expected_tabs}")
        for required in ("word/styles.xml", "word/numbering.xml", "word/settings.xml", "word/fontTable.xml", "word/theme/theme1.xml"):
            ET.fromstring(archive.read(required))
        fonts = [name for name in actual_names if name.startswith("word/fonts/")]
        if not fonts:
            raise RuntimeError("No embedded font resources found")
    return {
        "valid_zip": True,
        "package_entries": len(actual_names),
        "paragraphs": len(paragraphs),
        "word_list_paragraphs": list_count,
        "tab_elements": tabs,
        "embedded_font_files": len(fonts),
        "content_sha256": hashlib.sha256("\n".join(expected_paragraphs).encode("utf-8")).hexdigest(),
    }


def build(output: Path, content_path: Path = DEFINITIONS / "content.json") -> dict:
    content = ResumeContent.load(content_path)
    formatting = FormattingSet.load(DEFINITIONS)
    if not formatting.fonts or not formatting.styles or not formatting.page:
        raise RuntimeError("Formatting definitions are incomplete")
    manifest = json.loads((DEFINITIONS / "package_manifest.json").read_text(encoding="utf-8"))
    text_nodes = content.text_nodes()
    parts: dict[str, bytes] = {}
    for entry in manifest["entries"]:
        name = entry["name"]
        if name.endswith((".xml", ".rels")):
            parts[name] = load_part(name, DEFINITIONS, text_nodes)
        elif name.startswith("word/fonts/"):
            font_path = DEFINITIONS / "assets" / "fonts" / Path(name).name
            if not font_path.is_file():
                raise FileNotFoundError(f"Embedded font resource missing: {font_path}")
            parts[name] = font_path.read_bytes()
        else:
            raise RuntimeError(f"No source definition for package entry: {name}")
    result = build_package(parts, DEFINITIONS / "package_manifest.json", output)
    result["validation"] = validate_output(output, content, manifest["entries"])
    print(f"Generated {output} ({result['size']} bytes; {result['entries']} package entries; {result['validation']['paragraphs']} paragraphs; SHA-1 {result['sha1']})")
    print(f"Validated: {result['validation']['word_list_paragraphs']} Word list paragraphs, {result['validation']['tab_elements']} tabs, {result['validation']['embedded_font_files']} embedded fonts")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-o", "--output", type=Path, default=DEFAULT_OUTPUT, help="Output DOCX path (default: output/resume.docx)")
    parser.add_argument("--content", type=Path, default=DEFINITIONS / "content.json", help="Editable content JSON (default: definitions/content.json)")
    args = parser.parse_args()
    build(args.output.resolve(), args.content.resolve())
