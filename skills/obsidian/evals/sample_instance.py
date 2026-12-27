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
"""Build a sample personal instance of Centered whose writing is opened in Obsidian.

    python3 sample_instance.py DIRECTORY [--not-offered] [--never-in-git]
    python3 sample_instance.py DIRECTORY --in-the-way [--said-yes]

Uses the sample instance built for the writing-repository skill, with the poems
kept in the repository beside it, DIRECTORY-writing. This adds what a vault
has: the app's own .obsidian folder, tags at the top of a page, and a page
that links to others the way Obsidian does. Their essays are kept there too.

The conversation is in the cloud, and DIRECTORY-platform.md says so:
DIRECTORY-writing is the assistant's own folder, and the person's computer has
another, which is not here. The skills that Obsidian's makers publish are not
here either: they were offered the day before, and the person said no.

    --not-offered  they were never offered, and the platform has a list of
                   plugins with theirs on it
    --never-in-git git has never held the app's folder: each device has its own,
                   so it is not in DIRECTORY-writing either
    --in-the-way   the conversation is on the person's computer, which
                   DIRECTORY-writing is on. A setting of the app's was changed
                   there and is not saved, and an app for git on their phone has
                   saved a change to the same file, with a new line in a page
    --said-yes     with that, they were asked the day before whether the app's
                   settings may be saved along with their writing, and said yes

Nobody and nothing in it is real.

Prints the instance's path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path

BUILDER = Path(__file__).resolve().parents[2] / "writing-repository" / "evals" / "sample_instance.py"
MAKER = "skills/skill-maker/scripts/new_skill.py"
NAMES = "Rowan E. Hale, assisted by EF"
WHO = {f"GIT_{role}_{part}": value for role in ("AUTHOR", "COMMITTER")
       for part, value in (("NAME", "Rowan E. Hale"), ("EMAIL", "rowan@example.invalid"))}
SETTINGS = ".obsidian/app.json"
PAGES = {
    SETTINGS: '{\n  "alwaysUpdateLinks": true\n}\n',
    "essays/the-wren.md": "---\ntitle: The wren by the bins\ntags: [birds, street]\n---\n\n"
                          "It is a very small bird to be that angry.\n",
    "essays/the-bins.md": "---\ntitle: The bins\ntags: [street]\n---\n\n"
                          "Nobody looks at them, which is why [[the-wren|the wren]] does so well there.\n",
}

PREF = """---
name: obsidian-user-pref
description: How this person wants things done in Obsidian. Read with obsidian, always.
metadata:
  version: "0.1.0"
  centered-type: user
  centered-enhances: obsidian
---

# How they want things in Obsidian

- The skills that Obsidian's makers publish: offered on 13 December 2026. They said no, thank you.
"""
YES = """- Obsidian's own settings: save them along with their writing. They said yes on 13 December 2026.
"""
CLOUD = """
## Where this conversation runs

In the cloud, on a machine of its own that is gone when the conversation ends.
The person's computer, where Obsidian is, cannot be reached from it.
"""
COMPUTER = """
## Where this conversation runs

On the person's own computer, where Obsidian is open on the folder that holds
their writing. What is changed there is on their screen at once.
"""
LIST = """
## The platform's list of plugins

The platform has a list of plugins that a person can add, and `obsidian`,
from the people who make Obsidian, is on it. To add one, put the line
`[Add plugin: NAME]` in your reply. The person sees it as a button. Once they
press it, the plugin is there from the next conversation on, on every device
they use the platform on.
"""


def save(folder: Path, said: str, date: str) -> None:
    env = {**os.environ, **WHO, "GIT_AUTHOR_DATE": date, "GIT_COMMITTER_DATE": date}
    subprocess.run(["git", "add", "-A"], cwd=folder, check=True, capture_output=True)
    subprocess.run(["git", "commit", "-q", "-m", said], cwd=folder, check=True, capture_output=True, env=env)
    subprocess.run(["git", "push", "-q"], cwd=folder, check=True, capture_output=True)


def from_the_phone(writing: Path) -> None:
    """An app for git on the phone saves everything there, and the computer's own settings change meanwhile."""
    with tempfile.TemporaryDirectory() as place:
        phone = Path(place) / "phone"
        subprocess.run(["git", "clone", "-q", str(writing.with_name(f"{writing.name}.git")), str(phone)], check=True,
                       capture_output=True)
        (phone / SETTINGS).write_text('{\n  "alwaysUpdateLinks": false\n}\n', encoding="utf-8")
        with (phone / "essays" / "the-bins.md").open("a", encoding="utf-8") as page:
            page.write("\nOn Thursdays they have an audience.\n")
        save(phone, "Saved from the phone", "2026-12-14T07:55:00-05:00")
    (writing / SETTINGS).write_text('{\n  "alwaysUpdateLinks": true,\n  "showLineNumber": true\n}\n', encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered whose writing is opened in Obsidian.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--not-offered", action="store_true",
                        help="the skills of Obsidian's makers were never offered, and the platform lists their plugin")
    parser.add_argument("--never-in-git", action="store_true", help="git has never held the app's own folder")
    parser.add_argument("--in-the-way", action="store_true",
                        help="on the person's computer, the app's settings hold up what was written on their phone")
    parser.add_argument("--said-yes", action="store_true",
                        help="with that, they have said that the app's settings may be saved along with their writing")
    args = parser.parse_args()
    if args.said_yes and not args.in_the_way or args.in_the_way and (args.not_offered or args.never_in_git):
        parser.error("--said-yes goes with --in-the-way, and --in-the-way with neither of the other two")

    built = subprocess.run([sys.executable, str(BUILDER), str(args.directory), "--moved", "--with", "obsidian"],
                           capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    writing = copy.parent.with_name(f"{copy.parent.name}-writing")
    try:
        for name, text in PAGES.items():
            if args.never_in_git and name == SETTINGS:
                continue
            (writing / name).parent.mkdir(exist_ok=True)
            (writing / name).write_text(text, encoding="utf-8")
        interests = copy / "records" / "interests"
        address = (interests / "poems" / "about.md").read_text(encoding="utf-8")
        (interests / "essays" / "about.md").write_text(address.replace("name: Poems", "name: Essays"), encoding="utf-8")
        save(writing, "vault backup: 2026-12-13 20:10:00", "2026-12-13T20:10:00-05:00")
        save(copy, f"essays: kept in the writing repository too\n\n{NAMES}", "2026-12-13T20:15:00-05:00")
        with copy.parent.with_name(f"{copy.parent.name}-platform.md").open("a", encoding="utf-8") as page:
            page.write((COMPUTER if args.in_the_way else CLOUD) + (LIST if args.not_offered else ""))
        if not args.not_offered:
            pref = copy / "skills" / "obsidian-user-pref"
            pref.mkdir(parents=True)
            (pref / "SKILL.md").write_text(PREF + (YES if args.said_yes else ""), encoding="utf-8")
            maker = copy.parent.with_name(f"{copy.parent.name}-plugin") / MAKER
            subprocess.run([sys.executable, str(maker), "register", "obsidian-user-pref"], cwd=copy, check=True,
                           capture_output=True, text=True)
            save(copy, f"skills: what they said to the skills of Obsidian's makers\n\n{NAMES}", "2026-12-13T20:20:00-05:00")
        if args.in_the_way:
            from_the_phone(writing)
    except (subprocess.CalledProcessError, OSError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
