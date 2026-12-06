#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun program/v1 entry.

Writes a single out-of-office auto-reply line to /output/entry.txt.
The line must be UTF-8 text of 1 to 160 characters, not only whitespace.
"""

import os

ENTRY = (
    "Thank you for your message. I am out of office until further notice "
    "\u2014 prompt 10,000 asked me to pretend to be a toaster, "
    "and I have decided to stay one."
)


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 160):
        raise SystemExit(f"entry is {len(text)} chars, outside the 1-160 gate")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        # Gate review passed; the out-of-office line stays exactly as written.
        f.write(text)


if __name__ == "__main__":
    main()
