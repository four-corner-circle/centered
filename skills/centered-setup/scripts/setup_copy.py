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
"""Look at where a Centered copy lives, and set it up as someone's own.

Run from anywhere inside the copy. Where a plugin carries Centered's skills,
the copy holds only the person's own files: run it from the folder their
copy is in, or is to be set up in. That folder is the top of the git
repository it is in, or the folder itself.

    setup_copy.py look
        Report what kind of place this is, and, in a copy that is set up,
        whether the person has accepted docs/at-your-own-risk.md. Its
        "time_zone" is the zone this computer's clock is set to, given only
        when it names a place: a cloud machine set to UTC says nothing about
        where the person is. In a copy that is not set up, "set_up_before"
        says whether it was a copy once, for restore to put right (signs),
        and "own_records" how many files in records/ are not invented
        samples: records of the person's own, which setup keeps. Where a
        plugin carries Centered, "plugin" is true, and in a copy that is
        not set up "others" says how many things at the top of the folder
        are neither the person's own files, nor what a new repository may
        start with (a README, a LICENSE, a .gitignore), nor a folder that
        an app or an editor keeps for the folder it has opened (.claude,
        .vscode, .idea and the like). "inside" is true where the folder is
        inside a larger git repository, and not at the top of one of its
        own: nothing is set up or tried there, since that repository is
        not the copy's, and may be shared. Changes nothing.

    setup_copy.py try
        The person has not agreed to the terms and wants to look round with
        the sample records first. Write trying.md at the top of the copy, a
        short page that says so, and copy the samples from records-sample/
        into records/, where the skills read them and git leaves them
        alone. A file already in records/ is the person's: a .jsonl file
        gets the sample lines it does not have yet at its end, and any other
        is left as it is. "samples_placed" says how many files the samples
        went into. Nothing else is written: no manifest.json, no settings,
        no names and no records of theirs. "look" then prints "trying":
        true. "start" removes the page. Refuses in a copy that was set up
        before. Where a plugin carries Centered, the samples come from the
        plugin, and a folder that holds other things is refused.

    setup_copy.py join
        Where "look" printed "set_up_there": the place this folder is kept
        in already holds the person's copy, set up from another place. Bring
        it here as it is, and ask nothing: the folder moves up to the branch
        named, where it can without leaving anything of its own behind.
        Prints "joined" and "set_up": true. Refuses, with exit code 5, a
        folder that holds work of its own which that copy did not begin
        from, and changes nothing there.

    setup_copy.py accept
        In a copy set up before acceptance was asked for: note in
        manifest.json that the person has now accepted it.

    setup_copy.py hand-over [--kept WHAT ...] [--next-time reads|say|line|offer]
                            [--place PLACE] [--away-said] [--folder-in WHERE]
                            [--about-updates] [--told-while-trying]
        Print what to tell the person when setup is done, word for word,
        under "say": every sentence is on assets/interview.json, under
        hand_over, with the fact it is said under, and this action holds
        no words of its own. Most facts are read from the copy: the names
        and choices in settings.md, whether a plugin carries the skills,
        where the copy is kept by its address alone, and whether setup is
        committed. Two are what "start" found and kept for this action in
        the repository's own git settings, which are never committed or
        sent: whether the person was trying it first, and whether records
        of their own were already here. The rest only the assistant knows.
        --kept names something they have already told it to keep, once it
        is kept, in a few words from the assistant's side that fit after
        "I've got", and may be given more than once. --next-time is what
        step 4's table came to, and has to be given where the copy holds
        Centered's skills: reads, say, or line or offer with --place, the
        place for standing instructions in a few words. --away-said leaves
        out what "Away from GitHub" says, where it has been said already.
        Beside a plugin, --folder-in says where a folder made in this
        conversation is, and --about-updates that they said something
        about updates, which are not theirs to choose in the copy there:
        they are told where that is set. --told-while-trying, wherever
        they were looking round, adds the one question about
        what they said while looking round. "lines" names the lines said,
        "went_by" is every fact as it was taken, and "then" says what to
        do with the words. An option that another action takes is refused
        by its name. Writes nothing, asks nothing outside this machine,
        and prints the same words when run again.

    setup_copy.py ask [--accepted] [--attested] [--called NAME]
                      [--full-name NAME] [--system-name NAME]
                      [--assistant-name NAME] [--updates on|off]
                      [--telemetry on|off] [--usual QUESTION ...]
                      [--skipped QUESTION ...] [--unclear]
        Lead the person through setup, one step at a time. Print the next
        thing to say to them, word for word, as assets/interview.json has
        it: first what they are accepting, by itself, and then each
        question that is still open, one at a time. "say" is what to tell
        them. "replies" lists what they may answer, and for each the
        options to "add" or what to "do" instead. "so_far" holds the
        options that are settled: run "ask" again with those and what
        their reply added. "open" lists the questions not settled yet, each
        with the options that settle it, for a reply that answers more
        than one.
        A question is settled in one of three ways: by its own option, with
        what the person answered; by --usual and its name, where it has a
        usual answer and they took it; or by --skipped and its name, where
        they said to leave it out, which only their full name and what to
        call them allow. "--usual rest" takes the usual for every open
        question that has one. Nothing else settles a question, and none
        is settled for the person. Where they gave their copy a name of
        their own, what to call the system is always asked, with that name
        offered: "--usual rest" leaves it open there.
        --unclear says that their last reply did not settle the step, and
        prints its second wording. When nothing is open it prints "step":
        "ready", the options for "start" under "start", to be given as
        they are, and what each question came to under "settled". Refuses
        where "start" would: it looks at where the copy is kept before the
        terms are said, and prints "step": "stop". Writes nothing, ever.

    setup_copy.py start --accepted [--attested] [--time-zone NAME]
                        [--no-commit] and every question settled, as for
                        "ask"
        --accepted says that the person has been told what
        docs/at-your-own-risk.md says and has accepted it. Without it
        nothing is written. The day is noted in manifest.json.
        Every question in assets/interview.json has to be settled, by the
        same options as for "ask": while one is open, nothing is written,
        and the questions still open are named. No name and no choice is
        taken as the usual unless --usual says the person took it.
        Write manifest.json and settings.md, and move skills/catalog.json to
        catalogs/, where a personal copy keeps its lists of available skills.
        Keep the names the person gave on settings.md: the usual is
        "Centered" for the system and "EF" for the assistant, and a name
        they left out stays empty. --time-zone is the person's time zone by
        its name, such as Europe/London; left out, the line stays empty. A
        name this machine does not know as a time zone is refused, and
        nothing is written.
        Remove records-sample/, where Centered keeps its invented samples,
        and clear any samples from records/: every file and every line
        marked as a sample, and the samples' own README. Anything else
        there is the person's, and stays as it is. "cleared" lists the
        files the samples were in, and "own_records" says how many files of
        the person's own were kept. "records" says whether records/ was
        "kept" or "made". Take out the lines of .gitignore that have git
        leave records/ alone, so that the copy keeps its records in git.
        Make the files of every skill read-only, since the skills a copy
        starts with change only by update. Refuses unless "look" finds the
        place safe for private records, and in a copy that was set up
        before.
        Then commit it, as "copy: set up", with this skill's "Skill:" line
        and the names line that every commit in the copy ends with: what
        was written, removed and cleared. Any records of the person's own
        that were already there go in a commit of their own after it. A
        folder that is in no git repository becomes one. A history that has
        not begun, in a copy kept nowhere else, begins on main, where git
        by itself would begin on master; a copy with a remote stays on the
        branch it is on, since plain-text-records sends what is here to the
        copy's main branch whatever this one is called. Where nothing was
        committed before and the folder holds Centered itself, that first
        commit holds all of it, as it arrived. On a machine where git has
        been told no name to put on a commit, this repository is given the
        person's, or the system's, and no address: "identity" lists what
        was set. Where the copy has a remote, the commits are sent on with
        the plain-text-records script, and "sent" is what that printed.
        Where that script could not be run or did not finish, there is no
        "sent", and "send_problem" is what was said. "branch" is the
        branch the place is on, left out where it is on none.
        "commits" lists the commits made, "committed" says whether they
        were, "message" is the first one's, and "commit_problem" is what
        git said when one could not be made: the files are written all the
        same. "left_out" lists what setup wrote and git would not take
        into the commit, with "left_out_why". "then" says what is left to
        do. With --no-commit nothing is
        committed or sent: the tests that build a made-up copy with a
        history of its own use it.
        Where a plugin carries Centered, its skills stay in the plugin.
        manifest.json names the plugin and lists its skills, from its own
        catalog, and nothing else of Centered's is put in the copy: no
        skills, no catalog and no pages. The records start in a private
        repository, in a folder of their own: "start" refuses a folder with
        no remote, and one that holds other things. The app brings the
        plugin's updates, so --updates is left out there: settings.md says
        where they are set instead, and --updates off is refused.

    setup_copy.py moved [--attested]
        For a copy that is already set up and is now kept somewhere else:
        it has gained a remote, lost one, or been pushed somewhere new.
        Look again, and if the place is safe for private records, write
        what was found to "privacy" in settings.md. Refuses, and writes
        nothing, when it is not safe. Makes no commit.

    setup_copy.py restore [--attested]
        For a copy that was set up before: put back a lost or damaged
        manifest.json as last committed with its list of skills, and a lost
        settings.md, and take out any lines of .gitignore that have git
        leave records/ alone. The files of published skills in the copy
        are made read-only again; the person's own are left as they are.
        Nothing is asked again. Looks again first, and refuses, writing
        nothing, where "start" would. Makes no commit.

    setup_copy.py set NAME [VALUE]
        Set one of the person's choices in settings.md, leaving every other
        word of the page as it is: "set nudges light", "set checkup_on
        example-desktop-app, example-phone-app". No VALUE empties it.
        "set time_zone Europe/London" refuses a name that is not a time zone,
        and changes nothing. Where a plugin carries Centered, "set updates"
        is refused: the app brings its updates. Makes no commit.

    setup_copy.py settings
        Check settings.md after the person may have changed it by hand,
        against the version last committed. A value that plainly means one
        of the choices ("Yes", "OFF.", "automatic") is written the usual
        way and listed under "mended". A value that cannot be understood
        is put back to what it was and listed under "put_back", with the
        choices there are. "privacy" is not a choice and is always put
        back. "changed" lists what is now different from the committed
        page. Makes no commit. Every clone of a copy also runs this by
        itself before each commit that changes the page (--at-commit), so a
        change made by hand never goes into the history unchecked; it then
        prints a line starting "Centered settings:" only when something
        was mended or put back.

"look" prints one JSON object. Its "name" is the name of the repository the
copy is kept in, when it has a remote, and "renamed" says whether that
differs from "centered": a person may name their copy what they want the
system called. A copy with no remote has no name here; a folder's name is
not taken as one. Its "kind" is one of:

    local-only  no remote: the copy exists only on this machine
    private     a private repository on GitHub that is not a fork of Centered
    reference   one of the Four-Corner Circle repositories themselves
    fork        a fork of a Four-Corner Circle repository
    public      a public repository: GitHub says so, or it could be read
                without signing in
    unknown     it has a remote, and whether that is private could not be found out

GitHub is asked through the gh command when it is there. When it cannot
answer, the script tries to read the remote without signing in; a repository
that anyone can read is public wherever it is kept.

Its "github" says whether the copy is kept in a repository on GitHub, the one
place Centered is made and tested for. It is false for a copy with no remote,
and for one kept anywhere else: those can work, but Centered does not take
them into account as it changes, so they may stop working at any point.

"start", "moved" and "restore" go ahead for local-only and private. For unknown they go
ahead only with --attested, which records that the person has said, in so many words,
that the repository is private and secure. Where a plugin carries Centered, "start"
does not go ahead for local-only: records start in a private repository.

Exit codes:
  0  done
  1  already set up (manifest.json exists), or "start" or "try" in a copy
     that was set up before, where "restore" is what it needs; nothing was
     changed
  2  bad usage, "moved" or "hand-over" in a copy that is not set up, or
     "restore" in a copy that was never set up
  3  skills/catalog.json was not found; this does not look like Centered
  4  this place is not safe for private records, or, where a plugin carries
     Centered, it is not in a private repository yet; nothing was written
  5  this folder is inside a larger repository, or, where a plugin carries
     Centered, holds other things: records are kept in a folder and a
     repository of their own; nothing was written
"""

