#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
"""Try the check on what arrives, scripts/check_issue.py, on made-up texts.

That check reads every issue, comment and pull request description as it
arrives here, and holds back a text that looks like it has a private
detail in it. It guards what people send, so it is tried here on every
change, on texts and events made up for the purpose. Nothing is sent
anywhere, and GitHub is asked nothing.

What is tried:

- each kind of private detail is found and counted: an email address, a
  long number and a street address;
- what only looks like one is passed: Four-Corner Circle's own address, a
  date, and the id of an offered skill;
- the SSH address of a git remote is not taken for an email address, as
  a host gives it for a clone or written after ssh://; while a mailbox
  called git with no path after it, a longer name that ends in git, and
  a real address beside a remote, in its path, or where its host should
  be, are all still found. So is a remote with no path after its host,
  and one begun with a capital letter: the check holds back when unsure;
- a new issue or a comment with a private detail in it is held back, and
  one with only the SSH address of a git remote is not.

    check_arriving.py            try them
    check_arriving.py --github   also print GitHub's error lines

Prints one JSON object with a "found" list: what was tried, what the check
made of it, and what it should have made of it. The made-up addresses are
at example.org, a name kept for examples, which belongs to nobody.

Exit codes:
    0  every text and event was read as it should be
    1  one was not; "found" lists which
    3  the check could not be loaded
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

# What kinds() should make of a text: (what is tried, the text, the kinds and how many of each).
TEXTS = (
    # Each kind is found, and counted.
    ("an email address", "Write to sam.rivera@example.org about it.", {"email": 1}),
    ("two email addresses", "From sam.rivera@example.org to maya.okafor@example.org.", {"email": 2}),
    ("a long number", "Call 020 7946 0958 after six.", {"number": 1}),
    ("a street address", "It was sent to 12 Harbour Lane by mistake.", {"address": 1}),
    ("one of each", "sam.rivera@example.org, 020 7946 0958, 12 Harbour Lane.", {"email": 1, "number": 1, "address": 1}),
    # What only looks like one is passed.
    ("ordinary words", "In summer the list sorts wrong.", {}),
    ("no text at all", None, {}),
    ("Four-Corner Circle's own address", "Ask at hello@fourcornercircle.com.", {}),
    ("a date", "On 2026-12-15 it stopped.", {}),
    ("the id of an offered skill", "The offer is sha256:" + "ab12" * 16 + ".", {}),
    # The SSH address of a git remote is not an email address.
    ("an SSH address, as a host gives it for a clone", "git@github.com:four-corner-circle/centered.git", {}),
    ("an SSH address in a command", "Then `git clone git@github.com:four-corner-circle/centered.git` fails.", {}),
    ("an SSH address written as a link", "ssh://git@github.com/four-corner-circle/centered.git", {}),
    ("an SSH address with a port", "ssh://git@example.org:2222/notes/first.git", {}),
    ("an SSH address in a list of remotes", "origin\tgit@gitlab.com:group/project.git (fetch)", {}),
    ("an SSH address with a path from a home folder", "git@git.example.org:~notes/first", {}),
    ("two SSH addresses", "From git@example.org:a/b.git to git@example.net:a/b.git.", {}),
    # What only begins like one is still found.
    ("a mailbox called git, with no path after it", "Write to git@example.org and ask.", {"email": 1}),
    ("a mailbox called git before a colon and a space", "Write to git@example.org: they answer.", {"email": 1}),
    ("a mailbox called git at the end of a sentence", "Write to git@example.org.", {"email": 1}),
    ("a longer name that ends in git", "sam.git@example.org:notes/first.md", {"email": 1}),
    ("a word that ends in git", "legit@example.org:notes/first.md", {"email": 1}),
    ("an address beside an SSH address", "git@github.com:notes/first.git, from sam.rivera@example.org", {"email": 1}),
    ("an address in the path of an SSH address", "git@example.org:sam.rivera@example.net/first.git", {"email": 1}),
    ("an address in the path, after ssh://", "ssh://git@example.org/sam.rivera@example.net/first.git", {"email": 1}),
    ("an address where the host should be, after ssh://", "It is ssh://git@sam.rivera@example.org here.", {"email": 1}),
    ("an address where the host should be, before a path", "git@sam.rivera@example.org:notes/first.git", {"email": 1}),
    ("ssh:// and git with no path after the host", "It is ssh://git@example.org and it fails.", {"email": 1}),
    ("an SSH address begun with a capital letter", "Git@github.com:four-corner-circle/centered.git fails.", {"email": 1}),
)


def arrives(body: str, comment: bool = False) -> dict:
    """A made-up event: an issue, or a comment on one, from someone who does not look after Centered."""
    who = {"login": "sam-rivera", "type": "User"}
    issue = {"number": 7, "title": "The list sorts wrong", "body": "It sorts wrong." if comment else body,
             "labels": [], "user": who}
    if comment:
        return {"action": "created", "issue": issue, "comment": {"id": 70, "body": body, "user": who}, "sender": who}
    return {"action": "opened", "issue": issue, "sender": who}


# What plan() should make of an event: (what is tried, the event, whether its text is held back and how).
EVENTS = (
    ("a new issue with an email address in it", arrives("Write to sam.rivera@example.org about it."), "text"),
    ("a new issue with nothing private in it", arrives("In summer the list sorts wrong."), None),
    ("a new issue with the SSH address of a git remote in it",
     arrives("Cloning git@github.com:four-corner-circle/centered.git fails."), None),
    ("a comment with a long number in it", arrives("Call 020 7946 0958 after six.", comment=True), "comment"),
    ("a comment with the SSH address of a git remote in it",
     arrives("It is ssh://git@github.com/four-corner-circle/centered.git here.", comment=True), None),
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Try the check on what arrives on made-up texts and events.")
    parser.add_argument("--check", type=Path, default=HERE / "check_issue.py", help="the check to try")
    parser.add_argument("--github", action="store_true")
    args = parser.parse_args()
    try:
        spec = importlib.util.spec_from_file_location("check_issue", args.check)
        check_issue = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(check_issue)
    except (OSError, AttributeError, ImportError, SyntaxError) as err:
        print(json.dumps({"error": f"the check could not be loaded: {err}"}))
        return 3

    found = []
    for tried, text, should in TEXTS:
        made = check_issue.kinds(text)
        if made != should:
            found.append({"tried": tried, "made": made, "should": should})
    for tried, event, should in EVENTS:
        made = check_issue.plan(event)
        held = should is not None
        if made.get("hold") != should or (check_issue.HELD in made.get("labels", [])) != held or bool(made.get("kinds")) != held:
            found.append({"tried": tried, "made": {"held_back": made.get("hold"), "labels": made.get("labels")},
                          "should": {"held_back": should}})

    print(json.dumps({"tried": len(TEXTS) + len(EVENTS), "found": found}, indent=2, ensure_ascii=False))
    if args.github:
        for item in found:
            print(f"::error file=scripts/check_issue.py::The check on what arrives read {item['tried']} wrongly.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
