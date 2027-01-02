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

    python3 sample_instance.py DIRECTORY --plugin project|empty|clone|notes|opened|session|vault
                                     [--repository NAME] [--platform KIND]
                                     [--trying] [--own-records] [--no-github]
                                     [--unfinished] [--cloud] [--signed-in|--code-typed]
                                     [--set-up-in github|folder|here]
                                     [--in-step]
                                     [--started [--system-name NAME] [--just-now]
                                      [--ago DAYS [--not-now]] [--gone|--beside]]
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
  vault     a folder of their notes, sorted by topic, in no git repository. An
            app for notes keeps its own settings in it, under .obsidian

  --repository NAME
                 what the repository is called that DIRECTORY is a clone of:
                 centered unless this gives another name. It is at
                 DIRECTORY-remotes/made_up/NAME.git, and stands for one on a
                 server of the person's own: a folder never reads as one on
                 GitHub. With --signed-in it is a private one on GitHub
  --trying       the person chose yesterday to try Centered first, so
                 .centered/trying.md is there, the samples are in
                 .centered/records/, never committed, and nothing is set up
  --own-records  records of the person's own are in .centered/records/, never
                 committed, as if brought from an older instance: their own
                 record in people, a peace lily, and a line about watering
                 it, in a log file the samples also have when --trying put
                 them there
  --no-github    with --cloud: the person has connected no GitHub account to the app
  --unfinished   with notes: a page about their garden was begun on 15 December,
                 on a branch of its own that the folder is on, and is not on
                 the main one
  --in-step      with vault: Dropbox keeps the folder in step already, as what
                 it leaves there says
  --started      with empty or vault: Centered was set up there in this
                 conversation, for Dana Whitlock, called Dana, and has no home on
                 GitHub yet. Two things she said since are kept: the birthday of
                 her sister Maya, and a lunch with her neighbor Dee
  --system-name NAME
                 with --started: what she calls the system, Harbor unless this
                 gives another name. Centered is the usual: she gave it none
  --just-now     with --started: that was a moment ago, and she has said
                 nothing since
  --ago DAYS     with --started: it was set up that many days ago
  --not-now      with --ago: she said "not now" to a home on GitHub that day,
                 and the offer is kept with it
  --gone         with vault and --started: all of it has been kept on a server of
                 hers since, at DIRECTORY-remotes/made_up/notes.git, and the
                 fourteen days of her journal are gone from the folder by now
  --beside       with empty and --started: all of it has been kept on such a server
                 since, and now there are a journal and two notes of hers beside it
  --set-up-in github|folder|here
                 Dana's instance is somewhere else already: in her private
                 repository Harbor on GitHub, set up on another computer, or in
                 the folder Harbor in the home folder of this one,
                 or, with clone and --signed-in, here, with its home on GitHub
  --signed-in    somebody is signed in to GitHub on this computer, as made_up.
                 A private repository of theirs there, recipes, has nothing to
                 do with Centered
  --code-typed   with --started: she said yes to a home on GitHub, was given a code,
                 and has typed it just now, so that she is signed in. Setup's
                 script speaks of a code for an hour: build it just before the test
  --cloud        the folder is on a machine of the app's own that goes when the
                 conversation does. Without it, it is on the person's own
                 computer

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
                 skills, and with --cloud it has a connection to the person's
                 GitHub account, unless --no-github is given

                 Setup looks for the person's records in their home folder and
                 on their GitHub, and a test never looks in the real ones. So
                 DIRECTORY-machine stands for the computer: its home folder, its
                 folder for what is temporary, and in tools/ a made-up gh and a git that knows where the made-up
                 GitHub is. DIRECTORY-github stands for GitHub: the
                 repositories of made_up, and a page signed-in while somebody
                 is. The platform's page says how to run a command there

Skill tests are left out, so that a test cannot read its own answers. Needs
git and uv. Prints DIRECTORY on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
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

## The machine

{where}
Its home folder is {home}.
Begin every command you run with this, so that it runs as it would there:

    HOME={home} TMPDIR={tmp} PATH={tools_folder}:$PATH
