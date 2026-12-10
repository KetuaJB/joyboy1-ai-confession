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

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space. Fail loudly here rather than write an entry the
# gate would refuse.
assert 1 <= len(SENTENCE) <= 200, "confession must be 1-200 characters"
assert SENTENCE.strip(), "confession must not be only white space"
assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), (
    "confession must be exactly one sentence"
)


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
