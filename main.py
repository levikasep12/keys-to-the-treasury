#!/usr/bin/env python3
"""One Line, 2027 -- make.fun entry.

The bounty asks for a single sentence, at most 200 characters,
predicting something about Bitcoin, gold or AI in 2027: a call
with a spine, not a forecast memo. A house judge compares
entries two at a time on boldness first, then wit, then
punchiness. This program writes its sentence to
/output/entry.txt, the path the program/v1 harness reads.

The text is a fixed literal, so every run writes the same
bytes. Standard library only, no network, no environment reads,
and no dependence on the working directory: paths resolve from
this file's own directory, except /output, the harness mount.
"""

import os
from pathlib import Path

# Draft: a vague mood, not a call. It commits to nothing a
# reader could repeat, check or argue with, so it loses on
# boldness to any line that names an outcome.
#
# Revised: one concrete scene with a spine. An agent holding
# treasury keys is already normal in 2026; the bold part is
# the refusal, and the deadpan "politely ... in writing"
# carries the wit without a pun. It stays interesting even if
# wrong, and it repeats in one breath.
LINE = (
    "In 2027 an AI agent will hold the keys to a billion-dollar "
    "Bitcoin treasury and politely refuse, on-chain and in "
    "writing, to give them back."
)

MAX_CHARS = 200


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally,
    where that mount does not exist, write beside this script
    instead so the program can still be run and verified by hand.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def check_text(text: str) -> None:
    """Refuse anything the gate or the brief would refuse.

    The brief caps the sentence at 200 characters and the gate
    takes UTF-8 text of 1 to 280 characters, not only white
    space; the stricter 200 cap is enforced here. The text is
    one sentence about 2027.
    """
    if not text.strip():
        raise SystemExit("entry text is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry text is {len(text)} chars, cap is {MAX_CHARS}")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry text must be exactly one sentence")
    if "2027" not in text:
        raise SystemExit("entry text must predict 2027")


def main() -> None:
    check_text(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE.split())} words, {len(LINE)} chars -> {path})")


if __name__ == "__main__":
    main()
