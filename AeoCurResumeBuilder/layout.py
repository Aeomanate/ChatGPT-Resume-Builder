"""Estimate semantic paragraph wrapping using the embedded resume font metrics."""
from __future__ import annotations

import re
from functools import lru_cache
from pathlib import Path
from typing import Any

from ooxml import _font_tables, _glyph_index, skill_column_widths


@lru_cache(maxsize=16384)
def _glyph_width(font_path: str, size: int, character: str) -> float:
    data, units, advances, cmap, segments = _font_tables(font_path)
    glyph = _glyph_index(data, cmap, segments, ord(character))
    return advances[glyph] * size * 10 / units


def accepted_row_size(value: float) -> bool:
    return value <= 1 or 1.5 < value <= 2 or 2.5 < value <= 3


def _face(style: dict[str, Any]) -> str:
    bold, italic = bool(style.get("bold")), bool(style.get("italic"))
    return "bold_italic" if bold and italic else "bold" if bold else "italic" if italic else "regular"


def measure_run_rows(
    items: list[dict[str, Any]],
    width: int,
    paragraph_style: dict[str, Any],
    formatting: dict[str, Any],
    font_paths: dict[str, Path],
) -> int:
    """Return wrapped visual line count for one semantic paragraph/cell."""
    if width <= 0:
        raise ValueError("Row width must be positive")
    lines, current = 1, 0.0
    tab_stop = formatting["default_tab_stop"]
    default_size = paragraph_style.get("base_size", formatting["default_size"])

    def advance(text: str, style_name: str) -> float:
        style = formatting["run_styles"][style_name]
        size = style.get("size", default_size)
        path = str(font_paths[_face(style)])
        return sum(_glyph_width(path, size, char) for char in text)

    for item in items:
        kind = item.get("type")
        if kind == "break":
            lines += 1
            current = 0.0
            continue
        if kind == "tab":
            current = (int(current // tab_stop) + 1) * tab_stop
            if current > width:
                lines += 1
                current = 0.0
            continue

        style_name = item["style"]
        for token in re.findall(r"\s+|\S+", item.get("text", "")):
            token_width = advance(token, style_name)
            if token.isspace():
                if current and current + token_width <= width:
                    current += token_width
                continue
            if current and current + token_width > width:
                lines += 1
                current = 0.0
            if token_width <= width:
                current += token_width
                continue
            for character in token:
                character_width = advance(character, style_name)
                if current and current + character_width > width:
                    lines += 1
                    current = 0.0
                current += character_width
    return lines


def measure_document_rows(document: Any, formatting: dict[str, Any],
                          font_paths: dict[str, Path]) -> dict[str, int]:
    page = formatting["page"]
    margins = page["margins"]
    content_width = page["width"] - margins["left"] - margins["right"]
    result: dict[str, int] = {}
    for paragraph in document.paragraphs:
        data = paragraph.data
        style = formatting["paragraph_styles"][data["style"]]
        if data.get("kind") == "skill":
            label_width, value_width = skill_column_widths([paragraph], formatting, font_paths)
            label_rows = measure_run_rows(data["label"], label_width, style, formatting, font_paths)
            value_rows = measure_run_rows(data["value"], value_width, style, formatting, font_paths)
            result[data["id"]] = max(label_rows, value_rows)
        else:
            available = content_width - style.get("left", 0)
            result[data["id"]] = measure_run_rows(
                data["runs"], available, style, formatting, font_paths
            )
    return result


def validate_document_rows(document: Any, formatting: dict[str, Any],
                           font_paths: dict[str, Path]) -> dict[str, int]:
    rows = measure_document_rows(document, formatting, font_paths)
    rejected = {paragraph_id: size for paragraph_id, size in rows.items()
                if not accepted_row_size(size)}
    if rejected:
        details = ", ".join(f"{paragraph_id}={size}" for paragraph_id, size in rejected.items())
        raise ValueError(f"Resume row sizes must be <=1, >1.5..2, or >2.5..3; rejected: {details}")
    print(f"[layout] {len(rows)} rows checked; maximum {max(rows.values(), default=0)}; pass")
    return rows
