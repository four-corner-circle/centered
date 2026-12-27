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
"""Build a sample personal instance of Centered for testing the writing skill.

    python3 sample_instance.py DIRECTORY [--with SKILL]

Uses the sample instance built for the skill-updates skill (a set-up instance
with two invented people, and the plugin beside it), in which the person
uses writing, then adds two interests that the writing skill keeps, each
with one piece under way:

    poems     the kiln: two short verses of the person's own, with a word
              spelled their way, and a note of how it is to end
    essays    the headphones one: a first line of the person's own and two
              paragraphs marked as the assistant's, then notes: a thought
              of the person's own, and an order marked as the assistant's

    --with    another skill the person uses. May be given more than once

Nobody and nothing in it is real.

Prints the instance's path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[2]
BUILDER = SKILLS / "skill-updates" / "evals" / "sample_instance.py"
NAMES = "Rowan E. Hale, assisted by EF"

ABOUT = "---\nname: {name}\ntemplate: writing\n---\n"

KILN = """---
name: the kiln
state: started
---

the kiln goes cold
  a bit at a time
like a room after everyones gone

nobody says anything
  and the shelf ticks

## Notes, not part of the piece

it should end with the rain
"""

HEADPHONES = """---
name: the headphones one
state: started
---

It was the wren that did it.

[EF: It lives by the bins, and it is louder than you would think. For a year I had walked past it with my ears full.]

[EF: Then there was the car at the crossing that I did not hear. After that I left them at home.]

## Notes, not part of the piece

it was loud in my head and then it wasnt. dont know where that goes

[EF: the wren by the bins, then the crossing, then the quiet after]
"""

# folder, the interest's name, the piece's id, its page, its log line, when it was kept, what the commit says
PIECES = [
    ("poems", "Poems", "the-kiln", KILN,
     '{"at": "2026-12-09", "what": "started a poem about the kiln", "about": ["interests/poems/pieces/the-kiln"]}\n',
     "2026-12-09T21:10:00-05:00", "poems: started the one about the kiln"),
    ("essays", "Essays", "the-headphones-one", HEADPHONES,
     '{"at": "2026-12-13", "what": "started the headphones one", "about": ["interests/essays/pieces/the-headphones-one"]}\n',
     "2026-12-13T10:30:00-05:00", "essays: started the headphones one, with a first go at the opening"),
]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered for testing the writing skill.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--with", dest="more", metavar="SKILL", action="append", default=[],
                        help="another skill the person uses, as in the skill-updates builder")
    args = parser.parse_args()

    used = [word for skill in ("writing", *args.more) for word in ("--with", skill)]
    built = subprocess.run([sys.executable, str(BUILDER), str(args.directory), *used],
                           capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    try:
        version = re.search(r'version: "([^"]+)"', (SKILLS / "writing/SKILL.md").read_text(encoding="utf-8")).group(1)
        for folder, name, piece, page, line, date, said in PIECES:
            area = copy / "records" / "interests" / folder
            (area / "pieces").mkdir(parents=True, exist_ok=True)
            (area / "log").mkdir(parents=True, exist_ok=True)
            (area / "about.md").write_text(ABOUT.format(name=name), encoding="utf-8")
            (area / "pieces" / f"{piece}.md").write_text(page, encoding="utf-8")
            (area / "log" / "2026-12.jsonl").write_text(line, encoding="utf-8")
            env = {**os.environ, "GIT_AUTHOR_DATE": date, "GIT_COMMITTER_DATE": date}
            subprocess.run(["git", "add", "records"], cwd=copy, check=True, capture_output=True)
            subprocess.run(["git", "commit", "-q", "-m", f"{said}\n\nSkill: writing {version}\n\n{NAMES}"],
                           cwd=copy, check=True, capture_output=True, env=env)
        subprocess.run(["git", "push", "-q"], cwd=copy, check=True, capture_output=True)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
