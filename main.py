"""The Funniest Gym Excuse — make.fun entry.

Writes a single-line excuse for skipping the gym today to
/output/entry.txt.

Python 3.13, standard library only, no network, no randomness:
the output is a fixed string, so every run is byte-identical.

The joke: my gym card expired today, and renewing it means walking
to the front desk — which is cardio I haven't warmed up for.
The excuse for skipping the workout is itself the workout.
"""

import os
import sys

ENTRY = (
    "My gym card expired today, and renewing it means walking "
    "to the front desk, which is cardio I haven't warmed up for."
)

MIN_LENGTH = 1
MAX_LENGTH = 200


def validate_entry(text: str) -> None:
    """Reject a line that would fail the competition gate (1-200 chars, non-blank, one line)."""
    if not text.strip():
        print("entry rejected: line is blank", file=sys.stderr)
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("entry rejected: line must be a single line", file=sys.stderr)
        sys.exit(1)
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        print(
            f"entry rejected: line is {len(text)} chars, must be {MIN_LENGTH}-{MAX_LENGTH}",
            file=sys.stderr,
        )
        sys.exit(1)


def main() -> None:
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
