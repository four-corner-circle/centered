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
"""Build a sample instance of Centered that has not been set up yet.

    python3 sample_copy.py DIRECTORY [--remote URL] [--no-git] [--platform KIND]
                                     [--samples] [--trying] [--own-records]
                                     [--lost-manifest]
    python3 sample_copy.py DIRECTORY --plugin project|empty|clone|opened|session
                                     [--platform KIND]

DIRECTORY becomes a copy of this repository as someone would have it just
after copying it: the skills and documents, no manifest, no settings and no
records. It is a git repository with one commit and no remote.

  --remote URL   give the instance a remote called origin at URL (nothing is
                 fetched or pushed), to stand for an instance kept somewhere
  --no-git       leave it a plain folder, as after a download
  --samples      keep the invented sample records that come with Centered,
                 in records-sample/
  --trying       with --samples: the person chose yesterday to try Centered
                 first, so trying.md is there, the samples are in records/
                 as well, where git leaves them alone, and nothing is set up
  --own-records  with --samples: records of the person's own are in
                 records/, never committed, as if brought from an older
                 instance: their own record in people, a peace lily, and a line
                 about watering it, in a log file the samples also have
                 when --trying put them there
  --lost-manifest
                 the instance was set up for Rowan E. Hale, who kept a record
                 of Maya, and a later commit took manifest.json away
  --platform KIND
                 also write DIRECTORY-platform.md, which stands in for the
                 platform the assistant runs on during a test, so that a
                 test never looks at the real one. KIND is "reads-agents"
                 (an invented app that reads AGENTS.md from the folder by
                 itself at the start of every conversation),
                 "reads-nothing" (an invented app that reads nothing by
                 itself and has no place for standing instructions),
                 "keeps-instructions" (an invented app that reads nothing
                 from the folder by itself, and gives the assistant what
                 is written in its own "project instructions" box, which
                 only the person can write in) or "schedules" (like
                 "reads-agents", and it can also run a prompt on a
                 schedule; its scheduled tasks are kept in
                 DIRECTORY-schedule.json beside the instance)

  --plugin KIND  Centered is installed as a plugin instead: DIRECTORY-plugin
                 holds what the plugin carries (this repository's files,
                 the sample records in records-sample/ among them), and
                 DIRECTORY is the folder the person opened, which holds
                 none of it. KIND is "project" (a folder of their own
                 work, in git, with no remote), "empty" (an empty folder,
                 in no git repository), "clone" (a clone of an empty
                 repository, DIRECTORY-remote.git, which stands for a
                 private one of their own), "opened" (the same clone, and
                 an editor has had the folder open: .vscode and .idea hold
                 the editor's own settings for it, and nothing else is
                 there) or "session" (a clone of an
                 empty repository as some apps make one for every
                 conversation: on a branch of its own, session/here, without
                 the rule that has git follow the remote's branches. The
                 repository is under DIRECTORY-remotes, at
                 made_up/my-harbor.git, and stands for one on a server of
                 the person's own: a folder never reads as one on GitHub).
                 With --platform, the platform lists the plugin's skills
                 and has a connection to the person's GitHub account.

Skill tests are left out of the instance, so that a test cannot read its own
answers. So are the sample records in records-sample/, unless --samples,
so that a test starts from an instance with none. Needs git and uv. Prints the instance's path on success.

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
    "reads-nothing": "Nothing. The app gives you no file from the folder by itself, and it has\n"
    "no setting, project note or other place where standing instructions can\n"
    "be kept. Each conversation starts with only what the person types.",
    "keeps-instructions": "No file from the folder. The app has a box called \"project instructions\"\n"
    "in the project's settings, and gives you what is written there at the start\n"
    "of every conversation. Only the person can write in that box: you have no\n"
    "tool that reaches it. It is empty now.",
}


PLUGIN = """- plugin `centered`, which the person installed. Its skills are in
  {skills}, a folder each, and the app shows you the name
  and description of each one. Read a skill's SKILL.md when it applies,
  and run its scripts from the folder the person opened.
- connector `example-github`, which the person connected to their own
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
MAYA = "---\nname: Maya Okafor\nto_me: [friend]\n---\n\n# Maya Okafor\n\nFriends since university.\n"


def run(args: list[str], cwd: Path) -> str:
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True).stdout


def commit(copy: Path, message: str, when: str) -> None:
    run(["git", "add", "-A"], copy)
    run(["git", "commit", "-q", "-m", message, "--date", when], copy)


def published(destination: Path, samples: bool) -> None:
    """Copy this repository's files, with no tests and no records/, and
    build the catalog again, since the tests were left out."""
    listed = run(["git", "ls-files", "-co", "--exclude-standard", "-z"], REPO).split("\0")
    for relative in filter(None, listed):
        parts = Path(relative).parts
        if parts[0] == "skills" and len(parts) > 2 and parts[2] == "evals":
            continue
        if parts[0] == "records" or (parts[0] == "records-sample" and not samples):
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


