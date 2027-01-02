#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
"""Check that every file in this repository is plain text, but for the logo.

Centered is plain text, so that every file can be read with ordinary
tools and every change can be seen in git. This script looks through
every file git tracks and reports any that is not one of these:

  - Markdown (.md), JSON (.json), JSON Lines (.jsonl) or Python (.py);
  - YAML (.yml) or the owners list (CODEOWNERS), only under .github/,
    for the settings GitHub reads there;
  - git's own .gitignore, for what is never committed, and
    .gitattributes, for how lines end.

Each of them must be UTF-8 text with no NUL byte in it. A JSON file must
be valid JSON, and every line of a JSON Lines file a JSON object. Such a
line ends at a line feed and nowhere else, and a script of a skill that
reads a log must take it so.

The one exception is the 4C² logo, which is not text: the images in
docs/images/ named 4cc-, then logo or favicon, then black, white, light
or dark, then the size, such as docs/images/4cc-logo-black-512.png, and
the plugin's icon, .claude-plugin/icon.png. Each must be a whole, square
PNG image and nothing more: no text, dates or other notes kept inside
it, and nothing after its end.

It also sees that .gitattributes has git end every line the same way on
every computer. A skill whose lines end another way does not match its
fingerprint in the catalog.

    check_files.py              check the repository this file is in
    check_files.py --root DIR   check the repository at DIR
    check_files.py --github     also print GitHub's error lines

It prints one JSON object. It names each file and why it was found, and
never prints what a file contains.

Exit codes:
    0  every file is plain text, or the logo
    1  something was found; "found" lists it
    3  the repository could not be read
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import subprocess
import sys
import zlib
from pathlib import Path

TEXT = {".md", ".json", ".jsonl", ".py"}
GITHUB_ONLY = {".yml"}
GITHUB_NAMES = {"CODEOWNERS"}
NAMES = {".gitignore", ".gitattributes"}
LOGO = re.compile(r"docs/images/4cc-(?:logo|favicon)-(?:black|white|light|dark)-[1-9][0-9]*\.png")
ICON = ".claude-plugin/icon.png"
PNG = b"\x89PNG\r\n\x1a\n"
READS_LOGS = re.compile(r"skills/[^/]+/scripts/[^/]+\.py")
# What an image needs to be drawn as it was made. Text, dates, camera
# details and anything an app adds of its own are none of these.
DRAWN = {b"IHDR", b"PLTE", b"tRNS", b"bKGD", b"pHYs", b"sRGB", b"gAMA", b"cHRM", b"IDAT", b"IEND"}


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
        for number, line in enumerate(text.removesuffix("\n").split("\n") if text else [], start=1):
            try:
                entry = json.loads(line)
            except ValueError:
                return f"line {number} is not valid JSON"
            if not isinstance(entry, dict):
                return f"line {number} is not a JSON object"
    elif READS_LOGS.fullmatch(path):
        return log_problem(text)
    return None


def log_problem(text: str) -> str | None:
    """Where a script cuts a log in the middle of a line, or None. splitlines()
    also ends a line at characters that JSON leaves in one as they are, as
    text pasted from another app may hold."""
    def names(node: ast.AST, name: str) -> bool:
        return any(isinstance(each, ast.Attribute) and each.attr == name for each in ast.walk(node))

    try:
        tree = ast.parse(text)
    except SyntaxError as error:
        return f"it is not valid Python, on line {error.lineno}"
    for node in ast.walk(tree):
        if isinstance(node, ast.For) and names(node.iter, "splitlines") and any(names(each, "loads") for each in node.body):
            return f'it cuts the lines of a log with splitlines(), on line {node.lineno}: split("\\n") keeps each whole'
    return None


def image_problem(data: bytes) -> str | None:
    """Why this is not a whole, square PNG image and nothing more, or None."""
    if not data.startswith(PNG):
        return "it is not a PNG image"
    at, kinds, size = len(PNG), [], None
    while at < len(data) and (not kinds or kinds[-1] != b"IEND"):
        length = int.from_bytes(data[at:at + 4], "big")
        kind, body = data[at + 4:at + 8], data[at + 8:at + 8 + length]
        check = data[at + 8 + length:at + 12 + length]
        if len(body) != length or len(check) != 4:
            return "the image is cut short"
        if zlib.crc32(kind + body) != int.from_bytes(check, "big"):
            return "the image is damaged"
        if kind not in DRAWN:
            return f"it keeps a {kind.decode('ascii', 'replace')} part, which an image does not need to be drawn"
        if kind == b"IHDR" and length >= 8:
            size = (int.from_bytes(body[0:4], "big"), int.from_bytes(body[4:8], "big"))
        kinds.append(kind)
        at += 12 + length
    if not kinds or kinds[0] != b"IHDR" or size is None:
        return "it does not begin as a PNG image does"
    if kinds[-1] != b"IEND":
        return "the image is cut short"
    if at != len(data):
        return "something follows the end of the image"
    if size[0] != size[1]:
        return f"the image is {size[0]} by {size[1]} pixels, not square"
    return None


def name_problem(path: str) -> str | None:
    """Why a file of this name may not be kept where it is, or None."""
    name = path.rsplit("/", 1)[-1]
    suffix = "." + name.rsplit(".", 1)[-1] if "." in name.lstrip(".") else ""
    if suffix in TEXT or name in NAMES:
        return None
    if suffix in GITHUB_ONLY or name in GITHUB_NAMES:
        return None if path.startswith(".github/") else f"{name} belongs only under .github/, for the settings GitHub reads"
    return "Centered keeps only Markdown, JSON, JSON Lines and Python, and the 4C² logo"


def check(root: Path) -> list[dict]:
    found = []
    for path in tracked(root):
        logo = bool(LOGO.fullmatch(path)) or path == ICON
        why = None if logo else name_problem(path)
        if why is None:
            try:
                data = (root / path).read_bytes()
            except OSError:
                why = "it cannot be read"
            else:
                why = image_problem(data) if logo else text_problem(path, data)
        if why:
            found.append({"path": path, "why": why})
    ends = subprocess.run(["git", "-C", str(root), "ls-files", "--eol"], capture_output=True, check=True).stdout
    if any(line.startswith(b"i/lf") and b"eol=lf" not in line for line in ends.splitlines()):
        found.append({"path": ".gitattributes", "why": "it does not have git end every line the same way, so a skill "
                                                       "may not match its fingerprint in the catalog"})
    return found


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check that every file in this repository is plain text, but for the logo.",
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
