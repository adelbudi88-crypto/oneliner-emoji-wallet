#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

The wallet is empty: nothing left to spend, nothing left to lose. One
headstone says it plainly, with no words to soften it.
"""

import os

# The wallet is dead. A headstone is the most painfully accurate single
# emoji for it: every trader reads "RIP" at once, and it is funny because
# it is true. Not one of the generic money emojis.
EMOJI = "🪦"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        # Exactly one emoji, no trailing newline, no other content.
        f.write(EMOJI)


if __name__ == "__main__":
    main()
