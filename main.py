#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun entry.

Writes one short Bitcoin price call to <output-dir>/entry.txt: a definite
price for 00:00 UTC on 8 December 2026 plus one sentence of reasoning.
Python 3.13, standard library only, no network access.

The call, grounded 2026-12-06 ~10:20 CST (live price checks): BTC trades
near $43,200, down about 28% in seven days after a Dec 3-5 flush from
about $59,600 to a $42,000 low on 4 December, with the 24-hour range
$40,800-$45,400. The call is a further leg down: the $42,000 low breaks
under forced selling from leveraged longs, the $40,000 round number gives
way, and price lands at $39,800 by 00:00 UTC on 8 December 2026.
"""

import os
import sys


def resolve_output_dir(argv):
    """Output dir: argv[1] if given, else /output when it exists, else ./output."""
    if len(argv) > 1:
        return argv[1]
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def load_entry():
    """Read the entry text from entry.txt next to this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        return f.read()


def validate_entry(text):
    """Gate-check the entry before writing: one dollar price, a price
    statement plus one reasoning sentence, and inside the 1-280 char gate."""
    body = text.rstrip("\n")
    assert body.strip(), "entry is blank"
    assert "$" in body, "entry has no dollar price"
    sentences = [s for s in body.split(".") if s.strip()]
    assert len(sentences) >= 2, "entry needs a price statement and a reason"
    assert 1 <= len(body) <= 280, f"entry length {len(body)} outside 1-280"
    return True


def main(argv):
    print("[bitcoin-number] loading entry.txt")
    text = load_entry()
    print("[bitcoin-number] validating entry text")
    validate_entry(text)
    out_dir = resolve_output_dir(argv)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"[bitcoin-number] wrote {path} ({len(text.rstrip(chr(10)))} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
