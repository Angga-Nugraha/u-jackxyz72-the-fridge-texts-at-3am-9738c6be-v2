#!/usr/bin/env python3
"""The Fridge Texts at 3AM — make.fun micro text entry.

Writes the winning fridge text to /output/entry.txt (gate: TEXT 1-160 chars).
Stdlib only.
"""

import os

ENTRY = "it's 3am. you said 'just water' and i watched you eat shredded cheese by the handful. again."


def main():
    # Gate guard: TEXT must be 1-160 chars; winner is 92.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # /output may be read-only outside the judging sandbox; stdout still carries the entry.
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
