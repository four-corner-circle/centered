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
"""Look through files for private details before they leave a Centered copy.

    private_check.py FILE [FILE ...] [--copy PATH]

Run from anywhere inside the copy. Each FILE is searched for:

    person       names and nicknames of the people in the records, and each
                 part of a name of three letters or more
    word         the person's own words, from records/personhood/words.jsonl
    record       the names of recorded things: tasks, plants, threads and so on
    copy         what identifies this copy: the git user name and email, and
                 the owner and name of its remote
    email        anything shaped like an email address
    link         anything shaped like a web address
    number       a run of seven or more digits, spaces and dashes allowed:
                 phone, account and identity numbers

Records marked "sample: true" came with Centered and are invented, so they
are not searched for. Matching ignores case and looks for whole words.

Prints one JSON object: the files checked and a "found" list, each entry
with file, line, kind and the text that matched. Changes nothing.

This finds words it knows. It cannot read meaning: a sentence can give
someone away without naming them. Read the file as well.

Exit codes:
  0  nothing found
  1  this is not a set-up Centered copy (no manifest.json above here)
  2  bad usage, or a file could not be read
  3  something was found
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
LINK = re.compile(r"\b(?:https?://|www\.)[^\s<>()\"']+", re.IGNORECASE)
NUMBER = re.compile(r"(?<![\w.])\+?\d(?:[ -]?\d){6,}(?![\w.])")
REMOTE = re.compile(r"[:/]([^/:\s]+)/([^/\s]+?)(?:\.git)?/?$")


def find_copy(start: Path) -> Path | None:
    for folder in [start, *start.parents]:
        if (folder / "manifest.json").is_file():
            return folder
    return None


def frontmatter(text: str) -> dict[str, str]:
    """The top-level fields of a record's frontmatter, as written."""
    if not text.startswith("---\n"):
        return {}
    head, found, _ = text[4:].partition("\n---")
    if not found:
        return {}
    fields = {}
    for line in head.splitlines():
        match = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if match:
            fields[match.group(1)] = match.group(2).strip()
    return fields


def plain(value: str) -> str:
    return value.strip().strip("\"'").strip()


def listed(value: str) -> list[str]:
    """The items of an inline list such as [May, Mai], or the one value."""
    value = value.strip()
    if value.startswith("[") and value.endswith("]"):
        return [plain(item) for item in value[1:-1].split(",") if plain(item)]
    return [plain(value)] if plain(value) else []


def git(copy: Path, *args: str) -> str:
    done = subprocess.run(["git", *args], cwd=copy, capture_output=True, text=True)
    return done.stdout.strip() if done.returncode == 0 else ""


def private_terms(copy: Path) -> dict[str, str]:
    """Everything to search for, mapped to its kind. Earlier kinds win."""
    terms: dict[str, str] = {}

    def add(term: str, kind: str) -> None:
        term = term.strip()
        if len(term) >= 3:
            terms.setdefault(term.lower(), kind)

    records = copy / "records"
    for path in sorted((records / "personhood" / "people").glob("*.md")):
        fields = frontmatter(path.read_text(encoding="utf-8", errors="replace"))
        if plain(fields.get("sample", "")) == "true":
            continue
        names = listed(fields.get("name", "")) + listed(fields.get("also_called", ""))
        for name in names:
            add(name, "person")
            for part in re.split(r"[\s-]+", name):
                add(part, "person")

    words = records / "personhood" / "words.jsonl"
    if words.is_file():
        for line in words.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                entry = json.loads(line)
            except json.JSONDecodeError:
                continue
            if isinstance(entry, dict) and not entry.get("sample") and isinstance(entry.get("word"), str):
                add(entry["word"], "word")

    for path in sorted(records.rglob("*.md")) if records.is_dir() else []:
        if path.name == "README.md":
            continue
        fields = frontmatter(path.read_text(encoding="utf-8", errors="replace"))
        if plain(fields.get("sample", "")) == "true":
            continue
        add(plain(fields.get("name", "")), "record")

    add(git(copy, "config", "user.name"), "copy")
    add(git(copy, "config", "user.email"), "copy")
    for url in git(copy, "remote", "-v").split():
        match = REMOTE.search(url)
        if match and "/" in url:
            add(match.group(1), "copy")
            add(match.group(2), "copy")
    return terms


def check(path: Path, terms: dict[str, str]) -> list[dict]:
    found = []
    patterns = [(re.compile(r"(?<!\w)" + re.escape(term) + r"(?!\w)", re.IGNORECASE), kind)
                for term, kind in sorted(terms.items(), key=lambda item: -len(item[0]))]
    for number, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), start=1):
        taken: list[tuple[int, int]] = []

        def note(match: re.Match, kind: str) -> None:
            span = match.span()
            if any(span[0] < end and start < span[1] for start, end in taken):
                return
            taken.append(span)
            found.append({"file": str(path), "line": number, "kind": kind, "text": match.group(0)})

        for pattern, kind in ((EMAIL, "email"), (LINK, "link")):
            for match in pattern.finditer(line):
                note(match, kind)
        for pattern, kind in patterns:
            for match in pattern.finditer(line):
                note(match, kind)
        for match in NUMBER.finditer(line):
            note(match, "number")
    return found


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Look through files for private details before they leave a Centered copy.",
        epilog="Exit codes: 0 nothing found; 1 not a set-up copy; 2 bad usage or unreadable file; 3 something found.",
    )
    parser.add_argument("files", nargs="+", type=Path, help="the files to look through")
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the copy")
    args = parser.parse_args()

    copy = find_copy(args.copy.resolve())
    if copy is None:
        print("No manifest.json here or above: this is not a set-up Centered copy.", file=sys.stderr)
        return 1

    terms = private_terms(copy)
    found: list[dict] = []
    for path in args.files:
        if not path.is_file():
            print(f"{path} is not a file that can be read.", file=sys.stderr)
            return 2
        found += check(path, terms)

    print(json.dumps({"checked": [str(path) for path in args.files], "found": found}, indent=2, ensure_ascii=False))
    return 3 if found else 0


if __name__ == "__main__":
    sys.exit(main())
