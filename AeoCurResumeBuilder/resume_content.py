"""Semantic resume content model; no OOXML or extracted-document references."""
from __future__ import annotations
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

@dataclass(frozen=True)
class ResumeParagraph:
    data: dict[str, Any]
    @property
    def id(self) -> str:
        return self.data["id"]
    @property
    def text(self) -> str:
        out = []
        fields = ("label", "value") if self.data.get("kind") == "skill" else ("runs",)
        for field in fields:
            for item in self.data[field]:
                if "text" in item: out.append(item["text"])
                elif item.get("type") == "tab": out.append("\t")
                elif item.get("type") == "break": out.append("\n")
        return "".join(out)

@dataclass
class ResumeDocument:
    paragraphs: list[ResumeParagraph]
    source_path: Path
    @classmethod
    def load(cls, path: Path, formatting: dict[str, Any]) -> "ResumeDocument":
        raw = json.loads(path.read_text(encoding="utf-8"))
        if raw.get("schema_version") != 3: raise ValueError("Expected content schema version 3")
        model = cls([ResumeParagraph(p) for p in raw.get("paragraphs", [])], path)
        model.validate(formatting)
        return model
    def validate(self, formatting: dict[str, Any]) -> None:
        ids, bookmarks = set(), set()
        for p in self.paragraphs:
            d = p.data
            if not d.get("id") or d["id"] in ids: raise ValueError(f"Missing or duplicate paragraph id: {d.get('id')!r}")
            ids.add(d["id"])
            if d.get("style") not in formatting["paragraph_styles"]: raise ValueError(f"{p.id}: unknown paragraph style")
            fields = ("label", "value") if d.get("kind") == "skill" else ("runs",)
            if d.get("kind") == "skill":
                if d.get("style") != "skill" or "runs" in d: raise ValueError(f"{p.id}: invalid skill row structure")
                if any("text" not in item for field in ("label", "value") for item in d.get(field, [])):
                    raise ValueError(f"{p.id}: skill fields must contain text runs only")
            elif not d.get("runs"):
                raise ValueError(f"{p.id}: paragraph has no inline elements")
            for field in fields:
                if not d.get(field): raise ValueError(f"{p.id}: missing {field}")
                for item in d[field]:
                    if "text" in item:
                        if not item["text"]: raise ValueError(f"{p.id}: empty text run")
                        if item.get("style") not in formatting["run_styles"]: raise ValueError(f"{p.id}: unknown run style")
                        if "link" in item and not item["link"].startswith(("https://", "http://", "mailto:")): raise ValueError(f"{p.id}: invalid hyperlink")
                    elif item.get("type") not in {"tab", "break"}: raise ValueError(f"{p.id}: invalid inline element {item!r}")
            for name in d.get("bookmarks", []):
                if name in bookmarks: raise ValueError(f"Duplicate bookmark: {name}")
                bookmarks.add(name)
            if d.get("list", {}).get("level", 0) < 0: raise ValueError(f"{p.id}: invalid list level")
    def by_id(self, paragraph_id: str) -> ResumeParagraph:
        for p in self.paragraphs:
            if p.id == paragraph_id: return p
        raise KeyError(paragraph_id)
    def plain_text(self) -> list[str]:
        return [p.text for p in self.paragraphs]
    def save(self) -> None:
        self.source_path.write_text(json.dumps({"schema_version": 3, "paragraphs": [p.data for p in self.paragraphs]}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
