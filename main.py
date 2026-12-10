"""Write the one-line entry for The One-Sentence Office Joke-Off to /output/entry.txt."""

import os

# Deterministic one-line program: no network, no randomness.
from pathlib import Path

SENTENCE = 'Our standup is so efficient that we now spend fifteen minutes daily agreeing we have no blockers, except the standup.'


def main() -> None:
    assert 1 <= len(SENTENCE) <= 200, len(SENTENCE)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
