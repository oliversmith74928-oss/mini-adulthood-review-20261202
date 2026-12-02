"""Adulthood, Reviewed in One Sentence — entry program.

Writes a single one-sentence product review of being an adult
(at most 25 words) to ``<MAKEFUN_OUTPUT_DIR>/entry.txt``.
Deterministic: the same sentence is written on every run. Only the
Python standard library is used, and the program writes only into
the output directory given by the MAKEFUN_OUTPUT_DIR environment
variable (falling back to /output).
"""

import os

SENTENCE = (
    "Would not recommend: you pay rent to be tired in a house "
    "you clean yourself."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
