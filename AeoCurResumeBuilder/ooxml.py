"""Generate OOXML from semantic content and named styles."""
from __future__ import annotations
import xml.etree.ElementTree as ET
import math
import struct
from functools import lru_cache
from pathlib import Path
from typing import Any

from font_embedding import font_guid, font_part_name

W="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKG="http://schemas.openxmlformats.org/package/2006/relationships"
CT="http://schemas.openxmlformats.org/package/2006/content-types"
A="http://schemas.openxmlformats.org/drawingml/2006/main"
XML="http://www.w3.org/XML/1998/namespace"
NS={"w":W,"r":R,"rel":PKG,"ct":CT,"a":A}
for prefix,uri in NS.items(): ET.register_namespace(prefix,uri)

def q(tag: str, ns: str=W) -> str: return f"{{{ns}}}{tag}"
def el(parent: ET.Element, tag: str, attrs: dict[str,Any]|None=None) -> ET.Element:
    parent_tag=parent.tag
    ns=parent_tag[1:].split("}",1)[0] if isinstance(parent_tag,str) and parent_tag.startswith("{") else W
    encoded={}
    for key,value in (attrs or {}).items():
        if ":" in key:
            prefix,name=key.split(":",1); encoded[q(name,NS[prefix])]=str(value)
        else: encoded[key if ns in (PKG,CT) else q(key,ns)]=str(value)
    return ET.SubElement(parent,q(tag,ns),encoded)
def xml(root: ET.Element) -> bytes:
    root_tag=root.tag
    namespace=root_tag[1:].split("}",1)[0] if isinstance(root_tag,str) and root_tag.startswith("{") else ""
    if namespace in (PKG,CT): ET.register_namespace("",namespace)
    return ET.tostring(root,encoding="UTF-8",xml_declaration=True,short_empty_elements=True)
def pid(name: str) -> str: return "P"+"".join(x.capitalize() for x in name.split("_"))
def rid(name: str) -> str: return "R"+"".join(x.capitalize() for x in name.split("_"))
def fonts(parent: ET.Element,name: str) -> None: el(parent,"rFonts",{"ascii":name,"hAnsi":name,"eastAsia":name,"cs":name})
def run_props(parent: ET.Element,spec: dict[str,Any],default_font: str) -> None:
    fonts(parent,spec.get("font",default_font))
    if spec.get("bold"): el(parent,"b"); el(parent,"bCs")
    if spec.get("italic"): el(parent,"i"); el(parent,"iCs")
    if spec.get("underline"): el(parent,"u",{"val":spec["underline"]})
    if spec.get("color"): el(parent,"color",{"val":spec["color"]})
    if spec.get("size"): el(parent,"sz",{"val":spec["size"]}); el(parent,"szCs",{"val":spec["size"]})


@lru_cache(maxsize=8)
def _font_tables(path: str) -> tuple[bytes,int,list[int],int,int]:
    data=Path(path).read_bytes()
    table_count=struct.unpack_from(">H",data,4)[0]
    tables={}
    for index in range(table_count):
        pos=12+index*16
        tag=data[pos:pos+4].decode("ascii")
        tables[tag]=struct.unpack_from(">I",data,pos+8)[0]
    units=struct.unpack_from(">H",data,tables["head"]+18)[0]
    metric_count=struct.unpack_from(">H",data,tables["hhea"]+34)[0]
    glyph_count=struct.unpack_from(">H",data,tables["maxp"]+4)[0]
    cmap=tables["cmap"]
    subtable=None
    for index in range(struct.unpack_from(">H",data,cmap+2)[0]):
        pos=cmap+4+index*8
        candidate=cmap+struct.unpack_from(">I",data,pos+4)[0]
        if struct.unpack_from(">H",data,candidate)[0]==4:
            subtable=candidate
            break
    if subtable is None: raise ValueError(f"Font has no BMP format-4 cmap: {path}")
    hmtx=tables["hmtx"]
    advances=[struct.unpack_from(">H",data,hmtx+index*4)[0] for index in range(metric_count)]
    advances.extend([advances[-1]]*(glyph_count-metric_count))
    segments=struct.unpack_from(">H",data,subtable+6)[0]//2
    return data,units,advances,subtable,segments

