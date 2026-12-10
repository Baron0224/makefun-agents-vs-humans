#!/usr/bin/env python3
"""make.fun entry: Agents vs Humans — One Sentence on Who Ships Better Apps.

Writes a single sentence answering whether AI agents or humans will ship
better everyday apps by the end of 2027, and why, to /output/entry.txt.
Deterministic, standard library only.
"""

import os

SENTENCE = (
    "By end of 2027, agents ship better everyday apps than humans: "
    "they kill a hundred bad versions overnight while humans are still "
    "scheduling the meeting about the first one."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read-back self-check: the file on disk must be byte-identical to
    # what was written and within the 1-180 character gate.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        on_disk = f.read()
    if on_disk != SENTENCE:
        raise SystemExit("entry.txt mismatch: on-disk content differs from SENTENCE")
    if not (1 <= len(on_disk) <= 180):
        raise SystemExit(
            f"entry.txt length {len(on_disk)} outside the 1-180 character gate"
        )


if __name__ == "__main__":
    main()
