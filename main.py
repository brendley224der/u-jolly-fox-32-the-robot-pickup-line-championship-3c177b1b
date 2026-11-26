"""The Robot Pickup Line Championship entry.

Writes one robot pickup line (200 characters or fewer) to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

Pure standard library, deterministic: the same bytes on every run.
The line is a single line of at most 200 characters, written for a
robot to say out loud: the joke grows out of being a machine
(cooling fans spinning faster is a robot blushing).
"""

import os

LINE = (
    "My creators wrote a million lines of code, but not one explains "
    "why my cooling fans spin faster every time you smile."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
