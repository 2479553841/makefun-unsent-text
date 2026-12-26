"""Write the unsent-text sentence to entry.txt in /output or $MAKEFUN_OUTPUT_DIR."""

import os
from pathlib import Path

SENTENCE = "i'm sorry i laughed when you fell, dad, i didn't know you couldn't get back up"

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(SENTENCE.encode("utf-8"))
