import os
from pathlib import Path

ENTRY = "Dear Management, I resign effective immediately: three years of emotional support, and you still close the bathroom door like I'm not head of security."

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
