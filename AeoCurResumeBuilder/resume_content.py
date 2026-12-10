#!/usr/bin/env python3
"""Editable resume text model. Formatting and OOXML structure live elsewhere."""
from __future__ import annotations
from dataclasses import dataclass, field
import json
from pathlib import Path

@dataclass
class TextFragment:
    ref: int
    text: str

@dataclass
class ParagraphContent:
    id: str
    kind: str
    fragments: list[TextFragment] = field(default_factory=list)
    list_definition: dict | None = None
    tab_count: int = 0

    @property
    def text(self) -> str:
        return "".join(fragment.text for fragment in self.fragments)

    def replace_text(self, value: str) -> None:
        """Replace a plain one-fragment paragraph without changing its formatting."""
        if len(self.fragments) != 1:
            raise ValueError(f"{self.id} has {len(self.fragments)} styled fragments; edit its fragments individually")
        self.fragments[0].text = value

    def edit_fragment(self, ref: int, value: str) -> None:
        for fragment in self.fragments:
            if fragment.ref == ref:
                fragment.text = value
                return
        raise KeyError(f"Text reference {ref} does not belong to {self.id}")

@dataclass
class SkillRow:
    paragraph_id: str
    label_refs: list[int]
    value_refs: list[int]
    tab_count: int

    def label(self, content: "ResumeContent") -> str:
        return content.text_for_refs(self.label_refs)

    def value(self, content: "ResumeContent") -> str:
        return content.text_for_refs(self.value_refs)

    def set_label(self, content: "ResumeContent", value: str) -> None:
        content.set_refs(self.label_refs, value)

    def set_value(self, content: "ResumeContent", value: str) -> None:
        content.set_refs(self.value_refs, value)

@dataclass
class ResumeContent:
    paragraphs: list[ParagraphContent]
    skills: list[SkillRow]

    @classmethod
    def load(cls, path: Path) -> "ResumeContent":
        raw = json.loads(path.read_text(encoding="utf-8"))
        paragraphs = [ParagraphContent(
            id=p["id"], kind=p["kind"],
            fragments=[TextFragment(int(r["ref"]), r["text"]) for r in p["runs"]],
            list_definition=p.get("list"), tab_count=int(p.get("tab_count", 0)),
        ) for p in raw["paragraphs"]]
        skills = [SkillRow(s["paragraph_id"], s["label_refs"], s["value_refs"], s["tab_count"]) for s in raw["skills"]]
        model = cls(paragraphs, skills)
        model.validate()
        return model

    def validate(self) -> None:
        refs = [f.ref for p in self.paragraphs for f in p.fragments]
        if len(refs) != len(set(refs)):
            raise ValueError("A text reference is defined more than once")
        if sorted(refs) != list(range(len(refs))):
            raise ValueError("Text references must be contiguous and start at zero")
        known = {p.id for p in self.paragraphs}
        if any(s.paragraph_id not in known for s in self.skills):
            raise ValueError("Skill row references an unknown paragraph")

    def by_id(self, paragraph_id: str) -> ParagraphContent:
        return next(p for p in self.paragraphs if p.id == paragraph_id)

    def text_for_refs(self, refs: list[int]) -> str:
        lookup = {f.ref: f.text for p in self.paragraphs for f in p.fragments}
        return "".join(lookup[r] for r in refs)

    def set_refs(self, refs: list[int], value: str) -> None:
        fragments = {f.ref: f for p in self.paragraphs for f in p.fragments}
        if not refs:
            raise ValueError("Cannot assign text to an empty fragment group")
        fragments[refs[0]].text = value
        for ref in refs[1:]:
            fragments[ref].text = ""

    def text_nodes(self) -> list[str]:
        values = [None] * sum(len(p.fragments) for p in self.paragraphs)
        for p in self.paragraphs:
            for fragment in p.fragments:
                values[fragment.ref] = fragment.text
        if any(value is None for value in values):
            raise ValueError("Missing text reference")
        return values

    def save(self, path: Path) -> None:
        raw = {
            "schema_version": 2,
            "paragraphs": [{
                "id": p.id, "kind": p.kind,
                "runs": [{"ref": f.ref, "text": f.text} for f in p.fragments],
                "list": p.list_definition, "tab_count": p.tab_count,
            } for p in self.paragraphs],
            "skills": [{
                "paragraph_id": s.paragraph_id, "label_refs": s.label_refs,
                "value_refs": s.value_refs, "tab_count": s.tab_count,
            } for s in self.skills],
        }
        path.write_text(json.dumps(raw, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
