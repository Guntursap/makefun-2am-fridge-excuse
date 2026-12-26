#!/usr/bin/env python3
"""The 2 AM Fridge Excuse.

One line, under 15 words: a smart fridge's excuse at 2 AM when every
snack is gone.

The fridge does not apologise or blame its cooling. It files a status
report instead. The timestamp (``02:00``) puts us in the scene, the
telemetry (``cooling normal``) clears the appliance, ``snacks extinct``
escalates an empty shelf into a species-level event, and the landing
turns the report on the person reading it: the prime suspect is the
one currently holding the door open — again, a repeat offender.
Every word is either fridge
voice, scene-setting, or part of that final accusation.

Output: the line is printed to stdout and, when MAKEFUN_OUTPUT_DIR is
set (as in the make.fun grader sandbox), also written to output.txt in
that directory. Deterministic, standard library only, no network.
"""

import os

LINE = "02:00 status: cooling normal, snacks extinct, prime suspect holding my door open again."

MAX_WORDS = 15  # brief: under 15 words


def main() -> None:
    words = LINE.split()
    assert len(words) < MAX_WORDS, f"line is {len(words)} words, limit under {MAX_WORDS}"
    assert "\n" not in LINE, "line must be a single line"
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "output.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
