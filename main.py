"""One-line excuse entry.

Writes the excuse exactly as written to /output/entry.txt.
No trailing newline, no extra output; the file holds one line and nothing else.
"""

import os


EXCUSE = (
    "I renamed the production database to test-db so the tests would "
    "stop failing, and now neither of us has customers."
)


def main() -> int:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
