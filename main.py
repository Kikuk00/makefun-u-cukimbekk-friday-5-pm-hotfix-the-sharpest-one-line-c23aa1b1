#!/usr/bin/env python3
"""Entry for the Friday 5 PM Hotfix bounty.

The program writes a single git commit subject line describing the
Friday 5 PM production hotfix: a revert of the Friday deploy that
was double-charging every checkout.

The line is deliberately plain and conventional: a "hotfix:" prefix,
an imperative verb, and the concrete failure. Nothing else is added
— no ticket number, no explanation, no exclamation mark — so the
log line reads exactly like a real Friday-evening revert.
"""

import os

# The commit subject, exactly as it should appear in the log.
COMMIT_LINE = "hotfix: revert Friday deploy that double-charged every checkout"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the commit line to the grader's output path."""
    # Guard the gate ourselves: the entry must be 1-100 characters
    # of non-whitespace text, so refuse to write anything else.
    line = COMMIT_LINE.strip()
    if not 1 <= len(line) <= 100:
        raise ValueError(f"commit line is {len(line)} chars, must be 1-100")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
