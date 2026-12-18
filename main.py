#!/usr/bin/env python3
"""Cat's Out-of-Office entry, variant 3.

The angle is the emergency contact: with the owner on vacation,
the only reliable responder in the house is the automatic feeder,
while the cat contributes direct eye contact and no help at all.
Writes one deterministic line to /output/entry.txt.
"""

import os

ENTRY = (
    "My human is on vacation. For emergencies, contact the automatic "
    "feeder: it responds at 6 a.m. sharp, while I maintain direct "
    "eye contact and do absolutely nothing."
)


def main() -> None:
    """Write the single entry line, creating /output if needed."""
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
