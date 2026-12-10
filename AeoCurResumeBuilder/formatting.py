#!/usr/bin/env python3
"""Typed, reusable view of every resume formatting layer.

Raw OOXML trees remain the exact serialization source. The dataclasses expose
named styles, direct paragraph/run overrides, theme colors, embedded fonts,
numbering levels and section geometry for safe reuse or deliberate redesign.
"""
from __future__ import annotations
from dataclasses import dataclass, field
import json
from pathlib import Path
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"

def _xml_from_model(path: Path, text_nodes: list[str] | None = None) -> ET.Element:
    model = json.loads(path.read_text(encoding="utf-8"))
    from ooxml import emit_node
    return ET.fromstring((model["declaration"] + model["separator"] + emit_node(model["root"], text_nodes)).encode("utf-8"))

def _attr(element: ET.Element | None, name: str, default=None):
    return element.get(W + name, default) if element is not None else default

def _child(element: ET.Element | None, name: str) -> ET.Element | None:
    return element.find(W + name) if element is not None else None

def _raw_properties(element: ET.Element | None) -> dict:
    if element is None: return {}
    result = {}
    for child in element:
        name = child.tag.split("}")[-1]
        attrs = {key.split("}")[-1]: value for key, value in child.attrib.items()}
        result[name] = attrs or True
    return result

@dataclass(frozen=True)
class FontSpec:
    name: str
    family: str | None = None
    pitch: str | None = None
    embedded: tuple[tuple[str, dict[str, str]], ...] = ()

@dataclass(frozen=True)
class ColorPalette:
    colors: dict[str, str]

@dataclass(frozen=True)
class ThemeFontSet:
    name: str
    latin: str
    east_asian: str
    complex_script: str
    script_overrides: dict[str, str]

@dataclass(frozen=True)
class DocumentSettings:
    properties: dict

@dataclass(frozen=True)
class RunStyle:
    font_ascii: str | None = None
    font_hansi: str | None = None
    font_east_asia: str | None = None
    size_half_points: str | None = None
    bold: bool = False
    italic: bool = False
    color: str | None = None
    underline: str | None = None
    extra: dict = field(default_factory=dict)

@dataclass(frozen=True)
class ParagraphStyle:
    alignment: str | None = None
    before: str | None = None
    after: str | None = None
    line: str | None = None
    left: str | None = None
    right: str | None = None
    first_line: str | None = None
    hanging: str | None = None
    tabs: tuple[tuple[str | None, str | None], ...] = ()
    extra: dict = field(default_factory=dict)

@dataclass(frozen=True)
class StyleDefinition:
    style_id: str
    name: str
    style_type: str
    based_on: str | None
    paragraph: ParagraphStyle
    run: RunStyle

@dataclass(frozen=True)
class PageLayout:
    width: str | None
    height: str | None
    orientation: str | None
    margins: dict[str, str]

@dataclass(frozen=True)
class NumberingLevel:
    level: str
    number_format: str | None
    level_text: str | None
    start: str | None
    paragraph: ParagraphStyle
    run: RunStyle

@dataclass(frozen=True)
class NumberingDefinition:
    num_id: str
    abstract_num_id: str
    levels: tuple[NumberingLevel, ...]

@dataclass(frozen=True)
class DirectParagraphFormatting:
    paragraph: ParagraphStyle
    runs: tuple[RunStyle, ...]

