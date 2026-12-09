#!/usr/bin/env python3
"""Write the one-line commit message to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
import stat

LINE = "refactor: small tidy-up, touched 214 files, no big deal"


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
