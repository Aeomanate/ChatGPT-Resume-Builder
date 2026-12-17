"""Estimate semantic paragraph wrapping using the embedded resume font metrics."""
from __future__ import annotations

import re
from functools import lru_cache
from pathlib import Path
from typing import Any

from ooxml import _font_tables, _glyph_index, skill_column_widths


MIN_SKILL_TAIL_FILL_RATIO = 0.50
MIN_TEXT_TAIL_FILL_RATIO = 0.50
MAX_SKILL_SINGLE_LINE_FILL_RATIO = 0.90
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


def measure_skill_tail_fills(document: Any, formatting: dict[str, Any],
                              font_paths: dict[str, Path]) -> dict[str, tuple[int, float]]:
    """Return wrapped line count and final-line fill for every skill value."""
    fills: dict[str, tuple[int, float]] = {}
    skill_paragraphs = [
        paragraph for paragraph in document.paragraphs
        if paragraph.data.get("kind") == "skill"
    ]
    if not skill_paragraphs:
        return fills
    _, value_width = skill_column_widths(skill_paragraphs, formatting, font_paths)
    value_width = max(1, value_width - 2 * formatting["tables"]["skills"]["cell_margin"])
    for paragraph in skill_paragraphs:
        data = paragraph.data
        style = formatting["paragraph_styles"][data["style"]]
        line_widths = measure_run_line_widths(
            data["value"], value_width, style, formatting, font_paths
        )
        fills[data["id"]] = (len(line_widths), line_widths[-1] / value_width)
    return fills


def measure_skill_row_tail_fills(document: Any, formatting: dict[str, Any],
                                  font_paths: dict[str, Path]) -> dict[str, float]:
    """Measure the final visual line against the complete table-row width."""
    skills = [
        paragraph for paragraph in document.paragraphs
        if paragraph.data.get("kind") == "skill"
    ]
    if not skills:
        return {}
    page = formatting["page"]
    margins = page["margins"]
    row_width = page["width"] - margins["left"] - margins["right"]
    label_width, value_width = skill_column_widths(skills, formatting, font_paths)
    cell_margin = formatting["tables"]["skills"]["cell_margin"]
    label_width = max(1, label_width - 2 * cell_margin)
    value_width = max(1, value_width - 2 * cell_margin)
    fills: dict[str, float] = {}
    for paragraph in skills:
        data = paragraph.data
        style = formatting["paragraph_styles"][data["style"]]
        label_lines = measure_run_line_widths(
            data["label"], label_width, style, formatting, font_paths
        )
        value_lines = measure_run_line_widths(
            data["value"], value_width, style, formatting, font_paths
        )
        row_lines = max(len(label_lines), len(value_lines))
        final_label = label_lines[-1] if len(label_lines) == row_lines else 0.0
        fills[data["id"]] = (final_label + value_lines[-1]) / row_width
    return fills


def measure_text_tail_fills(document: Any, formatting: dict[str, Any],
                            font_paths: dict[str, Path]) -> dict[str, float]:
    """Measure final wrapped lines for content paragraphs, excluding short headings."""
    page = formatting["page"]
    margins = page["margins"]
    content_width = page["width"] - margins["left"] - margins["right"]
    kinds = {"headline", "summary", "experience_heading", "list_item", "education"}
    fills: dict[str, float] = {}
    for paragraph in document.paragraphs:
        data = paragraph.data
        if data.get("kind") not in kinds:
            continue
        style = formatting["paragraph_styles"][data["style"]]
        available = content_width - style.get("left", 0)
        lines = measure_run_line_widths(
            data["runs"], available, style, formatting, font_paths
        )
        fills[data["id"]] = lines[-1] / available
    return fills


def find_sparse_skill_tails(document: Any, formatting: dict[str, Any],
                            font_paths: dict[str, Path]) -> dict[str, float]:
    """Find skill-table rows whose final visual line occupies half the row or less."""
    return {
        paragraph_id: fill_ratio
        for paragraph_id, fill_ratio in measure_skill_row_tail_fills(
            document, formatting, font_paths
        ).items()
        if fill_ratio <= MIN_SKILL_TAIL_FILL_RATIO
    }

def find_crowded_skill_values(document: Any, formatting: dict[str, Any],
                              font_paths: dict[str, Path]) -> dict[str, float]:
    """Find single-line skill values that are too close to the column edge."""
    return {
        paragraph_id: fill_ratio
        for paragraph_id, (line_count, fill_ratio) in measure_skill_tail_fills(
            document, formatting, font_paths
        ).items()
        if line_count == 1 and fill_ratio > MAX_SKILL_SINGLE_LINE_FILL_RATIO
    }