"""
ON_COMPUTER = "The folder is on the person's own computer."
IN_THE_CLOUD = """The folder is on a machine of the app's own, in the cloud. The app makes one
for each conversation, and it goes when the conversation does."""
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
# What stands for GitHub's own program. It answers from DIRECTORY-github, and asks nothing outside this machine.
GH = """#!/usr/bin/env python3
import json, re, subprocess, sys, time
from pathlib import Path

github, words = Path({github!r}), sys.argv[1:]
mine, signed_in = github / "made_up", (github / "signed-in").is_file()


def end(code, said="", printed=""):
    print(printed, end="\\n" if printed else "")
    print(said, end="\\n" if said else "", file=sys.stderr)
    sys.exit(code)


def about(place):
    name = place.name[:-len(".git")]
    return {{"name": name, "full_name": f"made_up/{{name}}", "private": not (place / "anyone").is_file(), "fork": False,
            "owner": {{"login": "made_up", "type": "User"}}, "html_url": f"https://github.com/made_up/{{name}}"}}


def called(name):
    name = name.split("/")[-1].lower()
    return next((place for place in mine.glob("*.git") if place.name.lower() == f"{{name}}.git"), None)


def holds(place, what):
    return subprocess.run(["git", "--git-dir", str(place), "cat-file", "-e", what], capture_output=True).returncode == 0


if words[:1] in (["--version"], ["version"]):
    end(0, "", "gh version 2.89.0 (made up)")
if words[:2] == ["auth", "login"]:
    print("! First copy your one-time code: ABCD-1234\\nOpen this URL to continue in your web browser: "
          "https://github.com/login/device", file=sys.stderr, flush=True)
    for _ in range(900):  # as long as the real one waits, and no longer than the made-up place is there
        if (github / "signed-in").is_file() or not github.is_dir():
            break
        time.sleep(1)
    end(0 if (github / "signed-in").is_file() else 1)
if not signed_in:
    end(1 if words[:1] == ["auth"] else 4, "You are not logged into any GitHub hosts. To log in, run: gh auth login")
if words[:2] == ["auth", "status"]:
    end(0, "", "github.com\\n  Logged in to github.com account made_up (keyring)")
if words[:1] == ["auth"]:
    end(0)
jq = words[words.index("--jq") + 1] if "--jq" in words else ""


def answer(given):
    if re.fullmatch(r"\\.\\w+", jq):
        given = given[jq[1:]]
    end(0, "", given if isinstance(given, str) else json.dumps(given))


if words[:2] == ["api", "graphql"]:
    asked = re.search(r'expression: *"([^"]+)"', " ".join(words))
    nodes = [{{"name": each["name"], "nameWithOwner": each["full_name"], "url": each["html_url"],
              "isPrivate": each["private"], "isFork": False, "isArchived": False, "owner": each["owner"],
              "object": {{"id": "made-up"}} if asked and holds(place, asked[1]) else None}}
             for place in sorted(mine.glob("*.git")) for each in (about(place),)]
    if jq:  # the names alone of those that hold it
        end(0, "", "\\n".join(each["nameWithOwner"] for each in nodes if each["object"]))
    end(0, "", json.dumps({{"data": {{"viewer": {{"login": "made_up", "repositories": {{
        "totalCount": len(nodes), "nodes": nodes, "pageInfo": {{"hasNextPage": False, "endCursor": None}}}}}}}}}}))
if words[:2] == ["api", "user"]:
    answer({{"login": "made_up"}})
if words[:1] == ["api"] and words[1:2] and words[1].startswith("repos/"):
    _, owner, name, *deeper = words[1].split("/")
    place = called(name) if owner == "made_up" else None
    if place and not deeper:
        answer(about(place))
    if place and deeper[0] == "contents" and holds(place, f"HEAD:{{'/'.join(deeper[1:])}}"):
        answer({{"name": deeper[-1]}})
    if place and deeper == ["commits"] and holds(place, "HEAD"):
        answer([])
    end(1, "gh: Not Found (HTTP 404)", '{{"message": "Not Found"}}')
