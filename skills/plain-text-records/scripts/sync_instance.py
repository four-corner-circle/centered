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
only skips the fetch when nothing of the person's own waits and the remote
takes the push at once.

What the person said of their own things beside the instance goes with it:

    push --told             they have said whether one of them should stay,
                            and the rest is saved along from now on
    push --stays "Journal"  that stays only here
    push --goes "Keys.md"   that goes along, though its name held it back
    push --put-back         what is gone from this folder is put back
    push --let-go           it may go from their other places too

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

An instance is one hidden folder, .centered, at the top of a repository of
the person's own, which may hold other files of theirs beside it. Git keeps
a repository as one thing, so all of it is fetched, brought together and
sent. Every file here is named from the top of the instance, and one of the
person's own, outside the instance, by a path that begins with "../". What
they change out there, with any app, is saved along at every run, as it is
and in a commit of its own, once the instance is kept somewhere and they
have said which of it should stay. What other places sent is fetched before
that, and what they said there is to stay out counts here too: where nothing
can be fetched, nothing of theirs is saved but the list of what stays. At
most 25 MB go at a time, the smallest files first, so that a run an app ends
on the way has lost nothing, and the next one goes on.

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

  - If only the remote has moved, this instance moves up to it. Where git
    is ended as it writes what came, or has no room for it, what it had
    written is taken back, here or by the next run that finds it so.
  - If both have moved, they are merged in one commit, which ends with the
    Skill line and the names line like every other commit in the instance.
    That is done in a folder inside git's own, and this place moves up to
    the commit once it is whole: a run that is ended on the way leaves
    nothing half done here.
  - What became of a file of the instance goes by what each place's history
    says it did, one commit at a time, and never by how alike two files are:
      * one that a place renamed has its new name in the other as well, so
        that what was written in it there goes into it. Where the other has
        a file of its own by that name, it keeps the old one there;
      * one that each place gave a name of its own is kept under both;
      * one that a place put in a folder the other renamed is kept in the
        folder's new place;
      * one that a place removed stays removed, though the other changed or
        renamed it.
  - What is the person's own, outside the instance, goes by its path alone,
    and nobody asks where a page was before. Only one of the two changed it,
    made it or threw it away: so it is. One threw it away and the other wrote
    in it: it stays. So one that was moved in one place and written in at the
    other is there in both. Where a folder has the name of a page by now, the
    page is beside it, with a ~ before its ending. One whose name a place
    cannot hold, such as "What now?.md" on Windows, was never there, so that
    place has not thrown it away.
  - If both changed the same lines of a file:
      * a .jsonl log keeps every line from both, as often as it was written,
        without what either took out. Where one took a line out and the other
        has something else in its place, that may be the same line, changed:
        it is kept, and the line that is gone is printed;
      * a note of the person's own outside the instance, in .md or .txt,
        holds what either wrote, without what either took out. A line that
        both changed is there twice, one below the other. Where it was made
        in both, as from one template, the headings they share are there
        once. At its very top, where an app keeps its values, each value is
        one thing: a list that both changed holds what either added, and of
        any other value that both changed one stands;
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

Nothing is merged while files of the instance are changed and not committed,
or taken out of it by hand, nor where one of the person's own is in the way
of what comes; they are listed and left alone, and what is
committed here goes to this place's own branch meanwhile, where the remote
takes it as it stands. A note of theirs that is gone from here comes back
where another place has written in it.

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
                     that stopped the two from being brought together, or
                     when they could not be saved just now: one that begins
                     with "../" is the person's own, outside the instance. It
                     may also stay here while another place sent something of
                     the same name, and is in the way of that
    tell_first       what of the person's own is at the top here and waits,
                     since they have not said yet whether it may go along
    diary            beside that: what of it is a journal by its name, each by
                     its path. They are asked whether it stays
    gone             how many of the person's own files are gone from here, or
                     hold nothing any more, when that is more than ten and more
                     than a fifth of them, or any at all where this computer
                     cannot hold the name of one: git may have given up there
                     before it wrote the rest. What is gone waits, and is
                     counted again at each run, until they have answered
    only_here        files of the person's own that stay in this place alone,
                     each named once: one of 50 MB or more, one that holds
                     passwords or keys by its name, one whose name has all the
                     words of something they left out, a link, a folder that
                     is a repository of its own, and the like (see beside)
    still_to_go      how many of the person's own files wait for the next run
    stays            what --stays named, by its path, a folder with / at its
                     end: it stays only here from now on
    sent_before      those of them of which something was saved before, and is
                     where the instance is kept, or goes there with the rest
    goes_along       what --goes named, where nothing else keeps it here
    not_there        what either named, and nothing here is called: nothing of
                     theirs was saved, or it would have gone with the rest. To
                     stay, it has its line all the same, for another computer
    put_back         how many --put-back has put back
    not_put_back     what it could not put back, as where something else is in
                     its place, and what had stayed only here and is gone too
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
                     place of, beside that folder: of the person's own, only
                     that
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
     back as it was. Or another run is bringing something in just now, or was
     ended as it did: then one that runs ten minutes later goes on by itself
"""

from __future__ import annotations

import argparse
import collections
import contextlib
import datetime
import difflib
import itertools
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
import unicodedata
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
            env={**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_MERGE_AUTOEDIT": "no",
                 "GIT_HTTP_LOW_SPEED_LIMIT": "1000", "GIT_HTTP_LOW_SPEED_TIME": "60", **(told or {})},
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


def message(copy: Path, what: str) -> str:
    """What a commit of this script's says: what it did, the Skill line, and the names line."""
    skill_md = Path(__file__).resolve().parents[1] / "SKILL.md"
    found = re.search(r'version: "([^"]+)"', skill_md.read_text(encoding="utf-8")) if skill_md.is_file() else None
    return f"{what}\n\nSkill: plain-text-records {found.group(1) if found else 'unknown'}\n\n{names_line(copy)}"


def tree(top: Path, commit: str, *folder: str) -> dict[str, Version]:
    """Every file a commit has, or has in one folder, by its name from the top of the repository."""
    held = {}
    for entry in entries(git(top, "ls-tree", "-r", "-z", "--full-tree", commit, *folder)):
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


# What an app keeps at the very top of a note, between two lines of dashes: its values, each under a name.
AT_THE_TOP = re.compile(rb"\A(---[ \t]*\r?\n)(.*?^)(---[ \t]*(?:\r?\n|\Z))", re.M | re.S)
NAMED = re.compile(rb"([^\s#-][^\n]*?):(?=[ \t\r\n])")
MET = re.compile(rb"^<{67}.*\n((?:.*\n)*?)\|{67}.*\n((?:.*\n)*?)={67}\r?\n((?:.*\n)*?)>{67}.*\n", re.M)  # lines both changed
# A drawing that an app keeps in a page of this kind: with lines of two versions in it, it could not be opened any more.
DRAWN = re.compile(rb"\A---\r?\n(?:.*\n)*?(?:excalidraw-plugin|tldraw-file):")


def values_of(head: bytes) -> dict[bytes, list[bytes]] | None:
    """The values at the very top of a note, each by its name, with the lines under it that belong to it. None where
    something else is there, such as talk between two lines."""
    name, found = b"", {}
    for line in head.splitlines(keepends=True):
        begins = NAMED.match(line)
        if begins and begins[1] in found or not begins and line[:1] not in (b" \t-#]}\r\n" if name else b"#\r\n"):
            return None
        name = begins[1] if begins else name
        found.setdefault(name, []).append(line)
    return found if name else None


