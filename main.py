"""Variant 1 one-sentence excuse from the keys themselves.

Variant 1 gives the keys a deadpan off-duty excuse built on the kitchen counter, spare batteries, and a half-eaten sandwich.
"""

import os

ENTRY = 'In our defense, you left us on the kitchen counter next to the spare batteries and a half-eaten sandwich, so we assumed we were officially off duty and the door could supervise itself for once.'


def main():
    assert ENTRY.endswith("."), "entry must end with a period"
    assert not any(c in ENTRY[:-1] for c in ".!?"), "entry must be one sentence"
    assert len(ENTRY) < 280, "entry must be under 280 characters"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
