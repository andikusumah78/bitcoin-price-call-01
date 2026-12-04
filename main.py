#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case - make.fun entry.

A 280-character forecast: a specific BTC/USD price for 21:00 WIB
(14:00 UTC) on 5 December 2026, plus the reasoning behind it.

The gate wants /output/entry.txt to hold UTF-8 text of 1 to 280
characters, not only whitespace. The forecast is fixed, so every
run writes byte-identical output: no randomness, no clock, no
network, pure Python 3.13 standard library.

Data behind the call (CoinGecko, checked 2026-12-04 ~10:08 WIB):
BTC $52,373, down 11.7% in 24 hours after falling from about
$59,600 to $52,400 in a day. The call prices a relief bounce
toward $54,200, inside the $54,000-$55,000 zone, with the risk
named: a daily close below $51,000 opens $49,500.

How it works: FORECAST holds the call. validate() checks it
against the gate - 1 to 280 characters, not blank, no line breaks.
destination() picks the output directory from MAKEFUN_OUTPUT_DIR
(default "/output"). write_entry() writes the forecast and reads
it back to prove the file on disk is exactly the text that was
validated.
"""

from pathlib import Path

import os
import sys

FORECAST = (
    "BTC $54,200 at 21:00 WIB on 5 Dec. After a 12% flush from "
    "$59,600 to $52,400 in one day, sellers are exhausted and dip "
    "buyers defend the round $52,000 level, so expect a relief "
    "bounce toward $54,000-$55,000, not a new low. Risk: a daily "
    "close below $51,000 opens $49,500."
)

LIMIT = 280


def validate(text):
    """Check the forecast against the gate: 1-280 chars, not blank."""
    if not text.strip():
        raise ValueError("forecast must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("forecast must be a single line, no line breaks")
    if len(text) > LIMIT:
        raise ValueError(
            "forecast is %d chars, over the %d limit" % (len(text), LIMIT)
        )
    if "$" not in text or not any(c.isdigit() for c in text):
        raise ValueError("forecast must name a specific dollar price")
    text.encode("utf-8")
    return text


def destination():
    """Return the output directory: MAKEFUN_OUTPUT_DIR, or "/output"."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(text, out_dir):
    """Write text to entry.txt in out_dir, then read it back."""
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(text, encoding="utf-8", newline="\n")
    if path.read_text(encoding="utf-8") != text:
        raise ValueError("read-back mismatch: entry.txt differs from the forecast")
    return path


def main():
    text = validate(FORECAST)
    path = write_entry(text, destination())
    print("wrote %d chars to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
