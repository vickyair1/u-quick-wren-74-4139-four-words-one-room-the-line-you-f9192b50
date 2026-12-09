"""Entry for the Four Words, One Room bounty.

Writes one regretted spoken line, with a breath of context, to
/output/entry.txt for the judge.
"""

import os

LINE = (
    "Beside the open casket, hugging his widow: "
    "'He looks great — honestly, better than he has in— sorry. "
    "Peaceful. He looks peaceful.'"
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