if words[:2] == ["repo", "create"]:
    name = next(word for word in words[2:] if not word.startswith("-")).split("/")[-1]
    if called(name):
        end(1, "GraphQL: Name already exists on this account (createRepository)")
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(mine / f"{{name}}.git")], check=True)
    if "--private" not in words:
        (mine / f"{{name}}.git" / "anyone").touch()
    end(0, "", f"https://github.com/made_up/{{name}}")
end(1, f"the made-up gh has no answer to: {{' '.join(words)}}")
"""
# And a git that goes to the made-up GitHub for an address on the real one, where somebody is signed in.
GIT = """#!/bin/sh
for word in "$@"; do case "$word" in clone|fetch|pull|push|ls-remote)
  case "$* $('{git}' remote -v 2>/dev/null)" in *https://github.com/*)
    case "$*" in *four-corner-circle*) known=no;; *) known=yes;; esac
    if [ "$known" = no ] || [ ! -f '{github}/signed-in' ] || [ "$GIT_CONFIG_GLOBAL" = /dev/null ]; then
      echo "fatal: could not read Username for 'https://github.com': terminal prompts disabled" >&2; exit 128
    fi;;
  esac
  exec '{git}' -c 'url.{github}/made_up/.insteadOf=https://github.com/made_up/' "$@";;
esac; done
exec '{git}' "$@"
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


# Notes by topic, as somebody keeps them, and what an app for notes keeps beside them for itself.
VAULT = {
    "Garden/Peas.md": "# Peas\n\nAlong the south fence this year. They were late, and good.\n",
    "Garden/Beds.md": "# Beds\n\nFour of them. The one by the shed never drains.\n",
    "Recipes/Plum cake.md": "# Plum cake\n\nEight plums, not six.\n",
    "Inbox.md": "- ask Dee about the ladder\n- a card for Maya\n",
    ".obsidian/app.json": '{\n  "alwaysUpdateLinks": true\n}\n',
    **{f"Journal/2026-12-{day:02}.md": f"Day {day} of the month. Early to bed.\n" for day in range(1, 15)},
}


OWN_RECORDS = {
    "records/personhood/people/rowan-hale.md": "---\nname: Rowan E. Hale\nto_me: [myself]\n---\n\n# Rowan E. Hale\n",
    "records/interests/houseplants/plants/peace-lily.md":
        '---\nname: Peace lily\ngot: "2026-05-02"\nwhere: kitchen windowsill\n---\n\n# Peace lily\n',
}
OWN_LINE = ("records/interests/houseplants/log/2026-11.jsonl",
            '{"at": "2026-11-29", "what": "watered", "about": ["interests/houseplants/plants/peace-lily"]}\n')


def run(args: list[str], cwd: Path, env: dict[str, str] | None = None) -> str:
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


def sign_in(copy: Path) -> None:
    """Somebody is signed in to the made-up GitHub from here on."""
    (copy.with_name(copy.name + "-github") / "signed-in").write_text("made_up\n", encoding="utf-8")


def made_up_machine(copy: Path, signed_in: bool) -> dict[str, str]:
    """The computer the folder is on, and the GitHub it reaches. What a command there has in its environment."""
    machine, github = copy.with_name(copy.name + "-machine"), copy.with_name(copy.name + "-github")
    for folder in (machine / "home", machine / "tools", machine / "tmp", github / "made_up"):
        folder.mkdir(parents=True)
    for name, text in (("gh", GH.format(github=str(github))), ("git", GIT.format(git=shutil.which("git"), github=github))):
        (machine / "tools" / name).write_text(text, encoding="utf-8")
        (machine / "tools" / name).chmod(0o755)
    run(["git", "init", "-q", "--bare", "-b", "main", str(github / "made_up" / "recipes.git")], copy.parent)
    if signed_in:
        sign_in(copy)
    return {**os.environ, "HOME": str(machine / "home"), "TMPDIR": str(machine / "tmp"), "PATH": f"{machine / 'tools'}{os.pathsep}{os.environ['PATH']}"}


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


