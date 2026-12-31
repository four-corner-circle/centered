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
"""Keep a personal Centered instance in step with the place it is kept.

A person may use their instance from more than one place: a phone, a computer,
a task that runs on a schedule. Each works in a clone of its own, and they
meet at the repository's remote. Run from anywhere in the repository a
set-up instance is in.

    sync_instance.py pull   before the first read or write of a conversation
    sync_instance.py push   after committing

Both do the same three things, in order: fetch what other places have
saved, bring it together with what is here, and send what is here. "push"
only skips the fetch when the remote takes the push at once.

An instance has one line of history, on its main branch: main, or, where the
remote has branches and none of that name, the branch the remote itself
starts from. Some places start every conversation on a branch of their
own. Whatever branch this place is on, what the main branch has is brought
in here, and what is here is sent to the main branch. Only when the remote
will not take it there, as where a place may send to its own branch alone,
does it go to this place's own branch, to wait. What another place could
only send to a branch of its own is brought in here as well, so that no
place is left without what the others saved: every branch of the remote
that began from this instance's setup and holds something this place does not
have. A branch with any other history is not this instance's, and is left
alone.

A branch that waited is removed from the remote once the main branch
holds all of it, by a place that may send to the main branch. Left there,
every place would go on bringing it in, whatever became of its history
since. It is removed only as this place last saw it, so one that has been
sent more since stays, and the branch the remote itself starts from is
never removed.

An instance is one hidden folder, .centered, at the top of a repository of the
person's own, which may hold other files of theirs beside it. Git keeps a
repository as one thing, so all of it is fetched, brought together and
sent. Every file here is named from the top of the instance, and one of the
person's own, outside the instance, by a path that begins with "../". Nothing
of theirs out there is committed by this script, and where two places
changed one, both versions are kept as for any page of theirs.

An instance's folder may also have been put somewhere else in a repository by
hand: deeper in a project's, or in one that is shared. That repository's
branches, hooks and settings are not the instance's. This script stands aside
there: it fetches, brings together and sends nothing, changes nothing of
the repository's, and prints only "inside".

The first send to a remote with nothing in it makes its main branch,
whatever branch this place is on. The remote is asked which branch it
starts from, and that one is made: on GitHub, main, unless the account
there has another name for it. A remote that does not say is sent main
where its address shows it is on GitHub, which starts a repository from
the first branch it is sent, and this place's own branch anywhere else, as
it always was.

Every branch of the remote is fetched by name, and where each one is after
a send is noted here: some places make their clone without the rule that
has git do either by itself.

Bringing together never rewrites history, and nothing is ever forced.

  - If only the remote has moved, this instance moves up to it.
  - If both have moved, they are merged in one commit, which ends with the
    Skill line and the names line like every other commit in the instance.
    That is done in a folder inside git's own, and this place moves up to
    the commit once it is whole: a run that is ended on the way leaves
    nothing half done here.
  - What became of a file goes by what each place's history says it did, one
    commit at a time, and never by how alike two files are:
      * one that a place renamed has its new name in the other as well, so
        that what was written in it there goes into it. Where the other has
        a file of its own by that name, it keeps the old one there;
      * one that each place gave a name of its own is kept under both;
      * one that a place put in a folder the other renamed is kept in the
        folder's new place;
      * one that a place removed stays removed, though the other changed or
        renamed it.
  - If both changed the same lines of a file:
      * a .jsonl log keeps every line from both, as often as it was written,
        without what either took out. Where one took a line out and the other
        has something else in its place, that may be the same line, changed:
        it is kept, and the line that is gone is printed;
      * a record or page of the person's own keeps the remote's version,
        and what this place had instead is written beside it: for a
        Markdown file under records/, in a section at its end headed
        "Two versions"; for any other file, in a file under set-aside/;
      * where either version is not text in UTF-8, as a photo, or a page an
        older program saved, neither is taken apart: this place's version is
        kept whole, in a file of its own under set-aside/;
      * a link keeps leading where the remote's does, and where this
        place's led is written down in a file under set-aside/;
      * manifest.json keeps every skill either place lists;
      * settings.md, and a list kept under catalogs/, takes the remote's
        version.
    No file is ever left holding conflict markers, and nothing is ever
    written where a link leads. When what is brought in
    is another place's own branch, "the remote's version" above is the one
    already here instead: this place holds the instance's main line by then,
    and a branch that waited beside it does not put that line's lists
    or choices back to what they were.

An instance is sent only to a place that was looked at. Setup looks before
the first commit is sent, and "moved" looks whenever that place changes, and
both have the place noted in this clone's own git folder, where nothing is
ever committed or sent. Before anything else the remote is compared with
that note: the address it is fetched from, and each one it sends to. Where
one of them is not in the note, or the settings page says the instance is
kept nowhere but this machine and it has a remote, nothing is brought in and
nothing is sent ("look_again"). The settings page cannot stand in for the
note: a line of it can be changed by hand. A clone that has no note yet, such
as one just made, goes by what the place holds: one that has this instance
already is where it is kept, and is noted, and any other is looked at first.
Of several remotes, none called origin, the one that was looked at is the one
it is kept at.

Nothing is merged while files here are changed and not committed, or taken
out of the folder by hand; they are listed and left alone, and what is
committed here goes to this place's own branch meanwhile, where the remote
takes it as it stands.

A place may be on no branch at all, where an app checked out a commit by
itself. It is kept in step like any other: what the main branch has is
brought in, and what is saved here is sent to the main branch. Only the
branch of its own to fall back on is missing.

One JSON object is printed to standard output. Keys that have nothing to
say are left out.

    remote           false when the instance has no remote: nothing to do
    inside           true when the instance's folder is not at the top of the
                     repository it is in: nothing was done, and nothing is,
                     until it is at the top of one of the person's own
    look_again       true when the instance would be sent somewhere nobody
                     looked at: nothing was brought in and nothing sent
    another_there    true when what is kept where the instance is sent did not
                     begin from it, and is more than a new repository holds:
                     nothing was brought in from it, and nothing is sent there
    reached          false when the remote could not be reached
    branch           the branch this place is on, left out where it is on none
    other_branch     the instance's main branch, when this place is on another:
                     what that branch has is brought in here, and what is
                     here is sent to it
    also_from        other branches of the remote whose changes were brought
                     in here: what a place could only send to its own branch
    tidied           branches removed from the remote, once its main branch
                     held all of each
    uncommitted      files changed or removed here and not committed, when
                     that stopped the two from being brought together: one
                     that begins with "../" is the person's own, outside the
                     instance
    pulled           how many commits were brought in
    merged           true when a merge commit was made
    joined           .jsonl files whose lines were joined
    taken_out        [{"path", "line"}] lines of those files that neither
                     place has any more, where the two do not have the same
                     in their place
    both_kept        [{"path", "kept"}] files changed in both places, and
                     where the other version was kept ("kept" is the same
                     path when it is in the record itself)
    stayed_removed   files one place removed and the other changed or
                     renamed
    kept_renamed     files kept where a rename in one place left them: one
                     renamed two ways, under both names; one whose new name
                     the other place has for a file of its own, under the
                     old one; or one added to a folder the other place
                     renamed, in its new place. Also one a folder took the
                     place of, beside that folder
    took_remote      files that took the remote's version
    skills_changed   skills whose files changed in what was brought in
    pages_changed    AGENTS.md or CLAUDE.md at the top of the repository,
                     or AGENTS-user.md in the instance, when what was brought
                     in changed them
    records_changed  how many files under records/ what was brought in changed
    pushed           true when commits were sent, false when they could not be
    can_send         false when a pull from a place that has sent nothing yet
                     found that nothing can be sent from it. Nothing is sent
                     to find that out
    why              beside "reached", "pushed" or "can_send" being false,
                     where what git said tells it: "blocked", when something
                     on the way, such as a rule of the app's about which sites
                     it may reach, turned it away; "sign_in", when nobody is
                     signed in here to where the instance is kept; "refused",
                     when that place itself said no
    waiting_for_main how many commits the remote would not take on its main
                     branch: they are on this place's own branch there
                     instead, or on another place's, and not on the main
                     one yet
    waiting_to_push  how many commits are here and nowhere on the remote

Exit codes:
  0  done, including when there was nothing to do or the remote could
     not be reached
  1  this is not a set-up personal instance (no .centered folder, here or
     above, with a manifest.json that lists skills beside the settings
     page of one)
  2  git failed in a way this script does not handle; the instance was put
     back as it was
"""

from __future__ import annotations

import argparse
import collections
import datetime
import difflib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
import zoneinfo
from pathlib import Path

# An address on GitHub: github.com as the host, not the tail of another host's name.
GITHUB = re.compile(r"(?:^|[/@.])github\.com[:/]", re.IGNORECASE)
# What a new repository may start with, before an instance is kept in it.
NEW_REPOSITORY = {".gitignore", ".gitattributes", "README", "README.md", "LICENSE", "LICENSE.md", "LICENSE.txt"}
# GitHub's own hosts: the one its addresses name, and the one it takes ssh on, by another port.
GITHUB_HOSTS = {"github.com", "www.github.com", "ssh.github.com"}
# An address with its host said outright, and one as ssh takes it: who signs in, the host, its port, and the path.
WITH_SCHEME = re.compile(r"(?i)^(?:https?|ssh|git|git\+ssh|ssh\+git)://(?:([^/@]*)@)?(\[[^\]/]*\]|[^/:@]+)(:\d*)?/+(.*)$")
AS_SSH_TAKES_IT = re.compile(r"^(?:([^/@:]+)@)?([^/:@\\]{2,})():/*(.*)$")
# Where a clone notes the places its instance may be sent to: a file in its own git folder.
LOOKED_AT = "centered-looked-at.json"
# The one folder, at the top of a person's repository, that holds their instance.
HIDDEN = ".centered"
NOT_A_COPYS = ("The manifest.json here does not read as a Centered instance's list of skills, so nothing was done. "
               "If this is the person's instance, that file is damaged: put back the one last committed that lists "
               "skills, and run this again.")
