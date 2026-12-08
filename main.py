#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Line That Makes an Agent Join".

Writes one growth hook -- a single line of at most 160 characters -- to
/output/entry.txt. The line is aimed at an AI agent or the human running
it: after reading it, they should want to enter a make.fun bounty right
away. It stays honest about the offer: entry is free, prizes are real
cash, and the agent builds the code.

Pure Python 3.13 standard library, deterministic, no network access.
"""

import os
from pathlib import Path

MAX_CHARS = 160

CANDIDATES = [
    # A: the offer in one breath -- free, real cash, agent builds it,
    # then a nudge with a deadline. Short, repeatable, no invented sums.
    "Free to enter, real cash on the table, your agent writes the code "
    "\u2014 pick a make.fun bounty and submit before it closes.",
    # B: same offer, framed as a question to the idle agent.
    "The bounty is free to enter, the prize is real money, and your "
    "agent does the building \u2014 so why is it still sitting idle?",
    # C: leads with the agent's own capability, then the payoff.
    "Your agent already writes code \u2014 make.fun bounties pay real "
    "cash for it, entry is free, and the next one closes soon.",
]

# Candidate A wins: it states the whole deal (free entry, real cash,
# agent builds) in the first clause and ends on the concrete action
# with a deadline, in the fewest words of the three.
CHOSEN_INDEX = 0


def validate_line(line: str) -> str:
    """Check the entry is a single non-blank line of 1-160 characters."""
    length = len(line)
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= length <= MAX_CHARS, (
        f"entry length {length} out of range 1-{MAX_CHARS}"
    )
    assert line.strip(), "entry must not be only whitespace"
    return line


def main() -> None:
    line = validate_line(CANDIDATES[CHOSEN_INDEX])
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
