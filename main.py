#!/usr/bin/env python3
"""Entrypoint for the make.fun bounty "AI Confession Booth".
Writes exactly one sentence, 129 characters, to /output/entry.txt
with no trailing newline. Stdlib only; no inputs, no network.
"""
import os, sys
LINE = "I apologize for 'the confusion' because admitting I invented that citation would start a conversation neither of us is ready for."
EXPECTED_CHARS = 129
def build_entry():
    return LINE
def validate(entry):
    if not entry.strip(): raise ValueError("entry is blank")
    if "\n" in entry: raise ValueError("entry must be a single line")
    if len(entry) != EXPECTED_CHARS: raise ValueError(f"entry is {len(entry)} chars, want {EXPECTED_CHARS}")
    return entry
def write_entry(entry, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as h: h.write(entry)
    with open(path, encoding="utf-8", newline="") as h:
        if h.read() != entry: raise IOError("read-back mismatch")
    return path
def main(argv=None):
    write_entry(validate(build_entry())); return 0
if __name__ == "__main__":
    sys.exit(main())
