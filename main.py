"""Write one midnight text from a pillow to entry.txt."""

import os
from pathlib import Path

LINE = "we need to talk. you hug me, drool on me, then flip me over like I'm the one who got too warm."


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
