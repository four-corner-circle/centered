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
"""Look after what a personal Centered instance has for the people who make
Centered: what is written, what is queued to go, and what has gone.

Three folders, and a file is only ever in one:

    reports/drafts/     written, and not yet agreed to by the person
    outbox/             queued: the person has seen this exact text and said
                        yes, and it goes at the first chance. Nothing else is
                        ever in outbox/.
    reports/sent/       posted, with the address of where it is
    reports/not-sent/   the person decided against it, or it was theirs to
                        send in private

    outbox.py drafts                what is written and not agreed to, each one
                                    checked for anything private
    outbox.py ready                 what is queued in outbox/, most pressing
                                    first, each one checked again
    outbox.py list                  everything, with the place it is in
    outbox.py text ID [--body]      the title and body exactly as they would be
                                    posted; --body prints the body alone
    outbox.py agree ID [ID ...]     the person has seen this exact text and said
                                    yes: the draft moves into outbox/
    outbox.py back ID               take it out of outbox/, back to the drafts,
                                    to be changed
    outbox.py link ID               a "new issue" address with the text filled
                                    in, for the person to open and post
    outbox.py mentioned ID [ID ...] the person has been told, once, that this
                                    is queued and can go from here
    outbox.py sent ID ADDRESS       it was posted; ADDRESS is where it is now.
                                    It moves to reports/sent/, under a name
                                    of its own (ID-2) if ID is there already
    outbox.py cancel ID             the person does not want it sent. It moves
                                    to reports/not-sent/

Run from anywhere inside a set-up instance. This script posts nothing and
reaches nothing outside the instance. It reads, marks and moves these files.

An item is one Markdown file, ID.md, with frontmatter:

    name      the title, starting with the skill it is about: "people: ..."
    kind      fault, idea, comment, skill-change or new-skill
    skills    the published skills it concerns, with versions
    priority  highest, when the person says it matters most; left out otherwise
    on        for a comment: the address of the issue it is a comment on
    state     draft, ready, sent or cancelled. It always matches the folder.
    agreed    set by "agree": a fingerprint of the text the person said yes to.
              It stops counting the moment the title or body changes.
    mentioned set by "mentioned": the day the person was told it can go
    sent      the day it was posted
    where     the address of what was posted

Only the title and the body are ever posted. The frontmatter stays here.

A changed skill or a new one is offered to become part of Centered. None is
queued or sent until the person has agreed to the contributor agreement,
docs/contributor-agreement.md. They are asked once, and their answer is
the line "contributing: on" or "contributing: off" in settings.md, which
they can change at any time. While it is not on: "agree" and "link" refuse
such an item, and "ready" moves one that is queued back to the drafts.
"drafts" and "ready" print "contributing": true or false.

A fault, an idea or a comment is not offered, and goes on the person's yes
to its text, whatever that line says. An item with no kind is taken for a
fault, and one with a kind that is none of the five for an offer. So is an
issue with the title of one, "NAME: a change to offer" and the like, whatever
its kind: Centered knows an offer by its title.

"agree" refuses a draft the check finds something in. It is not moved.

"ready" and "drafts" print one JSON object:

    waiting   the items, "priority: highest" first, then oldest first. Each
              has id, name, kind, priority, since (the day it was first
              kept), mentioned, and check: what privacy-guard's
              private_check.py --public found in it. "found" must be empty
              before it can go. "look" lists things for someone to read
              first.
    returned  "ready" only: items that were in outbox/ and whose text has
              changed since the person said yes, or that the check now finds
              something in, or that are offered when "contributing" is not
              on. Each has been moved back to the drafts.
    drafts    "ready" only: how many drafts there are
    to        where issues go

"link" prints link and paste. When paste is true the text was too long
for an address, or the item is a comment: the link opens the right page and
the person pastes the body, which "text ID --body" prints.

"link" and "sent" refuse an item that is not in outbox/ with the person's yes
to the text as it is, and one the check finds something in. "sent" also refuses
an address that is not an issue, pull request or comment in Centered's own
repository.

Exit codes:
  0  done
  1  this is not a set-up Centered instance
  2  bad usage, or no such item
  3  refused: the reason is printed
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import re
import subprocess
import sys
import urllib.parse
import zoneinfo
from pathlib import Path

# Centered's skills sit side by side, in an instance or wherever else they are kept.
SKILLS = Path(__file__).resolve().parents[2]
TO = "four-corner-circle/centered"
POSTED = re.compile(r"^https://github\.com/four-corner-circle/centered/(?:issues|pull)/\d+(?:#issuecomment-\d+)?$")
LONGEST_LINK = 6000
# The kinds that are not offered to become part of Centered, so that the contributor agreement is not about them.
NOT_OFFERED = ("fault", "idea", "comment")
# The title of an offer, as skill_sync.py writes it. The kind is never posted, so Centered knows an offer by this.
OFFER = re.compile(r": (?:a change|a new skill|a set of skills) to offer$")


HIDDEN = ".centered"  # the one folder, at the top of a person's repository, that holds their instance


def find_copy(start: Path) -> Path | None:
    """The instance a folder is in or holds: looked for from inside the instance's
    own folder, and from the folders above it."""
    for folder in [start, *start.parents]:
        copy = folder if folder.name == HIDDEN else folder / HIDDEN
        if (copy / "manifest.json").is_file():
            return copy
    return None


def read_page(page: Path) -> str:
    """A page or a log of the person's as text. A line that is not in UTF-8 was
    saved by an older program, most often on Windows, and is read as those
    write one."""
    def text_of(line: bytes) -> str:
        try:
            return line.decode("utf-8")
        except UnicodeDecodeError:
            return line.decode("cp1252", errors="replace")

    return "\n".join(map(text_of, page.read_bytes().replace(b"\r\n", b"\n").replace(b"\r", b"\n").split(b"\n")))


def contributing(copy: Path) -> bool:
    """Whether the person has agreed to the contributor agreement: the line
    "contributing: on" in settings.md."""
    page = copy / "settings.md"
    if not page.is_file():
        return False
    found = re.search(r"^contributing:[ \t]*(.*)$", read_page(page), re.MULTILINE)
    return bool(found) and found.group(1).strip().strip("\"'`.").lower() == "on"


def read_item(path: Path) -> tuple[dict, str]:
    """An item's frontmatter, as plain strings, and its body."""
    text = read_page(path)
    fields: dict[str, str] = {}
    if not text.startswith("---"):
        return fields, text
    head, _, body = text[3:].partition("\n---")
    for line in head.splitlines():
        match = re.match(r"^([a-z_]+):[ \t]*(.*)$", line)
        if match:
            value = match.group(2).strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            fields[match.group(1)] = value
    return fields, body.lstrip("\n")


