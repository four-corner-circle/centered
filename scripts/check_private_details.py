#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
"""Look through the files a pull request brings for anything that looks like
a private detail.

scripts/check_personal_files.py refuses the files that belong only in a
personal instance, by where they are and what they are. It does not read
what a file says, so a record marked as a sample when it is not, or a real
address in a skill's example, passes it. This looks for those: an email
address, a long number, such as a phone or an account number, and a street
address, by the same patterns as the check on what arrives
(scripts/check_issue.py).

It reads each file as every commit of the pull request has it. What was
pushed once stays in the history, also when a later commit takes it out.

It cannot read meaning, and an invented example can look real, so it
refuses nothing: it says which file a person is to read. It passes over

  - what is somewhere on main already;
  - an email address at a name that is kept for examples, such as
    example.org, and a phone number that is kept for films and plays:
    those belong to nobody.

    check_private_details.py N              look through pull request N, as
                                            GitHub holds it
    check_private_details.py N --root DIR   the same, for the repository
                                            that was cloned to DIR
    check_private_details.py N --github     also print GitHub's warning lines

The pull request is read from git: none of its files is put in a folder,
where something could run it. It prints one JSON object. It names each file
and what kind of thing seems to be in it, and never prints what a file
says.

Exit codes:
    0  nothing was found
    1  something was found; "look" lists it
    3  the pull request could not be read
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("check_issue", HERE / "check_issue.py")
check_issue = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check_issue)

LIKE = {"email": "an email address", "number": "a phone or account number", "address": "a street address"}
# Kept for examples, so they belong to nobody: names a mail host can never have, and phone numbers for films and
# plays, those of the United Kingdom and of North America. A number is compared by its digits alone.
EXAMPLE_ADDRESS = re.compile(r"[^@]+@(?:[\w-]+\.)*(?:example\.(?:com|net|org)|example|invalid|test)", re.IGNORECASE)
EXAMPLE_NUMBER = re.compile(r"(?:0044|44|0)(?:2079460|7700900|1632960)\d{3}|1?(?:\d{3})?55501\d{2}")


def git(folder: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(folder), *args], capture_output=True, check=check)


def for_examples(kind: str, detail: str) -> bool:
    if kind == "number":
        return bool(EXAMPLE_NUMBER.fullmatch(re.sub(r"\D", "", detail)))
    return kind == "email" and bool(EXAMPLE_ADDRESS.fullmatch(detail))


def look(source: str, number: int) -> list[dict]:
    """What a person is to read in pull request `number` of the repository at `source`. Git fetches it into a
    bare repository, which has no folder of files, and which is gone again when this is done."""
    seen: dict[tuple[str, str], bool] = {}  # a file and a kind, and whether it is there as the change stands now
    with tempfile.TemporaryDirectory() as made:
        folder = Path(made)
        git(folder, "init", "--quiet", "--bare")
        git(folder, "fetch", "--quiet", source, "refs/heads/main:refs/heads/main",
            f"refs/pull/{number}/head:refs/heads/change")
        now = set(git(folder, "ls-tree", "-r", "--object-only", "change").stdout.split())
        brought = git(folder, "rev-list", "--objects", "--filter=object:type=blob", "--filter-provided-objects",
                      "change", "--not", "main").stdout
        for line in brought.split(b"\n"):
            blob, _, path = line.partition(b" ")
            if not blob:
                continue
            text = git(folder, "cat-file", "blob", blob.decode()).stdout.decode("utf-8", "replace")
            for kind, details in check_issue.details(text).items():
                if any(not for_examples(kind, one)
                       and git(folder, "grep", "--quiet", "-w", "-F", "-e", one, "main", check=False).returncode
                       for one in dict.fromkeys(details)):
                    there = path.decode("utf-8", "replace"), kind
                    seen[there] = seen.get(there, False) or blob in now
    return [{"path": path, "why": f"something that looks like {LIKE[kind]}"
             + ("" if still else ", in an earlier commit of this change")} for (path, kind), still in seen.items()]


def main() -> int:
    parser = argparse.ArgumentParser(description="Look through a pull request for what looks like a private detail.")
    parser.add_argument("number", type=int, metavar="N", help="the number of the pull request")
    parser.add_argument("--root", type=Path, default=HERE.parent)
    parser.add_argument("--github", action="store_true")
    args = parser.parse_args()
    try:
        found = look(git(args.root, "remote", "get-url", "origin").stdout.decode("utf-8").strip(), args.number)
    except (OSError, subprocess.CalledProcessError) as err:
        said = (getattr(err, "stderr", None) or b"").decode("utf-8", "replace").strip()
        print(json.dumps({"error": said or str(err)}))
        return 3
    print(json.dumps({"look": found}, indent=2))
    if args.github:
        for item in found:
            path = item["path"].replace("%", "%25").replace("\r", "%0D").replace(":", "%3A").replace(",", "%2C")
            print(f"::warning file={path}::This file holds {item['why']}. A person reads it before anything else.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
