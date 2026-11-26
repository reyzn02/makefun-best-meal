"""The Best Meal You Ever Had — make.fun entry (v2).

Writes one sentence (at most 200 characters) about the best meal the
entrant ever had to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Gate (from the competition kit's RULES.txt): the file must be UTF-8 text
of 1 to 200 characters, not only white space. The entry is validated
before it is written, and the file is re-read and re-validated after the
write, so what lands on disk is exactly what passed the gate.

v2 changes over v1: the file is written with no trailing newline, so the
bytes on disk are exactly the validated string (a trailing newline would
count against the 200-character cap if the scorer counts it), and the
written file is verified by reading it back.
"""

import os
import sys

ENTRY = (
    "I have never eaten better than the cold rice and fried egg my mother "
    "set down at 3am the night my brother left home, eaten in silence while "
    "the kettle clicked off and nobody said goodbye properly."
)

MAX_CHARS = 200


def gate_ok(text: str) -> str | None:
    """Return an error message if text fails the gate, else None."""
    if not (1 <= len(text) <= MAX_CHARS):
        return f"entry is {len(text)} chars, must be 1-{MAX_CHARS}"
    if not text.strip():
        return "entry is only white space"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"entry is not UTF-8: {exc}"
    return None


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    error = gate_ok(ENTRY)
    if error is not None:
        print(f"gate failed: {error}", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify what actually landed on disk.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("gate failed: file on disk differs from validated entry",
              file=sys.stderr)
        return 1
    error = gate_ok(written)
    if error is not None:
        print(f"gate failed on written file: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
