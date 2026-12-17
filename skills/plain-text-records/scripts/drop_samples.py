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
"""Remove the sample records that came with Centered from a personal copy.

Run from anywhere inside a set-up personal copy.

    drop_samples.py          remove every sample record
    drop_samples.py --check  say what would be removed; change nothing

A sample record is one that is marked: a Markdown file under records/ whose
frontmatter has "sample: true", or a line in a .jsonl file under records/
that has "sample": true. Marked files are deleted. Marked lines are taken
out, and a .jsonl file left with no lines is deleted. records/README.md is
deleted if it is still the page that introduces the samples. The sample
improvement report, reports/improvement/sample.json, is deleted if it is
still marked "sample": true. Folders left empty are removed.

Nothing that is not marked is changed. If a record of the person's own
points at a sample record that is going, it is left as it is and listed
under "still_pointing", so that the person can be told.

The script changes only records/. It makes no commits, so the history keeps
the samples and one commit can bring them back.

One JSON object is printed to standard output. Messages go to standard error.

Exit codes:
  0  done ("files" and "lines" say how much was removed; both 0 if there
     were no samples)
  1  this is not a set-up personal copy (no manifest.json). The samples in
     Centered itself are never removed.
  2  bad usage
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

MARKED_THING = re.compile(r"^sample:\s*true\s*$", re.MULTILINE)
SAMPLES_PAGE = "# Sample records"


def find_copy(start: Path) -> Path | None:
    for folder in [start, *start.parents]:
        if (folder / "manifest.json").is_file():
            return folder
    return None


def frontmatter(text: str) -> str:
    if not text.startswith("---"):
        return ""
    end = text.find("\n---", 3)
    return text[3:end] if end != -1 else ""


def is_sample_line(line: str) -> bool:
    try:
        return json.loads(line).get("sample") is True
    except (ValueError, AttributeError):
        return False


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Remove the sample records that came with Centered from a personal copy.",
        epilog=__doc__.split("Exit codes:")[1].join(["Exit codes:", ""]),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--check", action="store_true", help="say what would be removed; change nothing")
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the copy")
    args = parser.parse_args()

    copy = find_copy(args.copy.resolve())
    if copy is None:
        print("No manifest.json found: this is not a set-up personal copy.", file=sys.stderr)
        return 1
    records = copy / "records"

    things: list[Path] = []
    logs: dict[Path, list[str]] = {}
    lines_out = 0
    kept_text: dict[Path, str] = {}
    for path in sorted(records.rglob("*")) if records.is_dir() else []:
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if path.suffix == ".md":
            if MARKED_THING.search(frontmatter(text)):
                things.append(path)
            elif path == records / "README.md" and text.lstrip().startswith(SAMPLES_PAGE):
                things.append(path)
            else:
                kept_text[path] = text
        elif path.suffix == ".jsonl":
            lines = text.splitlines()
            keep = [line for line in lines if not is_sample_line(line)]
            if len(keep) != len(lines):
                logs[path] = keep
                lines_out += len(lines) - len(keep)
            kept_text[path] = "\n".join(keep)

    report = copy / "reports" / "improvement" / "sample.json"
    try:
        sample_report = report.is_file() and json.loads(report.read_text(encoding="utf-8")).get("sample") is True
    except (ValueError, AttributeError):
        sample_report = False

    going = {p.relative_to(records).with_suffix("").as_posix() for p in things if p.suffix == ".md"}
    still_pointing = sorted(
        {
            path.relative_to(copy).as_posix()
            for path, text in kept_text.items()
            for link in going
            if re.search(r"(?<![\w/-])" + re.escape(link) + r"(?![\w/-])", text)
        }
    )

    if not args.check:
        for path in things:
            path.unlink()
        if sample_report:
            report.unlink()
            for folder in (report.parent, report.parent.parent):
                if not any(folder.iterdir()):
                    folder.rmdir()
        for path, keep in logs.items():
            if keep:
                path.write_text("\n".join(keep) + "\n", encoding="utf-8")
            else:
                path.unlink()
        if records.is_dir():
            for folder in sorted((p for p in records.rglob("*") if p.is_dir()), reverse=True):
                if not any(folder.iterdir()):
                    folder.rmdir()

    print(
        json.dumps(
            {
                "checked_only": args.check,
                "files": len(things) + (1 if sample_report else 0),
                "lines": lines_out,
                "still_pointing": still_pointing,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
