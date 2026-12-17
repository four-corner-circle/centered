#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
"""Check that a pull request says its author agrees to the contributor agreement.

The pull request template has a line to tick. This looks for that line,
ticked, in the description of the pull request.

    check_agreement.py EVENT.json            check the pull request in a GitHub event file
    check_agreement.py EVENT.json --github   also print GitHub's error line

With no file named, reads the one GitHub names in GITHUB_EVENT_PATH.

The description is only ever read as text. Nothing in it is run.

Prints one JSON object: "agreed" (true or false), "by" (the author's
GitHub name) and "pull_request" (its number).

Exit codes:
    0  the line is ticked
    1  the line is missing or not ticked
    3  the event file could not be read, or is not about a pull request
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys

# The ticked line, whatever its spacing and whether or not the file is linked.
TICKED = re.compile(
    r"^\s*[-*]\s*\[[xX]\]\s*I have read the contributor agreement\b.*\band agree to it\b",
    re.MULTILINE,
)
COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)


def agreed(body: str) -> bool:
    """Whether the description has the agreement line, ticked, outside a comment."""
    return bool(TICKED.search(COMMENT.sub("", body or "")))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("event", nargs="?", default=os.environ.get("GITHUB_EVENT_PATH"))
    parser.add_argument("--github", action="store_true", help="also print GitHub's error line")
    args = parser.parse_args()
    try:
        with open(args.event, encoding="utf-8") as handle:
            pull = json.load(handle)["pull_request"]
        result = {
            "agreed": agreed(pull.get("body") or ""),
            "by": pull["user"]["login"],
            "pull_request": pull["number"],
        }
    except (OSError, TypeError, KeyError, ValueError) as error:
        print(json.dumps({"error": f"could not read a pull request from the event file: {error}"}))
        return 3
    print(json.dumps(result, indent=2))
    if not result["agreed"] and args.github:
        print("::error title=Contributor agreement::The agreement line in the description is not ticked.")
    return 0 if result["agreed"] else 1


if __name__ == "__main__":
    sys.exit(main())