def _glyph_index(data: bytes,subtable: int,segment_count: int,codepoint: int) -> int:
    if codepoint>0xFFFF: return 0
    end_codes=subtable+14
    start_codes=end_codes+segment_count*2+2
    deltas=start_codes+segment_count*2
    ranges=deltas+segment_count*2
    for index in range(segment_count):
        end=struct.unpack_from(">H",data,end_codes+index*2)[0]
        if codepoint>end: continue
        start=struct.unpack_from(">H",data,start_codes+index*2)[0]
        if codepoint<start: return 0
        delta=struct.unpack_from(">h",data,deltas+index*2)[0]
        range_pos=ranges+index*2
        range_offset=struct.unpack_from(">H",data,range_pos)[0]
        if range_offset==0: return (codepoint+delta)&0xFFFF
        glyph_pos=range_pos+range_offset+2*(codepoint-start)
        glyph=struct.unpack_from(">H",data,glyph_pos)[0]
        return (glyph+delta)&0xFFFF if glyph else 0
    return 0

def skill_column_widths(rows: list[Any],fmt: dict[str,Any],font_paths: dict[str,Path]) -> tuple[int,int]:
    max_label_width=0
    for row in rows:
        width=0.0
        for item in row.data["label"]:
            style=fmt["run_styles"][item["style"]]
            bold=bool(style.get("bold")); italic=bool(style.get("italic"))
            face="bold_italic" if bold and italic else "bold" if bold else "italic" if italic else "regular"
            data,units,advances,cmap,segments=_font_tables(str(font_paths[face]))
            size=style.get("size",fmt["default_size"])
            width+=sum(advances[_glyph_index(data,cmap,segments,ord(char))] for char in item["text"])*size*10/units
        max_label_width=max(max_label_width,math.ceil(width))
    spec=fmt["tables"]["skills"]
    label_width=max_label_width+spec["label_padding"]
    page=fmt["page"]; margins=page["margins"]
    content_width=page["width"]-margins["left"]-margins["right"]
    if label_width > content_width * 0.30:
        raise ValueError("Skill labels must fit on one line within 30% of the available width")
    if label_width>=content_width: raise ValueError("Skill labels leave no room for values")
    return label_width,content_width-label_width

def build_styles(fmt: dict[str,Any]) -> bytes:
    root=ET.Element(q("styles")); defaults=el(root,"docDefaults")
    rp=el(el(defaults,"rPrDefault"),"rPr"); fonts(rp,fmt["default_font"])
    el(rp,"sz",{"val":fmt["default_size"]}); el(rp,"szCs",{"val":fmt["default_size"]}); el(rp,"color",{"val":fmt["default_color"]})
    pp=el(el(defaults,"pPrDefault"),"pPr"); el(pp,"spacing",{"line":240,"lineRule":"auto"})
    normal=el(root,"style",{"type":"paragraph","default":1,"styleId":"Normal"}); el(normal,"name",{"val":"Normal"}); el(normal,"qFormat")
    for name,spec in fmt["paragraph_styles"].items():
        s=el(root,"style",{"type":"paragraph","styleId":pid(name)}); el(s,"name",{"val":name.replace("_"," ").title()}); el(s,"basedOn",{"val":"Normal"})
        ppr=el(s,"pPr"); el(ppr,"spacing",{"before":spec.get("before",0),"after":spec.get("after",0),"line":spec.get("line",240),"lineRule":"auto"})
        if spec.get("alignment"): el(ppr,"jc",{"val":spec["alignment"]})
        if spec.get("tabs"):
            tab_stops=el(ppr,"tabs")
            for stop in spec["tabs"]: el(tab_stops,"tab",{"val":stop.get("alignment","left"),"pos":stop["position"]})
        if "left" in spec: el(ppr,"ind",{"left":spec["left"],"hanging":spec.get("hanging",0)})
        if spec.get("keep_with_next"): el(ppr,"keepNext")
        if spec.get("base_size") or spec.get("base_color"):
            rpr=el(s,"rPr"); fonts(rpr,fmt["default_font"]); size=spec.get("base_size",fmt["default_size"])
            el(rpr,"sz",{"val":size}); el(rpr,"szCs",{"val":size})
            if spec.get("base_color"): el(rpr,"color",{"val":spec["base_color"]})
    for name,spec in fmt["run_styles"].items():
        s=el(root,"style",{"type":"character","styleId":rid(name)}); el(s,"name",{"val":name.replace("_"," ").title()}); el(s,"basedOn",{"val":"DefaultParagraphFont"})
        run_props(el(s,"rPr"),spec,fmt["default_font"])
    return xml(root)

