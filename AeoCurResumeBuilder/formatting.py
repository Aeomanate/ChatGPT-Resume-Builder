"""Named paragraph/run styles and page geometry."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any

class FormattingSet:
    def __init__(self, data: dict[str, Any]):
        self.data = data
        self.paragraph_styles = data["paragraph_styles"]
        self.run_styles = data["run_styles"]
        self.page = data["page"]
    @classmethod
    def load(cls, path: Path) -> "FormattingSet":
        data = json.loads(path.read_text(encoding="utf-8"))
        if data.get("schema_version") != 1: raise ValueError("Expected formatting schema version 1")
        if not data.get("paragraph_styles") or not data.get("run_styles"): raise ValueError("Formatting definitions are incomplete")
        return cls(data)
