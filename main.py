"""Explain your job to Grandma in one line.

One sentence, at most 25 words, inside the 200-character gate. A data
analyst translated into Grandma's own vocabulary: diaries, bad habits,
and money quietly leaking out of the house.
"""
import os

JOB = "data analyst"
# "Diary of numbers" does the explaining; "bad habits" does the laughing.
LINE = (
    "Grandma, I am a data analyst: I read the company's diary of numbers "
    "and tell it which habits are quietly costing it money."
)


def main():
    assert JOB in LINE
    assert LINE.count(".") == 1 and LINE.endswith(".")
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert len(LINE) <= 200, len(LINE)
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {out}: {len(LINE.split())} words, {len(LINE)} chars")


if __name__ == "__main__":
    main()