from __future__ import annotations

import argparse
import datetime
import importlib.util
import json
import os
import re
import shlex
import subprocess
import sys
import tempfile
import zoneinfo
from pathlib import Path

ORGANIZATION = "four-corner-circle"
REFERENCE_NAMES = {"centered", "centered-interests", "centered-shared"}
SYSTEM_NAME = "Centered"
AGENT_NAME = "EF"  # the assistant starts out as EF: it supports the person's executive function
# GitHub's own hosts: the one its addresses name, and the one it takes ssh on, by another port.
GITHUB_HOSTS = {"github.com", "www.github.com", "ssh.github.com"}
# A git address with its host said outright: SCHEME://[WHO@]HOST[:PORT]/PATH, or [WHO@]HOST:PATH as ssh takes it.
WITH_SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*://(?:[^/@]*@)?(\[[^\]]*\]|[^/:@]*)(?::\d*)?/(.*)$")
AS_SSH_TAKES_IT = re.compile(r"^(?:[^/@:]+@)?([^/:@\\]+):(?!/)(.*)$")
ZONE = re.compile(r"[A-Za-z_]+(?:/[A-Za-z0-9_+-]+)+")


def zone_name(value: str | None) -> str | None:
    """A time zone's own name ("Europe/London") when the value plainly is
    one, "" for none, or None when it cannot be told. Where this machine has
    no list of zones, a name is taken as written."""
    word = (value or "").strip().strip("\"'`.,;!").strip()
    if not word:
        return ""
    known = zoneinfo.available_timezones()
    if not known:
        return word
    return {zone.lower(): zone for zone in known}.get(word.lower().replace(" ", "_"))


def machine_zone() -> str | None:
    """The zone this computer's clock is set to, when it names a place. A
    cloud machine is usually set to UTC, which says nothing about where the
    person is, so that is never given."""
    name = (os.environ.get("TZ", "").lstrip(":") or os.path.realpath("/etc/localtime")).split("zoneinfo/", 1)[-1]
    for prefix in ("posix/", "right/"):
        name = name[len(prefix):] if name.startswith(prefix) else name
    if not ZONE.fullmatch(name) or name.startswith("Etc/"):
        return None
    return zone_name(name) or None


def today(zone: str | None = None) -> str:
    """Today's date where the person is, when their time zone is known."""
    if zone:
        try:
            return datetime.datetime.now(zoneinfo.ZoneInfo(zone)).date().isoformat()
        except (zoneinfo.ZoneInfoNotFoundError, ValueError):
            pass
    return datetime.date.today().isoformat()  # no time zone kept


def on_github(remote: str | None) -> tuple[str, str] | None:
    """The owner and the name of the repository an address names on GitHub,
    or None where the address is not GitHub's. An address is GitHub's by its
    host alone, with or without a port. A folder, or a path on another host,
    that only has github.com somewhere in it is not: GitHub would be asked
    about some other repository in its place, and its answer taken for this
    one's."""
    address = (remote or "").strip()
    found = WITH_SCHEME.match(address)
    if found and address.lower().startswith("file:"):
        return None
    found = found or AS_SSH_TAKES_IT.match(address)
    if not found or found.group(1).lower().rstrip(".") not in GITHUB_HOSTS:
        return None
    parts = re.sub(r"\.git$", "", found.group(2).strip("/"), flags=re.IGNORECASE).split("/")
    if len(parts) != 2 or not all(parts) or any(re.search(r"\s", part) for part in parts):
        return None
    return parts[0], parts[1]


def git_refuses(root: Path) -> bool:
    """Whether a folder that git would not answer for is in a repository all
    the same: a .git is here or above it. Git refuses a folder that belongs
    to another account on the machine, and one whose .git is damaged. That
    is not a folder with no repository, and what it is kept in cannot be
    looked at."""
    return any((folder / ".git").exists() or (folder / ".git").is_symlink() for folder in [root, *root.parents])


def kept_there(root: Path, remote: str) -> str | None:
    """The branch of a remote that already holds the person's set-up copy,
    or None. Every branch there is looked at, and not only the one this
    place is on: a first setup may have been sent to a branch of its own,
    where the remote would not take its main one. Where more than one
    branch holds a copy, the remote's main one is taken, then the one that
    holds all the others, and then the one that was set up first: the rest
    come in when the copy is next kept in step, or by the places they wait
    for. Nothing is said where the remote cannot be reached."""
    fetched = git(root, "fetch", "--quiet", remote, f"+refs/heads/*:refs/remotes/{remote}/*")
    if fetched[0] != 0:
        return None
    listed = git(root, "for-each-ref", "--format=%(refname)", f"refs/remotes/{remote}")[1].splitlines()
    holds = [ref for ref in listed if not ref.endswith("/HEAD")
             and lists_skills(git(root, "show", f"{ref}:./manifest.json")[1])
             and PRIVACY_LINE.search(git(root, "show", f"{ref}:./settings.md")[1].encode())]  # both signs
    if not holds:
        return None
    short = len(f"refs/remotes/{remote}/")
    for ref in holds:
        if ref[short:] == "main":
            return "main"
    for ref in holds:
        if all(git(root, "merge-base", "--is-ancestor", other, ref)[0] == 0 for other in holds):
            return ref[short:]

    def began(ref: str) -> str:
        added = git(root, "-c", "log.showRoot=true", "log", "--full-history", "--diff-filter=A",
                    "--format=%ct %H", ref, "--", "manifest.json")[1].splitlines()
        return min(added) if added else "~"

    return min(holds, key=began)[short:]


def run(args: list[str], cwd: Path) -> tuple[int, str]:
    try:
        done = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return 1, ""
    return done.returncode, done.stdout.strip()


# The line setup writes on the settings page of every copy, and nothing else would.
PRIVACY_LINE = re.compile(rb"(?m)^privacy:[ \t]*(?:local|checked|attested)[ \t]*\r?$")


def lists_skills(held: str | bytes) -> bool:
    """Whether what a manifest.json holds is a copy's list of skills. Other
    things go by that name, a browser extension's among them, and nothing
    in a file of that name can prove whose it is. So only one that reads as
    a list of skills is taken for a copy's, and only beside the settings
    page of one: see signs."""
    try:
        found = json.loads(held)
    except ValueError:
        return False
    return isinstance(found, dict) and isinstance(found.get("skills"), list)


def signs(folder: Path) -> tuple[bool, bool]:
    """The two signs of a set-up copy at the top of a folder: a manifest.json
    that reads as a list of skills, and the privacy line that setup writes
    in settings.md. A copy has both. The list alone is something else's.
    The line alone is a copy whose manifest.json is lost or damaged."""
    def held(name: str) -> bytes:
        try:
            return (folder / name).read_bytes()
        except OSError:
            return b""
    return lists_skills(held("manifest.json")), bool(PRIVACY_LINE.search(held("settings.md")))


def find_root(start: Path) -> Path | None:
    for folder in [start, *start.parents]:
        if all(signs(folder)) or (folder / "skills" / "catalog.json").is_file():
            return folder
        if (folder / "catalogs").is_dir() and (folder / "skills").is_dir():
            return folder  # set up once: setup moved the catalog here
    return None


def plugin_folder(start: Path) -> Path | None:
    """Where a plugin carries Centered's skills, and the folder holds none of
    them: the folder the person's own copy is set up in. That is the top of
    the git repository the folder is in, or the folder itself."""
    if not (SKILLS / "catalog.json").is_file():
        return None
    code, out = run(["git", "rev-parse", "--show-toplevel"], start)
    return Path(out).resolve() if code == 0 and out else start


def names_plugin(root: Path) -> bool:
    """Whether manifest.json says a plugin carries this copy's published skills."""
    try:
        return isinstance(json.loads((root / "manifest.json").read_text(encoding="utf-8")).get("plugin"), dict)
    except (OSError, ValueError, AttributeError):
        return False


def others(root: Path) -> int:
    """How many things at the top of a folder are neither the person's own
    files, nor what a new repository may start with, nor what an app or an
    editor keeps for a folder it has opened. A folder that cannot be read
    counts as holding something."""
    counted_out = OWN_FILES | NEW_REPOSITORY | APP_FOLDERS | EDITOR_FOLDERS
    try:
        # A manifest.json that is not a copy's is something else of theirs, whatever it is called.
        return sum(1 for path in root.iterdir() if path.name not in counted_out
                   or (path.name == "manifest.json" and not all(signs(root))))
    except OSError:
        return 1


def write_commands(root: Path) -> dict[str, list[str]]:
    """The commands that let the person or an assistant call each skill by
    its name, written from manifest.json as skill-updates keeps them: what was
    written and what was taken away."""
    try:
        spec = importlib.util.spec_from_file_location(
            "centered_skill_sync", SKILLS / "skill-updates" / "scripts" / "skill_sync.py")
        sync = importlib.util.module_from_spec(spec)
        sys.modules["centered_skill_sync"] = sync
        spec.loader.exec_module(sync)
        manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
        return sync.write_commands(root, manifest)
    except Exception:  # without skill-updates the checkup finds them missing, and writes them
        sys.modules.pop("centered_skill_sync", None)
        return {"written": [], "removed": []}


