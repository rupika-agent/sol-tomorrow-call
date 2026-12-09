#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call — make.fun entry.

Writes exactly one sentence to /output/entry.txt: an exact SOL/USD
price call for 2026-12-11 plus the single catalyst behind it.
Python standard library only.
"""

import os

# The call is held as fragments so the price, the trigger, and the
# mechanism stay individually readable; joining them reproduces the
# single sentence verbatim.
_ENTRY_PARTS = [
    "SOL closes 2026-12-11 at $58.90 as the break below $60 triggers ",
    "cascading liquidations of over-leveraged longs, forcing sellers ",
    "to chase bids lower.",
]

ENTRY = "".join(_ENTRY_PARTS)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Write the one-line call to path, creating the directory first.

    No trailing newline: the entry is exactly one sentence, and the
    file must contain nothing else.
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