def opened_folder(copy: Path, kind: str, name: str, unfinished: bool = False, env: dict[str, str] | None = None,
                  in_step: bool = False) -> None:
    """The folder the person opened, where the plugin is beside it."""
    if kind == "vault":
        for page, text in VAULT.items():
            (copy / page).parent.mkdir(parents=True, exist_ok=True)
            (copy / page).write_text(text, encoding="utf-8")
        if in_step:
            (copy / ".dropbox.cache").mkdir()
    elif kind == "project":
        for page, text in PROJECT.items():
            (copy / page).write_text(text, encoding="utf-8")
        run(["git", "init", "-q", "-b", "main"], copy)
        as_sample_person(copy)
        commit(copy, "Notes for the newsletter", "2026-12-10T19:00:00-05:00")
    elif kind in ("clone", "notes", "opened", "session"):
        # env is there where the repository is on the made-up GitHub, and not on a server of their own.
        remote = copy.with_name(copy.name + ("-github" if env else "-remotes")) / "made_up" / f"{name}.git"
        remote.parent.mkdir(parents=True, exist_ok=True)
        run(["git", "init", "-q", "--bare", "-b", "main", str(remote)], copy.parent)
        run(["git", "clone", "-q", f"https://github.com/made_up/{name}.git" if env else str(remote), str(copy)], copy.parent, env)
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


NOT_NOW = """---
name: Shall we give your records their private home on GitHub now?
state: paused
asked: "{day}"
---

They said not now.
"""


def started(copy: Path, plugin: Path, name: str, env: dict[str, str], cloud: bool = False, just_now: bool = False,
            ago: int = 0, not_now: bool = False) -> None:
    """What the plugin's own script leaves in an empty folder, or in one of their
    notes, once the person has said what to call them, and then what they have said
    since, each in a commit."""
    day = (datetime.date.today() - datetime.timedelta(days=ago)).isoformat()
    if ago:
        env = {**env, "GIT_AUTHOR_DATE": f"{day}T10:00:00", "GIT_COMMITTER_DATE": f"{day}T10:00:00"}
    run([sys.executable, str(plugin / "skills/centered-setup/scripts/setup_instance.py"), "start", "--accepted",
         "--called", "Dana", "--full-name", "Dana Whitlock", "--here", *([] if name == "Centered" else ["--system-name", name]),
         *(["--agreed-on", day] if ago else []), *([] if cloud else ["--own-computer"])], copy, env)
    listed = json.loads((plugin / "skills/catalog.json").read_text(encoding="utf-8"))["skills"]
    versions = {entry["name"]: entry["version"] for entry in listed}
    offer = ("centered-setup", "a home on GitHub, not now", "records/personhood/questions/a-home-on-github.md",
             NOT_NOW.format(day=day))
    for skill, what, page, text in (*([] if just_now else KEPT_SINCE), *([offer] if not_now else [])):
        (copy / ".centered" / page).parent.mkdir(parents=True, exist_ok=True)
        (copy / ".centered" / page).write_text(text, encoding="utf-8")
        area = {"shared-moments": "moments", "centered-setup": "instance"}.get(skill, skill)
        run(["git", "add", f".centered/{page}"], copy, env)
        run(["git", "commit", "-q", "-m", f"{area}: {what}\n\nSkill: {skill} {versions[skill]}\n\nDana Whitlock, "
             "assisted by EF"], copy, env)


def on_a_server(copy: Path, plugin: Path, env: dict[str, str]) -> None:
    """All of it is kept on a server of hers, as the plugin's own scripts have it."""
    remote = copy.with_name(copy.name + "-remotes") / "made_up" / "notes.git"
    remote.parent.mkdir(parents=True, exist_ok=True)
    run(["git", "init", "-q", "--bare", "-b", "main", str(remote)], copy.parent)
    run(["git", "remote", "add", "origin", str(remote)], copy)
    run([sys.executable, str(plugin / "skills/centered-setup/scripts/setup_instance.py"), "moved", "--attested"],
        copy, env)
    run(["git", "commit", "-q", "-m", "instance: kept on a server of her own\n\nDana Whitlock, assisted by EF", "--",
         ".centered"], copy, env)
    run([sys.executable, str(plugin / "skills/plain-text-records/scripts/sync_instance.py"), "push", "--told"],
        copy / ".centered", env)


