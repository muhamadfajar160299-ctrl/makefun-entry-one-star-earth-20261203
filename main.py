"""One-Star Earth: a disappointed alien tourist's one-star review of Earth.

Writes a single two-sentence review to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "The shuttle from orbit took three hours, stopped at every crater, "
    "and smelled of fried potatoes; the driver insisted it was a bus. "
    "One star \u2014 I have reviewed four hundred worlds, and this is the "
    "first that made me miss the void."
)


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
