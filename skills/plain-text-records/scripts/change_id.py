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
"""Give a record a new id, or point everything at one record instead of another.

    change_id.py rename OLD NEW    the record OLD becomes NEW: its file is
                                   moved, and every link to it follows
    change_id.py merge FROM INTO   every link to FROM now points at INTO.
                                   FROM's file is left for you to fold into
                                   INTO and then delete, in the same commit
    change_id.py find ID           list what links to ID; change nothing

An id is given as a link: its path under records/ without ".md", such as
personhood/people/sam-garden-club. NEW may be the new last part alone
(sam-whitfield). A rename stays in the same folder.

A link is rewritten wherever it stands as a whole: in frontmatter, in the
lines of a .jsonl or .json file, and as a relative Markdown link in the
body of another record. sam-garden is never mistaken for sam-garden-club.

Run from anywhere inside the instance. Makes no commit. Prints one JSON object:
"changed" lists the files rewritten or moved, and "left" lists anything
that still names the old id, which should be empty.

Exit codes:
  0  done, or nothing links to it
  1  this is not a Centered instance with records/
  2  refused: see the message on standard error. Nothing was changed
  3  done, but "left" is not empty
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

ID = r"[a-z0-9]+(?:-[a-z0-9]+)*"
LINK = re.compile(rf"^(?:personhood|interests)(?:/{ID})+$")
TEXT = {".md", ".json", ".jsonl"}
RELATIVE = re.compile(r"\]\(([^)\s#]+\.md)(#[^)]*)?\)")


LIST = re.compile(r"\[[^\[\]\n]*\]")


def once(match: re.Match, link: str) -> str:
    """A list that now names the same record twice names it once."""
    parts, kept, seen = match.group(0)[1:-1].split(","), [], False
    for part in parts:
        if part.strip().strip("\"'") == link:
            if seen:
                continue
            seen = True
        kept.append(part)
    if len(kept) == len(parts):
        return match.group(0)
    kept[0] = kept[0].lstrip() if kept[0] is not parts[0] else kept[0]
    return "[" + ",".join(kept) + "]"


def find_records(start: Path) -> Path | None:
    """The records of the instance a folder is in or holds. A person's instance is
    one hidden folder, .centered, at the top of a repository of theirs."""
    for folder in [start, *start.parents]:
        for records in (folder / ".centered" / "records", folder / "records"):
            if records.is_dir():
                return records
    return None


def whole(link: str) -> re.Pattern:
    return re.compile(rf"(?<![\w/.-]){re.escape(link)}(?![\w/-]|\.md)")


def rewrite(records: Path, old: str, new: str | None) -> tuple[list[str], list[str]]:
    """Point every link to old at new. With no new, only look. Returns the
    files that hold such a link, and those that changed."""
    pattern, holds, changed = whole(old), [], []
    old_file = (records / (old + ".md")).resolve()
    for path in sorted(records.rglob("*")):
        if not path.is_file() or path.suffix not in TEXT:
            continue
        text = path.read_text(encoding="utf-8", errors="surrogateescape")  # what is not in UTF-8 stays as it is
        found = bool(pattern.search(text))
        out = pattern.sub(new, text) if new else text
        if new and out != text:
            out = LIST.sub(lambda m: once(m, new), out)

        def relative(match: re.Match) -> str:
            nonlocal found
            target = (path.parent / match.group(1)).resolve()
            if target != old_file or path.resolve() == old_file:
                return match.group(0)
            found = True
            if not new:
                return match.group(0)
            to = os.path.relpath(records / (new + ".md"), path.parent).replace(os.sep, "/")
            return f"]({to}{match.group(2) or ''})"

        out = RELATIVE.sub(relative, out)
        if found:
            holds.append(path.relative_to(records.parent).as_posix())
        if out != text:
            path.write_text(out, encoding="utf-8", errors="surrogateescape")
            changed.append(path.relative_to(records.parent).as_posix())
    return holds, changed


def main() -> int:
    parser = argparse.ArgumentParser(description="Give a record a new id, or merge the links of two records.")
    parser.add_argument("action", choices=["rename", "merge", "find"])
    parser.add_argument("ids", nargs="+")
    parser.add_argument("--copy", type=Path, default=Path.cwd())
    args = parser.parse_args()

    records = find_records(args.copy.resolve())
    if records is None:
        print("No Centered instance with records/ here.", file=sys.stderr)
        return 1
    if len(args.ids) != (1 if args.action == "find" else 2):
        print(f"{args.action} takes {'one id' if args.action == 'find' else 'two ids'}.", file=sys.stderr)
        return 2

    old = args.ids[0].removesuffix(".md").removeprefix("records/")
    if not LINK.match(old):
        print(f"{old} is not a link to a record, such as personhood/people/sam-garden-club.", file=sys.stderr)
        return 2
    if args.action == "find":
        print(json.dumps({"id": old, "linked_from": rewrite(records, old, None)[0]}, indent=2))
        return 0

    new = args.ids[1].removesuffix(".md").removeprefix("records/")
    if "/" not in new:
        new = old.rsplit("/", 1)[0] + "/" + new
    if not LINK.match(new) or new == old:
        print(f"{new} is not a usable id: lowercase letters, numbers and hyphens, and not the same as the old one.", file=sys.stderr)
        return 2
    old_file, new_file = records / (old + ".md"), records / (new + ".md")
    if not old_file.is_file():
        print(f"There is no record {old}. Nothing was changed.", file=sys.stderr)
        return 2

    if args.action == "rename":
        if old.rsplit("/", 1)[0] != new.rsplit("/", 1)[0]:
            print("A rename stays in the same folder. Nothing was changed.", file=sys.stderr)
            return 2
        if new_file.exists():
            print(f"{new} is already a record. If they are the same thing, use merge. Nothing was changed.", file=sys.stderr)
            return 2
        _, changed = rewrite(records, old, new)
        old_file.rename(new_file)
        moved = {"from": f"records/{old}.md", "to": f"records/{new}.md"}
        changed = sorted({moved["to"] if c == moved["from"] else c for c in changed} | {moved["to"]})
        result = {"renamed": moved, "changed": changed}
    else:
        if not new_file.is_file():
            print(f"There is no record {new} to merge into. Nothing was changed.", file=sys.stderr)
            return 2
        _, changed = rewrite(records, old, new)
        result = {"merged": {"from": old, "into": new}, "changed": changed,
                  "fold": f"records/{old}.md", "into": f"records/{new}.md"}

    left = [p for p in rewrite(records, old, None)[0] if p != f"records/{old}.md"]
    result["left"] = left
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 3 if left else 0


if __name__ == "__main__":
    sys.exit(main())
