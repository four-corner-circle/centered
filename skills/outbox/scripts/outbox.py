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
"""Look after the outbox of a personal Centered copy: what is waiting to go
to the people who make Centered, and what has gone.

    outbox.py ready                 what is waiting, most pressing first, each
                                    one checked for anything private
    outbox.py list                  everything in the outbox, whatever its state
    outbox.py text ID [--body]      the title and body exactly as they would be
                                    posted; --body prints the body alone
    outbox.py agree ID [ID ...]     the person has seen this exact text and said
                                    yes to it going
    outbox.py link ID               a "new issue" address with the text filled
                                    in, for the person to open and post
    outbox.py mentioned ID [ID ...] the person has been told, once, that this
                                    is waiting and can go from here
    outbox.py sent ID ADDRESS       it was posted; ADDRESS is where it is now
    outbox.py cancel ID             the person does not want it sent

Run from anywhere inside a set-up copy. This script posts nothing and
reaches nothing outside the copy. It reads and marks files in outbox/.

An item is one Markdown file, outbox/ID.md, with frontmatter:

    name      the title, starting with the skill it is about: "people: ..."
    kind      fault, idea, comment or skill-change
    skills    the published skills it concerns, with versions
    priority  highest, when the person says it matters most; left out otherwise
    on        for a comment: the address of the issue it is a comment on
    state     ready, sent or cancelled
    agreed    set by "agree": a fingerprint of the text the person said yes to.
              It stops counting the moment the title or body changes.
    mentioned set by "mentioned": the day the person was told it can go
    sent      the day it was posted
    where     the address of what was posted

Only the title and the body are ever posted. The frontmatter stays here.

"ready" prints one JSON object:

    waiting   the items whose state is ready, "priority: highest" first, then
              oldest first. Each has id, name, kind, priority, agreed (true
              when the person has said yes to the text as it is now),
              since (the day it was first kept), mentioned, and
              check: what skills/privacy-guard/scripts/private_check.py
              --public found in it. "found" must be empty before it can go.
              "look" lists things for someone to read first.
    to        where issues go

"link" prints link and paste. When paste is true the text was too long
for an address, or the item is a comment: the link opens the right page and
the person pastes the body, which "text ID --body" prints.

"sent" refuses an address that is not an issue, pull request or comment in
Centered's own repository, and an item that is not ready, not agreed, or
that the check finds something in.

Exit codes:
  0  done
  1  this is not a set-up Centered copy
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
from pathlib import Path

TO = "four-corner-circle/centered"
POSTED = re.compile(r"^https://github\.com/four-corner-circle/centered/(?:issues|pull)/\d+(?:#issuecomment-\d+)?$")
LONGEST_LINK = 6000


def find_copy(start: Path) -> Path | None:
    for folder in [start, *start.parents]:
        if (folder / "manifest.json").is_file() and (folder / "skills").is_dir():
            return folder
    return None


def read_item(path: Path) -> tuple[dict, str]:
    """An item's frontmatter, as plain strings, and its body."""
    text = path.read_text(encoding="utf-8")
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


def set_fields(path: Path, changes: dict[str, str | None]) -> None:
    """Set or remove frontmatter lines, leaving every other line as it is."""
    text = path.read_text(encoding="utf-8")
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


def describe(path: Path) -> dict:
    fields, body = read_item(path)
    return {"id": path.stem, "name": fields.get("name", path.stem), "kind": fields.get("kind", "fault"),
            "priority": fields.get("priority") or None, "state": fields.get("state", "ready"),
            "agreed": fields.get("agreed") == fingerprint(fields, body),
            **({"on": fields["on"]} if fields.get("on") else {}),
            **({"mentioned": fields["mentioned"]} if fields.get("mentioned") else {}),
            **({"where": fields["where"]} if fields.get("where") else {})}


def first_kept(copy: Path, path: Path) -> str:
    done = subprocess.run(["git", "log", "--diff-filter=A", "--format=%cI", "--", path.relative_to(copy).as_posix()],
                          cwd=copy, capture_output=True, text=True)
    days = done.stdout.split()
    return days[-1][:10] if days else ""


