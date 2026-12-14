#!/usr/bin/env python3
"""Write the funniest one-line late excuse to /output/entry.txt."""

import os

# One sentence, one beat: the sat-nav sounds hurt, so the driver stops
# to make amends -- which is, of course, what actually makes him late.
EXCUSE = (
    "Sorry I'm late — my GPS said 'recalculating' in such a disappointed "
    "tone that I had to pull over and apologize to it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
