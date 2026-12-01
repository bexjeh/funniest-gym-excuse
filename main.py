#!/usr/bin/env python3
"""The Funniest Gym Excuse - make.fun entry.

Writes one line, the funniest excuse for skipping the gym today,
to $MAKEFUN_OUTPUT_DIR/entry.txt (or ./entry.txt when unset).
Deterministic: the same line on every run.
"""

import os

ENTRY = "I was halfway to the gym when my legs reminded me they already did 12,000 steps yesterday — ten thousand of them just looking for the TV remote."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {path} ({len(ENTRY.encode('utf-8'))} bytes, {len(ENTRY)} chars)")

if __name__ == "__main__":
    main()