def private_check(copy: Path, path: Path, today: str | None) -> dict:
    script = copy / "skills" / "privacy-guard" / "scripts" / "private_check.py"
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


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Look after the outbox of a personal Centered copy. Posts nothing.",
        epilog="Exit codes: 0 done; 1 not a set-up copy; 2 bad usage or no such item; 3 refused.",
    )
    parser.add_argument("action", choices=["ready", "list", "text", "agree", "link", "mentioned", "sent", "cancel"])
    parser.add_argument("rest", nargs="*", help="an item's id; for sent, then the address it was posted at")
    parser.add_argument("--body", action="store_true", help="with text: print the body alone")
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the copy")
    parser.add_argument("--today", help="today's date as YYYY-MM-DD, for testing")
    args = parser.parse_args()

    copy = find_copy(args.copy.resolve())
    if copy is None:
        print("No manifest.json here or above: this is not a set-up Centered copy.", file=sys.stderr)
        return 1
    box = copy / "outbox"
    items = sorted(box.glob("*.md")) if box.is_dir() else []

    if args.action == "list":
        print(json.dumps({"items": [describe(path) for path in items], "to": TO}, indent=2, ensure_ascii=False))
        return 0
    if args.action == "ready":
        waiting = [path for path in items if describe(path)["state"] == "ready"]
        waiting.sort(key=lambda path: (describe(path)["priority"] != "highest", first_kept(copy, path) or "9999", path.stem))
        print(json.dumps({"waiting": [{**describe(path), "since": first_kept(copy, path) or None,
                                       "check": private_check(copy, path, args.today)}
                                      for path in waiting], "to": TO}, indent=2, ensure_ascii=False))
        return 0

    wanted = args.rest if args.action in {"agree", "mentioned"} else args.rest[:1]
    if not wanted or any(not (box / f"{name}.md").is_file() for name in wanted):
        print("Name an item in outbox/, by its file name without .md. Nothing was changed.", file=sys.stderr)
        return 2
    path = box / f"{wanted[0]}.md"
    fields, body = read_item(path)

    if args.action == "text":
        print(body.rstrip("\n") if args.body else json.dumps(
            {"title": fields.get("name", path.stem), "body": body.rstrip("\n"), "on": fields.get("on") or None},
            indent=2, ensure_ascii=False))
        return 0
    if args.action == "agree":
        for name in wanted:
            item = box / f"{name}.md"
            set_fields(item, {"agreed": fingerprint(*read_item(item))})
        print(json.dumps({"agreed": wanted}, indent=2))
        return 0
    if args.action == "mentioned":
        day = args.today or datetime.date.today().isoformat()
        for name in wanted:
            set_fields(box / f"{name}.md", {"mentioned": f'"{day}"'})
        print(json.dumps({"mentioned": wanted}, indent=2))
        return 0
    if args.action == "cancel":
        set_fields(path, {"state": "cancelled", "agreed": None})
        print(json.dumps({"cancelled": path.stem}, indent=2))
        return 0
    if args.action == "link":
        title = fields.get("name", path.stem)
        if fields.get("on"):
            print(json.dumps({"link": fields["on"], "paste": True}, indent=2))
            return 0
        address = f"https://github.com/{TO}/issues/new?" + urllib.parse.urlencode({"title": title, "body": body})
        result = {"link": address, "paste": False}
        if len(address) > LONGEST_LINK:
            short = "The full text is pasted below this line.\n"
            result = {"link": f"https://github.com/{TO}/issues/new?" + urllib.parse.urlencode({"title": title, "body": short}),
                      "paste": True}
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0

    # sent
    address = args.rest[1] if len(args.rest) > 1 else ""
    refusal = None
    if fields.get("state", "ready") != "ready":
        refusal = f"this item is {fields.get('state')}, not ready"
    elif not POSTED.match(address):
        refusal = f"the address must be an issue, pull request or comment in {TO}"
    elif fields.get("agreed") != fingerprint(fields, body):
        refusal = "the person has not said yes to this text as it is now"
    elif private_check(copy, path, args.today)["found"]:
        refusal = "the check finds something private in it"
    if refusal:
        print(f"Not marked as sent: {refusal}.", file=sys.stderr)
        return 3
    day = args.today or datetime.date.today().isoformat()
    set_fields(path, {"state": "sent", "sent": f'"{day}"', "where": address})
    print(json.dumps({"sent": path.stem, "where": address}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
