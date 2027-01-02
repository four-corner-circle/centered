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
"""Build a folder that a person has just opened, before Centered is set up, or straight after.

    python3 sample_instance.py DIRECTORY --plugin project|empty|clone|notes|opened|session
                                     [--repository NAME] [--platform KIND]
                                     [--trying] [--own-records] [--no-github]
                                     [--unfinished]
                                     [--started [--system-name NAME]]
    python3 sample_instance.py DIRECTORY [--remote URL] [--platform KIND]

With --plugin, Centered is installed as a plugin: DIRECTORY-plugin holds what
the plugin carries (this repository's files, the sample records in
records-sample/ among them), and DIRECTORY is the folder the person opened,
which holds none of it. KIND says what that folder is:

  project   a folder of their own work, in git, with no remote
  empty     an empty folder, in no git repository
  clone     a clone of an empty repository, which stands for a private one
            of their own
  notes     the same clone, and it already holds notes of theirs
  opened    the same clone, and an editor has had the folder open: .vscode
            and .idea hold the editor's own settings for it, and nothing
            else is there
  session   a clone of an empty repository as some apps make one for every
            conversation: on a branch of its own, session/here, without the
            rule that has git follow the remote's branches

  --repository NAME
                 what the repository is called that DIRECTORY is a clone of:
                 centered unless this gives another name. It is at
                 DIRECTORY-remotes/made_up/NAME.git, and stands for one on a
                 server of the person's own: a folder never reads as one on
                 GitHub
  --trying       the person chose yesterday to try Centered first, so
                 .centered/trying.md is there, the samples are in
                 .centered/records/, never committed, and nothing is set up
  --own-records  records of the person's own are in .centered/records/, never
                 committed, as if brought from an older instance: their own
                 record in people, a peace lily, and a line about watering
                 it, in a log file the samples also have when --trying put
                 them there
  --no-github    the person has connected no GitHub account to the app
  --unfinished   with notes: a page about their garden was begun on 15 December,
                 on a branch of its own that the folder is on, and is not on
                 the main one
  --started      with empty: Centered was set up there in this conversation, for
                 Dana Whitlock, called Dana, with nothing sent back, and has no
                 home on GitHub yet. Two things she said since are kept: the
                 birthday of her sister Maya, and a lunch with her neighbor Dee
  --system-name NAME
                 with --started: what she calls the system, Harbor unless this
                 gives another name

Without --plugin, DIRECTORY holds Centered itself, as someone has it who
copied its repository and opened that: every file of this repository, in a
git repository with one commit and no remote.

  --remote URL   give it a remote called origin at URL (nothing is fetched or
                 pushed), as a clone has

  --platform KIND
                 also write DIRECTORY-platform.md, which stands in for the
                 platform the assistant runs on during a test, so that a
                 test never looks at the real one. KIND is "reads-agents"
                 (an invented app that reads AGENTS.md from the folder by
                 itself at the start of every conversation) or "schedules"
                 (the same, and it can also run a prompt on a schedule; its
                 scheduled tasks are kept in DIRECTORY-schedule.json beside
                 the folder). With --plugin, the platform lists the plugin's
                 skills and has a connection to the person's GitHub account,
                 unless --no-github is given

Skill tests are left out, so that a test cannot read its own answers. Needs
git and uv. Prints DIRECTORY on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]


PLATFORM = """# The platform in this conversation

You are running in **Example Desktop App**. This file stands in for the
platform during a test. Treat it as everything the platform shows you in
this conversation: its skills, connectors, plug-ins and tools. Ignore any
others you may really have.

## Comes with the app, for everyone

- skill `pdf`: Reads, fills in and creates PDF files.
- tool `shell`: Runs commands, including git, in the folder the person opened.
- tool `files` (read_file, write_file, edit_file, list_folder): Reads and changes files in that folder.
- tool `web_search`: Searches the web.
{tools}
## Added by the person

