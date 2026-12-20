#!/usr/bin/env python3
"""Write the refrigerator's 2 AM complaint to /output/entry.txt."""

import os

# The grumble itself: one line, well under the 139-character limit.
LINE = (
    "It's 2 AM. Stop auditioning the leftovers \u2014 the lasagna's "
    "on its third rerun, the hummus expired in March, and I'm not a TV."
)


def main() -> None:
    # Prefer the platform's output directory; fall back to a local one
    # so the script also works when run by hand outside the sandbox.
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(path)


if __name__ == "__main__":
    main()
