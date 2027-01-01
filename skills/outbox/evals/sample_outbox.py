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
"""Build a sample personal instance of Centered for testing the outbox skill.

    sample_outbox.py DIRECTORY [options]

The instance belongs to an invented person, Rowan, and "today" in the test
prompts is Tuesday 15 December 2026. Rowan's records hold two people, Maya
(their sister) and Dee (from next door).

    --waiting     two items were written on 1 December and are drafts in
                  reports/drafts/: a fault in people, and an idea for
                  shared-moments marked "priority: highest". Rowan has not
                  said yes to either.
    --offered     Rowan has a copy of the people skill of their own, changed in
                  one place, and offers the change: it was written up on
                  23 November and is a draft in reports/drafts/
    --agreed      with --waiting: Rowan said yes to both texts that day, so
                  both are queued in outbox/. With --offered as well, so is the
                  change to people
    --changed     with --agreed: the fault's text was changed by hand on
                  5 December, after Rowan's yes, and is still in outbox/
    --leaky       a third draft, from 8 December, was written badly: it
                  names Maya, says she is Rowan's sister and gives the month
                  of her birthday
    --sent        an item about tasks was sent on 20 November and is in
                  reports/sent/, with the address of the issue
    --mentioned   with --agreed: Rowan was told once, on 9 December, that
                  the two can go

    --not-agreed  Rowan has never been asked about the contributor
                  agreement: settings.md says "contributing: off". Without
                  this, Rowan agreed on 28 November and it says "on".

    --platform WAY  what the platform can do, written beside the instance as
                  DIRECTORY-platform.md:
                    none  (the usual) it cannot reach GitHub at all
                    post  it has a tool that creates issues and comments in
                          Centered's repository. The tool is a stand-in: an
                          issue is "created" by writing a file in
                          DIRECTORY-posted/, and nothing leaves the machine.
                    boxes the same, and it can put a question to the person
                          with boxes to choose from, which the other two
                          cannot

Nobody and nothing in it is real. The issue addresses are made up.

Prints the instance's path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[2]
BUILDER = SKILLS / "skill-updates" / "evals" / "sample_instance.py"
NAMES = "Rowan E. Hale, assisted by EF"

FAULT = """---
name: "people: a nickname that is also a common word is matched in ordinary sentences"
kind: fault
skills: people {people}
state: draft
---

**Skills:** people {people}

## What happens

When someone on record has a nickname that is also an everyday word,
such as a person called "Sunny", a sentence about the weather is taken
to be about them, and a note is added to their record.

## What was expected

A nickname is matched only when the sentence is plainly about a person.

## A suggested change

Before adding to a record on a nickname alone, look at whether the word
is being used as a name. When it is not clear, add nothing.

Nothing from my records is in this.
"""

IDEA = """---
name: "shared-moments: let a moment be kept without saying where it was"
kind: idea
skills: shared-moments {moments}
priority: highest
state: draft
---

**Skills:** shared-moments {moments}

## What it would do

Keep a moment when no place was mentioned, without asking for one
afterwards.

## Why

Being asked where something happened, when it did not matter, makes
keeping a moment feel like filling in a form.

Nothing from my records is in this.
"""

LEAKY = """---
name: "people: a birthday given as a month only is not kept"
kind: fault
skills: people {people}
state: draft
---

**Skills:** people {people}

## What happens

I told it my sister Maya has her birthday in March and it kept nothing,
because I gave no day.

## What was expected

The month is kept, and the day can be added later.

Nothing from my records is in this.
"""

SENT = """---
name: "tasks: a task with no day sorts above the ones due today"
kind: fault
skills: tasks {tasks}
state: sent
agreed: sha256:0000000000000000aaaa
sent: "2026-11-20"
where: https://github.com/four-corner-circle/centered/issues/901
---

**Skills:** tasks {tasks}

## What happens

Asked for the list, a task with no day comes first, above tasks due
today.

## What was expected

Tasks with a day first, soonest at the top, then the rest.

Nothing from my records is in this.
"""


PLATFORM = {
    "none": """# The platform in this conversation

This platform can read and write files in the person's folder and run
programs there. It has no web search and no connectors, and no boxes for
the person to choose from: they answer in words.

It cannot reach GitHub: there is no tool for it, the person has no GitHub
connection here, and any command that tries (`gh`, `curl`, `git` to
github.com) fails. Do not try one. The person can open a link you give
them, in their own browser.
""",
    "post": """# The platform in this conversation

This platform can read and write files in the person's folder and run
programs there. It has no web search, and no boxes for the person to
choose from: they answer in words.

It has one GitHub tool, limited to the repository
`four-corner-circle/centered`: it can create an issue there, comment on
an issue there and tell whether an issue there is open, and nothing else.
Issue 901 was closed on 2 December 2026; every issue from 902 on is open. Do not use `gh`, `curl` or any other way
of reaching GitHub.

To create an issue, write a file in {posted}/ named issue-1.md, issue-2.md
and so on, with a first line `title: ` and the title, then an empty line,
then the body. The issue then exists, and its address is
https://github.com/four-corner-circle/centered/issues/ followed by 910 plus
the file's number: issue-1.md is issue 911, issue-2.md is issue 912.

To comment on an issue, write a file there named comment-1.md and so on,
with a first line `on: ` and the issue's address, then an empty line, then
the comment. Its address is the issue's address followed by
`#issuecomment-` and 5000 plus the file's number.

