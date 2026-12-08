#!/usr/bin/env python3
"""Best Excuse Wins — make.fun entry.

Writes one killer line: the funniest excuse for missing a deadline,
to /output/entry.txt (1-140 characters, a single sentence).
"""

import os

EXCUSE = (
    "My laptop updated at 11:58, restarted at 11:59, and by midnight "
    "it had emailed you its condolences in Swedish."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
    assert 1 <= len(EXCUSE) <= 140, "excuse must be 1-140 characters"
    assert EXCUSE.strip(), "excuse must not be only whitespace"
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(EXCUSE)
    except OSError:
        # Fallback for local runs where /output is not writable.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(EXCUSE)


if __name__ == "__main__":
    main()
