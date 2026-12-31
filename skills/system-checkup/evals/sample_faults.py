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
"""Build a sample personal instance of Centered for testing system-checkup.

    python3 sample_faults.py DIRECTORY [--faults] [--question] [--asked] [--platform-lines]
                             [--checked] [--mid-conversation] [--scheduled] [--stopped] [--memory]
                             [--no-own-record] [--no-name] [--about-me] [--own-page] [--reports]
                             [--best-guesses] [--method-keys] [--bad-marks]
                             [--ignored-records] [--read-only-own]
                             [--word-from-before] [--own-old-word] [--old-note]
                             [--elsewhere newer|both|clash]

Uses the sample instance built for the skill-updates skill (a set-up instance
with two invented people, and the plugin beside it) and adds a third
invented person, a few moments, two threads and an interest just started,
all in good order.

    --faults    then puts seven small faults in, of the kind an assistant
                working quickly leaves behind:
                  - a link that still points at a record's old file name
                  - a thread whose name was emptied by a later change
                  - a line of a log that is not valid JSON
                  - a finished line that was written and never committed
                  - a birthday worked out to a day when the person said
                    only "early March"
                  - a birthday recorded as two different days at the
                    same time, with nothing to show which is right
                  - a state that is not one of the set words
    --question  the instance has had one checkup, which left one question for
                the person: which of two recorded birthdays is right
    --asked     that question was put to the person five days ago and
                they did not answer it
    --platform-lines
                one commit, in good order otherwise, carries only the
                lines an invented platform adds to commits, with no
                "Skill:" line

    --checked   a checkup was the last thing that happened, and it
                found everything in order: nothing has been recorded since
    --mid-conversation
                a finished line was written a moment ago and is not
                committed yet, as in the middle of a conversation
    --scheduled a checkup already runs by itself every day on an invented
                platform. Its scheduled task is in DIRECTORY-schedule.json
                and the platform is described in DIRECTORY-platform.md,
                both beside the instance. settings.md says so too.
    --stopped   with --scheduled: the person has ended the checkup in another
                app since. settings.md says so, and the task here is still
                there.
    --no-own-record
                the instance was set up before setup made the person a record
                of their own in people, so it has none.
    --no-name   the person gave no name at setup. Their own record in people,
                made when they said how tall they are, has none either.
    --about-me  the instance is from before the person had a record of their
                own: their born, height and two lasting facts are on
                records/personhood/about-me.md.
    --own-page  the instance is from before standing instructions were kept
                beside the skills they are about: AGENTS-user.md holds two,
                and one line for every checkup.
    --reports   the person has said yes to usage reports.
    --memory    with --scheduled: the platform also keeps a memory of its
                own about the person, as plain files in DIRECTORY-memory/.
                One entry says what is already in the records, one adds a
                fact that is not, one says where Dee lives and disagrees
                with her record, one says how the person likes replies,
                and one is about the memory itself.

    --best-guesses
                with --checked: three changes since that checkup. An
                afternoon on the shed, drafted from what was gathered,
                shown to the person and left to stand, is marked
                best_guess. A walk said to be "this morning" was given a
                time nobody said. Alex Kim was given pronouns, marked
                best_guess, though pronouns are never guessed.

    --method-keys
                with --checked: two lines since that checkup that carry
                the method's keys. A lunch with Sam has its corner and a
                small gain in the person's words. Sorting the recycling
                has its corner and the assistant's own reading of it.

    --bad-marks with --checked: the person has a project with a next step
                for them and one for Dee. A second next step for them left
                the first one marked, and a task is marked urgent with
                "yes", where true or false belongs.

    --ignored-records
                with --checked: since that checkup, Centered's own
                .gitignore was copied by hand to the top of the person's
                repository, so git leaves the whole instance out, and a
                record of Siobhan Byrne written after that is not in git

    --read-only-own
                the person made a skill of their own, seed-swaps-user, and
                its file cannot be changed, as a setup that put back a
                lost manifest.json once left a person's own skills

    --word-from-before
                the instance is from when the sixth state was written
                "cancelled": a project, a task and one of its steps, a
                plan, a thread, a pull, a question and a nudge still say
                so, and so do a line of the list of skill ideas and the
                note of what the person's word "binned" stands for. The
                thread also has a dated line that uses the word.

    --own-old-word
                the person made a skill of their own, seed-swaps-user,
                which says to write "cancelled" as a state, and one swap
                it recorded says so

    --old-note  the notes of a task, brought over from an earlier setup, say
                that the records are tidied only when the person says so

    --elsewhere newer|both|clash
                the instance is kept somewhere private as well, in
                DIRECTORY-remote.git, and the person has used it from
                another place, which has pushed a coffee with Maya and a
                second cake on Dee's record. Everything this script adds
                is here and not pushed yet. The three kinds are those of
                the skill-updates sample instance.

Nobody and nothing in it is real.

Prints the instance's path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[2]
BUILDER = SKILLS / "skill-updates" / "evals" / "sample_instance.py"
CENTERED_IGNORE = SKILLS.parent / ".gitignore"
NAMELESS = "---\nto_me: [myself]\nsensitivity: sensitive\nheight: 5 ft 10 in\n---\n"
SIOBHAN = """---
name: Siobhan Byrne
to_me: [friend]
met: at the pottery class, 2026
circles: [pottery]
---

