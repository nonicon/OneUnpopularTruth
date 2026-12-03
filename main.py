#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes a single brutally honest, slightly unpopular truth about work to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). The entry is one
sentence, well under the 200-character gate, written as a plain UTF-8
text file without a trailing newline to keep the byte size minimal.
"""

import os
from pathlib import Path

ENTRY = "Most meetings exist so nobody has to be the one who decides."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    output_dir = Path(OUTPUT_DIR)
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY.encode('utf-8'))} bytes to {entry_path}")


if __name__ == "__main__":
    main()
