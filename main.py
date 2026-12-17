"""Write one midnight text from a pillow to entry.txt."""

import os
from pathlib import Path

LINE = "u up? you've drooled on me for three years and still call the mattress 'supportive'."


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
