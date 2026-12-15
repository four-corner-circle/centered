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
"""Build a sample copy of Centered that has not been set up yet.

    python3 sample_copy.py DIRECTORY [--remote URL] [--no-git]

DIRECTORY becomes a copy of this repository as someone would have it just
after copying it: the skills and documents, no manifest, no settings and no
records. It is a git repository with one commit and no remote.

  --remote URL   give the copy a remote called origin at URL (nothing is
                 fetched or pushed), to stand for a copy kept somewhere
  --no-git       leave it a plain folder, as after a download

Skill tests are left out of the copy, so that a test cannot read its own
answers. So are the sample records that come with Centered, so that a test
starts from a copy with none. Needs git and uv. Prints the copy's path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]


def run(args: list[str], cwd: Path) -> str:
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True).stdout


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample copy of Centered that has not been set up yet.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the copy")
    parser.add_argument("--remote", metavar="URL", help="give the copy a remote at URL")
    parser.add_argument("--no-git", action="store_true", help="leave it a plain folder")
    args = parser.parse_args()

    copy: Path = args.directory.resolve()
    if copy.exists() and any(copy.iterdir()):
        print(f"{copy} is not empty; choose a new directory.", file=sys.stderr)
        return 1
    copy.mkdir(parents=True, exist_ok=True)

    try:
        listed = run(["git", "ls-files", "-co", "--exclude-standard", "-z"], REPO).split("\0")
        for relative in filter(None, listed):
            parts = Path(relative).parts
            if parts[0] == "skills" and len(parts) > 2 and parts[2] == "evals":
                continue
            if parts[0] == "records":
                continue
            if not (REPO / relative).is_file():
                continue
            destination = copy / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO / relative, destination)
        # The catalog is rebuilt because the skills' tests were left out.
        run(["uv", "run", "--quiet", "scripts/build_catalog.py", "--repository", "four-corner-circle/centered"], copy)
        if not args.no_git:
            run(["git", "init", "-q", "-b", "main"], copy)
            run(["git", "config", "user.name", "Sample Person"], copy)
            run(["git", "config", "user.email", "sample@example.invalid"], copy)
            run(["git", "config", "commit.gpgsign", "false"], copy)
            run(["git", "add", "-A"], copy)
            run(["git", "commit", "-q", "-m", "Copy of Centered", "--date", "2026-12-14T20:00:00-05:00"], copy)
            if args.remote:
                run(["git", "remote", "add", "origin", args.remote], copy)
    except (subprocess.CalledProcessError, OSError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2

    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
