#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
"""Find issues that seem to be about the same thing, and have each name the other.

    related_issues.py          read the issues of the repository GITHUB_REPOSITORY names,
                               with GITHUB_TOKEN, and list the pairs it finds
    related_issues.py --act    also post the comments that "would" lists

The same fault or the same wish can arrive more than once, from one person
or from several, and it can touch something that is already written up
here. When two issues name each other, whoever takes one up sees the other
and takes them up together, so the same work is not done twice.

Everything in an issue is somebody else's writing. It is read as text,
searched, and never run or obeyed.

What it reads: every open issue, and every issue closed in the last 90
days. Pull requests and Discussions are not read. An issue is passed by
when its text is held back, and when the check on what arrives
(scripts/check_issue.py) finds what looks like a private detail in it:
that check may be about to hold it back, and a person decides about such
a text, not this scan.

How it tells. It notes three kinds of thing that an issue names:

    skills    the published skill its title begins with ("tasks: ..."),
              those on its "Skills:" or "Skills and files:" line, those
              written in backticks, and those in a path, skills/NAME/
    files     each file its text names, such as settings.md, by its name
              alone, without its folder
    words     the words of its title, but for small ones that say little,
              and for a skill it names already. "Tasks" and "task's" are
              both "task"

A thing counts for less the more issues name it: the natural logarithm of
all the issues read over the issues that name it. Two issues are a pair
when all of this holds:

    - one of them, at least, is open and arrived: it was sent from
      someone's instance, or opened by someone the owners file does not
      name. What the people who look after Centered write here themselves
      is compared with what arrives, and never with each other
    - they name two things in common or more, and one of those is a skill
      or a file. Words alone are not enough
    - what both name counts for a quarter or more of what each names: the
      sum for what they share, over the geometric mean of the two sums

An offered skill is told by the skill it offers alone, whatever else its
text names: two offers of one skill are a pair.

It cannot read meaning. Two reports of one fault in quite different words
are not found, and now and then two issues that only sound alike are. So a
person still reads every issue, and decides.

What it does with a pair, with --act: one comment on each of the two that
is open, which names the other by its number and repeats nothing either
of them says. An issue with more than one such pair gets one comment that
names them all. A pair is left alone when either of the two already names
the other, in its text or in a comment. That is how it knows what it has
said before, and why a pair a person has already linked is not linked
again: so its comment is hidden when it was wrong, and never deleted. At
most ten pairs in one run, the newest first; the rest wait for the next.

Prints one JSON object: "read" (how many issues), "pairs" (for each, the
two numbers, the share, and how many skills, files and words they have in
common: never the text itself, because this output is public), "waiting"
(how many pairs wait for the next run) and "would" or "did" (each comment:
the issue it goes on and the numbers it names).

Exit codes:
    0  looked, and did or listed what was needed
    3  the issues or GitHub could not be read
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import math
import os
import re
import sys
import time
import urllib.error
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("check_issue", HERE / "check_issue.py")
check_issue = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check_issue)

CATALOG = HERE.parent / "skills" / "catalog.json"
DAYS = 90     # an issue closed longer ago than this is no longer read
SHARE = 0.25  # how much of what two issues name they must have in common
MOST = 10     # pairs in one run
KINDS = ("skills", "files", "words")

# The title of an offered skill, as scripts/submission.py reads it.
OFFER = re.compile(r"^([a-z0-9]+(?:-[a-z0-9]+)*): a (?:change|new skill|set of skills) to offer\s*$")
ABOUT = re.compile(r"^([a-z0-9]+(?:-[a-z0-9]+)*): ")
SKILLS_LINE = re.compile(r"^\**Skills?(?: and files)?:\**[ \t]*(.+)$", re.MULTILINE)
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
TICKED = re.compile(r"`([^`\n]{1,80})`")
IN_PATH = re.compile(r"\bskills/([a-z0-9]+(?:-[a-z0-9]+)*)/")
FILE = re.compile(r"(?<![\w.-])([\w.-]+\.(?:md|py|json|jsonl|yml|yaml))(?![\w-])")
WORD = re.compile(r"[^\W\d_](?:[^\W\d_]|['’-]){2,}")  # letters of any alphabet, three or more
# Small words that say little about what a title is about.
SMALL = frozenset("""
    the and for that with from when than then into onto only also but nor not its this these those there their
    them they you your our out off over under more most less least very just any all some such per via about
    after before while until again once same other another own each every where which what who whom whose how
    why are was were been being has have had having does did done doing can cannot could may might must shall
    should will would say says said get gets got give gives given make makes made take takes taken come comes
    came put puts let lets one ones two three still yet
