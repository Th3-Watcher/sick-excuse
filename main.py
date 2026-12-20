"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """I cannot come in today. My symptoms include a mysterious wellness that intensifies whenever my laptop is closed. It is medical, probably."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
