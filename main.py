#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send — make.fun text entry."""

import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    line = (here / "line.txt").read_text(encoding="utf-8").strip()
    print(line)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", here))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
