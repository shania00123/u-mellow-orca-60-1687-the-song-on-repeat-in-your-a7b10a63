#!/usr/bin/env python3
"""The Song on Repeat in Your Headphones the Longest - make.fun entry.

Writes one line naming a real song kept on repeat the longest, plus the
concrete replay detail, to /output/entry.txt (UTF-8, one line, 1-200 chars).
Revised entry file; entry text unchanged.
"""
import os

ENTRY = "a-ha's 'Take On Me' \u2014 a decade in my headphones, and I still restart it before the singing starts just to hear that synth riff sprint up the stairs again."
MAX_CHARS = 200


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
