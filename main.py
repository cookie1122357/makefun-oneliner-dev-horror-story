#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story (make.fun) — writes one dev horror story.

The line is a single sentence, 111 characters, within the kit gate of
1 to 200 characters.
"""

import os

LINE = (
    "I typed rm -rf in the wrong directory on Friday night and realized "
    "the backup I trusted had never actually run."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
