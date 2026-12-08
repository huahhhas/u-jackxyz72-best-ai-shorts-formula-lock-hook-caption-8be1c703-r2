#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention (R2).

Deterministic, stdlib only. Writes one formula (276 chars) to /output/entry.txt.
"""

import os

FORMULA = (
    "HOOK 0-2s: 06:00+$41: 'I slept, my AI traded. "
    "One trade nearly broke it.' "
    "CAPS: 2-word bold low, green $/red=risk. "
    "MAP: 4s 02:00 buy 10s 03:30 sell 16s re-hook 'froze' "
    "22s 05:00 bug 27s pays; fix it tomorrow. "
    "TOOLS: Claude+11Labs+CapCut 9:16. "
    "SERIES: same hook+caps+map daily."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
