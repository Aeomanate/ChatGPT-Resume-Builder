#!/usr/bin/env python3
"""Minimal deterministic serializer for the preserved OOXML element model."""
from __future__ import annotations
from xml.sax.saxutils import escape

def xml_text(value: str) -> str:
    return escape(value, {'"': '&quot;'})

def emit_node(node: dict, text_nodes: list[str] | None = None) -> str:
    tag = node["tag"]
    attrs = "".join(f' {key}="{xml_text(str(value))}"' for key, value in node.get("attrs", []))
    content = node.get("content", [])
    if not content:
        return f"<{tag}{attrs}/>"
    body = []
    for item in content:
        if "text_ref" in item:
            if text_nodes is None:
                raise RuntimeError("Text reference without a content source")
            body.append(xml_text(text_nodes[item["text_ref"]]))
        elif "text" in item:
            body.append(xml_text(item["text"]))
        else:
            body.append(emit_node(item["element"], text_nodes))
    return f"<{tag}{attrs}>" + "".join(body) + f"</{tag}>"