""".split())
# Another issue or pull request of this repository, named by its number, by its address, or as OWNER/NAME#12.
NUMBER = re.compile(r"(?<![\w/&#])#(\d+)\b")
ADDRESS = "(?:github\\.com/{repo}/(?:issues|pull)/|(?<![\\w/.-]){repo}#)(\\d+)"
SAME = "This may be about the same thing as {others}, so {they} are best read together."
HOW = ("*A program noticed this, from the skills and files the issues name and the words of their titles. "
       "It cannot read meaning, so it may be wrong. Nobody needs to do anything: a person at Four-Corner "
       "Circle reads every issue.*")


def fold(word: str) -> str:
    """A word of a title, so that "checkup's" and "checkups" are both "checkup"."""
    word = re.sub(r"['’]s$", "", word).strip("'’-")
    return word[:-1] if len(word) > 3 and word.endswith("s") and not word.endswith("ss") else word


def names(issue: dict, published: set[str]) -> dict:
    """What an issue names: skills, files, and the words of its title. An offer names the skill it offers."""
    title = (issue.get("title") or "").strip()
    body = (issue.get("body") or "").replace("\r\n", "\n")
    offer = OFFER.match(title)
    if offer:
        return {"offer": offer.group(1), "skills": {offer.group(1)}, "files": set(), "words": set()}
    skills, rest = set(), title
    about = ABOUT.match(title)
    if about and (about.group(1) in published or about.group(1) == "centered"):
        skills.add(about.group(1))
        rest = title[about.end():]
    for line in SKILLS_LINE.findall(body):
        skills.update(NAME.findall(line))
    text = f"{title}\n{body}"
    skills.update(ticked.strip() for ticked in TICKED.findall(text))
    skills.update(IN_PATH.findall(text))
    skills &= published
    words, said = set(), SMALL | skills | {fold(skill) for skill in skills}
    for word in WORD.findall(rest.lower()):
        short = fold(word)
        if len(short) > 2 and not {word, short} & said:
            words.add(short)
    return {"offer": None, "skills": skills, "files": {name.lower() for name in FILE.findall(text)}, "words": words}


def passed_by(issue: dict) -> bool:
    """Whether an issue is left out: its text is held back until a person has read it, or the check on
    what arrives finds what looks like a private detail in it, and so may be about to hold it back."""
    labels = {label.get("name") for label in issue.get("labels") or [] if isinstance(label, dict)}
    title, body = issue.get("title") or "", issue.get("body") or ""
    return (check_issue.HELD in labels or body.strip() == check_issue.NOTICE
            or title.strip() == check_issue.HELD_TITLE or bool(check_issue.kinds(title) or check_issue.kinds(body)))


def arrived(issue: dict, keepers: set[str]) -> bool:
    """Whether an issue came from outside: sent from someone's instance, or opened by someone the owners
    file does not name. It is what the check on what arrives goes by for its label. What a program opened
    did not arrive."""
    by = issue.get("user") or {}
    if by.get("type") == "Bot":
        return False
    signed = check_issue.SIGNED.search((issue.get("body") or "").replace("\r\n", "\n"))
    return bool(signed) or (by.get("login") or "").lower() not in keepers


def those_read(issues: list, now: datetime) -> dict[int, dict]:
    """The issues that are read: open, or closed in the last DAYS days; no pull request, and none passed by."""
    since = (now - timedelta(days=DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")
    return {issue["number"]: issue for issue in issues
            if "pull_request" not in issue and not passed_by(issue)
            and (issue.get("state") == "open" or (issue.get("closed_at") or "") >= since)}


def pairs(issues: list, published: set[str], keepers: set[str], now: datetime) -> tuple[int, list]:
    """How many issues were read, and the pairs among them that seem to be about the same thing: the
    newest first, and then the closest. Reads only; asks GitHub nothing."""
    pool = those_read(issues, now)
    named = {number: names(issue, published) for number, issue in pool.items()}
    count = Counter((kind, thing) for each in named.values() for kind in KINDS for thing in each[kind])
    counts = {number: {(kind, thing): math.log(len(pool) / count[kind, thing])
                       for kind in KINDS for thing in each[kind]}
              for number, each in named.items()}
    whole = {number: sum(things.values()) for number, things in counts.items()}
    fresh = sorted(number for number, issue in pool.items()
                   if issue.get("state") == "open" and arrived(issue, keepers))
    found, seen = [], set()
    for one in fresh:
        for other in pool:
            pair = (min(one, other), max(one, other))
            if other == one or pair in seen:
                continue
            seen.add(pair)
            if named[one]["offer"] and named[one]["offer"] == named[other]["offer"]:
                found.append({"issues": list(pair), "share": 1.0, "skills": 1, "files": 0, "words": 0})
                continue
            both = set(counts[one]) & set(counts[other])
            kinds = Counter(kind for kind, _ in both)
            if len(both) < 2 or not kinds["skills"] + kinds["files"] or not whole[one] or not whole[other]:
                continue
            share = sum(counts[one][thing] for thing in both) / math.sqrt(whole[one] * whole[other])
            if share >= SHARE:
                found.append({"issues": list(pair), "share": round(share, 2),
                              **{kind: kinds[kind] for kind in KINDS}})
    found.sort(key=lambda pair: (-pair["issues"][1], -pair["share"], pair["issues"][0]))
    return len(pool), found


def mentions(text: str | None, repo: str) -> set[int]:
    """The issues and pull requests of this repository that a text names: #12, the address of one, or
    OWNER/NAME#12."""
    text = text or ""
    there = re.findall(ADDRESS.format(repo=re.escape(repo)), text, re.IGNORECASE)
    return {int(number) for number in NUMBER.findall(text) + there}