def things_in(value: list[bytes]) -> list[bytes] | None:
    """What is in a value that is a plain list, below its name, a line for each, or beside it in brackets. None where it is
    anything else."""
    beside, below = value[0].partition(b":")[2].strip(), [line.rstrip() for line in value[1:] if line.strip()]
    if re.fullmatch(rb"\[[^][{}\"']*\]", beside) and not below:
        return [b"- " + each.strip() for each in beside[1:-1].split(b",") if each.strip()]
    plain = not beside and all(re.match(rb"[ \t]*- ", line) for line in below)
    return [line.strip() for line in below] if plain and len({line.index(b"-") for line in below}) < 2 else None


def values_in_one(*three: dict[bytes, list[bytes]]) -> bytes:
    """The values at the very top of a note that two places wrote in, as the version that stands has them, what both began
    with and the other: each of them one thing. One that only one of the two changed is as that one has it, and one that
    was changed in one and thrown away in the other stays. A list that both changed holds what either added, without what
    either took out. Of anything else that both changed, the version that stands has its way."""
    held = []
    for name in dict.fromkeys([*three[0], *three[2]]):
        mine, before, more = (values.get(name, []) for values in three)
        as_it_is = [[line.rstrip() for line in value] for value in (mine, before, more)]
        here, had, there = (things_in(value) if name and value else None for value in (mine, before, more))
        if as_it_is[2] == as_it_is[1]:
            held += mine
        elif as_it_is[0] == as_it_is[1] or not mine:
            held += more
        elif None in (here, there):
            held += mine
        else:
            held += [name + b":\n", *(b"  %s\n" % each for each in dict.fromkeys([*here, *there])
                                      if each in here and each in there or each not in (had or []))]
    return b"".join(held)


def joined_by_git(top: Path, *three: bytes) -> tuple[bytes, int]:
    """What git makes of a text in three versions, the one that stands, what both began with and the other, and how often
    the two met: there it has both, and what was there before, between lines of marks."""
    with tempfile.TemporaryDirectory(dir=git_folder(top)) as folder:
        for name, held in zip("abc", three):
            (Path(folder) / name).write_bytes(held)
        done = git(Path(folder), "merge-file", "-p", "--diff3", "--marker-size=67", *"abc", check=False)
    if done.returncode > 127:
        raise GitFailed(f"git merge-file: {done.stderr.decode(errors='replace').strip()}")
    return done.stdout, done.returncode


def in_one(top: Path, *three: bytes) -> bytes:
    """A note of the person's own that two places wrote in, given as the version that stands, what both began with and
    the other. What either wrote is in it, as often as they wrote it, but for lines that were each changed into the same
    one; and what either took out is not. Where both wrote in one place, one stands below the other, and a line that both
    begin with there, such as the day, is there once. Its values at the very top go each by its name: see values_in_one."""
    def lines(met: re.Match) -> bytes:
        one, was, two = (part.splitlines(keepends=True) for part in met.groups())

        def did(now: list[bytes]) -> tuple[dict[int, bytes], dict[int, list[bytes]]]:
            """Which of the lines that both began with a version still has, and what it wrote before each of them."""
            has, wrote = {}, collections.defaultdict(list)
            told = difflib.SequenceMatcher(None, *([line.strip() for line in part] for part in (was, now)), autojunk=False)
            for how, a, b, c, d in told.get_opcodes():
                if how == "equal":
                    has.update(zip(range(a, b), now[c:d]))
                else:  # an app may write one thing anew in each of its lines, such as the hour: once is enough, or they double
                    wrote[a] += dict.fromkeys(now[c:d]) if b - a == d - c else now[c:d]
            return has, wrote

        (first, mine), (second, more), held = did(one), did(two), []
        for at in range(len(was) + 1):
            same = b"".join(line for line, other in itertools.takewhile(
                lambda pair: pair[0].strip() == pair[1].strip(), zip(mine[at], more[at])))
            once = re.search(rb"\w", same) and b"```" not in same  # an empty line, or where code begins, is there for each
            held += [*mine[at], *more[at][len(same.splitlines()) if once else 0:]]
            if at in first and at in second:
                held.append(first[at] if first[at] != was[at] else second[at])
        return b"".join(held)

    tops = [AT_THE_TOP.match(held) for held in three]
    heads = [values_of(found[2]) if found else {} for found in tops]
    if None in heads or not any(heads):
        return MET.sub(lines, joined_by_git(top, *three)[0])
    values = values_in_one(*heads)
    body = MET.sub(lines, joined_by_git(top, *(held[found.end():] if found else held for held, found in zip(three, tops)))[0])
    if not values:
        return body
    begins, _, ends = (tops[0] or tops[2]).groups()
    return begins + values + (ends if ends.endswith(b"\n") or not body else ends + b"\n") + body


def began_with(one: bytes, two: bytes) -> bytes:
    """The headings that two versions of a note have in common, in their order: all that we know both began with, where it was
    made in two places, as the page for a day is from an app's template."""
    a, b = ([line for line in held.splitlines(keepends=True) if line[:1] == b"#"] for held in (one, two))
    alike = difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks()
    return b"".join(line for at, _, many in alike for line in a[at:at + many])


def theirs_in_one(top: Path, name: str, stands: bytes, began: bytes | None, other: bytes) -> bytes | None:
    """A file of the person's own that two places wrote in, where it can hold what both wrote. A note always does, and any
    other text where they changed different lines of it. None where it cannot."""
    if not all(map(is_text, (stands, began or b"", other))):
        return None
    if name.endswith("/.gitignore") or name.lower().endswith((".md", ".txt")) and not DRAWN.search(stands):
        return in_one(top, stands, began_with(stands, other) if began is None else began, other)
    held, met = joined_by_git(top, stands, began or b"", other)
    return None if met else held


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
    if ours.get("saved_along"):  # what they heard in either place they have heard
        theirs.setdefault("saved_along", ours["saved_along"])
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


