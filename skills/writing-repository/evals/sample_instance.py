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
"""Build a sample personal instance of Centered with a writing repository beside it.

    python3 sample_instance.py DIRECTORY [--moved] [--done] [--site] [--published] [--photo] [--with SKILL]

Uses the sample instance built for the writing skill: a set-up instance with two
invented people, and the interests "poems" and "essays" with a piece each.
Beside it is the person's writing repository, DIRECTORY-writing, kept in
DIRECTORY-writing.git, which stands in for the private place it is sent to.
It has one page of theirs that the records know nothing of.

    --moved      their poems are kept there already: the words of the kiln are
                 in poems/the-kiln.md and no longer at the top of the repository
                 their records are in, the records name the writing repository,
                 with the person's word that it is private, and their
                 preference says that their poems are kept there
    --done       with that, the kiln is done, and has no notes left
    --site       with their poems kept there, a site is made from them, and the
                 records have its address
    --published  with both, the kiln is published
    --photo      with their poems kept there, the page of the kiln shows a photo,
                 and the photo's file says where it was taken
    --with       another skill the person uses. May be given more than once

The person uses writing-repository once their poems are kept there, and
writing-publishing once there is a site.

Nobody and nothing in it is real.

Prints the instance's path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import struct
import subprocess
import sys
import zlib
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[2]
BUILDER = SKILLS / "writing" / "evals" / "sample_instance.py"
MAKER = "skills/skill-maker/scripts/new_skill.py"
NAMES = "Rowan E. Hale, assisted by EF"
WREN = "---\ntitle: The wren by the bins\n---\n\nIt is a very small bird to be that angry.\n"
ABOUT = "---\nname: Poems\ntemplate: writing\nrepository: {kept}\nprivacy: attested\n{more}---\n"
SITE = "site: https://poems.example.invalid\n"
PAGE = "---\nname: the kiln\nstate: {state}\nwords: poems/the-kiln.md\n{more}---\n{notes}"
NOTES = "\n## Notes, not part of the piece\n\nit should end with the rain\n"
FILE = "---\ntitle: the kiln\n{more}---\n\n{words}"
PREF = """---
name: writing-user-pref
description: How this person wants their writing kept. Read with writing, always.
metadata:
  version: "0.1.0"
  centered-type: user
  centered-enhances: writing
---

# How they want their writing kept

