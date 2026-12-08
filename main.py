#!/usr/bin/env python3
"""Prediction: Solana's lowest price in the next 24 hours.

v2 logic (revised in-session from v1): measured-move breakdown.

v1 called a shallow $0.63 sweep under the Dec 6 low ($55.86). That was
rejected: the sweep depth was arbitrary, and $55.86 sits only $0.34 under
the herd's bottom ($56.20) -- too timid on boldness and too weak on the
reason. v2 replaces the sweep with a measured move, a real quantity from
the tape: SOL already slid $3.82 from the failed $62.80 bounce high to
the $58.98 24h low. Projecting that same completed leg down from the
$58.98 low gives the breakdown target, which also breaks the $56.49
Dec 6 low. Price computed, never a bare literal.

Stdlib only. No network, no clock, no randomness: the output text is fixed
at build time and the program is deterministic.
"""

import os

# Real levels from the tape at build time (8 Dec 2026 ~21:41 WIB).
BOUNCE_HIGH = 62.80   # 48h high, bounce that failed
LOW_24H = 58.98       # 24h low
DEC6_LOW = 56.49      # Dec 6 swing low

LEG = BOUNCE_HIGH - LOW_24H   # 3.82 -- the slide already printed
PRICE = LOW_24H - LEG         # 55.16 -- same leg, projected down

LINE = (
    f"SOL lowest ${PRICE:.2f} \u2014 the ${BOUNCE_HIGH:.2f}-to-"
    f"${LOW_24H:.2f} slide repeats, breaking the ${DEC6_LOW:.2f} Dec 6 low."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
