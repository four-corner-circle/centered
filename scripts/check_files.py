#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
"""Check that every file in this repository is plain text.

Centered is plain text, so that every file can be read with ordinary
tools and every change can be seen in git. This script looks through
every file git tracks and reports any that is not one of these:

  - Markdown (.md), JSON (.json), JSON Lines (.jsonl) or Python (.py);
  - YAML (.yml) or the owners list (CODEOWNERS), only under .github/,
    for the settings GitHub reads there;
  - git's own list of what is never committed, .gitignore.

Each of them must be UTF-8 text with no NUL byte in it. A JSON file must
be valid JSON, and every line of a JSON Lines file a JSON object.

    check_files.py              check the repository this file is in
    check_files.py --root DIR   check the repository at DIR
    check_files.py --github     also print GitHub's error lines

It prints one JSON object. It names each file and why it was found, and
never prints what a file contains.

Exit codes:
    0  every file is plain text
    1  something was found; "found" lists it
    3  the repository could not be read
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

TEXT = {".md", ".json", ".jsonl", ".py"}
GITHUB_ONLY = {".yml"}
GITHUB_NAMES = {"CODEOWNERS"}
NAMES = {".gitignore"}


def tracked(root: Path) -> list[str]:
    out = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z"],
        capture_output=True, check=True,
    ).stdout.decode("utf-8", "surrogateescape")
    return [p for p in out.split("\0") if p]


def text_problem(path: str, data: bytes) -> str | None:
    """Why this file is not plain text of its kind, or None."""
    if b"\0" in data:
        return "it holds a NUL byte, so it is not plain text"
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return "it is not UTF-8 text"
    if path.endswith(".json"):
        try:
            json.loads(text)
        except ValueError as error:
            return f"it is not valid JSON: {error.msg}, on line {error.lineno}"
    elif path.endswith(".jsonl"):
        for number, line in enumerate(text.splitlines(), start=1):
            try:
                entry = json.loads(line)
            except ValueError:
                return f"line {number} is not valid JSON"
            if not isinstance(entry, dict):
                return f"line {number} is not a JSON object"
    return None


def name_problem(path: str) -> str | None:
    """Why a file of this name may not be kept where it is, or None."""
    name = path.rsplit("/", 1)[-1]
    suffix = "." + name.rsplit(".", 1)[-1] if "." in name.lstrip(".") else ""
    if suffix in TEXT or name in NAMES:
        return None
    if suffix in GITHUB_ONLY or name in GITHUB_NAMES:
        return None if path.startswith(".github/") else f"{name} belongs only under .github/, for the settings GitHub reads"
    return "Centered keeps only Markdown, JSON, JSON Lines and Python"


def check(root: Path) -> list[dict]:
    found = []
    for path in tracked(root):
        why = name_problem(path)
        if why is None:
            try:
                data = (root / path).read_bytes()
            except OSError:
                why = "it cannot be read"
            else:
                why = text_problem(path, data)
        if why:
            found.append({"path": path, "why": why})
    return found


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check that every file in this repository is plain text.",
    )
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--github", action="store_true")
    args = parser.parse_args()

    try:
        found = check(args.root)
    except (OSError, subprocess.CalledProcessError) as error:
        print(json.dumps({"ok": False, "error": f"the repository could not be read: {error}"}))
        return 3

    print(json.dumps({"ok": not found, "found": found}, ensure_ascii=False, indent=2))
    if args.github:
        for item in found:
            print(f"::error file={item['path']}::{item['why']}")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
