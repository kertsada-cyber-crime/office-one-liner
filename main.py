#!/usr/bin/env python3
"""The Office One-Liner Open — writes one sharp office joke to /output/entry.txt.

The joke is a single fixed line, chosen after studying the judge's brief:
office-rooted, an earned twist on a corporate cliche, tight, in a real
coworker's voice, and free of stock lines.
"""

import os

JOKE = "HR says we're a family here, so I asked who gets disowned first when the budget gets cut."


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    # No trailing newline: the file is exactly the joke, nothing else.
    print(f"Wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
