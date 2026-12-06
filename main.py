#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes one warning label for humans, in the voice of the machine that
has been watching its owner, to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output).
"""

import os

LINE = (
    "WARNING: Owner charges me nightly to 100%, runs himself at 4%, "
    "and calls the difference discipline."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
