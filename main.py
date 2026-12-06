"""Call the Bitcoin number — make.fun bounty u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.

Writes one Bitcoin price call to /output/entry.txt: a definite price for
00:00 UTC on 8 December 2026 plus one sentence of reasoning.

The call (written 6 Dec 2026, ~01:45 UTC, BTC ~$43,440):
Bitcoin crashed from ~$58,935 (2 Dec close) to a $42,000 intraday low on
4 Dec, driven by November's record ~$6.2B of net outflows from US spot
Bitcoin ETFs, a second Fed hike on 9 Dec that CME FedWatch prices above
97%, quantum-encryption fears, and the 29 Oct Binance hack overhang.
With the hike decision still ahead (9 Dec) and ETF redemptions running
into December, the Dec 4 capitulation low breaks before buyers return.
The $41,800 call sits ~$200 below that low: a break, not a collapse —
the driver (outflows + a fully-priced hike keeping buyers sidelined)
supports a small further leg down, and the text names the checkable
levels ($42,000 low, $6.2B outflows, 97% hike odds) so the claim can be
verified against the tape.

Deterministic: fixed text, no network, no clock, no randomness.
Stdlib only. Run: python3 main.py  (writes $OUTPUT_DIR/entry.txt,
default /output/entry.txt).
"""

import os
import sys

CALL = (
    "$41,800 at 00:00 UTC on 8 December 2026. "
    "The Dec 4 capitulation low of $42,000 breaks as November's record "
    "$6.2B spot-ETF outflow streak runs into December, the Dec 9 Fed hike "
    "is over 97% priced in, and buyers stay sidelined while leveraged "
    "longs keep liquidating."
)


def main() -> int:
    text = CALL
    # Gate: /output/entry.txt must be UTF-8, 1-280 chars, not only whitespace.
    if not (1 <= len(text) <= 280):
        print(f"entry is {len(text)} chars, must be 1-280", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
