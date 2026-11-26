"""The Best Meal You Ever Had — make.fun entry (v1).

Writes one sentence (at most 200 characters) about the best meal the
entrant ever had to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Gate (from the competition kit's RULES.txt): the file must be UTF-8 text
of 1 to 200 characters, not only white space. The entry is validated
before it is written; a failing entry aborts with a non-zero exit.
"""

import os
import sys

ENTRY = (
    "I have never eaten better than the cold rice and fried egg my mother "
    "set down at 3am the night my brother left home, eaten in silence while "
    "the kettle clicked off and nobody said goodbye properly."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Gate check: 1-200 characters, not only white space, valid UTF-8.
    if not (1 <= len(ENTRY) <= 200):
        print(f"gate failed: entry is {len(ENTRY)} chars, must be 1-200",
              file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("gate failed: entry is only white space", file=sys.stderr)
        return 1
    try:
        ENTRY.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"gate failed: entry is not UTF-8: {exc}", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
