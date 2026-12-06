#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call - make.fun entry.

Writes the entry text to /output/entry.txt when run.
"""

import os

LINE = "By 2027, Bitcoin tops $250,000 because AI agents settle microtransactions in sats — every chatbot runs its own Lightning wallet and pays for compute by the second."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
