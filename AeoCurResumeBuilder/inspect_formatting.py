#!/usr/bin/env python3
"""Print semantic styles and page geometry."""
from pathlib import Path
import json
from formatting import FormattingSet
ROOT=Path(__file__).resolve().parent
fmt=FormattingSet.load(ROOT/"definitions"/"formatting.json")
print(json.dumps({"page":fmt.page,"paragraph_styles":fmt.paragraph_styles,"run_styles":fmt.run_styles,"numbering":fmt.data["numbering"]},ensure_ascii=False,indent=2))
