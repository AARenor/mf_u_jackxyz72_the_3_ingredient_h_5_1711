"""Write the make.fun entry text for bounty u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.

The destination is MAKEFUN_OUTPUT_DIR when set, otherwise OUTPUT_DIR, otherwise /output.
"""

import os
import sys
from pathlib import Path

TEXT = "Butter, anchovies, lemon; I reached for cream, then the anchovy melted into the butter and the sauce went glossy."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir is None:
        output_dir = os.environ.get("OUTPUT_DIR", "/output")
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