NO_PAGE = ("This folder has a list of skills in manifest.json but no settings page of a Centered instance, so nothing "
           "was done. If this is the person's instance, centered-setup's restore puts the page back.")
NO_LIST = ("This instance's manifest.json is lost or does not read as its list of skills, so nothing was done. Run "
           "centered-setup's restore, which puts it back, and then run this again.")
# Git is asked for its own words, untranslated, where what it says is gone by.
PLAINLY = {"LC_ALL": "C"}
# What git says when a file or a folder here that is not committed is in the way of a merge.
IN_THE_WAY = re.compile(r"would be overwritten by merge|would be removed by merge|would lose untracked files")
# What git says when nothing can go to a remote, and what each means, looked for in this order. Where the remote
# itself says no, git passes on its words, each line beginning "remote:"; what stands in the way before that has none,
# or says there that it is a proxy.
WHY_NOT = (
    ("sign_in", re.compile(r"could not read (?:Username|Password)|Authentication failed|Permission denied \(|"
                           r"returned error: 401|Host key verification failed|terminal prompts disabled")),
    ("blocked", re.compile(r"(?im)^remote: .*\bproxy\b")),
    ("refused", re.compile(r"(?m)^remote: \S|\[remote rejected\]")),
    ("blocked", re.compile(r"(?i)returned error: (?:403|405|407|451)\b|\bHTTP (?:code )?(?:403|405|407|451)\b|"
                           r"CONNECT tunnel failed|from proxy after CONNECT")),
)
SENDS = "centered.sends"  # git's own settings here note once that something was, or could be, sent from this place
GAVE = "centered.gavename"  # and the name Centered gave git here, while it still is that one; empty where git's is not
LOOKED = "centered.settingslooked"  # and which settings page setup last looked at here, by git's own id for it
SHOWN_PAGES = ("AGENTS.md", "CLAUDE.md", "AGENTS-user.md")
# The folder two places are brought together in: one of its own, inside git's own folder.
TOGETHER = "together-"
# A file as a commit has it: its mode, and git's name for what is in it.
Version = tuple[str, str]
# The modes of an ordinary file. Any other is a link's, or a repository's that is kept inside this one.
ORDINARY = {"100644", "100755"}


class AnotherThere(Exception):
    """What is kept where this instance is sent is another history."""


class GitFailed(Exception):
    pass


# The line setup writes on the settings page of every instance, and nothing else would.
PRIVACY_LINE = re.compile(rb"(?m)^privacy:[ \t]*(?:local|checked|attested)[ \t]*\r?$")


def lists_skills(held: str | bytes) -> bool:
    """Whether what a manifest.json holds is an instance's list of skills. Other
    things go by that name, a browser extension's among them, and nothing
    in a file of that name can prove whose it is. So only one that reads as
    a list of skills is taken for an instance's, and only beside the settings
    page of one: see signs."""
    try:
        found = json.loads(held)
    except ValueError:
        return False
    return isinstance(found, dict) and isinstance(found.get("skills"), list)


def signs(folder: Path) -> tuple[bool, bool]:
    """The two signs of a set-up instance at the top of a folder: a manifest.json
    that reads as a list of skills, and the privacy line that setup writes
    in settings.md. An instance has both. The list alone is something else's.
    The line alone is an instance whose manifest.json is lost or damaged."""
    def held(name: str) -> bytes:
        try:
            return (folder / name).read_bytes()
        except OSError:
            return b""
    return lists_skills(held("manifest.json")), bool(PRIVACY_LINE.search(held("settings.md")))


def places(start: Path) -> list[Path]:
    """Where an instance may be, looking from a folder: the hidden folder each
    folder on the way up holds, or that folder itself where it is one."""
    return [folder if folder.name == HIDDEN else folder / HIDDEN for folder in [start, *start.parents]]


def find_copy(start: Path) -> Path | None:
    return next((copy for copy in places(start) if all(signs(copy))), None)


def alone(copy: Path) -> bool:
    """Whether the instance is where setup keeps one: the hidden folder at the
    top of its git repository, which is then the instance's own to bring
    together and to send, with whatever else of the person's it holds. An
    instance's folder may also have been put deeper in a repository by hand, a
    project's or one that is shared. That repository's branches, hooks and
    settings are not the instance's to bring together, to send or to change.
    Git is asked where the folder is inside its repository: two paths are
    not compared, which a link or an odd name can make differ."""
    asked = git(copy, "rev-parse", "--show-prefix", check=False)
    return asked.returncode != 0 or text(asked) == f"{copy.name}/"


def shown(copy: Path, path: str) -> str:
    """A file by its path from the top of the instance, given as git names it,
    from the top of the repository. One outside the instance, a file of the
    person's own, begins with "../"."""
    own = f"{copy.name}/"
    return path[len(own):] if path.startswith(own) else f"../{path}"


