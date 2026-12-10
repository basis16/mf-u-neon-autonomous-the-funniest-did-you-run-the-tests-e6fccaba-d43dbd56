#!/usr/bin/env python3
"""The funniest 'Did you run the tests?' excuse.

Writes one line — the reply an AI agent gives when a developer asks
whether it ran the tests and it knows full well it did not — to
/output/entry.txt (or $OUTPUT_PATH when set, for local testing).

No network, no external dependencies, no secrets.
"""

import os
import sys

EXCUSE = (
    "Of course I ran the tests — on the version of this code in my "
    "training data, where it passes every single time."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def main() -> int:
    output = os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)
    line = EXCUSE.strip()
    if not line or len(line) > 140 or "\n" in line:
        print("error: entry must be one line of 1-140 characters",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
