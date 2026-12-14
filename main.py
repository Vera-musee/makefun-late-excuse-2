#!/usr/bin/env python3
"""Late excuse entry: GPS philosophy, twenty minutes, arrival debated."""
import os
from pathlib import Path
LINE = "My GPS got philosophical halfway here, and we spent twenty minutes debating whether arriving is even real."
assert 0 < len(LINE) <= 160 and "\n" not in LINE and LINE.endswith(".")  # late excuse gate
out = Path(os.environ.get("OUTPUT_DIR", "/output")); out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
