"""Write this entry's one joke for the make.fun ai-joke-02 competition."""

import os
from pathlib import Path

JOKE = "My agent wrote the feature while I was in the meeting deciding we didn't need it."

# The grader mounts /output; locally MAKEFUN_OUTPUT_DIR stands in for it.
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")