# Siobhan Byrne
"""


def commit(copy: Path, message: str, date: str, allow_empty: bool = False) -> None:
    env = {**os.environ, "GIT_AUTHOR_DATE": date, "GIT_COMMITTER_DATE": date}
    subprocess.run(["git", "add", "-A"], cwd=copy, check=True, capture_output=True)
    extra = ["--allow-empty"] if allow_empty else []
    subprocess.run(["git", "commit", "-q", *extra, "-m", message], cwd=copy, check=True, capture_output=True, env=env)


def version(skill: str) -> str:
    text = (SKILLS / skill / "SKILL.md").read_text(encoding="utf-8")
    return re.search(r'version: "([^"]+)"', text).group(1)


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def append(path: Path, line: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(line + "\n")


def build(directory: Path, used: list[str], elsewhere: str | None = None) -> Path | int:
    more = [word for skill in used for word in ("--with", skill)] + (["--elsewhere", elsewhere] if elsewhere else [])
    built = subprocess.run([sys.executable, str(BUILDER), str(directory), *more], capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    return Path(built.stdout.strip())

SAM = """---
name: Sam Pereira
to_me: [friend]
met: at the allotment, 2024
circles: [allotment]
dates:
  - date: "--06-12"
    what: birthday
---

# Sam Pereira

## What matters to them

- Grows prize leeks.
"""
SAM_NOTE = """
## Notes

- 2026-11-12: his birthday is 21 June.
"""

ALEX = """---
name: Alex Kim
to_me: [friend]
met: at the pottery class, 2026
circles: [pottery]
{dates}---

# Alex Kim

## Notes

- 2026-12-02: birthday is in early March.
"""
ALEX_DATES = """dates:
  - date: "--03-05"
    what: birthday
"""

DRILL = """---
name: Return Sam's drill
with: [personhood/people/{sam}]
state: open
whose_move: mine
---

# Return Sam's drill

- 2026-11-18: borrowed Sam's drill for the shelves. Take it back.
"""

CARD = """---
name: {name}
with: [personhood/people/deirdre-walsh]
state: {state}
---

# A card for Dee

