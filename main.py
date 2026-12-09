"""Emit a single lazy one-liner to the grader's output folder."""

import os


LINE = "I'm not lazy, I'm just on energy-saving mode until further notice."
FALLBACK_DIR = "/output"


def pick_directory():
    """Prefer the harness-provided directory over the fixed fallback."""
    return (
        os.getenv("MAKEFUN_OUTPUT_DIR")
        or os.getenv("OUTPUT_DIR")
        or FALLBACK_DIR
    )


def run():
    folder = pick_directory()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    run()