@dataclass
class FormattingSet:
    fonts: list[FontSpec] = field(default_factory=list)
    colors: ColorPalette = field(default_factory=lambda: ColorPalette({}))
    theme_fonts: dict[str, ThemeFontSet] = field(default_factory=dict)
    settings: DocumentSettings = field(default_factory=lambda: DocumentSettings({}))
    styles: dict[str, StyleDefinition] = field(default_factory=dict)
    direct_paragraphs: dict[str, DirectParagraphFormatting] = field(default_factory=dict)
    page: PageLayout | None = None
    numbering: dict[str, NumberingDefinition] = field(default_factory=dict)
    raw_parts: dict[str, dict] = field(default_factory=dict)

    @staticmethod
    def _run_style(rpr: ET.Element | None) -> RunStyle:
        fonts = _child(rpr, "rFonts")
        color = _child(rpr, "color")
        return RunStyle(
            _attr(fonts, "ascii"), _attr(fonts, "hAnsi"), _attr(fonts, "eastAsia"),
            _attr(_child(rpr, "sz"), "val"), _child(rpr, "b") is not None,
            _child(rpr, "i") is not None, _attr(color, "val"),
            _attr(_child(rpr, "u"), "val"), _raw_properties(rpr),
        )

    @staticmethod
    def _paragraph_style(ppr: ET.Element | None) -> ParagraphStyle:
        spacing, ind = _child(ppr, "spacing"), _child(ppr, "ind")
        tabs_node = _child(ppr, "tabs")
        tabs = tuple((_attr(t, "val"), _attr(t, "pos")) for t in (tabs_node or []))
        jc = _child(ppr, "jc")
        return ParagraphStyle(
            _attr(jc, "val"), _attr(spacing, "before"), _attr(spacing, "after"), _attr(spacing, "line"),
            _attr(ind, "left"), _attr(ind, "right"), _attr(ind, "firstLine"), _attr(ind, "hanging"),
            tabs, _raw_properties(ppr),
        )

    @classmethod
    def load(cls, definitions: Path) -> "FormattingSet":
        fmt = definitions / "formatting"
        paths = {
            "word/styles.xml": fmt / "styles.json",
            "word/numbering.xml": fmt / "numbering.json",
            "word/settings.xml": fmt / "settings.json",
            "word/fontTable.xml": fmt / "font_table.json",
            "word/theme/theme1.xml": fmt / "theme.json",
        }
        raw = {name: json.loads(path.read_text(encoding="utf-8")) for name, path in paths.items()}

        # Font faces and their actual embedded-font relationship declarations.
        font_root = _xml_from_model(paths["word/fontTable.xml"])
        fonts = []
        for item in font_root.findall(W + "font"):
            embedded = tuple((child.tag.split("}")[-1], {k.split("}")[-1]: v for k, v in child.attrib.items()})
                             for child in item if "embed" in child.tag)
            fonts.append(FontSpec(_attr(item, "name", ""), _attr(_child(item, "family"), "val"),
                                  _attr(_child(item, "pitch"), "val"), embedded))

        # Theme palette, theme font schemes and explicit colors used by named styles.
        theme_root = _xml_from_model(paths["word/theme/theme1.xml"])
        theme_fonts = {}
        font_scheme = theme_root.find(".//" + A + "fontScheme")
        if font_scheme is not None:
            for role in ("majorFont", "minorFont"):
                group = font_scheme.find(A + role)
                if group is None: continue
                latin = group.find(A + "latin"); east_asian = group.find(A + "ea"); complex_script = group.find(A + "cs")
                overrides = {item.get("script", ""): item.get("typeface", "") for item in group.findall(A + "font")}
                theme_fonts[role] = ThemeFontSet(
                    font_scheme.get("name", ""),
                    latin.get("typeface", "") if latin is not None else "",
                    east_asian.get("typeface", "") if east_asian is not None else "",
                    complex_script.get("typeface", "") if complex_script is not None else "",
                    overrides)
        palette = {}
        scheme = theme_root.find(".//" + A + "clrScheme")
        if scheme is not None:
            for entry in scheme:
                color = next(iter(entry), None)
                if color is not None:
                    palette["theme:" + entry.tag.split("}")[-1]] = color.get("val") or color.get("lastClr") or ""

        styles_root = _xml_from_model(paths["word/styles.xml"])
        styles = {}
        for node in styles_root.findall(W + "style"):
            sid = _attr(node, "styleId", "")
            name = _attr(_child(node, "name"), "val", sid)
            ppr, rpr = _child(node, "pPr"), _child(node, "rPr")
            run = cls._run_style(rpr)
            if run.color: palette["style:" + sid] = run.color
            styles[sid] = StyleDefinition(sid, name, _attr(node, "type", ""),
                                          _attr(_child(node, "basedOn"), "val"),
                                          cls._paragraph_style(ppr), run)

        # Direct paragraph/run formatting is not necessarily represented by named styles.
        document_model = definitions / "document_structure.json"
        content_model = json.loads((definitions / "content.json").read_text(encoding="utf-8"))
        refs = [None] * sum(len(p["runs"]) for p in content_model["paragraphs"])
        for paragraph in content_model["paragraphs"]:
            for run in paragraph["runs"]:
                refs[run["ref"]] = run["text"]
        doc_root = _xml_from_model(document_model, refs)
        direct = {}
        for index, paragraph in enumerate(doc_root.iter(W + "p")):
            ppr = _child(paragraph, "pPr")
            runs = tuple(cls._run_style(_child(run, "rPr")) for run in paragraph.iter(W + "r"))
            for run_index, run in enumerate(runs):
                if run.color: palette[f"document:p{index:02d}:r{run_index:02d}"] = run.color
            direct[f"p{index:02d}"] = DirectParagraphFormatting(cls._paragraph_style(ppr), runs)

        # Section dimensions and margins (twips unless explicitly decimal).
        body = doc_root.find(W + "body")
        section = body.find(W + "sectPr") if body is not None else None
        page_size = _child(section, "pgSz")
        margins = _child(section, "pgMar")
        margin_values = ({key.split("}")[-1]: value for key, value in margins.attrib.items()} if margins is not None else {})
        page = PageLayout(_attr(page_size, "w"), _attr(page_size, "h"), _attr(page_size, "orient"), margin_values)

        # Numbering definitions, including bullet glyph, indents and run overrides.
        settings_root = _xml_from_model(paths["word/settings.xml"])
        settings = DocumentSettings(_raw_properties(settings_root))

        numbering_root = _xml_from_model(paths["word/numbering.xml"])
        abstract = {}
        for node in numbering_root.findall(W + "abstractNum"):
            aid = _attr(node, "abstractNumId", "")
            levels = []
            for lvl in node.findall(W + "lvl"):
                ppr, rpr = _child(lvl, "pPr"), _child(lvl, "rPr")
                levels.append(NumberingLevel(
                    _attr(lvl, "ilvl", "0"), _attr(_child(lvl, "numFmt"), "val"),
                    _attr(_child(lvl, "lvlText"), "val"), _attr(_child(lvl, "start"), "val"),
                    cls._paragraph_style(ppr), cls._run_style(rpr)))
            abstract[aid] = tuple(levels)
        numbering = {}
        for num in numbering_root.findall(W + "num"):
            nid = _attr(num, "numId", "")
            aid = _attr(_child(num, "abstractNumId"), "val", "")
            numbering[nid] = NumberingDefinition(nid, aid, abstract.get(aid, ()))
        return cls(fonts, ColorPalette(palette), theme_fonts, settings, styles, direct, page, numbering, raw)
