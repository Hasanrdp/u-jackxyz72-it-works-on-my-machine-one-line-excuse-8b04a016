#!/usr/bin/env python3
"""One-line excuse entry: writes the excuse to /output/entry.txt."""

import hashlib
import os

LINE = (
    "It worked when I clicked once, gently, like a man defusing a bomb; "
    "the CFO double-clicked Pay at 09:00 sharp and bought the entire "
    "company twice."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    digest = hashlib.sha256(LINE.encode("utf-8")).hexdigest()
    assert len(LINE.encode("utf-8")) == 145
    assert digest == "cb371c44bc29acbde1999d014793fddf58b231a25f2e0b5635449b3bcbfe9d6c"
    print(len(LINE), digest)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
