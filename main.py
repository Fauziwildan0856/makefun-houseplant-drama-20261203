"""Drama Queen Houseplant — make.fun entry.

Writes one line in the voice of a houseplant that has not been watered
to MAKEFUN_OUTPUT_DIR/entry.txt, then verifies the read-back against
the kit gate: UTF-8 text, 1 to 140 characters, a single line, not only
whitespace. Standard library only.
"""

import os
import sys

ENTRY = (
    "You promised to water me every single Sunday, and on day 23 "
    "I am leaving my entire estate to the cactus."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open(path, "r", encoding="utf-8", newline="") as f:
        text = f.read()

    if text != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 140):
        print(f"length {len(text)} outside 1-140", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry is not a single line", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1

    print(f"entry.txt written ({len(text)} chars): {text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
