#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human Wins — entry program.

Writes the single review line to /output/entry.txt.
Gate: UTF-8 text, 1-180 characters; brief: one sentence, 25 words or
fewer, closing with a star rating.
"""
import os

LINE = (
    "Great graphics, terrible battery: I need eight hours offline daily, "
    "leak from the eyes, and still forget why I walked in. ★★☆☆☆"
)


def main():
    # Keep the output readable by the grader user, whatever the umask
    # of the sandbox process that launches this entry.
    os.umask(0o022)
    assert 1 <= len(LINE) <= 180 and LINE.strip()
    assert len(LINE.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