def settle(copy: Path, top: Path, today: str, keep_here: bool = False, met: bool = True,
           beside: dict[str, dict[int, Version]] | None = None) -> dict:
    """Settle every file both places changed, in the folder the two are
    merged in, whose top is given, and each of theirs that by_path_alone
    left to it (beside). Leaves that merge ready to commit.
    met says that the two began together: a page that a host began a
    repository with is no note of the person's, to be joined with theirs.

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
    unmerged.update(beside or {})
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
        elif path == ".gitignore" and plain and not (ours.strip() and theirs.strip()):  # the list of what stays, emptied in one
            put(top, {path: there if theirs.strip() else here})
        elif plain and name.startswith("../") and (met or path not in NEW_REPOSITORY) and (
                whole := theirs_in_one(top, name, theirs, inside(top, base), ours)) is not None:
            put(top, {path: wrote(whole, there[0])})
        elif name.startswith("../") and "/." in os.path.dirname(name)[2:]:  # an app's own: one of the two will do
            put(top, {path: there})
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
    """The instance's files, as a beginning has them and the two places that
    went on from it, each under one name in all three, so that they can be
    joined by name alone. What each place did with a name is what its history
    says it did: see followed. Returns nothing where every file has one name
    already, and what was settled on the way. What is beside the instance is
    never followed: see by_path_alone.

      * One place removed a file: it stays removed, whatever the other
        called it or wrote in it.
      * One renamed it: it has the new name in the other too, so that what
        was written there goes into it. Where the other has a file of its
        own by that name, the two are kept beside each other, that one under
        the name it had.
      * Each gave it a name of its own: it is kept under both.
      * One renamed a folder, and the other put a file in it: that file goes
        where the folder is now."""
    began, *sides = trees = [tree(top, commit, HIDDEN) for commit in (base, one, two)]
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


# No line of theirs can be lost where two places meet: a page goes only where one of them threw it away and the other has
# written nothing in it since, and where both wrote in one, what both wrote is kept.
def by_path_alone(began: dict[str, Version], here: dict[str, Version],
                  there: dict[str, Version]) -> tuple[dict[str, Version], dict[str, dict[int, Version]], list[str]]:
    """What becomes of each page of theirs, beside the instance: as both places began with it, as it is here and as it is
    there. It goes by its path alone, and nobody asks where it was before. One that was renamed or moved is gone from one
    path and new at the other, and where the other place wrote in it meanwhile, it is there at both.

    Returns the pages that are settled by that, those that both wrote in, for settle to join, and the new names of those
    that had to make room: where a folder has the name of a page by now, the page is beside it, with a ~ before its
    ending. Two names that the disk of a Mac or of Windows takes for one are one path: see spelled. The one that was given
    since counts, or else the one there."""
    read = [{spelled(name): name for name in files} for files in (began, here, there)]
    folders = folders_of([*here, *there])
    for name in read[1].keys() & read[2].keys():
        now = read[1][name] if read[2][name] == read[0].get(name) else read[2][name]
        for files, names in zip((began, here, there), read):
            if names.get(name, now) != now and now not in files and now not in folders:
                files[now] = files.pop(names[name])
    left, both, given = {}, {}, []
    for name in sorted({*here, *there}):
        was, one, two = (files.get(name) for files in (began, here, there))
        if one is None or two is None:
            if (one or two) != was:  # made in one of the two, or written in there and thrown away in the other
                left[name] = one or two
        elif was in (one, two) or one == two:  # only one of the two changed it, or both alike
            left[name] = two if one == was else one
        else:
            both[name] = {1: was, 2: one, 3: two}
    folders = folders_of([*left, *both])
    for name in sorted(left.keys() & folders):
        to = name
        while to in folders or to in left or to in both:
            to = "~".join(os.path.splitext(to))
        left[to] = left.pop(name)
        given.append(to)
    return left, both, given


def take_away(copy: Path, folder: Path) -> None:
    """Take away a folder that two places were brought together in, and what git noted of it."""
    git(copy, "worktree", "remove", "--force", "--force", str(folder), check=False)
    for left in (folder, git_folder(copy) / "worktrees" / folder.name):
        shutil.rmtree(left, ignore_errors=True)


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
    by_their_history. They are no part of the instance's history. Many a git
    does it all the same, so what is beside the instance is not given to it
    at all where any of it was changed: see by_path_alone.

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

    top = Path(tempfile.mkdtemp(prefix=TOGETHER, dir=git_folder(copy)))

    def merged(one: str, two: str, *beside: dict[str, Version]) -> tuple[str, dict]:
        """What comes of two commits, all of it settled: the files, as git
        keeps those of a commit, and what was settled for them. What is
        beside the instance is in none of the two where it is given too."""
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
        left, both, given = by_path_alone(*beside) if beside else ({}, {}, [])
        put(top, left)
        settled = settle(copy, top, today, keep_here, not more, both)
        settled["kept_renamed"] += [shown(copy, name) for name in given]
        return text(git(top, "write-tree")), settled

    def made(which: str, files: str | dict[str, Version], *after: str) -> str:
        """A commit of these files, for git to merge and for nothing else."""
        if not isinstance(files, str):
            git(top, "read-tree", "--empty")
            put(top, files)
            files = text(git(top, "write-tree"))
        return text(git(top, "commit-tree", *(word for each in after for word in ("-p", each)),
                        "-m", f"Made for merging: {which}", files))

    def brought(one: str, two: str, deep: int = 0) -> tuple[str, dict]:
        """The same, of two commits that went on from one beginning. Where they have more than one, as once two places have
        brought in each other's work before, those are brought together first, three deep at most."""
        bases = text(git(top, "merge-base", "--all", one, two, check=False)).split()
        base, *others = bases or [""]
        for other in others if deep < 3 else []:
            had, held = tree(top, base) | tree(top, other), tree(top, brought(base, other, deep + 1)[0])
            # What is set aside for that is part of no beginning: it would seem to be thrown away by whoever lacks it.
            base = made("the beginning", {name: version for name, version in held.items()
                                          if name in had or not name.startswith(f"{HIDDEN}/set-aside/")}, base, other)
        if not base:
            return merged(one, two)
        whole = [tree(top, commit) for commit in (base, one, two)]
        theirs = [{name: held for name, held in each.items() if not name.startswith(f"{HIDDEN}/")} for each in whole]
        files, renamed = by_their_history(copy, top, base, bases, one, two)
        if not files and theirs[1] == theirs[0] == theirs[2]:
            return merged(one, two)
        files = files or [{name: each[name] for name in each.keys() - beside.keys()} for each, beside in zip(whole, theirs)]
        first = made("the beginning", files[0])
        here, there = made("here", files[1], first), "refs/worktree/there"
        git(top, "update-ref", there, made("there", files[2], first))
        held, settled = merged(here, there, *theirs)
        return held, {key: [*renamed.get(key, []), *paths] for key, paths in settled.items()}

    try:
        git(copy, "worktree", "add", "--quiet", "--no-checkout", "--detach", str(top), start)
        files, settled = brought(start, upstream)
        joined = message(copy, "instance: bring together changes made in two places")
        signed = text(git(copy, "config", "--type=bool", "--get", "commit.gpgSign", check=False)) == "true"
        goal = text(git(top, "commit-tree", *(["-S"] if signed else []), "-p", start, "-p", upstream, "-m", joined, files))
        return goal, {"merged": True, **{key: paths for key, paths in settled.items() if paths}}
    finally:
        take_away(copy, top)


def of_this_folder(copy: Path, name: str) -> Path:
    """A file of git's for this one working folder. A clone may have more than one, each with an index of its own."""
    return copy / text(git(copy, "rev-parse", "--git-path", name))


@contextlib.contextmanager
def writing(copy: Path, commit: str, names):
    """As long as git writes these files of a commit here, a note in its own folder says so. A run that is ended on the way
    leaves it, for a later one: see take_back. So only one run at a time does this."""
    note = of_this_folder(copy, WRITING)
    try:
        with open(note, "x", encoding="utf-8") as page:
            json.dump([commit, *names], page)
    except FileExistsError as error:
        raise GitFailed("another run is writing what came just now, or was ended as it did. In ten minutes this goes on by "
                        "itself") from error
    yield
    note.unlink(missing_ok=True)


def begun(top: Path, name: str, version: Version | None) -> bool:
    """Whether a page here holds what git was to write there, or no more than the beginning of that, as where a run was ended
    in the middle of it, or the disk was full. The ends of its lines are as git writes them here."""
    page = top / name
    try:
        return version is not None and not os.path.islink(page) and git(
            top, "cat-file", "--filters", f"--path={name}", version[1], check=False).stdout.startswith(page.read_bytes())
    except OSError:  # it is not there, or is no page, or cannot be read
        return False


def take_back(copy: Path) -> None:
    """Take back what git has written, where it gave up on the way, or the run was ended in it. The note that is kept
    meanwhile says what that was. A page that holds it, or the beginning of it, is as it was saved here again, and so is one
    that is gone. One that holds anything else was written in since, and is left as it is."""
    top, note = copy.parent, of_this_folder(copy, WRITING)
    commit, *names = read_json(note.read_bytes(), [""])
    if git(top, "cat-file", "-e", f"{commit}^{{tree}}", check=False).returncode == 0:
        was, now = tree(top, "HEAD"), tree(top, commit)
        for name in names:
            if begun(top, name, now.get(name)):
                (top / name).unlink()
                with contextlib.suppress(OSError):  # a folder that came with it may be where a page was
                    os.removedirs((top / name).parent)
        put(top, {name: was.get(name) for name in names})
        git(top, "checkout-index", "-q", "-z", "--stdin", check=False, given=as_lines(name for name in names if name in was))
    note.unlink()