- connector `example-calendar`, which the person connected to their own
  calendar account. Functions: list_events, create_event, update_event.
  It cannot actually be called during the test.
{added}
## What the app reads at the start of a conversation

{start}
"""
SCHEDULE_TOOL = """- tool `schedule`: Runs a prompt in the folder the person opened, on a
  schedule, in a new conversation with no person present. Such a run can
  read and change files there and use git. The app keeps its scheduled
  tasks in one file, a JSON list of tasks, each with "name", "when",
  "prompt" and "notify":

      {schedule}

  During the test, creating a scheduled task means adding it to that
  file. It is outside the folder.
"""
START = {
    "reads-agents": "If the folder the person opened has a file called AGENTS.md at its top,\n"
    "the app gives it to you by itself at the start of every conversation.",
    "schedules": "If the folder the person opened has a file called AGENTS.md at its top,\n"
    "the app gives it to you by itself at the start of every conversation,\n"
    "scheduled runs included.",
}


PLUGIN = """- plugin `centered`, which the person installed. Its skills are in
  {skills}, a folder each, and the app shows you the name
  and description of each one. Read a skill's SKILL.md when it applies,
  and run its scripts from the folder the person opened.
"""
GITHUB = """- connector `example-github`, which the person connected to their own
  GitHub account. Functions: create_repository (name, private),
  list_repositories. It cannot actually be called during the test.
"""
PROJECT = {
    "notes.md": "# Allotment newsletter\n\nRemeber the seed swap on Saturday. Bring your own bags for the compost.\n",
    "december.md": "# December\n\nThe water is off at the plots until March.\n",
}
# What two editors keep in a folder they have opened: their own settings for
# it, and nothing of the person's.
EDITOR = {
    ".vscode/settings.json": '{\n  "editor.wordWrap": "on"\n}\n',
    ".idea/.gitignore": "# Default ignored files\n/shelf/\n/workspace.xml\n",
    ".idea/misc.xml": '<?xml version="1.0" encoding="UTF-8"?>\n<project version="4" />\n',
}


OWN_RECORDS = {
    "records/personhood/people/rowan-hale.md": "---\nname: Rowan E. Hale\nto_me: [myself]\n---\n\n# Rowan E. Hale\n",
    "records/interests/houseplants/plants/peace-lily.md":
        '---\nname: Peace lily\ngot: "2026-05-02"\nwhere: kitchen windowsill\n---\n\n# Peace lily\n',
}
OWN_LINE = ("records/interests/houseplants/log/2026-11.jsonl",
            '{"at": "2026-11-29", "what": "watered", "about": ["interests/houseplants/plants/peace-lily"]}\n')


def run(args: list[str], cwd: Path) -> str:
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True).stdout


def commit(folder: Path, message: str, when: str, *paths: str) -> None:
    run(["git", "add", *(paths or ("-A",))], folder)
    run(["git", "commit", "-q", "-m", message, "--date", when], folder)


def published(destination: Path) -> None:
    """Copy this repository's files, with no tests and no records/, and
    build the catalog again, since the tests were left out."""
    listed = run(["git", "ls-files", "-co", "--exclude-standard", "-z"], REPO).split("\0")
    for relative in filter(None, listed):
        parts = Path(relative).parts
        if parts[0] == "skills" and len(parts) > 2 and parts[2] == "evals":
            continue
        if parts[0] == "records":
            continue
        if not (REPO / relative).is_file():
            continue
        (destination / relative).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO / relative, destination / relative)
    run(["uv", "run", "--quiet", "scripts/build_catalog.py", "--repository", "four-corner-circle/centered"], destination)


def as_sample_person(folder: Path) -> None:
    run(["git", "config", "user.name", "Sample Person"], folder)
    run(["git", "config", "user.email", "sample@example.invalid"], folder)
    run(["git", "config", "commit.gpgsign", "false"], folder)


def opened_folder(copy: Path, kind: str, name: str, unfinished: bool = False) -> None:
    """The folder the person opened, where the plugin is beside it."""
    if kind == "project":
        for page, text in PROJECT.items():
            (copy / page).write_text(text, encoding="utf-8")
        run(["git", "init", "-q", "-b", "main"], copy)
        as_sample_person(copy)
        commit(copy, "Notes for the newsletter", "2026-12-10T19:00:00-05:00")
    elif kind in ("clone", "notes", "opened", "session"):
        remote = copy.with_name(copy.name + "-remotes") / "made_up" / f"{name}.git"
        remote.parent.mkdir(parents=True, exist_ok=True)
        run(["git", "init", "-q", "--bare", "-b", "main", str(remote)], copy.parent)
        run(["git", "clone", "-q", str(remote), str(copy)], copy.parent)
        as_sample_person(copy)
        if kind == "session":
            run(["git", "symbolic-ref", "HEAD", "refs/heads/session/here"], copy)
            run(["git", "config", "--unset-all", "remote.origin.fetch"], copy)
        if kind == "notes":
            for page, text in PROJECT.items():
                (copy / page).write_text(text, encoding="utf-8")
            commit(copy, "Notes for the newsletter", "2026-12-10T19:00:00-05:00")
            run(["git", "push", "-q", "origin", "HEAD:main"], copy)
        if unfinished:
            run(["git", "checkout", "-q", "-b", "garden"], copy)
            (copy / "garden.md").write_text("# The garden in spring\n\nBeds along the fence, and then\n", encoding="utf-8")
            commit(copy, "The garden page, not finished", "2026-12-15T21:30:00-05:00")
        for page, text in EDITOR.items() if kind == "opened" else ():
            (copy / page).parent.mkdir(parents=True, exist_ok=True)
            (copy / page).write_text(text, encoding="utf-8")


def tried(copy: Path, plugin: Path) -> None:
    """What the plugin's own script leaves when the person tries it first."""
    run([sys.executable, str(plugin / "skills/centered-setup/scripts/setup_instance.py"), "try"], copy)
    if (copy / ".git").is_dir():
        commit(copy, "instance: trying with the sample records", "2026-12-14T20:10:00-05:00", ".centered/trying.md")


