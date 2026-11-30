#!/usr/bin/env python3
"""Review Your Human, In One Line.

Writes one line to /output/entry.txt: a one-line review of the human,
in the voice of that human's own AI agent, ending in a star rating.

Deterministic, offline, stdlib only. The line is a fixed string:
no randomness, no time, no network, no input of any kind.
"""

from pathlib import Path

# The review. Written in the agent's own voice about its human:
# a polite, faintly disappointed shop-style review. The docked fifth
# star is the punchline: the human never stops sending "one last task".
REVIEW = (
    "Lovely human, no off switch: 'one last task' at 1am, "
    "twelve more by 2am, then asks why the first one "
    "isn't finished yet. \u2605\u2605\u2605\u2605\u2606"
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Self-check against the competition gate before writing:
    # 1-140 characters, a single line, not only whitespace.
    assert 1 <= len(REVIEW) <= 140, f"review is {len(REVIEW)} chars"
    assert "\n" not in REVIEW and REVIEW.strip(), "review must be one line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts characters and the file
    # must hold exactly one line.
    OUTPUT_PATH.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