- My poems live in my writing repo.
"""


def photo() -> bytes:
    """A made-up photo, one colour all over, with a place in its file as a phone writes it."""
    def part(kind: bytes, held: bytes) -> bytes:
        return struct.pack(">I", len(held)) + kind + held + struct.pack(">I", zlib.crc32(kind + held))

    place = b"".join(struct.pack("<HHI4s", *entry) for entry in (
        (1, 2, 2, b"N"), (2, 5, 3, struct.pack("<I", 80)), (3, 2, 2, b"W"), (4, 5, 3, struct.pack("<I", 104))))
    kept = b"II*\0" + struct.pack("<IHHHIII", 8, 1, 0x8825, 4, 1, 26, 0) + struct.pack("<H", 4) + place \
        + struct.pack("<I6I6I", 0, 51, 1, 30, 1, 0, 1, 0, 1, 7, 1, 0, 1)
    return b"\x89PNG\r\n\x1a\n" + part(b"IHDR", struct.pack(">IIBBBBB", 64, 48, 8, 2, 0, 0, 0)) + part(b"eXIf", kept) \
        + part(b"IDAT", zlib.compress((b"\0" + bytes((178, 92, 60)) * 64) * 48)) + part(b"IEND", b"")


def commit(folder: Path, said: str, date: str) -> None:
    env = {**os.environ, "GIT_AUTHOR_DATE": date, "GIT_COMMITTER_DATE": date, "GIT_AUTHOR_NAME": "Rowan E. Hale",
           "GIT_AUTHOR_EMAIL": "rowan@example.invalid", "GIT_COMMITTER_NAME": "Rowan E. Hale",
           "GIT_COMMITTER_EMAIL": "rowan@example.invalid"}
    subprocess.run(["git", "add", "-A"], cwd=folder, check=True, capture_output=True)
    subprocess.run(["git", "commit", "-q", "-m", said], cwd=folder, check=True, capture_output=True, env=env)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered with a writing repository beside it.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--moved", action="store_true", help="their poems are kept in the repository already")
    parser.add_argument("--done", action="store_true", help="with that, the kiln is done")
    parser.add_argument("--site", action="store_true", help="their poems have a site")
    parser.add_argument("--published", action="store_true", help="with both, the kiln is published")
    parser.add_argument("--photo", action="store_true", help="the page of the kiln shows a photo")
    parser.add_argument("--with", dest="more", metavar="SKILL", action="append", default=[],
                        help="another skill the person uses, as in the skill-updates builder")
    args = parser.parse_args()
    args.done, args.site = args.done or args.published, args.site or args.published
    args.moved = args.moved or args.done or args.site or args.photo

    used = ["writing-repository"] * args.moved + ["writing-publishing"] * args.site + args.more
    built = subprocess.run([sys.executable, str(BUILDER), str(args.directory), *(word for skill in used for word in ("--with", skill))],
                           capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    top = copy.parent
    kept, writing = top.with_name(f"{top.name}-writing.git"), top.with_name(f"{top.name}-writing")
    try:
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(kept)], check=True, capture_output=True)
        subprocess.run(["git", "clone", "-q", str(kept), str(writing)], check=True, capture_output=True)
        subprocess.run(["git", "symbolic-ref", "HEAD", "refs/heads/main"], cwd=writing, check=True)
        (writing / "essays").mkdir()
        (writing / "essays" / "the-wren.md").write_text(WREN, encoding="utf-8")
        commit(writing, "the wren", "2026-12-08T19:00:00-05:00")
        if args.moved:
            poems = copy / "records" / "interests" / "poems"
            words = (top / "Writing" / "Poems" / "the kiln.md").read_text(encoding="utf-8")
            (writing / "poems").mkdir()
            (writing / "poems" / "the-kiln.md").write_text(
                FILE.format(words=words, more="date: 2026-12-13\npublish: true\n" if args.published else "")
                + "\n![[kiln.png]]\n" * args.photo, encoding="utf-8")
            if args.photo:
                (writing / "poems" / "kiln.png").write_bytes(photo())
            commit(writing, f"poems: the kiln, moved here\n\n{NAMES}", "2026-12-12T18:00:00-05:00")
            shutil.rmtree(top / "Writing" / "Poems")
            (poems / "about.md").write_text(ABOUT.format(kept=kept, more=SITE if args.site else ""), encoding="utf-8")
            (poems / "pieces" / "the-kiln.md").write_text(
                PAGE.format(state="done" if args.done else "started", notes="" if args.done else NOTES,
                            more="published: 2026-12-13\n" if args.published else ""), encoding="utf-8")
            pref = copy / "skills" / "writing-user-pref"
            pref.mkdir(parents=True)
            (pref / "SKILL.md").write_text(PREF, encoding="utf-8")
            maker = top.with_name(f"{top.name}-plugin") / MAKER
            subprocess.run([sys.executable, str(maker), "register", "writing-user-pref"], cwd=copy, check=True,
                           capture_output=True, text=True)
            versions = [re.search(r'version: "([^"]+)"', (SKILLS / name / "SKILL.md").read_text(encoding="utf-8"))
                        for name in ("writing-repository", "writing")]
            commit(copy, "poems: keep the words in the writing repository\n\n"
                         f"Skill: writing-repository {versions[0].group(1)}\nSkill: writing {versions[1].group(1)}\n\n"
                         f"{NAMES}", "2026-12-12T18:05:00-05:00")
        subprocess.run(["git", "push", "-q", "-u", "origin", "main"], cwd=writing, check=True, capture_output=True)
        subprocess.run(["git", "push", "-q"], cwd=copy, check=True, capture_output=True)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
