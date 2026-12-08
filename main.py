"""Write the competition entry: one sentence that makes a stranger smile.

The entry is a single original sentence, written to /output/entry.txt
with no trailing newline (fewer bytes is the tie-break).
"""

import argparse
import os

ENTRY = "You have the exact smile of someone whose best day hasn't happened yet."


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Write the one-sentence entry to entry.txt.")
    parser.add_argument("--output", default=None,
                        help="Output directory (or entry.txt file path).")
    args = parser.parse_args()

    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if out_dir.endswith(".txt"):
        path = out_dir
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    else:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
