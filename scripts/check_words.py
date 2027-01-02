#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
"""Check Centered's words: "user", the names, EF, older names, and the platform's memory.

Centered supports a person. Its pages, skills and scripts say "the person",
or speak to them as "you". The word "user" is only for the kind of skill
that is a person's own: a user skill, `centered-type: user`, a name ending
in -user, AGENTS-user.md.

4C² (4CC when typing) is the company that makes the method and Centered. It
is never 4C2 or 4C^2, and a page may name those forms only to say they are
never used: "never 4C2 or 4C^2". The method is The 4C² Method, wherever it
stands in a sentence, and the system is the 4C² System. The company's name
in full, Four-Corner Circle, is kept for the domain name, for a name that a
computer reads (four-corner-circle), for the notice at the top of a
program, and for one place in each legal text, which says who 4C² is. The
plugin for Obsidian is 4C² Centered for Obsidian, never without its 4C².

Wherever people read it, 4C² Centered stands in full, every time: on a
page for people, in what setup says, in a form on GitHub, and in the
description of a skill, which an app shows. "Centered" by itself is the
usual name of a person's own system, once it is set up. A program, and what
a page says to the assistant alone, may say it too.

The assistant starts out as EF. Until the person gives it another name,
the line that ends every commit in their instance says "assisted by EF",
never "assisted by the assistant". A page may name that form, in quotes,
only to say it is never used.

A person's own Centered is called an instance. The programs, the page and
the label whose names said copy have new ones, and so has the first word of
a commit about the instance's own files. The older names are not used
again, except on the page that tells an instance already in use about it.

What Centered knows about a person is in their records. No skill has the
assistant look in the platform's own memory of them, or in past chats:
those are the person's and the platform's, and a directory of plugins
can refuse a plugin that reads them. A skill, or AGENTS.md, may name
either only to say so.

    check_words.py              check the repository this file is in
    check_words.py --github     also print GitHub's error lines

The names, EF and older names are looked for in every file git tracks,
apart from the license texts: pages, skills, scripts, tests and settings alike.
"user" is looked for in every .md and .py file; a test may hold another
system's wording on purpose. The platform's memory and past chats are
looked for in what an assistant follows: AGENTS.md, and every page of a
skill but its tests. For the names and EF, a sentence that a program
writes over two lines, as two pieces of a string or two lines of a
comment, is read as one, so a name split between them is found. What
stands in a block of code on a page is a program's, and may say Centered.
Prints one JSON object with a "found" list: path, line, the rule broken
("user", "name", "alone", "ef", "went" or "memory") and the words around
each place.

Exit codes:
    0  nothing found
    1  something was found; "found" lists where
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
    | user\.(name|email|useConfigOnly)  # git's own settings
    | git\s+user                 # the git user name
    | users\.noreply\.github    # the address GitHub gives an account
    """
)
# A name written wrongly: 4C2 or 4C^2, the company's name in full, the method or the system said another way, or the
# plugin for Obsidian without its 4C².
NAME = re.compile(r"""(?ix)
    (?<![\w^-])4C(?:2|\^2)(?![\w^])
    | \bfour[\s-]+corners?\s+circles?\b
    | \b(?:the\s+)?4C²\s+(?:method|system)\b
    | \bCentered\s+for\s+Obsidian\b
""")
# Where one may stand: saying which forms are never used, the three names as they are written, and a program's notice.
NEVER = re.compile(r"""(?x)
    \b(?:[Nn]ever|writing)\s+(?:writes\s+)?4C2\s+or\s+4C\^2
    | \bThe\s+4C²\s+Method\b
    | \b(?:[Tt]he\s+)?4C²\s+System\b
    | \b4C²\s+Centered\s+for\s+Obsidian\b
    | Copyright\ \(c\)\ 2026\ Four-Corner\ Circle\b
""")
# 4C² Centered without its 4C², where people read it: a page for them, a form, what setup says and what a skill is for.
ALONE = re.compile(r"(?<!4C²\s)\bCentered\b")
FOR_PEOPLE = re.compile(r"""(?x)
    (?!AGENTS|CLAUDE)[^/]+\.md | docs/[^/]+\.md | (?:records-sample|skills)/README\.md
    | skills/centered-setup/assets/(?:top-README\.md|interview\.json)
    | (?:skills|drafts)/[^/]+/SKILL\.md
    | \.github/(?:pull_request_template\.md|ISSUE_TEMPLATE/config\.yml)
""")
# What is in one of them and not for people: a block of code, a skill's page but for its description, and what the
# interview has for the assistant.
NOT_FOR_THEM = {
    ".md": re.compile(r"(?ms)^[ >]*```.*?^[ >]*```"),
    "SKILL.md": re.compile(r"(?m)^(?!description:).+$"),
    "interview.json": re.compile(r"""(?mx)^(?!\s*"\w+":).+$ | ^\s*"(?:about|before|do|do_to_the_end|from|is|kept_aside
                                      |look_first|not_sure|outside|they)":.*$"""),
}
# Where it may stand alone: the usual name of a person's own system, a list of our names, the plugin in Obsidian, the
# sentence on updates that skill-updates has, and the few that setup says of using it, as they were settled on.
USUAL = re.compile(r"""(?x)
    \\?"Centered\\?" | \b[Ii]t(?:'s|\s+is)\s+(?:called\s+)?Centered\b | \bcall\s+this\s+Centered\b | ,\s+or\s+Centered,
    | \bCentered's\s+updates\s+come\s+with\s+the\s+plugin\b
    | \bthis\s+system\s+is\s+called\s+Centered\b | `system_name`[^|\n]*\|\s*Centered\s*\|
    | \b(?:already\s+using|able\s+to\s+use|now\s+use)\s+Centered\b
""")
# The legal texts, each of which says once, in full, who 4C² is.
LEGAL = ("LICENSE.md", "docs/at-your-own-risk.md", "docs/contributor-agreement.md", "docs/privacy.md")
IN_FULL = "Four-Corner Circle (4C²)"
# The names line with no name for the assistant, which is EF from the start.
ASSISTANT = re.compile(r"\bassisted\s+by\s+the\s+assistant\b", re.IGNORECASE)
# Saying that form is never used.
NEVER_ASSISTANT = re.compile(r'never\s+"assisted\s+by\s+the\s+assistant"', re.IGNORECASE)
# Names from before a person's own Centered was called an instance.
WENT = re.compile(r"\b(?:setup|sync|sample)_copy\b|\bpersonal-copy\b|\bfrom-a-copy\b|(?<=[\"'`^])copy: (?=[a-z])")
# The one page that names them: what an instance already in use does about it.
TELLS_OF_THEM = "skills/centered-setup/references/moves/0.39.0.md"
# The platform's own memory of the person, and past chats.
MEMORY = re.compile(r"""(?ix)
    \b(?:past|previous)\s+(?:chats?|conversations?)\b
    | \b(?:chat|conversation)\s+history\b
    | \b(?:platform|app|assistant)['’]s\s+(?:own\s+)?memory\b
    | \bplatform\s+remembers\b
""")
# Saying that neither is looked in, or gone by.
NEVER_MEMORY = re.compile(r"""(?ix)
    \bnever\s+has\s+you\s+look\s+in\s+the\s+platform's\s+memory\s+or\s+in\s+past\s+chats
    | \bleave\s+the\s+platform's\s+own\s+memory\s+alone,?\**\s+and\s+past\s+chats
    | \bmemory\s+or\s+past\s+chats\s+as\s+fact,\s+rather\s+than
""")
NOWHERE = re.compile(r"(?!)")  # a rule with no place where the words may stand
# Where a program's sentence goes on to its next line: between two pieces of a string, or where a comment goes on.
SEAM = re.compile(r"""["'][ \t]*\n[ \t]*[bfruBFRU]{0,2}["']|^[ \t]*#+""", re.MULTILINE)
SKIP = ("LICENSES/", "scripts/check_words.py")
# The files "user" is looked for in.
PAGES_AND_SCRIPTS = (".md", ".py")
# The pages an assistant follows, which the platform's memory is looked for in.
FOLLOWED = re.compile(r"AGENTS\.md|skills/(?!.*/evals/).*\.md")
MESSAGES = {
    "user": 'Say "the person" or "you", not "user". "User" is only for the kind of skill.',
    "name": "Write 4C² (or 4CC) for the company, never 4C2 or 4C^2 or its name in full, The 4C² Method for the "
            "method, 4C² System for the system, and 4C² Centered for Obsidian for the plugin for Obsidian.",
    "alone": "Write 4C² Centered in full wherever people read it. Centered by itself is only the usual name of a "
             "person's own system.",
    "ef": 'The assistant starts out as EF: write "assisted by EF", never "assisted by the assistant".',
    "went": "A person's own Centered is an instance: setup_instance.py, sync_instance.py, sample_instance.py, "
            "docs/personal-instance.md, the label from-an-instance, and a commit that begins with instance.",
    "memory": "What Centered knows is in the records: no skill looks in the platform's memory or in past chats.",
}


