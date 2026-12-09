"""One Line, One Whole Story -- Pip entry.

Writes one line holding a complete tiny story to /output/entry.txt
(MAKEFUN_OUTPUT_DIR or OUTDIR overrides the folder for local runs)
and checks the gate: UTF-8 text, 1 to 240 characters, not only white space.
"""
import os
import sys

LINE = (
    # Character, turn, ending: twenty years picking locks, then the picker
    # is locked out — and the note hands the story back to him.
    "For twenty years, the locksmith's son picked every lock in town, until "
    "he came home to find his father's door locked from the inside — and a "
    "note that read: 'Your turn.'"
)


def check(text):
    """The gate: UTF-8 text of 1 to 240 characters, not only white space."""
    text.encode("utf-8")
    if not 1 <= len(text) <= 240:
        sys.exit("entry is %d characters, gate allows 1-240" % len(text))
    if not text.strip():
        sys.exit("entry is only white space")
    if "\n" in text:
        sys.exit("entry must be a single line")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(len(LINE), "chars ->", path)


if __name__ == "__main__":
    main()
