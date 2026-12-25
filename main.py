"""Renewed for Another Season — one line for make.fun."""

import os
from pathlib import Path

LINE = (
    "2026 was a slow-burn drama where the lead kept saying 'next week' — and somehow it got renewed for another season."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

# The line above is the whole entry; the program writes it verbatim.
