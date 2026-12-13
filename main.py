#!/usr/bin/env python3
"""Write one bathroom-mirror note to the output directory.

The note is fixed text: the same line on every run, no randomness,
no network, no clock. It is the sort of thing a housemate would
actually stick on the mirror before leaving in the morning.
"""

import os
import sys

NOTE = (
    "Good morning, handsome-ish — brush the dragon breath, "
    "tame that one heroic hair, then go be who the dog already "
    "thinks you are."
)


def output_dir() -> str:
    """Where the grader expects the entry file.

    MAKEFUN_OUTPUT_DIR names it in the sandbox; /output is the
    documented default. Locally, fall back to the current directory
    only when neither is writable.
    """
    named = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if named:
        return named
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.getcwd()


def main() -> int:
    target_dir = output_dir()
    # Create the directory only if it is missing; never remove or
    # recreate it, because in the grader it is a mount point.
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    data = (NOTE + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    # The grader reads /output as a different user, so the file must
    # be world-readable when the program exits.
    os.chmod(path, 0o644)
    # Read it back and check it byte for byte: a short write or a
    # mangled encoding should fail loudly here, not at the gate.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("entry.txt read-back mismatch")
    text = written.decode("utf-8").strip()
    if not 1 <= len(text) <= 140 or "\n" in text:
        raise SystemExit("entry.txt is not one line of 1-140 characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
