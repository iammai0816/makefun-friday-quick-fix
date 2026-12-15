#!/usr/bin/env python3
"""One line, real pain: deploying on a Friday.

Writes a single funny line about a Friday deploy: the change was one
line labelled "quick fix", and by Saturday the incident channel had
grown so long it needed a table of contents.
"""

import os

LINE = "My Friday deploy was one line called 'quick fix'; by Saturday, the incident channel needed a table of contents."


def main():
    # The gate allows 1 to 140 characters; fail loudly instead of
    # shipping an entry the scorer would mark invalid.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
