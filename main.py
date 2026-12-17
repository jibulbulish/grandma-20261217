# SPDX-License-Identifier: MIT
"""Grandma's Funniest One-Liner: at most 120 characters.

Angle: all caps, accidental oversharing, and the signature line
every grandma text carries whether she typed it or not.
"""
import os
from pathlib import Path

TEXT = (
    "HELLO DEAR, I LIKED YOUR PHOTO 400 TIMES. WHO IS THE GIRL? "
    "CALL ME. LOVE, GRANDMA (SENT FROM MY IPAD)"
)


def main():
    assert 1 <= len(TEXT) <= 120, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
