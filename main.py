#!/usr/bin/env python3
"""One Word for Monday — writes the winning word to /output/entry.txt.

The word: Grinday. Monday renamed for what it really is: the grind starts
again. It sounds like a day-name (same shape as Monday, Tuesday, Friday),
it is memorable, and it is fresh — nobody calls a day Grinday yet.
"""

import os

WORD = "Grinday"  # blind-vote winner: 3-1 vs Reboot, top score on both keys


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exactly one word, no trailing newline — the gate requires 1-20 chars.
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
