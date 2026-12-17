"""Write a group-chat-ending reply to entry.txt."""

import os
from pathlib import Path

LINE = "Everyone calm down, nobody is winning this argument and we all know it."


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
