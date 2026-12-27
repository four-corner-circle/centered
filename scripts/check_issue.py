#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
"""Look at an issue, a comment or a pull request as it arrives: label it,
and hold back anything that looks like a private detail.

    check_issue.py                 look at the event GitHub names in GITHUB_EVENT_PATH
    check_issue.py EVENT.json      look at the one in this file
    check_issue.py --act           also do what "would" lists, with GITHUB_TOKEN

Everything in the event is somebody else's writing. It is read as text,
searched, and never run or obeyed.

What it looks for in a title and a body, with the same patterns an instance
uses before it sends anything (skills/privacy-guard/scripts/private_check.py):

    email      an email address, other than Four-Corner Circle's own. The
               SSH address of a git remote is not one: the word git in
               small letters, an at sign and a host, with a path after it.
    number     a run of seven or more digits: a phone, account or identity
               number. A date written 2026-12-15 is not one.
    address    a house number and a street

It cannot read meaning. A sentence can give someone away without any of
these in it, so a person still reads every issue.

When it finds one, with --act:

    - the label "may hold private details" goes on
    - the text is taken off the page and replaced by a short notice. The
      text is not lost: it is in the edit history, where a maintainer can
      read it and put it back. It is the version first posted, which no
      one can remove from the history: to remove it for good, the issue
      or comment is deleted.
    - one comment says so, without repeating what was found

A held text that was a mistake is put back by one of the people the
owners file names (.github/CODEOWNERS). Their edit of a text that was the
notice, or of a title that was the held one, says that they have read
what they saved and that it is fine: the check does not read that edit,
neither its title nor its text, whatever they hold. Put back by anyone
else, the text is held again. Every other edit is read as it arrives,
a new title for a text that is held back included.

A new issue or pull request gets the label "new" when it arrives from
someone else, or from anyone's instance. One that a person the owners file
names (.github/CODEOWNERS) opened here themselves does not. A new issue
also gets "from-an-instance" when it has the line an instance's outbox ends one
with; and "fault" or "idea" when its headings say which and it has
neither.

Prints one JSON object: "kinds" (which kinds were found and how many,
never the text itself, because this output is public), and "would" or
"did" (the labels, whether the text is held back, and "put_back" when it
was left alone because one of those people put it back).

Exit codes:
    0  looked, and did or listed what was needed
    3  the event or GitHub could not be read
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

API = "https://api.github.com"
HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location(
    "private_check", HERE.parent / "skills" / "privacy-guard" / "scripts" / "private_check.py")
private_check = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(private_check)

OURS = re.compile(r"@fourcornercircle\.com$", re.IGNORECASE)
# The SSH address of a git remote begins like an email address and is not one: the word git, an at sign and a
# host, then a colon and a path, as a host gives it for a clone; or, after "ssh://", the same with a colon or a
# slash after the host. Only that much of it is set aside before the search for email addresses, and only in
# small letters. Whatever follows the host has to be there: so a mailbox called git with no path after it, a
# longer name that ends in git, and an address written where the host should be are still read as addresses.
SSH_REMOTE = re.compile(r"(?<![\w.%+-])git@[A-Za-z0-9.-]+(?=:[\w~./-])|(?<=ssh://)git@[A-Za-z0-9.-]+(?=[:/])")
ISO_DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
STREET = re.compile(
    r"\b\d{1,5}[A-Za-z]?,? (?:[A-Z][A-Za-z'.-]+ ){1,3}"
    r"(?:Street|St|Road|Rd|Avenue|Ave|Lane|Ln|Drive|Dr|Close|Court|Ct|Way|Boulevard|Blvd|Place|Pl|Terrace|"
    r"Crescent|Square|Gardens|Grove|Parkway|Highway)\b\.?")
# The line an instance's outbox ends an item with. Whatever posts it may add a line after.
SIGNED = re.compile(r"^Nothing from my records is in this\.[ \t]*$", re.MULTILINE)
FAULT = re.compile(r"^#{2,3} What happens\s*$", re.MULTILINE)
IDEA = re.compile(r"^#{2,3} What it would do\s*$", re.MULTILINE)
HELD = "may hold private details"
# On what arrived and nobody here has considered yet. docs/issues.md names it in its table of labels.
NEW = "new"
# The people who look after Centered are the ones the owners file names.
OWNERS = HERE.parent / ".github" / "CODEOWNERS"
NAMED = re.compile(r"(?<![\w.@/-])@([A-Za-z0-9][A-Za-z0-9-]*)(?![\w/-])")
NOTICE = ("*This text is held back until a person at Four-Corner Circle has read it. "
          "Nothing is lost, and nobody is in trouble.*")
HELD_TITLE = "Held back until it has been read"
COMMENT = (
    "Thank you for this. Something in it looked like it might be a private detail, such as a phone "
    "number, an email address or a street address, so the text has been taken off the page until a "
    "person at Four-Corner Circle has read it. Nothing is lost. If it was a mistake, they will put it "
    "back as it was. If it was private, they will remove it for good and tell you what was taken out. "
    "You do not need to do anything, and please do not post it again."
)


OFFER_ID = re.compile(r"sha256:[0-9a-f]{64}")  # the id of an offered skill, written by an instance


def details(text: str | None) -> dict[str, list[str]]:
    """What looks like a private detail in a text, kind by kind."""
    text = OFFER_ID.sub(" ", text or "")
    return {
        "email": [m for m in private_check.EMAIL.findall(SSH_REMOTE.sub(" ", text)) if not OURS.search(m)],
        "number": private_check.NUMBER.findall(ISO_DATE.sub(" ", text)),
        "address": STREET.findall(text),
    }


def kinds(text: str | None) -> dict[str, int]:
    """Which kinds of private detail a text seems to hold, and how many of each."""
    return {kind: len(found) for kind, found in details(text).items() if found}


def keepers() -> set[str]:
    """Who looks after Centered: each person the owners file names. A team is not looked up."""
    try:
        lines = OWNERS.read_text(encoding="utf-8").splitlines()
    except (OSError, ValueError):  # not there, or not text: then nobody is named
        return set()
    return {name.lower() for line in lines for name in NAMED.findall(line.split("#", 1)[0])}


def put_back(event: dict) -> bool:
    """Whether one of the people who look after Centered is putting a held text back: an edit of theirs to
    a text that was the notice until then, or to a title that was the one a held text is given. That edit
    is their word that they have read what they saved and that it is fine, so nothing in it is searched.
    GitHub says who made the edit, and what the text was before it."""
    if event.get("action") != "edited":
        return False
    sender, changes = event.get("sender"), event.get("changes")
    who = sender.get("login") if isinstance(sender, dict) else None
    if not isinstance(who, str) or who.lower() not in keepers() or not isinstance(changes, dict):
        return False
    before = {part: change.get("from") for part, change in changes.items() if isinstance(change, dict)}
    body, title = before.get("body"), before.get("title")
    if isinstance(body, str) and body.strip() == NOTICE:
        return True
    return event.get("comment") is None and isinstance(title, str) and title.strip() == HELD_TITLE


def call(path: str, token: str, body: dict | None = None, method: str | None = None):
    request = urllib.request.Request(
        f"{API}{path}", method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Accept": "application/vnd.github+json", "Authorization": f"Bearer {token}",
                 "X-GitHub-Api-Version": "2022-11-28"},
    )
    with urllib.request.urlopen(request, timeout=30) as reply:
        return json.load(reply)


def plan(event: dict) -> dict:
    """What an event calls for. Reads only; changes nothing."""
    thing = event.get("issue") or event.get("pull_request") or {}
    comment = event.get("comment")
    opened = event.get("action") == "opened" and comment is None
    labels = {label["name"] for label in thing.get("labels", [])}
    add, found = [], {}
    if (event.get("sender") or {}).get("type") == "Bot":
        return {"number": thing.get("number"), "kinds": {}, "labels": [], "hold": None}
    if put_back(event):
        return {"number": thing.get("number"), "kinds": {}, "labels": [], "hold": None, "put_back": True}
    if comment is not None:
        if comment.get("body") != NOTICE:
            found = kinds(comment.get("body"))
    else:
        body = thing.get("body") or ""
        # Read while the text is held back as well: the notice has nothing in it, and the title can still be changed.
        in_title, in_body = kinds(thing.get("title")), kinds(body)
        found = {kind: in_title.get(kind, 0) + in_body.get(kind, 0) for kind in {**in_title, **in_body}}
        if opened:
            author = ((thing.get("user") or {}).get("login") or "").lower()
            if SIGNED.search(body) or author not in keepers():
                add.append(NEW)
            if "issue" in event:
                if SIGNED.search(body):
                    add.append("from-an-instance")
                if not labels & {"fault", "idea"}:
                    add += ["fault"] if FAULT.search(body) else ["idea"] if IDEA.search(body) else []
    hold = None
    if found:
        add.append(HELD)
        hold = "comment" if comment is not None else "text"
    return {"number": thing.get("number"), "kinds": found, "labels": [name for name in add if name not in labels],
            "hold": hold, "said_before": HELD in labels}


def main() -> int:
    parser = argparse.ArgumentParser(description="Label an arriving issue and hold back what looks private.")
    parser.add_argument("event", nargs="?", default=os.environ.get("GITHUB_EVENT_PATH"))
    parser.add_argument("--act", action="store_true", help="do it, with GITHUB_TOKEN")
    args = parser.parse_args()
    try:
        with open(args.event, encoding="utf-8") as handle:
            event = json.load(handle)
        todo = plan(event)
        number = todo["number"]
        if number is None:
            raise ValueError("no issue or pull request in the event")
        if args.act:
            token = os.environ.get("GITHUB_TOKEN", "")
            repo = event["repository"]["full_name"]
            if todo["hold"] == "comment":
                call(f"/repos/{repo}/issues/comments/{event['comment']['id']}", token, {"body": NOTICE}, "PATCH")
            elif todo["hold"] == "text":
                change = {"body": NOTICE}
                thing = event.get("issue") or event["pull_request"]
                if kinds(thing.get("title")):
                    change["title"] = HELD_TITLE
                call(f"/repos/{repo}/issues/{number}", token, change, "PATCH")
            if todo["labels"]:
                call(f"/repos/{repo}/issues/{number}/labels", token, {"labels": todo["labels"]}, "POST")
            if todo["hold"] and not todo["said_before"]:
                call(f"/repos/{repo}/issues/{number}/comments", token, {"body": COMMENT}, "POST")
    except (OSError, TypeError, KeyError, ValueError, urllib.error.URLError) as error:
        print(json.dumps({"error": f"could not look at what arrived: {error}"}))
        return 3
    said = {"labels": todo["labels"], "held_back": todo["hold"]}
    if todo.get("put_back"):
        said["put_back"] = True
    print(json.dumps({"number": number, "kinds": todo["kinds"], "did" if args.act else "would": said}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