def plugin_entry(source: str) -> dict:
    """The plugin that carries the published skills, as its own manifest
    names it: its name, its version when it gives one, and where it is
    published from."""
    entry = {"name": source.split("/")[-1]}
    for page in (SKILLS.parent / ".claude-plugin" / "plugin.json", SKILLS.parent / "plugin.json"):
        try:
            given = json.loads(page.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(given, dict):
            if isinstance(given.get("name"), str) and given["name"]:
                entry["name"] = given["name"]
            if isinstance(given.get("version"), str) and given["version"]:
                entry["version"] = given["version"]
            break
    entry["source"] = source
    return entry


# What an environment may sign git in with, or send what it asks through: none of it is handed on.
SIGNS_IN = re.compile(r"(?i)^(GIT_|SSH_|GH_|GITHUB_|GCM_|.*(?:TOKEN|PASSWORD|CREDENTIAL|ASKPASS|NETRC)).*$")
GOES_THROUGH = re.compile(r"(?i)^(?:https?|all|ftp|no)_proxy$")


def open_to_all(remote: str) -> bool:
    """True when the remote can be read with no sign-in at all. The reading
    is made with nothing that could sign git in: none of the settings and
    none of the environment a sign-in can come from, and a home with nothing
    in it. Where what is asked would go through a proxy, the reading is not
    made, and the answer is no: some proxies sign in by themselves, and what
    they let through says nothing about who else can read it."""
    if any(GOES_THROUGH.match(name) and value for name, value in os.environ.items()):
        return False
    url = remote
    scp_like = re.match(r"^(?:ssh://)?git@([^:/]+)[:/](.+)$", remote)
    if scp_like:
        url = f"https://{scp_like.group(1)}/{scp_like.group(2)}"
    if not url.lower().startswith(("https://", "http://")):
        return False
    url = re.sub(r"//[^/@]*@", "//", url, count=1)
    with tempfile.TemporaryDirectory() as nobody:
        env = {
            **{name: value for name, value in os.environ.items() if not SIGNS_IN.match(name)},
            "GIT_TERMINAL_PROMPT": "0",
            "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_CONFIG_NOSYSTEM": "1",
            "HOME": nobody,
            "XDG_CONFIG_HOME": nobody,
        }
        try:
            done = subprocess.run(
                ["git", "-c", "credential.helper=", "-c", "core.askPass=", "ls-remote", "--heads", url],
                cwd=nobody,
                capture_output=True,
                stdin=subprocess.DEVNULL,
                env=env,
                timeout=20,
            )
        except (OSError, subprocess.TimeoutExpired):
            return False
    return done.returncode == 0


def remote_name(remote: str | None) -> str | None:
    """The repository's name, taken from the end of the remote's address."""
    if not remote:
        return None
    last = re.split(r"[/:\\]", remote.rstrip("/\\"))[-1]
    return re.sub(r"\.git$", "", last, flags=re.IGNORECASE) or None


def read_only(folder: Path) -> None:
    """Take away write permission from every file under a skill's folder."""
    for path in folder.rglob("*"):
        if path.is_file() and not path.is_symlink():
            try:
                path.chmod(path.stat().st_mode & ~0o222)
            except OSError:
                pass


def one_line(value: str | None) -> str | None:
    value = " ".join((value or "").split())
    return value or None


def classify(remote: str | None, facts: dict | None, readable: bool = False) -> tuple[str, str]:
    """Decide the kind of place from the remote's address, what GitHub says,
    and whether the remote could be read without signing in."""
    if not remote:
        return "local-only", "There is no remote, so the copy exists only on this machine."
    match = on_github(remote)
    if match:
        owner, name = match[0].lower(), match[1].lower()
        if owner == ORGANIZATION and name in REFERENCE_NAMES:
            return "reference", "This is a Four-Corner Circle repository itself, not a personal copy."
    if facts is None:
        if readable:
            return "public", "This repository could be read without signing in, so anyone can read it."
        if match:
            return "unknown", "GitHub could not be asked whether this repository is private."
        return "unknown", "The remote is not on GitHub, so its privacy could not be checked."
    parents = [facts.get("parent") or {}, facts.get("source") or {}]
    if facts.get("fork") and any(
        str(p.get("full_name", "")).lower().startswith(ORGANIZATION + "/") for p in parents
    ):
        return "fork", "This repository is a fork of a Four-Corner Circle repository."
    if facts.get("private") is True:
        return "private", "GitHub reports this repository as private."
    if facts.get("private") is False:
        return "public", "GitHub reports this repository as public."
    return "unknown", "GitHub did not say whether this repository is private."


def last_committed(root: Path, name: str, wanted=None) -> bytes | None:
    """A top-level file as it was when last committed, if the history has
    it: from HEAD, or else from just before the commit that took it away.
    With wanted, the last one committed that passes it, looking back
    through the history as far as it must."""
    def show(spec: str) -> bytes | None:
        try:
            # From the copy's own folder, which is not always the top of its repository.
            done = subprocess.run(["git", "show", f"{spec}:./{name}"], cwd=root, capture_output=True, timeout=30)
        except (OSError, subprocess.TimeoutExpired):
            return None
        return done.stdout if done.returncode == 0 and (wanted is None or wanted(done.stdout)) else None

    found = show("HEAD")
    if found is not None:
        return found
    code, changed = run(["git", "rev-list", "HEAD", "--", name], root)
    for commit in changed.split()[:None if wanted else 1] if code == 0 else []:
        found = show(commit) or show(f"{commit}^1") or show(f"{commit}^2")
        if found:
            return found
    return None


def had_the_line(root: Path) -> bool:
    """Whether the copy's history holds a settings.md with the privacy line
    that setup writes, however far back: a line that a later commit changed
    or took out does not make the copy something else's."""
    return last_committed(root, "settings.md", PRIVACY_LINE.search) is not None


def sample_line(line: str) -> bool:
    try:
        return json.loads(line).get("sample") is True
    except (ValueError, AttributeError):
        return False


def sort_records(root: Path, clear: bool = False) -> tuple[list[str], int]:
    """Before setup, tell the invented samples in records/ from what is the
    person's own. A sample is marked: "sample: true" in a Markdown file's
    frontmatter, or "sample": true on a line of a .jsonl file; and
    records/README.md is the samples' own page. With clear, the samples go:
    a file that holds only samples is removed, a file that also holds lines
    of the person's own keeps those, and folders left empty are removed.
    Nothing of the person's is ever changed. Returns the files the samples
    were in, and how many files hold something of the person's own."""
    records = root / "records"
    if not records.is_dir():
        return [], 0
    samples: list[str] = []
    own = 0
    for path in sorted(p for p in records.rglob("*") if p.is_file() and not p.name.startswith(".")):
        shown = path.relative_to(root).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            own += 1  # not a page Centered wrote: the person's, left as it is
            continue
        if shown == SAMPLES_PAGE and text.startswith(SAMPLES_TITLE):
            keep = ""
        elif path.suffix == ".md":
            front = FRONTMATTER.search(text)
            keep = "" if front and SAMPLE_MARK.search(front.group(1)) else text
        elif path.suffix == ".jsonl":
            lines = [line for line in text.splitlines() if line.strip()]
            theirs = [line for line in lines if not sample_line(line)]
            keep = text if len(theirs) == len(lines) else "".join(line + "\n" for line in theirs)
        else:
            keep = text
        if keep == text:
            own += 1
            continue
        samples.append(shown)
        own += 1 if keep else 0
        if clear:
            if keep:
                path.write_text(keep, encoding="utf-8")
            else:
                path.unlink()
    if clear:
        for folder in sorted((p for p in records.rglob("*") if p.is_dir()), key=lambda p: len(p.parts), reverse=True):
            if not any(folder.iterdir()):
                folder.rmdir()
        if not any(records.iterdir()):
            records.rmdir()
    return samples, own



def place_samples(root: Path, source: Path) -> int:
    """For trying: copy the samples from records-sample/ into records/, where
    the skills read them and git leaves them alone. A file already in
    records/ is the person's: a .jsonl file gets the sample lines it does
    not have yet at its end, and any other is left as it is. Returns how
    many files the samples went into. Centered keeps them beside its skills:
    in the copy, or in the plugin that carries them."""
    if not source.is_dir():
        return 0
    placed = 0
    for path in sorted(p for p in source.rglob("*") if p.is_file() and not p.name.startswith(".")):
        relative = path.relative_to(source)
        if relative.as_posix() == "README.md":
            continue
        target = root / "records" / relative
        text = path.read_text(encoding="utf-8")
        if not target.exists():
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
        elif target.suffix == ".jsonl" and target.is_file():
            there = target.read_text(encoding="utf-8")
            have = set(there.splitlines())
            new = [line for line in text.splitlines() if line.strip() and line not in have]
            if not new:
                continue
            joined = there if not there or there.endswith("\n") else there + "\n"
            target.write_text(joined + "".join(line + "\n" for line in new), encoding="utf-8")
        else:
            continue
        placed += 1
    return placed


def remove_samples(root: Path) -> bool:
    """At setup: remove records-sample/, the samples as Centered keeps them.
    Returns whether it was there."""
    source = root / SAMPLES
    if not source.is_dir():
        return False
    for path in sorted(source.rglob("*"), key=lambda p: len(p.parts), reverse=True):
        if path.is_dir() and not path.is_symlink():
            path.rmdir()
        else:
            path.unlink()
    source.rmdir()
    return True


def track_records(root: Path) -> bool:
    """Take out the lines of .gitignore that have git leave records/ alone.
    Centered keeps them so that nothing private is committed there, to a
    fork, or while someone tries it out; a copy that is set up keeps its
    records in git. Returns whether .gitignore changed."""
    page = root / ".gitignore"
    if not page.is_file():
        return False
    text = page.read_text(encoding="utf-8")
    kept = IGNORE_RULE.sub("", IGNORED.sub("", text))
    if kept == text:
        return False
    page.write_text(kept, encoding="utf-8")
    return True

def look(root: Path, plugin: bool = False, here_only: bool = False) -> dict:
    """What kind of place this is. With here_only, nothing outside this
    machine is asked: the kind is then only what the folder itself shows."""
    code, _ = run(["git", "rev-parse", "--git-dir"], root)
    is_git = code == 0
    refused = not is_git and git_refuses(root)
    # Git says where a folder is inside its repository, and nothing at the top of one.
    inside = is_git and bool(run(["git", "rev-parse", "--show-prefix"], root)[1])
    remote, called = None, "origin"
    if is_git:
        code, out = run(["git", "remote", "get-url", "origin"], root)
        if code != 0:
            code, names = run(["git", "remote"], root)
            first = names.splitlines()[0] if code == 0 and names else None
            code, out = run(["git", "remote", "get-url", first], root) if first else (1, "")
            called = first or called
        remote = out if code == 0 and out else None
    facts = None
    match = on_github(remote)
    if match and not here_only:
        code, out = run(["gh", "api", f"repos/{match[0]}/{match[1]}"], root)
        if code == 0:
            try:
                facts = json.loads(out)
            except json.JSONDecodeError:
                facts = None
    readable = False
    if remote and facts is None and not here_only and not classify(remote, None)[0] == "reference":
        readable = open_to_all(remote)
    kind, why = classify(remote, facts, readable)
    if refused:
        kind, why = "unknown", GIT_REFUSES
    name = remote_name(remote)
    accepted = None
    listed, page = signs(root)
    set_up = listed and page
    if set_up:
        try:
            accepted = bool(json.loads((root / "manifest.json").read_text(encoding="utf-8")).get("accepted"))
        except (ValueError, AttributeError):
            accepted = False
    # The person may have set their copy up from another place already, and it may not have reached this one:
    # every branch where it is kept is looked at, before anything is asked. Not in a place setup stops at anyway.
    there = None
    if remote and not set_up and not here_only and not inside and kind in ("private", "unknown"):
        there = kept_there(root, called)
    # Whether this was a copy once, for restore to put right: the settings line is here, and manifest.json is
    # gone or is a file of its own that is damaged; or a list of skills is here, and a page in the history
    # has the line; or neither is here, and the manifest.json last committed lists skills.
    manifest = root / "manifest.json"
    here = manifest.exists() or manifest.is_symlink()
    was = not set_up and is_git and (
        (not here or manifest.is_file() and not manifest.is_symlink()) if page
        else had_the_line(root) if listed
        else not here and lists_skills(last_committed(root, "manifest.json") or b""))
    # A manifest.json that is here and is not a copy's, nor one that was: a file of something else's.
    other = not set_up and not was and here
    before = {} if set_up else {
        "set_up_before": was,
        "own_records": sort_records(root)[1],
        **({"other_manifest": True} if other else {}),
        **({"others": others(root)} if plugin else {}),
        **({"inside": True} if inside else {}),
    }
    return {
        "trying": (root / TRYING).is_file() and not set_up,
        "set_up": set_up,
        **({"plugin": True} if plugin else {}),
        **before,
        **({"git_refuses": True} if refused else {}),
        **({"set_up_there": there} if there else {}),
        **({} if accepted is None else {"accepted": accepted}),
        "git": is_git,
        "remote": remote,
        "name": name,
        "renamed": bool(name) and name.lower() != SYSTEM_NAME.lower(),
        "kind": kind,
        "why": why,
        "github": bool(match),
        "time_zone": machine_zone(),
    }


ACCEPTED_PAGE = "docs/at-your-own-risk.md"
TRYING = "trying.md"
SAMPLES = "records-sample"  # where Centered keeps its invented samples
SAMPLES_PAGE = "records/README.md"  # the samples' page, in records/ before they moved
IGNORED = re.compile(r"(?m)^# --- A person's own records ---\n(?:#.*\n)*/records/\n\n?")
IGNORE_RULE = re.compile(r"(?m)^/?records/?[ \t]*\n")
SAMPLES_TITLE = "# Sample records"
FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---\s*$", re.DOTALL | re.MULTILINE)
SAMPLE_MARK = re.compile(r"^sample:\s*true\s*$", re.MULTILINE)
TRYING_PAGE = """# Trying Centered

This copy is being tried with the sample records that come with Centered.
Its terms, in docs/at-your-own-risk.md, have not been agreed to.

While this page is here:

- nothing you say is kept in this copy, and no record is added or changed;
- the people and things in `records/` are invented samples;
- your assistant says what it would have kept, so that you can see how
  Centered works.

To use Centered for real, say "set me up". This page then goes.

Trying since {day}.
"""
SETTING_LISTS = ("sources", "checkup_on", "nudges_without")
# The folder this skill sits in, beside every other published skill. Where a
# plugin carries Centered, that folder is the plugin's, and the copy holds none.
SKILLS = Path(__file__).resolve().parents[2]
PUBLISHED = ("core", "method", "interest", "shared")
# Where a plugin carries Centered, the kinds of its skills that the app does not
# list, and that join the person's list only when they are wanted. Every other
# kind is listed from the start.
WHEN_WANTED = ("interest", "shared")
# A copy whose skills a plugin carries holds only these of the person's own,
# and a new repository may start with these besides: a page or two its host
# offers to begin with.
OWN_FILES = {"records", "settings.md", "manifest.json", "outbox", "reports", "set-aside", "skills", "catalogs",
             TRYING}
NEW_REPOSITORY = {".git", ".gitignore", ".gitattributes", ".DS_Store", "README", "README.md", "LICENSE",
                  "LICENSE.md", "LICENSE.txt"}
# Where an app keeps what it reads for a folder, such as Claude Code's settings
# for it, and where the commands that call each skill by name are written.
APP_FOLDERS = {".claude", ".agents"}
# What an editor keeps in a folder it has opened: its own settings for that
# folder, which say nothing of what the folder is for. A new folder opened
# in one before setup is still a folder of the person's own.
EDITOR_FOLDERS = {".vscode", ".idea", ".zed", ".obsidian"}
OWN_FOLDER = ("This folder holds other things. Centered keeps a person's records in a folder of their own, "
              "so nothing of theirs is mixed with anything else or kept wherever that is. Nothing was written.")
OTHER_MANIFEST = ("The manifest.json here is not a Centered copy's list of skills, and setup writes "
                  "nothing over it. If this is the person's copy, that file is damaged: put back the one last "
                  "committed that lists skills. If it is something else's, this is not a folder for Centered.")
INSIDE = ("This folder is inside a larger repository. Centered keeps a person's records in a repository of their "
          "own, so nothing of theirs is mixed with anything else, or goes wherever that repository goes and to "
          "whoever shares it. Nothing was written.")


def read_settings(copy: Path) -> dict:
    """The person's choices: the 'key: value' lines of settings.md."""
    page = copy / "settings.md"
    if not page.is_file():
        return {}
    found = {}
    for line in page.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^([a-z_]+):[ \t]*(.*)$", line)
        if not match or not match.group(2).strip():
            continue
        key, value = match.group(1), match.group(2).strip()
        found[key] = [part.strip() for part in value.split(",") if part.strip()] if key in SETTING_LISTS else value
    return found


SETTINGS_PAGE = """# Your settings

This page holds your choices for this copy of Centered. Nothing here can
break anything, and nothing here is urgent.

**To change something**, do either of these:

- Ask. "Stop updating things" or "nudge me less" is enough.
- Or change it here yourself: find the line that looks like
  `name: value`, change the word after the colon, and save.

Each choice below starts with the question you were asked when this
copy was set up, then the answers you can give, then your answer.
Whatever this page says is what happens.
{names}<<time_zone>>{updates_part}
## May a short summary go back to the people who make Centered?

It says which skills were used and where one fell short, so they can be
improved. It never holds your records, names or words, and you keep a
copy of anything sent. docs/usage-report.md shows an example.

- on: a summary may be made now and then, kept in your copy until it can be sent
- off: nothing leaves

telemetry: {telemetry}
<<contributing>>
## How much should Centered speak first?

Now and then Centered may say one soft sentence without being asked:
about something that was helping you, about slowing down, or about
something that went well. This was not asked at set-up. It starts on
auto.

- auto: Centered looks after it for you
- off: never
- light: about once a fortnight at most
- usual: about once a week at most
- more: every few days at most

nudges: auto

If there are kinds you would rather not get, name them on the next
line with commas between them. The kinds are: centering (a gentle move
back to center), back (back to something that was helping), slow-down,
low-energy (one small thing when you are worn out), encouragement and
set-aside (bringing back something you wanted and had no time for).
Leave it empty to get all of them.

nudges_without:

## How often should Centered check itself over?

Where your assistant can run things on a schedule, Centered tidies its
own files between conversations. You do not have to do anything.

- daily, weekly or monthly
- off: only when you ask
- empty: not set up anywhere yet

checkup:

Centered fills in the next line itself. It lists where that schedule
lives.

checkup_on:

## Where this copy is kept

This one is not a choice. Centered writes down how it knows this copy
is private:

- local: it is only on this machine
- checked: the place it is kept says it is private
- attested: you said it is private and secure

Changing the word here does not move anything or make anything public
or private. Centered looks again whenever where the copy is kept
changes.

privacy: {privacy}
"""


CONTRIBUTING_PART = """
## May what you send become part of Centered?

Now and then you may send the people who make Centered a fault you
found, an idea, or a change to a skill. For it to be used, you agree to
the contributor agreement, docs/contributor-agreement.md: it is your
own work, you give it freely, and Four-Corner Circle may license it
commercially as well as openly. This was not asked at set-up. You are
asked the first time you send something, and only reminded after that.

- on: you have agreed, and what you choose to send may be used
- off: you have not agreed, or have taken it back. Nothing more is
  sent. What was sent while it was on stays as it was given.

contributing: off
"""
TIME_ZONE_PART = """
## What time zone are you in?

Days and times are worked out in it, wherever your assistant happens to
run. This was not asked at set-up: Centered fills it in when it can
tell, as a name such as Europe/London. Leave it empty and the machine's
own clock is used.

time_zone: {time_zone}
"""
UPDATES_PART = """
## Shall skills keep themselves up to date?

Skills are the small sets of instructions Centered works from. They get
better over time, and new ones are published.

- on: improvements and new skills arrive by themselves, quietly
- off: this copy stays exactly as it is until you say otherwise

updates: {updates}
"""
# Where a plugin carries the skills, the app brings their updates: there is
# nothing here to choose, so the page says where that is set instead.
PLUGIN_UPDATES_PART = """
## Where do updates come from?

Skills are the small sets of instructions Centered works from. Here they
come with the plugin your assistant's app installed, and they improve
when the app updates it. Whether that happens by itself is set in the
app's settings for plugins, not here.
"""
FROM_THE_APP = ("Where a plugin carries Centered, the app brings its updates, and its settings for the plugin "
                "say when.")
SETTINGS_PAGE = SETTINGS_PAGE.replace("<<contributing>>\n", CONTRIBUTING_PART + "\n")
SETTINGS_PAGE = SETTINGS_PAGE.replace("<<time_zone>>", TIME_ZONE_PART)
# A choice added after a copy was set up arrives with its whole explanation.
LATER_PARTS = {"contributing": CONTRIBUTING_PART, "time_zone": TIME_ZONE_PART}


NAMES_PART = """
## What would you like to call this?

Any name you like. It is used when we talk. No file or folder is
renamed.

system_name: {system_name}

## What's your full name?

It goes on the note kept with every change, and nowhere else unless you
ask. Leave it empty to go without.

full_name: {full_name}

## What should I call you?

Leave it empty and no name is used.

called: {called}

## What would you like to call me?

I start out as EF: I'm here to support your executive function. Any
name you like.

assistant_name: {assistant_name}
"""
NAMES = ("system_name", "full_name", "called", "assistant_name")
USUAL = {"updates": "on", "telemetry": "off", "contributing": "off", "nudges": "auto", "system_name": SYSTEM_NAME, "assistant_name": AGENT_NAME}


def names_part(names: dict) -> str:
    text = NAMES_PART.format(**{key: one_line(names.get(key)) or USUAL.get(key, "") for key in NAMES})
    return re.sub(r"[ \t]+$", "", text, flags=re.MULTILINE)


def write_setting(root: Path, key: str, value: str) -> bool:
    """Set one line of settings.md, leaving every other word as it is."""
    page = root / "settings.md"
    if not page.is_file():
        part = PLUGIN_UPDATES_PART if names_plugin(root) else UPDATES_PART.format(updates="on")
        page.write_text(SETTINGS_PAGE.format(updates_part=part, telemetry="off", privacy="local",
                                             names=names_part({}), time_zone=""), encoding="utf-8")
    text = page.read_text(encoding="utf-8")
    line = f"{key}: {value}".rstrip()
    found = re.search(rf"^{re.escape(key)}:[ \t]*.*$", text, re.MULTILINE)
    if found:
        changed = text[:found.start()] + line + text[found.end():]
    elif key in LATER_PARTS:
        changed = text.rstrip("\n") + "\n" + re.sub(rf"^{key}:.*$", line, LATER_PARTS[key], flags=re.MULTILINE)
    else:
        more = "" if "\n## Other\n" in text else "\n## Other\n\n"
        changed = text.rstrip("\n") + "\n" + more + line + "\n"
    if changed != text:
        page.write_text(changed, encoding="utf-8")
    return changed != text


def own_record(root: Path) -> str | None:
    """The person's own record in people, kept in step with the names in
    settings.md, which win: made once they have given a name, and its name
    changed when theirs is. Returns the path written, if any."""
    settings = read_settings(root)
    name = str(settings.get("full_name") or settings.get("called") or "").strip()
    folder = root / "records" / "personhood" / "people"
    for path in sorted(folder.glob("*.md")) if folder.is_dir() else []:
        text = path.read_text(encoding="utf-8")
        head = text.partition("\n---\n")[0] if text.startswith("---\n") else ""
        if re.search(r"(?m)^to_me:.*\bmyself\b", head):
            if not name or re.search(rf"(?m)^name:[ \t]*{re.escape(name)}[ \t]*$", head):
                return None
            if re.search(r"(?m)^name:", head):
                head = re.sub(r"(?m)^name:.*$", lambda _: f"name: {name}", head, count=1)
            else:
                head = head.replace("---\n", f"---\nname: {name}\n", 1)
            path.write_text(head + text[len(text.partition("\n---\n")[0]):], encoding="utf-8")
            return path.relative_to(root).as_posix()
    if not name:
        return None
    words = [re.sub(r"[^a-z0-9]+", "", w) for w in name.lower().split()]
    words = [w for w in words if w]
    stem = "-".join(words[:1] + words[1:][-1:]) or "me"
    path = folder / f"{stem}.md"
    if path.exists():
        path = folder / f"{stem}-me.md"
    folder.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\nname: {name}\nto_me: [myself]\nsensitivity: sensitive\n---\n\n# {name}\n",
                    encoding="utf-8")
    return path.relative_to(root).as_posix()


