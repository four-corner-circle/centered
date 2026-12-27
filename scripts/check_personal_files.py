#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
"""Check that nothing from a person's own instance is in this repository.

A personal instance of Centered holds private records. This repository is
public and must never receive them. This script looks through every file
git tracks and reports anything that belongs only in a personal instance:

  - anything under .centered/, the hidden folder that holds a person's
    instance, or under records/, where instances kept their records before:
    Centered's .gitignore leaves both folders out, so one is there only
    if something was added on purpose;
  - a file under records-sample/ that is not one of the invented samples
    (a sample is marked: "sample: true" in a Markdown file's frontmatter,
    or "sample": true on every line of a .jsonl file);
  - the pages a set-up or tried instance has: manifest.json, settings.md,
    AGENTS-user.md, trying.md, at the top of the repository as instances
    kept them before;
  - anything under reports/, outbox/ or set-aside/;
  - a person's own skill: one marked "centered-type: user", or in a folder
    whose name ends in -user or -user-pref;
  - the commands an instance writes from its list of skills, so that each can be
    called by its name: anything under .claude/commands/centered/ or
    .agents/skills/.

For a pull request it also looks at what each commit brought. Every commit
of a change goes into this repository's history with it, and the history is
public, so a file that a later commit takes out again is there for good.
What becomes of such a change is for a maintainer to decide, as
docs/issues.md says. A file that is still there is judged as it stands now:
a sample that was given its mark later is a sample.

    check_personal_files.py              check the repository this file is in
    check_personal_files.py --root DIR   check the repository at DIR
    check_personal_files.py --github     also print GitHub's error lines
    check_personal_files.py --change N   check pull request N, as GitHub holds
                                         it. It is read from git: none of its
                                         files is put in a folder, where
                                         something could run it

It prints one JSON object. It names each file and why it was found, with the
commit that brought it when a later one takes it out, and never prints what
a file contains.

Exit codes:
    0  nothing personal was found
    1  something was found; "found" lists it
    3  the repository, or the pull request, could not be read
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Callable

COPY = ".centered"  # the one folder, at the top of a person's repository, that holds their instance
TOP_PAGES = {"manifest.json", "settings.md", "AGENTS-user.md", "trying.md"}
TOP_FOLDERS = {"reports", "outbox", "set-aside"}
COMMAND_FOLDERS = (".claude/commands/centered/", ".agents/skills/")
SAMPLES = "records-sample"
SAMPLES_PAGES = {"records-sample/README.md"}
FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---\s*$", re.DOTALL | re.MULTILINE)
MARKED = re.compile(r"^sample:\s*true\s*$", re.MULTILINE)
USER_TYPE = re.compile(r"^\s+centered-type:\s*[\"']?user[\"']?\s*$", re.MULTILINE)

WHY = {
    "copy": "a file in the folder that holds a person's own instance",
    "own-record": "a record, kept where only a personal instance keeps records",
    "record": "a record that is not one of the invented samples",
    "record-kind": "a file under records-sample/ that is not Markdown or JSON Lines",
    "top-page": "a page that only a personal instance has",
    "top-folder": "a file in a folder that only a personal instance has",
    "own-skill": "a person's own skill",
    "command": "a command a personal instance writes from its own list of skills",
}


def git(root: Path, *args: str, check: bool = True) -> bytes:
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, check=check).stdout


def names(listed: bytes) -> list[str]:
    return [p for p in listed.decode("utf-8", "surrogateescape").split("\0") if p]


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def is_sample_page(text: str) -> bool:
    front = FRONTMATTER.search(text)
    return bool(front and MARKED.search(front.group(1)))


def is_sample_lines(text: str) -> bool:
    lines = [line for line in text.splitlines() if line.strip()]
    if not lines:
        return False
    for line in lines:
        try:
            if json.loads(line).get("sample") is not True:
                return False
        except (ValueError, AttributeError):
            return False
    return True


def check(paths: list[str], text: Callable[[str], str]) -> list[dict]:
    """What is found among `paths`. `text` gives what a file says, for those whose name does not settle it."""
    found = []

    def add(path: str, why: str) -> None:
        found.append({"path": path, "why": WHY[why]})

    for path in paths:
        parts = path.split("/")
        if parts[0] == COPY:
            add(path, "copy")
        elif len(parts) == 1 and path in TOP_PAGES:
            add(path, "top-page")
        elif parts[0] in TOP_FOLDERS:
            add(path, "top-folder")
        elif parts[0] == "records":
            add(path, "own-record")
        elif parts[0] == SAMPLES and path not in SAMPLES_PAGES:
            if path.endswith(".md"):
                if not is_sample_page(text(path)):
                    add(path, "record")
            elif path.endswith(".jsonl"):
                if not is_sample_lines(text(path)):
                    add(path, "record")
            else:
                add(path, "record-kind")
        elif path.startswith(COMMAND_FOLDERS):
            add(path, "command")
        elif any(p.endswith(("-user", "-user-pref")) for p in parts[:-1]):
            add(path, "own-skill")
        elif parts[-1] == "SKILL.md":
            front = FRONTMATTER.search(text(path))
            if front and USER_TYPE.search(front.group(1)):
                add(path, "own-skill")
    return found


def check_repository(root: Path) -> list[dict]:
    return check(names(git(root, "ls-files", "-z")), lambda path: read(root / path))


def check_change(root: Path, number: int) -> list[dict]:
    """The same for a pull request, from where the repository at `root` was cloned: what it holds as it stands,
    and what one of its commits brought and a later one takes out. Git fetches it into a bare repository, which
    has no folder of files, and which is gone again when this is done."""
    source = git(root, "remote", "get-url", "origin").decode("utf-8").strip()
    with tempfile.TemporaryDirectory() as folder:
        bare = Path(folder)

        def look(paths: list[str], commit: str) -> list[dict]:
            def text(path: str) -> str:
                said = git(bare, "cat-file", "blob", f"{commit}:{path}", check=False)
                return said.decode("utf-8", "replace").replace("\r\n", "\n").replace("\r", "\n")  # as read() gives it
            return check(paths, text)

        git(bare, "init", "--quiet", "--bare")
        git(bare, "fetch", "--quiet", source, "refs/heads/main:refs/heads/main",
            f"refs/pull/{number}/head:refs/heads/change")
        now = names(git(bare, "ls-tree", "-r", "-z", "--name-only", "change"))
        found, seen = look(now, "change"), set(now)
        for commit in git(bare, "rev-list", "change", "--not", "main").decode("ascii").split():
            brought = names(git(bare, "diff-tree", "--root", "-c", "-r", "-z", "--no-commit-id", "--name-only",
                                "--no-renames", "--diff-filter=d", commit))
            gone = look([path for path in brought if path not in seen], commit)
            found += [{**item, "commit": commit[:10]} for item in gone]
            seen.update(item["path"] for item in gone)
        return found


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check that nothing from a person's own instance is in this repository.",
    )
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--github", action="store_true")
    parser.add_argument("--change", type=int, metavar="N", help="check pull request N, as GitHub holds it")
    args = parser.parse_args()

    try:
        found = check_change(args.root, args.change) if args.change else check_repository(args.root)
    except (OSError, subprocess.CalledProcessError) as err:
        said = (getattr(err, "stderr", None) or b"").decode("utf-8", "replace").strip()
        print(json.dumps({"error": said or str(err)}))
        return 3

    print(json.dumps({"found": found}, indent=2))
    if args.github:
        for item in found:
            path = item["path"].encode("utf-8", "replace").decode("utf-8")
            for sign in "%\r\n:,":  # GitHub would read these as part of its own line
                path = path.replace(sign, f"%{ord(sign):02X}")
            if "commit" in item:
                print(f"::warning file={path}::This looks like {item['why']}. Commit {item['commit']} brought it, and a "
                      "later one takes it out. It is still in the history, so a person decides what becomes of this.")
            else:
                print(f"::error file={path}::This looks like {item['why']}. "
                      "It belongs only in a private instance and cannot be accepted here.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
