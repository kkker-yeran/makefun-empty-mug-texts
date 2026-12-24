#!/usr/bin/env python3
"""Write a one-line text message from an empty desk mug at 3 PM.

The mug has been empty since morning, has been demoted to pen storage,
and has watched the water bottle get refilled twice. It texts its owner
to beg for coffee instead of office supplies.
"""

import argparse
from pathlib import Path

# The entry: a single line, ASCII only, at most 160 characters.
# Lowercase throughout, because a mug would not bother with shift keys.
TEXT = (
    "mug here. 3pm, empty since nine, demoted to holding three pens. "
    "you refilled your water bottle twice. twice! refill me with coffee, "
    "not office supplies."
)

MAX_LENGTH = 160


def validate(text: str) -> None:
    """Enforce the bounty rules: ASCII, one line, at most 160 characters."""
    assert text.isascii(), "TEXT must be ASCII"
    assert "\n" not in text, "TEXT must not contain a newline"
    assert "\r" not in text, "TEXT must not contain a carriage return"
    assert len(text) <= MAX_LENGTH, (
        f"TEXT is {len(text)} characters, over the {MAX_LENGTH} limit"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="Path to write the entry to (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    validate(TEXT)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT + "\n", encoding="ascii")
    print(TEXT)


if __name__ == "__main__":
    main()