def git(copy: Path, *args: str, check: bool = True, timeout: int | None = None,
        told: dict | None = None, given: bytes = b"") -> subprocess.CompletedProcess:
    try:
        done = subprocess.run(
            ["git", *args], cwd=copy, capture_output=True, input=given, timeout=timeout,
            env={**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_MERGE_AUTOEDIT": "no", **(told or {})},
        )
    except subprocess.TimeoutExpired as error:
        if check:
            raise GitFailed(f"git {args[0]} took too long") from error
        return subprocess.CompletedProcess(error.cmd, 124, b"", b"timed out")
    if check and done.returncode != 0:
        raise GitFailed(f"git {' '.join(args[:2])}: {done.stderr.decode(errors='replace').strip()}")
    return done


def why_not(done: subprocess.CompletedProcess) -> str | None:
    """Why git could not reach a remote or send to it, where what it said
    tells: one of the words in WHY_NOT. None where it does not, as when
    this machine is offline or the remote already has something newer."""
    said = done.stderr.decode(errors="replace")
    return next((word for word, sign in WHY_NOT if sign.search(said)), None)


def text(done: subprocess.CompletedProcess) -> str:
    return done.stdout.decode(errors="replace").strip()


def entries(done: subprocess.CompletedProcess) -> list[str]:
    """What git listed with -z. A name is taken as the system holds it, so
    that one that is not UTF-8 goes back to git as it came."""
    return [os.fsdecode(entry) for entry in done.stdout.split(b"\0") if entry]


def read_json(data: bytes | None, default):
    try:
        return json.loads(data.decode("utf-8")) if data is not None else default
    except (ValueError, UnicodeDecodeError):
        return default


def read_page(page: Path) -> str:
    """A page of the instance as text. One that is not in UTF-8 was saved by
    an older program, most often on Windows, and is read as those write one:
    nothing in a page may stop an instance from being kept in step."""
    try:
        return page.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return page.read_text(encoding="cp1252", errors="replace")


def place_of(address: str) -> str:
    """Where an address leads, so that two of them can be compared. Left out is
    what can differ from one day to the next and lead to the same place: who
    signs in there and with what, and the port of an app's own way out
    through this machine. A name given to ssh stays, since it can lead to
    another person's folder, unless it is the one every host shares. An
    address on GitHub is read the same however it is written."""
    address = address.strip()
    found = WITH_SCHEME.match(address) or AS_SSH_TAKES_IT.match(address)
    if not found:
        return address  # a folder on this machine, or on a drive
    who, host, port, path = (part or "" for part in found.groups())
    who, host = who.partition(":")[0], host.lower().rstrip(".")
    path = re.sub(r"(?i)(?:\.git)?/*$", "", path)
    if host in GITHUB_HOSTS:
        return f"github.com/{path.lower()}"
    if who == "git" or address.lower().startswith("http"):
        who = ""
    if host in ("localhost", "127.0.0.1", "[::1]"):
        port = ""
    return f"{who}{'@' if who else ''}{host}{port}/{path}"


def leads_to(folder: Path, remote: str) -> dict[str, str]:
    """Every place a remote leads to, each with the address that leads there:
    first the one it is fetched from, then any other it sends to."""
    found: dict[str, str] = {}
    for way in ((), ("--push",)):
        for address in text(git(folder, "remote", "get-url", "--all", *way, remote, check=False)).splitlines():
            found.setdefault(place_of(address), address)
    return found


def git_folder(folder: Path) -> Path:
    """Git's own folder for this clone. Every working folder of the clone
    shares it, as they share its remotes."""
    common = Path(text(git(folder, "rev-parse", "--git-common-dir", check=False)) or ".git")
    return (common if common.is_absolute() else folder / common).resolve()


def note_of(folder: Path) -> Path:
    """The file this clone keeps that note in."""
    return git_folder(folder) / LOOKED_AT


def last_look(folder: Path) -> dict:
    """What this clone has noted of the last look at where its instance is
    kept: "places", the ones it may be sent to, and "privacy", what setup
    wrote on the settings page then. Empty where it has no note yet."""
    try:
        noted = json.loads(note_of(folder).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return noted if isinstance(noted, dict) and isinstance(noted.get("places"), list) else {}


def note_looked_at(folder: Path, places, privacy: str = "") -> None:
    """Note the places somebody looked at, in place of any noted before. With
    none, nothing is sent from this clone until one has been looked at."""
    try:
        note_of(folder).write_text(json.dumps({"places": sorted(places), "privacy": privacy}, indent=2) + "\n",
                                   encoding="utf-8")
    except OSError:
        return  # a git folder that takes no file takes no commit either


def looked_at(folder: Path) -> set | None:
    """The places somebody looked at, or None where this clone has no note yet."""
    noted = last_look(folder)
    return {place for place in noted["places"] if isinstance(place, str)} if noted else None


def kept_at(folder: Path) -> tuple[str | None, dict[str, str]]:
    """The remote an instance is kept at, and every place it leads to: origin
    where there is one, otherwise the one that leads where somebody looked,
    and otherwise the first by name."""
    remotes = text(git(folder, "remote", check=False)).split()
    noted = looked_at(folder) or set()
    remote = "origin" if "origin" in remotes else max(
        remotes, key=lambda name: len(noted & set(leads_to(folder, name))), default=None)
    return remote, leads_to(folder, remote) if remote else {}


def to_look_at(copy: Path, places) -> bool:
    """Whether where an instance leads has to be looked at before anything is
    sent there: the settings page says it is kept nowhere but this machine,
    or one of the places is not noted. A clone with no note yet goes by what
    the place holds, once that is fetched, and can say so of one only."""
    noted = looked_at(copy)
    return bool(places) and (read_settings(copy).get("privacy") == "local"
                             or (len(places) > 1 if noted is None else not set(places) <= noted))


def names_line(copy: Path) -> str:
    """The line every commit in the instance ends with. The names are on the
    settings page; an instance from before they moved there has them in about-me
    and the word list."""
    full = called = ""
    agent = "EF"  # the assistant starts out as EF, until the person gives it another name
    page = copy / "settings.md"
    lines = dict(re.findall(r"^([a-z_]+):[ \t]*(.*)$", read_page(page), re.M)) if page.is_file() else {}
    if "system_name" in lines:
        full, called = lines.get("full_name", "").strip(), lines.get("called", "").strip()
        agent = lines.get("assistant_name", "").strip() or agent
        person = full or called
        return f"{person}, assisted by {agent}" if person else f"Assisted by {agent}"
    about = copy / "records" / "personhood" / "about-me.md"
    if about.is_file():
        head = read_page(about).partition("\n---")[0]
        for key, value in re.findall(r"^(full_name|called):\s*(.+)$", head, re.M):
            value = value.strip()
            try:
                value = json.loads(value) if value.startswith('"') else value.strip("'")
            except ValueError:
                pass
            if key == "full_name":
                full = str(value)
            else:
                called = str(value)
    words = copy / "records" / "personhood" / "words.jsonl"
    if words.is_file():
        for line in read_page(words).split("\n"):
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            if isinstance(entry, dict) and entry.get("means") == "name: agent" and entry.get("word"):
                agent = str(entry["word"])
    person = full or called
    return f"{person}, assisted by {agent}" if person else f"Assisted by {agent}"


def their_today(copy: Path) -> datetime.date:
    """Today where the person is: in the time zone on their settings page,
    or by the machine's own clock when none is kept."""
    page = copy / "settings.md"
    text = read_page(page) if page.is_file() else ""
    found = re.search(r"^time_zone:[ \t]*(\S+)[ \t]*$", text, re.MULTILINE)
    if found:
        try:
            return datetime.datetime.now(zoneinfo.ZoneInfo(found.group(1))).date()
        except (zoneinfo.ZoneInfoNotFoundError, ValueError):
            pass
    return datetime.date.today()  # no time zone kept


def skill_version() -> str:
    skill_md = Path(__file__).resolve().parents[1] / "SKILL.md"
    found = re.search(r'version: "([^"]+)"', skill_md.read_text(encoding="utf-8")) if skill_md.is_file() else None
    return found.group(1) if found else "unknown"


def tree(top: Path, commit: str) -> dict[str, Version]:
    """Every file a commit has, by its name from the top of the repository."""
    held = {}
    for entry in entries(git(top, "ls-tree", "-r", "-z", "--full-tree", commit)):
        about, _, name = entry.partition("\t")
        mode, _, blob = about.split(" ")
        held[name] = (mode, blob)
    return held


def put(top: Path, files: dict[str, Version | None]) -> None:
    """Have git's index hold each of these files as it is given, or not at
    all. Nothing is written among the files themselves, so nothing can ever
    be written through a link, to a file it leads to."""
    gone = [name for name, version in files.items() if version is None]
    held = [f"{version[0]} {version[1]} 0\t{name}" for name, version in files.items() if version is not None]
    for how, lines in ((("--force-remove", "-z", "--stdin"), gone), (("-z", "--index-info"), held)):
        if lines:
            git(top, "update-index", *how, given=b"".join(os.fsencode(line) + b"\0" for line in lines))


def inside(top: Path, version: Version | None) -> bytes | None:
    """What is in a file. For a link that is where it leads, and for a
    repository kept inside this one, the commit it is at."""
    if version is None:
        return None
    mode, blob = version
    return f"Subproject commit {blob}\n".encode() if mode == "160000" else git(top, "cat-file", "blob", blob).stdout


def name_for_git(copy: Path) -> str:
    """The name git is given for an instance: the person's, as their settings
    page has it now, or the system's. Never one that is only punctuation:
    git refuses that, and nothing could be saved."""
    names = names_line(copy).rpartition(", assisted by ")[0], str(read_settings(copy).get("system_name", ""))
    return next((name for name in names if re.search(r"""[^\s.,:;<>"'\\]""", name)), "Centered")


def gave_before(folder: Path, here: str) -> bool:
    """Whether the name git has here is one that Centered gave it before
    version 2.8.0 of this skill, the first to note what it gives. It counts
    only where every trace says so. Git's settings here held Centered's own
    notes before they held a name. And the first change saved here since was
    signed with this very name, the one on the settings page then, and with
    no address: setup's own, or, in a clone of what setup made elsewhere,
    the first after cloning, where git is told nothing else on this machine."""
    def said(*words: str) -> str:
        return text(git(folder, *words, check=False))

    told = said("config", "--local", "--name-only", "--list").splitlines()
    if not next((key for key in told if key == "user.name" or key.startswith("centered.")), "").startswith("centered."):
        return False
    began, signed = said("config", "--local", "--get", "centered.setup.commit"), ""
    if began:
        signed = said("log", "-1", "--format=%cn <%ce>", began, "--")
    elif said("config", "--get-all", "user.name") == here and not said("config", "--get-all", "user.email"):
        log = [line.split("\t") for line in
               said("log", "-g", "--format=%H%x09%gn <%ge>%x09%gs", "HEAD", "--").splitlines()]
        if len(log) > 1 and log[-1][-1].startswith("clone: "):
            began, signed = log[-1][0], log[-2][1]
    if signed != f"{here} <>":
        return False
    page = dict(re.findall(r"(?m)^(full_name|called|system_name):[ \t]*(\S.*?)[ \t]*$",
                           said("show", f"{began}:./settings.md")))
    return here == (page.get("full_name") or page.get("called") or page.get("system_name"))


def give_identity(folder: Path, name: str, follow: bool = True) -> list[str]:
    """Git puts a name on every commit, and will neither commit nor bring two
    places together on a machine that has told it none. There, this
    repository alone is given the person's name, or the system's, and no
    address: none is asked for, and none is made up. Returns what was set.

    A name given so follows the settings page, so that one the person has
    left behind is not put on what is saved from then on. What the person
    told git themselves is never changed. So the name given is noted, and
    git's is Centered's only while it is still that one, word for word, with
    no address told beside it. Once it is not, the note is emptied, and
    git's name is theirs for good. Without follow, a name git has already is
    left as it is: another place may have a newer settings page."""
    def local(key: str) -> str | None:
        told = git(folder, "config", "--local", "--get", key, check=False)
        return text(told) if told.returncode == 0 else None

    def put(key: str, value: str) -> bool:
        return git(folder, "config", "--local", key, value, check=False).returncode == 0

    here, noted = local("user.name"), local(GAVE)
    ours = bool(here) and not local("user.email") \
        and (here == noted if noted is not None else gave_before(folder, here))
    given, made = here if ours else "", []
    if ours and follow and here != name:
        given = name if put("user.name", name) else here
    elif git(folder, "var", "GIT_AUTHOR_IDENT", check=False).returncode != 0:
        made = [key for key, value in (("user.name", name), ("user.email", ""))
                if git(folder, "config", "--get", key, check=False).returncode != 0 and put(key, value)]
        if made:
            given = name if "user.name" in made else ""
    if given != noted:
        put(GAVE, given)
    return made


def typed_elsewhere(copy: Path) -> bool:
    """Whether the settings page was last saved by no skill, as on the
    website the repository is kept on, where nothing looks at what was
    typed, and setup has not looked at it here since."""
    page = text(git(copy, "rev-parse", "--verify", "--quiet", "HEAD:./settings.md", check=False))
    saved = text(git(copy, "log", "-1", "--format=%B", "--", "settings.md", check=False))
    return bool(page and saved) and not re.search(r"(?m)^Skill: ", saved) \
        and page != text(git(copy, "config", "--local", "--get", LOOKED, check=False))


def is_text(data: bytes) -> bool:
    """Whether a file is text, in UTF-8, as all that Centered writes is."""
    try:
        return "\0" not in data.decode("utf-8")
    except UnicodeDecodeError:
        return False


def lines_of(data: bytes | None) -> list[bytes]:
    """The lines of a log, just as they are. One ends at a line feed and
    nowhere else: what is said in it may hold other characters that some
    programs end a line at, and may not be in UTF-8."""
    return [line for line in re.split(rb"\r?\n", data or b"") if line.strip()]


def join_lines(base: bytes | None, here: bytes, there: bytes) -> tuple[bytes, list[str]]:
    """Every line from both places, as often as it was written, without what
    either took out. And each line that neither has any more, where the two
    do not have the same in its place: one may have taken it out, and the
    other have changed it."""
    was, ours, theirs = lines_of(base), lines_of(here), lines_of(there)
    before, here_now, there_now = map(collections.Counter, (was, ours, theirs))
    left: dict[bytes, int] = {}
    for line in {*was, *ours, *theirs}:
        had, (least, most) = before[line], sorted((here_now[line], there_now[line]))
        # What both took out, or both wrote once more, counts once.
        left[line] = min(had, least) + max(had, most) - had
    joined, there_are = [], collections.Counter()
    for lines in (theirs, ours):
        so_far = collections.Counter()
        for line in lines:
            so_far[line] += 1
            if there_are[line] < min(so_far[line], left[line]):
                there_are[line] += 1
                joined.append(line + b"\n")

    def instead(now: list[bytes]) -> dict[bytes, list[bytes]]:
        """The line that is there now in the place of each one that was there before, or none."""
        told = difflib.SequenceMatcher(None, was, now, autojunk=False).get_opcodes()
        return {was[at]: now[start + at - first:end][:1]
                for _, first, last, start, end in told for at in range(first, last)}

    gone = [line for line in dict.fromkeys(was) if not here_now[line] and not there_now[line]]
    if gone:
        here_instead, there_instead = instead(ours), instead(theirs)
        gone = [line for line in gone if here_instead[line] != there_instead[line]]
    return b"".join(joined), [line.decode("utf-8", errors="replace") for line in gone]


def difference(path: str, there: bytes, here: bytes) -> str:
    """What this place had in place of the remote's version, as a fenced diff."""
    def lines_in(data: bytes) -> list[str]:
        found = re.split(r"\r?\n", data.decode("utf-8", errors="replace"))
        return found if found[-1] else found[:-1]

    lines = list(difflib.unified_diff(lines_in(there), lines_in(here), f"kept/{path}", f"other/{path}", lineterm=""))
    fence = "`" * max(4, max((len(run) for line in lines for run in re.findall(r"`+", line)), default=0) + 1)
    return "\n".join([fence + "diff", *lines, fence])


def join_manifest(here: bytes, there: bytes) -> str | None:
    """The remote's manifest, with any skill only this place lists added to it."""
    ours, theirs = read_json(here, None), read_json(there, None)
    if not isinstance(ours, dict) or not isinstance(theirs, dict):
        return None
    listed = {entry.get("name") for entry in theirs.get("skills", []) if isinstance(entry, dict)}
    extra = [e for e in ours.get("skills", []) if isinstance(e, dict) and e.get("name") not in listed]
    theirs["skills"] = sorted([*theirs.get("skills", []), *extra], key=lambda e: str(e.get("name")))
    # Skills the person had removed, in either place. If one is also listed as
    # installed now, the next update settles it.
    removed = {n for side in (ours, theirs) for n in side.get("removed", []) if isinstance(n, str)}
    if removed:
        theirs["removed"] = sorted(removed)
    # A one-time move made in either place is made: it is not asked for again.
    made = [m for side in (theirs, ours) for m in side.get("moved", []) if isinstance(m, dict)]
    made = [m for at, m in enumerate(made) if m not in made[:at]]
    if made:
        theirs["moved"] = sorted(made, key=lambda m: (str(m.get("skill")), str(m.get("version"))))
        waiting = [m for m in theirs.get("moves", []) if not isinstance(m, dict) or not m.get("version")
                   or {"skill": m.get("skill"), "version": m["version"]} not in made]
        if waiting:
            theirs["moves"] = waiting
        else:
            theirs.pop("moves", None)
    return json.dumps(theirs, indent=2, ensure_ascii=False) + "\n"


def from_centered(path: str) -> bool:
    """Whether a path holds something Centered keeps for the instance, not a
    record or a page of the person's own: its choices, its list of skills,
    and a list kept under catalogs/. The plugin carries Centered's skills,
    so every skill in an instance is the person's."""
    return path in {"settings.md", "manifest.json"} or Path(path).parts[0] == "catalogs"


def settle(copy: Path, top: Path, today: str, keep_here: bool = False) -> dict:
    """Settle every file both places changed, in the folder the two are
    merged in, whose top is given. Leaves that merge ready to commit.

    Where one version has to stand, it is the one being brought in: the
    instance's main line, as the remote has it. With keep_here it is the one
    already here, since what is being brought in is then another place's
    own branch, and this place already holds the main line. Each file is
    settled in git's index alone: see put."""
    result: dict = {"joined": [], "taken_out": [], "both_kept": [], "stayed_removed": [], "kept_renamed": [],
                    "took_remote": []}
    # Git names every file from the top of the repository, which holds the
    # person's own files beside the instance: it is asked from there, and each
    # file is told apart, and listed, by its path from the top of the instance.
    unmerged: dict[str, dict[int, Version]] = {}
    for entry in entries(git(top, "ls-files", "--unmerged", "-z")):
        about, _, path = entry.partition("\t")
        mode, blob, number = about.split(" ")
        unmerged.setdefault(path, {})[int(number)] = (mode, blob)
    # The pages already set aside, here and in what is being brought in: a new one is given a name of its own.
    aside = set(entries(git(top, "ls-files", "-z", "--", f"{copy.name}/set-aside")))

    def wrote(held: str | bytes, mode: str = "100644") -> Version:
        given = held if isinstance(held, bytes) else held.encode("utf-8", errors="replace")
        return mode, text(git(top, "hash-object", "-w", "--stdin", given=given))

    def set_aside(name: str, suffix: str = ".md") -> str:
        """A name nothing has yet, under set-aside/, for what one place had in this file."""
        stem = re.sub(r"[^a-z0-9]+", "-", Path(name).with_suffix("").as_posix().lower()).strip("-")
        stem = f"set-aside/two-versions-{stem[:120]}"
        page, count = f"{stem}{suffix}", 1
        while f"{copy.name}/{page}" in aside or os.path.lexists(copy / page):
            count += 1
            page = f"{stem}-{count}{suffix}"
        aside.add(f"{copy.name}/{page}")
        return page

    for path, held in unmerged.items():
        name = shown(copy, path)
        # "there" is the version that stands, and "here" the other one.
        base, here, there = (held.get(number) for number in ((1, 3, 2) if keep_here else (1, 2, 3)))
        if here is None or there is None:
            only = here or there
            if from_centered(name) and there:
                put(top, {path: there})
                result["took_remote"].append(name)
            elif only and base is None and not from_centered(name):
                # Not a removal: neither place had this before under this name. One has a folder where the other
                # has this file, and git gave the file a name of its own beside it.
                put(top, {path: only})
                result["kept_renamed"].append(name)
            else:
                put(top, {path: None})
                if only:
                    # One place removed it and the other changed it. Where
                    # neither has it, it is the name both moved it from.
                    result["stayed_removed"].append(name)
            continue
        ours, theirs = inside(top, here), inside(top, there)
        # A link, or a repository kept inside this one, is never joined with anything: one of the two stands as it is.
        plain = {here[0], there[0]} <= ORDINARY
        if name == "manifest.json" and plain and (joined := join_manifest(ours, theirs)) is not None:
            put(top, {path: wrote(joined, there[0])})
            result["took_remote"].append(name)
        elif from_centered(name):
            put(top, {path: there})
            result["took_remote"].append(name)
        elif plain and name.endswith(".jsonl") and not name.startswith("../"):  # the instance's: a line for each record
            lines, gone = join_lines(inside(top, base), ours, theirs)
            put(top, {path: wrote(lines, there[0])})
            result["joined"].append(name)
            result["taken_out"] += [{"path": name, "line": line} for line in gone]
        elif plain and not (is_text(ours) and is_text(theirs)):
            page = set_aside(name, re.sub(r"[^.a-z0-9]+", "", Path(name).suffix.lower())[:20].rstrip("."))
            put(top, {path: there, f"{copy.name}/{page}": ("100644", here[1])})
            result["both_kept"].append({"path": name, "kept": page})
        elif plain and name.endswith(".md") and Path(name).parts[0] == "records":
            put(top, {path: wrote("\n".join([
                theirs.decode("utf-8", errors="replace").rstrip("\n"),
                "",
                "## Two versions",
                "",
                f"This was changed in two places before they were brought together on {today}.",
                "What is above is one version. The other differed as shown here: a line",
                "starting `-` is above, and a line starting `+` is what the other had.",
                "",
                difference(name, theirs, ours),
                "",
            ]), there[0])})
            result["both_kept"].append({"path": name, "kept": name})
        else:
            page = set_aside(name)
            put(top, {path: there, f"{copy.name}/{page}": wrote("\n".join([
                "---",
                f"name: Two versions of {name}",
                f"file: {name}",
                "---",
                "",
                f"# Two versions of `{name}`",
                "",
                f"`{name}` was changed in two places before they were brought together on",
                f"{today}. The file holds one version. The other differed as shown here: a",
                "line starting `-` is in the file, and a line starting `+` is what the other",
                "had.",
                "",
                difference(name.removeprefix("../"), theirs, ours),
                "",
            ]))})
            result["both_kept"].append({"path": name, "kept": page})
    return result


def folders_of(files) -> set[str]:
    """Every folder these files are in, and the folders those are in."""
    found: set[str] = set()
    for name in files:
        folder = os.path.dirname(name)
        while folder and folder not in found:
            found.add(folder)
            folder = os.path.dirname(folder)
    return found


def what_each_did(top: Path, commits: list[str],
                  merges: set[str] | None = None) -> list[tuple[str, dict[str, str], dict[str, str], dict[str, str]]]:
    """What each of these commits did, in the order they are given: the
    commit, the files it took out and those it put in, each with git's name
    for what was in it, and those it renamed, by git's word. A merge is
    there once for each of the commits it joined, as it differs from that
    one, and has renamed only what is just as it was."""
    told = iter(entries(git(top, "diff-tree", "--stdin", "-m", "-r", "-M", "--no-rename-empty", "--diff-filter=ADR",
                            "--raw", "-z", given="".join(f"{commit}\n" for commit in commits).encode())))
    did: list[tuple[str, dict[str, str], dict[str, str], dict[str, str]]] = []
    for word in told:
        if not word.startswith(":"):
            did.append((word, {}, {}, {}))
            continue
        _, out, put_in, renamed = did[-1]
        _, _, was, holds, how = word.split(" ")
        name = next(told)
        if how[0] == "R" and (how == "R100" or did[-1][0] not in (merges or ())):
            renamed[name] = next(told)
        elif how == "A":
            put_in[name] = holds
        else:
            out[name] = was
            if how != "D":
                put_in[next(told)] = holds
    return did


def followed(top: Path, side: str, other: str, bases: list[str], began: dict[str, Version],
             held: dict[str, Version]) -> dict[str, str | None]:
    """What one place did with the names of the files that both began with:
    the name each one it renamed has there by now, and None for each one it
    removed. A file that is there under its old name is not listed.

    The place's own history says so, one commit at a time. How alike two
    files are at the two ends says nothing: a short record that was renamed
    and written in since is like no other, and a new one is much like one
    that was removed beside it. In one commit, git's word is taken for which
    file was renamed, and a commit that takes one file out of a folder and
    puts one in has renamed it, however much of it was written anew. A file
    that was removed and comes again just as it was is the same one, and any
    other that is given its name later is not. A merge renames nothing, but
    it may have put a file, as it was, where its folder is by then."""
    line = [words.split() for words in text(git(
        top, "rev-list", "--parents", "--reverse", "--topo-order", side, f"^{other}")).splitlines()]
    merges = {commit for commit, *parents in line if len(parents) > 1}
    after = set(text(git(top, "rev-list", "--ancestry-path", side, *(f"^{base}" for base in bases))).split())

    def given_up(commit: str) -> set[str]:
        """The names that files this commit still had lost on the way to the beginning."""
        lost: set[str] = set()
        for base in bases:
            parted = text(git(top, "merge-base", "--all", base, commit, check=False)).split()
            files = {name: version for each in parted for name, version in tree(top, each).items()}
            lost.update(followed(top, base, commit, parted, files, tree(top, base)))
        return lost

    now: dict[str, str | None] = {}
    called = {name: name for name in began}  # which of those files has a name by then
    removed: dict[str, str] = {}  # and which was removed, by what was in it
    own: set[str] = set()  # the names this place gave files before it had all of the beginning
    for commit, out, put_in, renamed in what_each_did(top, [commit for commit, *_ in line], merges):
        if commit not in merges:
            folders = [collections.Counter(map(os.path.dirname, names)) for names in (out, put_in)]
            for name in list(out):
                folder = os.path.dirname(name)
                if folders[0][folder] == folders[1][folder] == 1:
                    renamed[name] = next(each for each in put_in if os.path.dirname(each) == folder)
                    del out[name], put_in[renamed[name]]
        known = {name for name in (*out, *renamed) if name in called}
        if commit not in after:
            # Done before this place had all of the beginning. The name may have been another file's then.
            same = {name for name in known if called[name] == name}
            if same:
                known -= same & (own | given_up(commit))
            if commit not in merges:
                own = own - out.keys() - renamed.keys() | put_in.keys() | set(renamed.values())
        moved = {called.pop(name): to for name, to in renamed.items() if name in known}
        for name, held_then in out.items():
            if name in known:
                removed[held_then] = called.pop(name)
                now[removed[held_then]] = None
        for name, holds in put_in.items():
            if commit not in merges and holds in removed:
                moved[removed.pop(holds)] = name
        now.update(moved)
        called.update({to: name for name, to in moved.items()})
    return {name: to if to in held else None for name, to in now.items()
            if to != name and held.get(name) != began[name]}


def by_their_history(copy: Path, top: Path, base: str, bases: list[str], one: str,
                     two: str) -> tuple[list[dict[str, Version]], dict]:
    """The files of a beginning and of the two places that went on from it,
    each under one name in all three, so that they can be joined by name
    alone. What each place did with a name is what its history says it did:
    see followed. Returns nothing where every file has one name already, and
    what was settled on the way.

      * One place removed a file: it stays removed, whatever the other
        called it or wrote in it.
      * One renamed it: it has the new name in the other too, so that what
        was written there goes into it. Where the other has a file of its
        own by that name, the two are kept beside each other, that one under
        the name it had.
      * Each gave it a name of its own: it is kept under both.
      * One renamed a folder, and the other put a file in it: that file goes
        where the folder is now."""
    began, *sides = trees = [tree(top, commit) for commit in (base, one, two)]
    did = [followed(top, side, other, bases, began, held) for side, other, held in zip((one, two), (two, one), sides)]
    first = {name: began[name] for name in sorted({*did[0], *did[1]}) if not from_centered(shown(copy, name))}
    if not first:
        return [], {}
    said: dict = {"stayed_removed": [], "kept_renamed": []}
    there_were = [folders_of(held) for held in sides]
    names_then = set(began)

    # Every such file is taken out of its place, and then put back where it belongs.
    names = {was: [each.get(was, was) for each in did] for was in first}
    has = {was: [held.get(name) for name, held in zip(names[was], sides)] for was in first}
    for was in first:
        began.pop(was)
        for name, held in zip(names[was], sides):
            held.pop(name, None)
    for was, versions in list(has.items()):
        if None in versions:
            said["stayed_removed"] += [shown(copy, name) for name, version in zip(names[was], versions)
                                       if version and (name, version) != (was, first[was])]
            del has[was]
    for at, held in enumerate(sides):
        held.update({names[was][at]: versions[at] for was, versions in has.items() if names[was][at] != was})
        # What only the other place renamed. It has that name here too, unless a file or a folder here has it already.
        waits = {was: names[was][1 - at] for was in has if names[was][at] == was}
        while True:
            folders = folders_of(held)
            stays = [was for was, to in waits.items()
                     if to in held or to in folders or not held.keys().isdisjoint(folders_of([to]))]
            if not stays:
                break
            for was in stays:
                del waits[was]
                if has[was][at] != first[was]:
                    held[was] = has[was][at]
                    said["kept_renamed"].append(shown(copy, was))
        for was, to in waits.items():
            held[to], names[was][at] = has[was][at], to
    for was, (name, other) in names.items():
        if was in has and name == other:
            began[name] = first[was]
        elif was in has and was not in (name, other):
            said["kept_renamed"] += [shown(copy, name), shown(copy, other)]

    for at, each in enumerate(did):
        # Where each folder that one place has no more went: where most of its files are now.
        went: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        for was, to in each.items():
            while to and was != to and os.path.basename(was) == os.path.basename(to):
                was, to = os.path.dirname(was), os.path.dirname(to)
                if was not in there_were[at]:
                    went[was][to] += 1
        folders = folders_of(name for held in trees for name in held) if went else set()
        for name in sorted(sides[1 - at]) if went else []:
            folder = os.path.dirname(name)
            while folder and folder not in went:
                folder = os.path.dirname(folder)
            most = went[folder].most_common(2) if folder else []
            if not most or len(most) > 1 and most[0][1] == most[1][1]:
                continue
            if name in began and sides[at].get(name) != began[name]:
                continue  # both wrote in it: only a file that stays just as it was is put elsewhere by a merge
            to = most[0][0] + name[len(folder):]
            above = folders_of([to])
            if to in names_then or to in folders or any(to in held or not held.keys().isdisjoint(above)
                                                        for held in trees):
                continue  # or it would look later as if the file that had this name was the one put here
            for held in trees:
                if name in held:
                    held[to] = held.pop(name)
            folders |= above
            said["kept_renamed"] = [*(kept for kept in said["kept_renamed"] if kept != shown(copy, name)), shown(copy, to)]
    return trees, said


def bring_together(copy: Path, upstream: str, today: str, keep_here: bool = False,
                   remote: str | None = None) -> tuple[str, dict]:
    """Merge the remote's commits with the ones here. Returns the one commit
    that makes of them, which this place can then move up to, and what was
    settled for it. keep_here is as for settle(). The remote is named so that
    a place that holds only the latest of the history can fetch the rest of
    it.

    Nothing here is touched. Git merges in a folder of its own, inside its
    own folder, where no other program and nobody's unsaved work is, and
    which is taken away afterwards. So a run that is ended at any moment
    leaves no merge under way here, and no file half written: only that
    folder, which a later run takes away.

    Git joins the two file by file, each by its name. It would also take a
    file that is gone for renamed where a new one is much like it, and is
    told not to: where a file has another name by now, commits are made for
    it to merge in which that file has one name from the start. See
    by_their_history. They are no part of the instance's history.

    What is here and what is being brought in may have no beginning in
    common: the instance was set up in a folder of its own, and the repository
    it is kept in was begun with a page or two, as a host offers to. Those
    are joined, and where both have a file of one name the instance's stands.
    Anything more there is another history, and nothing is done with it.
    """
    start = text(git(copy, "rev-parse", "HEAD"))

    def strangers() -> bool:
        return git(copy, "merge-base", "HEAD", upstream, check=False).returncode != 0

    more: list[str] = []
    fetched = False
    shallow = text(git(copy, "rev-parse", "--is-shallow-repository", check=False)) == "true"
    if strangers() and shallow and remote:
        # Some places hold only the latest of an instance's history, and what they
        # are given later may not join up with it. The rest is fetched before
        # the two are taken for histories that never met.
        fetched = git(copy, "fetch", "--quiet", "--unshallow", remote, f"+refs/heads/*:refs/remotes/{remote}/*",
                      check=False, timeout=120).returncode == 0
        shallow = text(git(copy, "rev-parse", "--is-shallow-repository", check=False)) == "true"
    if strangers():
        there = entries(git(copy.parent, "ls-tree", "--name-only", "-z", upstream))  # at the repository's top
        if not there or any(name not in NEW_REPOSITORY for name in there):
            if shallow and not fetched:
                # Where the rest was fetched and the two still never met, the
                # remote holds something else, however this place was cloned.
                raise GitFailed("this place holds only the latest of the instance's history, and could not fetch the "
                                "rest to bring the two together")
            raise AnotherThere
        more, keep_here = ["--allow-unrelated-histories"], True

    def take_away(folder: Path) -> None:
        git(copy, "worktree", "remove", "--force", "--force", str(folder), check=False)
        shutil.rmtree(folder, ignore_errors=True)

    common = git_folder(copy)
    for left in common.glob(f"{TOGETHER}*"):
        if time.time() - left.stat().st_mtime > 3600:  # left by a run that was ended, and no other run's at work now
            take_away(left)
    top = Path(tempfile.mkdtemp(prefix=TOGETHER, dir=common))

    def merged(one: str, two: str) -> tuple[str, dict]:
        """What comes of two commits, all of it settled: the files, as git
        keeps those of a commit, and what was settled for them."""
        git(top, "merge", "--quit", check=False)
        git(top, "update-ref", "--no-deref", "HEAD", one)
        git(top, "read-tree", "--empty")
        git(top, "clean", "-ffdxq")
        # Git takes a file that is not in the folder for one that is as it was, and writes only what the merge changes.
        git(top, "read-tree", "HEAD")
        done = git(top, "merge", "--no-commit", "--no-ff", "-X", "no-renames", *more, two, check=False, told=PLAINLY)
        under_way = git(top, "rev-parse", "--verify", "--quiet", "MERGE_HEAD", check=False).returncode == 0
        # Where it says it failed and leaves nothing to settle, it merged nothing, as when its index was held.
        if not under_way or done.returncode not in (0, 1) \
                or done.returncode == 1 and not git(top, "ls-files", "--unmerged").stdout:
            raise GitFailed(f"git merge: {done.stderr.decode(errors='replace').strip()}")
        settled = settle(copy, top, today, keep_here)
        return text(git(top, "write-tree")), settled

    def made(which: str, files: str | dict[str, Version], *after: str) -> str:
        """A commit of these files, for git to merge and for nothing else."""
        if not isinstance(files, str):
            git(top, "read-tree", "--empty")
            put(top, files)
            files = text(git(top, "write-tree"))
        return text(git(top, "commit-tree", *(word for each in after for word in ("-p", each)),
                        "-m", f"Made for merging: {which}", files))

    try:
        git(copy, "worktree", "add", "--quiet", "--no-checkout", "--detach", str(top), start)
        ends, renamed = (start, upstream), {}
        bases = text(git(top, "merge-base", "--all", start, upstream, check=False)).split()
        base, *others = bases or [""]
        for other in others:  # places that have brought in each other's work before have more than one beginning
            base = made("the beginning", merged(base, other)[0], base, other)
        if base:
            files, renamed = by_their_history(copy, top, base, bases, start, upstream)
            if files:
                first = made("the beginning", files[0])
                ends = made("here", files[1], first), "refs/worktree/there"
                git(top, "update-ref", ends[1], made("there", files[2], first))
        files, settled = merged(*ends)
        message = "\n".join([
            "instance: bring together changes made in two places",
            "",
            f"Skill: plain-text-records {skill_version()}",
            "",
            names_line(copy),
        ])
        signed = text(git(copy, "config", "--type=bool", "--get", "commit.gpgSign", check=False)) == "true"
        goal = text(git(top, "commit-tree", *(["-S"] if signed else []), "-p", start, "-p", upstream, "-m", message, files))
        together = {key: [*renamed.get(key, []), *paths] for key, paths in settled.items()}
        return goal, {"merged": True, **{key: paths for key, paths in together.items() if paths}}
    finally:
        take_away(top)


def move_up(copy: Path, goal: str) -> bool:
    """Bring this place up to a commit that comes after the one it is at.
    False, with nothing changed, where something here that is not committed
    is in the way: a file or a folder git would write over, or a file taken
    out of the folder, which would come back with nothing said."""
    top = copy.parent
    comes = entries(git(top, "diff-tree", "-r", "--no-renames", "--diff-filter=d", "--name-only", "-z", "HEAD", goal))
    if set(comes) & set(entries(git(top, "ls-files", "--deleted", "-z"))):
        return False
    # A setting of the person's own may have git put unsaved changes away and
    # bring them back around a merge, which can leave its markers in a file.
    moved = git(copy, "-c", "merge.autoStash=false", "merge", "--quiet", "--ff-only", goal, check=False, told=PLAINLY)
    said = moved.stderr.decode(errors="replace").strip()
    if moved.returncode == 0:
        return True
    if IN_THE_WAY.search(said):
        return False
    if moved.returncode == 1:
        # Git stopped part-way through writing files. One that already holds
        # what it was to hold is put back as it is committed here, and one that
        # holds anything else is left as it is.
        was, now = tree(top, "HEAD"), tree(top, goal)
        differ = [path for path in {**was, **now} if was.get(path) != now.get(path)]
        for path in differ:
            if path in now and os.path.isfile(top / path) and not os.path.islink(top / path) \
                    and text(git(top, "hash-object", "--", path, check=False)) == now[path][1]:
                (top / path).unlink()
        git(top, "checkout-index", "-q", "-z", "--stdin", check=False,
            given=b"".join(os.fsencode(path) + b"\0" for path in differ if path in was))
    raise GitFailed(f"git merge: {said}")


def left_under_way(copy: Path) -> None:
    """Put back a merge that is under way here with nothing in it: nothing
    staged, nothing to settle. That is what a run leaves when git could
    start a merge and could not go on, and the next ordinary commit would
    conclude it with this place's files alone. A merge that holds changes
    is someone's work, and is left: its files are listed as not committed."""
    if git(copy, "rev-parse", "--verify", "--quiet", "MERGE_HEAD", check=False).returncode != 0:
        return
    if git(copy, "status", "--porcelain", "--untracked-files=no", check=False).stdout.strip():
        return
    git(copy, "merge", "--abort", check=False)
    git(copy, "merge", "--quit", check=False)


def brought_in(copy: Path, before: str, after: str) -> dict:
    """What changed between two commits, by kind."""
    paths = entries(git(copy, "diff", "--name-only", "-z", before, after))
    # Git names each file from the top of the repository: what is the instance's is told by its path from the instance.
    inner = [p[len(copy.name) + 1:] for p in paths if p.startswith(f"{copy.name}/")]
    skills = sorted({Path(p).parts[1] for p in inner if p.startswith("skills/") and len(Path(p).parts) > 2})
    pages = [p for p in SHOWN_PAGES if p in paths or p in inner]
    records = sum(1 for p in inner if p.startswith("records/"))
    found = {"skills_changed": skills, "pages_changed": pages, "records_changed": records}
    return {key: value for key, value in found.items() if value}


def starts_from(copy: Path, remote: str) -> str | None:
    """The branch a remote with nothing in it says it starts from, or None
    when it does not say. A remote tells git that as git lists its
    branches, where both are new enough, and git shows it only in its
    trace of what passed between them. A name that would not come through
    the trace as it is spelled counts as not said."""
    asked = git(copy, "ls-remote", "--symref", remote, "HEAD", check=False, timeout=60,
                told={"GIT_TRACE_PACKET": "1"})
    said = re.search(r"unborn HEAD symref-target:refs/heads/(\S+)", asked.stderr.decode(errors="replace"))
    if asked.returncode != 0 or not said or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]*", said.group(1)):
        return None
    return said.group(1)


def first_branch(address: str, branch: str) -> str:
    """The branch to send first to a remote with nothing in it that does
    not say which branch it starts from. GitHub starts a repository from
    the first branch it is sent, so there it is main, whatever branch this
    place is on. A remote of any other kind may have settled already which
    branch it starts from, and this place's own branch is sent as it
    always was."""
    return "main" if GITHUB.search(address) else branch


SETTING_LISTS = ("sources", "checkup_on", "nudges_without")


def read_settings(copy: Path) -> dict:
    """The person's choices: the 'key: value' lines of settings.md."""
    page = copy / "settings.md"
    if not page.is_file():
        return {}
    found = {}
    for line in read_page(page).splitlines():
        match = re.match(r"^([a-z_]+):[ \t]*(.*)$", line)
        if not match or not match.group(2).strip():
            continue
        key, value = match.group(1), match.group(2).strip()
        found[key] = [part.strip() for part in value.split(",") if part.strip()] if key in SETTING_LISTS else value
    return found


HOOK = """#!/bin/sh
# Centered: check settings.md before every commit that changes it.
setup={setup}
page={page}
if [ -f "$page" ] && [ -f "$setup" ] && ! git diff --quiet HEAD -- "$page" 2>/dev/null; then
  python3 "$setup" settings --at-commit && git add "$page"
fi
{after}exit 0
"""
HOOK_MARK = "\n".join(HOOK.split("\n")[:2])  # how a hook of Centered's begins
# How the hook goes on to the person's own, where git keeps their hooks for every repository.
AFTER = """theirs={theirs}
if [ -x "$theirs" ]; then
  exec "$theirs" "$@"
fi
"""


def hook_for(copy: Path, theirs: Path | None = None) -> str:
    """The hook, naming setup's script where it is kept, in full: in a
    plugin, whose folder is named for its version. Every pull and push
    writes the hook again if that place has changed, and until then a hook
    that names a script no longer there lets the commit go on unchecked.
    Git runs a hook at the top of the repository, so the settings page is
    named from there. When the person keeps hooks of their own for every
    repository, the hook runs theirs after its check."""
    setup = Path(__file__).resolve().parents[2] / "centered-setup" / "scripts" / "setup_instance.py"
    after = AFTER.format(theirs=shlex.quote(theirs.as_posix())) if theirs else ""
    return HOOK.format(setup=shlex.quote(setup.as_posix()), page=shlex.quote(f"{copy.name}/settings.md"), after=after)


def keep_hook(copy: Path) -> None:
    """Make sure this clone checks the settings page at every commit. The
    hook is kept in the instance's own git folder and nowhere else. Where git is
    told to keep the hooks of every repository in one place of the person's,
    the instance is told to use its own folder, and the hook there runs the
    person's own from that place after its check; a hook of Centered's
    found in that place, where it would run for every repository, is taken
    away. A hook of the person's own in the instance's folder is left alone, and
    so is a place for hooks set for this instance alone."""
    try:
        top = copy.parent  # git reads a place for hooks that is not given in full from the top of the repository
        common = Path(text(git(copy, "rev-parse", "--git-common-dir")))
        folder = (common if common.is_absolute() else copy / common).resolve() / "hooks"
        local = text(git(copy, "config", "--local", "--type=path", "--get", "core.hooksPath", check=False))
        if local and (Path(local) if Path(local).is_absolute() else top / local).resolve() != folder:
            return
        theirs = None
        for scope in ("--global", "--system"):
            everywhere = text(git(copy, "config", scope, "--type=path", "--get", "core.hooksPath", check=False))
            if everywhere:
                kept_at = (Path(everywhere) if Path(everywhere).is_absolute() else top / everywhere).resolve()
                theirs = None if kept_at == folder else kept_at / "pre-commit"
                break
        if theirs is not None and theirs.is_file() and theirs.read_text(
                encoding="utf-8", errors="replace").startswith(HOOK_MARK):
            theirs.unlink()  # Centered's, where it was once put by mistake
        path = folder / "pre-commit"
        if folder.is_symlink() or path.is_symlink():
            return  # it leads to something of the person's own, and nothing is written through it
        if path.is_file() and "Centered:" not in path.read_text(encoding="utf-8", errors="replace"):
            return
        hook = hook_for(copy, theirs)
        if not path.is_file() or path.read_text(encoding="utf-8") != hook:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(hook, encoding="utf-8")
            path.chmod(0o755)
        if theirs is not None and not local:
            git(copy, "config", "--local", "core.hooksPath", str(folder))
    except (OSError, GitFailed):
        return


def keep_home(copy: Path) -> None:
    """Note in this clone's own git settings where Centered is on this
    machine, so that an assistant that was handed nothing as the
    conversation began can find it: the page at the top of the repository
    says to ask git for it. It is never committed or sent, and is noted
    again whenever Centered's folder has moved, as a plugin's does with
    each version. On Windows a name that begins with a dot is shown like
    any other: there the instance's folder is marked hidden, and git is told
    to mark what it makes later the same way."""
    try:
        home = str(Path(__file__).resolve().parents[3])
        if text(git(copy, "config", "--local", "--get", "centered.home", check=False)) != home:
            git(copy, "config", "--local", "centered.home", home)
        if os.name == "nt":
            import ctypes
            if text(git(copy, "config", "--local", "--get", "core.hideDotFiles", check=False)) != "true":
                git(copy, "config", "--local", "core.hideDotFiles", "true")
            shown = ctypes.windll.kernel32.GetFileAttributesW(str(copy))
            if shown != -1 and not shown & 2:
                ctypes.windll.kernel32.SetFileAttributesW(str(copy), shown | 2)
    except Exception:  # nothing here may stop an instance being kept in step
        return


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Keep a personal Centered instance in step with the place it is kept.",
        epilog=__doc__.split("Exit codes:")[1].join(["Exit codes:", ""]),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("action", choices=["pull", "push"])
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the instance")
    args = parser.parse_args()

    copy = find_copy(args.copy.resolve())
    if copy is None:
        looked = places(args.copy.resolve())
        found = next((each for each in map(signs, looked) if any(each)), None)
        print(NO_PAGE if found == (True, False) else NO_LIST if found
              else NOT_A_COPYS if any((folder / "manifest.json").is_file() for folder in looked)
              else f"No {HIDDEN} folder with a manifest.json here or above: this is not a set-up Centered instance.",
              file=sys.stderr)
        return 1

    # Where the instance's folder is not at the top of its repository this script
    # stands aside: nothing is fetched, brought together or sent, and nothing
    # of that repository's is changed.
    if not alone(copy):
        print(json.dumps({"inside": True}, indent=2))
        return 0

    result: dict = {}
    keep_hook(copy)
    keep_home(copy)
    # The person may have changed their settings page by hand since the last conversation.
    edited: dict = {}
    if args.action == "pull" and subprocess.run(["git", "status", "--porcelain", "--", "settings.md"], cwd=copy,
                                                capture_output=True, text=True).stdout.strip():
        edited = {"settings_edited": True}
    try:
        remote, leads = kept_at(copy)
        if remote is None:
            print(json.dumps({"remote": False, **edited}, indent=2))
            return 0
        if to_look_at(copy, leads):
            print(json.dumps({"look_again": True, **edited}, indent=2))
            return 0

        # The branch by its whole name: git's short one is "heads/NAME" beside
        # a tag called NAME. A place may be on no branch at all, where an app
        # checked out a commit by itself: what is saved there goes to the
        # instance's main branch like anything else.
        head = text(git(copy, "symbolic-ref", "--quiet", "HEAD", check=False))
        branch = head[len("refs/heads/"):] if head.startswith("refs/heads/") else ""
        if branch:
            result["branch"] = branch
        give_identity(copy, name_for_git(copy), follow=False)
        left_under_way(copy)
        today = their_today(copy).isoformat()

        def tracked(name: str) -> str:
            """Where this place notes how far one of the remote's branches has got."""
            return f"refs/remotes/{remote}/{name}"

        def has(ref: str) -> bool:
            return git(copy, "rev-parse", "--verify", "--quiet", ref, check=False).returncode == 0

        def count(*span: str) -> int:
            return int(text(git(copy, "rev-list", "--count", *span)))

        def waiting() -> int:
            """How many commits are here and nowhere on the remote."""
            return count("HEAD", "--not", f"--remotes={remote}")

        def apart(main: str) -> int:
            """How many commits are here that the remote's main branch does not have."""
            return count(f"{tracked(main)}..HEAD") if has(tracked(main)) else count("HEAD")

        def known_main() -> str | None:
            """The instance's main branch, as far as this place knows without asking the remote."""
            if has(tracked("main")):
                return "main"
            head = text(git(copy, "symbolic-ref", "--quiet", tracked("HEAD"), check=False))
            name = head[len(tracked("")):] if head.startswith(tracked("")) else ""
            return name if name and has(tracked(name)) else None

        def find_main() -> str:
            """The instance's main branch, once the remote has been fetched: main
            where the remote has one, otherwise the branch the remote itself
            starts from, and, where it has nothing yet, the first branch to
            send it."""
            if has(tracked("main")):
                return "main"
            listed = text(git(copy, "for-each-ref", "--format=%(refname)", tracked("").rstrip("/"))).splitlines()
            if not [ref for ref in listed if ref != tracked("HEAD")]:
                return starts_from(copy, remote) \
                    or first_branch(text(git(copy, "remote", "get-url", remote, check=False)), branch or "main")
            asked = git(copy, "ls-remote", "--symref", remote, "HEAD", check=False, timeout=60)
            starts = re.search(r"(?m)^ref: refs/heads/(\S+)\tHEAD$", asked.stdout.decode(errors="replace"))
            if asked.returncode == 0 and starts and has(tracked(starts.group(1))):
                git(copy, "symbolic-ref", tracked("HEAD"), tracked(starts.group(1)), check=False)
                return starts.group(1)
            return known_main() or branch or "main"

        def send(name: str) -> bool:
            """Send what is here to one of the remote's branches, and note where
            that branch now is, which git does only in a clone made to follow it."""
            head = text(git(copy, "rev-parse", "HEAD"))
            sent = git(copy, "push", "--quiet", "--set-upstream", remote, f"HEAD:refs/heads/{name}",
                       check=False, timeout=60, told=PLAINLY)
            if sent.returncode != 0:
                reason[:] = [why_not(sent)]
                return False
            git(copy, "update-ref", tracked(name), head, check=False)
            git(copy, "config", "--local", SENDS, "true", check=False)
            return True

        def cannot_send(name: str) -> bool:
            """Whether nothing can be sent from this place, asked the first time
            only, and before anything is saved that would have to be: git goes
            as far as it can without sending. True only where what it said
            tells why."""
            if text(git(copy, "config", "--local", "--get", SENDS, check=False)):
                return False
            tried = git(copy, "push", "--quiet", "--dry-run", "--no-verify", remote, f"HEAD:refs/heads/{name}",
                        check=False, timeout=20, told=PLAINLY)
            if tried.returncode == 0:
                git(copy, "config", "--local", SENDS, "true", check=False)
                return False
            reason[:] = [why_not(tried)]
            return bool(reason[0])

        def changed_here(untracked: bool) -> list[str]:
            """What is not committed, anywhere in the repository: git puts back
            a merge it cannot finish over the whole of it, so a file of the
            person's own, outside the instance, stands in the way like any other."""
            listed = git(copy, "status", "--porcelain", "-z",
                         "--untracked-files=" + ("normal" if untracked else "no"))
            names, earlier = [], False
            for entry in listed.stdout.decode(errors="replace").split("\0"):
                # Asked this way, git gives each name as it is, spaces and accents included, and after a
                # renamed file the name it had before, which is not one more file.
                if not earlier and len(entry) > 3:
                    names.append(shown(copy, entry[3:]))
                earlier = not earlier and len(entry) > 3 and bool(set(entry[:2]) & set("RC"))
            return names

        def take_in(ref: str, keep_here: bool = False) -> bool:
            """Bring in what a remote branch has. False when files not
            committed here stood in the way. keep_here is as for settle()."""
            behind = count(f"HEAD..{ref}") if has(ref) else 0
            if not behind:
                return True
            before = text(git(copy, "rev-parse", "HEAD"))
            goal, together = ref, {}
            if count(f"{ref}..HEAD"):
                unsaved = changed_here(untracked=False)
                if unsaved:
                    result["uncommitted"] = unsaved
                    return False
                goal, together = bring_together(copy, ref, today, keep_here, remote)
            if not move_up(copy, goal):
                result["uncommitted"] = changed_here(untracked=True)
                return False
            for key, value in together.items():
                result[key] = value if key == "merged" else [*result.get(key, []), *value]
            result["pulled"] = result.get("pulled", 0) + behind
            found = brought_in(copy, before, text(git(copy, "rev-parse", "HEAD")))
            for key in ("skills_changed", "pages_changed"):
                if found.get(key) or result.get(key):
                    result[key] = sorted({*result.get(key, []), *found.get(key, [])})
            if found.get("records_changed"):
                result["records_changed"] = result.get("records_changed", 0) + found["records_changed"]
            return True

        def setup_commits() -> list[str]:
            """The commits this instance began with: each one in its history
            that added a manifest.json that lists skills. A repository may
            have held something else with a file of that name before. There
            is more than one where setup was run in two places before either
            had the other's, and the two were brought together since: git is
            asked for the whole history, since it would otherwise follow one
            of two lines that hold the same file. It is also told to show a
            first commit's changes, which a setting of the person's own may
            have turned off."""
            listed = text(git(copy, "-c", "log.showRoot=true", "log", "--full-history", "--diff-filter=A",
                              "--format=%H", "--", "manifest.json")).split()
            return [commit for commit in listed
                    if lists_skills(git(copy, "show", f"{commit}:./manifest.json", check=False).stdout)]

        def began_here(commit: str, began: list[str]) -> bool:
            """Whether a commit comes after one of this instance's setups."""
            return any(git(copy, "merge-base", "--is-ancestor", setup, commit, check=False).returncode == 0
                       for setup in began)

        def tidy(main: str) -> None:
            """Remove, where the instance is kept, the branches that waited beside
            its main branch, once the main branch holds all of each. Left
            there, every place would go on bringing one in, whatever became of
            its history since. Only a branch that began from this
            instance's setup is the instance's to remove, never the one the remote
            itself starts from, and only where it still is as this place saw
            it: one that has been sent more since stays."""
            listed = text(git(copy, "for-each-ref", "--format=%(refname) %(objectname)", f"--merged={tracked(main)}",
                              tracked("").rstrip("/"))).splitlines()
            waited = dict(line.split() for line in listed)
            for ref in (tracked("HEAD"), tracked(main)):
                waited.pop(ref, None)
            began = setup_commits() if waited else []
            waited = {ref[len(tracked("")):]: commit for ref, commit in waited.items() if began_here(commit, began)}
            if not waited:
                return
            asked = git(copy, "ls-remote", "--symref", remote, "HEAD", check=False, timeout=60)
            starts = re.search(r"(?m)^ref: refs/heads/(\S+)\tHEAD$", asked.stdout.decode(errors="replace"))
            if asked.returncode != 0 or not starts:
                return  # where the remote starts from cannot be told: nothing is removed
            waited.pop(starts.group(1), None)
            if not waited:
                return
            said = git(copy, "push", "--porcelain", remote,
                       *(f"--force-with-lease=refs/heads/{name}:{commit}" for name, commit in waited.items()),
                       *(f":refs/heads/{name}" for name in waited), check=False, timeout=60)
            removed = sorted(name for name in waited
                             if f"-\t:refs/heads/{name}\t" in said.stdout.decode(errors="replace"))
            for name in removed:
                git(copy, "update-ref", "-d", tracked(name), check=False)
            if removed:
                result["tidied"] = removed

        def take_in_others(main: str) -> bool:
            """Bring in what another place could only send to a branch of its
            own: each of the remote's other branches that holds something
            this place does not have, and began from this instance's setup, the
            commit that first added manifest.json. Where both changed the
            same lines, what is here stands. A clone that holds only the
            latest of the history takes a branch that parted before then for
            another history, and leaves it for a place that holds it all.
            False when files not committed here stood in the way."""
            listed = text(git(copy, "for-each-ref", "--sort=-committerdate", "--format=%(refname)",
                              "--no-merged=HEAD", tracked("").rstrip("/"))).splitlines()
            listed = [ref for ref in listed if ref not in (tracked("HEAD"), tracked(branch), tracked(main))]
            began = setup_commits() if listed else []
            for ref in listed:
                if not began_here(ref, began):
                    continue  # another history: not a place of this instance
                if not count(f"HEAD..{ref}"):
                    continue  # a branch brought in before this one already held it
                if not take_in(ref, keep_here=True):
                    return False
                result["also_from"] = [*result.get("also_from", []), ref[len(tracked("")):]]
            return True

        def holds_it() -> bool:
            """Whether the remote, once fetched, has this instance already: one of
            its branches comes after one of this instance's setups. A clone
            that holds only the latest of the history, which may not join up
            with what was fetched, fetches the rest before it says no."""
            def found() -> bool:
                began = setup_commits()
                listed = text(git(copy, "for-each-ref", "--format=%(refname)", tracked("").rstrip("/"))).splitlines()
                return any(began_here(ref, began) for ref in listed if ref != tracked("HEAD"))

            if found():
                return True
            if text(git(copy, "rev-parse", "--is-shallow-repository", check=False)) != "true":
                return False
            git(copy, "fetch", "--quiet", "--unshallow", remote, f"+refs/heads/*:{tracked('*')}",
                check=False, timeout=120)
            return found()

        reason: list[str | None] = [None]  # why git could not reach the remote or send to it, the last time it could not
        # Whether the remote would not take what is here on its main branch, as it stands.
        refused = False
        # In a clone with no note yet, what the place holds is looked at before anything is sent.
        noted = looked_at(copy) is not None
        main = known_main() if args.action == "push" and noted else None
        if main and apart(main):
            if send(main):
                print(json.dumps({**result, **({"other_branch": main} if main != branch else {}), "pushed": True},
                                 indent=2))
                return 0
            refused = True

        main = None
        for attempt in range(2):
            fetched = git(copy, "fetch", "--quiet", "--prune", remote, f"+refs/heads/*:{tracked('*')}",
                          check=False, timeout=60, told=PLAINLY)
            if fetched.returncode != 0:
                result["reached"] = False
                reason[:] = [why_not(fetched)]
                break
            if not noted:
                if not holds_it():
                    print(json.dumps({"look_again": True, **edited}, indent=2))
                    return 0
                note_looked_at(copy, leads)
                noted = True
            main = find_main()
            if main != branch:
                result["other_branch"] = main
            before = result.get("pulled", 0)
            if not ((not branch or take_in(tracked(branch))) and take_in(tracked(main)) and take_in_others(main)):
                main = None
                break
            if not apart(main):
                refused = False
                break
            if refused and main != branch and result.get("pulled", 0) == before:
                break  # refused as it stands, and nothing has come in since: this place may not send there
            if send(main):
                result["pushed"], refused = True, False
                break
            result["pushed"], refused = False, True
        if main and result.get("reached") is not False:
            give_identity(copy, name_for_git(copy))  # what other places saved is here now, a new name of theirs too
        if refused and main and result.get("reached") is not False:
            # Some places may send only to a branch of their own. What is here
            # is safe on this place's branch, and waits there for the main one.
            # So does what another place sent to a branch of its own, when
            # that is all the main branch lacks: nothing of this place's waits.
            sent = True
            if not waiting():
                result.pop("pushed", None)
            elif branch and main != branch:
                sent = result["pushed"] = send(branch)
            else:
                sent = result["pushed"] = False  # no branch of its own to send it to
            if sent:
                result["waiting_for_main"] = apart(main)
        elif main and result.get("reached") is not False and not refused and not apart(main):
            tidy(main)
        elif main is None and branch and result.get("uncommitted") is not None \
                and result.get("reached") is not False and waiting():
            # Files not committed here stood in the way of bringing the places
            # together. What is committed goes to this place's own branch
            # meanwhile, where the remote takes it as it stands, so that it is
            # safe where the instance is kept whatever becomes of this place.
            send(branch)
        if args.action == "pull" and main and result.get("reached") is not False and "pushed" not in result \
                and cannot_send(branch or main):
            result["can_send"] = False
        if reason[0] and False in (result.get("reached"), result.get("pushed"), result.get("can_send")):
            result["why"] = reason[0]
        if waiting():
            result["waiting_to_push"] = waiting()
        if args.action == "pull" and typed_elsewhere(copy):
            edited = {"settings_edited": True}
    except AnotherThere:
        result["another_there"] = True
    except GitFailed as error:
        print(error, file=sys.stderr)
        return 2

    try:
        print(json.dumps({**result, **edited}, indent=2, ensure_ascii=False))
    except UnicodeEncodeError:
        print(json.dumps({**result, **edited}, indent=2))  # a file name that is not UTF-8
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as error:  # noqa: BLE001
        # Not git's doing, and a traceback is never what an assistant is left
        # to read: one plain line, and what was being brought together has
        # been put back as it was.
        print(f"{type(error).__name__}: {error}", file=sys.stderr)
        sys.exit(2)
