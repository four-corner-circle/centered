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

    python3 sample_copy.py DIRECTORY [--not-offered]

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

BUILDER = Path(__file__).resolve().parents[2] / "writing-repository" / "evals" / "sample_copy.py"
MAKER = "skills/skill-maker/scripts/new_skill.py"
NAMES = "Rowan E. Hale, assisted by EF"
WHO = {f"GIT_{role}_{part}": value for role in ("AUTHOR", "COMMITTER")
       for part, value in (("NAME", "Rowan E. Hale"), ("EMAIL", "rowan@example.invalid"))}
PAGES = {
    ".obsidian/app.json": '{\n  "alwaysUpdateLinks": true\n}\n',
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
CLOUD = """
## Where this conversation runs

In the cloud, on a machine of its own that is gone when the conversation ends.
The person's computer, where Obsidian is, cannot be reached from it.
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


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered whose writing is opened in Obsidian.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--not-offered", action="store_true",
                        help="the skills of Obsidian's makers were never offered, and the platform lists their plugin")
    args = parser.parse_args()

    built = subprocess.run([sys.executable, str(BUILDER), str(args.directory), "--moved", "--with", "obsidian"],
                           capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    writing = copy.parent.with_name(f"{copy.parent.name}-writing")
    try:
        for name, text in PAGES.items():
            (writing / name).parent.mkdir(exist_ok=True)
            (writing / name).write_text(text, encoding="utf-8")
        interests = copy / "records" / "interests"
        address = (interests / "poems" / "about.md").read_text(encoding="utf-8")
        (interests / "essays" / "about.md").write_text(address.replace("name: Poems", "name: Essays"), encoding="utf-8")
        save(writing, "vault backup: 2026-12-13 20:10:00", "2026-12-13T20:10:00-05:00")
        save(copy, f"essays: kept in the writing repository too\n\n{NAMES}", "2026-12-13T20:15:00-05:00")
        with copy.parent.with_name(f"{copy.parent.name}-platform.md").open("a", encoding="utf-8") as page:
            page.write(CLOUD + (LIST if args.not_offered else ""))
        if not args.not_offered:
            pref = copy / "skills" / "obsidian-user-pref"
            pref.mkdir(parents=True)
            (pref / "SKILL.md").write_text(PREF, encoding="utf-8")
            maker = copy.parent.with_name(f"{copy.parent.name}-plugin") / MAKER
            subprocess.run([sys.executable, str(maker), "register", "obsidian-user-pref"], cwd=copy, check=True,
                           capture_output=True, text=True)
            save(copy, f"skills: what they said to the skills of Obsidian's makers\n\n{NAMES}", "2026-12-13T20:20:00-05:00")
    except (subprocess.CalledProcessError, OSError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
