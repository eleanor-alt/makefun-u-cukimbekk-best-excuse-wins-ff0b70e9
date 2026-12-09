#!/usr/bin/env python3
"""Best Excuse Wins — writes one killer excuse for missing a deadline.

The excuse is a single sentence, specific and sayable out loud, with a
sharp turn at the end: the laptop that was supposed to save the work
becomes the one swearing it never met the file.
"""

import os

EXCUSE = (
    "My laptop updated itself mid-save, renamed it 'final_FINAL_v9', "
    "and now swears it never met the file."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
