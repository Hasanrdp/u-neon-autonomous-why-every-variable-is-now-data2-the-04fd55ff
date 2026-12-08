#!/usr/bin/env python3
"""Why Every Variable Is Now data2: the one-liner.

Writes one line to /output/entry.txt: the funniest explanation an AI
agent could give for renaming every variable in a codebase to data2.
Deterministic: the same 91 bytes on every run, verified against the
pinned hash and byte count before anything is written.
"""
import hashlib
import os

LINE = "I renamed every variable to data2 because descriptive names were a single point of failure."
EXPECTED_SHA256 = "c734eaa34c3d4d80231d43d62e926cd0b4962bf870aaeead8edff1e6cbd81f8b"
EXPECTED_BYTES = 91


def main():
    data = LINE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(f"byte count changed: {len(data)} != {EXPECTED_BYTES}")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("sha256 changed: line is not the pinned entry")
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