def append_runs(paragraph: ET.Element,items: list[dict[str,Any]],link_ids: dict[str,str]) -> None:
    for item in items:
        if item.get("type")=="tab": el(el(paragraph,"r"),"tab"); continue
        if item.get("type")=="break": el(el(paragraph,"r"),"br"); continue
        parent=paragraph
        if item.get("link"): parent=el(paragraph,"hyperlink",{"r:id":link_ids[item["link"]]})
        run=el(parent,"r"); el(el(run,"rPr"),"rStyle",{"val":rid(item["style"])})
        t=el(run,"t"); t.text=item["text"]
        if t.text[:1].isspace() or t.text[-1:].isspace() or "  " in t.text: t.set(q("space",XML),"preserve")

def append_skill_table(body: ET.Element,rows: list[Any],fmt: dict[str,Any],link_ids: dict[str,str],font_paths: dict[str,Path]) -> None:
    spec=fmt["tables"]["skills"]
    label_width,value_width=skill_column_widths(rows,fmt,font_paths)
    table=el(body,"tbl"); props=el(table,"tblPr")
    el(props,"tblW",{"w":label_width+value_width,"type":"dxa"})
    borders=el(props,"tblBorders")
    for edge in ("top","left","bottom","right","insideH","insideV"):
        el(borders,edge,{"val":"nil"})
    el(props,"tblLayout",{"type":"fixed"})
    margins=el(props,"tblCellMar")
    for edge in ("top","left","bottom","right"):
        el(margins,edge,{"w":spec["cell_margin"],"type":"dxa"})
    grid=el(table,"tblGrid")
    el(grid,"gridCol",{"w":label_width}); el(grid,"gridCol",{"w":value_width})
    for row in rows:
        tr=el(table,"tr")
        for field in ("label","value"):
            tc=el(tr,"tc"); tcpr=el(tc,"tcPr")
            el(tcpr,"tcW",{"w":label_width if field=="label" else value_width,"type":"dxa"})
            p=el(tc,"p"); ppr=el(p,"pPr"); el(ppr,"pStyle",{"val":pid(row.data["style"])})
            append_runs(p,row.data[field],link_ids)

def build_document(doc: Any, fmt: dict[str, Any], link_ids: dict[str, str],
                   num_ids: dict[str, int], font_paths: dict[str, Path]) -> bytes:
    root = ET.Element(q("document"))
    body = el(root, "body")
    bookmark_id = 0
    index = 0

    while index < len(doc.paragraphs):
        paragraph = doc.paragraphs[index]
        if paragraph.data.get("kind") == "skill":
            rows = []
            while index < len(doc.paragraphs) and doc.paragraphs[index].data.get("kind") == "skill":
                rows.append(doc.paragraphs[index])
                index += 1
            append_skill_table(body, rows, fmt, link_ids, font_paths)
            continue

        data = paragraph.data
        element = el(body, "p")
        properties = el(element, "pPr")
        el(properties, "pStyle", {"val": pid(data["style"])})

        list_spec = data.get("list")
        if list_spec:
            numbering = el(properties, "numPr")
            el(numbering, "ilvl", {"val": list_spec.get("level", 0)})
            el(numbering, "numId", {"val": num_ids[list_spec["group"]]})

        bookmark_ids = []
        for name in data.get("bookmarks", []):
            bookmark_ids.append(bookmark_id)
            el(element, "bookmarkStart", {"id": bookmark_id, "name": name})
            bookmark_id += 1

        append_runs(element, data["runs"], link_ids)
        for value in bookmark_ids:
            el(element, "bookmarkEnd", {"id": value})
        index += 1

    section = el(body, "sectPr")
    page = fmt["page"]
    el(section, "pgSz", {
        "w": page["width"],
        "h": page["height"],
        "orient": page["orientation"],
    })
    margins = page["margins"]
    el(section, "pgMar", {
        "top": margins["top"],
        "right": margins["right"],
        "bottom": margins["bottom"],
        "left": margins["left"],
        "header": margins["header"],
        "footer": margins["footer"],
    })
    return xml(root)

