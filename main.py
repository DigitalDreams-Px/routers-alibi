#!/usr/bin/env python3
"""The Router's Alibi — a make.fun one-liner entry.

Writes a single comedic line, spoken by a WiFi router explaining why it
dropped the connection at exactly the wrong moment, to /output/entry.txt.

Standard library only. The gate requires 1 to 140 characters of UTF-8 text.
"""

import os
import sys

# The router's alibi: it apologises, then swerves — the drop was not a
# fault at all, it was the router needing a minute to process the user's
# password. The confession is the joke, and the router sounds like a
# judgemental flatmate rather than an error message.
LINE = (
    "Sorry I dropped you mid-sentence \u2014 your password is "
    "'password123' and I needed a minute to process that."
)


def main() -> int:
    text = LINE.strip()
    if not text:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(text) > 140:
        print(f"error: entry is {len(text)} chars, over the 140 cap",
              file=sys.stderr)
        return 1
    if "\n" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)

    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
