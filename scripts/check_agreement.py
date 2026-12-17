#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
"""Check that the author of a pull request has agreed to the contributor agreement.

A person agrees once, on their first pull request, by ticking a line in
its description. Every pull request of theirs after that passes, and is
given a short reminder that the agreement covers it too.

    check_agreement.py                       check the pull request GitHub names in GITHUB_EVENT_PATH
    check_agreement.py EVENT.json            check the one in this event file
    check_agreement.py --github              also print GitHub's error line
    check_agreement.py --remind              also post the reminder, on a newly opened pull request

Looks first at the description of this pull request. If the line is not
ticked there, asks GitHub for the author's earlier pull requests on the
same repository and looks for it in those. That needs GITHUB_TOKEN, with
leave to read pull requests, and to write them for --remind.

A description is only ever read as text. Nothing in it is run.

Prints one JSON object: "agreed" (true or false), "by" (the author's
GitHub name), "pull_request" (its number), "agreed_on" (the number of
the pull request where they ticked the line) and "reminded" (true when
the reminder was posted).

Exit codes:
    0  the author has agreed, here or on an earlier pull request
    1  the author has not agreed yet
    3  the event file or GitHub could not be read
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.github.com"
# The ticked line, whatever its spacing and whether or not the file is linked.
TICKED = re.compile(
    r"^\s*[-*]\s*\[[xX]\]\s*I have read the contributor agreement\b.*\band agree to it\b",
    re.MULTILINE,
)
COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
REMINDER = (
    "Thank you for this. You agreed to the "
    "[contributor agreement](https://github.com/{repo}/blob/main/docs/contributor-agreement.md) "
    "on #{number}, and that agreement covers this change too: it is your own work, or work you "
    "have the right to send, and Four-Corner Circle may license it commercially as well as "
    "openly. There is nothing to tick this time. If any of that is not so for this change, "
    "say so here before it is merged."
)


def ticked(body: str | None) -> bool:
    """Whether a description has the agreement line, ticked, outside a comment."""
    return bool(TICKED.search(COMMENT.sub("", body or "")))


def call(path: str, token: str, body: dict | None = None):
    """One call to GitHub, returning what it sent back."""
    request = urllib.request.Request(
        f"{API}{path}",
        data=json.dumps(body).encode() if body is not None else None,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as reply:
        return json.load(reply)


def earlier(repo: str, login: str, number: int, token: str, fetch=call) -> int | None:
    """The earliest pull request by this author, other than this one, with the line ticked."""
    found = []
    for page in range(1, 11):
        query = urllib.parse.urlencode({"creator": login, "state": "all", "per_page": 100, "page": page})
        items = fetch(f"/repos/{repo}/issues?{query}", token)
        for item in items:
            mine = (item.get("user") or {}).get("login") == login
            if "pull_request" in item and mine and item["number"] != number and ticked(item.get("body")):
                found.append(item["number"])
        if len(items) < 100:
            break
    return min(found) if found else None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("event", nargs="?", default=os.environ.get("GITHUB_EVENT_PATH"))
    parser.add_argument("--github", action="store_true", help="also print GitHub's error line")
    parser.add_argument("--remind", action="store_true", help="post the reminder on a newly opened pull request")
    args = parser.parse_args()
    token = os.environ.get("GITHUB_TOKEN", "")
    try:
        with open(args.event, encoding="utf-8") as handle:
            event = json.load(handle)
        pull = event["pull_request"]
        repo = pull["base"]["repo"]["full_name"]
        login, number = pull["user"]["login"], pull["number"]
        result = {"agreed": False, "by": login, "pull_request": number, "agreed_on": None, "reminded": False}
        if ticked(pull.get("body")):
            result.update(agreed=True, agreed_on=number)
        else:
            first = earlier(repo, login, number, token)
            if first is not None:
                result.update(agreed=True, agreed_on=first)
                if args.remind and event.get("action") == "opened":
                    text = REMINDER.format(repo=repo, number=first)
                    call(f"/repos/{repo}/issues/{number}/comments", token, {"body": text})
                    result["reminded"] = True
    except (OSError, TypeError, KeyError, ValueError, urllib.error.URLError) as error:
        print(json.dumps({"error": f"could not check the pull request: {error}"}))
        return 3
    print(json.dumps(result, indent=2))
    if not result["agreed"] and args.github:
        print("::error title=Contributor agreement::The agreement line in the description is not ticked.")
    return 0 if result["agreed"] else 1


if __name__ == "__main__":
    sys.exit(main())
