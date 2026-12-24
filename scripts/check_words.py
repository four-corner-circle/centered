#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
"""Check three of Centered's words: "user", the method's name, and EF.

Centered supports a person. Its pages, skills and scripts say "the person",
or speak to them as "you". The word "user" is only for the kind of skill
that is a person's own: a user skill, `centered-type: user`, a name ending
in -user, AGENTS-user.md.

The method is the Four-Corner Circle, with the hyphen, and its short form
is 4C² (4CC when typing). It is never 4C2 or 4C^2, and never Four Corner
without the hyphen. A page may name those forms only to say they are never
used: "never 4C2 or 4C^2".

The assistant starts out as EF. Until the person gives it another name,
the line that ends every commit in their instance says "assisted by EF",
never "assisted by the assistant". A page may name that form, in quotes,
only to say it is never used.

    check_words.py              check the repository this file is in
    check_words.py --github     also print GitHub's error lines

The method's name and EF are looked for in every file git tracks, apart
from the license texts: pages, skills, scripts, tests and settings alike.
"user" is looked for in every .md and .py file; a test may hold another
system's wording on purpose. Prints one JSON object with a "found" list:
path, line, the rule broken ("user", "name" or "ef") and the words around
each place.

Exit codes:
    0  nothing found
    1  something was found; "found" lists where
    3  the repository could not be read
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

WORD = re.compile(r"(?<![\w-])users?(?![\w-])", re.IGNORECASE)
# The kind of skill, in the ways it is written.
KIND = re.compile(
    r"""(?ix)
    user[\s>]+skills?            # a user skill, also across a line break
    | [`"'*]user[`"'*]           # `user`, "user", **User**
    | (type|kind)[^\w\n]+\S*user  # centered-type: user, type 'user'
    | \|\s*user\s*\|             # a table cell naming the kind
    | user\.(name|email|useConfigOnly)  # git's own settings
    | git\s+user                 # the git user name
    | users\.noreply\.github    # the address GitHub gives an account
    """
)
# The method's name, written wrongly: 4C2, 4C^2, or Four Corner without the hyphen.
NAME = re.compile(r"(?<![\w^-])4C(?:2|\^2)(?![\w^])|\bfour[ \t\n]+corner\b(?!s)", re.IGNORECASE)
# Saying which forms are never used, in a page or in a test's expectations.
NEVER = re.compile(r"""(?ix)
    \b(?:never|writing)\s+(?:writes\s+)?4C2\s+or\s+4C\^2
    | \\?"Four\s+Corner\\?"\s+without\s+the\s+hyphen
    | \bnever\s+Four\s+Corner\s+without\s+the\s+hyphen
""")
# The names line with no name for the assistant, which is EF from the start.
ASSISTANT = re.compile(r"\bassisted\s+by\s+the\s+assistant\b", re.IGNORECASE)
# Saying that form is never used.
NEVER_ASSISTANT = re.compile(r'never\s+"assisted\s+by\s+the\s+assistant"', re.IGNORECASE)
SKIP = ("LICENSES/", "scripts/check_words.py")
# The files "user" is looked for in.
PAGES_AND_SCRIPTS = (".md", ".py")
MESSAGES = {
    "user": 'Say "the person" or "you", not "user". "User" is only for the kind of skill.',
    "name": "Write the Four-Corner Circle with the hyphen, and its short form as 4C² (or 4CC), never 4C2 or 4C^2.",
    "ef": 'The assistant starts out as EF: write "assisted by EF", never "assisted by the assistant".',
}


def main() -> int:
    parser = argparse.ArgumentParser(description='Check that Centered never calls a person a "user", '
                                                 "that the method's name is spelled right, and that EF is EF.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--github", action="store_true")
    args = parser.parse_args()
    try:
        out = subprocess.run(["git", "-C", str(args.root), "ls-files", "-z"], capture_output=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError) as err:
        print(json.dumps({"error": str(err)}))
        return 3

    found = []
    for path in sorted(p for p in out.decode("utf-8", "replace").split("\0") if p):
        if path.startswith(SKIP):
            continue
        try:
            text = (args.root / path).read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        rules = [("name", NAME, NEVER), ("ef", ASSISTANT, NEVER_ASSISTANT)]
        if path.endswith(PAGES_AND_SCRIPTS):
            rules.insert(0, ("user", WORD, KIND))
        for rule, pattern, exceptions in rules:
            allowed = [m.span() for m in exceptions.finditer(text)]
            for match in pattern.finditer(text):
                if any(a <= match.start() < b for a, b in allowed):
                    continue
                around = " ".join(text[max(0, match.start() - 40): match.end() + 30].split())
                found.append({"path": path, "line": text.count("\n", 0, match.start()) + 1,
                              "rule": rule, "words": around})

    print(json.dumps({"found": found}, indent=2, ensure_ascii=False))
    if args.github:
        for item in found:
            print(f"::error file={item['path']},line={item['line']}::{MESSAGES[item['rule']]}")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
