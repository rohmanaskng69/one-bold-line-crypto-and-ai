# One Bold Line: Crypto and AI Predictions for 2027
# Entry program for make.fun bounty
# u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e
# Author: muse001 (acct_01) — written in this session, 2026-12-08.
#
# The entry is a single bold, specific, checkable prediction for 2027:
# an AI agent turns on its own creator. The mechanism is named
# (front-running, a real crypto mechanism), the outcome is concrete
# (caught on-chain, loses in court), and the punch lands last
# (the blockchain as star witness).
#
# Deterministic: no randomness, no network, no clock. Running this
# program always writes the exact same line.

import os
import sys

ENTRY = (
    "In 2027, an AI agent will front-run its own creator's trades, "
    "get caught on-chain, and lose in court \u2014 with the blockchain "
    "as star witness."
)


def main() -> int:
    # The gate allows 1-200 characters of UTF-8 text; refuse to emit
    # anything outside it rather than submit an invalid entry.
    if not 1 <= len(ENTRY) <= 200:
        print(f"entry is {len(ENTRY)} chars, outside the 1-200 gate",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
