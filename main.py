"""Write the entry line for the worst-advice one-liner bounty.

The gate wants one UTF-8 line of 1 to 140 characters in entry.txt.
The line confesses the advice, what was bought by following it,
and the retirement it left behind, all in a single breath.
"""

import os

LINE = (
    "'Invest in what you know.' I knew Beanie Babies, so my "
    "retirement is a bin of plush raccoons named Portfolio."
)


def check(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def main():
    check(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
