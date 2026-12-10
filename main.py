#!/usr/bin/env python3
"""Write one short letter to a friend after their first crypto mistake.

Entry for make.fun bounty
"Write the Letter a Friend Needs After Their First Crypto Mistake"
(slug: u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b).

The program writes the letter to /output/entry.txt. The letter is a fixed,
hand-written text: deterministic, no network, no randomness, standard
library only. It must stay within the competition's 1-700 character gate.
"""

import os
import sys

LETTER = (
    "Hey \u2014 I heard what happened, and I'm sorry. I know that sick feeling: "
    "refreshing the balance like the number might change its mind, and the "
    "quiet shame of not wanting to tell anyone.\n"
    "\n"
    "I've been there. My first mistake wasn't the coin I picked. It was how "
    "fast I moved \u2014 I bought a story before I understood it, with money "
    "I couldn't really afford to lose.\n"
    "\n"
    "So keep this one thing: before you buy again, write down what would "
    "make you sell. One sentence. Then the decision is already made, and no "
    "red evening gets to make it for you.\n"
    "\n"
    "You didn't ruin anything. You paid for a lesson most people pay far "
    "more for. Sleep on it \u2014 we'll go again, slower, together."
)

MAX_CHARS = 700


def verify_letter(text: str) -> str | None:
    """Return an error message if the letter breaks the gate, else None."""
    if not 1 <= len(text) <= MAX_CHARS:
        return f"letter is {len(text)} characters, outside the 1-{MAX_CHARS} gate"
    if not text.strip():
        return "letter is blank"
    if "http://" in text or "https://" in text:
        return "letter must not contain links"
    if any(line.startswith("#") for line in text.splitlines()):
        return "letter must not contain markdown headings"
    return None


def main() -> int:
    error = verify_letter(LETTER)
    if error:
        print(error, file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    # Read back byte-for-byte: what the judge reads must be exactly this.
    with open(path, encoding="utf-8") as f:
        if f.read() != LETTER:
            print("read-back mismatch: entry.txt differs from the letter",
                  file=sys.stderr)
            return 1
    print(LETTER)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
