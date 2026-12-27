#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
#
# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///
"""Have git leave out what a computer adds by itself, and clear up after Python.

    tidy.py [--copy PATH]

Run from anywhere inside the instance, as a checkup ends. It does two things:

- The .gitignore at the top of the person's repository is given a line for each
  kind of file that a computer or Python leaves in a folder by itself, such as
  .DS_Store and Thumbs.db. Only the lines it does not have yet are added, at its
  end, and the file is made if there is none. What the person wrote in it stays,
  and stands: with a line of theirs that says !Thumbs.db, those are kept.
- The cache files that Python left beside Centered's own programs are deleted.

Prints one JSON object:

    wrote     ["../.gitignore"] when lines were added to it, for a commit
    cleared   how many cache files were deleted

Exit codes:
  0  done
  1  this is not a set-up Centered instance
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
from checkup import find_copy  # noqa: E402 - beside this one, and read without leaving a cache file of its own

HEADING = "# What a computer or Python leaves in a folder by itself."
# Only names that nobody gives to a file of their own: what git leaves out is not saved, and git does not say so.
LEFT_BEHIND = (".DS_Store", "._*", ".AppleDouble", ".LSOverride", ".Spotlight-V100", ".Trashes", ".fseventsd",
               ".TemporaryItems", ".DocumentRevisions-V100", ".apdisk",
               "Thumbs.db", "ehthumbs.db", "[Dd]esktop.ini", "$RECYCLE.BIN/",
               ".directory", ".Trash-*", ".fuse_hidden*", ".nfs*",
               "__pycache__/", "*.pyc")


def leave_out(page: Path) -> bool:
    """Add the lines this .gitignore does not have yet. Returns whether it was changed."""
    try:
        if page.is_symlink() or (page.exists() and not page.is_file()):
            return False
        held = page.read_bytes() if page.exists() else b""
        there = {line.strip().lstrip("!") for line in held.decode("utf-8", errors="replace").splitlines()}
        missing = [name for name in LEFT_BEHIND if name not in there]
        if missing:
            before = held + (b"\n" if held and not held.endswith(b"\n") else b"")
            page.write_bytes(before + "\n".join([HEADING, *missing, ""]).encode())
    except OSError:
        return False
    return bool(missing)


def clear_up(centered: Path) -> int:
    """Delete Python's cache files from Centered's own folder, and each folder of them once it is empty."""
    if not (centered / "skills" / "catalog.json").is_file():
        return 0  # the skills were put in among others, whose files are not Centered's to delete
    cleared = 0
    for folder in (*centered.glob("*/__pycache__"), *centered.glob("skills/*/scripts/__pycache__")):
        try:
            for each in folder.glob("*.pyc"):
                each.unlink()
                cleared += 1
            folder.rmdir()
        except OSError:
            continue  # it is in use, holds something else, or cannot be changed here
    return cleared


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Have git leave out what a computer adds by itself, and clear up after Python.",
        epilog="Exit codes: 0 done; 1 not a set-up instance.",
    )
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the instance")
    instance = find_copy(parser.parse_args().copy.resolve())
    if instance is None:
        print("This is not a set-up Centered instance, so nothing was changed.", file=sys.stderr)
        return 1
    print(json.dumps({"wrote": ["../.gitignore"] if leave_out(instance.parent / ".gitignore") else [],
                      "cleared": clear_up(Path(__file__).resolve().parents[3])}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