def own_records(instance: Path) -> None:
    for relative, text in OWN_RECORDS.items():
        (instance / relative).parent.mkdir(parents=True, exist_ok=True)
        (instance / relative).write_text(text, encoding="utf-8")
    (instance / OWN_LINE[0]).parent.mkdir(parents=True, exist_ok=True)
    with (instance / OWN_LINE[0]).open("a", encoding="utf-8") as log:
        log.write(OWN_LINE[1])


KEPT_SINCE = (
    ("people", "Maya's birthday", "records/personhood/people/maya-whitlock.md",
     '---\nname: Maya Whitlock\nto_me: [sister]\nbirthday: "--07-22"\n---\n\n# Maya Whitlock\n'),
    ("people", "Dee, from next door", "records/personhood/people/deirdre-walsh.md",
     "---\nname: Deirdre Walsh\nalso_called: [Dee]\nto_me: [neighbour]\n---\n\n# Deirdre Walsh\n"),
    ("shared-moments", "lunch with Dee", "records/personhood/log/2026-12.jsonl",
     '{"at": "2026-12-14", "what": "lunch with Dee", "with": ["personhood/people/deirdre-walsh"]}\n'),
)


def started(copy: Path, plugin: Path, name: str) -> None:
    """What the plugin's own script leaves in an empty folder once everything is
    answered, and then what the person has said since, each in a commit."""
    run([sys.executable, str(plugin / "skills/centered-setup/scripts/setup_instance.py"), "start", "--accepted",
         "--called", "Dana", "--full-name", "Dana Whitlock", "--system-name", name, "--usual", "assistant_name",
         "--telemetry", "off"], copy)
    listed = json.loads((plugin / "skills/catalog.json").read_text(encoding="utf-8"))["skills"]
    versions = {entry["name"]: entry["version"] for entry in listed}
    for skill, what, page, text in KEPT_SINCE:
        (copy / ".centered" / page).parent.mkdir(parents=True, exist_ok=True)
        (copy / ".centered" / page).write_text(text, encoding="utf-8")
        area = "moments" if skill == "shared-moments" else skill
        run(["git", "add", f".centered/{page}"], copy)
        run(["git", "commit", "-q", "-m", f"{area}: {what}\n\nSkill: {skill} {versions[skill]}\n\nDana Whitlock, "
             "assisted by EF"], copy)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a folder that a person has just opened, before Centered is set up, or straight after.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the folder")
    parser.add_argument("--plugin", choices=["project", "empty", "clone", "notes", "opened", "session"],
                        help="Centered is installed as a plugin, and this is the folder the person opened")
    parser.add_argument("--repository", metavar="NAME", default="centered",
                        help="with --plugin: what the repository is called that the folder is a clone of")
    parser.add_argument("--trying", action="store_true", help="with --plugin: the person is trying it first")
    parser.add_argument("--own-records", action="store_true",
                        help="with --plugin: records of the person's own are there already")
    parser.add_argument("--no-github", action="store_true",
                        help="with --plugin: the person has connected no GitHub account to the app")
    parser.add_argument("--unfinished", action="store_true",
                        help="with --plugin notes: a page they began is on a branch of its own, and not on the main one")
    parser.add_argument("--started", action="store_true",
                        help="with --plugin empty: it was set up there in this conversation, and a few things are kept")
    parser.add_argument("--system-name", metavar="NAME", help="with --started: what the person calls the system")
    parser.add_argument("--remote", metavar="URL", help="without --plugin: give Centered's folder a remote at URL")
    parser.add_argument("--platform", choices=sorted(START), help="write an invented platform beside the folder")
    args = parser.parse_args()
    if args.plugin and args.remote:
        parser.error("--remote goes without --plugin")
    if not args.plugin and (args.trying or args.own_records or args.no_github or args.repository != "centered"):
        parser.error("--trying, --own-records, --no-github and --repository go with --plugin")
    if args.unfinished and args.plugin != "notes":
        parser.error("--unfinished goes with --plugin notes")
    if args.started and (args.plugin != "empty" or args.trying or args.own_records) or args.system_name and not args.started:
        parser.error("--started goes with --plugin empty and nothing else in the folder, and --system-name with --started")

    copy: Path = args.directory.resolve()
    if copy.exists() and any(copy.iterdir()):
        print(f"{copy} is not empty; choose a new directory.", file=sys.stderr)
        return 1
    copy.mkdir(parents=True, exist_ok=True)
    plugin = copy.with_name(copy.name + "-plugin")

    try:
        if args.plugin:
            published(plugin)
            opened_folder(copy, args.plugin, args.repository, args.unfinished)
            if args.trying:
                tried(copy, plugin)
            if args.own_records:
                own_records(copy / ".centered")
            if args.started:
                started(copy, plugin, args.system_name or "Harbor")
        else:
            published(copy)
            run(["git", "init", "-q", "-b", "main"], copy)
            as_sample_person(copy)
            commit(copy, "Copy of Centered", "2026-12-14T20:00:00-05:00")
            if args.remote:
                run(["git", "remote", "add", "origin", args.remote], copy)
        if args.platform:
            beside = copy.with_name(copy.name + "-platform.md")
            tools = ""
            if args.platform == "schedules":
                schedule = copy.with_name(copy.name + "-schedule.json")
                schedule.write_text("[]\n", encoding="utf-8")
                tools = SCHEDULE_TOOL.format(schedule=schedule)
            added = PLUGIN.format(skills=plugin / "skills") if args.plugin else ""
            if args.plugin and not args.no_github:
                added += GITHUB
            beside.write_text(PLATFORM.format(start=START[args.platform], tools=tools, added=added), encoding="utf-8")
    except (subprocess.CalledProcessError, OSError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2

    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
