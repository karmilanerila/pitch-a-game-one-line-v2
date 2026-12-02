"""Yesterday Machine — Pitch a Game in One Line.

Writes a single-line game pitch (127 characters) to /output/entry.txt.
The line names the game and its hook: a vending machine that sells
yesterday, one coin for one stranger's memory, no refunds after midnight.
"""

import os
import stat


PITCH = (
    "Yesterday Machine: you run a vending machine that sells yesterday "
    "\u2014 one coin, one stranger's memory, no refunds after midnight."
)


def main() -> None:
    line = PITCH.strip()
    if not line or len(line) > 140 or "\n" in line:
        raise ValueError("pitch must be one line of 1-140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (line + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
