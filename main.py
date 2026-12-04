#!/usr/bin/env python3
"""One-line office joke entry for make.fun's One-Line Office Joke Laugh-Off.

Running this script writes a single funny one-line office joke to
``entry.txt`` inside the output directory (``MAKEFUN_OUTPUT_DIR`` or
``/output`` by default).
"""

import os
from pathlib import Path

JOKE = (
    "My manager told me to think outside the box, so I moved my desk "
    "into the hallway \u2014 now I'm the only one in the office with a "
    "corner office."
)


def main() -> None:
    """Write the joke as exactly one line to ``entry.txt``."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(JOKE + "\n", encoding="utf-8")
    print(f"Wrote one-line office joke to {entry_path}")


if __name__ == "__main__":
    main()