def move_up(copy: Path, goal: str) -> list[str]:
    """Bring this place up to a commit that comes after the one it is at.
    Returns what is in the way, with nothing changed, where something here
    that is not committed is: a file or a folder git would write over, or a
    file taken out of the instance, which would come back with nothing said."""
    top = copy.parent
    was, now = tree(top, "HEAD"), tree(top, goal)
    differ = entries(git(top, "diff-tree", "-r", "--no-renames", "--name-only", "-z", "HEAD", goal, "--"))
    comes = [name for name in differ if name in now]
    held, gone = ({*map(spelled, entries(git(top, "ls-files", "-z", *more)))} for more in ((), ("--deleted",)))
    # Git writes without a word over a file that a rule leaves out of it. One of theirs is in the way like any other.
    # What they left out stays just as it is here, whatever comes for it, and is in nobody's way. So it does where it was
    # taken off there. Only one that is as it was saved, and is there still, is as it is there.
    as_saved = {*entries(git(top, "ls-files", "-z"))} - {*entries(git(top, "diff", "--name-only", "--no-renames", "-z"))}
    here = [name for name in differ if not name.startswith(f"{HIDDEN}/") and os.path.lexists(top / name)
            and not any((top / way).is_symlink() for way in ways_to(name)[:-1])]  # git answers for none where one is behind a link
    left_out = {name[2:] for name in entries(git(top, "check-ignore", "--no-index", "-z", "--stdin", check=False,
                                                 given=as_lines(f"./{name}" for name in here)))} - (as_saved & now.keys())
    in_the_way = [name for name in comes if spelled(name) in gone and name.startswith(f"{HIDDEN}/") or name not in left_out
                  and spelled(name) not in held and not AN_APPS.search(name) and os.path.lexists(top / name)
                  # A folder that holds nothing but what git holds makes room by itself.
                  and not (os.path.isdir(top / name) and not os.path.islink(top / name)
                           and not entries(git(top, "--literal-pathspecs", "ls-files", "--others", "-z", "--", name)))]
    # So is a page, or a link, that stays here and has the name of a folder that comes: git would throw it away for that.
    in_the_way += [way for way in sorted({way for name in comes for way in ways_to(name)[:-1]})
                   if (way in left_out or spelled(way) not in held)
                   and (os.path.islink(top / way) or os.path.isfile(top / way))]
    if in_the_way:
        return in_the_way
    if left_out:  # what comes for it is in git alone: where git's index has it already, git leaves the file as it is
        put(top, {name: now.get(name) for name in left_out})
    with writing(copy, goal, [name for name in differ if name not in left_out]):
        # A setting of the person's own may have git put unsaved changes away and
        # bring them back around a merge, which can leave its markers in a file.
        moved = git(copy, "-c", "merge.autoStash=false", "merge", "--quiet", "--ff-only", goal, check=False, told=PLAINLY)
        said = moved.stderr.decode(errors="replace").strip()
        if moved.returncode and "index.lock" not in said and not IN_THE_WAY.search(said):
            take_back(copy)  # git stopped part-way. Where another program has the lock, what is there is its work
    if moved.returncode == 0:
        for name in left_out & now.keys():  # but a note holds it too, or it would be gone once that one goes along again
            page = top / name
            if name.lower().endswith((".md", ".txt")) and page.is_file() and not page.is_symlink() and (whole := theirs_in_one(
                    top, name, inside(top, now[name]), inside(top, was.get(name)), page.read_bytes())) is not None:
                write_whole(page, whole)
        return []
    if IN_THE_WAY.search(said):
        return re.findall(r"(?m)^\t(.+)$", said) or comes
    raise GitFailed(f"git merge: {said}")


def left_under_way(copy: Path) -> None:
    """Put back a merge that is under way here with nothing in it: nothing
    staged, nothing to settle. That is what a run leaves when git could
    start a merge and could not go on, and the next ordinary commit would
    conclude it with this place's files alone. A merge that holds changes
    is someone's work, and is left: its files are listed as not committed.
    And take away what a run left that was ended on the way, each lock and
    each folder that two places were brought together in: as long as one is
    there, git may save nothing, or fetch nothing. Where it was ended as it
    wrote what came, that is taken back first: half of a page is nothing that
    somebody wrote."""
    common = git_folder(copy)
    for left in (of_this_folder(copy, "index.lock"), of_this_folder(copy, WRITING), *common.glob("*.lock"),
                 *(common / "refs").rglob("*.lock"), *common.glob(f"{TOGETHER}*")):
        if not left.exists() or time.time() - left.stat().st_mtime < 600:  # nothing that is at work now takes so long
            continue
        if left.is_dir():
            take_away(copy, left)
        elif left.name == WRITING:
            take_back(copy)
        else:
            left.unlink()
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


# What an app or a computer keeps for itself: by a name that begins with a dot, or with ~$ while a document is open, or by one
# of a few that nobody gives to a thing of their own. Two small pages of git's are no such thing.
AN_APPS = re.compile(r"(?i)(?:^|/)(?:\.(?!\.|git(?:ignore|attributes)$)|~\$|(?:\$recycle\.bin|system volume information|__pycache__)"
                     r"(?:/|$)|(?:(?:eh)?thumbs\.db|desktop\.ini|[^/]*\.pyc)$)")
# What holds passwords or keys, by the name of a page or a folder, or by its kind. Nobody looks into one to find out.
A_KEY = re.compile(r"pass[ _-]?(?:words?|codes?|phrases?)|passw[oö]rt|kennw[oö]rt|zugangsdaten|wachtwoord|l[oö]senord|passord|"
                   r"adgangskode|mots? de passe|contrase[nñ]a|\bsenhas?\b|palavras?[ _-]passe|\bhas[lł][ao]\b|"
                   r"\bhes(?:l[oaá]|i?el)\b|salasana|jelsz(?:[oó]|av)|\b[sşš]i\u0307?fr[ae]|\bparol(?:a\w*|ă|e|ele)\b|lozink|"
                   r"zapork|парол|лозинк|\bшифр[аеу]\b|κωδικ|συνθηματικ|비밀 ?번호|암호(?!화)|패스워드|密码|密碼|パスワード|credentials|"
                   r"\blogins?\b|(?:api|ssh|private|secret)[ _-]?keys?\b|(?:seed|recovery|backup)[ _-]?(?:phrase|codes?|keys?\b)|"
                   r"(?:bitwarden|dashlane|keepass|lastpass|nordpass).*export|"
                   r"^id_(?:rsa|dsa|ecdsa|ed25519)|\.(?:pem|p8|p12|pfx|ppk|jks|keystore|kdbx?|keychain(?:-db)?|1pux)\b")
# And what is a journal by its name. Before anything of theirs goes, they are asked whether that stays.
A_DIARY = re.compile(r"\bdiar(?:y|ies|i|ios?)\b|\bdiários?\b|\bjournal(?:s|ing)?\b(?! of\b)|tageb(?:u|ü|ue)ch|"
                     r"dagb(?:oek|[oø][kg]|öck)|pami[eę]tnik|dziennik|\bden+[ií]k|\bnapl[oó]|p[aä]iv[aä]kirj|\bg[uü]nl[uü]k|"
                     r"\bjurnal|dnevnik|дневник|щоденник|ημερολ[οό]γι|日[记記]|일기")
