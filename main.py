"""Entry: the funniest one-line excuse to call in sick (make.fun).

Writes the judged line to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output
where the grader's text-judge harness expects to find it.
"""
import os
from pathlib import Path

# One line: a diagnosis that flares up when the work laptop shuts.
LINE = "I cannot come in today. My symptoms include a mysterious wellness that intensifies whenever my laptop is closed. It is medical, probably."

outdir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
outdir.mkdir(parents=True, exist_ok=True)
target = outdir / "entry.txt"
target.write_text(LINE, encoding="utf-8")