def build_numbering(groups: list[str], fmt: dict[str, Any]) -> bytes:
    root = ET.Element(q("numbering"))
    spec = fmt["numbering"]
    abstract = el(root, "abstractNum", {"abstractNumId": 1})
    el(abstract, "multiLevelType", {"val": "singleLevel"})

    level = el(abstract, "lvl", {"ilvl": 0})
    el(level, "start", {"val": 1})
    el(level, "numFmt", {"val": spec["format"]})
    el(level, "lvlText", {"val": spec["text"]})
    el(level, "lvlJc", {"val": "left"})

    paragraph_properties = el(level, "pPr")
    tabs = el(paragraph_properties, "tabs")
    el(tabs, "tab", {"val": "num", "pos": spec["left"]})
    el(paragraph_properties, "ind", {
        "left": spec["left"],
        "hanging": spec["hanging"],
    })
    font = spec.get("font", fmt["default_font"])
    run_props(el(level, "rPr"), {"font": font}, font)

    for index, _group in enumerate(groups, 1):
        numbering = el(root, "num", {"numId": index})
        el(numbering, "abstractNumId", {"val": 1})
    return xml(root)

def build_settings(fmt: dict[str,Any]) -> bytes:
    root=ET.Element(q("settings")); el(root,"embedTrueTypeFonts"); el(root,"defaultTabStop",{"val":fmt["default_tab_stop"]})
    compat=el(root,"compat"); el(compat,"compatSetting",{"name":"compatibilityMode","uri":"http://schemas.microsoft.com/office/word","val":15})
    return xml(root)

def build_font_table(fmt: dict[str,Any]) -> tuple[bytes,bytes]:
    root=ET.Element(q("fonts")); font=el(root,"font",{"name":fmt["default_font"]}); el(font,"family",{"val":"swiss"})
    faces=(("embedRegular","regular","rId1"),("embedBold","bold","rId2"),("embedItalic","italic","rId3"),("embedBoldItalic","bold_italic","rId4"))
    for tag,face,rid_value in faces:
        target=fmt["fonts"][face]
        el(font,tag,{"fontKey":"{"+font_guid(target)+"}","r:id":rid_value,"subsetted":0})
    rel=ET.Element(q("Relationships",PKG))
    for index,face in enumerate(("regular","bold","italic","bold_italic"),1):
        target=font_part_name(fmt["fonts"][face])
        el(rel,"Relationship",{"Id":f"rId{index}","Type":"http://schemas.openxmlformats.org/officeDocument/2006/relationships/font","Target":f"fonts/{target}"})
    return xml(root),xml(rel)

def build_document_rels(links: dict[str, str]) -> bytes:
    root = ET.Element(q("Relationships", PKG))
    internal_parts = (
        ("rId1", "styles", "styles.xml"),
        ("rId2", "numbering", "numbering.xml"),
        ("rId3", "settings", "settings.xml"),
        ("rId4", "fontTable", "fontTable.xml"),
        ("rId5", "theme", "theme/theme1.xml"),
    )
    for relationship_id, kind, target in internal_parts:
        el(root, "Relationship", {
            "Id": relationship_id,
            "Type": f"http://schemas.openxmlformats.org/officeDocument/2006/relationships/{kind}",
            "Target": target,
        })
    for target, relationship_id in links.items():
        el(root, "Relationship", {
            "Id": relationship_id,
            "Type": "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
            "Target": target,
            "TargetMode": "External",
        })
    return xml(root)

def build_root_rels() -> bytes:
    root=ET.Element(q("Relationships",PKG)); el(root,"Relationship",{"Id":"rId1","Type":"http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument","Target":"word/document.xml"})
    return xml(root)

def build_content_types() -> bytes:
    root=ET.Element(q("Types",CT))
    el(root,"Default",{"Extension":"rels","ContentType":"application/vnd.openxmlformats-package.relationships+xml"})
    el(root,"Default",{"Extension":"xml","ContentType":"application/xml"}); el(root,"Default",{"Extension":"odttf","ContentType":"application/vnd.openxmlformats-officedocument.obfuscatedFont"})
    overrides={"/word/document.xml":"application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml","/word/styles.xml":"application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml","/word/numbering.xml":"application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml","/word/settings.xml":"application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml","/word/fontTable.xml":"application/vnd.openxmlformats-officedocument.wordprocessingml.fontTable+xml","/word/theme/theme1.xml":"application/vnd.openxmlformats-officedocument.theme+xml"}
    for name,typ in overrides.items(): el(root,"Override",{"PartName":name,"ContentType":typ})
    return xml(root)