def main() -> int:
    parser = argparse.ArgumentParser(description='Check that Centered never calls a person a "user", '
                                                 "that the names are written right, that EF is EF, "
                                                 "and that no skill looks in the platform's memory or past chats.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--github", action="store_true")
    args = parser.parse_args()
    try:
        out = subprocess.run(["git", "-C", str(args.root), "ls-files", "-z"], capture_output=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError) as err:
        print(json.dumps({"error": str(err)}))
        return 3

    found = []
    for path in sorted(p for p in out.decode("utf-8", "replace").split("\0") if p):
        if path.startswith(SKIP):
            continue
        try:
            text = (args.root / path).read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        whole = text  # what the names and EF are looked for in: a program's sentence on two lines is read as one
        if path.endswith(".py"):  # what parts the two lines is blanked, so that every place keeps its line
            whole = SEAM.sub(lambda seam: re.sub(r"[^\n]", " ", seam.group()), text)
        for_people = text
        for ending, others in NOT_FOR_THEM.items():
            if path.endswith(ending):
                for_people = others.sub(lambda part: re.sub(r"[^\n]", " ", part.group()), for_people)
        rules = [("name", NAME, NEVER), ("ef", ASSISTANT, NEVER_ASSISTANT)]
        if FOR_PEOPLE.fullmatch(path):
            rules.append(("alone", ALONE, USUAL))
        if path != TELLS_OF_THEM:
            rules.append(("went", WENT, NOWHERE))
        if path.endswith(PAGES_AND_SCRIPTS):
            rules.insert(0, ("user", WORD, KIND))
        if FOLLOWED.fullmatch(path):
            rules.append(("memory", MEMORY, NEVER_MEMORY))
        for rule, pattern, exceptions in rules:
            read = whole if rule in ("name", "ef") else for_people if rule == "alone" else text
            allowed = [m.span() for m in exceptions.finditer(read)]
            if rule == "name" and path in LEGAL and IN_FULL in text:
                allowed.append((text.index(IN_FULL), text.index(IN_FULL) + len(IN_FULL)))
            for match in pattern.finditer(read):
                if any(a <= match.start() < b for a, b in allowed):
                    continue
                around = " ".join(read[max(0, match.start() - 40): match.end() + 30].split())
                found.append({"path": path, "line": text.count("\n", 0, match.start()) + 1,
                              "rule": rule, "words": around})

    print(json.dumps({"found": found}, indent=2, ensure_ascii=False))
    if args.github:
        for item in found:
            print(f"::error file={item['path']},line={item['line']}::{MESSAGES[item['rule']]}")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
