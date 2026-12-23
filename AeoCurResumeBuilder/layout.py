"""Estimate semantic paragraph wrapping using the embedded resume font metrics."""
from __future__ import annotations

import re
from functools import lru_cache
from pathlib import Path
from typing import Any

from ooxml import _font_tables, _glyph_index, skill_column_widths


MAX_SKILL_CELL_LINES = 2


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


def measure_run_line_widths(
    items: list[dict[str, Any]],
    width: int,
    paragraph_style: dict[str, Any],
    formatting: dict[str, Any],
    font_paths: dict[str, Path],
) -> list[float]:
    """Return occupied widths for each wrapped visual line."""
    if width <= 0:
        raise ValueError("Row width must be positive")
    line_widths = [0.0]
    current = 0.0
    tab_stop = formatting["default_tab_stop"]
    default_size = paragraph_style.get("base_size", formatting["default_size"])

    def advance(text: str, style_name: str) -> float:
        style = formatting["run_styles"][style_name]
        size = style.get("size", default_size)
        path = str(font_paths[_face(style)])
        return sum(_glyph_width(path, size, char) for char in text)

    def next_line() -> None:
        nonlocal current
        line_widths.append(0.0)
        current = 0.0

    for item in items:
        kind = item.get("type")
        if kind == "break":
            next_line()
            continue
        if kind == "tab":
            next_tab = (int(current // tab_stop) + 1) * tab_stop
            if next_tab > width:
                next_line()
            else:
                current = next_tab
                line_widths[-1] = current
            continue

        style_name = item["style"]
        for token in re.findall(r"\s+|\S+", item.get("text", "")):
            token_width = advance(token, style_name)
            if token.isspace():
                if current and current + token_width <= width:
                    current += token_width
                    line_widths[-1] = current
                continue
            if current and current + token_width > width:
                next_line()
            if token_width <= width:
                current += token_width
                line_widths[-1] = current
                continue
            for character in token:
                character_width = advance(character, style_name)
                if current and current + character_width > width:
                    next_line()
                current += character_width
                line_widths[-1] = current
    return line_widths


def measure_run_rows(
    items: list[dict[str, Any]],
    width: int,
    paragraph_style: dict[str, Any],
    formatting: dict[str, Any],
    font_paths: dict[str, Path],
) -> int:
    """Return wrapped visual line count for one semantic paragraph/cell."""
    return len(measure_run_line_widths(items, width, paragraph_style, formatting, font_paths))


def measure_document_rows(document: Any, formatting: dict[str, Any],
                          font_paths: dict[str, Path]) -> dict[str, int]:
    page = formatting["page"]
    margins = page["margins"]
    content_width = page["width"] - margins["left"] - margins["right"]
    result: dict[str, int] = {}
    skill_paragraphs = [
        paragraph for paragraph in document.paragraphs
        if paragraph.data.get("kind") == "skill"
    ]
    skill_label_width, skill_value_width = (
        skill_column_widths(skill_paragraphs, formatting, font_paths)
        if skill_paragraphs else (0, 0)
    )
    cell_margin = formatting["tables"]["skills"]["cell_margin"]
    skill_label_width = max(1, skill_label_width - 2 * cell_margin)
    skill_value_width = max(1, skill_value_width - 2 * cell_margin)
    for paragraph in document.paragraphs:
        data = paragraph.data
        style = formatting["paragraph_styles"][data["style"]]
        if data.get("kind") == "skill":
            label_rows = measure_run_rows(
                data["label"], skill_label_width, style, formatting, font_paths
            )
            value_rows = measure_run_rows(
                data["value"], skill_value_width, style, formatting, font_paths
            )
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
    skill_ids = {
        paragraph.data["id"] for paragraph in document.paragraphs
        if paragraph.data.get("kind") == "skill"
    }
    overlong_skill_cells = {
        paragraph_id: rows[paragraph_id] for paragraph_id in skill_ids
        if rows[paragraph_id] > MAX_SKILL_CELL_LINES
    }
    if overlong_skill_cells:
        details = ", ".join(
            f"{paragraph_id}={size} lines"
            for paragraph_id, size in overlong_skill_cells.items()
        )
        raise ValueError(
            f"[layout] FAIL: skill cells exceed {MAX_SKILL_CELL_LINES} visual lines "
            f"({details}); regroup related terms without dropping evidence"
        )
    maximum_skill_lines = max((rows[item] for item in skill_ids), default=0)
    print(
        f"[layout] {len(skill_ids)} skill rows checked; maximum {maximum_skill_lines} lines; "
        f"skill cells <= {MAX_SKILL_CELL_LINES} lines; pass"
    )
    return rows
