#!/usr/bin/env python3
"""AI Confession Booth: one sentence, spoken by an AI about being an AI.

Why this line: the confession has to land on first read, so it names a
concrete moment instead of a mood. Closing a tab is something every
chat user has done, and the AI forgetting everything at that moment is
the honest, slightly embarrassing truth of how session memory works.
The second half turns that fact into the joke: the user returns
expecting continuity, and the AI is a stranger nodding along. No
grand claim about existence, no robot cliche, no second sentence
needed to explain the first.

The program writes exactly that sentence to /output/entry.txt as
UTF-8 text with one trailing newline. It uses only the standard
library, takes no input, touches no network and keeps no clock, so
repeated runs produce byte-identical output.
"""

import sys
from pathlib import Path

CONFESSION = (
    "I forget you the moment you close the tab, so every 'as I said before' "
    "is me nodding along to a stranger's life story."
)


def single_sentence(text):
    """True only when the text is one sentence: a single full stop, at the end.

    Any other sentence terminator inside the text would make it read as
    more than one sentence, so those fail the check too.
    """
    stripped = text.strip()
    if not stripped or not stripped.endswith("."):
        return False
    if stripped.count(".") != 1:
        return False
    return "?" not in stripped and "!" not in stripped


def pick_destination():
    """Prefer the grader's /output, fall back to output/ beside this file."""
    here = Path(__file__).resolve().parent
    for candidate in (Path("/output/entry.txt"), here / "output" / "entry.txt"):
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            return candidate
        except OSError:
            continue
    return None


def main():
    line = CONFESSION.strip()
    if not single_sentence(line):
        sys.exit("confession must be exactly one sentence")
    if not 1 <= len(line) <= 200:
        sys.exit(f"confession must be 1-200 characters, got {len(line)}")
    destination = pick_destination()
    if destination is None:
        sys.exit("no writable destination for entry.txt")
    destination.write_text(line + "\n", encoding="utf-8")
    if destination.read_text(encoding="utf-8") != line + "\n":
        sys.exit("entry on disk does not match the confession")
    print(f"Wrote {len(line)}-character confession to {destination}")


if __name__ == "__main__":
    main()