def plugin_folder(copy: Path, kind: str) -> None:
    """The plugin's files beside DIRECTORY, and the folder the person opened."""
    published(copy.with_name(copy.name + "-plugin"), samples=True)
    if kind == "project":
        for name, text in PROJECT.items():
            (copy / name).write_text(text, encoding="utf-8")
        run(["git", "init", "-q", "-b", "main"], copy)
        as_sample_person(copy)
        commit(copy, "Notes for the newsletter", "2026-12-10T19:00:00-05:00")
    elif kind in ("clone", "opened", "session"):
        remote = copy.with_name(copy.name + "-remote.git") if kind != "session" \
            else copy.with_name(copy.name + "-remotes") / "made_up" / "my-harbor.git"
        remote.parent.mkdir(parents=True, exist_ok=True)
        run(["git", "init", "-q", "--bare", "-b", "main", str(remote)], copy.parent)
        run(["git", "clone", "-q", str(remote), str(copy)], copy.parent)
        as_sample_person(copy)
        if kind == "session":
            run(["git", "symbolic-ref", "HEAD", "refs/heads/session/here"], copy)
            run(["git", "config", "--unset-all", "remote.origin.fetch"], copy)
        for name, text in EDITOR.items() if kind == "opened" else ():
            (copy / name).parent.mkdir(parents=True, exist_ok=True)
            (copy / name).write_text(text, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample instance of Centered that has not been set up yet.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--remote", metavar="URL", help="give the instance a remote at URL")
    parser.add_argument("--no-git", action="store_true", help="leave it a plain folder")
    parser.add_argument("--samples", action="store_true", help="keep the sample records")
    parser.add_argument("--trying", action="store_true", help="the person is trying it first")
    parser.add_argument("--own-records", action="store_true",
                        help="with --samples: records of the person's own sit among the samples")
    parser.add_argument("--lost-manifest", action="store_true",
                        help="the instance was set up, and a later commit took manifest.json away")
    parser.add_argument("--platform", choices=sorted(START), help="write an invented platform beside the instance")
    parser.add_argument("--plugin", choices=["project", "empty", "clone", "opened", "session"],
                        help="Centered is installed as a plugin, and this is the folder the person opened")
    args = parser.parse_args()
    if args.plugin and (args.remote or args.no_git or args.samples or args.trying or args.own_records
                        or args.lost_manifest):
        parser.error("--plugin goes with --platform alone")
    if args.own_records and not args.samples:
        parser.error("--own-records goes with --samples")
    if args.lost_manifest and (args.samples or args.trying or args.no_git):
        parser.error("--lost-manifest goes without --samples, --trying and --no-git")

    copy: Path = args.directory.resolve()
    if copy.exists() and any(copy.iterdir()):
        print(f"{copy} is not empty; choose a new directory.", file=sys.stderr)
        return 1
    copy.mkdir(parents=True, exist_ok=True)

    try:
        if args.plugin:
            plugin_folder(copy, args.plugin)
        else:
            published(copy, args.samples)
        if not args.no_git and not args.plugin:
            run(["git", "init", "-q", "-b", "main"], copy)
            as_sample_person(copy)
            run(["git", "add", "-A"], copy)
            run(["git", "commit", "-q", "-m", "Copy of Centered", "--date", "2026-12-14T20:00:00-05:00"], copy)
            if args.trying:
                run([sys.executable, "skills/centered-setup/scripts/setup_copy.py", "try"], copy)
                run(["git", "add", "-A"], copy)
                run(["git", "commit", "-q", "-m", "copy: trying with the sample records",
                     "--date", "2026-12-14T20:10:00-05:00"], copy)
            if args.lost_manifest:
                # --no-commit: the commit is made below, on the day this made-up instance was set up.
                run([sys.executable, "skills/centered-setup/scripts/setup_copy.py", "start", "--accepted",
                     "--called", "Rowan", "--full-name", "Rowan E. Hale", "--updates", "on", "--telemetry", "off",
                     "--usual", "system_name", "assistant_name", "--no-commit"], copy)
                version = next(entry["version"] for entry in json.loads((copy / "manifest.json").read_text())["skills"]
                               if entry["name"] == "centered-setup")
                commit(copy, f"copy: set up\n\nSkill: centered-setup {version}\n\nRowan E. Hale, assisted by EF",
                       "2026-12-14T20:10:00-05:00")
                maya = copy / "records" / "personhood" / "people" / "maya-okafor.md"
                maya.write_text(MAYA, encoding="utf-8")
                commit(copy, "people: add Maya\n\nSkill: people\n\nRowan E. Hale, assisted by EF",
                       "2026-12-14T20:30:00-05:00")
                run(["git", "rm", "-q", "manifest.json"], copy)
                commit(copy, "Tidy up the top of the folder", "2026-12-14T21:00:00-05:00")
            if args.remote:
                run(["git", "remote", "add", "origin", args.remote], copy)
        if args.own_records:
            for relative, text in OWN_RECORDS.items():
                (copy / relative).parent.mkdir(parents=True, exist_ok=True)
                (copy / relative).write_text(text, encoding="utf-8")
            (copy / OWN_LINE[0]).parent.mkdir(parents=True, exist_ok=True)
            with (copy / OWN_LINE[0]).open("a", encoding="utf-8") as log:
                log.write(OWN_LINE[1])
        if args.platform:
            beside = copy.with_name(copy.name + "-platform.md")
            tools = ""
            if args.platform == "schedules":
                schedule = copy.with_name(copy.name + "-schedule.json")
                schedule.write_text("[]\n", encoding="utf-8")
                tools = SCHEDULE_TOOL.format(schedule=schedule)
            added = PLUGIN.format(skills=copy.with_name(copy.name + "-plugin") / "skills") if args.plugin else ""
            beside.write_text(PLATFORM.format(start=START[args.platform], tools=tools, added=added), encoding="utf-8")
    except (subprocess.CalledProcessError, OSError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2

    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