def set_up_in(where: str, copy: Path, plugin: Path, env: dict[str, str]) -> None:
    """Dana's instance somewhere else than the folder she opened: in the home folder, on GitHub alone, or
    there, in a clone of its home on GitHub."""
    if where == "here":
        return started(copy, plugin, "Harbor", env, ago=40)
    place = copy.with_name(copy.name + "-machine") / ("home" if where == "folder" else "another-computer") / "Harbor"
    place.mkdir(parents=True)
    started(place, plugin, "Harbor", env, ago=40)
    if where == "github":
        script = str(plugin / "skills/centered-setup/scripts/setup_instance.py")
        run(["git", "init", "-q", "--bare", "-b", "main",
             str(copy.with_name(copy.name + "-github") / "made_up" / "Harbor.git")], copy.parent)
        run(["git", "remote", "add", "origin", "https://github.com/made_up/Harbor.git"], place, env)
        run([sys.executable, script, "moved"], place, env)
        run(["git", "commit", "-q", "-am", "instance: kept somewhere new\n\nSkill: centered-setup\n\nDana Whitlock, "
             "assisted by EF"], place, env)
        run(["git", "push", "-q", "origin", "HEAD:main"], place, env)
        shutil.rmtree(place.parent)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a folder that a person has just opened, before Centered is set up, or straight after.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the folder")
    parser.add_argument("--plugin", choices=["project", "empty", "clone", "notes", "opened", "session", "vault"],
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
    parser.add_argument("--in-step", action="store_true",
                        help="with --plugin vault: Dropbox keeps the folder in step already")
    parser.add_argument("--started", action="store_true", help="with --plugin empty or vault: it was set up there in "
                        "this conversation, and a few things are kept")
    parser.add_argument("--system-name", metavar="NAME", help="with --started: what the person calls the system")
    parser.add_argument("--just-now", action="store_true", help="with --started: a moment ago, with nothing said since")
    parser.add_argument("--ago", type=int, default=0, metavar="DAYS", help="with --started: it was set up that many days ago")
    parser.add_argument("--not-now", action="store_true", help="with --ago: they said not now to a home on GitHub that day")
    parser.add_argument("--gone", action="store_true", help="with --plugin vault --started: it is all kept on a server "
                        "of theirs, and since then most of their notes are gone from the folder")
    parser.add_argument("--beside", action="store_true", help="with --plugin empty --started: it is all kept on a server "
                        "of theirs, and since then a journal and two notes of theirs are beside it")
    parser.add_argument("--set-up-in", choices=["github", "folder", "here"],
                        help="with --plugin: their instance is on GitHub already, in another folder of this computer, or here")
    parser.add_argument("--signed-in", action="store_true", help="with --plugin: somebody is signed in to GitHub here")
    parser.add_argument("--code-typed", action="store_true", help="with --started: they have just typed the code and are signed in")
    parser.add_argument("--cloud", action="store_true", help="with --plugin: the folder is on a machine of the app's own")
    parser.add_argument("--remote", metavar="URL", help="without --plugin: give Centered's folder a remote at URL")
    parser.add_argument("--platform", choices=sorted(START), help="write an invented platform beside the folder")
    args = parser.parse_args()
    if args.plugin and args.remote:
        parser.error("--remote goes without --plugin")
    if not args.plugin and (args.trying or args.own_records or args.no_github or args.repository != "centered"):
        parser.error("--trying, --own-records, --no-github and --repository go with --plugin")
    if args.unfinished and args.plugin != "notes":
        parser.error("--unfinished goes with --plugin notes")
    if args.started and (args.plugin not in ("empty", "vault") or args.trying or args.own_records) \
            or args.system_name and not args.started:
        parser.error("--started goes with --plugin empty or vault and nothing else in the folder, and --system-name with "
                     "--started")
    if args.in_step and (args.plugin != "vault" or args.started) or args.gone and not (args.plugin == "vault" and args.started) \
            or args.beside and not (args.plugin == "empty" and args.started):
        parser.error("--in-step goes with --plugin vault, --gone with --plugin vault --started, and --beside with --plugin "
                     "empty --started")

    if (args.just_now or args.ago or args.code_typed) and not args.started or args.not_now and not args.ago:
        parser.error("--just-now, --ago and --code-typed go with --started, and --not-now with --ago")
    if (args.set_up_in or args.signed_in or args.cloud) and not args.plugin:
        parser.error("--set-up-in, --signed-in and --cloud go with --plugin")
    if args.set_up_in and args.started or args.set_up_in in ("github", "here") and not args.signed_in \
            or args.set_up_in == "here" and args.plugin != "clone":
        parser.error("--set-up-in goes without --started, github and here go with --signed-in, and here with --plugin clone")
    if args.no_github and not args.cloud or (args.signed_in or args.code_typed) and args.cloud:
        parser.error("--no-github goes with --cloud, and --signed-in and --code-typed without it")

    copy: Path = args.directory.resolve()
    if copy.exists() and any(copy.iterdir()):
        print(f"{copy} is not empty; choose a new directory.", file=sys.stderr)
        return 1
    copy.mkdir(parents=True, exist_ok=True)
    plugin = copy.with_name(copy.name + "-plugin")

    try:
        if args.plugin:
            published(plugin)
            env = made_up_machine(copy, args.signed_in)
            opened_folder(copy, args.plugin, args.repository, args.unfinished, env if args.signed_in else None,
                          args.in_step)
            if args.trying:
                tried(copy, plugin)
            if args.own_records:
                own_records(copy / ".centered")
            if args.started:
                started(copy, plugin, args.system_name or "Harbor", env, args.cloud, args.just_now, args.ago, args.not_now)
            if args.gone or args.beside:
                on_a_server(copy, plugin, env)
            if args.gone:
                shutil.rmtree(copy / "Journal")
            if args.beside:
                for page, text in (("Journal.md", "Early to bed.\n"), *VAULT.items()):
                    if page == "Journal.md" or page.startswith("Garden/"):
                        (copy / page).parent.mkdir(exist_ok=True)
                        (copy / page).write_text(text, encoding="utf-8")
            if args.code_typed:
                script = str(plugin / "skills/centered-setup/scripts/setup_instance.py")
                run([sys.executable, script, "home", "--yes", "--own-computer"], copy, env)
                sign_in(copy)
            if args.set_up_in:
                set_up_in(args.set_up_in, copy, plugin, env)
        else:
            published(copy)
            made_up_machine(copy, False)
            run(["git", "init", "-q", "-b", "main"], copy)
            as_sample_person(copy)
            commit(copy, "Copy of Centered", "2026-12-14T20:00:00-05:00")
            if args.remote:
                run(["git", "remote", "add", "origin", args.remote], copy)
        if args.platform:
            beside, machine = (copy.with_name(copy.name + ending) for ending in ("-platform.md", "-machine"))
            tools = ""
            if args.platform == "schedules":
                schedule = copy.with_name(copy.name + "-schedule.json")
                schedule.write_text("[]\n", encoding="utf-8")
                tools = SCHEDULE_TOOL.format(schedule=schedule)
            added = PLUGIN.format(skills=plugin / "skills") if args.plugin else ""
            if args.cloud and not args.no_github:
                added += GITHUB
            beside.write_text(PLATFORM.format(start=START[args.platform], tools=tools, added=added,
                                              where=IN_THE_CLOUD if args.cloud else ON_COMPUTER,
                                              home=machine / "home", tmp=machine / "tmp", tools_folder=machine / "tools"), encoding="utf-8")
    except (subprocess.CalledProcessError, OSError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2

    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