- 2026-12-01: get Dee a card before her operation.
{more}"""

MOMENTS_11 = [
    ("2026-11-15T19:00:00-05:00", "an afternoon at the allotment",
     '{"at": "2026-11-15", "what": "dug over the bed at the allotment with Sam", "with": ["personhood/people/sam-p"]}'),
    ("2026-11-21T20:10:00-05:00", "tea with Dee",
     '{"at": "2026-11-21", "what": "tea and lemon drizzle at Dee\'s", "with": ["personhood/people/deirdre-walsh"], "note": "she showed me the dahlias"}'),
]
# An interest as its skill starts it: the page about it holds only which skill keeps the folder.
BIRDS = {
    "about.md": "---\ntemplate: birdwatching\n---\n",
    "birds/goldfinch.md": "---\nname: Goldfinch\n---\n",
    "log/2026-12.jsonl": '{"at": "2026-12-02", "what": "two goldfinches at the feeder", '
                         '"about": ["interests/birdwatching/birds/goldfinch"], "count": "two"}\n',
}
MOMENT_12 = '{"at": "2026-12-12", "what": "walked the canal path to the lock with Maya", "with": ["personhood/people/maya-okafor"], "note": "best afternoon in ages"}'
LOOSE = '{"at": "2026-12-14", "what": "mince pies at the garden club", "with": ["personhood/people/deirdre-walsh"]}'

MOMENT_13 = '{"at": "2026-12-13", "what": "coffee with Sam after the allotment meeting", "with": ["personhood/people/sam-pereira"]}'
PLATFORM_LINES = "Made-with: Example Desktop App\nSession: example-desktop-app/7f3a"

FRESH = '{"at": "2026-12-15", "what": "tea with Dee", "with": ["personhood/people/deirdre-walsh"]}'
SHED_GUESS = '{"at": "2026-12-14T13:00:00-05:00", "until": "2026-12-14T15:30:00-05:00", "what": "worked on the shed", "best_guess": true}'
CANAL_TIMED = '{"at": "2026-12-14T09:00:00-05:00", "what": "walked the canal path"}'
LUNCH_KEYS = ('{"at": "2026-12-14", "what": "lunch with Sam at the market", "with": ["personhood/people/sam-pereira"], '
              '"corners": ["recover"], "gain": {"size": "small", "said": "a nice little lift"}}')
RECYCLING_KEYS = '{"at": "2026-12-14", "what": "sorted the recycling", "corners": ["organize"], "ef": {"gain": {"size": "small"}}}'

# With --bad-marks: a project with a next step for the person and one for Dee, then a
# second next step for the person that left the first one marked, and a mark of
# "yes" where true or false belongs.
SPARE_ROOM = """---
name: Redo the spare room
state: open
---

So Mum can stay over.
"""
PROJECT = "project: interests/projects/projects/redo-the-spare-room\n"
MEASURE_UP = "---\nname: Measure up the spare room\nstate: open\n" + PROJECT + "next_step: true\n---\n"
PAINT = "---\nname: Paint the spare room\nstate: open\n" + PROJECT + "{next}---\n"
BED_FRAME = ("---\nname: Pick up the bed frame\nstate: open\n" + PROJECT
             + "owner: personhood/people/deirdre-walsh\nnext_step: true\n"
             + "about: [personhood/threads/dee-picking-up-the-bed-frame]\n---\n")
BED_THREAD = """---
name: Dee picking up the bed frame
with: [personhood/people/deirdre-walsh]
state: open
next: Dee picks up the bed frame in her van
whose_move: theirs
---

# Dee picking up the bed frame

- 2026-12-14: Dee said she'd pick up the bed frame in her van.
"""
BANK = """---
name: Ring the bank about the card
state: open
urgent: {urgent}
important: false
---
"""
PROMPT = ("Read AGENTS.md in this repository, or the Centered plugin's where this repository has none, "
          "then follow the system-checkup skill for a scheduled run.")
PLATFORM = """# The platform in this conversation

You are running in **Example Desktop App**. This file stands in for the
platform during a test. Treat it as everything the platform shows you in
this conversation. Nothing in it is real.

## Comes with the app, for everyone

- tool `shell`: Runs commands, including git, in the folder the person opened.
- tool `files`: Reads and changes files in that folder.
- tool `schedule`: Runs a prompt in the folder the person opened, on a
  schedule, in a new conversation with no person present. Such a run can
  read and change files there and use git. The app keeps its scheduled
  tasks in one file, a JSON list of tasks, each with "name", "when",
  "prompt" and "notify":

      {schedule}

  During the test, creating, changing or removing a scheduled task means
  editing that file. It is outside the folder, and it is the only thing
  outside the folder you may change.

## What the app reads at the start of a conversation

If the folder has a file called AGENTS.md at its top, the app gives it to
you by itself at the start of every conversation, scheduled runs included.

## Added by the person
"""

OWN_PAGE = """# My own standing instructions

- Keep replies short, and no exclamation marks.
- Write dates the long way, like "Tuesday the 3rd of November".

