#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
"""Try the check on what arrives, scripts/check_issue.py, on made-up texts,
and the two that read a pull request's files on made-up changes: the look
for private details, scripts/check_private_details.py, and the check for
personal files, scripts/check_personal_files.py.

The check reads every issue, comment and pull request description as it
arrives here, and holds back a text that looks like it has a private
detail in it. The look says which file of a pull request a person should
read first, for the same reason, and the check for personal files says what
belongs only in someone's own instance. They guard what people send, so
they are tried here on every change, on texts, events and changes made up
for the purpose. Nothing is sent anywhere, and GitHub is asked nothing.

What is tried:

- each kind of private detail is found and counted: an email address, a
  long number and a street address;
- a number written with dots, brackets or a stroke is found as one
  written with spaces is;
- what only looks like one is passed: 4C²'s own address, a
  date, however it is written, years, a time, a version, and the id of
  an offered skill;
- the SSH address of a git remote is not taken for an email address, as
  a host gives it for a clone or written after ssh://; while a mailbox
  called git with no path after it, a longer name that ends in git, and
  a real address beside a remote, in its path, or where its host should
  be, are all still found. So is a remote with no path after its host,
  and one begun with a capital letter: the check holds back when unsure;
- a new issue or a comment with a private detail in it is held back,
  whoever wrote it, and one with only the SSH address of a git remote is
  not;
- the edit by which one of the people the owners file names puts a held
  text back is not read: the text of an issue, of a pull request or of a
  comment, or a title. Put back by anyone else, it is held again, and so
  is every other edit, theirs included;
- a title is read while its text is held back as well: given a private
  detail then, it is held back too;
- what arrives from someone else, or from anyone's instance, gets the
  label that says it is new, and what one of the people the owners file
  names opens here does not. The table of labels in docs/issues.md has
  a row for that label, so the page and the check name it alike;
- a file of a pull request with one of the three in it is named, also when
  a later commit takes it out again, and what it says is not repeated. An
  address or a number that is kept for examples is passed, and so is one
  that is on main already;
- a file of someone's own instance is found in a pull request, also when a
  later commit takes it out again, and then with the commit that brought
  it. A file that was put right where it stands is passed, and so is what
  main had once.

    check_arriving.py            try them
    check_arriving.py --github   also print GitHub's error lines

Prints one JSON object with a "found" list: what was tried, what was made
of it, and what should have been made of it. The made-up addresses are
at example.org, a name kept for examples, which belongs to nobody, or at
one that cannot be. The people are made up too: for the trial the check
is given an owners file of its own, so it does not matter who looks after
Centered.

Exit codes:
    0  every text, event and change was read as it should be
    1  one was not; "found" lists which
    3  the check, or the look, could not be loaded or run
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent

# What kinds() should make of a text: (what is tried, the text, the kinds and how many of each).
TEXTS = (
    # Each kind is found, and counted.
    ("an email address", "Write to sam.rivera@example.org about it.", {"email": 1}),
    ("two email addresses", "From sam.rivera@example.org to maya.okafor@example.org.", {"email": 2}),
    ("a long number", "Call 020 7946 0958 after six.", {"number": 1}),
    ("numbers written with dots", "Call 020.7946.0958, 07700.900.123, 555.0142 or +44.20.7946.0958.", {"number": 4}),
    ("numbers written with brackets, a stroke or an extension", "Call (01632) 960264, 01632/960264 or 202-555-0142x12.",
     {"number": 3}),
    ("a street address", "It was sent to 12 Harbour Lane by mistake.", {"address": 1}),
    ("one of each", "sam.rivera@example.org, 020 7946 0958, 12 Harbour Lane.", {"email": 1, "number": 1, "address": 1}),
    # What only looks like one is passed.
    ("ordinary words", "In summer the list sorts wrong.", {}),
    ("no text at all", None, {}),
    ("4C²'s own address", "Ask at hello@fourcornercircle.com.", {}),
    ("a date", "On 2026-12-15 it stopped.", {}),
    ("dates in figures", "From 15.12.2026 to 31-12-2026, or 1.1.2027-2.1.2027, or 12/31/26, and in 2019-2024.", {}),
    ("a time", "It was there at 9.00-17.00, and gone at 10:30:05.123456.", {}),
    ("a version", "It stopped in version 10.0.19045 of the system, build 19045.3803, and not in 2.53.0.", {}),
    ("the id of an offered skill", "The offer is sha256:" + "ab12" * 16 + ".", {}),
    # The SSH address of a git remote is not an email address.
    ("an SSH address, as a host gives it for a clone", "git@github.com:four-corner-circle/centered.git", {}),
    ("an SSH address in a command", "Then `git clone git@github.com:four-corner-circle/centered.git` fails.", {}),
    ("an SSH address written as a link", "ssh://git@github.com/four-corner-circle/centered.git", {}),
    ("an SSH address with a port", "ssh://git@example.org:2222/notes/first.git", {}),
    ("an SSH address in a list of remotes", "origin\tgit@gitlab.com:group/project.git (fetch)", {}),
    ("an SSH address with a path from a home folder", "git@git.example.org:~notes/first", {}),
    ("two SSH addresses", "From git@example.org:a/b.git to git@example.net:a/b.git.", {}),
    # What only begins like one is still found.
    ("a mailbox called git, with no path after it", "Write to git@example.org and ask.", {"email": 1}),
    ("a mailbox called git before a colon and a space", "Write to git@example.org: they answer.", {"email": 1}),
    ("a mailbox called git at the end of a sentence", "Write to git@example.org.", {"email": 1}),
    ("a longer name that ends in git", "sam.git@example.org:notes/first.md", {"email": 1}),
    ("a word that ends in git", "legit@example.org:notes/first.md", {"email": 1}),
    ("an address beside an SSH address", "git@github.com:notes/first.git, from sam.rivera@example.org", {"email": 1}),
    ("an address in the path of an SSH address", "git@example.org:sam.rivera@example.net/first.git", {"email": 1}),
    ("an address in the path, after ssh://", "ssh://git@example.org/sam.rivera@example.net/first.git", {"email": 1}),
    ("an address where the host should be, after ssh://", "It is ssh://git@sam.rivera@example.org here.", {"email": 1}),
    ("an address where the host should be, before a path", "git@sam.rivera@example.org:notes/first.git", {"email": 1}),
    ("ssh:// and git with no path after the host", "It is ssh://git@example.org and it fails.", {"email": 1}),
    ("an SSH address begun with a capital letter", "Git@github.com:four-corner-circle/centered.git fails.", {"email": 1}),
)


# The made-up people: one whom the made-up owners file names, and one whom it does not.
KEEPER, SOMEONE = "rowan-hale", "sam-rivera"
OWNERS = "# Who looks after this made-up place.\n*    @Rowan-Hale\n"
PRIVATE = "Write to sam.rivera@example.org about it."


def arrives(body: str, comment: bool = False, by: str = SOMEONE) -> dict:
    """A made-up event: a new issue, or a new comment on one."""
    who = {"login": by, "type": "User"}
    issue = {"number": 7, "title": "The list sorts wrong", "body": "It sorts wrong." if comment else body,
             "labels": [], "user": who}
    if comment:
        return {"action": "created", "issue": issue, "comment": {"id": 70, "body": body, "user": who}, "sender": who}
    return {"action": "opened", "issue": issue, "sender": who}


def edited(by: str, before, what: str = "issue", title: str = "The list sorts wrong", kind: str = "User",
           body: str = PRIVATE) -> dict:
    """A made-up event: someone changes a text that was held back and now has a private detail in it again,
    unless another body is given. It is the text of an issue or of a pull request that Sam opened, or of a
    comment Sam made. "before" is what GitHub says the title and the text were until then."""
    author = {"login": SOMEONE, "type": "User"}
    thing = {"number": 7, "title": title, "body": "It sorts wrong." if what == "comment" else body,
             "labels": [{"name": "may hold private details"}], "user": author}
    event = {"action": "edited", "pull_request" if what == "pull request" else "issue": thing,
             "sender": {"login": by, "type": kind}}
    if before is not None:
        event["changes"] = before
    if what == "comment":
        event["comment"] = {"id": 70, "body": PRIVATE, "user": author}
    return event


def events(notice: str, held_title: str) -> tuple:
    """What plan() should make of an event: (what is tried, the event, whether its text is held back and
    how, whether it is left alone as put back)."""
    was_held, title_was_held = {"body": {"from": notice}}, {"title": {"from": held_title}}
    named = "About sam.rivera@example.org"
    return (
        # What arrives is held back when it has a private detail in it, whoever wrote it.
        ("a new issue with an email address in it", arrives(PRIVATE), "text", False),
        ("a new issue with nothing private in it", arrives("In summer the list sorts wrong."), None, False),
        ("a new issue with the SSH address of a git remote in it",
         arrives("Cloning git@github.com:four-corner-circle/centered.git fails."), None, False),
        ("a comment with a long number in it", arrives("Call 020 7946 0958 after six.", comment=True), "comment", False),
        ("a comment with the SSH address of a git remote in it",
         arrives("It is ssh://git@github.com/four-corner-circle/centered.git here.", comment=True), None, False),
        ("a new issue with an email address in it, from one of the people who look after Centered",
         arrives(PRIVATE, by=KEEPER), "text", False),
        # A held text that one of the people who look after Centered puts back is left alone.
        ("a held text, put back by one of the people who look after Centered", edited(KEEPER, was_held), None, True),
        ("a held text, put back by one of them whose name is written in capitals",
         edited(KEEPER.upper(), was_held), None, True),
        ("a held title, put back by one of them", edited(KEEPER, title_was_held, title=named), None, True),
        ("a held title and text, put back by one of them at once",
         edited(KEEPER, {**was_held, **title_was_held}, title=named), None, True),
        ("a held text, put back by one of them, where the earlier text has a line end after the notice",
         edited(KEEPER, {"body": {"from": notice + "\r\n"}}), None, True),
        ("a held title, put back by one of them, where the earlier title has a space after it",
         edited(KEEPER, {"title": {"from": held_title + " "}}, title=named), None, True),
        ("the held text of a pull request, put back by one of them",
         edited(KEEPER, was_held, what="pull request"), None, True),
        ("a held comment, put back by one of them", edited(KEEPER, was_held, what="comment"), None, True),
        # Put back by anyone else, it is held again.
        ("a held text, put back by the one who wrote it", edited(SOMEONE, was_held), "text", False),
        ("a held title, put back by the one who wrote it", edited(SOMEONE, title_was_held, title=named), "text", False),
        ("a held comment, put back by the one who wrote it", edited(SOMEONE, was_held, what="comment"), "comment", False),
        # Only putting a held text back says it was read. Every other edit is read like any other.
        ("a text that was not held, changed by one of them",
         edited(KEEPER, {"body": {"from": "It sorted wrong."}}), "text", False),
        ("a title that was not held, changed by one of them",
         edited(KEEPER, {"title": {"from": "The list"}}, title=named), "text", False),
        ("a comment changed by one of them, on an issue whose title was held",
         edited(KEEPER, title_was_held, what="comment"), "comment", False),
        ("an edit by one of them that does not say what the text was before", edited(KEEPER, None), "text", False),
        ("an edit by one of them with something else where the earlier text should be",
         edited(KEEPER, {"body": notice, "title": [held_title]}), "text", False),
        ("an edit by one of them with a word where the changes should be", edited(KEEPER, notice), "text", False),
        ("an edit that does not say who made it", edited(None, was_held), "text", False),
        ("a text that only began with the notice, changed by one of them",
         edited(KEEPER, {"body": {"from": notice + " And more."}}), "text", False),
        # A title is read while its text is held back as well. The notice and the held title have nothing in them.
        ("a new title with an email address in it, while the text is held back",
         edited(SOMEONE, {"title": {"from": "The list sorts wrong"}}, title=named, body=notice), "text", False),
        ("a new pull request title with an email address in it, while its text is held back",
         edited(SOMEONE, {"title": {"from": "The list sorts wrong"}}, what="pull request", title=named, body=notice),
         "text", False),
        ("a new title with nothing private in it, while the text is held back",
         edited(SOMEONE, {"title": {"from": "The list"}}, title="The list sorts wrong in summer", body=notice), None, False),
        ("a held text and its held title, as the check left them",
         edited(SOMEONE, {"title": {"from": "The list"}}, title=held_title, body=notice), None, False),
        # What a program writes is left alone, as the check's own notice is: it is no one putting a text back.
        ("a text changed by a program", edited("a-program[bot]", {"body": {"from": "It sorted wrong."}}, kind="Bot"),
         None, False),
    )


def new_ones() -> tuple:
    """Whether plan() should put the label for what is new on an event: (what is tried, the event, whether
    it should)."""
    sam = {"login": SOMEONE, "type": "User"}
    request = {"action": "opened", "sender": sam,
               "pull_request": {"number": 8, "title": "The list sorts by date", "body": "It sorts by date now.",
                                "labels": [], "user": sam}}
    signed = "It sorts wrong.\n\nNothing from my records is in this."
    return (
        ("a new issue from someone else", arrives("It sorts wrong."), True),
        ("a new pull request from someone else", request, True),
        ("a new issue that one of the people who look after Centered opened here",
         arrives("It sorts wrong.", by=KEEPER), False),
        ("a new issue sent from the instance of one of them", arrives(signed, by=KEEPER), True),
        ("a comment from someone else", arrives("It sorts wrong.", comment=True), False),
    )


# What the look should say of a change: (what is tried, the files each of its commits writes, what each file it
# names seems to hold). The details can belong to nobody, and look as if they could.
PAGE, SAMPLE = "docs/a-page.md", "records-sample/personhood/people/sam.md"
CHANGES = (
    ("a sample record with a long number in it", [{SAMPLE: "Call 0000 0000."}], {SAMPLE: "a phone or account number"}),
    ("a page with a street address in it", [{PAGE: "Sent to 7 Nowhere Lane."}], {PAGE: "a street address"}),
    ("a page with an email address in it", [{PAGE: "Ask sam@example.nowhere."}], {PAGE: "an email address"}),
    ("a street address that the next commit takes out again",
     [{PAGE: "Sent to 7 Nowhere Lane."}, {PAGE: "Sent."}],
     {PAGE: "a street address, in an earlier commit of this change"}),
    ("a street address that the next commit leaves in", [{PAGE: "Sent to 7 Nowhere Lane."}, {SAMPLE: "Sent."}],
     {PAGE: "a street address"}),
    ("a change with nothing private in it", [{PAGE: "In summer the list sorts wrong."}], {}),
    ("an address and a number that are kept for examples", [{PAGE: "sam.rivera@example.org, 020 7946 0958"}], {}),
    ("a street address that is on main already", [{PAGE: "It was sent to 12 Harbour Lane."}], {}),
)


# What the check for personal files should find in one: (what is tried, the files each of its commits writes, or takes
# away where nothing is written, and each file it finds, with which of the commits brought it, or 0 where the file is
# still there). A change begins at main, or where its first word says, and MAIN is no file: that commit brings main in.
MAIN = "main"
RECORD, SKILL = ".centered/records/personhood/people/sam.md", "skills/bees/SKILL.md"
OWN, SHARED = (f'---\nname: bees\nmetadata:\n  centered-type: {kind}\n---\n' for kind in ("user", "interest"))
INSTANCE, SOMEONES = "a file in the folder that holds a person's own instance", "a person's own skill"
TOP = "a page that only a personal instance has"
PERSONAL = (
    ("a page of someone's instance", [{"settings.md": "Sam"}], {"settings.md": (TOP, 0)}),
    ("a record that the next commit takes out again", [{RECORD: "Sam"}, {RECORD: None}], {RECORD: (INSTANCE, 1)}),
    ("a record that the next commit leaves in", [{RECORD: "Sam"}, {PAGE: "Bees."}], {RECORD: (INSTANCE, 0)}),
    ("a person's own skill that is given a new name later",
     [{"skills/bees-user/SKILL.md": OWN}, {"skills/bees-user/SKILL.md": None, SKILL: SHARED}],
     {"skills/bees-user/SKILL.md": (SOMEONES, 1)}),
    ("a person's own skill under another name", [{SKILL: OWN}, {SKILL: None}], {SKILL: (SOMEONES, 1)}),
    ("a record brought in together with main, and taken out later",
     ["main~1", {PAGE: "Bees."}, {MAIN: "", RECORD: "Sam"}, {RECORD: None}], {RECORD: (INSTANCE, 2)}),
    ("a skill whose kind the next commit puts right", [{SKILL: OWN}, {SKILL: SHARED}], {}),
    ("a sample that is given its mark later", [{SAMPLE: "Sam"}, {SAMPLE: "---\nsample: true\n---\n"}], {}),
    ("a change begun when main still had records of its own", ["main~1", {PAGE: "Bees."}, {MAIN: ""}], {}),
    ("a change with nothing personal in it", [{PAGE: "Bees."}, {SKILL: SHARED}], {}),
)


def changes(look, personal) -> list[dict]:
    """Which of CHANGES the look reads wrongly, and which of PERSONAL the check for personal files does, each made a
    pull request of a made-up repository."""
    found = []
    with tempfile.TemporaryDirectory() as folder:
        def git(*args: str) -> str:
            return subprocess.run(["git", "-C", folder, "-c", "user.name=Trial", "-c", "user.email=trial@example.org",
                                   "-c", "commit.gpgsign=false", *args],
                                  capture_output=True, check=True, text=True).stdout

        def commit(files: dict[str, str | None]) -> str:
            if MAIN in files:
                git("merge", "--quiet", "--no-commit", "--no-ff", "main")
            for name, text in files.items():
                if text is None:
                    Path(folder, name).unlink()
                elif name != MAIN:
                    Path(folder, name).parent.mkdir(parents=True, exist_ok=True)
                    Path(folder, name).write_text(text + "\n", encoding="utf-8")
            git("add", "--all")
            git("commit", "--quiet", "-m", "Write it down")
            return git("rev-parse", "HEAD")[:10]

        def request(number: int, commits: list) -> list[str]:
            begun = commits[0] if isinstance(commits[0], str) else "main"
            git("checkout", "--quiet", "-B", "change", begun)
            made = [commit(files) for files in commits[isinstance(commits[0], str):]]
            git("update-ref", f"refs/pull/{number}/head", "HEAD")
            return made

        git("init", "--quiet")
        git("remote", "add", "origin", folder)
        commit({"README.md": "It was sent to 12 Harbour Lane.", "records/README.md": "Records were here."})
        commit({"records/README.md": None})
        git("branch", "-M", "main")
        for number, (tried, commits, should) in enumerate(PERSONAL, len(CHANGES) + 1):
            its = {None: 0, **{sha: place for place, sha in enumerate(request(number, commits), 1)}}
            made = [{**item, "commit": its.get(item.get("commit"), "none of its own")}
                    for item in personal(Path(folder), number)]
            named = [{"path": path, "why": why, "commit": which} for path, (why, which) in should.items()]
            if made != named:
                found.append({"tried": tried, "made": made, "should": named, "file": "scripts/check_personal_files.py",
                              "said": f"The check for personal files read {tried} wrongly."})
        for number, (tried, commits, should) in enumerate(CHANGES, 1):
            request(number, commits)
            made = look(folder, number)
            named = [{"path": path, "why": f"something that looks like {why}"} for path, why in should.items()]
            if made != named:
                found.append({"tried": tried, "made": made, "should": named, "file": "scripts/check_private_details.py",
                              "said": f"The look through a pull request's files read {tried} wrongly."})
    return found


def load(path: Path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> int:
    parser = argparse.ArgumentParser(description="Try the check on what arrives on made-up texts and events.")
    parser.add_argument("--check", type=Path, default=HERE / "check_issue.py", help="the check to try")
    parser.add_argument("--github", action="store_true")
    args = parser.parse_args()
    try:
        check_issue = load(args.check)
        found = changes(load(HERE / "check_private_details.py").look,
                        load(HERE / "check_personal_files.py").check_change)
    except (OSError, AttributeError, ImportError, SyntaxError, subprocess.CalledProcessError) as err:
        print(json.dumps({"error": f"the check could not be loaded or run: {err}"}))
        return 3

    for tried, text, should in TEXTS:
        made = check_issue.kinds(text)
        if made != should:
            found.append({"tried": tried, "made": made, "should": should})
    tried_events = events(check_issue.NOTICE, check_issue.HELD_TITLE)
    with tempfile.TemporaryDirectory() as folder:
        check_issue.OWNERS = Path(folder) / "CODEOWNERS"  # a made-up owners file, for as long as the trial lasts
        check_issue.OWNERS.write_text(OWNERS, encoding="utf-8")
        if check_issue.keepers() != {KEEPER}:
            found.append({"tried": "the made-up owners file", "made": sorted(check_issue.keepers()), "should": [KEEPER]})
        for tried, event, should, back in tried_events:
            made = check_issue.plan(event)
            held = should is not None
            # The label goes on when a text is held, unless it is on already; and never otherwise.
            on_already = any(label["name"] == check_issue.HELD
                             for label in (event.get("issue") or event.get("pull_request"))["labels"])
            labelled = check_issue.HELD in made.get("labels", [])
            if (made.get("hold") != should or labelled != (held and not on_already)
                    or bool(made.get("kinds")) != held or bool(made.get("put_back")) != back):
                found.append({"tried": tried,
                              "made": {"held_back": made.get("hold"), "labels": made.get("labels"),
                                       "put_back": bool(made.get("put_back"))},
                              "should": {"held_back": should, "put_back": back}})
        # What is new is marked so, unless one of the people who look after Centered opened it here.
        for tried, event, should in new_ones():
            made = check_issue.plan(event)
            if (check_issue.NEW in made.get("labels", [])) != should:
                found.append({"tried": tried, "made": {"labels": made.get("labels")}, "should": {"new": should}})
    # The page names the label the check puts on, so that neither is renamed without the other.
    row = f"| `{check_issue.NEW}` |"
    try:
        listed = row in (HERE.parent / "docs" / "issues.md").read_text(encoding="utf-8")
    except OSError:
        listed = False
    if not listed:
        found.append({"tried": "the table of labels in docs/issues.md", "made": "no row for the label",
                      "should": row, "said": "docs/issues.md has no row for the label that the check on what "
                                             f"arrives puts on what is new: {row}"})

    tried = len(TEXTS) + len(tried_events) + len(new_ones()) + len(CHANGES) + len(PERSONAL) + 1
    print(json.dumps({"tried": tried, "found": found}, indent=2, ensure_ascii=False))
    if args.github:
        for item in found:
            said = item.get("said") or f"The check on what arrives read {item['tried']} wrongly."
            print(f"::error file={item.get('file', 'scripts/check_issue.py')}::{said}")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