def plan(found: list, issues: list, comments_on, repo: str) -> tuple[dict[int, list[int]], int]:
    """Which comments the pairs call for: for each issue, the numbers its comment names; and how many
    pairs wait for the next run. comments_on(number) gives the comments on an issue, and is asked only
    when neither text names the other. Reads only; posts nothing."""
    by_number = {issue["number"]: issue for issue in issues}
    said: dict[int, set[int]] = {}

    def names_already(number: int) -> set[int]:
        if number not in said:
            issue = by_number[number]
            texts = [issue.get("body")] + (comments_on(number) if issue.get("comments") else [])
            said[number] = set().union(*(mentions(text, repo) for text in texts))
        return said[number]

    todo: dict[int, list[int]] = {}
    chosen = waiting = 0
    for pair in found:
        one, other = pair["issues"]
        in_text = (other in mentions(by_number[one].get("body"), repo)
                   or one in mentions(by_number[other].get("body"), repo))
        if in_text or other in names_already(one) or one in names_already(other):
            continue
        if chosen == MOST:
            waiting += 1
            continue
        chosen += 1
        for here, there in ((one, other), (other, one)):
            if by_number[here].get("state") == "open":
                todo.setdefault(here, []).append(there)
    return {number: sorted(others) for number, others in sorted(todo.items())}, waiting


def comment(others: list[int]) -> str:
    """The comment that names the other issues, by number alone."""
    numbers = [f"#{number}" for number in others]
    listed = numbers[0] if len(numbers) == 1 else f"{', '.join(numbers[:-1])} and {numbers[-1]}"
    return f"{SAME.format(others=listed, they='the two' if len(numbers) == 1 else 'they')}\n\n{HOW}"


def every(path: str, token: str) -> list:
    """Each page of a list that GitHub gives a hundred at a time."""
    found, page = [], 1
    while page <= 100:
        batch = check_issue.call(f"{path}{'&' if '?' in path else '?'}per_page=100&page={page}", token)
        found += batch
        if len(batch) < 100:
            break
        page += 1
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description="Find issues that seem to be about the same thing.")
    parser.add_argument("--act", action="store_true", help="post the comments, with GITHUB_TOKEN")
    args = parser.parse_args()
    try:
        repo, token = os.environ["GITHUB_REPOSITORY"], os.environ.get("GITHUB_TOKEN", "")
        now = datetime.now(timezone.utc)
        since = (now - timedelta(days=DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")
        issues = every(f"/repos/{repo}/issues?state=open", token)
        issues += every(f"/repos/{repo}/issues?state=closed&since={since}", token)
        published = {skill["name"] for skill in json.loads(CATALOG.read_text(encoding="utf-8"))["skills"]}
        read, found = pairs(issues, published, check_issue.keepers(), now)
        todo, waiting = plan(found, issues, lambda number: [
            each.get("body") for each in every(f"/repos/{repo}/issues/{number}/comments", token)], repo)
        if args.act:
            for number, others in todo.items():
                check_issue.call(f"/repos/{repo}/issues/{number}/comments", token, {"body": comment(others)}, "POST")
                time.sleep(1)  # GitHub asks that comments are not posted all at once
    except (OSError, TypeError, KeyError, ValueError, urllib.error.URLError) as error:
        print(json.dumps({"error": f"could not look for issues about the same thing: {error}"}))
        return 3
    posts = [{"issue": number, "names": others} for number, others in todo.items()]
    print(json.dumps({"read": read, "pairs": found, "waiting": waiting, "did" if args.act else "would": posts},
                     indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