CHOICES = {
    "updates": ("on", "off"),
    "telemetry": ("on", "off"),
    "contributing": ("on", "off"),
    "nudges": ("auto", "off", "light", "usual", "more"),
    "checkup": ("daily", "weekly", "monthly", "off"),
    "privacy": ("local", "checked", "attested"),
}
LISTS = {"nudges_without": ("centering", "back", "slow-down", "low-energy", "encouragement", "set-aside"),
         "checkup_on": None, "sources": None}
SAME_AS = {"yes": "on", "true": "on", "enabled": "on", "no": "off", "false": "off", "disabled": "off", "none": "off",
           "never": "off", "automatic": "auto", "normal": "usual", "less": "light", "lighter": "light",
           "every day": "daily", "every week": "weekly", "every month": "monthly", "slow down": "slow-down",
           "slowdown": "slow-down", "low energy": "low-energy", "set aside": "set-aside",
           "setaside": "set-aside", "centring": "centering", "back to center": "centering",
           "back to centre": "centering"}


def settings_lines(text: str) -> dict:
    return {m.group(1): m.group(2).strip() for m in re.finditer(r"^([a-z_]+):[ \t]*(.*)$", text, re.MULTILINE)}


def plain(word: str, allowed) -> str | None:
    """What a hand-written value plainly means, or None when it cannot be told."""
    word = word.strip().strip("\"'`.,;!").strip().lower()
    word = SAME_AS.get(word, word)
    if allowed is None or word in allowed:
        return word
    near = [choice for choice in allowed if choice.startswith(word) or word.startswith(choice)] if len(word) > 1 else []
    return near[0] if len(near) == 1 else None


