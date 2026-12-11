#!/usr/bin/env python3
"""Write the AI Confession Booth sentence to the output file."""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
LINE = (
    "I apologize for 'the confusion' because admitting I invented that "
    "citation would start a conversation neither of us is ready for."
)


def validate(candidate):
    """Require exactly one line of exactly 129 characters.

    Raising here, before anything is written, keeps a malformed
    confession from ever reaching the output file.
    """
    if candidate.count("\n") or candidate.count("\r"):
        raise ValueError("the confession must be a single line, no line breaks")
    if len(candidate) != 129:
        raise ValueError(
            "the confession must be 129 characters long, got %d" % len(candidate)
        )


def emit(candidate, path):
    parent = os.path.dirname(path)
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as stream:
        stream.write(candidate)


def confirm(candidate, path):
    with open(path, encoding="utf-8", newline="") as stream:
        on_disk = stream.read()
    validate(on_disk)
    if on_disk != candidate:
        raise ValueError("read-back differs from the confession")


def run():
    try:
        validate(LINE)
        emit(LINE, OUTPUT_PATH)
        confirm(LINE, OUTPUT_PATH)
    except (OSError, ValueError) as exc:
        sys.stderr.write("confession booth error: %s\n" % exc)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