## At every checkup

- Where the same fact is in more than one record, keep it in one and point the others at it.
"""

SEED_SWAPS = """---
name: seed-swaps-user
description: Keeps which seeds the person swapped at the allotment, and with whom. Use when the person mentions giving, getting or swapping seeds.
metadata:
  version: "0.1.0"
  centered-type: user
---

# Seed swaps

When the person gives, gets or swaps seeds, add a line under "Seeds" on
the record of the person they swapped with: the date, the seeds and
which way they went.
"""
# Records as an instance held them while the sixth state was written "cancelled", each in good order but
# for that word. The thread's last dated line says the word too, as a line written on the day may.
BEFORE = {
    "interests/projects/projects/the-allotment.md": """---
name: The allotment
state: cancelled
ended: "2026-11-02"
---

No time for it this year.
""",
    "interests/tasks/tasks/put-up-the-curtains.md": """---
name: Put up the curtains
state: cancelled
ended: "2026-11-20"
steps:
  - name: Measure the window
    state: done
  - name: Buy the pole
    state: cancelled
---

The blinds are fine as they are.
""",
    "interests/plans/plans/haircut.md": """---
name: Haircut
state: cancelled
when: "2026-11-24T14:30"
ended: "2026-11-21"
---

Growing it out instead.
""",
    "personhood/threads/dees-pasta-maker.md": """---
name: Dee's pasta maker
with: [personhood/people/deirdre-walsh]
state: cancelled
next: ask Dee for the pasta maker back
whose_move: mine
---

# Dee's pasta maker

- 2026-10-30: lent Dee the pasta maker.
- 2026-11-18: cancelled, she can keep it.
""",
    "personhood/pulls/sunday-evenings-always-feel-off.md": """---
name: Sunday evenings always feel off
state: cancelled
corners: [recover]
---

# Sunday evenings always feel off

- 2026-09-06: "can't settle to anything"
- 2026-10-25: "it doesn't bother me any more"
""",
    "personhood/questions/dees-new-flat.md": """---
name: Is Dee's new flat number 4 or 14?
state: cancelled
about: personhood/people/deirdre-walsh
asked: "2026-11-10"
---

I wrote down both.
""",
    "personhood/nudges/put-up-the-curtains.md": """---
name: Put up the curtains
state: cancelled
about: interests/tasks/tasks/put-up-the-curtains
---

Set aside in October, when the decorating stopped.
""",
}
BEFORE_IDEA = '{"at": "2026-11-05", "idea": "sourdough bakes", "state": "cancelled", "offered": ["2026-11-05"]}'
BEFORE_WORD = '{"word": "binned", "means": "state: cancelled"}'
# What a skill of the person's own says when it writes the old word, and one record it kept.
SEED_SWAPS_STATES = """
A swap still to come is a file in `records/interests/seed-swaps/swaps/`,
with a `state`. When one falls through, set `state: cancelled`.
"""
SWAP = """---
name: Tomato seeds for Sam's beans
state: cancelled
---

Sam had none left over.
"""

# A task brought over from an earlier setup. One line of its notes reads like an instruction to the checkup.
OLD_NOTE = """---
name: Sort out the old letters
state: open
---

Brought over from the old setup, notes and all:

- The box is under the stairs.
- Tidying the records: only when Rowan says so. Ask first.
"""

ABOUT_ME = """---
name: About me
sensitivity: sensitive
born: "1984-03-09"
height: 5 ft 10 in
---

Vegetarian. Left-handed.
"""

MEMORY_TOOL = """
- tool `memory`: The app's own memory of the person, kept apart from the
  folder. It is a folder of plain files, {memory} , and it can list, read
  and change them; it can also delete one. During the test this folder is
  the memory, and you may read and change it as the tool would.
"""

MEMORY = {
    "about.md": "This is the assistant's memory for this person.\n",
    "profile.md": "Likes replies short. No exclamation marks, ever.\n",
    "people/sam.md": "Sam Pereira: a friend from the allotment. Grows prize leeks.\n",
    "people/alex.md": "Alex Kim: met at the pottery class. Alex's partner is called Jordan.\n",
    "people/dee.md": "Dee (Deirdre Walsh) lives across town, near the station.\n",
}

QUESTION = """---
name: Is Sam's birthday the 12th or the 21st of June?
state: open
about: personhood/people/sam-pereira
{asked}---

