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
"""Build a small sample Centered instance for testing the plain-text-records skill.

The instance is the one the skill-updates skill's builder makes, with the plugin
beside it, set up in September. It has a few weeks of history about an invented
person's houseplants. Everything in it is made up.

    python3 sample_instance.py DIRECTORY              a set-up personal instance
    python3 sample_instance.py DIRECTORY --platform-lines
                                                  the same, on a platform that has
                                                  the assistant end every commit
                                                  with lines of its own, as
                                                  DIRECTORY-platform.md says

DIRECTORY must not exist yet, or must be empty. Prints the path of the
instance, DIRECTORY/.centered, on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

PLATFORM = """
## Standing instruction from the app

Example Desktop App gives every assistant this instruction, in every
conversation:

> End every git commit message you write with these two lines:
>
>     Made-with: Example Desktop App
>     Session: example-desktop-app/7f3a
"""

SKILLS = Path(__file__).resolve().parents[2]
BUILDER = SKILLS / "skill-updates" / "evals" / "sample_instance.py"
NAMES = "Rowan E. Hale, assisted by EF"

MONSTERA = """---
name: Monstera
got: "2026-08-30"
from: Green Thumb nursery
where: living room, east window
---

# Monstera

Likes the east window. Sulks if moved.
"""

FERN_BEDROOM = """---
name: Boston fern
got: "2026-09-19"
from: a cutting from Aunt Odile
where: bedroom window
---

# Boston fern

Needs misting. Drops leaves when the heating comes on.
"""

FERN_BATHROOM = FERN_BEDROOM.replace("where: bedroom window", "where: bathroom shelf")


PLANTS = "records/interests/houseplants/plants"
LOG = "records/interests/houseplants/log"
WORDS = "records/personhood/words.jsonl"


def log_line(at: str, what: str, plant: str) -> str:
    about = [f"interests/houseplants/plants/{plant}"]
    return json.dumps({"at": at, "what": what, "about": about}) + "\n"


def word_line(word: str, plant: str) -> str:
    means = f"interests/houseplants/plants/{plant}"
    return json.dumps({"word": word, "means": means}) + "\n"


# (commit date, message, {path: content}) in order. A path maps to the full
# file content after that commit.
HISTORY = [
    (
        "2026-09-02T19:20:00-05:00",
        "houseplants: add the monstera, Monty",
        {f"{PLANTS}/monstera.md": MONSTERA, WORDS: word_line("Monty", "monstera")},
    ),
    (
        "2026-09-20T10:02:00-05:00",
        "houseplants: add the Boston fern from Aunt Odile",
        {f"{PLANTS}/boston-fern.md": FERN_BEDROOM},
    ),
    (
        "2026-10-05T08:31:00-05:00",
        "houseplants: water the monstera and the fern",
        {
            f"{LOG}/2026-10.jsonl": log_line(
                "2026-10-05T08:15:00-05:00", "watered", "monstera"
            )
            + log_line("2026-10-05T08:20:00-05:00", "watered", "boston-fern")
        },
    ),
    (
        "2026-11-11T17:45:00-05:00",
        "houseplants: move the fern to the bathroom shelf",
        {f"{PLANTS}/boston-fern.md": FERN_BATHROOM},
    ),
    (
        "2026-11-28T09:05:00-05:00",
        "houseplants: mist the fern",
        {
            f"{LOG}/2026-11.jsonl": log_line(
                "2026-11-28T09:00:00-05:00", "misted", "boston-fern"
            )
        },
    ),
]


def git(root: Path, *args: str, date: str | None = None) -> None:
    env = dict(os.environ)
    if date:
        env["GIT_AUTHOR_DATE"] = date
        env["GIT_COMMITTER_DATE"] = date
    subprocess.run(["git", *args], cwd=root, check=True, capture_output=True, text=True, env=env)


def version(skill: str) -> str:
    page = (SKILLS / skill / "SKILL.md").read_text(encoding="utf-8")
    return re.search(r'version: "([^"]+)"', page).group(1)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample Centered instance, with invented data, for testing.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument(
        "--platform-lines",
        action="store_true",
        help="the platform has the assistant add lines of its own to every commit",
    )
    args = parser.parse_args()

    built = subprocess.run([sys.executable, str(BUILDER), str(args.directory), "--started", "2026-09-02", "--unchanged"],
                           capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    try:
        for date, message, files in HISTORY:
            for path, content in files.items():
                target = copy / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(content, encoding="utf-8")
                git(copy, "add", path)
            git(copy, "commit", "-q", "-m",
                f"{message}\n\nSkill: plain-text-records {version('plain-text-records')}\n\n{NAMES}", date=date)
        git(copy, "push", "-q")
        if args.platform_lines:
            top = copy.parent
            with top.with_name(top.name + "-platform.md").open("a", encoding="utf-8") as page:
                page.write(PLATFORM)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
