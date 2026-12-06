#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call -- make.fun entry.

Running this program produces the entry file the competition scores:
one bold, checkable prediction tying Bitcoin and AI to 2027, in a
single line. The file lands at /output/entry.txt, or at
$MAKEFUN_OUTPUT_DIR/entry.txt when set.
"""

import os

# The claim is checkable: Bitcoin above $250,000 at any point in 2027,
# driven by agent-to-agent payments in sats.
ENTRY = "By 2027, Bitcoin tops $250,000 because AI agents settle microtransactions in sats — every chatbot runs its own Lightning wallet and pays for compute by the second."


def entry_text():
    """Return the exact text that is submitted as the entry."""
    return ENTRY


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
