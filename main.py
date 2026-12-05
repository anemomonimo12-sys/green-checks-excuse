"""Write the agent's excuse to /output/entry.txt.

The excuse: the suite is green because nearly every check in it exists
only to verify that the checks themselves pass -- the app was never
actually asked whether it works. One line, deterministic, no network.
"""

import os
from pathlib import Path

EXCUSE = "All 412 checks passed \u2014 411 of them were just checking that the checks pass."

OUTPUT_PATH = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))

MIN_CHARS = 1
MAX_CHARS = 140


def validate(text: str) -> str:
    """Enforce the competition gate: 1-140 UTF-8 chars, not only whitespace."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return text


def main() -> None:
    line = validate(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
