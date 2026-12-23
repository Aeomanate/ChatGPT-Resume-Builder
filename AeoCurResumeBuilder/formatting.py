"""Validated named paragraph/run styles and page geometry."""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

NAME = re.compile(r"[A-Za-z][A-Za-z0-9_]*")
COLOR = re.compile(r"[0-9A-Fa-f]{6}")


def _mapping(value: Any, name: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ValueError(f"{name} must be an object")
    return value


def _fields(value: dict[str, Any], required: set[str], optional: set[str], name: str) -> None:
    missing = required - set(value)
    unknown = set(value) - required - optional
    if missing:
        raise ValueError(f"{name} is missing fields: {sorted(missing)}")
    if unknown:
        raise ValueError(f"{name} has unsupported fields: {sorted(unknown)}")


def _integer(value: Any, name: str, *, minimum: int = 0) -> None:
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ValueError(f"{name} must be an integer >= {minimum}")


def _style_id(name: str, prefix: str) -> str:
    return prefix + "".join(part.capitalize() for part in name.split("_"))


def _unique_style_ids(styles: dict[str, Any], prefix: str, field: str) -> None:
    generated: dict[str, str] = {}
    for name in styles:
        if not isinstance(name, str) or not NAME.fullmatch(name):
            raise ValueError(f"{field} contains invalid style name: {name!r}")
        identifier = _style_id(name, prefix)
        if identifier in generated:
            raise ValueError(f"{field} names {generated[identifier]!r} and {name!r} generate the same OOXML id")
        generated[identifier] = name


class FormattingSet:
    def __init__(self, data: dict[str, Any]):
        self.data = data
        self.paragraph_styles = data["paragraph_styles"]
        self.run_styles = data["run_styles"]
        self.page = data["page"]

    @classmethod
    def load(cls, path: Path) -> "FormattingSet":
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            raise ValueError(f"Cannot load formatting definitions from {path}: {error}") from error
        data = _mapping(data, "Formatting definitions")
        cls._validate(data)
        return cls(data)

    @staticmethod
    def _validate(data: dict[str, Any]) -> None:
        _fields(data, {"schema_version", "default_font", "default_size", "default_color",
                       "default_tab_stop", "page", "paragraph_styles", "run_styles",
                       "numbering", "fonts", "tables"}, set(), "Formatting definitions")
        if type(data.get("schema_version")) is not int or data["schema_version"] != 1:
            raise ValueError("Expected formatting schema version 1")
        default_font = data.get("default_font")
        if not isinstance(default_font, str) or not default_font.strip():
            raise ValueError("default_font must be a non-empty font family")
        _integer(data.get("default_size"), "default_size", minimum=1)
        if not isinstance(data.get("default_color"), str) or not COLOR.fullmatch(data["default_color"]):
            raise ValueError("default_color must be a six-digit RGB value")
        _integer(data.get("default_tab_stop"), "default_tab_stop", minimum=1)

        paragraph_styles = _mapping(data.get("paragraph_styles"), "paragraph_styles")
        if not paragraph_styles:
            raise ValueError("paragraph_styles must not be empty")
        _unique_style_ids(paragraph_styles, "P", "paragraph_styles")
        paragraph_keys = {"before", "after", "line", "keep_with_next", "base_size", "base_color",
                          "alignment", "left", "hanging", "tabs"}
        for name, raw in paragraph_styles.items():
            spec = _mapping(raw, f"paragraph_styles.{name}")
            _fields(spec, set(), paragraph_keys, f"paragraph_styles.{name}")
            for key in ("before", "after", "left", "hanging"):
                if key in spec:
                    _integer(spec[key], f"paragraph_styles.{name}.{key}")
            if "line" in spec:
                _integer(spec["line"], f"paragraph_styles.{name}.line", minimum=1)
            if "left" in spec and "hanging" in spec and spec["hanging"] > spec["left"]:
                raise ValueError(f"paragraph_styles.{name}.hanging cannot exceed left")
            if "base_size" in spec:
                _integer(spec["base_size"], f"paragraph_styles.{name}.base_size", minimum=1)
            if "keep_with_next" in spec and not isinstance(spec["keep_with_next"], bool):
                raise ValueError(f"paragraph_styles.{name}.keep_with_next must be boolean")
            if "base_color" in spec and (not isinstance(spec["base_color"], str) or not COLOR.fullmatch(spec["base_color"])):
                raise ValueError(f"paragraph_styles.{name}.base_color must be a six-digit RGB value")
            if spec.get("alignment") not in (None, "left", "center", "right", "both", "distribute"):
                raise ValueError(f"paragraph_styles.{name}.alignment is unsupported")
            if "tabs" in spec:
                if not isinstance(spec["tabs"], list):
                    raise ValueError(f"paragraph_styles.{name}.tabs must be a list")
                previous = 0
                for index, raw_stop in enumerate(spec["tabs"]):
                    stop = _mapping(raw_stop, f"paragraph_styles.{name}.tabs[{index}]")
                    _fields(stop, {"position"}, {"alignment"}, f"paragraph_styles.{name}.tabs[{index}]")
                    _integer(stop["position"], f"paragraph_styles.{name}.tabs[{index}].position", minimum=1)
                    if stop["position"] <= previous:
                        raise ValueError(f"paragraph_styles.{name}.tabs positions must be strictly increasing")
                    previous = stop["position"]
                    if stop.get("alignment", "left") not in ("left", "center", "right", "decimal", "bar"):
                        raise ValueError(f"paragraph_styles.{name}.tabs[{index}].alignment is unsupported")

        run_styles = _mapping(data.get("run_styles"), "run_styles")
        if not run_styles:
            raise ValueError("run_styles must not be empty")
        _unique_style_ids(run_styles, "R", "run_styles")
        run_keys = {"font", "size", "color", "bold", "italic", "underline"}
        for name, raw in run_styles.items():
            spec = _mapping(raw, f"run_styles.{name}")
            _fields(spec, set(), run_keys, f"run_styles.{name}")
            if spec.get("font", default_font) != default_font:
                raise ValueError(f"run_styles.{name}.font must reference default_font")
            if "size" in spec:
                _integer(spec["size"], f"run_styles.{name}.size", minimum=1)
            if "color" in spec and (not isinstance(spec["color"], str) or not COLOR.fullmatch(spec["color"])):
                raise ValueError(f"run_styles.{name}.color must be a six-digit RGB value")
            for key in ("bold", "italic"):
                if key in spec and not isinstance(spec[key], bool):
                    raise ValueError(f"run_styles.{name}.{key} must be boolean")
            if "underline" in spec and spec["underline"] not in ("single", "double", "none", "words", "dotted", "dash"):
                raise ValueError(f"run_styles.{name}.underline is unsupported")

        page = _mapping(data.get("page"), "page")
        _fields(page, {"width", "height", "orientation", "margins"}, set(), "page")
        _integer(page.get("width"), "page.width", minimum=1)
        _integer(page.get("height"), "page.height", minimum=1)
        orientation = page.get("orientation")
        if orientation not in ("portrait", "landscape"):
            raise ValueError("page.orientation must be portrait or landscape")
        if (orientation == "portrait" and page["width"] >= page["height"]) or (
                orientation == "landscape" and page["width"] <= page["height"]):
            raise ValueError("page.orientation does not match page.width and page.height")
        margins = _mapping(page.get("margins"), "page.margins")
        margin_fields = {"top", "right", "bottom", "left", "header", "footer"}
        _fields(margins, margin_fields, set(), "page.margins")
        for key in margin_fields:
            _integer(margins[key], f"page.margins.{key}")
        if margins["left"] + margins["right"] >= page["width"]:
            raise ValueError("Horizontal margins leave no page content area")
        if margins["top"] + margins["bottom"] >= page["height"]:
            raise ValueError("Vertical margins leave no page content area")
        if margins["header"] >= page["height"] or margins["footer"] >= page["height"]:
            raise ValueError("Header and footer distances must be smaller than page height")

        fonts = _mapping(data.get("fonts"), "fonts")
        expected_faces = {"regular", "bold", "italic", "bold_italic"}
        if set(fonts) != expected_faces:
            raise ValueError(f"fonts must define exactly: {sorted(expected_faces)}")
        for face, filename in fonts.items():
            if not isinstance(filename, str) or not filename.lower().endswith(".ttf") or Path(filename).name != filename:
                raise ValueError(f"fonts.{face} must be a local .ttf filename")
        if len(set(fonts.values())) != len(expected_faces):
            raise ValueError("fonts must use a distinct file for each face")

        numbering = _mapping(data.get("numbering"), "numbering")
        _fields(numbering, {"format", "text", "left", "hanging"}, {"font"}, "numbering")
        if numbering["format"] not in ("bullet", "decimal", "lowerLetter", "upperLetter", "lowerRoman", "upperRoman"):
            raise ValueError("numbering.format is unsupported")
        if not isinstance(numbering["text"], str) or not numbering["text"]:
            raise ValueError("numbering.text must be a non-empty string")
        if "font" in numbering and (not isinstance(numbering["font"], str) or not numbering["font"].strip()):
            raise ValueError("numbering.font must be a non-empty font family")
        _integer(numbering["left"], "numbering.left", minimum=1)
        _integer(numbering["hanging"], "numbering.hanging")
        if numbering["hanging"] > numbering["left"]:
            raise ValueError("numbering.hanging cannot exceed numbering.left")

        tables = _mapping(data.get("tables"), "tables")
        _fields(tables, {"skills"}, set(), "tables")
        skills = _mapping(tables.get("skills"), "tables.skills")
        _fields(skills, {"layout", "label_padding", "cell_margin"}, set(), "tables.skills")
        if skills["layout"] != "fixed":
            raise ValueError("tables.skills.layout must be fixed")
        _integer(skills["label_padding"], "tables.skills.label_padding")
        _integer(skills["cell_margin"], "tables.skills.cell_margin")
