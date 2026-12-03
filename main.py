"""One-Star Earth: An Alien's Verdict.

Writes a single two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
when set). The text is fixed: the entry is the writing itself, so the
program's only job is to deliver it byte-for-byte, every run.
"""

import os

SENTENCE_1 = (
    "I travelled four light-years for a planet whose main attraction is "
    "sitting in a metal box full of strangers, moving slower than walking, "
    "while everyone pays for the privilege."
)
SENTENCE_2 = "One star \u2014 I have had better holidays in a holding pattern."

ENTRY = SENTENCE_1 + " " + SENTENCE_2


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
