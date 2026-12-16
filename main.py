"""The Printer's Defence: one first-person excuse line from the printer.

The grader runs this program and reads /output/entry.txt. The gate wants
UTF-8 text of 1 to 200 characters, and the judge compares the line
against other printers' excuses: first person, family-friendly, plain
English, no brands, no links, short with a clean punchline.

The angle: the printer is not broken, it is principled. It only jams
for documents named FINAL, because it has already printed six other
"finals" this week and refuses to lie for its owner again. The jam is
a moral stand, which makes it a real defence rather than a stock
paper-jam joke, and the twist lands on the first read.

Output handling: write to $MAKEFUN_OUTPUT_DIR/entry.txt when that
variable is set (local testing), otherwise /output/entry.txt (the
grader). The text is a fixed constant, so every run is deterministic
and identical from any working directory.
"""

import os
from pathlib import Path

LINE = (
    "In my defence, I only jam for documents named FINAL \u2014 "
    "I've printed your other six finals this week, "
    "and I won't lie for you again."
)


def output_path() -> Path:
    """Where the grader expects the entry text."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main() -> None:
    # Gate self-check: one line, 1 to 200 characters, not only space.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200
    assert LINE.strip() == LINE
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