def offered(path: Path) -> bool:
    """Whether an item is offered to become part of Centered: a changed skill
    or a new one. The title of a comment is not posted, and says nothing here."""
    fields, _ = read_item(path)
    return fields.get("kind", "fault").lower() not in NOT_OFFERED \
        or not fields.get("on") and bool(OFFER.search(fields.get("name", "").strip()))


def set_fields(path: Path, changes: dict[str, str | None]) -> None:
    """Set or remove frontmatter lines, leaving every other line as it is."""
    text = read_page(path)
    head, mark, body = text[3:].partition("\n---")
    lines = head.strip("\n").splitlines()
    for key, value in changes.items():
        lines = [line for line in lines if not line.startswith(key + ":")]
        if value is not None:
            lines.append(f"{key}: {value}")
    path.write_text("---\n" + "\n".join(lines) + mark + body, encoding="utf-8")


def fingerprint(fields: dict, body: str) -> str:
    posted = fields.get("name", "") + "\n" + " ".join(body.split())
    return "sha256:" + hashlib.sha256(posted.encode("utf-8")).hexdigest()[:20]


PLACES = {"draft": Path("reports") / "drafts", "ready": Path("outbox"),
          "sent": Path("reports") / "sent", "cancelled": Path("reports") / "not-sent"}


def describe(path: Path, state: str) -> dict:
    fields, body = read_item(path)
    return {"id": path.stem, "name": fields.get("name", path.stem), "kind": fields.get("kind", "fault"),
            "priority": fields.get("priority") or None, "state": state,
            **({"on": fields["on"]} if fields.get("on") else {}),
            **({"mentioned": fields["mentioned"]} if fields.get("mentioned") else {}),
            **({"where": fields["where"]} if fields.get("where") else {})}


