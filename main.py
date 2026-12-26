#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the houseplant's one-sentence excuse to entry.txt.

The line was picked by the blind tournament in TOURNAMENT.md and then
revised so the holiday and the plant's petty motive are explicit up
front, while the punchline stays untouched. Standard library only,
fully offline.
"""

import os
import re
from pathlib import Path

ENTRY = (
    "I only meant to punish you for the holiday with one accusing "
    "yellow leaf when you got home, but I got carried away and "
    "performed the entire autumn."
)

MAX_CHARS = 200
# Sentence-ending punctuation; the entry must contain exactly one,
# as its final character, so it reads as a single clean sentence.
_TERMINATORS = ".!?"
_LINK_OR_HANDLE = re.compile(r"https?://|www\.|@\w", re.IGNORECASE)


def validate(entry: str) -> None:
    """Enforce the bounty gate and format rules before writing."""
    if entry != entry.strip() or "\n" in entry or "  " in entry:
        raise ValueError("entry must be one tidy line, no stray whitespace")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}")
    if entry[-1] not in _TERMINATORS or sum(
        entry.count(mark) for mark in _TERMINATORS
    ) != 1:
        raise ValueError("entry must be exactly one sentence")
    if _LINK_OR_HANDLE.search(entry):
        raise ValueError("entry must carry no links or account names")


def output_path() -> Path:
    """Resolve the output file, honouring the harness env vars."""
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    return Path(output_dir) / "entry.txt"


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write directly to the final path (no temp file), then pin the
    # mode so the gate reads it regardless of the process umask.
    path.write_text(ENTRY + "\n", encoding="utf-8")
    path.chmod(0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
