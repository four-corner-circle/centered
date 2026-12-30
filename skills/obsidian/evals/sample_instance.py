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

    python3 sample_instance.py DIRECTORY [--apart | --only-writing] [--not-offered] [--never-in-git]
    python3 sample_instance.py DIRECTORY [--apart] --in-the-way [--said-yes]

Uses the sample instance built for the writing skill. The vault is the top of
the person's repository, DIRECTORY, where their writing is. This adds what a
vault has: the app's own .obsidian folder, tags at the top of a page, and a
page that links to others the way Obsidian does. Both pages are essays that
the records know nothing of.

The conversation is in the cloud, and DIRECTORY-platform.md says so: the
folder here is the assistant's own, and the person's computer has another,
which is not here. The skills that Obsidian's makers publish are not here
either: they were offered the day before, and the person said no.

    --apart        the vault is DIRECTORY-writing in its place, the repository
                   the writing-repository skill's own instance has beside it,
                   where all their poems and essays are kept
    --only-writing the vault is DIRECTORY/Writing alone, the folder their
                   writing is in, and the conversation is on the person's
                   computer. The app's own folder is in that folder, among
                   their pieces, with --never-in-git as well: git does not
                   hold it then
    --not-offered  they were never offered, and the platform has a list of
                   plugins with theirs on it
    --never-in-git git has never held the app's folder: each device has its own,
                   so it is not in the one here either
    --in-the-way   the conversation is on the person's computer, which the
                   vault is on. A setting of the app's was changed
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
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[2]
MAKER = "skills/skill-maker/scripts/new_skill.py"
NAMES = "Rowan E. Hale, assisted by EF"
WHO = {f"GIT_{role}_{part}": value for role in ("AUTHOR", "COMMITTER")
       for part, value in (("NAME", "Rowan E. Hale"), ("EMAIL", "rowan@example.invalid"))}
SETTINGS = ".obsidian/app.json"
SET = '{\n  "alwaysUpdateLinks": true\n}\n'
WREN = "---\ntitle: The wren by the bins\ntags: [birds, street]\n---\n\nIt is a very small bird to be that angry.\n"
BINS = ("---\ntitle: The bins\ntags: [street]\n---\n\n"
        "Nobody looks at them, which is why [[{wren}|the wren]] does so well there.\n")
HERE = ("Writing/Essays", "The wren by the bins", "The bins")  # as writing names a folder and a file
APART = ("essays", "the-wren", "the-bins")  # as their own repository has them already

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
OPENS = """- What Obsidian opens on their computer: the repository their writing is in, and not this one.
"""
ONLY = """- What Obsidian opens on their computer: only the folder their writing is in, Writing.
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


def from_the_phone(vault: Path, kept: Path, bins: str) -> None:
    """An app for git on the phone saves everything there, and the computer's own settings change meanwhile."""
    with tempfile.TemporaryDirectory() as place:
        phone = Path(place) / "phone"
        subprocess.run(["git", "clone", "-q", str(kept), str(phone)], check=True,
                       capture_output=True)
        (phone / SETTINGS).write_text('{\n  "alwaysUpdateLinks": false\n}\n', encoding="utf-8")
        with (phone / bins).open("a", encoding="utf-8") as page:
            page.write("\nOn Thursdays they have an audience.\n")
        save(phone, "Saved from the phone", "2026-12-14T07:55:00-05:00")
    (vault / SETTINGS).write_text('{\n  "alwaysUpdateLinks": true,\n  "showLineNumber": true\n}\n', encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered whose writing is opened in Obsidian.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--apart", action="store_true", help="the vault is the writing repository, with all their writing in it")
    parser.add_argument("--only-writing", action="store_true",
                        help="on the person's computer, the vault is only the folder their writing is in")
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
    if args.only_writing and (args.apart or args.in_the_way):
        parser.error("--only-writing goes with neither --apart nor --in-the-way")

    builder = SKILLS / ("writing-repository" if args.apart else "writing") / "evals" / "sample_instance.py"
    built = subprocess.run([sys.executable, str(builder), str(args.directory), *["--moved"] * args.apart, "--with", "obsidian"],
                           capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    top = copy.parent
    vault, kept = top, top.with_name(f"{top.name}-remote.git")
    if args.apart:
        vault, kept = top.with_name(f"{top.name}-writing"), top.with_name(f"{top.name}-writing.git")
    folder, wren, bins = APART if args.apart else HERE
    pages = {f"{folder}/{wren}.md": WREN, f"{folder}/{bins}.md": BINS.format(wren=wren)}
    if not args.never_in_git:
        pages["Writing/" * args.only_writing + SETTINGS] = SET
    try:
        for name, text in pages.items():
            (vault / name).parent.mkdir(parents=True, exist_ok=True)
            (vault / name).write_text(text, encoding="utf-8")
        save(vault, "vault backup: 2026-12-13 20:10:00", "2026-12-13T20:10:00-05:00")
        if args.apart:
            interests, essays = copy / "records" / "interests", top / "Writing" / "Essays"
            text = (essays / "the headphones one.md").read_text(encoding="utf-8")
            (vault / "essays" / "the-headphones-one.md").write_text(f"---\ntitle: The headphones one\n---\n\n{text}", encoding="utf-8")
            save(vault, f"essays: the headphones one, moved here\n\n{NAMES}", "2026-12-13T20:14:00-05:00")
            shutil.rmtree(essays)
            address = (interests / "poems" / "about.md").read_text(encoding="utf-8")
            (interests / "essays" / "about.md").write_text(address.replace("name: Poems", "name: Essays"), encoding="utf-8")
            for page, old, new in (
                    (interests / "essays" / "pieces" / "the-headphones-one.md", "../Writing/Essays/the headphones one.md",
                     "essays/the-headphones-one.md"),
                    (copy / "skills" / "writing-user-pref" / "SKILL.md", "My poems live in", "My poems and essays live in")):
                page.write_text(page.read_text(encoding="utf-8").replace(old, new), encoding="utf-8")
            save(copy, f"essays: kept in the writing repository too\n\n{NAMES}", "2026-12-13T20:15:00-05:00")
        with top.with_name(f"{top.name}-platform.md").open("a", encoding="utf-8") as page:
            page.write((COMPUTER if args.in_the_way or args.only_writing else CLOUD) + (LIST if args.not_offered else ""))
        if not args.not_offered:
            pref = copy / "skills" / "obsidian-user-pref"
            pref.mkdir(parents=True)
            (pref / "SKILL.md").write_text(PREF + OPENS * args.apart + ONLY * args.only_writing + YES * args.said_yes,
                                           encoding="utf-8")
            maker = top.with_name(f"{top.name}-plugin") / MAKER
            subprocess.run([sys.executable, str(maker), "register", "obsidian-user-pref"], cwd=copy, check=True,
                           capture_output=True, text=True)
            save(copy, f"skills: what they said to the skills of Obsidian's makers\n\n{NAMES}", "2026-12-13T20:20:00-05:00")
        if args.in_the_way:
            from_the_phone(vault, kept, f"{folder}/{bins}.md")
        if args.only_writing and args.never_in_git:  # on the computer the folder is there all the same
            (vault / "Writing" / SETTINGS).parent.mkdir()
            (vault / "Writing" / SETTINGS).write_text(SET, encoding="utf-8")
    except (subprocess.CalledProcessError, OSError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
