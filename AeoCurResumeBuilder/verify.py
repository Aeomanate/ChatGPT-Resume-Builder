#!/usr/bin/env python3
"""Verify package identity and OOXML structure against the canonical DOCX."""
from __future__ import annotations
import argparse, hashlib, json, subprocess, zipfile
from pathlib import Path
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
def sha1(path: Path) -> str: return hashlib.sha1(path.read_bytes()).hexdigest()
def paragraph_text(p: ET.Element) -> str:
    chunks = []
    for node in p.iter():
        if node.tag == W + "t": chunks.append(node.text or "")
        elif node.tag == W + "tab": chunks.append("\t")
        elif node.tag == W + "br": chunks.append("\n")
    return "".join(chunks)
def main(original: Path, generated: Path, report: Path) -> None:
    with zipfile.ZipFile(original) as a, zipfile.ZipFile(generated) as b:
        ai, bi = a.infolist(), b.infolist()
        assert [x.filename for x in ai] == [x.filename for x in bi], "ZIP entry names/order differ"
        names = [x.filename for x in ai]
        payload_equal = {name: a.read(name) == b.read(name) for name in names}
        metadata_fields = ("date_time", "compress_type", "compress_size", "file_size", "flag_bits", "create_system", "create_version", "extract_version", "external_attr", "internal_attr", "extra", "comment", "CRC")
        metadata_equal = all(all(getattr(x, field) == getattr(y, field) for field in metadata_fields) for x, y in zip(ai, bi)) and a.comment == b.comment
        doc_a = ET.fromstring(a.read("word/document.xml")); doc_b = ET.fromstring(b.read("word/document.xml"))
        paras_a = [paragraph_text(p) for p in doc_a.iter(W + "p")]
        paras_b = [paragraph_text(p) for p in doc_b.iter(W + "p")]
        list_a = sum(1 for p in doc_a.iter(W + "p") if p.find("./" + W + "pPr/" + W + "numPr") is not None)
        list_b = sum(1 for p in doc_b.iter(W + "p") if p.find("./" + W + "pPr/" + W + "numPr") is not None)
        tabs_a = sum(1 for p in doc_a.iter(W + "tab")); tabs_b = sum(1 for p in doc_b.iter(W + "tab"))
        all_xml = all(payload_equal[n] for n in names if n.endswith((".xml", ".rels")))
        all_resources = all(payload_equal[n] for n in names if n.startswith("word/fonts/"))
    cmp_result = subprocess.run(["cmp", "-s", str(original), str(generated)]).returncode == 0
    report.parent.mkdir(parents=True, exist_ok=True)
    checks = {
        "original_sha1": sha1(original), "generated_sha1": sha1(generated),
        "binary_cmp_identical": cmp_result,
        "zip_entry_order_identical": True,
        "zip_metadata_identical": metadata_equal,
        "all_xml_and_relationship_parts_identical": all_xml,
        "document_xml_identical_paragraph_and_run_properties": payload_equal["word/document.xml"],
        "styles_xml_identical": payload_equal["word/styles.xml"],
        "numbering_xml_identical": payload_equal["word/numbering.xml"],
        "relationships_identical": all(payload_equal[n] for n in names if n.endswith(".rels")),
        "embedded_fonts_identical": all_resources,
        "extracted_text_identical": paras_a == paras_b,
        "paragraph_sequence_identical": paras_a == paras_b,
        "paragraph_count": len(paras_a),
        "actual_word_list_paragraphs_original": list_a,
        "actual_word_list_paragraphs_generated": list_b,
        "tab_elements_original": tabs_a, "tab_elements_generated": tabs_b,
        "zip_entries": len(names),
        "all_entry_payloads_identical": all(payload_equal.values()),
        "differing_entries": [name for name, equal in payload_equal.items() if not equal],
    }
    report.write_text(json.dumps(checks, indent=2) + "\n", encoding="utf-8")
    for key, value in checks.items(): print(f"{key}: {value}")
    if not (cmp_result and all(checks[k] for k in ("zip_metadata_identical", "all_xml_and_relationship_parts_identical", "document_xml_identical_paragraph_and_run_properties", "styles_xml_identical", "numbering_xml_identical", "relationships_identical", "embedded_fonts_identical", "extracted_text_identical", "all_entry_payloads_identical"))):
        raise SystemExit("FAIL: byte identity verification did not pass")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("original", type=Path); p.add_argument("generated", type=Path); p.add_argument("--report", type=Path, default=Path("verification.json"))
    args = p.parse_args(); main(args.original, args.generated, args.report)