def agreed(path: Path) -> bool:
    fields, body = read_item(path)
    return fields.get("agreed") == fingerprint(fields, body)


def items(copy: Path, state: str) -> list[Path]:
    folder = copy / PLACES[state]
    return sorted(folder.glob("*.md")) if folder.is_dir() else []


def find(copy: Path, name: str) -> tuple[Path, str] | None:
    for state in PLACES:
        path = copy / PLACES[state] / f"{name}.md"
        if path.is_file():
            return path, state
    return None


def move(copy: Path, path: Path, state: str, changes: dict[str, str | None]) -> Path:
    set_fields(path, {"state": state, **changes})
    target = copy / PLACES[state] / path.name
    target.parent.mkdir(parents=True, exist_ok=True)
    number = 2
    while target.exists() and target != path:
        # Never write over an item already there, such as the record of an
        # earlier change to the same skill: this one gets a name of its own.
        target = target.with_name(f"{path.stem}-{number}.md")
        number += 1
    path.rename(target)
    return target


def first_kept(copy: Path, path: Path) -> str:
    done = subprocess.run(["git", "log", "--diff-filter=A", "--format=%cI", "--", path.relative_to(copy).as_posix()],
                          cwd=copy, capture_output=True, text=True)
    days = done.stdout.split()
    return days[-1][:10] if days else ""


def private_check(copy: Path, path: Path, today: str | None) -> dict:
    script = SKILLS / "privacy-guard" / "scripts" / "private_check.py"
    command = [sys.executable, str(script), "--public", str(path), "--copy", str(copy)]
    if today:
        command += ["--today", today]
    done = subprocess.run(command, capture_output=True, text=True)
    try:
        result = json.loads(done.stdout)
    except ValueError:
        return {"found": [{"kind": "check", "text": "the check could not be run"}], "look": []}
    slim = [{"line": item["line"], "kind": item["kind"], "text": item["text"]} for item in result.get("found", [])]
    look = [{"line": item["line"], "kind": item["kind"], "text": item["text"]} for item in result.get("look", [])]
    return {"found": slim, "look": look}


def waiting(copy: Path, paths: list[Path], state: str, today: str | None) -> list[dict]:
    order = sorted(paths, key=lambda path: (describe(path, state)["priority"] != "highest",
                                            first_kept(copy, path) or "9999", path.stem))
    return [{**describe(path, state), "since": first_kept(copy, path) or None,
             "check": private_check(copy, path, today)} for path in order]


