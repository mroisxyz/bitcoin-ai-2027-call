"""Entry for make.fun's "One Line, 2027: The Bold Bitcoin and AI Call" bounty.

The program writes a single bold, checkable line about Bitcoin and AI in 2027
to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

ENTRY = "In 2027, an AI model finds a Bitcoin consensus bug before human auditors do, forcing 80% of hashpower onto an emergency node release within a month."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
