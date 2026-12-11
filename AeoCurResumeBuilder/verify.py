"""Validate semantic inputs and formatting definitions; never inspect generated documents."""
from __future__ import annotations
import argparse
from pathlib import Path
from formatting import FormattingSet
from resume_content import ResumeDocument
def validate_inputs(content_path: Path, formatting_path: Path) -> tuple[ResumeDocument, FormattingSet]:
    formatting = FormattingSet.load(formatting_path)
    document = ResumeDocument.load(content_path, formatting.data)
    return document, formatting
def main() -> None:
    root = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--content", type=Path, default=root / "definitions" / "content.json")
    parser.add_argument("--formatting", type=Path, default=root / "definitions" / "formatting.json")
    args = parser.parse_args()
    validate_inputs(args.content, args.formatting)
    print("[verify] Semantic content and formatting definitions are valid")
if __name__ == "__main__": main()
