"""Overslept excuse entry for make.fun.

The alarm did its part. Then the dream appealed, and the
court of pillows - soft, biased, and already in session -
ruled for five more minutes.
"""

import os

COURT = "court of pillows"
EXCUSE = (
    "My alarm went off, my dream filed an appeal, and "
    "the court of pillows ruled in my favor."
)
MAX_CHARS = 120
OUTPUT_NAME = "entry.txt"


def build_excuse():
    """Return the oversleeping excuse, word for word."""
    return EXCUSE


def flatten_spaces(text):
    """Return the text with tidy single spacing."""
    return " ".join(text.split())


def check_excuse(line):
    """Reject an empty or over-long excuse."""
    cleaned = flatten_spaces(line)
    if not cleaned:
        raise ValueError("the sleeper offered no defence")
    if len(cleaned) > MAX_CHARS:
        raise ValueError("the excuse runs past 120 characters")
    if COURT not in cleaned:
        raise ValueError("the pillows must deliver the verdict")
    return cleaned


def output_folder():
    """Where the harness expects the entry file to land."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return folder


def save_excuse(line):
    """Write the checked excuse plus a trailing newline."""
    path = os.path.join(output_folder(), OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return path


def excuse_length(line):
    """Characters in the finished excuse, for a sanity check."""
    return len(line)


def main():
    line = check_excuse(build_excuse())
    assert excuse_length(line) == 88
    save_excuse(line)
    print(line)


if __name__ == "__main__":
    main()
