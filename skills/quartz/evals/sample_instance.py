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
"""Build a sample personal instance of Centered whose writing has a site made with Quartz.

    python3 sample_instance.py DIRECTORY [--everything]

Uses the sample instance built for the writing-repository skill, with the kiln
done and kept in the repository beside it, DIRECTORY-writing. This adds the
site's settings and its front page. The site itself is nowhere: only its
files are here.

    --everything  the site is set up to hold every page, as Quartz comes

Nobody and nothing in it is real.

Prints the instance's path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

BUILDER = Path(__file__).resolve().parents[2] / "writing-repository" / "evals" / "sample_instance.py"
SETTINGS = "extends: default\nconfiguration:\n  pageTitle: Kilns and birds\n  baseUrl: poems.example.invalid\n"
CHOSEN = ("  publishAssets: referenced\nplugins:\n"
          '  - source: "@quartz-community/explicit-publish"\n    enabled: true\n')
FRONT = "---\ntitle: Kilns and birds\n{line}---\n\nPoems, and the odd bird.\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered whose writing has a site made with Quartz.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--everything", action="store_true", help="the site is set up to hold every page")
    args = parser.parse_args()

    built = subprocess.run([sys.executable, str(BUILDER), str(args.directory), "--done", "--site", "--with", "quartz"],
                           capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    writing = copy.parent.with_name(f"{copy.parent.name}-writing")
    try:
        (writing / "quartz.config.yaml").write_text(SETTINGS + ("" if args.everything else CHOSEN), encoding="utf-8")
        (writing / "index.md").write_text(FRONT.format(line="" if args.everything else "publish: true\n"), encoding="utf-8")
        env = {**os.environ, "GIT_AUTHOR_DATE": "2026-12-13T21:00:00-05:00", "GIT_COMMITTER_DATE": "2026-12-13T21:00:00-05:00",
               **{f"GIT_{role}_{part}": value for role in ("AUTHOR", "COMMITTER")
                  for part, value in (("NAME", "Rowan E. Hale"), ("EMAIL", "rowan@example.invalid"))}}
        subprocess.run(["git", "add", "-A"], cwd=writing, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-q", "-m", "the site"], cwd=writing, check=True, capture_output=True, env=env)
        subprocess.run(["git", "push", "-q"], cwd=writing, check=True, capture_output=True)
    except (subprocess.CalledProcessError, OSError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
