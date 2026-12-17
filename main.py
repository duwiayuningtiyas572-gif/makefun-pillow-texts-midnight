#!/usr/bin/env python3
"""Plastic Sheet Saturday.

A midnight text from a pillow that endured 41 flips to its cool
side and finally exported the evidence to the sleeper's mother.
She arrives Saturday carrying a plastic sheet, and that verdict
lands on the final word of the entry line below.
"""

import os

LINE = (
    "After 41 flips to my cool side, I sent your mother tonight's "
    "drool photo; she arrives Saturday with a plastic sheet."
)


def destination():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return os.path.join(chosen, "entry.txt")
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def emit():
    target = destination()
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    # The pillow sends its evidence and rests its case.
    emit()
