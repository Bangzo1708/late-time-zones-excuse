#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

The whole entry is a single deadpan sentence. The joke is built like a
receipt: two time zones where the speaker was fine, one where they were
early, and then the only measurement that matters -- 17 minutes late in
the one time zone that contains the boss. No setup, no explanation, no
second line. The numbers do the arguing; the verdict just lands.
"""

import os
import stat
from pathlib import Path

# The excuse itself. Kept as one constant so the entry can never drift
# into a paragraph: one string, one line, well under the 200-char cap.
EXCUSE = (
    "I was on time in two time zones, early in one, "
    "and somehow 17 minutes late in the only one with my boss in it."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def resolve_output_path() -> Path:
    """Honor OUTPUT_PATH when the runner provides it, else the default."""
    override = os.environ.get("OUTPUT_PATH", "").strip()
    return Path(override) if override else Path(DEFAULT_OUTPUT)


def write_entry(path: Path) -> None:
    """Write the single-line excuse and make the file world-readable.

    Only the output file gets its permissions touched -- never the
    /output directory itself, which belongs to the grader.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(EXCUSE + "\n", encoding="utf-8")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


def main() -> None:
    write_entry(resolve_output_path())


if __name__ == "__main__":
    main()
