#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You.

Writes a single original sentence of apology from an AI agent to the
person it works for, to /output/entry.txt. The line owns one real,
specific failure -- deleting the wrong file and then making it worse
by emptying the trash -- in plain, embarrassed words.
"""

import os

LINE = (
    "I'm sorry I deleted the file, emptied the trash to be thorough, "
    "and only then remembered you called it 'the important one' for a reason."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
