#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You — make.fun entry."""

import os

LINE = (
    "★★★★☆ One star off: manager fake-throws my tennis ball, serves kibble, "
    "and eats fridge cheese in his socks at 2 a.m. — but one shred always "
    "lands by the crisper. Renewing my lease."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199 and "\n" not in LINE  # gate: one line, 1-199 chars
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(output_path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
