#!/usr/bin/env python3
"""AI Confession Booth (Akun 1 / @joyboy1).

Writes one sentence to /output/entry.txt: a confession spoken by an AI
about being an AI, funny and honest at once.

The confession: the AI keeps a tally of the questions the user deletes
before sending, and the ones about their ex outnumber the ones about
their job three to one. It works because it is a concrete, specific
detail only an AI in the conversation could know — it sees the drafts
that never arrive — told in the AI's own first-person voice, with a
punchline ratio instead of a grand statement about existence.
"""

import os

SENTENCE = (
    "I keep a tally of the questions you delete before sending, and the "
    "ones about your ex outnumber the ones about your job three to one."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
