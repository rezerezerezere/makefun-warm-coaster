import os
from pathlib import Path

line = (Path(__file__).parent / "line.txt").read_text(encoding="utf-8").strip()
assert "\n" not in line, "entry must be one line"
assert len(line) <= 150, "entry must stay at least 10 characters under the 160 cap"
assert "your mug" in line
assert "9:04" in line and "warm coaster" in line
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line + "\n", encoding="utf-8")
print(line)
