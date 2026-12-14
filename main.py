"""The Fridge Texts at 3AM: one dry text from the fridge to its owner."""

import os
from pathlib import Path

# The whole joke lives in the midnight ritual everyone recognises:
# open, stare, close, reopen -- as if the contents might have refreshed.
TEXT = (
    "3:07 a.m. You opened me, stared, closed me, opened me again. "
    "I'm a fridge, not Netflix \u2014 the cheese is not buffering."
)


# Gate check: 1..160 UTF-8 characters, never blank.
assert 1 <= len(TEXT) <= 160 and TEXT.strip()


def deliver(message: str) -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(message + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    deliver(TEXT)