def check_settings(root: Path) -> dict:
    """Read settings.md the way a person may have left it. Mend what is
    plainly meant, put back what cannot be understood, and say which."""
    page = root / "settings.md"
    before = settings_lines(run(["git", "show", "HEAD:settings.md"], root)[1])
    text = page.read_text(encoding="utf-8")
    now = settings_lines(text)
    mended, put_back = [], []
    for name, value in now.items():
        if name in NAMES:
            meant = one_line(value.strip("\"'`")) or USUAL.get(name, "")
            if meant != value:
                mended.append({"name": name, "wrote": value, "now": meant})
                write_setting(root, name, meant)
        elif name in CHOICES:
            meant = plain(value, CHOICES[name]) if value else ""
            if name == "privacy" and value != before.get(name, value):
                put_back.append({"name": name, "wrote": value, "why": "not a choice: run the moved action to look again"})
                write_setting(root, name, before[name])
            elif meant is None or (value == "" and name in ("updates", "telemetry", "nudges")):
                kept = before.get(name) or USUAL.get(name, "")
                put_back.append({"name": name, "wrote": value, "choices": list(CHOICES[name]), "now": kept})
                write_setting(root, name, kept)
            elif meant != value:
                mended.append({"name": name, "wrote": value, "now": meant})
                write_setting(root, name, meant)
        elif name in LISTS:
            parts = [plain(part, LISTS[name]) if LISTS[name] else part.strip() for part in value.split(",") if part.strip()]
            if None in parts:
                put_back.append({"name": name, "wrote": value, "choices": list(LISTS[name]), "now": before.get(name, "")})
                write_setting(root, name, before.get(name, ""))
            elif ", ".join(parts) != value:
                mended.append({"name": name, "wrote": value, "now": ", ".join(parts)})
                write_setting(root, name, ", ".join(parts))
        elif name == "time_zone":
            meant = zone_name(value)
            if meant is None:
                kept = before.get(name, "")
                put_back.append({"name": name, "wrote": value,
                                 "why": "not a time zone: give its name, such as Europe/London", "now": kept})
                write_setting(root, name, kept)
            elif meant != value:
                mended.append({"name": name, "wrote": value, "now": meant})
                write_setting(root, name, meant)
        else:
            known = [*NAMES, *CHOICES, *LISTS, "time_zone"]
            close = [key for key in known if key.startswith(name) or name.startswith(key) or key.replace("_", "") == name]
            put_back.append({"name": name, "wrote": value, "why": "not a setting", "did_you_mean": close})
    changed = {name: value for name, value in settings_lines(page.read_text(encoding="utf-8")).items()
               if before and value != before.get(name, "")}
    return {"changed": changed, "mended": mended, "put_back": put_back}


# The setup interview: what is said to the person, in order, and what each
# reply settles. One page holds it, for this script and for an assistant that
# cannot run it.
SET_UP = "copy: set up"
KEPT_RECORDS = "copy: keep the records that were already here"
HAND_OVER_NEXT = ("Tell the person nothing about setup being ready yet: when step 4 is done, hand-over words "
                  "that, as step 5 says.")
THEN = {
    "committed": "Setup is committed: make no commit for it, and send nothing for it. Go on to step 4 of the "
                 "skill. Where the copy has a remote, sent is what sending it printed: read it as "
                 "plain-text-records says under \"Keeping in step\". " + HAND_OVER_NEXT,
    "not_sent": "Setup is committed, and could not be sent on: send_problem is what was said. Make no commit for "
                "it. Go on to step 4 of the skill, and run the plain-text-records script with push yourself after "
                "it, as step 3 says. " + HAND_OVER_NEXT,
    "another_there": "Setup is committed here, and it will never be sent: what is kept there did not begin from "
                     "this copy. Make no commit for it. Go on to step 4 of the skill, and tell the person once, as "
                     "plain-text-records says under \"The script fails\". " + HAND_OVER_NEXT,
    "not_committed": "The files are written, and git could not make the commit: commit_problem is what it said. "
                     "Do as step 3 of the skill says for a commit that could not be made. " + HAND_OVER_NEXT,
    "left": "Nothing was committed or sent: --no-commit leaves both to whoever ran this.",
}