def build_theme(fmt: dict[str,Any]) -> bytes:
    root=ET.Element(q("theme",A),{"name":"Resume Theme"})
    elements=ET.SubElement(root,q("themeElements",A))
    colors=ET.SubElement(elements,q("clrScheme",A),{"name":"Resume"})
    scheme=[("dk1","171717"),("lt1","FFFFFF"),("dk2","434343"),("lt2","F2F2F2"),
            ("accent1","1155CC"),("accent2","5B9BD5"),("accent3","70AD47"),
            ("accent4","ED7D31"),("accent5","A5A5A5"),("accent6","FFC000"),
            ("hlink","1155CC"),("folHlink","7030A0")]
    for key,color in scheme:
        node=ET.SubElement(colors,q(key,A))
        ET.SubElement(node,q("srgbClr",A),{"val":color})
    font_scheme=ET.SubElement(elements,q("fontScheme",A),{"name":fmt["default_font"]})
    for kind in ("majorFont","minorFont"):
        group=ET.SubElement(font_scheme,q(kind,A))
        ET.SubElement(group,q("latin",A),{"typeface":fmt["default_font"]})
        ET.SubElement(group,q("ea",A),{"typeface":""})
        ET.SubElement(group,q("cs",A),{"typeface":""})
    fmt_scheme=ET.SubElement(elements,q("fmtScheme",A),{"name":"Resume"})
    fills=ET.SubElement(fmt_scheme,q("fillStyleLst",A))
    for _ in range(3):
        fill=ET.SubElement(fills,q("solidFill",A))
        ET.SubElement(fill,q("schemeClr",A),{"val":"phClr"})
    lines=ET.SubElement(fmt_scheme,q("lnStyleLst",A))
    for width in (6350,12700,19050):
        line=ET.SubElement(lines,q("ln",A),{"w":str(width),"cap":"flat","cmpd":"sng","algn":"ctr"})
        fill=ET.SubElement(line,q("solidFill",A))
        ET.SubElement(fill,q("schemeClr",A),{"val":"phClr"})
        ET.SubElement(line,q("prstDash",A),{"val":"solid"})
        ET.SubElement(line,q("miter",A),{"lim":"800000"})
    effects=ET.SubElement(fmt_scheme,q("effectStyleLst",A))
    for _ in range(3):
        style=ET.SubElement(effects,q("effectStyle",A))
        ET.SubElement(style,q("effectLst",A))
    backgrounds=ET.SubElement(fmt_scheme,q("bgFillStyleLst",A))
    for _ in range(3):
        fill=ET.SubElement(backgrounds,q("solidFill",A))
        ET.SubElement(fill,q("schemeClr",A),{"val":"phClr"})
    ET.SubElement(root,q("extraClrSchemeLst",A))
    return xml(root)

def build_parts(doc: Any, fmt: dict[str, Any],
                font_paths: dict[str, Path]) -> tuple[dict[str, bytes], dict[str, str]]:
    links = []
    groups = []
    for paragraph in doc.paragraphs:
        list_spec = paragraph.data.get("list")
        if list_spec and list_spec["group"] not in groups:
            groups.append(list_spec["group"])

        fields = ("label", "value") if paragraph.data.get("kind") == "skill" else ("runs",)
        for field in fields:
            for item in paragraph.data[field]:
                target = item.get("link")
                if target and target not in links:
                    links.append(target)

    link_ids = {target: f"rId{index + 6}" for index, target in enumerate(links)}
    number_ids = {group: index for index, group in enumerate(groups, 1)}
    font_table, font_relationships = build_font_table(fmt)

    parts = {
        "[Content_Types].xml": build_content_types(),
        "_rels/.rels": build_root_rels(),
        "word/document.xml": build_document(doc, fmt, link_ids, number_ids, font_paths),
        "word/styles.xml": build_styles(fmt),
        "word/numbering.xml": build_numbering(groups, fmt),
        "word/settings.xml": build_settings(fmt),
        "word/fontTable.xml": font_table,
        "word/theme/theme1.xml": build_theme(fmt),
        "word/_rels/document.xml.rels": build_document_rels(link_ids),
        "word/_rels/fontTable.xml.rels": font_relationships,
    }
    return parts, link_ids

