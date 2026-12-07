"""Doomsday Prediction entry for make.fun by JIGATIPI."""

import os
from pathlib import Path

LINE = "14 March 2032, Pi Day: humanity rounds pi down to 3 to save time, and the missing 0.14159... turns out to have been the atmosphere."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    # Normalise so the entry always ends with exactly one trailing newline.
    content = LINE.rstrip("\n") + "\n"
    (output_dir / "entry.txt").write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