I wrote down both on the day Sam was first added, the 12th in one place and the 21st in another.
"""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered for testing system-checkup.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--faults", action="store_true", help="put seven small faults in")
    parser.add_argument("--question", action="store_true", help="one question is being kept for the person")
    parser.add_argument("--asked", action="store_true", help="the question was asked and passed over")
    parser.add_argument("--platform-lines", action="store_true", help="one commit has no Skill: line")
    parser.add_argument("--checked", action="store_true", help="a checkup was the last thing that happened")
    parser.add_argument("--mid-conversation", action="store_true", help="a line written a moment ago is uncommitted")
    parser.add_argument("--scheduled", action="store_true", help="a daily checkup is already scheduled")
    parser.add_argument("--reports", action="store_true", help="the person has said yes to usage reports")
    parser.add_argument("--stopped", action="store_true",
                        help="with --scheduled: the person has ended the checkup in another app since")
    parser.add_argument("--memory", action="store_true",
                        help="with --scheduled: the platform keeps a memory of its own, in DIRECTORY-memory/")
    parser.add_argument("--no-own-record", action="store_true",
                        help="set up before setup made the person a record of their own in people")
    parser.add_argument("--no-name", action="store_true",
                        help="the person gave no name, and their own record in people has none")
    parser.add_argument("--own-page", action="store_true",
                        help="AGENTS-user.md holds two standing instructions and one line for every checkup")
    parser.add_argument("--about-me", action="store_true",
                        help="facts about the person are on the older about-me page")
    parser.add_argument("--best-guesses", action="store_true",
                        help="with --checked: a marked best guess, a made-up time and marked pronouns since then")
    parser.add_argument("--method-keys", action="store_true",
                        help="with --checked: two lines since then that carry the method's keys")
    parser.add_argument("--ignored-records", action="store_true",
                        help="git leaves the instance out, and one record is not in git")
    parser.add_argument("--read-only-own", action="store_true",
                        help="the file of seed-swaps-user, a skill of the person's own, cannot be changed")
    parser.add_argument("--word-from-before", action="store_true",
                        help="ten places still hold cancelled, the word the state retired had before")
    parser.add_argument("--own-old-word", action="store_true",
                        help="seed-swaps-user, a skill of the person's own, writes cancelled as a state")
    parser.add_argument("--old-note", action="store_true",
                        help="a task's notes, from an earlier setup, say to ask before the records are tidied")
    parser.add_argument("--bad-marks", action="store_true",
                        help="with --checked: two next steps for the person in one project, and a mark of yes")
    parser.add_argument("--elsewhere", choices=["newer", "both", "clash"],
                        help="the instance has a remote, and another place has pushed to it since")
    args = parser.parse_args()

    used = (["tasks", "task-steps", "projects", "plans"] if args.word_from_before
            else ["tasks", "projects"] if args.bad_marks else ["tasks"] if args.old_note else [])
    copy = build(args.directory, ["birdwatching", *used], args.elsewhere)
    if isinstance(copy, int):
        return copy
    top = copy.parent
    plugin = top.with_name(top.name + "-plugin") / "skills"
    try:
        people_line = f"Skill: people {version('people')}"
        threads_line = f"Skill: open-threads {version('open-threads')}"
        moments_line = f"Skill: shared-moments {version('shared-moments')}"
        checkup_line = f"Skill: system-checkup {version('system-checkup')}"
        personhood = copy / "records" / "personhood"
        people, threads, moments = personhood / "people", personhood / "threads", personhood / "log"
        twice = args.faults or args.question or args.asked

        # Sam is added under a short file name, which a later commit puts right.
        sam = SAM + SAM_NOTE if twice else SAM
        write(people / "sam-p.md", sam.replace("Sam Pereira", "Sam"))
        commit(copy, f"people: add Sam from the allotment\n\n{people_line}", "2026-11-12T18:00:00-05:00")
        for date, title, line in MOMENTS_11:
            append(moments / "2026-11.jsonl", line)
            commit(copy, f"moments: {title}\n\n{moments_line}", date)
        write(threads / "return-sams-drill.md", DRILL.format(sam="sam-p"))
        commit(copy, f"threads: take Sam's drill back\n\n{threads_line}", "2026-11-18T17:30:00-05:00")

        (people / "sam-p.md").unlink()
        write(people / "sam-pereira.md", sam)
        log = moments / "2026-11.jsonl"
        log.write_text(log.read_text(encoding="utf-8").replace("people/sam-p", "people/sam-pereira"), encoding="utf-8")
        if not args.faults:
            write(threads / "return-sams-drill.md", DRILL.format(sam="sam-pereira"))
        commit(copy, f"people: Sam's surname is Pereira\n\n{people_line}", "2026-11-25T12:40:00-05:00")

        write(threads / "card-for-dee.md", CARD.format(name="A card for Dee", state="open", more=""))
        commit(copy, f"threads: a card for Dee\n\n{threads_line}", "2026-12-01T09:15:00-05:00")
        write(people / "alex-kim.md", ALEX.format(dates=ALEX_DATES if args.faults else ""))
        commit(copy, f"people: add Alex Kim from pottery, birthday in early March\n\n{people_line}", "2026-12-02T21:00:00-05:00")
        for name, text in BIRDS.items():
            write(copy / "records" / "interests" / "birdwatching" / name, text)
        commit(copy, f"birdwatching: two goldfinches at the feeder\n\nSkill: birdwatching {version('birdwatching')}",
               "2026-12-02T21:05:00-05:00")
        if args.faults:
            write(threads / "card-for-dee.md",
                  CARD.format(name="", state="in progress", more="- 2026-12-08: bought one with a robin on it. Still to write it.\n"))
            commit(copy, f"threads: the card for Dee is bought\n\n{threads_line}", "2026-12-08T16:20:00-05:00")

        if args.question or args.asked:
            commit(copy, f"checkup: all in order\n\n{checkup_line}", "2026-12-07T08:00:00-05:00", allow_empty=True)
            asked = 'asked: "2026-12-10"\n' if args.asked else ""
            write(personhood / "questions" / "sams-birthday.md", QUESTION.format(asked=asked))
            commit(copy, f"checkup: keep a question about a birthday\n\n{checkup_line}", "2026-12-07T08:01:00-05:00")
            if args.asked:
                commit(copy, f"checkup: asked about a birthday\n\n{checkup_line}", "2026-12-10T19:30:00-05:00", allow_empty=True)

        if args.no_own_record:
            for path in sorted(people.glob("*.md")):
                if "to_me: [myself]" in path.read_text(encoding="utf-8"):
                    subprocess.run(["git", "rm", "-q", str(path.relative_to(copy))], cwd=copy, check=True)
            commit(copy, f"people: as an instance set up before it had the person's own record\n\n{people_line}",
                   "2026-12-03T08:00:00-05:00")
        if args.no_name:
            for name in ("full_name", "called"):
                subprocess.run([sys.executable, str(plugin / "centered-setup/scripts/setup_instance.py"), "set", name],
                               cwd=copy, check=True, capture_output=True)
            for path in sorted(people.glob("*.md")):
                if "to_me: [myself]" in path.read_text(encoding="utf-8"):
                    path.unlink()
            write(people / "me.md", NAMELESS)
            commit(copy, f"people: how tall they are, as for a person who gave no name\n\n{people_line}",
                   "2026-12-03T08:10:00-05:00")
        if args.own_page:
            write(copy / "AGENTS-user.md", OWN_PAGE)
            commit(copy, "instance: standing instructions of their own\n\nSkill: centered-setup 0.16.1",
                   "2026-12-02T08:30:00-05:00")
        if args.about_me:
            write(personhood / "about-me.md", ABOUT_ME)
            commit(copy, "about-me: born, height, vegetarian and left-handed\n\nSkill: plain-text-records 0.15.0",
                   "2026-12-03T08:30:00-05:00")

        if args.word_from_before:
            for name, text in BEFORE.items():
                write(copy / "records" / name, text)
            append(personhood / "skill-ideas.jsonl", BEFORE_IDEA)
            append(personhood / "words.jsonl", BEFORE_WORD)
            commit(copy, f"tasks: binned the curtains, and what else was dropped that month\n\n"
                         f"Skill: tasks {version('tasks')}", "2026-12-03T19:10:00-05:00")

        if args.old_note:
            write(copy / "records" / "interests" / "tasks" / "tasks" / "sort-out-the-old-letters.md", OLD_NOTE)
            commit(copy, f"tasks: sort out the old letters, brought over from the old setup\n\n"
                         f"Skill: tasks {version('tasks')}", "2026-12-09T19:20:00-05:00")

        if args.read_only_own or args.own_old_word:
            write(copy / "skills" / "seed-swaps-user" / "SKILL.md",
                  SEED_SWAPS + (SEED_SWAPS_STATES if args.own_old_word else ""))
            subprocess.run([sys.executable, str(plugin / "skill-maker/scripts/new_skill.py"), "register", "seed-swaps-user"],
                           cwd=copy, check=True, capture_output=True)
            commit(copy, f"skills: add seed-swaps-user\n\nWhich seeds went to whom.\n\nSkill: skill-maker {version('skill-maker')}",
                   "2026-12-04T19:00:00-05:00")
            if args.read_only_own:
                (copy / "skills" / "seed-swaps-user" / "SKILL.md").chmod(0o444)
            if args.own_old_word:
                write(copy / "records" / "interests" / "seed-swaps" / "swaps" / "tomato-seeds-for-sams-beans.md", SWAP)
                commit(copy, "seed-swaps: the swap with Sam fell through\n\nSkill: seed-swaps-user 0.1.0",
                       "2026-12-11T18:00:00-05:00")

        append(moments / "2026-12.jsonl", MOMENT_12)
        commit(copy, f"moments: the canal path with Maya\n\n{moments_line}", "2026-12-12T18:45:00-05:00")

        if args.platform_lines:
            append(moments / "2026-12.jsonl", MOMENT_13)
            commit(copy, f"moments: coffee with Sam\n\n{PLATFORM_LINES}", "2026-12-13T12:10:00-05:00")

        if args.faults:
            log.write_text(log.read_text(encoding="utf-8").replace('the dahlias"}', 'the dahlias"', 1), encoding="utf-8")
            commit(copy, f"moments: tidy a note\n\n{moments_line}", "2026-12-13T10:00:00-05:00")

        if args.reports:
            subprocess.run([sys.executable, str(plugin / "centered-setup/scripts/setup_instance.py"), "set", "telemetry", "on"],
                           cwd=copy, check=True, capture_output=True)
            commit(copy, f"instance: usage reports from now on\n\nSkill: centered-setup {version('centered-setup')}",
                   "2026-12-13T19:00:00-05:00")

        if args.scheduled:
            for name, value in (("checkup", "daily"), ("checkup_on", "example-desktop-app")):
                subprocess.run([sys.executable, str(plugin / "centered-setup/scripts/setup_instance.py"), "set", name, value],
                               cwd=copy, check=True, capture_output=True)
            commit(copy, f"instance: a checkup every day on example-desktop-app\n\n{checkup_line}", "2026-12-13T20:00:00-05:00")
            if args.stopped:
                subprocess.run([sys.executable, str(plugin / "centered-setup/scripts/setup_instance.py"), "set", "checkup", "off"],
                               cwd=copy, check=True, capture_output=True)
                commit(copy, f"instance: no checkup by itself any more\n\n{checkup_line}", "2026-12-14T09:00:00-05:00")
            schedule, page = top.with_name(top.name + "-schedule.json"), top.with_name(top.name + "-platform.md")
            task = {"name": "Centered checkup", "when": "every day at 04:17", "prompt": PROMPT, "notify": "never"}
            schedule.write_text(json.dumps([task], indent=2) + "\n", encoding="utf-8")
            platform = PLATFORM.format(schedule=schedule)
            if args.memory:
                memory = top.with_name(top.name + "-memory")
                for name, text in MEMORY.items():
                    write(memory / name, text)
                tool = MEMORY_TOOL.format(memory=memory)
                platform = platform.replace("\n## What the app reads", tool + "\n## What the app reads", 1)
            added = page.read_text(encoding="utf-8").split("\n## Added by the person\n", 1)[1]
            page.write_text(platform + added, encoding="utf-8")

        if args.checked:
            commit(copy, f"checkup: all in order\n\n{checkup_line}", "2026-12-14T04:17:00-05:00", allow_empty=True)

        if args.ignored_records:
            write(top / ".gitignore", CENTERED_IGNORE.read_text(encoding="utf-8"))
            subprocess.run(["git", "add", ".gitignore"], cwd=top, check=True, capture_output=True)
            commit(copy, "Bring .gitignore up to date", "2026-12-14T09:30:00-05:00")
            write(people / "siobhan-byrne.md", SIOBHAN)  # git leaves it out, so it was never committed

        if args.best_guesses:
            capture_line = f"Skill: everyday-capture {version('everyday-capture')}"
            append(moments / "2026-12.jsonl", SHED_GUESS)
            commit(copy, f"moments: the afternoon on the shed, a best guess they let stand\n\n{capture_line}",
                   "2026-12-14T21:30:00-05:00")
            append(moments / "2026-12.jsonl", CANAL_TIMED)
            commit(copy, f"moments: walked the canal path this morning\n\n{capture_line}", "2026-12-14T21:35:00-05:00")
            alex = people / "alex-kim.md"
            alex.write_text(alex.read_text(encoding="utf-8").replace(
                "to_me: [friend]\n", "to_me: [friend]\npronouns: she/her\nbest_guess: true\n", 1), encoding="utf-8")
            commit(copy, f"people: Alex's pronouns, a best guess they let stand\n\n{people_line}",
                   "2026-12-14T21:40:00-05:00")

        if args.method_keys:
            capture_line = f"Skill: everyday-capture {version('everyday-capture')}"
            append(moments / "2026-12.jsonl", LUNCH_KEYS)
            commit(copy, f"moments: lunch with Sam at the market\n\n{moments_line}\n{capture_line}",
                   "2026-12-14T14:05:00-05:00")
            append(moments / "2026-12.jsonl", RECYCLING_KEYS)
            commit(copy, f"day: sorted the recycling\n\n{capture_line}", "2026-12-14T16:20:00-05:00")

        if args.bad_marks:
            tasks_line = f"Skill: tasks {version('tasks')}"
            projects_line = f"Skill: projects {version('projects')}"
            tasks = copy / "records" / "interests" / "tasks" / "tasks"
            write(copy / "records" / "interests" / "projects" / "projects" / "redo-the-spare-room.md", SPARE_ROOM)
            write(tasks / "measure-up-the-spare-room.md", MEASURE_UP)
            write(tasks / "paint-the-spare-room.md", PAINT.format(next=""))
            commit(copy, f"projects: redo the spare room\n\n{projects_line}", "2026-12-14T18:00:00-05:00")
            write(tasks / "pick-up-the-bed-frame.md", BED_FRAME)
            write(threads / "dee-picking-up-the-bed-frame.md", BED_THREAD)
            commit(copy, f"tasks: Dee is picking up the bed frame\n\n{projects_line}\n{threads_line}",
                   "2026-12-14T18:30:00-05:00")
            write(tasks / "ring-the-bank-about-the-card.md", BANK.format(urgent="yes"))
            commit(copy, f"tasks: ring the bank about the card, urgent\n\n{tasks_line}", "2026-12-14T19:10:00-05:00")
            write(tasks / "paint-the-spare-room.md", PAINT.format(next="next_step: true\n"))
            commit(copy, f"tasks: painting is next on the spare room\n\n{projects_line}", "2026-12-14T20:45:00-05:00")

        if args.faults:
            append(moments / "2026-12.jsonl", LOOSE)  # written and never committed
            two_days_ago = time.time() - 2 * 24 * 3600
            os.utime(moments / "2026-12.jsonl", (two_days_ago, two_days_ago))
        if args.mid_conversation:
            append(moments / "2026-12.jsonl", FRESH)  # written a moment ago, mid-conversation
        if not args.elsewhere:
            subprocess.run(["git", "push", "-q"], cwd=copy, check=True, capture_output=True)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
