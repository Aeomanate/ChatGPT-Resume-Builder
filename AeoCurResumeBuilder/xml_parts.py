#!/usr/bin/env python3
"""Load independent OOXML part definitions and serialize them deterministically."""
from __future__ import annotations
import json
from pathlib import Path
from ooxml import emit_node

PART_MODELS = {
    "word/styles.xml": "formatting/styles.json",
    "word/numbering.xml": "formatting/numbering.json",
    "word/settings.xml": "formatting/settings.json",
    "word/fontTable.xml": "formatting/font_table.json",
    "word/theme/theme1.xml": "formatting/theme.json",
    "[Content_Types].xml": "package/content_types.json",
    "_rels/.rels": "package/relationships/root.json",
    "word/_rels/document.xml.rels": "package/relationships/document.json",
    "word/_rels/fontTable.xml.rels": "package/relationships/font_table.json",
}

def load_part(name: str, definitions: Path, text_nodes: list[str]) -> bytes:
    if name == "word/document.xml":
        model = json.loads((definitions / "document_structure.json").read_text(encoding="utf-8"))
        refs = text_nodes
    else:
        try:
            model = json.loads((definitions / PART_MODELS[name]).read_text(encoding="utf-8"))
        except KeyError as exc:
            raise RuntimeError(f"No independent XML definition for {name}") from exc
        refs = None
    xml = model["declaration"] + model["separator"] + emit_node(model["root"], refs)
    return xml.encode("utf-8")