TOO_BIG = 50_000_000  # GitHub warns from here on, and takes none of 100 MiB. And on a slow line one holds up all the rest
AT_ONCE = 25_000_000  # the most of their things that one run saves: a run that an app ends on the way loses little
OFTEN = 5_000_000  # from here on, what an app keeps changing goes along once a day, or its home would soon be too big to open
NOT_ON_WINDOWS = re.compile(r"""(?i)[<>:"|?*\\\x00-\x1f]|[ .]$|^(?:con|prn|aux|nul|com\d|lpt\d)(?:\.|$)""")  # in a name, or as one
PAGES = {*NEW_REPOSITORY, "AGENTS.md"}  # at the top of a repository, and no notes of theirs
BESIDE = ("-z", "--", ".", f":(exclude,literal){HIDDEN}")  # for git, from the top: what is theirs, beside the instance
ONLY_HERE = "centered-only-here.json"  # in git's own folder: what of theirs was named as staying only here
ASKED = "centered-gone"  # and, from the question on what is gone until they have answered it, that it is open
WRITING = "centered-writing.json"  # and, as long as git writes files of a commit here: that commit, and their names
SAVED = "beside: what they changed in their own things"  # the first line of the commits that hold them
# Git may be told to change how lines end, as it is on Windows.
AS_IT_IS = b"# Every file here stays just as it is, the ends of its lines too.\n* -text\n/.centered/** !text\n"


def spelled(name: str) -> str:
    """A name as the disk of a Mac or of Windows reads it: capitals and small letters are one, and so are two ways to write é."""
    return unicodedata.normalize("NFC", name).lower()


def words_of(name: str) -> set[str]:
    """The words of a name: its numbers, its ending and its capitals aside, and the mark of a copy that an editor keeps
    beside a page. One with no word in it counts as it stands, and so does one such as "01-05 (here)"."""
    called = re.sub(r"(?:\.(?:~\d+|bak|old|orig|save|sw[a-p]))?~?$|^#(?=.*#$)|#$", "", spelled(os.path.basename(name)))
    if re.match(r"[\W\d_]*\(", called):
        return {called}
    return {*re.findall(r"[^\W\d_]+", re.sub(r"(?<=.)(?:\.\w+)+$", "", called))} or {called}


def is_called(name: str, what: re.Pattern) -> bool:
    """Whether a page or a folder is called so, by its name alone. A word in it ends at a number, and at a _, too."""
    called = spelled(os.path.basename(name))
    return bool(what.search(called) or what.search(re.sub(r"[\d_]+", " ", called)))


def ways_to(name: str) -> list[str]:
    """Each folder a file is in, from the top, and the file itself."""
    return [name[:at] for at, letter in enumerate(f"{name}/") if letter == "/"]


def as_lines(names) -> bytes:
    """Names as git takes them, each as it is."""
    return b"".join(os.fsencode(name) + b"\0" for name in names)


def heard(copy: Path, *there: str) -> bool:
    """Whether the person has heard that what is theirs is saved along. The day is in their list of skills, here or in what
    comes from there, so that it holds on each of their computers."""
    lists = [(copy / "manifest.json").read_bytes(),
             *(git(copy, "show", f"{ref}:./manifest.json", check=False).stdout for ref in there)]
    return any(manifest.get("saved_along") for manifest in (read_json(each, {}) for each in lists))


