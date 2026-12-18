#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
"""Check that Centered never calls a person a "user".

Centered supports a person. Its pages, skills and scripts say "the person",
or speak to them as "you". The word "user" is only for the kind of skill
that is a person's own: a user skill, `centered-type: user`, a name ending
in -user, AGENTS-user.md.

    check_words.py              check the repository this file is in
    check_words.py --github     also print GitHub's error lines

Looks through every .md and .py file git tracks, apart from the license
texts. Prints one JSON object with a "found" list: path, line and the
words around each use that is not about the kind of skill.

Exit codes:
    0  nothing found
    1  "user" is used for a person; "found" lists where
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
    | user\.(name|email)         # git's own settings
    | git\s+user                 # the git user name
    | users\.noreply\.github    # the address GitHub gives an account
    """
)
SKIP = ("LICENSES/", "scripts/check_words.py")


def main() -> int:
    parser = argparse.ArgumentParser(description='Check that Centered never calls a person a "user".')
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--github", action="store_true")
    args = parser.parse_args()
    try:
        out = subprocess.run(["git", "-C", str(args.root), "ls-files", "-z"], capture_output=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError) as err:
        print(json.dumps({"error": str(err)}))
        return 3

    found = []
    for path in sorted(p for p in out.decode("utf-8", "replace").split("\0") if p.endswith((".md", ".py"))):
        if path.startswith(SKIP):
            continue
        try:
            text = (args.root / path).read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        allowed = [m.span() for m in KIND.finditer(text)]
        for match in WORD.finditer(text):
            if any(a <= match.start() < b for a, b in allowed):
                continue
            around = " ".join(text[max(0, match.start() - 40): match.end() + 30].split())
            found.append({"path": path, "line": text.count("\n", 0, match.start()) + 1, "words": around})

    print(json.dumps({"found": found}, indent=2, ensure_ascii=False))
    if args.github:
        for item in found:
            print(f"::error file={item['path']},line={item['line']}::Say \"the person\" or \"you\", not \"user\". "
                  "\"User\" is only for the kind of skill.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