def their_today(copy: Path) -> datetime.date:
    """Today where the person is: in the time zone on their settings page,
    or by the machine's own clock when none is kept."""
    page = copy / "settings.md"
    text = read_page(page) if page.is_file() else ""
    found = re.search(r"^time_zone:[ \t]*(\S+)[ \t]*$", text, re.MULTILINE)
    if found:
        try:
            return datetime.datetime.now(zoneinfo.ZoneInfo(found.group(1))).date()
        except (zoneinfo.ZoneInfoNotFoundError, ValueError):
            pass
    return datetime.date.today()  # no time zone kept


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Look after what a personal Centered instance has for the people who make Centered. Posts nothing.",
        epilog="Exit codes: 0 done; 1 not a set-up instance; 2 bad usage or no such item; 3 refused.",
    )
    parser.add_argument("action", choices=["drafts", "ready", "list", "text", "agree", "back", "link", "mentioned",
                                           "sent", "cancel"])
    parser.add_argument("rest", nargs="*", help="an item's id; for sent, then the address it was posted at")
    parser.add_argument("--body", action="store_true", help="with text: print the body alone")
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the instance")
    parser.add_argument("--today", help="today's date as YYYY-MM-DD, for testing")
    args = parser.parse_args()

    copy = find_copy(args.copy.resolve())
    if copy is None:
        print(f"No {HIDDEN} folder with a manifest.json here or above: this is not a set-up Centered instance.", file=sys.stderr)
        return 1
    day = args.today or their_today(copy).isoformat()

    def show(result: dict) -> int:
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0

    if args.action == "list":
        return show({"items": [{**describe(path, state), "place": PLACES[state].as_posix()}
                               for state in PLACES for path in items(copy, state)], "to": TO})
    if args.action == "drafts":
        return show({"waiting": waiting(copy, items(copy, "draft"), "draft", args.today),
                     "contributing": contributing(copy), "to": TO})
    if args.action == "ready":
        returned = []
        for path in items(copy, "ready"):
            if (offered(path) and not contributing(copy)) or not agreed(path) \
                    or private_check(copy, path, args.today)["found"]:
                returned.append(describe(move(copy, path, "draft", {"agreed": None}), "draft"))
        return show({"waiting": waiting(copy, items(copy, "ready"), "ready", args.today), "returned": returned,
                     "drafts": len(items(copy, "draft")), "contributing": contributing(copy), "to": TO})

    wanted = args.rest if args.action in {"agree", "mentioned"} else args.rest[:1]
    places = [find(copy, name) for name in wanted]
    if not wanted or any(place is None for place in places):
        print("Name an item by its file name without .md. Nothing was changed.", file=sys.stderr)
        return 2
    path, state = places[0]
    fields, body = read_item(path)

    def refuse(reason: str) -> int:
        print(f"Refused: {reason}. Nothing was changed.", file=sys.stderr)
        return 3

    if args.action == "text":
        if args.body:
            print(body.rstrip("\n"))
            return 0
        return show({"title": fields.get("name", path.stem), "body": body.rstrip("\n"), "on": fields.get("on") or None})
    not_agreed = ("is offered to become part of Centered, and the person has not agreed to the contributor agreement: "
                  "'contributing' in settings.md is not on")
    if args.action == "agree":
        for item, place in places:
            if place != "draft":
                return refuse(f"{item.stem} is not a draft")
            if offered(item) and not contributing(copy):
                return refuse(f"{item.stem} {not_agreed}")
            if private_check(copy, item, args.today)["found"]:
                return refuse(f"the check finds something private in {item.stem}")
        queued = [move(copy, item, "ready", {"agreed": fingerprint(*read_item(item))}).stem for item, _ in places]
        return show({"queued": queued})
    if args.action == "mentioned":
        for item, place in places:
            if place == "ready":
                set_fields(item, {"mentioned": f'"{day}"'})
        return show({"mentioned": wanted})
    if args.action == "back":
        if state != "ready":
            return refuse("it is not in outbox/")
        return show({"draft": move(copy, path, "draft", {"agreed": None}).stem})
    if args.action == "cancel":
        if state not in {"draft", "ready"}:
            return refuse(f"it is already {state}")
        return show({"cancelled": move(copy, path, "cancelled", {"agreed": None}).stem})
    if args.action == "link" and offered(path) and not contributing(copy):
        return refuse(f"{path.stem} {not_agreed}")

    # link and sent: only what is queued, as the person said yes to it
    if state != "ready":
        return refuse("it is not in outbox/, so the person has not said yes to it" if state == "draft"
                      else f"it is already {state}")
    if not agreed(path):
        return refuse("the person has not said yes to this text as it is now")
    if private_check(copy, path, args.today)["found"]:
        return refuse("the check finds something private in it")
    if args.action == "link":
        title = fields.get("name", path.stem)
        if fields.get("on"):
            return show({"link": fields["on"], "paste": True})
        address = f"https://github.com/{TO}/issues/new?" + urllib.parse.urlencode({"title": title, "body": body})
        if len(address) > LONGEST_LINK:
            short = "The full text is pasted below this line.\n"
            return show({"link": f"https://github.com/{TO}/issues/new?"
                         + urllib.parse.urlencode({"title": title, "body": short}), "paste": True})
        return show({"link": address, "paste": False})

    # sent
    address = args.rest[1] if len(args.rest) > 1 else ""
    if not POSTED.match(address):
        return refuse(f"the address must be an issue, pull request or comment in {TO}")
    target = move(copy, path, "sent", {"sent": f'"{day}"', "where": address})
    return show({"sent": target.stem, "where": address})


if __name__ == "__main__":
    sys.exit(main())
