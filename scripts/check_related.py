#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
"""Try the scan for issues about the same thing, scripts/related_issues.py, on made-up issues.

That scan comments on other people's issues, in public, by itself. So it
is tried here on every change, on issues made up for the purpose. Nothing
is posted anywhere, and GitHub is asked nothing.

What is tried:

- what an issue names is read from it: the skill its title begins with,
  the skills on its "Skills:" line, in backticks and in a path, each file
  by its name alone, and the words of its title without the small ones;
  an offered skill names the skill it offers and nothing else;
- one fault reported twice in other words is a pair, and two faults in
  one skill are not;
- two offers of one skill are a pair, and an offer and a fault are not;
- what arrives is compared with what the people the owners file names
  wrote here, and their own issues are never compared with each other,
  however alike;
- an issue that arrived and is closed is not compared with theirs; an
  issue closed lately is read, and one closed long ago is not;
- an issue whose text is held back, one in which the check on what
  arrives finds what looks private, and a pull request are passed by;
  what a program opened is not taken for something that arrived; and
  words alone make no pair;
- each open issue of a pair gets one comment and a closed one gets none;
  an issue with two pairs gets one comment that names both; a pair is
  left alone when either already names the other, in its text or in a
  comment; and no more than the most for one run are taken, the newest
  first;
- the comment is the set sentences and the numbers, and nothing from an
  issue; another issue is told by "#12", by its address here or as
  OWNER/NAME#12, and not by a colour or a character written with "#".

    check_related.py            try them
    check_related.py --github   also print GitHub's error lines

Prints one JSON object with a "found" list: what was tried, what the scan
made of it, and what it should have made of it. The people are made up,
and so are the skills' faults, and the one phone number is from a range
kept for examples, which belongs to nobody. For the trial the scan is
given an owners file and a list of skills of its own, so it matters
neither who looks after Centered nor which skills are published.

Exit codes:
    0  everything was read as it should be
    1  something was not; "found" lists which
    3  the scan could not be loaded
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent

# The made-up people: one whom the made-up owners file names, and two whom it does not.
KEEPER, SOMEONE, ANOTHER = "rowan-hale", "sam-rivera", "maya-okafor"
PUBLISHED = {"tasks", "people", "outbox", "timeline", "plain-text-records"}
REPO = "made-up/place"
NOW = datetime(2026, 12, 15, 12, 0, tzinfo=timezone.utc)
SIGNED = "\n\nNothing from my records is in this."


def issue(number: int, title: str, body: str = "", by: str = SOMEONE, signed: bool = False, closed: str | None = None,
          comments: int = 0, labels: tuple = (), kind: str = "User", pull: bool = False) -> dict:
    """A made-up issue, as GitHub lists one. "closed" is the day it was closed."""
    made = {"number": number, "title": title, "body": body + (SIGNED if signed else ""),
            "state": "closed" if closed else "open", "closed_at": f"{closed}T09:00:00Z" if closed else None,
            "comments": comments, "labels": [{"name": name} for name in labels], "user": {"login": by, "type": kind}}
    if pull:
        made["pull_request"] = {}
    return made


def made_up(notice: str, held: str) -> list:
    """The made-up issues. Eight that the people who look after the place wrote about one skill come
    first, as in a real place most issues are theirs and many name the same skill and its script."""
    said = ("a list longer than a page is cut short", "the count at the top leaves out what is paused",
            "a project shows under two headings", "a waiting item loses its reason when it is edited",
            "the summary for a week starts on the wrong weekday", "a note longer than a line is folded badly",
            "an item moved to another project keeps its old heading", "the word for a state changes with the app")
    ours = [issue(100 + n, f"In tasks, {what}", "It is in `tasks`, in `scripts/tasks.py`.", by=KEEPER)
            for n, what in enumerate(said)]
    sorting = "**Skills:** tasks 0.4.0\n\n## What happens\n\nSee `references/sorting.md` and `scripts/tasks.py`."
    renamed = "**Skills:** plain-text-records 2.0.3\n\nIt is in `scripts/sync_instance.py` and `references/keeping-in-step.md`."
    return ours + [
        # One fault, reported twice in other words: from the instance of one of the people who look after
        # the place, and by hand from someone else.
        issue(1, "tasks: a task with no day sorts above the ones due today", sorting, by=KEEPER, signed=True),
        issue(2, "tasks: undated tasks come first in today's list",
              "The list for today begins with them. `references/sorting.md` puts them last."),
        # Another fault in the same skill.
        issue(3, "tasks: a repeating task is skipped after a holiday",
              "**Skills:** tasks 0.4.0\n\nSee `scripts/tasks.py`.", signed=True),
        # Two offers of one skill, and a fault in it.
        issue(5, "timeline: a change to offer", "Offer: `sha256:" + "ab12" * 16 + "`\n\n`SKILL.md`", signed=True),
        issue(6, "timeline: a change to offer", "Offer: `sha256:" + "cd34" * 16 + "`", by=ANOTHER, signed=True, comments=1),
        issue(7, "timeline: a day with two entries shows only the first", "**Skills:** timeline 0.3.0", signed=True),
        # Two issues that the people who look after the place wrote here, as alike as can be, and one
        # from outside about the same thing.
        issue(8, "The page on people says nothing about nicknames",
              "`people` keeps them, and `references/nicknames.md` does not say how.", by=KEEPER),
        issue(9, "The page on people says nothing about nicknames",
              "`people` keeps them, and `references/nicknames.md` does not say how.", by=KEEPER),
        issue(10, "people: a nickname is not found when it is written in capitals",
              "**Skills:** people 1.6.1\n\n`references/nicknames.md` says nothing about capitals."),
        # One that arrived and is closed, and one of theirs about the same thing.
        issue(11, "outbox: a draft is sent twice when the line is slow",
              "**Skills:** outbox 0.6.2\n\nSee `scripts/outbox.py`.", signed=True, closed="2026-12-10"),
        issue(12, "A draft can be sent twice from the outbox", "In `outbox`, in `scripts/outbox.py`.", by=KEEPER),
        # One of theirs closed lately, one closed long ago, and one that arrives about the same thing.
        issue(13, "plain-text-records: a record renamed in two places is kept twice", renamed, by=KEEPER,
              closed="2026-12-05"),
        issue(14, "plain-text-records: renaming a record in two places keeps it twice", renamed, signed=True),
        issue(15, "plain-text-records: a record renamed in two places is kept twice", renamed, by=KEEPER,
              closed="2026-08-01"),
        # What is passed by: a text that is held back, one the check on what arrives would hold back,
        # and a pull request.
        issue(16, held, notice, labels=("may hold private details",)),
        issue(20, "plain-text-records: renaming a record in two places keeps it twice",
              renamed + "\n\nCall 020 7946 0958 after six.", signed=True),
        issue(17, "plain-text-records: renaming a record in two places keeps it twice", renamed, pull=True),
        # What a program opened did not arrive: it is not compared with one of theirs about the same thing.
        issue(19, "A draft can be sent twice from the outbox", "In `outbox`, in `scripts/outbox.py`.",
              by="a-program[bot]", kind="Bot"),
        # Words alone: no skill and no file in common with the second report above.
        issue(18, "Today's list is slow to open and undated things come first"),
    ]


# What names() should make of an issue: (what is tried, the title, the text, skills, files, words).
NAMES = (
    ("the skill a title begins with, and its words",
     "tasks: a task with no day sorts above the ones due today", "",
     {"tasks"}, set(), {"day", "sort", "above", "due", "today"}),
    ("the skills on the line that names them, with their versions",
     "The list is wrong", "**Skills:** tasks 0.4.0, people 1.6.1, and a skill of the person's own",
     {"tasks", "people"}, set(), {"list", "wrong"}),
    ("the line that names skills and files together",
     "The list is wrong", "**Skills and files:** outbox 0.6.2, `references/sending.md`",
     {"outbox"}, {"sending.md"}, {"list", "wrong"}),
    ("a title in letters beyond a to z",
     "tasks: le café n’est pas trié", "", {"tasks"}, set(), {"café", "n’est", "pas", "trié"}),
    ("a skill in backticks and one in a path, and each file by its name alone",
     "Two pages disagree",
     "`outbox` says one thing in `skills/outbox/SKILL.md`, and skills/timeline/references/days.md another. "
     "See https://github.com/made-up/place/blob/main/docs/issues.md#labels too.",
     {"outbox", "timeline"}, {"skill.md", "days.md", "issues.md"}, {"page", "disagree"}),
    ("a word that is also a skill's name, written without backticks, is a word",
     "Two people share a nickname", "", set(), set(), {"people", "share", "nickname"}),
    ("a skill it names is not counted again as a word of its title, whether one or many",
     "The page on people's nicknames, and a task's day", "`people` keeps them, and `tasks`.",
     {"people", "tasks"}, set(), {"page", "nickname", "day"}),
    ("a title that begins with the word for no one skill",
     "centered: the first page is long", "", set(), set(), {"first", "page", "long"}),
    ("a title that begins with a word that is no skill",
     "setup: the first page is long", "", set(), set(), {"setup", "first", "page", "long"}),
    ("a name in backticks that is no published skill", "A question", "`tasks-user` and `settings` are not skills.",
     set(), set(), {"question"}),
)

# Which issues a text names: (what is tried, the text, the numbers).
MENTIONS = (
    ("a number after a hash", "The same as #12, and see #7.", {12, 7}),
    ("the address of an issue and of a pull request here",
     "See https://github.com/made-up/place/issues/12 and https://github.com/Made-Up/Place/pull/9.", {12, 9}),
    ("the address of an issue somewhere else", "See https://github.com/another/place/issues/12.", set()),
    ("this repository's own name before the number, and another's",
     "As in made-up/place#12, and not another/place#7 or else/made-up/place#8.", {12}),
    ("a colour, a character written with a hash, and a number in a word", "#0E8A16, &#35;12, &#12; and item#12", set()),
    ("a heading and a plain number", "# 12 things\n\nIssue 12 and 12 more.", set()),
    ("no text at all", None, set()),
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Try the scan for issues about the same thing on made-up issues.")
    parser.add_argument("--scan", type=Path, default=HERE / "related_issues.py", help="the scan to try")
    parser.add_argument("--github", action="store_true")
    args = parser.parse_args()
    try:
        spec = importlib.util.spec_from_file_location("related_issues", args.scan)
        scan = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(scan)
    except (OSError, AttributeError, ImportError, SyntaxError) as err:
        print(json.dumps({"error": f"the scan could not be loaded: {err}"}))
        return 3

    found, tried = [], 0

    def expect(what: str, made, should) -> None:
        nonlocal tried
        tried += 1
        if made != should:
            found.append({"tried": what, "made": made, "should": should})

    for what, title, body, skills, files, words in NAMES:
        made = scan.names({"title": title, "body": body}, PUBLISHED)
        expect(what, {kind: sorted(made[kind]) for kind in scan.KINDS},
               {"skills": sorted(skills), "files": sorted(files), "words": sorted(words)})
    offer = scan.names({"title": "timeline: a new skill to offer", "body": "`tasks`, `SKILL.md`"}, PUBLISHED)
    expect("an offered skill names the skill it offers, and nothing else",
           [offer["offer"], sorted(offer["skills"]), sorted(offer["files"]), sorted(offer["words"])],
           ["timeline", ["timeline"], [], []])
    for what, text, numbers in MENTIONS:
        expect(what, sorted(scan.mentions(text, REPO)), sorted(numbers))

    issues = made_up(scan.check_issue.NOTICE, scan.check_issue.HELD_TITLE)
    read, pairs = scan.pairs(issues, PUBLISHED, {KEEPER}, NOW)
    # Left out: the one closed long ago, the one held back, the one that would be, and the pull request.
    expect("how many of the made-up issues are read", read, len(issues) - 4)
    expect("which made-up issues are a pair, the newest first",
           [pair["issues"] for pair in pairs], [[13, 14], [8, 10], [9, 10], [5, 6], [1, 2]])
    expect("what is said of a pair is numbers alone",
           sorted({type(value).__name__ for pair in pairs for key, value in pair.items() if key != "issues"}),
           ["float", "int"])

    def comments(said: dict):
        return lambda number: said.get(number, [])

    todo, waiting = scan.plan(pairs, issues, comments({}), REPO)
    expect("each open issue of a pair gets a comment, a closed one none, and two pairs make one comment",
           [todo, waiting], [{1: [2], 2: [1], 5: [6], 6: [5], 8: [10], 9: [10], 10: [8, 9], 14: [13]}, 0])
    named = [dict(each, body=each["body"] + "\n\nThe same as #1.") if each["number"] == 2 else each for each in issues]
    todo, waiting = scan.plan(pairs, named, comments({}), REPO)
    expect("a pair is left alone when the text of one names the other", [1 in todo, 2 in todo, waiting], [False, False, 0])
    todo, waiting = scan.plan(pairs, issues, comments({6: [scan.comment([5])]}), REPO)
    expect("a pair is left alone when a comment on one names the other, as the scan's own does",
           [5 in todo, 6 in todo, waiting], [False, False, 0])
    todo, waiting = scan.plan(pairs, issues, comments({5: [scan.comment([6])]}), REPO)
    expect("comments are asked for only where GitHub says an issue has some", [todo.get(5), todo.get(6)], [[6], [5]])
    most, scan.MOST = scan.MOST, 2
    todo, waiting = scan.plan(pairs, issues, comments({}), REPO)
    scan.MOST = most
    expect("no more pairs than the most for one run are taken, the newest first, and the rest wait",
           [todo, waiting], [{8: [10], 10: [8], 14: [13]}, 3])

    expect("the comment that names one issue", scan.comment([12]),
           "This may be about the same thing as #12, so the two are best read together.\n\n" + scan.HOW)
    expect("the comment that names three", scan.comment([7, 12, 30]),
           "This may be about the same thing as #7, #12 and #30, so they are best read together.\n\n" + scan.HOW)
    words = {word for each in issues for word in scan.WORD.findall(f"{each['title']} {each['body']}".lower())
             if len(word) > 5}
    said = scan.comment([13]).lower()
    expect("the comment repeats nothing that only an issue says",
           sorted(word for word in words if word in said and word not in (scan.SAME + scan.HOW).lower()), [])

    print(json.dumps({"tried": tried, "found": found}, indent=2, ensure_ascii=False))
    if args.github:
        for item in found:
            print(f"::error file=scripts/related_issues.py::The scan for issues about the same thing read "
                  f"this wrongly: {item['tried']}.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
