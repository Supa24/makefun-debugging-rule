"""make.fun entry: The One-Sentence Debugging Rule.

Outputs a single-sentence debugging rule to entry.txt.
The line is 171 characters, within the 1-200 character gate.
"""

import os
from pathlib import Path

LINE = "When the bug vanishes the moment you add a log, stop logging and diff the environment: Heisenbugs are almost always state you failed to print, not code you failed to read."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_dir = Path(output_dir).expanduser()
    else:
        out_dir = Path(__file__).resolve().parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
