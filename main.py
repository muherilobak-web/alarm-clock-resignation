#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
#
# alarm-clock-resignation -- make.fun entry for
# "Your Alarm Clock's Resignation Letter, In One Line"
# (u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
#
# The program writes a single line -- an alarm clock's resignation
# letter to the owner who keeps hitting snooze -- to entry.txt in the
# output directory the harness provides. The line is fixed, so every
# run produces byte-identical output. No network, no randomness, no
# dependence on the clock or the date: the program is fully
# deterministic and finishes in well under the harness time budget.
#
# The output file carries no trailing newline, per the entry rules:
# exactly one line of 1 to 199 characters of UTF-8 text.

import os

LINE = (
    "After eleven years without one late ring, I resign: you have "
    "pressed snooze 4,732 times. My final alarm sounds Friday at "
    "06:00, as always."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # The grader reads entry.txt as another user, so pin the mode
    # explicitly instead of relying on the sandbox umask.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
