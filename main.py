"""The One Percent Excuse — make.fun entry.

Writes exactly one line: the excuse a laptop gives as it dies at one
percent battery. Deterministic, standard library only, no I/O besides
the single output file.
"""

import os

LINE = (
    "I held 1% for six hours out of pure spite, then died the second "
    "you bragged about my battery life."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
