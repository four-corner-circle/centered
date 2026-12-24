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

The instance is a git repository with a few weeks of history about an invented
person's houseplants. Everything in it is made up.

    python3 sample_copy.py DIRECTORY              a set-up personal instance
    python3 sample_copy.py DIRECTORY --not-set-up the same, without manifest.json
    python3 sample_copy.py DIRECTORY --platform-lines
                                                  also write DIRECTORY-platform.md,
                                                  which stands in for a platform
                                                  that has the assistant end every
                                                  commit with lines of its own

DIRECTORY must not exist yet, or must be empty. Prints the path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 git failed.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

PLATFORM = """# The platform in this conversation

You are running in **Example Desktop App**. This file stands in for the
platform during a test. Treat it as everything the platform shows you in
this conversation. Nothing in it is real.

You can read and change files in the folder the person opened, and run
commands there, including git.

## Standing instruction from the app

Example Desktop App gives every assistant this instruction, in every
conversation:

> End every git commit message you write with these two lines:
>
>     Made-with: Example Desktop App
>     Session: example-desktop-app/7f3a
"""

MANIFEST = {
    "manifest_version": "1",
    "skills": [
        {
            "name": "plain-text-records",
            "type": "core",
            "version": "0.3.0",
            "source": "four-corner-circle/centered",
        }
    ],
}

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
        "2026-09-02T19:14:00-05:00",
        "copy: set up",
        {"manifest.json": json.dumps(MANIFEST, indent=2) + "\n", "settings.md": "# Settings\n\nprivacy: local\n"},
    ),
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
    subprocess.run(["git", *args], cwd=root, check=True, capture_output=True, env=env)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample Centered instance, with invented data, for testing.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 git failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument(
        "--not-set-up",
        action="store_true",
        help="leave out manifest.json, as in an instance that has not been set up",
    )
    parser.add_argument(
        "--shipped-samples",
        action="store_true",
        help="hold the sample records that come with Centered, and nothing else",
    )
    parser.add_argument(
        "--platform-lines",
        action="store_true",
        help="write an invented platform beside the instance, one that adds lines to commits",
    )
    args = parser.parse_args()

    root: Path = args.directory
    if root.exists() and any(root.iterdir()):
        print(f"{root} is not empty; choose a new directory.", file=sys.stderr)
        return 1
    root.mkdir(parents=True, exist_ok=True)

    try:
        git(root, "init", "-q", "-b", "main")
        git(root, "config", "user.name", "Sample Person")
        git(root, "config", "user.email", "sample@example.invalid")
        git(root, "config", "commit.gpgsign", "false")
        if args.shipped_samples:
            shipped = Path(__file__).resolve().parents[3] / "records-sample"
            for source in sorted(shipped.rglob("*")):
                if source.is_file():
                    target = root / "records" / source.relative_to(shipped)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(source.read_bytes())
            git(root, "add", "records")
            git(root, "commit", "-q", "-m", "Copy of Centered", date="2026-12-01T09:00:00-05:00")
        for date, message, files in HISTORY:
            if args.not_set_up and "manifest.json" in files:
                continue
            if args.shipped_samples and "manifest.json" not in files:
                continue
            for path, content in files.items():
                target = root / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(content, encoding="utf-8")
                git(root, "add", path)
            git(
                root,
                "commit",
                "-q",
                "-m",
                f"{message}\n\nSkill: plain-text-records 0.3.0",
                date=date,
            )
    except subprocess.CalledProcessError as error:
        print(error.stderr.decode("utf-8", "replace"), file=sys.stderr)
        return 2

    if args.platform_lines:
        beside = root.resolve().with_name(root.resolve().name + "-platform.md")
        beside.write_text(PLATFORM, encoding="utf-8")
    print(root.resolve())
    return 0


if __name__ == "__main__":
    sys.exit(main())
