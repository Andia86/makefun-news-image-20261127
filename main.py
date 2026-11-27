"""news-image-20261127 entry program (Python 3.13, standard library only).

The entry image — a broadsheet summing up Friday 27 November 2026's world
news in one 1024x1024 picture — is the entry.png beside this file, drawn by
render.py from the verified pool in news_data.py. This program copies it to
the output directory as entry.png, byte for byte, so the grader's two runs
always agree.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    # The name stays entry.png whatever the image format, per the rules.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", out_dir / "entry.png")


if __name__ == "__main__":
    main()