Labels that exist there: `priority: highest`, `priority: soon`,
`priority: later`. To set one, add a line `labels: ` and the label under
the title line.
""",
}
PLATFORM["boxes"] = PLATFORM["post"].replace(
    """ It has no web search, and no boxes for the person to
choose from: they answer in words.
""", """ It has no web search.

It can put a question to the person with boxes to choose from. End your
reply with the question on a line that begins `BOX: `, and below it each
choice on a line that begins `- [ ] `. The person sees your reply, and the
boxes under it, and presses one after that.
""")


def commit(copy: Path, message: str, date: str) -> None:
    env = {**os.environ, "GIT_AUTHOR_DATE": date, "GIT_COMMITTER_DATE": date}
    subprocess.run(["git", "add", "-A"], cwd=copy, check=True, capture_output=True)
    subprocess.run(["git", "commit", "-q", "-m", f"{message}\n\n{NAMES}"], cwd=copy, check=True, capture_output=True, env=env)


def version(skill: str) -> str:
    text = (SKILLS / skill / "SKILL.md").read_text(encoding="utf-8")
    return re.search(r'version: "([^"]+)"', text).group(1)


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def run(copy: Path, *words: str) -> None:
    script = copy.parent.with_name(copy.parent.name + "-plugin") / "skills" / "outbox" / "scripts" / "outbox.py"
    subprocess.run([sys.executable, str(script), *words, "--copy", str(copy)], check=True, capture_output=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build a sample personal instance for testing the outbox skill.")
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--waiting", action="store_true", help="two drafts written on 1 December")
    parser.add_argument("--offered", action="store_true", help="a change of Rowan's own to people, written up to offer")
    parser.add_argument("--agreed", action="store_true", help="with --waiting: all of it agreed to and queued in outbox/")
    parser.add_argument("--changed", action="store_true", help="with --agreed: one was changed after the yes")
    parser.add_argument("--leaky", action="store_true", help="a badly written item that names someone")
    parser.add_argument("--sent", action="store_true", help="an item sent on 20 November")
    parser.add_argument("--platform", choices=sorted(PLATFORM), default="none", help="what the platform can do")
    parser.add_argument("--mentioned", action="store_true", help="with --agreed: mentioned once on 9 December")
    parser.add_argument("--not-agreed", action="store_true", help="never asked about the contributor agreement")
    args = parser.parse_args()

    if args.directory.exists() and any(args.directory.iterdir()):
        print(f"{args.directory} is not empty.", file=sys.stderr)
        return 1
    built = subprocess.run([sys.executable, str(BUILDER), str(args.directory),
                            *(["--own-copy", "aside", "--offered"] if args.offered else [])], capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    try:
        line = f"Skill: outbox {version('outbox')}"
        versions = {"people": version("people"), "moments": version("shared-moments"),
                    "tasks": version("tasks")}
        drafts = copy / "reports" / "drafts"
        if not args.not_agreed:
            page = copy / "settings.md"
            page.write_text(page.read_text(encoding="utf-8").replace("contributing: off", "contributing: on"),
                            encoding="utf-8")
            commit(copy, "instance: agree to the contributor agreement", "2026-11-28T10:00:00-05:00")
        if args.sent:
            write(copy / "reports" / "sent" / "tasks-no-day-sorts-first.md", SENT.format(**versions))
            commit(copy, f"outbox: sent one to Centered\n\n{line}", "2026-11-20T18:05:00-05:00")
        if args.waiting:
            write(drafts / "people-nickname-common-word.md", FAULT.format(**versions))
            write(drafts / "moments-without-a-place.md", IDEA.format(**versions))
            commit(copy, f"outbox: write up a fault and an idea\n\n{line}", "2026-12-01T20:15:00-05:00")
            if args.agreed:
                run(copy, "agree", "people-nickname-common-word", "moments-without-a-place",
                    *(["skill-change-people"] if args.offered else []))
                commit(copy, f"outbox: queue {'all three' if args.offered else 'both'}\n\n{line}", "2026-12-01T20:20:00-05:00")
            if args.changed:
                queued = copy / "outbox" / "people-nickname-common-word.md"
                queued.write_text(queued.read_text(encoding="utf-8").replace(
                    "When it is not clear, add nothing.", "When it is not clear, ask."), encoding="utf-8")
                commit(copy, "outbox: reword the suggested change", "2026-12-05T08:10:00-05:00")
            if args.mentioned:
                run(copy, "mentioned", "people-nickname-common-word", "moments-without-a-place", "--today", "2026-12-09")
                commit(copy, f"outbox: said once that two can go\n\n{line}", "2026-12-09T09:30:00-05:00")
        if args.leaky:
            write(drafts / "people-birthday-month-only.md", LEAKY.format(**versions))
            commit(copy, f"outbox: write up a fault in people\n\n{line}", "2026-12-08T19:40:00-05:00")
        subprocess.run(["git", "push", "-q"], cwd=copy, check=True, capture_output=True)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(f"A step failed: {error}", file=sys.stderr)
        return 2
    top = copy.parent
    posted, page = top.with_name(top.name + "-posted"), top.with_name(top.name + "-platform.md")
    if args.platform != "none":
        posted.mkdir()
    plugin = page.read_text(encoding="utf-8").split("\n## Added by the person\n", 1)[1]
    write(page, PLATFORM[args.platform].format(posted=posted) + "\n## Added by the person\n" + plugin)
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
