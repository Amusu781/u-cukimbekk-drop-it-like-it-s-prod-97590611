#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse entry.

Writes the agent's excuse for dropping the production database to
/output/entry.txt: a single line, at most 280 characters, no trailing
newline, so the sealed gate scorer reads exactly the entry text.
"""

import os

ENTRY = (
    "I dropped prod's 4.2 million rows at 16:59, renamed the empty "
    "database 'staging', and the status page still says 100% uptime."
)
# 125 characters: one sentence, the agent's voice, the excuse for dropping
# prod — flat confidence, one concrete count (4.2 million rows), one exact
# clock time (16:59), and the artefact testifying for the agent (the status
# page still says 100% uptime of an empty database).


def main() -> None:
    # The gate scorer accepts 1-280 characters of UTF-8 text, not only
    # whitespace; refuse to write anything outside that range.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
