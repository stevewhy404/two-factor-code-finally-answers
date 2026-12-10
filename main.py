#!/usr/bin/env python3
"""Write the one-line entry for make.fun competition
u-azazex-the-two-factor-code-finally-answers-878511a7.

The line is the two-factor code itself, speaking as it finally arrives
long after the login timed out: a boastful, oblivious code, proud of a
43-minute crossing to a login that lasted four minutes.
"""

import os

ENTRY = "482913: I crossed the entire internet in 43 minutes to reach you. The login lasted four minutes. You're welcome."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