def validate_document_rows(document: Any, formatting: dict[str, Any],
                           font_paths: dict[str, Path], *,
                           enforce_tail_fills: bool = True) -> dict[str, int]:
    rows = measure_document_rows(document, formatting, font_paths)
    rejected = {paragraph_id: size for paragraph_id, size in rows.items()
                if not accepted_row_size(size)}
    skill_ids = {paragraph.data["id"] for paragraph in document.paragraphs
                 if paragraph.data.get("kind") == "skill"}
    overlong_skill_cells = {paragraph_id: rows[paragraph_id] for paragraph_id in skill_ids
                            if rows[paragraph_id] > MAX_SKILL_CELL_LINES}
    tail_fills = measure_skill_tail_fills(document, formatting, font_paths)
    skill_row_fills = measure_skill_row_tail_fills(document, formatting, font_paths)
    text_tail_fills = measure_text_tail_fills(document, formatting, font_paths)
    for paragraph_id, (line_count, value_fill) in tail_fills.items():
        print(
            f"[layout] {paragraph_id}: skill value lines={line_count}; "
            f"value-cell final line={value_fill:.1%}; "
            f"whole-row final line={skill_row_fills[paragraph_id]:.1%}"
        )
    for paragraph_id, fill_ratio in text_tail_fills.items():
        print(f"[layout] {paragraph_id}: final content line fill={fill_ratio:.1%}")
    sparse_tails = {
        paragraph_id: fill_ratio
        for paragraph_id, fill_ratio in skill_row_fills.items()
        if fill_ratio <= MIN_SKILL_TAIL_FILL_RATIO
    }
    sparse_text_tails = {
        paragraph_id: fill_ratio
        for paragraph_id, fill_ratio in text_tail_fills.items()
        if enforce_tail_fills and fill_ratio < MIN_TEXT_TAIL_FILL_RATIO
    }
    crowded_values = {
        paragraph_id: fill_ratio
        for paragraph_id, (line_count, fill_ratio) in tail_fills.items()
        if line_count == 1 and fill_ratio > MAX_SKILL_SINGLE_LINE_FILL_RATIO
    }
    issues = []
    if rejected:
        details = ", ".join(f"{paragraph_id}={size} lines" for paragraph_id, size in rejected.items())
        issues.append(f"unsupported row heights ({details})")
    if overlong_skill_cells:
        details = ", ".join(f"{paragraph_id}={size} lines" for paragraph_id, size in overlong_skill_cells.items())
        issues.append(f"skill cells exceed {MAX_SKILL_CELL_LINES} visual lines ({details}); shorten or regroup related terms")
    if sparse_tails:
        details = ", ".join(
            f"{paragraph_id} final table-row line={fill_ratio:.1%} "
            f"(minimum {MIN_SKILL_TAIL_FILL_RATIO:.0%})"
            for paragraph_id, fill_ratio in sparse_tails.items()
        )
        issues.append(f"almost-empty skill-table rows ({details}); regroup related terms or rebalance the row content")
    if sparse_text_tails:
        details = ", ".join(
            f"{paragraph_id} final content line={fill_ratio:.1%} "
            f"(minimum {MIN_TEXT_TAIL_FILL_RATIO:.0%})"
            for paragraph_id, fill_ratio in sparse_text_tails.items()
        )
        issues.append(f"almost-empty content rows ({details}); rewrite or rebalance the paragraph")
    if crowded_values:
        details = ", ".join(
            f"{paragraph_id} single-line value={fill_ratio:.1%} "
            f"(maximum {MAX_SKILL_SINGLE_LINE_FILL_RATIO:.0%})"
            for paragraph_id, fill_ratio in crowded_values.items()
        )
        issues.append(f"crowded skill-table values ({details}); shorten or rebalance the value text")
    if issues:
        raise ValueError("[layout] FAIL: " + "; ".join(issues))
    print(
        f"[layout] {len(rows)} rows checked; maximum {max(rows.values(), default=0)} lines; "
        f"skill cells <= {MAX_SKILL_CELL_LINES} lines, row tails > {MIN_SKILL_TAIL_FILL_RATIO:.0%}, "
        f"single-line values <= {MAX_SKILL_SINGLE_LINE_FILL_RATIO:.0%}; pass"
    )
    return rows