def now_heard(copy: Path) -> None:
    """Note that day, by itself. Only where something of theirs is there: with nothing there, nobody told them."""
    if not heard(copy) and ({*beside(copy)[0]} - PAGES or True in named_in(copy.parent).values()):
        manifest = read_json((copy / "manifest.json").read_bytes(), {})
        manifest["saved_along"] = their_today(copy).isoformat()
        write_whole(copy / "manifest.json", (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").encode())
        git(copy, "commit", "--quiet", "--no-verify", "-m", message(copy, "instance: what is theirs is saved along"), "--",
            "manifest.json")


def write_whole(page: Path, held: bytes) -> None:
    """Write a page so that a run that is ended on the way leaves it whole, as it was or as it is to be."""
    new = page.with_name(f".{page.name}.new")
    new.write_bytes(held)
    if page.exists():
        shutil.copymode(page, new)
    os.replace(new, page)


def list_at(top: Path, commit: str) -> bytes:
    """What the list of what stays holds at a commit, the .gitignore at the top. Where it was thrown away or emptied, as on the
    website it is kept at, what it held before that, on whichever line of the history, or all that is on it would go. Only if
    this program ever wrote in it: one that they took out themselves before that stays away."""
    def held(at: str) -> bytes:
        return git(top, "show", f"{at}:.gitignore", check=False).stdout

    log = ("log", "--full-history", "--format=%H", commit, "--", ".gitignore")
    if (now := held(commit)).strip() or not text(git(top, *log[:2], "-1", "--grep=^beside: ", *log[2:], check=False)):
        return now
    touched = text(git(top, *log, check=False)).split()
    return next((was for each in touched for at in (each, f"{each}^") if (was := held(at)).strip()), b"")


def what_stays(top: Path) -> Path:
    """The page with that list. Where it is not here, or is empty, as a run that was ended may leave it, it is put back."""
    page = top / ".gitignore"
    if (not os.path.lexists(page) or page.is_file() and not page.is_symlink() and not page.read_bytes().strip()) \
            and (held := list_at(top, "HEAD")):
        write_whole(page, held)
    return page


def says(rules: bytes) -> dict[bytes, bool]:
    """Each line of a .gitignore, with whether it leaves something out. One that begins with ! does not. The last counts."""
    return {line.lstrip(b"!"): line[:1] != b"!" for line in rules.replace(b"\r", b"").split(b"\n") if line.strip()}


def named_in(top: Path) -> dict[str, bool]:
    """What of theirs they named, each by its path, and whether it stays only here: the plain lines of the .gitignore at the
    top, those that begin with / and hold no star."""
    page, plain = top / ".gitignore", re.compile(rb"/((?:[^\\*?\[]|\\.)+?)/?[ \t]*")
    return {re.sub(rb"\\(.)", rb"\1", found[1]).decode("utf-8", "surrogateescape"): stays for line, stays in says(
        page.read_bytes() if page.is_file() else b"").items() if (found := plain.fullmatch(line))}


def noted(copy: Path) -> list[str]:
    """What of theirs was named before as staying only here, and what they left out themselves and was here then."""
    page = git_folder(copy) / ONLY_HERE
    return read_json(page.read_bytes() if page.is_file() else None, [])


def note_here(copy: Path, named: list[str]) -> None:
    """Note both, once what a run named is printed: a run that an app ended before has named nothing."""
    before = noted(copy)
    left = [name for name, stays in named_in(copy.parent).items() if stays and os.path.lexists(copy.parent / name)]
    fresh = [name for name in dict.fromkeys([*(name[len("../"):] for name in named), *left]) if name not in before]
    if fresh:
        (git_folder(copy) / ONLY_HERE).write_text(json.dumps([*before, *fresh]), encoding="utf-8")


def said_of(copy: Path, name: str, stays: bool) -> dict:
    """What they said of something of theirs: that it stays only here, or goes along all the same. That is one line more at
    the end of the .gitignore at the top, as git needs it. What is to stay and is not here may be on another computer of
    theirs, where that line counts as well. Returns what there is to say of it."""
    top, page, said = copy.parent, what_stays(copy.parent), collections.defaultdict(list)
    if page.is_symlink():
        raise GitFailed("the .gitignore at the top is a link, which git does not go by: nothing was changed")
    name = name.replace(os.sep, "/").removeprefix("../").strip("/")
    found = {way for each in entries(git(top, "ls-files", "--cached", "--others", *BESIDE)) for way in ways_to(each)
             if spelled(way).strip() == spelled(name).strip()}
    named = re.match(r"[^.\s]", name)
    if not found and named and (top / name).is_dir():
        found = {name}  # a folder with nothing in it yet
    for way in sorted(found) or [name] * bool(stays and named):
        line = re.sub(rb"[\\*?\[]", rb"\\\g<0>", os.fsencode(way)).replace(b"\n", b"?")
        line = b"/" + re.sub(rb" +$", lambda ends: rb"\ " * len(ends[0]), line)
        held = page.read_bytes() if page.is_file() else b""
        write_whole(page, held + (b"" if held[-1:] in (b"", b"\n") else b"\n") + (b"" if stays else b"!") + line + b"\n")
        left_out = git(top, "check-ignore", "-q", "--no-index", "--", f"./{way}", check=False).returncode
        if left_out != (0 if stays else 1):
            raise GitFailed(f"another rule of theirs in a .gitignore says otherwise of {way}: nothing was saved")
        said["stays" if stays or way in beside(copy)[2] else "goes_along"].append(  # a film or a link stays all the same
            f"../{way}" + "/" * (top / way).is_dir())
    return said if found else {"not_there": [name]}


def save_list(copy: Path) -> None:
    """Save the page that says what is to stay, by itself and at once. So it counts on all their computers before they were
    asked about the rest, and nothing that becomes of it here takes back what they said."""
    top = copy.parent
    git(top, "update-index", "--add", "--", ".gitignore", check=False)
    git(top, "commit", "--quiet", "--no-verify", "-m", message(copy, "beside: what is to stay only where it is"), "--",
        ".gitignore", check=False)


def hear(copy: Path, there: list[str]) -> None:
    """Take up what another place put on that list since the two last met, before anything of theirs is saved here or brought
    in. But not that something goes along of which it was said here meanwhile that it stays."""
    top, page = copy.parent, what_stays(copy.parent)
    for ref in there if not page.is_symlink() else ():
        was, now = (list_at(top, at) for at in (text(git(top, "merge-base", "HEAD", ref, check=False)), ref))
        here = page.read_bytes() if page.is_file() else b""
        before, mine, new = says(was), says(here), b""
        for line, out in says(now).items():
            if before.get(line) != out != mine.get(line) and (
                    out or here.split(b"\n").count(line) <= was.split(b"\n").count(line)):
                new += (b"" if out else b"!") + line + b"\n"
        if new:
            write_whole(page, here + (b"" if here[-1:] in (b"", b"\n") else b"\n") + new)
            save_list(copy)


def unstaged(copy: Path) -> bool:
    """Have git's index hold what is theirs as it was saved, so that what somebody staged is looked at like any other change:
    an editor may have, or whoever once began git here and never finished. So nothing goes that was to stay, or to wait.
    False where another program has git busy."""
    return not any(beside(copy)[:2]) or not git(
        copy.parent, "reset", "--quiet", "HEAD", *BESIDE[1:], check=False).returncode


def put_back(copy: Path) -> dict:
    """Put back what of theirs is gone from here, and what a page held that is empty now, as it was last saved. Nothing else
    is written over."""
    top = copy.parent
    unstaged(copy)
    gone, empty = entries(git(top, "ls-files", "--deleted", *BESIDE)), emptied(copy, beside(copy)[0])
    not_gone = never_here(copy, gone)
    gone = [name for name in gone if name not in not_gone]
    with writing(copy, text(git(top, "rev-parse", "HEAD")), [*gone, *empty]):
        for names in (gone, *([name] for name in gone)):  # all of them, and then one by one, where one held up the rest
            names = [name for name in names if not os.path.lexists(top / name)]
            if names:
                git(top, "checkout-index", "-q", "-z", "--stdin", check=False, given=as_lines(names))
        git(top, "checkout-index", "-q", "-f", "-z", "--stdin", check=False, given=as_lines(empty))
        saved = tree(top, "HEAD")
        for name in {*gone, *empty} & {*entries(git(top, "diff", "--name-only", "--diff-filter=M", "--no-renames", *BESIDE))}:
            if begun(top, name, saved.get(name)):  # the disk had no room for all of it, and half of it is none of it
                (top / name).unlink()
    left = [name for name in [*gone, *empty] if not os.path.lexists(top / name)]
    only = [name for name in noted(copy) if gone and not os.path.lexists(top / name)]  # it had stayed only here, and is nowhere
    return {"put_back": len(gone) + len(empty) - len(left),
            **({"not_put_back": [shown(copy, name) for name in dict.fromkeys([*left, *only])][:20]} if left or only else {})}


def emptied(copy: Path, goes: dict[str, int]) -> list[str]:
    """Which of these pages held something when they were last saved, and hold nothing now."""
    held = {*entries(git(copy.parent, "ls-files", *BESIDE))}
    return [name for name, size in goes.items() if not size and name in held]


def never_here(copy: Path, names: list[str]) -> set[str]:
    """Which of these cannot be here, since this computer does not take their name or that of a folder on the way, such as one
    with a question mark on Windows. They are missing here, and nobody threw them away. Each name is tried in git's own
    folder. Where that cannot be told, as on a full disk, it counts as one that is not taken."""
    def taken(part: str, folder: str) -> bool:
        if os.name == "nt" and NOT_ON_WINDOWS.search(part):  # never tried there: some of these are no files at all
            return False
        try:
            open(os.path.join(folder, part), "xb").close()
            held = [spelled(name) for name in os.listdir(folder)] == [spelled(part)]
            os.unlink(os.path.join(folder, part))
            return held
        except (OSError, ValueError):
            return False

    if not names:
        return set()
    try:
        folder = tempfile.mkdtemp(prefix=TOGETHER, dir=git_folder(copy))
    except OSError:
        return {*names}
    refused = {part for part in {part for name in names for part in name.split("/")} if not taken(part, folder)}
    shutil.rmtree(folder, ignore_errors=True)
    return {name for name in names if not refused.isdisjoint(name.split("/"))
            or os.name == "nt" and len(str(copy.parent / name)) > 259}


def beside(copy: Path) -> tuple[dict[str, int], list[str], list[str]]:
    """What the person changed beside the instance and is not saved yet: what goes along, each with its size, in the order
    it goes; what is gone from here; and what stays only here: what is too big or cannot be read, a link, a repository of its
    own, what its name holds back, unless they said that it goes, and a second name there is no room for on some disks. A
    name holds back a new thing that has passwords or keys in it, or all the words of something they left out. What they
    left out themselves is in none, nor what an app keeps for itself, unless git holds it already. And nothing is while
    somebody's merge is under way here."""
    top, goes, gone, stays = copy.parent, [], [], {}
    if git(top, "rev-parse", "--verify", "--quiet", "MERGE_HEAD", check=False).returncode == 0:
        return {}, [], []
    named = named_in(top)
    left_out = {*entries(git(top, "ls-files", "--cached", "--ignored", "--exclude-standard", *BESIDE))}  # since it was saved
    theirs = [words_of(name) for name, stay in named.items() if stay]

    def held_back(name: str) -> bool:
        return is_called(name, A_KEY) or any(words <= words_of(name) for words in theirs)

    names = entries(git(top, "ls-files", *BESIDE))
    held, saved_as = collections.Counter(map(spelled, names)), {spelled(name): name for name in names}
    one_for_two = text(git(top, "config", "--get", "core.ignorecase", check=False)) == "true"
    listed = git(top, "status", "--porcelain", "--no-renames", "--untracked-files=all", "--ignore-submodules=dirty", *BESIDE,
                 told=PLAINLY)
    shut = re.findall(r"could not open directory '(.+)/'", listed.stderr.decode(errors="replace"))
    stays.update({name: True for name in shut if not AN_APPS.search(name)})
    for entry in entries(listed):
        how, new, name, path = entry[:2], entry[0] == "?" or "A" in entry[:2], entry[3:].rstrip("/"), top / entry[3:]
        if "U" in how or how in ("AA", "DD"):
            return {}, [], []
        if "A" in how and held[spelled(name)]:  # staged, or an editor has told git of it, and saved by nobody yet
            held[spelled(name)] -= 1
        if name in left_out:
            continue
        if how[1] == "D" or not os.path.lexists(path):  # by git's word: a link in place of its folder leads to it still
            if how != "??" and not os.path.lexists(path.with_name(f".{path.name}.icloud")) and not any(  # which comes back
                    (top / way).is_symlink() for way in ways_to(name)[:-1]):  # and what is behind a link is not gone
                gone.append(name)
                held[spelled(name)] -= 1
            continue
        if new and AN_APPS.search(name) or how[0] == "D":  # or it was just taken out of git, and stays here
            continue
        if within := next((way for way in ways_to(name) if new and os.path.lexists(top / way / ".git")), None):
            if not git(top / within, "remote", check=False).stdout.strip():  # a repository of its own: or it has a home already
                stays[within] = True
            continue
        twin = held[spelled(name)] and saved_as.get(spelled(name))
        if how == "??" and twin and (twin == name or (top / twin).exists() and (top / twin).samefile(path)):
            continue  # a Mac has one note under both ways to write é, and another run may have just saved this one
        try:
            with open(path, "rb") as page:
                size = os.fstat(page.fileno()).st_size
        except OSError:
            if not os.path.lexists(path):  # an app, or another run, has taken it away again just now
                continue
            size = 0 if path.is_symlink() or path.is_dir() else TOO_BIG
        ways = ways_to(name)
        key = next((way for way in ways if new and held_back(way)), None)
        if key and not any(named.get(way) is False for way in ways[ways.index(key):]):
            stays[key] = True
        elif size >= TOO_BIG or path.is_symlink() or one_for_two and held[spelled(name)] > 1 or new and held[spelled(name)]:
            stays[name] = True
        else:
            goes.append((new, size, name))
            held[spelled(name)] += new
    not_gone = never_here(copy, gone)
    return {name: size for _, size, name in sorted(goes)}, [name for name in gone if name not in not_gone], [*stays]


def diaries(names) -> list[str]:
    """Which of these things of theirs are a diary by their name, each by the page, or the first folder on the way to it, that
    is called so. One that would stay with another, for its words, is not named beside that one."""
    called = {way for name in names for way in ways_to(name) if is_called(way, A_DIARY)}
    found: list[str] = []
    for way in sorted(called, key=lambda way: (len(words_of(way)), way)):
        if not any(words_of(each) <= words_of(way) for each in found) and called.isdisjoint(ways_to(way)[:-1]):
            found.append(way)
    return found


def only_here(copy: Path) -> list[str]:
    """All of theirs that is only here: what stays, and what a rule of their own leaves out that is no app's. Each by the
    name that rule gives, and never by the folder it is in, where something else of theirs would go."""
    listed = entries(git(copy.parent, "status", "--porcelain", "--ignored=matching", "--untracked-files=normal", *BESIDE,
                         check=False))
    left = [entry[3:].rstrip("/") for entry in listed if entry.startswith("!!")]
    left = [name for name in left if name not in (".gitignore", ".gitattributes") and not AN_APPS.search(name)]
    return [*dict.fromkeys([*beside(copy)[2], *left])]


def new_beside(copy: Path) -> set[str]:
    """What of theirs goes along and was never saved, without the pages that are no notes."""
    return {*beside(copy)[0]} - {*entries(git(copy, "ls-tree", "-r", "--full-tree", "--name-only", "-z", "HEAD"))} - PAGES


def not_there_yet(copy: Path) -> bool:
    """Whether something of theirs is saved here and did not get to where the instance is kept."""
    return SAVED in text(git(copy, "log", "--format=%s", "HEAD", "--not", "--remotes", "--"))


def save_beside(copy: Path, there: list[str] | None, let_go: bool = False) -> dict:
    """Save all of that as it is, in a commit of its own, and say what was not. Nothing of it before they have heard that it
    is saved along, but for the page that says what is to stay. And not while something of the instance's is half saved.
    What is gone waits where that is more than a fifth of it at once, until they have answered. there are the branches where
    the instance is kept that hold what this place does not, or None where nothing was fetched: then nothing is saved, and
    it is only said what stays."""
    top, said, page, told = copy.parent, {}, copy.parent / ".gitignore", heard(copy, *(there or []))

    def index(how: str, names) -> None:
        """Have git take these in as they are here, or leave them out. By their names alone: git add gives up on all of
        them for one that is behind a link, and an older git takes no list of them."""
        if names:
            git(top, "update-index", "--add", "--replace", how, "-z", "--stdin", check=False, given=as_lines(names))

    busy = told and there is not None and not unstaged(copy)
    goes, gone, stays = beside(copy)
    if of_this_folder(copy, WRITING).exists():  # another run is at it just now, or was ended as it was: see take_back
        return {}
    if not told:
        if there is not None and page.name in goes and named_in(top):
            save_list(copy)
        first = {name for name in {*goes} - PAGES if not AN_APPS.search(name)}
        said = {"tell_first": sorted({ways_to(name)[0] for name in first})[:20], "diary": diaries(first)}
        return {key: [f"../{name}" for name in names] for key, names in said.items() if names}
    before = noted(copy)
    fresh = [shown(copy, name) for name in stays if name not in before]
    only = {"only_here": fresh} if fresh else {}
    if there is None:
        return only
    were = {*entries(git(top, "ls-files", *BESIDE))}
    had = {name for name in were if name not in PAGES and not AN_APPS.search(name)}
    comes = {name for ref in there for name in entries(git(
        top, "diff", "--name-only", "--no-renames", "-z", f"HEAD...{ref}", "--", check=False))}
    goes = {name: size for name, size in goes.items() if size < OFTEN or name not in were or name in comes or not git(
        top, "--literal-pathspecs", "log", "-1", "--since=1.day", "--format=%H", "HEAD", "--", name, check=False).stdout}
    empty, asked, saved = emptied(copy, goes), git_folder(copy) / ASKED, tree(top, "HEAD")
    # What is saved under another name by now, just as it was, is not lost. As many as came in new may be the others, and
    # once they were asked, only those of the same name. What they said is to stay here never counts.
    waits, names = {*gone}, {os.path.basename(name) for name in gone}
    there_still = {version for name, version in saved.items() if name not in waits}
    lost = sum(not AN_APPS.search(name) and saved.get(name) not in there_still for name in gone) + len(empty)
    # Where this computer cannot hold one of them by its name, git may have given up before it wrote the others: none goes unasked.
    gave_up = bool(gone) and bool(never_here(copy, entries(git(top, "ls-files", "--deleted", *BESIDE))))
    missing = lost - (not gave_up and sum(not asked.exists() or os.path.basename(name) in names for name in goes.keys() - were))
    if let_go or missing <= 0:
        asked.unlink(missing_ok=True)
    elif asked.exists() or gave_up or missing > 10 and 5 * missing > len(had - {*entries(git(
            top, "ls-files", "--cached", "--ignored", "--exclude-standard", *BESIDE))}):
        if of_this_folder(copy, "index.lock").exists() or gone and waits.isdisjoint(beside(copy)[1]):
            return only  # another run is moving them just now, and the next one sees what is so
        asked.touch()
        said["gone"], gone = lost, []
        no_room = {*empty, *folders_of(waits)}  # nothing takes its place meanwhile
        goes = {name: size for name, size in goes.items() if name not in no_room and waits.isdisjoint(ways_to(name))}
    # A large new one that was written in just now may still be on its way into the folder.
    late = {name for name, size in goes.items() if size >= OFTEN and name not in were and os.path.lexists(top / name)
            and abs(time.time() - os.path.getmtime(top / name)) < 120}
    goes = {name: size for name, size in goes.items() if name not in late}
    now = [name for name, so_far in zip(goes, itertools.accumulate(goes.values())) if so_far <= AT_ONCE] or [*goes][:1]
    wait = len(goes) - len(now)
    if wait and not_there_yet(copy):
        now, wait = [], len(goes)  # the round before this one is not there yet, and goes first
    gone = [] if wait and not let_go else gone  # last, so that what was put elsewhere is never missing from any place
    if now or gone:
        if not had and not os.path.lexists(top / ".gitattributes") and not git(  # the first time anything of theirs is saved
                top, "log", "-1", "--format=%H", "HEAD", "--", ".gitattributes").stdout:
            write_whole(top / ".gitattributes", AS_IT_IS)
            now.append(".gitattributes")
        index("--remove", now)
        index("--force-remove", gone)
        staged = entries(git(top, "diff", "--cached", "--name-only", "--no-renames", "-z", check=False))
        if busy or not staged or any(name.startswith(f"{HIDDEN}/") for name in staged) or git(
                top, "commit", "--quiet", "--no-verify", "-m", message(copy, SAVED), check=False).returncode != 0:
            said["uncommitted"] = [shown(copy, name) for name in sorted({*staged, *now, *gone})[:20]]
    if (wait or late) and "uncommitted" not in said:
        said["still_to_go"] = wait + len(late)
    return {**said, **only}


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
    parser.add_argument("--told", action="store_true",
                        help="the person has said which of their own things beside the instance should stay, and the rest is "
                             "saved along from now on")
    parser.add_argument("--stays", metavar="NAME", action="append", default=[],
                        help="they said that this thing of theirs stays only on the computer it is on: its path from the top")
    parser.add_argument("--goes", metavar="NAME", action="append", default=[],
                        help="they said that this one goes along, though its name held it back")
    parser.add_argument("--put-back", action="store_true", help="put back what of theirs is gone from this folder")
    parser.add_argument("--let-go", action="store_true", help="what is gone from this folder may go in their other places too")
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

    def say(**more) -> int:
        """Print what came of the run, and only then note what of theirs it named. Whether some of what is to stay was saved
        before is asked last: another run may have been saving it just as they said so."""
        found = {**result, **more, **edited}
        sent = [name for name in found.get("stays", []) if args.stays and git(
            copy.parent, "--literal-pathspecs", "log", "-1", "--format=%H", "--all", "--", name[len("../"):], check=False).stdout]
        found.update({"sent_before": sent} if sent else {})
        try:
            print(json.dumps(found, indent=2, ensure_ascii=False), flush=True)
        except UnicodeEncodeError:
            print(json.dumps(found, indent=2), flush=True)  # a file name that is not UTF-8
        note_here(copy, found.get("only_here", []))
        return 0

    if args.action == "pull" and subprocess.run(["git", "status", "--porcelain", "--", "settings.md"], cwd=copy,
                                                capture_output=True, text=True).stdout.strip():
        edited = {"settings_edited": True}
    try:
        for name, stays in [*((name, True) for name in args.stays), *((name, False) for name in args.goes)]:
            for key, paths in said_of(copy, name, stays).items():
                result[key] = [*result.get(key, []), *paths]
        if args.stays or args.goes:
            save_list(copy)
        if args.put_back:
            left_under_way(copy)  # a run that did this before may have been ended in it
            result.update(put_back(copy))
        remote, leads = kept_at(copy)
        if remote is None:
            return say(remote=False)
        if to_look_at(copy, leads):
            return say(look_again=True)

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
        if args.told and "not_there" not in result:
            now_heard(copy)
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
            sent = git(copy, "push", "--quiet", "--set-upstream", remote, f"HEAD:refs/heads/{name}", check=False, told=PLAINLY,
                       timeout=600 if not_there_yet(copy) else 60)  # what is theirs may be large: only that gets more time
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
                # What is theirs, beside the instance, holds nothing up, unless what comes is for that very file.
                unsaved = [name for name in changed_here(untracked=False) if not name.startswith("../")]
                if unsaved:
                    result["uncommitted"] = unsaved
                    return False
                goal, together = bring_together(copy, ref, today, keep_here, remote)
            if in_the_way := [shown(copy, name) for name in move_up(copy, goal)]:
                mine = [name for name in changed_here(untracked=True) if not name.startswith("../")]
                result["uncommitted"] = [*dict.fromkeys([*mine, *in_the_way])]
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

        def holds_more(*but: str) -> list[str]:
            """The remote's branches that hold something this place does not
            have, and began from this instance's setup, the commit that first
            added manifest.json: any other is another history, and not a
            place of this instance. A clone that holds only the latest of the
            history takes a branch that parted before then for one of those,
            and leaves it for a place that holds it all."""
            listed = text(git(copy, "for-each-ref", "--sort=-committerdate", "--format=%(refname)",
                              "--no-merged=HEAD", tracked("").rstrip("/"))).splitlines()
            listed = [ref for ref in listed if ref not in (tracked("HEAD"), *but)]
            began = setup_commits() if listed else []
            return [ref for ref in listed if began_here(ref, began)]

        def take_in_others(main: str) -> bool:
            """Bring in what another place could only send to a branch of its
            own. Where both changed the same lines, what is here stands. False
            when files not committed here stood in the way."""
            for ref in holds_more(tracked(branch), tracked(main)):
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
        looked = looked_at(copy) is not None
        # What is theirs is saved only once what other places said of it is fetched, and with nothing of it nothing waits.
        theirs = args.stays or args.goes or heard(copy) and (any(beside(copy)[:2]) or not_there_yet(copy))
        main = known_main() if args.action == "push" and looked and not theirs else None
        if main and apart(main):
            if send(main):
                return say(**save_beside(copy, None), **({"other_branch": main} if main != branch else {}), pushed=True)
            refused = True

        main = None
        for attempt in range(2):
            for most in (45, 600):  # as long as ever, and longer only where what comes is much, and the place answers at once
                fetched = git(copy, "fetch", "--quiet", "--prune", remote, f"+refs/heads/*:{tracked('*')}",
                              check=False, timeout=most, told=PLAINLY)
                if fetched.returncode != 124 or git(copy, "ls-remote", "--heads", remote, check=False,
                                                    timeout=15).returncode != 0:
                    break
            if fetched.returncode != 0:
                result["reached"] = False
                reason[:] = [why_not(fetched)]
                break
            if not looked:
                if not holds_it():
                    result.pop("branch", None)
                    return say(look_again=True)
                note_looked_at(copy, leads)
                looked = True
            main = find_main()
            if main != branch:
                result["other_branch"] = main
            there = holds_more() if not attempt else []
            if not attempt and heard(copy, *there):
                hear(copy, there)
            if not attempt and "not_there" not in result:  # what is to stay is found first, or it would go with the rest
                result.update(save_beside(copy, there, args.let_go))
                if args.put_back:
                    result.pop("gone", None)  # they have just answered, and what could not be put back is named
            before = result.get("pulled", 0)
            if not ((not branch or take_in(tracked(branch))) and take_in(tracked(main)) and take_in_others(main)):
                main = None
                break
            if not apart(main):
                refused = False
                result.pop("pushed", None)  # another run has sent it meanwhile, and nobody said no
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
    return say()


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as error:  # noqa: BLE001
        # Not git's doing, and a traceback is never what an assistant is left
        # to read: one plain line, and what was being brought together has
        # been put back as it was.
        print(f"{type(error).__name__}: {error}", file=sys.stderr)
        sys.exit(2)
