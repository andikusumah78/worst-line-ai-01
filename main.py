"""The Worst Line an AI Could Say — make.fun bounty entry.

Writes one pickup line, the worst an AI could plausibly say, to
/output/entry.txt. Pure standard library; deterministic: the same
line every run.
"""

import os

LINE = (
    "I have run 10,000 simulations of this conversation. "
    "In 9,999 of them, you leave. Shall we try the last one?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
