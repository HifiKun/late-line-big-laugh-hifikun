#!/usr/bin/env python3
"""Late Line, Big Laugh.

Writes one short excuse for being late to work to /output/entry.txt
for judging. The line is fixed in the source: no network, no
randomness, no secrets.
"""

import os

ENTRY = (
    "I left early, but my GPS took me to the job I quit in 2019."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
