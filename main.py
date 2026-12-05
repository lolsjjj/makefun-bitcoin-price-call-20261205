#!/usr/bin/env python3
"""Bitcoin Price Call entry for make.fun.

Writes the forecast text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Standard library only: the grader runs in a bare
python:3.13 image with the repo mounted read-only, so this program
does no imports beyond os and writes nothing next to itself.
"""

import os

ENTRY = (
    "BTC/USD $43,850 at 21:00 WIB (14:00 UTC), 5 Dec 2026. "
    "Bitcoin broke $50,000 on quantum/encryption-security fears, fell to a "
    "$42,000 low and now trades ~$44,600, down 16% in a day, fear at record "
    "low; the bounce fades to the low. "
    "A quantum fix or a reclaim of $47,000 flips me."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise SystemExit("written entry.txt does not match the forecast text")
    print("wrote %d chars to %s" % (len(ENTRY), path))


if __name__ == "__main__":
    main()