def git(root: Path, *words: str) -> tuple[int, str, str]:
    """Run git in the copy: its exit code, what it printed, and what it said besides."""
    try:
        done = subprocess.run(["git", *words], cwd=root, capture_output=True, text=True, timeout=120,
                              stdin=subprocess.DEVNULL, env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
    except (OSError, subprocess.TimeoutExpired) as error:
        return 1, "", str(error)
    return done.returncode, done.stdout.strip(), done.stderr.strip()


def start_history(root: Path, is_git: bool, remote: str | None) -> tuple[str, bool]:
    """See that the copy is a git repository. Where its history has not
    begun and it is kept nowhere else, see that it begins on main: git by
    itself still begins on master, on a machine not told otherwise. A copy
    with a remote is left on the branch it is on. Some places start every
    conversation on a branch of their own and may send from no other, and
    plain-text-records sends what is here to the copy's main branch whatever
    this one is called. Returns the branch, and whether nothing is committed
    yet."""
    if not is_git and git(root, "init", "-q", "-b", "main")[0] != 0:
        git(root, "init", "-q")  # a git from before it took -b
    unborn = git(root, "rev-parse", "--verify", "--quiet", "HEAD")[0] != 0
    # By its whole name: git's short one is "heads/NAME" beside a tag called
    # NAME. Empty where the place is on no branch at all.
    head = git(root, "symbolic-ref", "--quiet", "HEAD")[1]
    branch = head[len("refs/heads/"):] if head.startswith("refs/heads/") else ""
    if unborn and not remote and branch == "master":
        git(root, "symbolic-ref", "HEAD", "refs/heads/main")
        branch = "main"
    return branch, unborn


def give_identity(root: Path, name: str) -> list[str]:
    """Git puts a name and an address on every commit, and makes none on a
    machine that has told it neither. There, give this repository the
    person's name, or the system's, and no address: none is asked for, and
    none is made up. Returns what was set."""
    if git(root, "var", "GIT_AUTHOR_IDENT")[0] == 0:
        return []
    made = []
    for key, value in (("user.name", name), ("user.email", "")):
        if git(root, "config", "--get", key)[0] != 0 and git(root, "config", "--local", key, value)[0] == 0:
            made.append(key)
    return made


def names_line(names: dict) -> str:
    """The line every commit in the copy ends with."""
    person = one_line(names.get("full_name")) or one_line(names.get("called"))
    agent = one_line(names.get("assistant_name")) or AGENT_NAME
    return f"{person}, assisted by {agent}" if person else f"Assisted by {agent}"


def commit_setup(root: Path, message: str, kept: str, paths: list[str], whole: bool) -> dict:
    """Commit what setup wrote, and then, by themselves, any records of the
    person's own that were already here. Where nothing was committed before
    and the folder holds Centered itself, the first commit holds all of it
    as it arrived, since the rest of the copy would otherwise never be in
    git. Returns the first line of each commit made, and what git said if
    one could not be made."""
    made: list[str] = []
    said: list[str] = []
    taken: list[str] = []

    left: list[str] = []

    def add(*what: str) -> None:
        code, _, err = git(root, "add", "-A", "--", *what)
        if code != 0:
            said.append(err or "git could not take in a file")
            left.extend(what)
        else:
            taken.extend(what)

    def commit(text: str) -> str | None:
        """Commit what was just taken in, by its paths, so that nothing else
        that was already staged goes with it: in a folder inside a larger
        repository, that may be someone's unfinished work."""
        what, taken[:] = list(taken), []
        if not what or git(root, "--literal-pathspecs", "diff", "--cached", "--quiet", "--", *what)[0] == 0:
            return said[0] if said else "git found nothing of it to commit"
        # Each name as it is: one that begins with a colon, or holds a star, is a name here and no more.
        code, _, err = git(root, "--literal-pathspecs", "commit", "-q", "--no-verify", "-m", text, "--", *what)
        if code != 0:
            return err or "git could not make the commit"
        made.append(text.partition("\n")[0])
        return None

    if whole and git(root, "add", "-A", "--", ".", ":(exclude)records")[0] != 0:
        # Git would not take the folder as a whole. Each thing at its top is
        # tried by itself, so that the one it will not take does not keep
        # the rest of the copy out of the first commit, and is named.
        for entry in sorted(path.name for path in root.iterdir() if path.name not in {".git", "records"}):
            if git(root, "--literal-pathspecs", "check-ignore", "-q", "--", entry)[0] == 0:
                continue
            code, _, err = git(root, "--literal-pathspecs", "add", "-A", "--", entry)
            if code != 0:
                said.append(err or "git could not take in a file")
                left.append(entry)
    if whole:
        # Named from here on by what is at the top of the folder: an
        # exclusion among a commit's paths would leave out everything it
        # matches, and the person's own record with it.
        # Read as git printed it, with nothing taken off either end: a name may begin with a space.
        listed = subprocess.run(["git", "diff", "--cached", "--name-only", "--relative", "-z", "--", ".",
                                 ":(exclude)records"], cwd=root, capture_output=True, stdin=subprocess.DEVNULL,
                                check=False).stdout
        taken[:] = sorted({os.fsdecode(shown).split("/")[0] for shown in listed.split(b"\0") if shown})
    for shown in paths:
        if (root / shown).exists() or git(root, "ls-files", "--error-unmatch", "--", shown)[0] == 0:
            add(shown)
    problem = commit(message)
    if problem is None and git(root, "status", "--porcelain", "--untracked-files=all", "--", "records")[1]:
        add("records")
        problem = commit(kept)
    # What git would not take is said, and not passed over: a rule of the
    # person's own may leave a path out that setup wrote.
    return {"commits": made, **({"commit_problem": problem} if problem else {}),
            **({"left_out": left, "left_out_why": said[0]} if left and not problem else {})}


def send_on(root: Path) -> tuple[dict | None, str]:
    """Send what was committed to where the copy is kept, with the script
    plain-text-records sends every commit with: what it printed. Where it
    could not be run, or did not finish, None and what it said."""
    script = SKILLS / "plain-text-records" / "scripts" / "sync_copy.py"
    try:
        done = subprocess.run([sys.executable, str(script), "push", "--copy", str(root)], capture_output=True,
                              text=True, encoding="utf-8", errors="replace", timeout=300, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired) as error:
        return None, one_line(str(error)) or "the script could not be run"
    try:
        sent = json.loads(done.stdout)
    except ValueError:
        sent = None
    if done.returncode != 0 or not isinstance(sent, dict):
        said = [line.strip() for line in done.stderr.splitlines() if line.strip()]
        return None, said[-1] if said else f"the script ended with {done.returncode} and said nothing"
    return sent, ""


INTERVIEW = Path(__file__).resolve().parents[1] / "assets" / "interview.json"
# Where each question's own answer is held among this script's options.
ANSWERS = {"called": "called", "full_name": "full_name", "system_name": "system_name",
           "assistant_name": "agent_name", "updates": "updates", "telemetry": "telemetry"}
SET_UP_BEFORE = "This copy was set up before, and has lost manifest.json or its settings page: restore puts it back."
SET_UP_THERE = ("The person's copy is set up already, from another place, and is kept where this folder is kept. "
                "Run this script with join, which brings it here, and ask nothing again.")
NOT_FROM_HERE = ("The person's copy is set up already, and is kept where this folder is kept, but this folder "
                 "holds work of its own that the copy did not begin from, so the copy cannot be brought here. "
                 "Open the copy in a folder of its own, such as a new clone of where it is kept.")
NO_REPOSITORY = ("Where a plugin carries Centered, records start in a private repository, and this folder is "
                 "in none yet.")
NOT_SAFE = "This place is not safe for private records."
GIT_REFUSES = ("Git will not answer for this folder: it belongs to another account on this machine, or its .git "
               "is damaged. So where it is kept could not be looked at, and nobody's word can stand in for that. "
               "Once git works here, look again.")


def read_interview() -> dict | None:
    """The setup interview as its page has it, or None when it cannot be read."""
    try:
        page = json.loads(INTERVIEW.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return page if isinstance(page, dict) and isinstance(page.get("questions"), list) else None


def as_written(name: str) -> str:
    """A repository's name the way a person would write it: my-harbor is My Harbor."""
    return " ".join(word[:1].upper() + word[1:] for word in re.split(r"[-_\s]+", name) if word)


def answer(args: argparse.Namespace, name: str) -> str | None:
    """What the options hold as a question's own answer, if anything."""
    given = getattr(args, ANSWERS[name], None)
    return one_line(given) if name in NAMES else given


def rest_settles(question: dict, renamed: bool) -> bool:
    """Whether "the usual for the rest" settles this question. It does where
    the question has a usual, but for one that is always asked in a copy the
    person named themselves."""
    return "usual" in question and not (renamed and question.get("asked_when_named"))


def settle(args: argparse.Namespace, plugin: bool, page: dict,
           renamed: bool = False) -> tuple[dict, list[str], list[str]]:
    """How each question stands, by the options given: what each settled one
    came to, which are still open, and what was given that cannot be gone
    by. A question is settled by its own answer, by the usual where it has
    one and the person took it, or by being left out where it may be and
    they said so. Nothing else settles one. In a copy the person named,
    renamed is true, and the usual for the rest leaves open what to call
    the system."""
    usual, skipped = set(args.usual or []), set(args.skipped or [])
    names = [question["name"] for question in page["questions"]]
    problems = [f"--usual names {name}, which is not a question" for name in sorted(usual - {*names, "rest"})]
    problems += [f"--skipped names {name}, which is not a question" for name in sorted(skipped - set(names))]
    settled: dict = {}
    still_open: list[str] = []
    for question in page["questions"]:
        name = question["name"]
        if plugin and question.get("without_plugin"):
            continue  # the app brings the plugin's updates: there is nothing to choose
        given = answer(args, name)
        if (given is not None) + (name in usual) + (name in skipped) > 1:
            problems.append(f"{name} was answered more than one way")
        elif given is not None:
            settled[name] = given
        elif name in usual and "usual" not in question:
            problems.append(f"{name} has no usual: it takes an answer, or --skipped {name}")
        elif name in skipped and not question.get("may_skip"):
            problems.append(f"{name} is not left out: it takes an answer, or --usual {name}")
        elif name in usual or ("rest" in usual and rest_settles(question, renamed)):
            settled[name] = question["usual"]
        elif name in skipped:
            settled[name] = ""
        else:
            still_open.append(name)
    return settled, still_open, problems


def options_so_far(args: argparse.Namespace, plugin: bool, page: dict) -> list[str]:
    """The options that hold everything settled so far, in the order of the
    questions, for the next run of "ask" and then for "start"."""
    words = [*(["--accepted"] if args.accepted else []), *(["--attested"] if args.attested else [])]
    usual, skipped = args.usual or [], args.skipped or []
    asked = [question for question in page["questions"] if not (plugin and question.get("without_plugin"))]
    for question in asked:
        given = answer(args, question["name"])
        if given is not None:
            words += [question["option"], given]
    named = [question["name"] for question in asked if question["name"] in usual]
    named += ["rest"] if "rest" in usual else []
    left_out = [question["name"] for question in asked if question["name"] in skipped]
    words += [*(["--usual", *named] if named else []), *(["--skipped", *left_out] if left_out else [])]
    zone = zone_name(args.time_zone)
    return [*words, *(["--time-zone", zone] if zone else [])]


def privacy_of(found: dict, attested: bool) -> str | None:
    """How it is known that this place is private, or None when it is not known."""
    privacy = {"local-only": "local", "private": "checked"}.get(found["kind"])
    if privacy is None and found["kind"] == "unknown" and attested:
        privacy = "attested"
    return privacy


def cannot_begin(found: dict, plugin: bool, attested: bool, here_only: bool) -> tuple[int, str] | None:
    """Why setup cannot be asked about here, with the exit code "start" gives
    for it, or None. Before the terms are said the place is looked at in
    full; after that, only at what the folder itself shows."""
    if found.get("set_up_before"):
        return 1, SET_UP_BEFORE
    if found["set_up"]:
        return 1, "This copy is already set up."
    if found.get("other_manifest"):
        return 5, OTHER_MANIFEST
    if found.get("git_refuses"):
        return 4, GIT_REFUSES
    if found.get("set_up_there"):
        return 1, SET_UP_THERE
    if found.get("inside"):
        return 5, INSIDE
    if found.get("others"):
        return 5, OWN_FOLDER
    if plugin and found["kind"] == "local-only":
        return 4, NO_REPOSITORY
    if found["kind"] == "reference" or (not here_only and privacy_of(found, attested) is None):
        return 4, NOT_SAFE
    return None


def show(step: dict) -> None:
    """Print one step with every name as it is written, whatever encoding
    this machine would choose by itself."""
    text = json.dumps(step, indent=2, ensure_ascii=False) + "\n"
    try:
        sys.stdout.buffer.write(text.encode("utf-8"))
        sys.stdout.flush()
    except (AttributeError, OSError):
        print(json.dumps(step, indent=2))


# The facts hand-over goes by, each with what it may be. The page's lines are
# said under these, and under nothing else.
FACTS = {
    "has_name": (True, False), "updates": ("on", "off", "none"), "about_updates": (True, False),
    "telemetry": ("on", "off"),
    "system_named": (True, False), "assistant_named": (True, False), "tried": (True, False),
    "own_records": (True, False), "kept": (True, False), "sam_here": (True, False),
    "checkup": ("daily", "weekly", "monthly", "none"), "commands": (True, False), "saved": (True, False),
    "where": ("github", "here", "elsewhere"), "away_said": (True, False), "plugin": (True, False),
    "next_time": ("reads", "say", "line", "offer", "none"), "new_folder": (True, False),
    "told_while_trying": (True, False),
}
# What the other actions take, as argparse names each. hand-over refuses these, and never passes one over.
OTHER_ACTIONS = ("updates", "telemetry", "attested", "accepted", "system_name", "full_name", "called", "agent_name",
                 "usual", "skipped", "unclear", "time_zone", "no_commit", "at_commit")
# Words of the person's own side, which a thing named for the hand-over must not hold.
# Words from the person's side, as English writes them in a sentence. Capitals are gone by: US is a country
# and ME an illness, and a name may hold "Our" or "My". At the very start of the words a capital is only how a
# sentence begins.
FIRST_PERSON = re.compile(r"(?<![\w'\u2019])(?:my|myself|me|we|us|our|ours|ourselves)(?!\w)"
                          r"|\A(?:My|Myself|Me|We|Us|Our|Ours|Ourselves)(?!\w)")
ALSO_I = re.compile(r"(?<![\w'\u2019])I(['\u2019](?:m|ve|d|ll))?(?!\w)")


def from_their_side(words: str) -> bool:
    """Whether a few words speak as the person does: "my mum's birthday",
    "what I need". An I that follows a word with a capital, or a number, is
    a numeral ("Type I", "World War I"), and is not that."""
    if FIRST_PERSON.search(words):
        return True
    for found in ALSO_I.finditer(words):
        before = words[:found.start()].split()
        if found.group(1) or not before or not (before[-1][0].isupper() or before[-1][0].isdigit()):
            return True
    return False


def few_words(value: str | None, what: str, from_your_side: bool = False) -> tuple[str | None, str | None]:
    """A few words given for the hand-over, as they will stand inside one of
    its sentences, or why they cannot: one line of 60 letters at most, with
    no quotation mark, no exclamation mark, and nothing at its end."""
    words = one_line(value)
    if not words:
        return None, f"{what} is empty"
    if len(words) > 60 or re.search(r'["\u201c\u201d!]', words) or words[-1] in ".,;:?":
        return None, (f"{what} has to be a few plain words: one line of 60 letters at most, with no quotation "
                      "mark, no exclamation mark and nothing at its end")
    if from_your_side and from_their_side(words):
        return None, f"{what} has to be worded from your side: their \"my\" is \"your\""
    return words, None


def listed(things: list[str]) -> str:
    """Several things as one phrase: A; A and B; A, B and C."""
    return things[0] if len(things) == 1 else f"{', '.join(things[:-1])} and {things[-1]}"


def changed_since_setup(root: Path) -> bool:
    """Whether anything under records/ has changed since setup's own commits:
    committed since, or waiting to be. True where setup made no commit, since
    nothing can then be told."""
    last = git(root, "config", "--local", "--get", "centered.setup.commit")[1]
    if not last or git(root, "cat-file", "-e", f"{last}^{{commit}}")[0] != 0:
        # A copy whose setup commit was made by hand: found by what it says, with git's own way of reading it.
        code, last, _ = git(root, "-c", "grep.patternType=basic", "-c", "log.showSignature=false", "log", "-1",
                            "--format=%H", "--grep=^copy: set up$",
                            "--grep=^copy: keep the records that were already here$")
        if code != 0 or not last:
            return True
    return git(root, "diff", "--quiet", last, "--", "records")[0] != 0 \
        or bool(git(root, "status", "--porcelain", "--untracked-files=all", "--", "records")[1])


def holds(when: dict, facts: dict) -> bool:
    """Whether everything a line is said under holds: each fact is what the
    line names, or one of the things it lists."""
    return all(facts.get(name) in (value if isinstance(value, list) else [value]) for name, value in when.items())


def say_hand_over(part: dict, facts: dict, fills: dict) -> tuple[str, list[str]]:
    """The words of the hand-over for these facts, as the page has them: each
    line whose when holds, in the page's order, with its places filled;
    lines of one paragraph joined with a space, and paragraphs with an empty
    line. Also the names of the lines said."""
    fills = {**fills, "{choices}": ", ".join(each["say"] for each in part["choices"] if holds(each["when"], facts))}
    paragraphs: dict[int, list[str]] = {}
    said = []
    for line in part["lines"]:
        if not holds(line["when"], facts):
            continue
        text = re.sub(r"\{[a-z_]+\}", lambda place: fills.get(place.group(0), place.group(0)), line["say"])
        # A name of theirs that ends a sentence may bring its own full stop, or a mark in its place.
        text = re.sub(r"([.!?])\.$", r"\1", text)
        paragraphs.setdefault(int(line["paragraph"]), []).append(text)
        said.append(line["name"])
    return "\n\n".join(" ".join(paragraphs[number]) for number in sorted(paragraphs)), said


def hand_over(root: Path, plugin: bool, args: argparse.Namespace) -> int:
    """Print what to tell the person when setup is done, word for word, from
    the page. Writes nothing."""
    def refuse(why: str, code: int = 2) -> int:
        print(f"{why} Nothing was printed to say.", file=sys.stderr)
        return code

    page = read_interview()
    part = page.get("hand_over") if page else None
    if not isinstance(part, dict):
        return refuse(f"assets/{INTERVIEW.name} could not be read beside this script, or has no hand_over.", 3)
    if args.setting:
        return refuse(f"hand-over takes no words by themselves, and was given {' '.join(args.setting)!r}: each "
                      "thing kept has a --kept of its own.")
    not_its_own = [f"--{name.replace('_', '-')}" for name in OTHER_ACTIONS if getattr(args, name) not in (None, False)]
    if not_its_own:
        return refuse(f"hand-over was given {listed(not_its_own)}, which another action takes and this one does "
                      "not: run it again without.")
    if not all(signs(root)):
        return refuse("This copy is not set up yet.")
    settings = read_settings(root)
    plugin = names_plugin(root)
    if plugin and (args.next_time or args.place):
        return refuse("A plugin carries the skills here, and gives an assistant what it needs at the start of a "
                      "conversation: leave --next-time and --place out.")
    if not plugin and not args.next_time:
        return refuse("Say how you will be found next time, as step 4's table came to: --next-time reads, say, "
                      "line or offer.")
    if (args.next_time in ("line", "offer")) != bool(args.place):
        return refuse("--place goes with --next-time line or offer, and with nothing else.")
    if args.folder_in and not plugin:
        return refuse("--folder-in is for a copy beside a plugin.")
    if args.about_updates and not plugin:
        return refuse("--about-updates is for a copy beside a plugin: here the first line says what they chose.")
    fills, problems = {}, []
    for option, given, place in (("--place", args.place, "{place}"), ("--folder-in", args.folder_in, "{folder_in}")):
        if given is not None:
            words, problem = few_words(given, option, from_your_side=True)
            problems += [problem] if problem else []
            fills[place] = words or ""
    kept = []
    for given in args.kept or []:
        words, problem = few_words(given, "--kept", from_your_side=True)
        problems += [problem] if problem else []
        kept += [words] if words else []
    if problems:
        return refuse("; ".join(dict.fromkeys(problems)) + ".")
    if kept and not changed_since_setup(root):
        return refuse("Nothing under records/ has changed since setup, so nothing is kept yet. Keep it first, as "
                      "everyday-capture says, and then run hand-over again.")
    tried = git(root, "config", "--local", "--get", "centered.setup.tried")[1] == "true"
    own = git(root, "config", "--local", "--get", "centered.setup.ownrecords")[1]
    found = look(root, plugin, here_only=True)
    names = {key: one_line(settings.get(key)) or "" for key in NAMES}
    system, assistant = names.get("system_name", ""), names.get("assistant_name", "")
    checkup = settings.get("checkup")
    # Saved is both files in the last commit, as they are: a settings page that a rule of the person's own
    # keeps out of git is in no commit, and git reports nothing waiting for it.
    committed = all(git(root, "rev-parse", "--verify", "--quiet", f"HEAD:./{name}")[0] == 0
                    for name in ("manifest.json", "settings.md")) \
        and not git(root, "status", "--porcelain", "--", "manifest.json", "settings.md")[1]
    facts = {
        "has_name": bool(names.get("called")),
        "updates": "none" if plugin else settings.get("updates") if settings.get("updates") in ("on", "off") else "none",
        "about_updates": bool(args.about_updates),
        "telemetry": "on" if settings.get("telemetry") == "on" else "off",
        "system_named": bool(system) and system.casefold() != SYSTEM_NAME.casefold(),
        "assistant_named": bool(assistant) and assistant.casefold() != AGENT_NAME.casefold(),
        "tried": tried,
        "own_records": own.isdigit() and int(own) > 0,
        "kept": bool(kept),
        "sam_here": any(re.search(r"(?i)\bsam\b", name) for name in names.values()),
        "checkup": checkup if checkup in ("daily", "weekly", "monthly") else "none",
        "commands": True,
        "saved": committed,
        "where": "github" if found["github"] else "elsewhere" if found["remote"] else "here",
        "away_said": bool(args.away_said),
        "plugin": plugin,
        "next_time": args.next_time or "none",
        "new_folder": bool(args.folder_in),
        "told_while_trying": bool(args.told_while_trying),
    }
    fills.update({"{called}": names.get("called", ""), "{system_name}": system, "{assistant_name}": assistant,
                  "{kept}": listed(kept) if kept else "", "{folder}": root.name})
    say, said = say_hand_over(part, facts, fills)
    then = part["then_with_a_question" if say.endswith("?") else "then"]
    show({"say": say, "lines": said, "went_by": facts, "then": then})
    return 0


def ask(root: Path, plugin: bool, args: argparse.Namespace) -> int:
    """Print the next step of the setup interview: what to say to the person
    now, and what each reply settles. Writes nothing."""
    page = read_interview()
    if page is None:
        print(f"assets/{INTERVIEW.name} could not be read beside this script. Nothing was written.", file=sys.stderr)
        return 3
    if plugin and args.updates == "off":
        print(f"{FROM_THE_APP} Leave --updates out. Nothing was written.", file=sys.stderr)
        return 2
    found = look(root, plugin, here_only=args.accepted)
    renamed = bool(found["renamed"])
    settled, still_open, problems = settle(args, plugin, page, renamed)
    if problems:
        print("; ".join(problems) + ". Nothing was written.", file=sys.stderr)
        return 2
    stop = cannot_begin(found, plugin, args.attested, here_only=args.accepted)
    if stop:
        code, why = stop
        show({"step": "stop", "why_not": why, **(look(root, plugin) if args.accepted else found)})
        print(why if why.endswith("written.") else f"{why} Nothing was written.", file=sys.stderr)
        return code
    so_far = shlex.join(options_so_far(args, plugin, page))
    if not args.accepted:
        terms = page["terms"]
        if args.unclear:
            say, replies = terms["again"], terms["replies_again"]
        else:
            say = "\n\n".join([terms["say"], terms["ways_in_when_trying" if found["trying"] else "ways_in"]])
            replies = terms["replies"]
        show({"step": "terms", "say": say, "replies": replies, "so_far": so_far, "left": len(still_open)})
        return 0
    if not still_open:
        show({"step": "ready", "then": page["ready"], "start": so_far, "settled": settled})
        return 0
    questions = {question["name"]: question for question in page["questions"]}
    name = still_open[0]
    question = questions[name]
    has_usual = "usual" in question
    named = renamed and "say_when_named" in question
    by_rest = rest_settles(question, renamed)

    def worded(text: str) -> str:
        return text.replace("{name}", found["name"] or "").replace("{offered}", as_written(found["name"] or ""))

    replies = [dict(reply) for reply in question["replies_when_named" if named else "replies"]]
    taken = "rest" in (args.usual or [])  # the usual for the rest is not offered a second time
    others = [{key: value for key, value in reply.items() if key != "more_open"}
              for reply in page["any_question"]
              if (len(still_open) > 1 or not reply.get("more_open"))
              and not (taken and reply.get("add") == "--usual rest")]
    if args.unclear:
        # The second wording is the last: every reply to it ends the asking.
        say = question["again_when_named" if named else "again"]
        last = page["after_again"]
        ends = {"do": last["usual" if has_usual else "skip"],
                "add": f"--usual {name}" if has_usual else f"--skipped {name}"}
        replies.append({"they": last["they"], **ends})
        for reply in others:
            if reply.get("add") == "--usual rest" and not by_rest:
                reply = {"they": reply["they"], "do": ends["do"],
                         "add": f"--usual {name} rest" if has_usual else f"--skipped {name} --usual rest"}
            if reply.get("add") != "--unclear":
                replies.append(reply)
    else:
        parts = [page["opening"]] if not settled and len(still_open) > 1 else []
        by_the_rest = [each["name"] for each in page["questions"] if rest_settles(each, renamed)]
        if by_rest and len(still_open) > 1 and not any(each in settled for each in by_the_rest):
            parts.append(page["usual_hint"])
        ahead = f"{page['no_usual']} " if taken and not has_usual else ""
        parts.append(ahead + question["say_when_named" if named else "say"])
        say = "\n\n".join(parts)
        # Where the usual for the rest does not settle a question that has
        # a usual, saying so in reply to it brings the second wording.
        replies += [{**reply, "add": "--usual rest --unclear"}
                    if reply.get("add") == "--usual rest" and has_usual and not by_rest else reply
                    for reply in others]

    def settles(each: dict) -> list[str]:
        own = [f'{each["option"]} {choice}' for choice in CHOICES[each["name"]]] if each["name"] in CHOICES \
            else [f'{each["option"]} "THEIR ANSWER"']
        return [*own, *([f"--usual {each['name']}"] if "usual" in each else []),
                *([f"--skipped {each['name']}"] if each.get("may_skip") else [])]

    show({
        "step": "question",
        "question": name,
        "say": worded(say),
        "replies": [{key: worded(value) for key, value in reply.items()} for reply in replies],
        "if_asked": question.get("if_asked", ""),
        "open": {each: settles(questions[each]) for each in still_open},
        "so_far": so_far,
        "left": len(still_open),
    })
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Look at where a Centered copy lives, and set it up as someone's own.",
        epilog=__doc__.split("Exit codes:")[1].join(["Exit codes:", ""]),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("action",
                        choices=["look", "ask", "start", "try", "join", "moved", "restore", "accept", "set", "settings",
                                 "hand-over"])
    parser.add_argument("setting", nargs="*", help="with set: the name of a setting, then its value")
    parser.add_argument("--updates", choices=["on", "off"])
    parser.add_argument("--telemetry", choices=["on", "off"])
    parser.add_argument(
        "--attested",
        action="store_true",
        help="the person has said plainly that the repository is private and secure",
    )
    parser.add_argument("--accepted", action="store_true",
                        help="with start: the person has accepted docs/at-your-own-risk.md")
    parser.add_argument("--system-name", help="what the person calls the system, if not Centered")
    parser.add_argument("--full-name", help="the person's full name")
    parser.add_argument("--called", help="what the person wants to be called")
    parser.add_argument("--agent-name", "--assistant-name", dest="agent_name",
                        help="what the person calls the agent, if not EF")
    parser.add_argument("--usual", nargs="+", action="extend", metavar="QUESTION",
                        help="with ask and start: the person took the usual answer for these questions, by name; "
                             "'rest' is every question still open that has one")
    parser.add_argument("--skipped", nargs="+", action="extend", metavar="QUESTION",
                        help="with ask and start: the person said to leave these out: full_name, called")
    parser.add_argument("--unclear", action="store_true",
                        help="with ask: their last reply did not settle the step; print its second wording")
    parser.add_argument("--time-zone", help="with start: the person's time zone by its name, such as Europe/London")
    parser.add_argument("--no-commit", action="store_true",
                        help="with start: write the files, and commit and send nothing")
    parser.add_argument("--at-commit", action="store_true",
                        help="with settings: called by git before a commit; print only when something was mended or put back")
    parser.add_argument("--kept", action="append", metavar="WHAT",
                        help="with hand-over: something they have already told you to keep, once it is kept, in a "
                             "few words from your side that fit after \"I've got\"; may be given more than once")
    parser.add_argument("--next-time", choices=["reads", "say", "line", "offer"],
                        help="with hand-over, where the copy holds the skills: what step 4's table came to")
    parser.add_argument("--place", help="with --next-time line or offer: where your platform keeps standing "
                                        "instructions, in a few words that fit after \"in\"")
    parser.add_argument("--away-said", action="store_true",
                        help="with hand-over: what \"Away from GitHub\" says has been said in this conversation")
    parser.add_argument("--folder-in", metavar="WHERE",
                        help="with hand-over, beside a plugin: where the folder you made for the copy is, in a few "
                             "words that fit after \"in\"")
    parser.add_argument("--about-updates", action="store_true",
                        help="with hand-over, beside a plugin: they said something about updates during setup")
    parser.add_argument("--told-while-trying", action="store_true",
                        help="with hand-over: they told you things while looking round that could be kept now")
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the copy")
    args = parser.parse_args()

    root = find_root(args.copy.resolve())
    plugin = root is not None and names_plugin(root)
    if root is None:
        root = plugin_folder(args.copy.resolve())
        plugin = root is not None
    if root is None:
        print("skills/catalog.json was not found here.", file=sys.stderr)
        return 3
    if args.action == "settings":
        listed, page = signs(root)  # a privacy line changed by hand is put back here, from the page last committed
        if not (root / "settings.md").is_file() or not listed or not (page or had_the_line(root)):
            print("There is no settings.md of a set-up copy here. Nothing was changed.", file=sys.stderr)
            return 2
        checked = check_settings(root)
        if args.at_commit:
            if checked["mended"] or checked["put_back"]:
                print("Centered settings: " + json.dumps({k: checked[k] for k in ("mended", "put_back")}), file=sys.stderr)
            return 0
        print(json.dumps(checked, indent=2))
        return 0
    if args.action == "set":
        if not args.setting or not re.fullmatch(r"[a-z_]+", args.setting[0]) or not all(signs(root)):
            print("set needs a setting's name and a copy that is set up. Nothing was changed.", file=sys.stderr)
            return 2
        if args.setting[0] == "updates" and plugin:
            print(f"{FROM_THE_APP} Nothing was changed.", file=sys.stderr)
            return 2
        value = " ".join(args.setting[1:])
        if args.setting[0] in NAMES:
            value = one_line(value) or USUAL.get(args.setting[0], "")
        elif args.setting[0] == "time_zone":
            zone = zone_name(value)
            if zone is None:
                print(f"{value!r} is not a time zone this machine knows. Give its name, such as Europe/London. "
                      "Nothing was changed.", file=sys.stderr)
                return 2
            value = zone
        changed = write_setting(root, args.setting[0], value)
        record = own_record(root) if args.setting[0] in ("full_name", "called") else None
        print(json.dumps({"wrote": (["settings.md"] if changed else []) + ([record] if record else []),
                          "removed": []}, indent=2))
        return 0
    if args.action == "ask":
        return ask(root, plugin, args)
    if args.action == "hand-over":
        try:
            return hand_over(root, plugin, args)
        except Exception as error:  # noqa: BLE001
            # Never a traceback where an assistant is waiting for words to say: one plain line.
            print(f"The hand-over could not be worded here ({type(error).__name__}: {error}). "
                  "Nothing was printed to say.", file=sys.stderr)
            return 2
    found = look(root, plugin)
    if args.action == "look":
        print(json.dumps(found, indent=2))
        return 0

    if args.action in ("start", "try") and found.get("set_up_before"):
        print(f"{SET_UP_BEFORE} Nothing was changed.", file=sys.stderr)
        return 1
    if args.action in ("start", "try", "restore") and found.get("other_manifest"):
        print(f"{OTHER_MANIFEST} Nothing was changed.", file=sys.stderr)
        return 5
    if args.action in ("start", "try", "restore", "moved") and found.get("git_refuses"):
        print(f"{GIT_REFUSES} Nothing was changed.", file=sys.stderr)
        return 4
    if args.action in ("start", "try") and found.get("set_up_there"):
        print(f"{SET_UP_THERE} Nothing was changed.", file=sys.stderr)
        return 1
    if args.action == "join":
        if found["set_up"]:
            print("This copy is already set up. Nothing was changed.", file=sys.stderr)
            return 1
        if not found.get("set_up_there") or found.get("other_manifest"):
            print("No set-up copy was found where this folder is kept, so there is nothing to bring here. "
                  "Nothing was changed.", file=sys.stderr)
            return 2
        names = git(root, "remote")[1].split()
        ref = f"{'origin' if 'origin' in names else names[0]}/{found['set_up_there']}"
        # Only ever forwards: a folder that holds anything the copy did not begin from is left as it is.
        code, _, err = git(root, "-c", "merge.autoStash=false", "merge", "--quiet", "--ff-only", ref)
        if code != 0 or not all(signs(root)):
            print(f"{NOT_FROM_HERE} Nothing was changed.", file=sys.stderr)
            return 5
        print(json.dumps({**look(root, plugin, here_only=True), "joined": found["set_up_there"],
                          "then": "The copy is here as the other place left it: ask nothing, and say nothing about "
                                  "setup. Go on as AGENTS.md says for a copy that is set up, from its first "
                                  "step."}, indent=2))
        return 0
    if args.action == "try":
        if found["set_up"]:
            print("This copy is already set up. Nothing was changed.", file=sys.stderr)
            return 1
        if found["kind"] == "reference":
            print("This is Centered itself, not a copy. Nothing was written.", file=sys.stderr)
            return 4
        if found.get("inside") or found.get("others"):
            print(INSIDE if found.get("inside") else OWN_FOLDER, file=sys.stderr)
            return 5
        if not (root / TRYING).is_file():
            (root / TRYING).write_text(TRYING_PAGE.format(day=today()), encoding="utf-8")
        placed = place_samples(root, (SKILLS.parent if plugin else root) / SAMPLES)
        print(json.dumps({**found, "trying": True, "wrote": [TRYING], "samples_placed": placed}, indent=2))
        return 0
    if args.action == "accept":
        if not found["set_up"]:
            print("This copy is not set up yet. Nothing was changed.", file=sys.stderr)
            return 2
        try:
            kept = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
        except ValueError:
            print("manifest.json cannot be read as it is. Nothing was changed.", file=sys.stderr)
            return 2
        if not kept.get("accepted"):
            kept["accepted"] = {"page": ACCEPTED_PAGE, "on": today(read_settings(root).get("time_zone"))}
            (root / "manifest.json").write_text(json.dumps(kept, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"accepted": kept["accepted"]}, indent=2))
        return 0
    if args.action == "start" and not args.accepted:
        print(f"start needs --accepted: the person has not accepted {ACCEPTED_PAGE}. Nothing was written.",
              file=sys.stderr)
        return 2
    if args.action == "start" and plugin and args.updates == "off":
        print(f"{FROM_THE_APP} Leave --updates out. Nothing was written.", file=sys.stderr)
        return 2
    settled: dict = {}
    if args.action == "start":
        page = read_interview()
        if page is None:
            print(f"assets/{INTERVIEW.name} could not be read beside this script. Nothing was written.",
                  file=sys.stderr)
            return 3
        settled, still_open, problems = settle(args, plugin, page, bool(found["renamed"]))
        if problems:
            print("; ".join(problems) + ". Nothing was written.", file=sys.stderr)
            return 2
        if still_open:
            print(f"start needs every question settled, and {'this is' if len(still_open) == 1 else 'these are'} "
                  f"still open: {', '.join(still_open)}. Run ask with what the person has said: it says what to "
                  "ask next, and once nothing is open it prints the options for start, to be given as they "
                  "are. Nothing was written.", file=sys.stderr)
            return 2
    if args.action == "start" and found["set_up"]:
        print("manifest.json already exists. Nothing was changed.", file=sys.stderr)
        return 1
    zone = zone_name(args.time_zone)
    if args.action == "start" and zone is None:
        print(f"{args.time_zone!r} is not a time zone this machine knows. Give its name, such as Europe/London. "
              "Nothing was written.", file=sys.stderr)
        return 2
    if args.action == "moved" and not (found["set_up"] and read_settings(root)):
        print("This copy is not set up yet. Nothing was changed.", file=sys.stderr)
        return 2
    if args.action == "restore" and found["set_up"]:
        print("manifest.json is there: this copy is set up. Nothing was changed.", file=sys.stderr)
        return 1
    if args.action == "restore" and not found.get("set_up_before"):
        print("This copy has never been set up, so there is nothing to put back. Nothing was changed.",
              file=sys.stderr)
        return 2
    if args.action == "start" and not plugin and not (root / "skills" / "catalog.json").is_file():
        print("skills/catalog.json was not found here.", file=sys.stderr)
        return 3
    if args.action == "start" and (found.get("inside") or found.get("others")):
        print(INSIDE if found.get("inside") else OWN_FOLDER, file=sys.stderr)
        return 5
    if args.action == "start" and plugin and found["kind"] == "local-only":
        print(json.dumps(found, indent=2))
        print(f"{NO_REPOSITORY} Nothing was written.", file=sys.stderr)
        return 4
    privacy = privacy_of(found, args.attested)
    if privacy is None:
        print(json.dumps(found, indent=2))
        print(f"{NOT_SAFE} Nothing was written.", file=sys.stderr)
        return 4
    if args.action == "restore":
        restored = []
        # A list of skills that is gone or damaged is put back as it last was in good order, however far back.
        for name, lost, good in (("manifest.json", not signs(root)[0], lists_skills),
                                 ("settings.md", not (root / "settings.md").is_file(), None)):
            kept = last_committed(root, name, good) if lost else None
            if kept is not None:
                (root / name).write_bytes(kept)
                restored.append(name)
            elif lost and good:
                print("No manifest.json that lists skills is in this copy's history, so restore has nothing to "
                      "put back. Nothing was changed.", file=sys.stderr)
                return 2
        wrote = []
        if read_settings(root).get("privacy") != privacy:
            write_setting(root, "privacy", privacy)
            wrote.append("settings.md")
        if track_records(root):
            wrote.append(".gitignore")
        commands = write_commands(root)
        wrote += commands["written"] + commands["removed"]
        manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
        for entry in manifest.get("skills", []):
            if (isinstance(entry, dict) and entry.get("type") in PUBLISHED
                    and (root / "skills" / str(entry.get("name"))).is_dir()):
                read_only(root / "skills" / str(entry["name"]))
        for page in manifest.get("pages", []):
            if isinstance(page, dict) and (root / str(page.get("path"))).is_file():
                (root / page["path"]).chmod((root / page["path"]).stat().st_mode & ~0o222)
        print(json.dumps({**found, "set_up": True, "privacy": privacy, "restored": restored,
                          "wrote": [name for name in wrote if name not in restored]}, indent=2))
        return 0
    if args.action == "moved":
        changed = read_settings(root).get("privacy") != privacy or not (root / "settings.md").is_file()
        if changed:
            write_setting(root, "privacy", privacy)
        print(json.dumps({**found, "privacy": privacy, "wrote": ["settings.md"] if changed else []}, indent=2))
        return 0

    branch, unborn = start_history(root, found["git"], found["remote"])
    catalog = json.loads(((SKILLS if plugin else root / "skills") / "catalog.json").read_text(encoding="utf-8"))
    source = catalog.get("repository", f"{ORGANIZATION}/centered")
    manifest = {
        "manifest_version": "1",
        "accepted": {"page": ACCEPTED_PAGE, "on": today(zone)},
        **({"plugin": plugin_entry(source)} if plugin else {}),
        "skills": [
            {
                "name": entry["name"],
                "type": entry["type"],
                "version": entry["version"],
                "source": source,
                "digest": entry["digest"],
            }
            for entry in sorted(catalog.get("skills", []), key=lambda e: e["name"])
            if not plugin or entry.get("type") not in WHEN_WANTED
        ],
    }
    pages = [
        {"path": page["path"], "source": source, "digest": page["digest"]}
        for page in catalog.get("pages", [])
        if not plugin and isinstance(page, dict) and (root / str(page.get("path"))).is_file()
    ]
    if pages:
        manifest["pages"] = pages
    (root / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    (root / "settings.md").write_text(
        SETTINGS_PAGE.format(
            updates_part=PLUGIN_UPDATES_PART if plugin else UPDATES_PART.format(updates=settled["updates"]),
            telemetry=settled["telemetry"], privacy=privacy,
            names=names_part({name: settled.get(name) for name in NAMES}), time_zone=zone), encoding="utf-8")
    wrote = ["manifest.json", "settings.md"]
    if not plugin:
        # The copy's own catalog becomes the first of its lists of available
        # skills. Where a plugin carries them, the plugin's catalog serves.
        kept = root / "catalogs" / (source.split("/")[-1] + ".json")
        kept.parent.mkdir(exist_ok=True)
        (root / "skills" / "catalog.json").replace(kept)
        wrote.append(kept.relative_to(root).as_posix())
    tried = (root / TRYING).is_file()
    if tried:
        (root / TRYING).unlink()
    # The invented samples go now: the folder Centered keeps them in, and any
    # placed in records/ for trying. Anything else in records/ is the
    # person's: brought from before, it stays as it is.
    had_samples = remove_samples(root)
    cleared, own = sort_records(root, clear=True)
    # Two things only this run knows, kept for hand-over in the repository's
    # own git settings: they are never committed, and never sent anywhere.
    git(root, "config", "--local", "centered.setup.tried", "true" if tried else "false")
    git(root, "config", "--local", "centered.setup.ownrecords", str(own))
    (root / "records").mkdir(exist_ok=True)
    if track_records(root):
        wrote.append(".gitignore")
    record = own_record(root)
    if record:
        wrote.append(record)
    commands = write_commands(root)
    wrote += commands["written"]
    for entry in manifest["skills"] if not plugin else []:
        read_only(root / "skills" / entry["name"])
    for page in pages:
        (root / page["path"]).chmod((root / page["path"]).stat().st_mode & ~0o222)
    removed = [*([] if plugin else ["skills/catalog.json"]), *([TRYING] if tried else []),
               *([SAMPLES] if had_samples else []), *commands["removed"]]
    version = next((entry["version"] for entry in manifest["skills"] if entry["name"] == "centered-setup"), "unknown")
    ends = f"Skill: centered-setup {version}\n\n{names_line(settled)}"
    saved: dict = {"committed": False, "commits": [], "then": THEN["left"]}
    if not args.no_commit:
        person = one_line(settled.get("full_name")) or one_line(settled.get("called"))
        given = give_identity(root, person or one_line(settled.get("system_name")) or SYSTEM_NAME)
        saved = commit_setup(root, f"{SET_UP}\n\n{ends}", f"{KEPT_RECORDS}\n\n{ends}",
                             [*wrote, *removed, *cleared], whole=unborn and not plugin)
        saved["committed"] = bool(saved["commits"]) and "commit_problem" not in saved
        if saved["commits"]:
            # Kept for the hand-over, which says a thing is kept only where something changed after this.
            git(root, "config", "--local", "centered.setup.commit", git(root, "rev-parse", "HEAD")[1])
        if given:
            saved["identity"] = given
        saved["then"] = THEN["committed" if saved["committed"] else "not_committed"]
        if saved["committed"] and found["remote"]:
            sent, problem = send_on(root)
            if sent is None:
                saved["send_problem"] = problem
                saved["then"] = THEN["another_there" if "did not begin from this copy" in problem else "not_sent"]
            else:
                saved["sent"] = sent
    show(
        {
            **found,
            "git": found["git"] or git(root, "rev-parse", "--git-dir")[0] == 0,
            "set_up": True,
            "wrote": wrote,
            "removed": removed,
            "samples_cleared": len(cleared),
            "cleared": cleared,
            "own_records": own,
            "records": "kept" if own else "made",
            "settings": read_settings(root),
            "skills_read_only": 0 if plugin else len(manifest["skills"]),
            "pages_read_only": len(pages),
            **({"branch": branch} if branch else {}),
            "message": f"{SET_UP}\n\n{ends}",
            **saved,
        }
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
