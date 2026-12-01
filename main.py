"""make.fun entry: Your Fridge's Worst Advice.

Writes the one line of terrible advice to entry.txt.
"""

import os
from pathlib import Path

# One line of terrible advice a smart fridge gives its owner.
# One line, 115 characters, within the 1-280 character limit.
# Entry is 115 chars of a 280-char limit; entry.txt has no trailing newline.
WORD = "Your fridge here: those leftovers aren't expired, they're marinating in regret; eat them now, before they unionize."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()
