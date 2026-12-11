"""Write one line of text: the funniest excuse for being late.

Entry for the make.fun bounty "Funniest One-Line Excuse for Being
Late". Running this program writes exactly one line (plus a trailing
newline) to entry.txt inside $MAKEFUN_OUTPUT_DIR when set, otherwise
the current directory.
"""

import os

ENTRY = "A goose claimed the bus stop as its territory and I was not about to negotiate with a goose."  # 92 chars, one line, under the 200-char cap


def emit() -> str:
    """Write the entry line and return the output path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return path


if __name__ == "__main__":
    print(emit())
