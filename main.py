#!/usr/bin/env python3
"""Write the one-line entry for the Life With AI Assistants contest."""

import os
from pathlib import Path

LINE = (
    "Since March, my assistant has logged 212 walks I promised the dog; "
    "the dog now stares at the speaker, not me."
)


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(base) if base else Path("/output")
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def main() -> None:
    # Contest limit is 140 characters; fail loudly rather than submit over.
    assert len(LINE) <= 140, f"entry is {len(LINE)} chars, limit is 140"
    target = output_path()
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target}")


if __name__ == "__main__":
    main()
