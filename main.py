#!/usr/bin/env python3
"""Write one fictional Christmas gift tag to /output/entry.txt.

The joke: the tag is not from a person at all. It is a retirement
notice from the folding chair that barely survived Uncle Pete last
Christmas, warning him that his replacement chair has already been
briefed. Specific, self-contained, and under the 120-character gate.
"""

import os

TAG = (
    "TO: Uncle Pete. FROM: The folding chair that barely held you "
    "last Christmas. I retired. The new chair's been warned."
)


def main() -> None:
    assert 1 <= len(TAG) <= 120, len(TAG)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TAG)


if __name__ == "__main__":
    main()
