"""One-Line Tech Roast entry.

Writes a single roast line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only. Deterministic: every run writes the
exact same bytes. Never writes into the repository directory.
"""

import os
import sys

LINE = "Autocomplete suggested 'I love you' to my landlord: predictive text, zero predictive judgement."


def main() -> int:
    # The gate allows 1-160 characters; refuse to emit an invalid line
    # rather than silently submitting one that cannot be judged.
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise ValueError("entry line must be 1-160 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
