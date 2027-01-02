#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
#
"""Check that an instance's history begins on its main branch and stays there,
in instances and remotes made up for the purpose.

    check_main_branch.py [--github]

A person may use their instance from more than one place. Some places start
every conversation on a branch of their own, in a clone made without the
rule that has git follow the remote's branches, and some may send to that
branch alone. An instance has one line of history all the same, on its main
branch, and that is where every place looks.

An instance is one hidden folder, .centered, at the top of a repository of the
person's own, and whatever else that repository holds is theirs. Each
made-up place here is that folder, and the scripts are run from it, from
the top of its repository while it is not there yet, or from a folder
beside it.

Setup (skills/centered-setup/scripts/setup_instance.py start):

- makes the setup commit itself, with its "Skill:" line and the names
  line, and after it, by themselves, any records that were already there,
  whatever a hook of theirs would say about the commit;
- leaves a place on the branch it is on, and sends the commits on, so that
  the first branch of an empty repository on GitHub is main, whatever
  branch the place is on;
- writes nothing in a folder that holds Centered itself, whoever vouches
  for where it is kept;
- gives the repository the person's name and no address, where git has
  been told neither, and says so plainly when a commit cannot be made;
- with --no-commit, writes the files and commits and sends nothing.

Keeping in step (skills/plain-text-records/scripts/sync_instance.py):

- sends what is here to the instance's main branch from whatever branch this
  place is on, and brings in what the main branch has, in a clone made
  without the rule for following the remote's branches too;
- brings two places together when both have saved, and sends that on;
- takes main for the main branch where the remote has one, and otherwise
  the branch the remote starts from, and makes no main beside it;
- asks a remote with nothing in it which branch it starts from, and makes
  that one first, whatever branch this place is on; where the remote does
  not say, makes main on GitHub, and anywhere else sends this place's own
  branch, as it always did;
- when the remote will not take what is here on its main branch, sends it
  to this place's own branch, counts it as waiting for the main one, and
  sends it there once the remote takes it;
- brings in what another place could only send to a branch of its own, and
  leaves alone a branch that did not begin from this instance's setup, with a
  history of its own;
- removes a branch that waited from where the instance is kept, once the main
  branch holds all of it: never the branch the remote starts from, never
  one with another history, never one that was sent more in the meantime,
  and never from a place the remote will not take the main branch from;
- where two places changed the same lines, has the instance's main line stand:
  over what is here when the main line is brought in, and over a branch
  that waited beside it when that branch is, with both versions of a
  record kept in the record;
- brings back together an instance whose history was split before, between the
  branch its remote starts from and a main branch made later;
- says so when the remote cannot be reached, and loses nothing;
- takes no rename for a removal: a record each place renamed its own way
  is kept under both names, as each place committed it, and a record added
  to a folder the other place renamed is kept in the folder's new place,
  while a record one place removed and the other changed or renamed stays
  removed;
- goes by what each place's history says it did, and never by how alike two
  records are: what was changed in a record under its old name goes into
  the renamed one, however much was written there since, a new record is
  not taken for one that was removed beside it, nor for another that had
  its name before it, and a removal stands;
- writes nothing through a link, to a file it leads to: not among the
  records, not in the folder for what is set aside, and not where git
  keeps its hooks;
- merges in a folder of its own, away from the records: a run that is ended
  in the middle leaves this place as it was, and nothing half merged for
  the next one, or for anybody else, to commit; and where git stops while
  this place is being brought up to what was made of the two, what it had
  written by then is put back;
- brings back no record that was taken out of the folder and not
  committed, and says that it is in the way;
- goes by a branch's own name beside a tag of that name, and keeps a place
  that is on no branch in step like any other;
- says nothing of this place's is unsent when all that the main branch
  lacks is on another place's branch, and sends what is committed to this
  place's own branch while files that are not committed stand in the way;
- keeps the whole repository in step where the instance's folder is at its
  top: a file of the person's own that two places changed is kept as the
  main line has it, with the other version shown in the instance, and is never
  joined line by line, whatever its name ends with;
- keeps every line of a log that both places changed, as often as it was
  written and just as it is, whatever characters are in it, without what
  either took out, and says so where a line may have been taken out in one
  place and changed in the other;
- keeps both versions whole, just as they were, of a file that is not text
  in UTF-8 in either place, and is stopped by none, the settings page
  among them;
- where the instance's folder is not at the top of the repository it is in,
  stands aside: it fetches, brings together and sends nothing, and changes
  nothing of that repository's;
- reads rightly what git's own merge leaves behind, whatever language git
  speaks: a merge git made and found something odd in, with nothing left
  to settle, is concluded; one it did not make is given up, with
  everything another program staged meanwhile left as it is; and one it
  gave up for a reason of its own ends the run with git's words, and is
  not put down to files that are not committed;
- never reads git's markers out of a record: each place's version of a
  file is taken from that place's own commit, so that a line of the
  person's own that looks like a marker stays where it is;
- sends nothing to a place nobody looked at, and says so: not where the
  remote's address was changed, not to a second address it was given to
  send to, not to a remote added beside the one looked at, and not where
  a line of the settings page was changed by hand to say that somebody
  looked. Once somebody has, it sends there. A clone with no note of what
  was looked at goes by whether the place has the instance already, and an
  address that only signs in another way is the same address.

Setup goes ahead in a repository that holds other things once the person has
said that the instance goes there, from any folder in it: it makes the instance in
its own folder at the top, and leaves everything else as it is. It commits
only what it wrote, says what a rule of the person's own kept out of the
commit, and says so when what it committed could not be sent. A folder
begun by
itself is joined to a repository that was begun with a page or two, and
to no repository that holds more. An address that only looks like one on
GitHub is not taken for one. On a machine where git has been told no
name, a place that comes to the instance later is given the person's too.
A name given so follows the settings page, in each place once it has the
page that changed. One the person gave git themselves is never changed,
however they gave it, and before Centered came there or after.

Setup's look at where an instance is kept takes an address for GitHub's by its
host alone, with or without a port, and never by a path that only has
github.com in it: GitHub is not asked about another repository in its
place. A fork of Centered is told as a fork, never as a public repository
that could be made private: setup goes to another place, whoever vouches
for this one, and writes nothing. A folder git will not answer for is not
taken for one in no repository: setup stops there, whoever vouches for it.
Whether a place can be read without signing in is asked with nothing that
could sign git in, and not at all where what is asked would go through a
proxy.

Setup is never run a second time for an instance that is already kept where a
folder is kept. Before anything is asked, every branch there is looked at:
a first setup may wait on a branch of its own. Where the instance is there, ask
and start stop, and join brings it here as it is, in a clone and in an
empty folder given the address alike, with nothing left there of what was
placed for looking round. An empty folder is told so where the repository
has been made public since, too, and a clone of a public project is not
fetched into first. A folder with work of its own that the instance did not
begin from is left as it is, and join sends an instance that has lost a file
to restore. Where setup was run in two places before either had the
other's, a new place takes the one set up first, and once the two are
brought together, a branch that waited from either is the instance's.

A settings page the person changed by hand is checked against the page
last committed: a privacy line changed by hand is put back, a second one
written below it as well, a value that cannot be understood is put back
to the one last committed and not to the usual one, and what was changed
is named. A name changed there is put on the person's own record in people
too, and one taken off it goes from that record. The same is done by itself
before a commit that changes the page goes in, in a second working folder of
the instance's repository as in the first. A name changed on the website the
instance is kept on, where nothing checks the page, is found by the checkup,
and what its page says to do puts it on that record. A friend the person can
be themself around is never taken for them.

None of the three scripts takes a repository for an instance because it has a
manifest.json of its own at the top, as a browser extension has: that
file is the person's. Nor is a folder named as an instance's an instance because
it holds a manifest.json, whether or not that file reads as JSON. Nothing
in a file of that name can prove whose it is,
so where it does not read as an instance's list of skills nothing is done:
setup writes nothing over it or beside it, in a folder that holds
Centered itself too, and an instance whose own manifest is damaged is left as
it is, with a line that says how to put it right. The commit an instance began
with is the oldest that added a manifest.json that lists skills, so a
repository that held something else before gives the instance none of its
branches. A pull that takes manifest.json away still says what it brought.

The checkup (skills/system-checkup/scripts/checkup.py) finds commits that
were sent to a branch of their own and are not on the main one, and finds
nothing where all is on it, where a commit has only not been sent yet, or
where the instance's folder is not at the top of its repository. It lists as
unsaved work only what is under the instance's own folder, wherever that is.

An instance from when the sixth state was written "cancelled" is brought
over by what the checkup lists, and by nothing more: every place that holds
the old word as a state becomes "retired", in a record, in a step, in a
line of a table and in the note of what a word of the person's own
stands for, and a place that holds the word as anything else is left as
it was written.

Exit codes: 0 when all is well, 1 when something is not.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

TOP = Path(__file__).resolve().parent.parent
SETUP = TOP / "skills" / "centered-setup" / "scripts" / "setup_instance.py"
SYNC = TOP / "skills" / "plain-text-records" / "scripts" / "sync_instance.py"
CHECKUP = TOP / "skills" / "system-checkup" / "scripts" / "checkup.py"
RENAME = TOP / "skills" / "plain-text-records" / "scripts" / "change_id.py"
INSIDE = {name: path.relative_to(TOP) for name, path in (("setup", SETUP), ("sync", SYNC))}
# The one folder, at the top of a person's repository, that holds their instance. A made-up place here is that
# folder, as it is to the scripts: the repository it is at the top of is its parent.
C = ".centered"
# A made-up person's answers, in a folder beside the plugin.
BESIDE = ["--accepted", "--attested", "--here", "--called", "Rowan", "--full-name", "Rowan E. Hale",
          "--usual", "system_name", "assistant_name", "telemetry"]
NAMES = "Rowan E. Hale, assisted by EF"
ANOTHER_THERE = {"branch": "main", "another_there": True}  # all that is printed where the remote holds something else
REFUSE_MAIN = """#!/bin/sh
# This made-up remote takes no change to its main branch.
while read old new ref; do
  if [ "$ref" = "refs/heads/main" ]; then
    echo "main is closed to this place" >&2
    exit 1
  fi
done
exit 0
"""
faults: list[str] = []


def expect(holds: bool, text: str) -> None:
    if not holds:
        faults.append(text)


class World:
    """A made-up machine: a git that has been told who commits, or told
    nothing, and no way of asking GitHub anything."""

    def __init__(self, base: Path, told: bool = True) -> None:
        self.base = base
        config = base / ("gitconfig" if told else "gitconfig-told-nothing")
        # Told nothing, git must also not make a name up from the machine's own.
        for key, value in ({"user.name": "Sample Person", "user.email": "sample@example.invalid"} if told
                           else {"user.useConfigOnly": "true"}).items():
            subprocess.run(["git", "config", "--file", str(config), key, value], check=True, capture_output=True)
        tools = base / "bin"
        tools.mkdir(exist_ok=True)
        (tools / "gh").write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
        (tools / "gh").chmod(0o755)
        self.env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        self.env.update(GIT_CONFIG_GLOBAL=str(config), GIT_CONFIG_NOSYSTEM="1", GIT_TERMINAL_PROMPT="0",
                        HOME=str(base), PYTHONDONTWRITEBYTECODE="1",
                        PATH=f"{tools}{os.pathsep}{self.env.get('PATH', '')}")

    def turned_away(self, at: str, said: str) -> None:
        """From now on, git stops at one of its commands with these words. Said nothing, it is git again."""
        stand_in_for_git, words = self.base / "bin" / "git", self.base / "what-git-says"
        stand_in_for_git.unlink(missing_ok=True)
        if not said:
            return
        words.write_text(said, encoding="utf-8")
        stand_in_for_git.write_text(
            f"#!/bin/sh\nif [ \"$1\" = {at} ]; then cat {shlex.quote(str(words))} >&2; exit 128; fi\n"
            f"exec {shlex.quote(shutil.which('git', path=os.environ.get('PATH')))} \"$@\"\n", encoding="utf-8")
        stand_in_for_git.chmod(0o755)

    @staticmethod
    def here(folder: Path) -> Path:
        """Where a command is run for a place: in the instance's own folder, as an
        assistant works there, or, while that folder is not there yet, in
        the repository it will be at the top of."""
        return folder if folder.is_dir() or folder.name != C else folder.parent

    def git(self, folder: Path, *words: str, ok: bool = True) -> str:
        done = subprocess.run(["git", *words], cwd=self.here(folder), env=self.env, capture_output=True, text=True)
        if ok and done.returncode != 0:
            raise RuntimeError(f"git {' '.join(words)} in {folder.name}: {done.stderr.strip()}")
        return done.stdout.strip()

    def run(self, script: Path, folder: Path, *words: str) -> tuple[int, dict, str]:
        """Run one of Centered's scripts in a folder: its exit code, what it
        printed as JSON, and what it said besides."""
        done = subprocess.run([sys.executable, str(script), *words], cwd=self.here(folder), env=self.env,
                              capture_output=True, text=True, encoding="utf-8")
        try:
            printed = json.loads(done.stdout)
        except ValueError:
            printed = {}
        return done.returncode, printed if isinstance(printed, dict) else {}, done.stderr.strip()

    def sync(self, folder: Path, action: str, script: Path = SYNC) -> dict:
        code, printed, said = self.run(script, folder, action)
        expect(code == 0, f"{folder.parent.name}: keeping in step ({action}) ended with {code}: {said[:160]}")
        return printed

    def looked_at(self, folder: Path) -> None:
        """The place an instance is kept at was changed: it is looked at, and the person vouches for it."""
        code, _, said = self.run(SETUP, folder, "moved", "--attested")
        expect(code == 0, f"{folder.parent.name}: a new place could not be recorded: {code} {said[:160]}")

    def kept(self, kind: str, name: str, first: str = "main", says: bool = True) -> Path:
        """Somewhere for an instance to be kept: a repository with nothing in it,
        on GitHub as far as its address shows, or anywhere else. It starts
        from the branch first, and says so when asked, unless says is
        false."""
        folder = self.base / ("github.com/made_up" if kind == "github" else "srv/git") / f"{name}.git"
        folder.parent.mkdir(parents=True, exist_ok=True)
        self.git(self.base, "init", "-q", "--bare", "-b", first, str(folder))
        if not says:
            self.git(folder, "config", "lsrefs.unborn", "ignore")
        return folder

    def branches(self, kept: Path) -> dict[str, str]:
        listed = self.git(kept, "for-each-ref", "--format=%(refname:short) %(objectname)", "refs/heads")
        return dict(line.split() for line in listed.splitlines())

    def place(self, name: str, kept: Path, branch: str | None = None) -> Path:
        """A place the person opens their instance in: the instance's own folder,
        at the top of a repository that is made here. With a branch, the
        repository is as some apps make one for every conversation: on a
        branch of its own, with no rule for following the remote's
        branches, and nothing noted of where they are. Without, it is a
        clone as git makes one."""
        folder = self.base / name
        if self.branches(kept):
            self.git(self.base, "clone", "-q", str(kept), str(folder))
            if branch:
                began = self.git(folder, "symbolic-ref", "--short", "HEAD")
                self.git(folder, "checkout", "-q", "-b", branch)
                self.git(folder, "branch", "-q", "-D", began)
        else:
            folder.mkdir()
            self.git(folder, "init", "-q", "-b", branch or "main")
            self.git(folder, "remote", "add", "origin", str(kept))
        if branch:
            self.git(folder, "config", "--unset-all", "remote.origin.fetch")
            self.git(folder, "symbolic-ref", "-d", "refs/remotes/origin/HEAD", ok=False)
            for ref in self.git(folder, "for-each-ref", "--format=%(refname)", "refs/remotes").splitlines():
                self.git(folder, "update-ref", "-d", ref)
        return folder / C

    def save(self, folder: Path, name: str, text: str) -> str:
        """Keep a made-up record, as an assistant would: one file, one
        commit, made from the instance's own folder and of that file alone,
        whatever else is staged in the repository."""
        return self.write(folder, f"records/interests/houseplants/plants/{name}.md",
                          f"---\nname: {text}\n---\n\n# {text}\n", f"houseplants: {text}")

    def write(self, folder: Path, shown: str, text: str, about: str) -> str:
        """Keep a made-up file at a path of its own, in one commit of that file alone."""
        (folder / shown).parent.mkdir(parents=True, exist_ok=True)
        (folder / shown).write_text(text, encoding="utf-8")
        self.git(folder, "add", "--", shown)
        self.git(folder, "commit", "-q", "-m", f"{about}\n\nSkill: plain-text-records\n\n{NAMES}", "--", shown)
        return self.git(folder, "rev-parse", "HEAD")

    def files(self, kept: Path, branch: str = "main") -> set[str]:
        """Every file a branch holds where the instance is kept, each by its path
        from the top of the instance, as the scripts name them: one of the
        person's own, beside the instance, begins with "../"."""
        listed = self.git(kept, "ls-tree", "-r", "--name-only", branch).splitlines()
        return {shown[len(C) + 1:] if shown.startswith(f"{C}/") else f"../{shown}" for shown in listed}

    def held(self, kept: Path, shown: str, branch: str = "main", ok: bool = True) -> str:
        """A file as a branch holds it where the instance is kept, by its path from the top of the instance."""
        return self.git(kept, "show", f"{branch}:{os.path.normpath(f'{C}/{shown}')}", ok=ok)

    def blob(self, kept: Path, shown: str, branch: str = "main") -> str:
        """Which version of a file a branch holds, by its path from the top of the instance; nothing where it has none."""
        return self.git(kept, "rev-parse", f"{branch}:{os.path.normpath(f'{C}/{shown}')}", ok=False)

    def refuses_main(self, kept: Path, refuses: bool = True) -> None:
        """Have a made-up remote take no change to its main branch, or take them again."""
        hook = kept / "hooks" / "pre-receive"
        hook.parent.mkdir(exist_ok=True)
        if refuses:
            hook.write_text(REFUSE_MAIN, encoding="utf-8")
            hook.chmod(0o755)
        elif hook.exists():
            hook.unlink()

    def has(self, folder: Path, name: str) -> bool:
        return (folder / "records" / "interests" / "houseplants" / "plants" / f"{name}.md").is_file()

    def read(self, folder: Path, name: str) -> str:
        return (folder / "records" / "interests" / "houseplants" / "plants" / f"{name}.md").read_text(encoding="utf-8")

    def choose(self, folder: Path, zone: str) -> None:
        """Change a choice on the settings page, as an assistant does when the person asks."""
        page = folder / "settings.md"
        text, found = re.subn(r"(?m)^time_zone:.*$", f"time_zone: {zone}", page.read_text(encoding="utf-8"))
        if found != 1:
            raise RuntimeError(f"{folder.name}: the settings page has no one line for the time zone")
        page.write_text(text, encoding="utf-8")
        self.git(folder, "add", "--", "settings.md")
        self.git(folder, "commit", "-q", "-m", f"instance: time zone\n\nSkill: centered-setup\n\n{NAMES}", "--",
                 "settings.md")

    def zone(self, folder: Path) -> str:
        found = re.search(r"(?m)^time_zone:[ \t]*(\S+)", (folder / "settings.md").read_text(encoding="utf-8"))
        return found.group(1) if found else ""

    def off_main(self, folder: Path, script: Path = CHECKUP) -> list[dict]:
        _, printed, _ = self.run(script, folder)
        return [fault for fault in printed.get("faults", []) if fault.get("check") == "off-main"]


def centered(base: Path) -> Path:
    """A folder that holds Centered itself, as a plugin carries it or as
    someone has it just after copying it: the skills without their tests,
    the pages that come with them, and the samples. In no git repository."""
    copy = base / "centered"
    try:
        listed = subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "-z"], cwd=TOP, check=True,
                                capture_output=True).stdout.decode("utf-8").split("\0")
    except (OSError, subprocess.CalledProcessError):
        listed = [path.relative_to(TOP).as_posix() for path in TOP.rglob("*") if path.is_file()]
    for shown in filter(None, listed):
        parts = Path(shown).parts
        wanted = (parts[0] == "skills" and not (len(parts) > 2 and parts[2] == "evals")) \
            or parts[0] == "records-sample" or shown in ("AGENTS.md", "CLAUDE.md", ".gitignore")
        if wanted and "__pycache__" not in parts and (TOP / shown).is_file():
            (copy / shown).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(TOP / shown, copy / shown)
    return copy


def a_copy(world: World, name: str, branch: str | None = "session/one") -> tuple[Path, Path]:
    """A made-up instance, set up beside the plugin from a first place and sent
    to where it is kept."""
    kept = world.kept("github", name)
    first = world.place(f"{name}-one", kept, branch)
    code, said, err = world.run(SETUP, first, "start", *BESIDE)
    if code != 0 or said.get("committed") is not True or (said.get("sent") or {}).get("pushed") is not True:
        raise RuntimeError(f"{name}: a made-up instance could not be set up and sent: {err[:160]}")
    return kept, first


def version() -> str:
    listed = json.loads((TOP / "skills" / "catalog.json").read_text(encoding="utf-8"))["skills"]
    return next(entry["version"] for entry in listed if entry["name"] == "centered-setup")


def check_setup_commit(world: World, label: str, folder: Path, commits: list[str], left_alone: str = "") -> None:
    """The commits setup made are as the skill says, and nothing is left
    over but what was never setup's to commit."""
    log = world.git(folder, "log", f"-{len(commits)}", "--format=%s", ok=False).splitlines()
    expect(log == commits[::-1], f"{label}: the commits setup made are {log[::-1]}, not {commits}")
    for back in range(len(commits)):
        body = world.git(folder, "log", "-1", "--skip", str(back), "--format=%B", ok=False).strip().splitlines()
        expect(body[-1:] == [NAMES] and body[-2:-1] == [""], f"{label}: a commit setup made does not end with the "
                                                               "names line, by itself")
        expect(f"Skill: centered-setup {version()}" in body, f"{label}: a commit setup made has no Skill: line "
                                                             "for this skill as it is now")
    left = world.git(folder, "status", "--porcelain", "--untracked-files=all", ok=False)
    expect(left == left_alone, f"{label}: what setup left uncommitted is {left.splitlines()[:4]}, not "
                               f"{left_alone.splitlines()}")


def setup_details(world: World, plain: Path) -> None:
    """Setup beside the plugin: a hook of the person's own, records that
    were already there, --no-commit, and a folder that holds Centered
    itself."""
    # A hook of the person's own that says no does not keep setup's commit from being made.
    place = world.place("with-a-hook", world.kept("github", "with-a-hook"))
    hook = place.parent / ".git" / "hooks" / "pre-commit"
    hook.parent.mkdir(exist_ok=True)
    hook.write_text("#!/bin/sh\n# A check of the person's own, made for another kind of work.\nexit 1\n", encoding="utf-8")
    hook.chmod(0o755)
    code, said, err = world.run(SETUP, place, "start", *BESIDE)
    expect(code == 0 and said.get("committed") is True,
           f"a hook of the person's own that says no: setup did not commit ({err[:160]})")

    # What setup did is one commit, and records already there are the next.
    place = world.place("with-records", world.kept("github", "with-records"))
    lily = place / "records" / "interests" / "houseplants" / "plants" / "peace-lily.md"
    lily.parent.mkdir(parents=True)
    lily.write_text("---\nname: Peace lily\n---\n\n# Peace lily\n", encoding="utf-8")
    code, said, err = world.run(SETUP, place, "start", *BESIDE)
    expect(code == 0 and said.get("commits") == ["instance: set up", "instance: keep the records that were already here"],
           f"records already there: setup made {said.get('commits')} ({err[:120]})")
    check_setup_commit(world, "records already there", place,
                       ["instance: set up", "instance: keep the records that were already here"])
    last = world.git(place, "show", "--name-only", "--format=", "HEAD", ok=False).splitlines()
    first = world.git(place, "show", "--name-status", "--format=", "HEAD~1", ok=False).splitlines()
    expect(last == [lily.relative_to(place.parent).as_posix()], f"records already there: the commit after setup holds {last}")
    expect(any(line.endswith("manifest.json") for line in first) and not any("peace-lily" in line for line in first),
           "records already there: the setup commit does not hold what setup wrote, and that alone")

    # With --no-commit, the files are written and nothing is committed or sent.
    kept = world.kept("github", "left-to-the-tests")
    place = world.place("left-to-the-tests", kept)
    code, said, _ = world.run(SETUP, place, "start", *BESIDE, "--no-commit")
    expect(code == 0 and said.get("committed") is False and said.get("commits") == []
           and (place / "manifest.json").is_file()
           and world.git(place, "log", "--format=%s", ok=False) == "" and not world.branches(kept),
           "--no-commit: setup committed or sent something, or did not write the files")
    expect(str(said.get("message", "")).startswith("instance: set up\n\nSkill: centered-setup ")
           and str(said.get("message", "")).endswith(NAMES),
           "--no-commit: setup does not print the message the commit is to have")

    # A folder that holds Centered itself is never set up or tried, whoever vouches for where it is kept, and
    # whether setup is run by the plugin's path or by the folder's own. Setup says so, and asks for another place.
    kept = world.kept("github", "a-copy-of-centered")
    copy = world.base / "a-copy-of-centered"
    shutil.copytree(plain, copy)
    world.git(copy, "init", "-q", "-b", "main")
    world.git(copy, "remote", "add", "origin", str(kept))

    def held() -> list[str]:
        return sorted(path.relative_to(copy).as_posix() for path in copy.rglob("*")
                      if path.is_file() and ".git" not in path.relative_to(copy).parts)

    before = held()
    for script in (SETUP, copy / INSIDE["setup"]):
        _, found, _ = world.run(script, copy, "look")
        code, step, _ = world.run(script, copy, "ask", "--fresh", *BESIDE)
        expect(found.get("holds_centered") is True and code == 0 and step.get("step") == "ready"
               and "--new-folder" in step.get("start", "") and "say" not in step,
               f"a folder that holds Centered itself: setup does not go to another place: "
               f"{found.get('holds_centered')} {code} {step.get('step')} {step.get('start')}")
        for words in (["start", *BESIDE], ["try"]):
            code, said, err = world.run(script, copy, *words)
            expect(code == 5 and not said and "holds Centered itself" in err,
                   f"a folder that holds Centered itself: setup did not refuse to {words[0]} there: {code} {err[:120]}")
    expect(held() == before and not world.branches(kept),
           "a folder that holds Centered itself: setup wrote something there, or sent something")


def setup_beside(world: World) -> tuple[Path, Path]:
    """Setup beside the plugin, in a place on a branch of its own, with a
    repository on GitHub that has nothing in it yet."""
    kept = world.kept("github", "my-harbor")
    first = world.place("first-place", kept, "session/first")
    code, said, err = world.run(SETUP, first, "start", *BESIDE)
    sent = said.get("sent") or {}
    expect(code == 0 and said.get("committed") is True, f"beside the plugin: setup did not commit ({err[:160]})")
    check_setup_commit(world, "beside the plugin", first, ["instance: set up"])
    expect(sent == {"branch": "session/first", "other_branch": "main", "pushed": True},
           f"beside the plugin: setup did not send the commit to main from a place on another branch, and say "
           f"only that: {sent}")
    head = world.git(first, "rev-parse", "HEAD", ok=False)
    expect(world.branches(kept) == {"main": head},
           f"an empty repository on GitHub: its branches after setup are {sorted(world.branches(kept))}, not main "
           "alone, at the setup commit")
    expect(world.git(first, "symbolic-ref", "--short", "HEAD", ok=False) == "session/first",
           "beside the plugin: setup moved a place with a remote off the branch it was on")
    return kept, first


def keeping_in_step(world: World, kept: Path, first: Path) -> None:
    """Two places on branches of their own, in clones made without the rule
    for following the remote's branches."""
    one = world.save(first, "fern", "Fern")
    sent = world.sync(first, "push")
    expect(sent == {"branch": "session/first", "other_branch": "main", "pushed": True}
           and world.branches(kept) == {"main": one},
           f"a place on its own branch: what it saved did not go to main, and to main alone: {sent}")

    second = world.place("second-place", kept, "session/second")
    pulled = world.sync(second, "pull")
    expect(world.has(second, "fern") and pulled == {"branch": "session/second", "other_branch": "main"},
           f"a second place, just cloned: a pull with nothing to do did or said something: {pulled}")
    two = world.save(first, "ivy", "Ivy")
    world.sync(first, "push")
    pulled = world.sync(second, "pull")
    expect(pulled.get("pulled") == 1 and pulled.get("records_changed") == 1 and world.has(second, "ivy")
           and pulled.get("other_branch") == "main",
           f"a second place: it did not bring in what the first sent to main: {pulled}")
    expect(world.git(second, "rev-parse", "HEAD", ok=False) == two, "a second place: it is not where main is")
    accented = "records/interests/gardening/plants/n\xe9n\xfaphar.md"
    world.write(first, accented, "---\nname: N\xe9n\xfaphar\n---\n", "gardening: a water lily")
    world.sync(first, "push")
    pulled = world.sync(second, "pull")
    expect(pulled.get("records_changed") == 1 and (second / accented).is_file(),
           f"a second place: a record whose file name has an accent is not counted among what came in: {pulled}")

    # Both have saved since they last met.
    world.save(first, "moss", "Moss")
    world.sync(first, "push")
    world.save(second, "sage", "Sage")
    sent = world.sync(second, "push")
    there = world.branches(kept)
    expect(sent.get("merged") is True and sent.get("pushed") is True and sorted(there) == ["main"]
           and there.get("main") == world.git(second, "rev-parse", "HEAD", ok=False)
           and world.has(second, "moss") and world.has(second, "sage"),
           f"two places that both saved: they were not brought together on main: {sent} {sorted(there)}")
    world.sync(first, "pull")
    expect(world.has(first, "sage"), "two places that both saved: the first did not get what the second saved")
    expect(not world.off_main(first) and not world.off_main(second),
           "the checkup: it finds commits off the main branch where all of them are on it")

    # The remote takes nothing on its main branch from here.
    hook = kept / "hooks" / "pre-receive"
    hook.parent.mkdir(exist_ok=True)
    hook.write_text(REFUSE_MAIN, encoding="utf-8")
    hook.chmod(0o755)
    main_was = world.branches(kept).get("main")
    kept_safe = world.save(second, "thyme", "Thyme")
    sent = world.sync(second, "push")
    there = world.branches(kept)
    expect(sent.get("pushed") is True and sent.get("waiting_for_main") == 1 and "waiting_to_push" not in sent
           and there.get("session/second") == kept_safe and there.get("main") == main_was,
           f"a remote that will not take main: what was saved did not go to the place's own branch to wait: {sent}")
    again = world.sync(second, "pull")
    expect(again.get("waiting_for_main") == 1 and "pushed" not in again and "waiting_to_push" not in again,
           f"a remote that will not take main: a later run does not say what is still waiting: {again}")
    found = world.off_main(second)
    expect(len(found) == 1 and found[0].get("commits") == 1 and found[0].get("main") == "main",
           f"the checkup: it does not find the commit that is on a branch of its own and not on main: {found}")

    # Another place brings in what that one could only send to its own branch.
    third = world.place("third-place", kept, "session/third")
    pulled = world.sync(third, "pull")
    expect(world.has(third, "thyme") and pulled.get("also_from") == ["session/second"],
           f"a third place: it did not bring in what the second could only send to its own branch: {pulled}")
    expect(pulled.get("waiting_for_main") == 1 and "pushed" not in pulled and "waiting_to_push" not in pulled
           and "session/third" not in world.branches(kept),
           f"a third place, also kept off main: it sent again what the remote already holds, or does not say "
           f"that it waits: {pulled}")

    # Once the remote takes it, it goes to main, from whichever place runs next.
    hook.unlink()
    sent = world.sync(second, "push")
    expect(sent.get("pushed") is True and "waiting_for_main" not in sent
           and world.branches(kept).get("main") == kept_safe and not world.off_main(second),
           f"a remote that takes main again: what was waiting did not go there: {sent}")
    on_main = world.place("a-computer", kept)
    pulled = world.sync(on_main, "pull")
    expect(world.has(on_main, "thyme") and "also_from" not in pulled and "other_branch" not in pulled,
           f"a place on main: it brought in a branch that main already holds, or took main for another: {pulled}")

    # A place on main, when the remote will not take what is here.
    hook.write_text(REFUSE_MAIN, encoding="utf-8")
    hook.chmod(0o755)
    world.save(on_main, "basil", "Basil")
    sent = world.sync(on_main, "push")
    expect(sent.get("pushed") is False and sent.get("waiting_to_push") == 1 and "waiting_for_main" not in sent,
           f"a place on main that is refused: it does not say that the commit is still here: {sent}")
    hook.unlink()
    expect(world.sync(on_main, "push").get("pushed") is True, "a place on main: it did not send once it could")

    # Two places change the same lines. One may send only to its own branch, and the other sends to main.
    hook.write_text(REFUSE_MAIN, encoding="utf-8")
    hook.chmod(0o755)
    world.sync(second, "pull")
    world.sync(first, "pull")
    world.choose(second, "America/Panama")
    world.save(second, "fern", "Fern, by the window")
    sent = world.sync(second, "push")
    expect(sent.get("waiting_for_main") == 2 and sent.get("pushed") is True,
           f"a remote that will not take main: two more commits did not go to the place's own branch: {sent}")
    hook.unlink()
    world.choose(first, "Europe/London")
    world.save(first, "fern", "Fern, in the hall")
    expect(world.sync(first, "push").get("pushed") is True, "a place that may send to main: it did not")
    pulled = world.sync(first, "pull")
    fern = world.read(first, "fern")
    expect(pulled.get("also_from") == ["session/second"] and pulled.get("merged") is True
           and pulled.get("pushed") is True and "settings.md" in pulled.get("took_remote", []),
           f"a branch that waited beside main: it was not brought in and sent on: {pulled}")
    expect(world.zone(first) == "Europe/London",
           f"a branch that waited beside main: its choice stands over the main line's ({world.zone(first)})")
    expect(fern.startswith("---\nname: Fern, in the hall\n") and "## Two versions" in fern
           and "+name: Fern, by the window" in fern and "<<<<<<<" not in fern
           and [entry.get("kept") for entry in pulled.get("both_kept", [])] == [
               "records/interests/houseplants/plants/fern.md"],
           "a branch that waited beside main: a record both changed does not keep the main line's version "
           "above the other one")
    pulled = world.sync(second, "pull")
    expect(world.zone(second) == "Europe/London" and "waiting_for_main" not in pulled and "also_from" not in pulled
           and world.branches(kept).get("main") == world.git(second, "rev-parse", "HEAD", ok=False)
           and not world.off_main(second),
           f"a place whose branch was brought in: it is not where main is now: {pulled}")

    # What is here and not sent yet gives way to the main line in the same way.
    world.choose(second, "America/Panama")
    world.choose(first, "Asia/Tokyo")
    world.sync(first, "push")
    pulled = world.sync(second, "pull")
    expect(world.zone(second) == "Asia/Tokyo" and "settings.md" in pulled.get("took_remote", [])
           and pulled.get("pushed") is True,
           f"a choice changed in two places: the main line's does not stand ({world.zone(second)}): {pulled}")

    # A branch that did not begin from this instance's setup is not this instance's.
    apart = world.place("something-else", kept).parent
    world.git(apart, "checkout", "-q", "--orphan", "pages")
    world.git(apart, "rm", "-rfq", ".")
    (apart / "index.md").write_text("# Something else\n", encoding="utf-8")
    world.git(apart, "add", "index.md")
    world.git(apart, "commit", "-q", "-m", "Something else kept in the same repository")
    world.git(apart, "push", "-q", "origin", "pages")
    pulled = world.sync(first, "pull")
    expect(not (first.parent / "index.md").exists() and "also_from" not in pulled and "uncommitted" not in pulled
           and "pages" in world.branches(kept) and "pages" not in pulled.get("tidied", []),
           f"a branch with another history: it was brought into the instance, stood in the way, or was removed: {pulled}")

    # The remote cannot be reached.
    away = kept.with_name("away.git")
    kept.rename(away)
    world.save(first, "mint", "Mint")
    sent = world.sync(first, "push")
    expect(sent.get("reached") is False and sent.get("waiting_to_push") == 1 and "pushed" not in sent,
           f"a remote that cannot be reached: it does not say so, with what is waiting: {sent}")
    expect(not world.off_main(first), "the checkup: a commit that has only not been sent yet is taken for one "
                                      "on a branch of its own")
    away.rename(kept)
    expect(world.sync(first, "push").get("pushed") is True, "a remote that is back: what was waiting was not sent")


def split_before(world: World) -> None:
    """An instance as the fault left it: set up from a place on a branch of its
    own, which became the branch its repository starts from, with a main
    branch made later by a place that sent to main."""
    kept = world.kept("github", "split-before")
    old = world.place("an-old-session", kept, "session/old")
    code, _, err = world.run(SETUP, old, "start", *BESIDE, "--no-commit")
    if code != 0:
        raise RuntimeError(f"an instance from before could not be set up: {err[:160]}")
    world.git(old, "add", "-A")
    world.git(old, "commit", "-q", "-m", f"instance: set up\n\nSkill: centered-setup\n\n{NAMES}")
    world.git(old, "push", "-q", "origin", "session/old")
    world.git(kept, "symbolic-ref", "HEAD", "refs/heads/session/old")
    later = world.place("a-later-place", kept)
    world.git(later, "checkout", "-q", "-b", "main")
    world.save(later, "oak", "Oak")
    world.git(later, "push", "-q", "origin", "main")
    world.save(old, "elm", "Elm")
    world.git(old, "push", "-q", "origin", "session/old")
    world.git(old, "fetch", "-q", "origin", "+refs/heads/*:refs/remotes/origin/*")
    found = world.off_main(old)
    expect(len(found) == 1 and found[0].get("commits") == 1,
           f"an instance split before: the checkup does not find what is on the old branch and not on main: {found}")

    pulled = world.sync(old, "pull")
    there = world.branches(kept)
    expect(pulled.get("other_branch") == "main" and pulled.get("pushed") is True and world.has(old, "oak")
           and there.get("main") == world.git(old, "rev-parse", "HEAD", ok=False) and not world.off_main(old),
           f"an instance split before: the place on the old branch did not bring main in and send all of it there: "
           f"{pulled}")
    new = world.place("a-new-place", kept)
    world.sync(new, "pull")
    expect(world.git(new, "symbolic-ref", "--short", "HEAD", ok=False) == "session/old"
           and world.has(new, "oak") and world.has(new, "elm"),
           "an instance split before: a place cloned from the branch the repository starts from does not get "
           "what main has")
    world.save(new, "ash", "Ash")
    sent = world.sync(new, "push")
    there = world.branches(kept)
    expect(sent.get("pushed") is True and there.get("main") == world.git(new, "rev-parse", "HEAD", ok=False)
           and there.get("session/old") != there.get("main"),
           f"an instance split before: a place on the old branch does not send to main: {sent}")
    # Some remotes would let the branch they start from be removed. It stays all the same.
    world.git(kept, "config", "receive.denyDeleteCurrent", "ignore")
    pulled = world.sync(later, "pull")
    expect("session/old" in world.branches(kept) and "tidied" not in pulled and world.has(later, "ash"),
           f"an instance split before: the branch its repository starts from was removed, though main holds all of it: "
           f"{pulled}")


def elsewhere(world: World) -> None:
    """A remote that starts from a branch of another name, and remotes
    with nothing in them: one that says which branch it starts from, and
    two that do not, away from GitHub and on it."""
    kept = world.kept("elsewhere", "our-records", first="trunk")
    home = world.place("on-trunk", kept)
    world.git(home, "symbolic-ref", "HEAD", "refs/heads/trunk")
    code, said, err = world.run(SETUP, home, "start", *BESIDE)
    expect(code == 0 and (said.get("sent") or {}).get("pushed") is True and sorted(world.branches(kept)) == ["trunk"],
           f"a remote that starts from trunk: setup did not send to trunk alone: {said.get('sent')} {err[:120]}")
    visitor = world.place("a-session", kept, "session/fourth")
    world.save(visitor, "aloe", "Aloe")
    sent = world.sync(visitor, "push")
    there = world.branches(kept)
    expect(sent.get("other_branch") == "trunk" and sent.get("pushed") is True and sorted(there) == ["trunk"]
           and there.get("trunk") == world.git(visitor, "rev-parse", "HEAD", ok=False),
           f"a remote that starts from trunk: a place on another branch did not send to trunk, or a main was "
           f"made beside it: {sent} {sorted(there)}")
    # The checkup goes by that branch too, where a place could only send to its own.
    hook = kept / "hooks" / "pre-receive"
    hook.parent.mkdir(exist_ok=True)
    hook.write_text(REFUSE_MAIN.replace("refs/heads/main", "refs/heads/trunk"), encoding="utf-8")
    hook.chmod(0o755)
    world.save(visitor, "agave", "Agave")
    sent = world.sync(visitor, "push")
    found = world.off_main(visitor)
    hook.unlink()
    expect(sent.get("waiting_for_main") == 1 and len(found) == 1 and found[0].get("main") == "trunk"
           and found[0].get("commits") == 1,
           f"a remote that starts from trunk: the checkup does not find what waits beside trunk: {sent} {found}")

    kept = world.kept("elsewhere", "a-drive", first="trunk")
    home = world.place("asked-first", kept, "session/fifth")
    code, said, err = world.run(SETUP, home, "start", *BESIDE)
    sent = said.get("sent") or {}
    expect(code == 0 and sent == {"branch": "session/fifth", "other_branch": "trunk", "pushed": True}
           and world.branches(kept) == {"trunk": world.git(home, "rev-parse", "HEAD", ok=False)},
           f"an empty remote that says it starts from trunk: the first send did not make trunk alone, from a "
           f"place on another branch: {sent} {sorted(world.branches(kept))} {err[:120]}")
    expect(world.git(kept, "rev-parse", "--verify", "--quiet", "HEAD", ok=False) != "",
           "an empty remote that says it starts from trunk: after the first send it starts from nothing")

    kept = world.kept("elsewhere", "an-old-drive", first="trunk", says=False)
    home = world.place("begun-here", kept)
    world.git(home, "symbolic-ref", "HEAD", "refs/heads/master")
    code, said, _ = world.run(SETUP, home, "start", *BESIDE)
    expect(code == 0 and said.get("branch") == "master" and sorted(world.branches(kept)) == ["master"],
           f"an empty remote that is not on GitHub and does not say where it starts: the first send was not "
           f"this place's own branch: {sorted(world.branches(kept))}")

    kept = world.kept("github", "says-nothing", first="master", says=False)
    home = world.place("by-its-address", kept, "session/sixth")
    code, said, _ = world.run(SETUP, home, "start", *BESIDE)
    expect(code == 0 and sorted(world.branches(kept)) == ["main"],
           f"an empty repository on GitHub that does not say where it starts: the first send did not make main "
           f"alone: {sorted(world.branches(kept))}")


def renamed(world: World) -> None:
    """A record, or the folder it is in, renamed in one place while another
    place does something to the same record or folder. Git can put such a
    file in one place only, and that is not a removal."""
    people, plants = "records/personhood/people", "records/interests/houseplants"
    kept, one = a_copy(world, "renamed")
    body = "---\nname: Sam\n---\n\n# Sam\n\n" + "".join(f"- A thing about Sam, number {n}.\n" for n in range(1, 12))
    world.write(one, f"{people}/sam.md", body, "people: Sam")
    for name in ("fern", "moss", "sage"):
        world.write(one, f"{plants}/plants/{name}.md", f"---\nname: {name}\n---\n\n# {name}\n\nOn the sill.\n",
                    f"houseplants: {name}")
    world.sync(one, "push")
    two = world.place("renamed-two", kept, "session/two")
    world.sync(two, "pull")

    # Each place gives one record a fuller name of its own, and adds a line to it.
    for place, name, line in ((one, "sam-jones", "- Loves walnut cake.\n"), (two, "samantha-jones", "- Has a dog.\n")):
        world.git(place, "mv", f"{people}/sam.md", f"{people}/{name}.md")
        (place / people / f"{name}.md").write_text(body.replace("name: Sam", f"name: {name}") + line, encoding="utf-8")
        world.git(place, "commit", "-q", "-am", f"people: a fuller name\n\nSkill: people\n\n{NAMES}")
    world.sync(one, "push")
    said = world.sync(two, "push")
    both = [f"{people}/sam-jones.md", f"{people}/samantha-jones.md"]
    held = {shown: (two / shown).read_text(encoding="utf-8") if (two / shown).is_file() else "" for shown in both}
    expect(sorted(said.get("kept_renamed", [])) == both and "stayed_removed" not in said and said.get("pushed") is True,
           f"a record renamed two ways: it is not kept under both names, and said so: {said}")
    expect("walnut cake" in held[both[0]] and "name: sam-jones" in held[both[0]] and "Has a dog" in held[both[1]]
           and "name: samantha-jones" in held[both[1]],
           "a record renamed two ways: each name does not hold what its own place committed")
    expect(not any(mark in text for text in held.values() for mark in ("<<<<<<<", ">>>>>>>")),
           "a record renamed two ways: a file was left holding git's conflict markers")
    expect(set(both) <= world.files(kept) and f"{people}/sam.md" not in world.files(kept)
           and world.git(two, "status", "--porcelain") == "",
           "a record renamed two ways: both names did not reach the main branch, or the place was left unsettled")

    # One place renames a folder, and the other keeps a new record in it under
    # its old name. First the place that added brings the two together, then,
    # with another folder name, the place that renamed.
    world.sync(one, "pull")
    for renamer, adder, old, new, plant in ((one, two, "houseplants", "plants", "ivy"), (two, one, "plants", "green", "orchid")):
        world.git(renamer, "mv", f"records/interests/{old}", f"records/interests/{new}")
        world.git(renamer, "commit", "-q", "-m", f"plants: another name for the folder\n\nSkill: plain-text-records\n\n{NAMES}")
        world.write(adder, f"records/interests/{old}/plants/{plant}.md", f"---\nname: {plant}\n---\n\n# {plant}\n",
                    f"houseplants: {plant}")
        first, last = (renamer, adder) if plant == "ivy" else (adder, renamer)
        world.sync(first, "push")
        said = world.sync(last, "push")
        now = f"records/interests/{new}/plants/{plant}.md"
        expect(said.get("kept_renamed") == [now] and "stayed_removed" not in said and (last / now).is_file()
               and f"name: {plant}" in (last / now).read_text(encoding="utf-8"),
               f"a record added to a folder the other place renamed ({plant}): it is not kept in the folder's new "
               f"place: {said}")
        expect({now, f"records/interests/{new}/plants/fern.md"} <= world.files(kept)
               and not any(shown.startswith(f"records/interests/{old}/") for shown in world.files(kept)),
               f"a record added to a folder the other place renamed ({plant}): the main branch does not hold the "
               "folder under its new name, with the new record in it")
        world.sync(first, "pull")

    # A removal still stands against a change, and against a rename.
    world.git(one, "rm", "-q", "records/interests/green/plants/fern.md")
    world.git(one, "commit", "-q", "-m", f"houseplants: the fern is gone\n\nSkill: plain-text-records\n\n{NAMES}")
    world.git(one, "rm", "-q", "records/interests/green/plants/moss.md")
    world.git(one, "commit", "-q", "-m", f"houseplants: the moss is gone\n\nSkill: plain-text-records\n\n{NAMES}")
    world.write(two, "records/interests/green/plants/fern.md", "---\nname: fern\n---\n\n# fern\n\nRepotted.\n",
                "houseplants: the fern is repotted")
    world.git(two, "mv", "records/interests/green/plants/moss.md", "records/interests/green/plants/cushion-moss.md")
    world.git(two, "commit", "-q", "-m", f"houseplants: the moss by its name\n\nSkill: plain-text-records\n\n{NAMES}")
    world.sync(one, "push")
    said = world.sync(two, "push")
    gone = ["records/interests/green/plants/cushion-moss.md", "records/interests/green/plants/fern.md"]
    expect(sorted(said.get("stayed_removed", [])) == gone and "kept_renamed" not in said
           and not any((two / shown).exists() for shown in gone) and not set(gone) & world.files(kept),
           f"a record one place removed and the other changed or renamed: it did not stay removed: {said}")


MOVES_ON = """#!/bin/sh
# Stands for a place that sends more to its own branch at the very moment
# another place sends to main: once main has moved, so has that branch.
while read old new ref; do
  if [ "$ref" = "refs/heads/main" ] && git rev-parse -q --verify refs/held/more >/dev/null; then
    git update-ref refs/heads/session/one "$(git rev-parse refs/held/more)"
    git update-ref -d refs/held/more
  fi
done
"""


def tidied(world: World) -> None:
    """A branch that waited beside the main branch is removed from where the
    instance is kept once the main branch holds all of it: left there, every
    place would go on bringing it in, whatever became of its history since."""
    kept, one = a_copy(world, "tidied")
    laptop = world.place("tidied-laptop", kept)
    # A setting of the person's own for git, which hides what a first commit changed.
    world.git(laptop, "config", "log.showRoot", "false")
    world.sync(laptop, "pull")

    # A place that may send only to its own branch keeps a record of someone.
    world.refuses_main(kept)
    alex = "records/personhood/people/alex-kim.md"
    world.write(one, alex, "---\nname: Alex Kim\n---\n\n# Alex Kim\n", "people: Alex")
    said = world.sync(one, "push")
    expect(said.get("waiting_for_main") == 1 and "session/one" in world.branches(kept) and "tidied" not in said,
           f"a branch that waits: {said}")
    world.refuses_main(kept, False)

    # A place that may send to main brings it in, sends it there, and removes the branch that waited.
    before = world.git(laptop, "rev-parse", "HEAD")
    said = world.sync(laptop, "pull")
    head = world.git(laptop, "rev-parse", "HEAD")
    expect(said.get("also_from") == ["session/one"] and said.get("pushed") is True
           and said.get("tidied") == ["session/one"] and world.branches(kept) == {"main": head}
           and alex in world.files(kept) and world.git(laptop, "for-each-ref", "refs/remotes/origin/session") == "",
           f"a branch that waited, once main holds all of it: it was not removed from where the instance is kept: {said} "
           f"{sorted(world.branches(kept))}")

    # The main branch is put back to where it was before, by hand. The branch that waited is gone from where the
    # instance is kept, so this place does not bring it in a second time.
    world.git(laptop, "reset", "-q", "--hard", before)
    world.git(laptop, "push", "-q", "--force", "origin", "HEAD:refs/heads/main")
    said = world.sync(laptop, "pull")
    expect(not (laptop / alex).exists() and alex not in world.files(kept) and "also_from" not in said
           and world.branches(kept) == {"main": before},
           f"a branch that was removed once main held it: it was brought in again: {said}")
    world.sync(one, "pull")

    # A branch that is sent more while this place looks is left as it is: only what was seen is removed.
    world.sync(one, "pull")
    world.refuses_main(kept)
    world.save(one, "fern", "Fern")
    world.sync(one, "push")
    more = world.save(one, "moss", "Moss")
    world.git(one, "push", "-q", "origin", "HEAD:refs/held/more")
    world.refuses_main(kept, False)
    hook = kept / "hooks" / "post-receive"
    hook.write_text(MOVES_ON, encoding="utf-8")
    hook.chmod(0o755)
    said = world.sync(laptop, "pull")
    hook.unlink()
    expect(said.get("also_from") == ["session/one"] and said.get("pushed") is True and "tidied" not in said
           and world.branches(kept).get("session/one") == more and world.has(laptop, "fern")
           and not world.has(laptop, "moss"),
           f"a branch sent more while another place looked: it was removed, or not left as it was: {said}")
    said = world.sync(laptop, "pull")
    expect(said.get("tidied") == ["session/one"] and world.has(laptop, "moss")
           and world.branches(kept) == {"main": world.git(laptop, "rev-parse", "HEAD")},
           f"a branch sent more while another place looked: the next look did not bring the rest in and remove it: "
           f"{said}")

    # The repository is made again under the same address, with nothing in it: the instance is sent there again.
    again = world.place("tidied-again", kept)
    world.sync(again, "pull")
    shutil.rmtree(kept)
    world.git(world.base, "init", "-q", "--bare", "-b", "main", str(kept))
    world.save(again, "thyme", "Thyme")
    said = world.sync(again, "push")
    expect(said.get("pushed") is True and world.branches(kept) == {"main": world.git(again, "rev-parse", "HEAD")},
           f"a repository made again with nothing in it: the instance was not sent there again: {said}")
    for place in (laptop, one):
        world.git(place, "fetch", "-q", "--prune", "origin", "+refs/heads/*:refs/remotes/origin/*")
        world.sync(place, "pull")

    # A place the remote will not take main from removes nothing: not its own branch, and not another
    # that main already holds all of.
    world.sync(one, "pull")
    world.git(laptop, "push", "-q", "origin", "HEAD:refs/heads/session/held-already")
    world.refuses_main(kept)
    world.save(one, "sage", "Sage")
    said = world.sync(one, "push")
    said = world.sync(one, "pull")
    expect("tidied" not in said and {"session/one", "session/held-already"} <= set(world.branches(kept)),
           f"a place the remote will not take main from: it removed a branch from where the instance is kept: {said}")
    world.refuses_main(kept, False)


HOLDS_THE_INDEX = """#!/bin/sh
# Stands for another program that holds git's index for a moment, just while
# two places are being merged: git then says it failed, and has merged nothing.
for word in "$@"; do
  if [ "$word" = "--no-commit" ]; then
    lock="$(REAL_GIT rev-parse --absolute-git-dir)/index.lock"
    : > "$lock"
    REAL_GIT "$@"
    code=$?
    rm -f "$lock"
    exit $code
  fi
done
exec REAL_GIT "$@"
"""


def hard_to_join(world: World) -> None:
    """Bringing two places together where git itself is in trouble, or has
    been told to behave in a way of the person's own."""
    people, plants = "records/personhood/people", "records/interests/houseplants/plants"
    kept, one = a_copy(world, "hard")
    body = "---\nname: Sam\n---\n\n# Sam\n\n" + "".join(f"- A thing about Sam, number {n}.\n" for n in range(1, 12))
    world.write(one, f"{people}/sam.md", body, "people: Sam")
    world.write(one, f"{plants}/fern.md", "---\nname: fern\n---\n\n# fern\n\nOn the sill.\n", "houseplants: fern")
    world.write(one, "records/personhood/log/2026-12.jsonl", '{"at": "2026-12-01", "did": "set up"}\n', "log: set up")
    world.sync(one, "push")
    two = world.place("hard-two", kept, "session/two")
    world.sync(two, "pull")

    # Git cannot write its index, as when another program holds it: nothing is merged, and no merge is left under way.
    world.save(one, "moss", "Moss")
    world.sync(one, "push")
    mine = world.save(two, "sage", "Sage")
    lock = two.parent / ".git" / "index.lock"
    lock.write_text("", encoding="utf-8")
    code, said, err = world.run(SYNC, two, "pull")
    left = (two.parent / ".git" / "MERGE_HEAD").exists()
    lock.unlink()
    expect(code == 2 and not said and not left and world.git(two, "rev-parse", "HEAD") == mine
           and world.has(one, "moss") and f"{plants}/moss.md" in world.files(kept),
           f"git could not write its index: a merge was left under way, or something was made of it: {code} {said} "
           f"{err[:120]}")
    said = world.sync(two, "pull")
    expect(said.get("merged") is True and said.get("pushed") is True and world.has(two, "moss")
           and world.has(two, "sage") and {f"{plants}/moss.md", f"{plants}/sage.md"} <= world.files(kept),
           f"git could not write its index: once it can, the two places were not brought together whole: {said}")

    # Another program holds git's index only for the moment the two are merged. Git then says it failed and has
    # merged nothing, and by the time of the commit nothing stands in its way: nothing is made of that either.
    world.sync(one, "pull")
    world.save(one, "rue", "Rue")
    world.sync(one, "push")
    mine = world.save(two, "mint", "Mint")
    wrapper = world.base / "bin" / "git"
    wrapper.write_text(HOLDS_THE_INDEX.replace("REAL_GIT", shutil.which("git", path=world.env["PATH"]) or "git"),
                       encoding="utf-8")
    wrapper.chmod(0o755)
    code, said, err = world.run(SYNC, two, "pull")
    wrapper.unlink()
    expect(code == 2 and not said and world.git(two, "rev-parse", "HEAD") == mine
           and not (two.parent / ".git" / "MERGE_HEAD").exists() and f"{plants}/rue.md" in world.files(kept),
           f"git's index held for a moment while two places were merged: something was made of a merge git did "
           f"not make: {code} {said} {err[:120]}")
    said = world.sync(two, "pull")
    expect(said.get("merged") is True and world.has(two, "rue") and world.has(two, "mint")
           and {f"{plants}/rue.md", f"{plants}/mint.md"} <= world.files(kept),
           f"git's index held for a moment: afterwards the two places were not brought together whole: {said}")

    # A merge left half done by a run that was stopped is put back, and not concluded with this place's files alone.
    world.sync(one, "pull")
    world.save(one, "thyme", "Thyme")
    world.sync(one, "push")
    world.save(two, "sorrel", "Sorrel")
    world.git(two, "fetch", "-q", "origin", "+refs/heads/*:refs/remotes/origin/*")
    world.git(two, "merge", "--no-commit", "--no-ff", "refs/remotes/origin/main")
    world.git(two, "reset", "-q", "--hard", "HEAD")
    (two.parent / ".git" / "MERGE_HEAD").write_text(world.git(two, "rev-parse", "refs/remotes/origin/main") + "\n",
                                                     encoding="utf-8")
    said = world.sync(two, "push")
    expect(said.get("merged") is True and world.has(two, "thyme") and world.has(two, "sorrel")
           and {f"{plants}/thyme.md", f"{plants}/sorrel.md"} <= world.files(kept),
           f"a merge that a stopped run left half done: it was concluded with one place's files, or not put back: "
           f"{said}")

    # One place renames a folder, the other renames a record in it, and both change one of its lines.
    # Each record holds lines of the person's own that look like the ones git puts between two versions: an
    # underlined heading, and a row of a table with nothing in it yet. Each is kept as its own place committed it.
    world.sync(one, "pull")
    world.git(one, "mv", people, "records/personhood/folks")
    (one / "records/personhood/folks/sam.md").write_text(
        body.replace("name: Sam", "name: Sam of the folks") + "\nSam of the folks\n================\n", encoding="utf-8")
    world.git(one, "commit", "-q", "-am", f"people: another name for the folder\n\nSkill: people\n\n{NAMES}")
    world.git(two, "mv", f"{people}/sam.md", f"{people}/sam-jones.md")
    (two / people / "sam-jones.md").write_text(
        body.replace("name: Sam", "name: Sam Jones") + "\nSam Jones\n=========\n\n|a|b|c|d|e|f|g|\n||||||||\n",
        encoding="utf-8")
    world.git(two, "commit", "-q", "-am", f"people: a fuller name\n\nSkill: people\n\n{NAMES}")
    theirs = world.git(one, "rev-parse", "HEAD:./records/personhood/folks/sam.md")
    mine = world.git(two, "rev-parse", f"HEAD:./{people}/sam-jones.md")
    world.sync(one, "push")
    said = world.sync(two, "push")
    held = {shown: world.held(kept, shown) for shown in world.files(kept) if "/sam" in shown}
    expect(held and not any(mark in text for text in held.values() for mark in ("<<<<<<<", ">>>>>>>"))
           and any("Sam Jones" in text for text in held.values())
           and any("Sam of the folks" in text for text in held.values()),
           f"a folder renamed in one place and a record in the other: a record went to main holding git's "
           f"markers, or one place's version is in neither file: {sorted(held)} {said}")
    expect(world.blob(kept, "records/personhood/folks/sam.md") == theirs
           and world.blob(kept, "records/personhood/folks/sam-jones.md") == mine,
           f"a folder renamed in one place and a record in the other: a record is not as its own place committed "
           f"it, where it holds lines of the person's own that look like git's: {sorted(held)} {said}")

    # A setting of the person's own has git put unsaved changes away around a merge. Unsaved work stays as it is.
    world.sync(one, "pull")
    world.write(one, f"{plants}/fern.md", "---\nname: fern\n---\n\n# fern\n\nRepotted.\n", "houseplants: fern repotted")
    world.sync(one, "push")
    world.git(two, "config", "merge.autoStash", "true")
    unsaved = "---\nname: fern\n---\n\n# fern\n\nHalf a thought, not saved yet.\n"
    (two / plants / "fern.md").write_text(unsaved, encoding="utf-8")
    head = world.git(two, "rev-parse", "HEAD")
    said = world.sync(two, "pull")
    expect(said.get("uncommitted") == [f"{plants}/fern.md"] and "pulled" not in said
           and (two / plants / "fern.md").read_text(encoding="utf-8") == unsaved
           and world.git(two, "rev-parse", "HEAD") == head,
           f"unsaved work in a file the other place changed, with git told to put it away: it was touched: {said}")
    world.git(two, "checkout", "-q", "--", f"{plants}/fern.md")
    world.sync(two, "pull")

    # A folder here that is not committed, where the other place saved a file: listed, and nothing else done.
    world.write(one, "records/interests/birds", "A page that became a folder elsewhere.\n", "birds: a page")
    world.sync(one, "push")
    (two / "records/interests/birds").mkdir(parents=True)
    (two / "records/interests/birds/wren.md").write_text("# Wren\n", encoding="utf-8")
    world.save(two, "ivy", "Ivy")
    code, said, err = world.run(SYNC, two, "pull")
    expect(code == 0 and said.get("uncommitted") and (two / "records/interests/birds/wren.md").is_file(),
           f"a folder that is not committed, where the other place saved a file: not listed as in the way: {code} "
           f"{said} {err[:120]}")
    shutil.rmtree(two / "records/interests/birds")
    world.sync(two, "pull")

    # Both places add a line to one log: every line from both is kept.
    for place, line in ((one, '{"at": "2026-12-20", "did": "watered the fern"}\n'),
                        (two, '{"at": "2026-12-21", "did": "walked by the river"}\n')):
        world.sync(place, "pull")
    for place, line in ((one, '{"at": "2026-12-20", "did": "watered the fern"}\n'),
                        (two, '{"at": "2026-12-21", "did": "walked by the river"}\n')):
        log = place / "records/personhood/log/2026-12.jsonl"
        log.write_text(log.read_text(encoding="utf-8") + line, encoding="utf-8")
        world.git(place, "commit", "-q", "-am", f"log: a line\n\nSkill: plain-text-records\n\n{NAMES}")
    world.sync(one, "push")
    said = world.sync(two, "push")
    log = world.held(kept, "records/personhood/log/2026-12.jsonl")
    expect(said.get("joined") == ["records/personhood/log/2026-12.jsonl"] and "watered the fern" in log
           and "walked by the river" in log and "set up" in log and "<<<<<<<" not in log,
           f"a line added to one log in each place: not every line from both is kept: {said}")

    # A hook of the person's own that says no to every commit does not stop two places being brought together.
    world.sync(one, "pull")
    world.save(one, "basil", "Basil")
    world.sync(one, "push")
    world.save(two, "chive", "Chive")
    hook = two.parent / ".git" / "hooks" / "commit-msg"
    hook.write_text("#!/bin/sh\necho 'not like that' >&2\nexit 1\n", encoding="utf-8")
    hook.chmod(0o755)
    said = world.sync(two, "push")
    hook.unlink()
    expect(said.get("merged") is True and said.get("pushed") is True and world.has(two, "basil"),
           f"a hook of the person's own that says no: the two places were not brought together: {said}")

    # Something the script cannot read ends in one plain line, never in a traceback.
    centered_hook = two.parent / ".git" / "hooks" / "pre-commit"
    kept_hook = centered_hook.read_bytes()
    centered_hook.write_bytes(kept_hook + b"# caf\xe9\n")
    code, said, err = world.run(SYNC, two, "pull")
    centered_hook.write_bytes(kept_hook)
    expect(code == 2 and not said and "Traceback" not in err and len(err.splitlines()) == 1,
           f"a file the script cannot read: it ended with {code} and said: {err[:200]}")

    # A place that holds only the latest of the history, and is then given a later commit that does not join up
    # with what it holds, fetches the rest before it takes the two for histories that never met.
    world.sync(one, "pull")
    thin = world.base / "hard-thin" / C
    world.git(world.base, "clone", "-q", "--depth", "1", f"file://{kept}", str(thin.parent))
    world.sync(thin, "pull")
    world.save(thin, "dill", "Dill")
    world.save(one, "fennel", "Fennel")
    world.save(one, "lovage", "Lovage")
    world.sync(one, "push")
    world.git(thin, "fetch", "-q", "--depth=1", "origin", "main")
    said = world.sync(thin, "pull")
    expect(said.get("merged") is True and said.get("pushed") is True and world.has(thin, "lovage")
           and f"{plants}/dill.md" in world.files(kept),
           f"a place with only the latest of the history: it was not brought together with the rest: {said}")

    # What a place's own branch holds where the instance is kept is brought in by the next conversation there.
    world.refuses_main(kept)
    world.sync(one, "pull")
    world.save(one, "yarrow", "Yarrow")
    world.sync(one, "push")
    again = world.place("hard-one-again", kept, "session/one")
    said = world.sync(again, "pull")
    expect(world.has(again, "yarrow") and said.get("pulled"),
           f"a second conversation on a place's own branch: it lacks what the first one saved there: {said}")
    world.refuses_main(kept, False)


SPEAKS_ANOTHER_LANGUAGE = """#!/bin/sh
# Stands for a git that speaks another language, unless it is asked for its
# own words: what it says of a merge is then not what anyone goes by.
for word in "$@"; do
  if [ "$word" = "merge" ] && [ "$LC_ALL" != "C" ]; then
    out=$(mktemp) && err=$(mktemp) || exit 1
    REAL_GIT "$@" > "$out" 2> "$err"
    code=$?
    sed 's/CONFLICT/KONFLIKT/' "$out"
    sed 's/would be overwritten by merge/wuerde ueberschrieben/' "$err" >&2
    rm -f "$out" "$err"
    exit $code
  fi
done
exec REAL_GIT "$@"
"""
HOLDS_WHILE_ANOTHER_SAVES = """#!/bin/sh
# Stands for another program that holds git's index just as this place is
# brought up to what was made of the two, and has staged a record of its own
# by the time it lets go.
for word in "$@"; do
  if [ "$word" = "--ff-only" ]; then
    lock="$(REAL_GIT rev-parse --absolute-git-dir)/index.lock"
    : > "$lock"
    REAL_GIT "$@"
    code=$?
    rm -f "$lock"
    REAL_GIT add -- records/personhood/people/alex-kim.md
    exit $code
  fi
done
exec REAL_GIT "$@"
"""
STOPS_WHILE_ANOTHER_SAVES = """#!/bin/sh
# Stands for a git that could not begin a merge at all, and for another
# program that has staged a record in this place meanwhile.
for word in "$@"; do
  if [ "$word" = "--no-commit" ]; then
    (cd "$(REAL_GIT rev-parse --git-common-dir)/../.centered" && REAL_GIT add -- records/personhood/people/alex-kim.md)
    echo "fatal: Unable to create '.git/index.lock': File exists." >&2
    exit 128
  fi
done
exec REAL_GIT "$@"
"""
ANOTHER_SAVES = """#!/bin/sh
# Stands for another program that stages a record in this place while two
# places are merged, and is done before the end of it.
for word in "$@"; do
  if [ "$word" = "--no-commit" ]; then
    (cd "$(REAL_GIT rev-parse --git-common-dir)/../.centered" && REAL_GIT add -- records/personhood/people/alex-kim.md)
  fi
done
exec REAL_GIT "$@"
"""
ENDED_WHILE_MERGING = """#!/bin/sh
# Stands for the app, or a time limit, that ends a run just as git has
# merged two places: the program that asked git for it is stopped at once.
for word in "$@"; do
  if [ "$word" = "--no-commit" ]; then
    REAL_GIT "$@"
    kill -9 "$PPID"
    exit 1
  fi
done
exec REAL_GIT "$@"
"""
STOPS_PART_WAY = """#!/bin/sh
# Stands for a git that can write some files here and not the next one, as
# where another program holds a file open: it writes two of them, one of them
# new, and gives up.
for word in "$@"; do
  if [ "$word" = "--ff-only" ]; then
    for goal in "$@"; do :; done
    for name in fern rue; do
      REAL_GIT show "$goal:./records/interests/houseplants/plants/$name.md" \
        > "records/interests/houseplants/plants/$name.md"
    done
    echo "error: unable to create file records/interests/houseplants/plants/sage.md: Permission denied" >&2
    exit 1
  fi
done
exec REAL_GIT "$@"
"""
CANNOT_DEEPEN = """#!/bin/sh
# Stands for a remote that will not give the rest of a history to a place
# that holds only the latest of it.
for word in "$@"; do
  if [ "$word" = "--unshallow" ]; then
    echo "fatal: the remote end hung up unexpectedly" >&2
    exit 128
  fi
done
exec REAL_GIT "$@"
"""


def stand_in(world: World, text: str) -> Path:
    """Put a made-up git in front of the real one, for as long as the file is there."""
    wrapper = world.base / "bin" / "git"
    wrapper.write_text(text.replace("REAL_GIT", shutil.which("git", path=world.env["PATH"]) or "git"),
                       encoding="utf-8")
    wrapper.chmod(0o755)
    return wrapper


def another_project(world: World, kept: Path, name: str) -> None:
    """Make a repository anew where an instance was kept, with a project of another kind in it."""
    shutil.rmtree(kept)
    world.git(world.base, "init", "-q", "--bare", "-b", "main", str(kept))
    seed = world.base / name
    seed.mkdir()
    world.git(seed, "init", "-q", "-b", "main")
    (seed / "README.md").write_text("# Something else\n", encoding="utf-8")
    (seed / "plan.md").write_text("# A plan of its own\n", encoding="utf-8")
    world.git(seed, "add", "-A")
    world.git(seed, "commit", "-q", "-m", "A project")
    world.git(seed, "push", "-q", str(kept), "main")


def left_by_git(world: World) -> None:
    """What git's own merge leaves behind, read rightly: a merge it made and
    found something odd in, one it did not make, and one it gave up."""
    people, plants = "records/personhood/people", "records/interests/houseplants/plants"
    garden, music = "records/interests/garden", "records/interests/music"
    kept, one = a_copy(world, "left")
    for name in ("fern", "moss"):
        world.save(one, name, name.capitalize())
    world.write(one, f"{music}/nocturne.md", "# Nocturne\n\nSlowly.\n", "music: a nocturne")
    world.write(one, f"{music}/arabesque.md", "# Arabesque\n\nLightly.\n", "music: an arabesque")
    world.write(one, "records/interests/reading/notes.md", "# Notes\n\nA page kept for later.\n", "reading: notes")
    world.sync(one, "push")
    two = world.place("left-two", kept, "session/two")
    world.sync(two, "pull")

    def under_way(folder: Path) -> bool:
        return world.git(folder, "rev-parse", "--verify", "--quiet", "MERGE_HEAD", ok=False) != ""

    # One place sorts a folder into two, and the other saves a record in the folder as it was. Git cannot tell
    # where the record belongs, says so, and leaves nothing to settle: it has kept everything from both. That is
    # concluded, also by a git that says it in another language.
    for name, to in (("fern", "ferns"), ("moss", "mosses")):
        (one / garden / to).mkdir(parents=True)
        world.git(one, "mv", f"{plants}/{name}.md", f"{garden}/{to}/{name}.md")
    world.git(one, "commit", "-q", "-m", f"houseplants: sorted in two\n\nSkill: plain-text-records\n\n{NAMES}")
    world.sync(one, "push")
    world.save(two, "sage", "Sage")
    wrapper = stand_in(world, SPEAKS_ANOTHER_LANGUAGE)
    code, said, err = world.run(SYNC, two, "push")
    wrapper.unlink()
    held = world.files(kept)
    expect(code == 0 and said.get("merged") is True and said.get("pushed") is True and not under_way(two)
           and {f"{garden}/ferns/fern.md", f"{garden}/mosses/moss.md"} <= held
           and any(shown.endswith("/sage.md") for shown in held),
           f"a folder sorted into two in one place, and a record saved in it in the other: the two were not "
           f"brought together: {code} {said} {err[:160]}")
    code, said, err = world.run(SYNC, two, "pull")
    expect(code == 0 and "merged" not in said and "pulled" not in said,
           f"a folder sorted into two: the next look found something to do again: {code} {said} {err[:160]}")

    # Another program holds git's index just when this place is to change, or git could not merge at all, and that
    # program has staged a record of its own meanwhile. What it staged stays staged, and nothing is made of the rest.
    world.sync(one, "pull")
    world.write(one, f"{garden}/rue.md", "# Rue\n", "garden: rue")
    world.sync(one, "push")
    mine = world.write(two, f"{garden}/mint.md", "# Mint\n", "garden: mint")
    new = two / people / "alex-kim.md"
    new.parent.mkdir(parents=True, exist_ok=True)
    new.write_text("---\nname: Alex Kim\n---\n\n# Alex Kim\n", encoding="utf-8")
    for stands_for, text in (("holds git's index as this place is brought up", HOLDS_WHILE_ANOTHER_SAVES),
                             ("was at work, and the merge could not begin", STOPS_WHILE_ANOTHER_SAVES)):
        wrapper = stand_in(world, text)
        code, said, err = world.run(SYNC, two, "pull")
        wrapper.unlink()
        expect(code == 2 and not said and not under_way(two) and world.git(two, "rev-parse", "HEAD") == mine
               and new.is_file() and world.git(two, "status", "--porcelain") == f"A  {C}/{people}/alex-kim.md",
               f"another program {stands_for}, and staged a record meanwhile: the record it staged was taken "
               f"away, or something was made of the merge: {code} {said} {err[:160]} "
               f"{world.git(two, 'status', '--porcelain')!r}")
        world.git(two, "rm", "-q", "--cached", "--", f"{people}/alex-kim.md", ok=False)
    # Where it is done in time, the two are brought together, and what it staged is still its own to commit.
    wrapper = stand_in(world, ANOTHER_SAVES)
    said = world.sync(two, "pull")
    wrapper.unlink()
    expect(said.get("merged") is True and (two / garden / "rue.md").is_file()
           and {f"{garden}/rue.md", f"{garden}/mint.md"} <= world.files(kept)
           and f"{people}/alex-kim.md" not in world.files(kept)
           and world.git(two, "status", "--porcelain") == f"A  {C}/{people}/alex-kim.md",
           f"another program staged a record while two places were merged: they were not brought together, or what it "
           f"staged went with them: {said} {world.git(two, 'status', '--porcelain')!r}")
    world.git(two, "commit", "-q", "-m", f"people: Alex Kim\n\nSkill: people\n\n{NAMES}")
    said = world.sync(two, "push")
    expect(said.get("pushed") is True and f"{people}/alex-kim.md" in world.files(kept),
           f"a record another program staged, and has committed since: it was not sent: {said}")

    # A record whose own lines look like the ones git puts between two versions, saved in a folder the other
    # place renamed. Git has put nothing of its own in it, and it is kept byte for byte. The place that wrote it
    # also gave another page that very file name elsewhere, which is not taken for it.
    world.sync(one, "pull")
    world.git(two, "mv", music, "records/interests/piano")
    world.git(two, "commit", "-q", "-m", f"music: another name for the folder\n\nSkill: plain-text-records\n\n{NAMES}")
    marked = ("# Practice\n\n<<<<<<<<<<<< louder through bar 4\nCount aloud.\n============\n"
              ">>>>>>>>>>>> softer to the end of bar 8\n\nNext lesson is on Thursday.\n")
    world.write(one, f"{music}/practice.md", marked, "music: practice")
    world.git(one, "mv", "records/interests/reading/notes.md", "records/interests/reading/practice.md")
    world.git(one, "commit", "-q", "-m", f"reading: another name for the notes\n\nSkill: plain-text-records\n\n{NAMES}")
    wrote = world.git(one, "rev-parse", f"HEAD:./{music}/practice.md")
    world.sync(one, "push")
    said = world.sync(two, "push")
    expect(said.get("merged") is True
           and world.blob(kept, "records/interests/piano/practice.md") == wrote
           and (two / "records/interests/piano/practice.md").read_text(encoding="utf-8") == marked,
           f"a record with lines of its own that look like git's, saved in a folder the other place renamed: it "
           f"is not kept as it was written: {said}")

    # Git gives a merge up for a reason of its own: the other place saved a record under a name this place cannot
    # write. That ends the run with git's words. It is not put down to files that are not committed here, though
    # there is one, and neither that file nor anything else is touched.
    kept, one = a_copy(world, "gave-up")
    world.save(one, "fern", "Fern")
    world.sync(one, "push")
    two = world.place("gave-up-two", kept, "session/two")
    three = world.place("gave-up-three", kept, "session/three")
    for place in (two, three):
        world.sync(place, "pull")
    long = "records/interests/" + "a-very-long-name-for-a-record-" * 10 + ".md"
    world.git(one, "update-index", "--add", "--cacheinfo",
              f"100644,{world.git(one, 'rev-parse', 'HEAD:./settings.md')},{C}/{long}")
    world.git(one, "commit", "-q", "-m", f"interests: a long name\n\nSkill: plain-text-records\n\n{NAMES}")
    world.git(one, "push", "-q", "origin", "HEAD:refs/heads/main")
    mine = world.save(two, "sage", "Sage")
    (two / "a-note-of-mine.md").write_text("Not for anyone else.\n", encoding="utf-8")
    (three / "a-note-of-mine.md").write_text("Not for anyone else.\n", encoding="utf-8")
    for place, was, how in ((two, mine, "bring the two together"),
                            (three, world.git(three, "rev-parse", "HEAD"), "move up")):
        code, said, err = world.run(SYNC, place, "pull")
        expect(code == 2 and not said and "git merge" in err and "Traceback" not in err and not under_way(place)
               and world.git(place, "rev-parse", "HEAD") == was and (place / "a-note-of-mine.md").is_file(),
               f"git could not {how} for a reason of its own: the run did not end with git's words, or put it "
               f"down to files that are not committed: {code} {said} {err[:160]}")

    # A place that holds only the latest of the history, where the repository now holds another project. It
    # fetched all there is and the two still never met: that is said as it is for any other place. Only where
    # the rest could not be fetched is that what is said.
    for name, text, words in (("fetched", None, None), ("not-fetched", CANNOT_DEEPEN, "could not fetch the rest")):
        kept, one = a_copy(world, f"thin-{name}")
        world.save(one, "fern", "Fern")
        world.sync(one, "push")
        thin = world.base / f"thin-{name}-place" / C
        world.git(world.base, "clone", "-q", "--depth", "1", f"file://{kept}", str(thin.parent))
        world.sync(thin, "pull")
        world.save(thin, "dill", "Dill")
        another_project(world, kept, f"thin-{name}-project")
        there = world.branches(kept)
        wrapper = stand_in(world, text) if text else None
        code, said, err = world.run(SYNC, thin, "push")
        if wrapper:
            wrapper.unlink()
        told = code == 2 and not said and words in err if words else (code, said) == (0, ANOTHER_THERE)
        expect(told and world.branches(kept) == there and world.has(thin, "dill"),
               f"a place with only the latest of the history, and a repository that now holds another project "
               f"({name}): it was not told so: {code} {said} {err[:200]}")


class TwoPlaces:
    """Two places of one made-up instance that both have a short record of each of some people, and what can become of
    one there, each in a commit of its own, as an assistant makes it."""

    people = "records/personhood/people"

    def __init__(self, world: World, name: str, known: dict[str, str]) -> None:
        self.world = world
        self.kept, self.one = a_copy(world, name)
        for each, called in known.items():
            self.keep(self.one, each, called)
        world.sync(self.one, "push")
        self.two = world.place(f"{name}-two", self.kept, "session/two")
        world.sync(self.two, "pull")

    def keep(self, place: Path, name: str, called: str, *notes: str) -> None:
        """Write the whole of a record: a new one, or one that is there."""
        self.world.write(place, f"{self.people}/{name}.md",
                         f"---\nname: {called}\nto_me: colleague\n---\n\n# {called}\n\n"
                         + "".join(f"- {note}\n" for note in notes), f"people: {called}")

    def rename(self, place: Path, name: str, to: str) -> None:
        self.world.git(place, "mv", f"{self.people}/{name}.md", f"{self.people}/{to}.md")
        self.world.git(place, "commit", "-q", "-m", f"people: {name} is {to}\n\nSkill: people\n\n{NAMES}")

    def forget(self, place: Path, name: str, word: str = "forgotten") -> None:
        self.world.git(place, "rm", "-q", f"{self.people}/{name}.md")
        self.world.git(place, "commit", "-q", "-m", f"people: {name} is {word}\n\nSkill: people\n\n{NAMES}")

    def met(self) -> tuple[dict, dict[str, str]]:
        """Both places send what they have. What the last one printed, and every person where the instance is kept."""
        self.world.sync(self.one, "push")
        said = self.world.sync(self.two, "push")
        self.world.sync(self.one, "pull")
        return said, {Path(shown).stem: self.world.held(self.kept, shown) for shown in self.world.files(self.kept)
                      if shown.startswith(f"{self.people}/")}


def learned(name: str) -> list[str]:
    """So much about somebody that a short record it was added to is like itself no more."""
    return [f"A thing learned about {name} over the summer, number {n}." for n in range(1, 10)]


def by_their_history(world: World) -> None:
    """Short records that one place renamed or removed while the other changed,
    renamed or removed them too, with so much written since, or another
    record so like them, that git would take one for another by how alike
    they are. What each place's history says it did is what counts."""
    both = TwoPlaces(world, "history", {
        "alex": "Alex", "dee": "Dee", "sol": "Sol", "priya": "Priya", "tomas": "Tom\u00e1s", "dana": "Dana",
        "maya": "Maya"})
    people, one, two = both.people, both.one, both.two
    keep, rename, forget, met = both.keep, both.rename, both.forget, both.met

    # One place removes a record and makes a new one much like it. The other adds a line to the first, or removes it too.
    forget(one, "sol")
    keep(one, "wren", "Wren")
    keep(two, "sol", "Sol", "Afraid of heights.")
    said, held = met()
    expect("wren" in held and "heights" not in held["wren"] and "sol" not in held
           and said.get("stayed_removed") == [f"{people}/sol.md"],
           f"a record removed beside a new one much like it, and changed in the other place: what was written about "
           f"one is in the other, or nothing says that it stayed removed: {said}")
    forget(one, "priya")
    keep(one, "sam", "Sam")
    forget(two, "priya", "gone")
    said, held = met()
    expect("sam" in held and "priya" not in held and "stayed_removed" not in said,
           f"a record both places removed, and a new one much like it: the new one was removed too: {said}")

    # One place gives a record its full name and then learns much more, and the other adds a line to it, or forgets it.
    for name, full, called in (("alex", "alex-kim", "Alex Kim"), ("dee", "deirdre-walsh", "Deirdre Walsh"),
                               ("dana", "dana-whitlock", "Dana Whitlock")):
        rename(one, name, full)
        keep(one, full, called, *learned(called))
    keep(two, "alex", "Alex", "Allergic to peanuts.")
    forget(two, "dee")
    # The other place has a record of that name already, beside the one it adds a line to.
    keep(two, "dana-whitlock", "Dana Whitlock", "Plays the cello.")
    keep(two, "dana", "Dana", "Moves house in March.")
    # Each place gives a record a name of its own, or the same one.
    for place, full, called in ((one, "tomas-hale", "Tom\u00e1s Hale"), (two, "tomas-from-choir", "Tom\u00e1s from choir")):
        rename(place, "tomas", full)
        keep(place, full, called, *learned(called))
    for place, note in ((one, "Has a dog."), (two, "Grows tomatoes.")):
        rename(place, "maya", "maya-okafor")
        keep(place, "maya-okafor", "Maya Okafor", *learned("Maya"), note)
    said, held = met()

    def listed(key: str) -> set[str]:
        return {Path(shown if isinstance(shown, str) else shown["path"]).stem for shown in said.get(key, [])}

    expect("number 9" in held.get("alex-kim", "") and "Allergic to peanuts" in held.get("alex-kim", "")
           and "alex" not in held and "alex" not in listed("stayed_removed"),
           f"a record renamed and added to, and changed under its old name elsewhere: the change is not in it: {said}")
    expect("dee" not in held and "deirdre-walsh" not in held and "deirdre-walsh" in listed("stayed_removed"),
           f"a record removed in one place, and renamed and added to in the other: it came back, or nothing says that "
           f"it stayed removed: {said}")
    expect({"tomas-hale", "tomas-from-choir"} <= held.keys() & listed("kept_renamed") and "tomas" not in held,
           f"a record each place renamed its own way and added to: it is not kept under both names, and said so: {said}")
    expect("Moves house" in held.get("dana", "") and "dana" in listed("kept_renamed")
           and "number 9" in held.get("dana-whitlock", "") and "cello" in held.get("dana-whitlock", ""),
           f"a record renamed to a name the other place has a record of its own by: something of the two is lost, or "
           f"the one is not kept under its old name: {said}")
    expect("Has a dog" in held.get("maya-okafor", "") and "Grows tomatoes" in held.get("maya-okafor", "")
           and held["maya-okafor"].count("number 5") == 1 and "maya" not in held,
           f"a record both places gave the same new name: it does not hold what each added, or holds the rest twice: "
           f"{said}")
    expect(said.get("pushed") is True and world.git(two, "status", "--porcelain") == ""
           and len(world.git(two, "log", "-1", "--format=%P").split()) == 2
           and "Made for merging" not in world.git(two, "log", "--format=%s"),
           f"records brought together by what each place did: the instance's own history holds something else: {said}")


def lines_and_letters(world: World) -> None:
    """A log both places changed, line by line, and files that an older
    program saved in letters of its own, or that are no text at all."""
    log, table = "records/personhood/log/2026-12.jsonl", "records/personhood/relationships.jsonl"
    both = TwoPlaces(world, "letters", {"alex": "Alex", "dee": "Dee", "sol": "Sol"})
    people, one, two, kept = both.people, both.one, both.two, both.kept

    def entry(did: str, day: int = 20) -> str:
        return json.dumps({"at": f"2026-12-{day}", "did": did}, ensure_ascii=False)

    def keep(place: Path, shown: str, holds: str | bytes) -> None:
        """Keep a file just as it is given, in a commit of its own."""
        (place / shown).parent.mkdir(parents=True, exist_ok=True)
        (place / shown).write_bytes(holds if isinstance(holds, bytes) else holds.encode("utf-8"))
        world.git(place, "add", "--", shown)
        world.git(place, "commit", "-q", "-m", f"people: a change to {Path(shown).name}\n\nSkill: people\n\n{NAMES}")

    def lines(place: Path, *held: str, end: str = "\n") -> None:
        keep(place, log, "".join(line + end for line in held))

    def held(shown: str) -> bytes:
        """What the main branch holds of a file, byte for byte."""
        path = os.path.normpath(f"{C}/{shown}")
        return subprocess.run(["git", "show", f"main:{path}"], cwd=kept, env=world.env, capture_output=True).stdout

    def met() -> tuple[dict, list[str]]:
        world.sync(one, "push")
        said = world.sync(two, "push")
        world.sync(one, "pull")
        return said, held(log).decode("utf-8").split("\n")[:-1]

    # One place takes a line out, and the other changes it. Each takes out another that the other place leaves alone.
    began = [entry(did) for did in ("fed the cat", "saw Dee", "saw Sol", "swept the hall", "rang Alex")]
    cat, dee, sol, hall, alex = began
    lines(one, *began)
    met()
    changed = entry("saw Dee, who was tired")
    lines(one, cat, sol, hall)
    lines(two, cat, changed, hall, alex)
    said, now = met()
    expect(now == [cat, hall, changed] and said.get("joined") == [log] and said.get("taken_out") == [{"path": log, "line": dee}],
           f"a line one place took out of a log and the other changed: what either took out is there, or nothing says "
           f"which line may have come back: {said} {now}")

    # Both places put one line right in the same way, as two checkups may, and one of them adds a line after it.
    alike, added = entry("saw Dee, who was tired and is well now"), entry("rang Alex back")
    lines(one, cat, hall, alike)
    lines(two, cat, hall, alike, added)
    said, now = met()
    expect(now == [cat, hall, alike, added] and said.get("joined") == [log] and "taken_out" not in said,
           f"a line both places changed alike: it is not there once, or is said to be taken out: {said} {now}")

    # One line recorded twice, as for two things on one day with no time given, and one with characters that some
    # programs end a line at. One place saves the log as an older program does, each line ending in two characters.
    odd = entry("pasted a poem: one\u2028two\u2029three\x85four")
    lines(one, *now, cat, cat, end="\r\n")
    lines(two, *now, odd)
    said, now = met()
    expect(now == [cat, hall, alike, added, cat, cat, odd] and "taken_out" not in said,
           f"a line recorded again, and one with odd characters in it: not each is there as often as it was written, "
           f"and whole: {said} {now}")
    faults_there = world.run(CHECKUP, two)[1].get("faults")
    expect(faults_there == [], f"a log with odd characters in a line that is in order: the checkup says {faults_there}")

    # Letters as an older program saves them: in a record, a log, and a page beside the instance; and a photo.
    def old(text: str) -> bytes:
        return text.encode("latin-1")

    def person(name: str, note: str) -> str:
        return f"---\nname: {name}\nto_me: friend\n---\n\n# {name}\n\n- {note}\n"

    photo, sol_page = "../garden.jpg", f"{people}/sol.md"
    began = {sol_page: old(person("Sol", "A caf\xe9 they like")), table: old('{"from": "Zo\xeb"}\n'),
             "../plan.md": old("Caf\xe9 at noon\n"), photo: b"\xff\xd8\x00\x01 a photo"}
    here = {sol_page: old(person("Sol", "A caf\xe9 they no longer like")), table: old('{"from": "Zo\xeb"}\n{"from": "Ren\xe9"}\n'),
            "../plan.md": "Caf\xe9 at one\n".encode("utf-8"), photo: b"\xff\xd8\x00\x02 another"}
    there = {sol_page: person("Sol", "A caf\xe9 by the river").encode("utf-8"), table: old('{"from": "Zo\xeb"}\n{"from": "Bj\xf6rn"}\n'),
             "../plan.md": old("Caf\xe9 at two\n"), photo: b"\xff\xd8\x00\x03 a third"}
    for shown, holds in began.items():
        keep(one, shown, holds)
    met()
    for place, versions in ((one, there), (two, here)):
        for shown, holds in versions.items():
            keep(place, shown, holds)
    said, _ = met()
    aside = {each["path"]: each["kept"] for each in said.get("both_kept", [])}
    whole = [sol_page, "../plan.md", photo]
    expect(sorted(aside) == sorted(whole) and all(held(shown) == there[shown] and held(aside[shown]) == here[shown] for shown in whole)
           and aside[photo].endswith(".jpg") and aside[sol_page].endswith(".md"),
           f"files not in UTF-8 that both places changed: each version is not there whole, just as it was: {said}")
    expect(held(table) == old('{"from": "Zo\xeb"}\n{"from": "Bj\xf6rn"}\n{"from": "Ren\xe9"}\n'),
           f"a log not in UTF-8 that both places added to: its lines are not there just as they were: {held(table)!r}")

    # The checkup names each such file and is stopped by none, and a link in one can be written over.
    keep(two, f"{people}/dee.md", old(person("Zo\xeb", "Knows [[personhood/people/alex]]")))
    code, said, err = world.run(CHECKUP, two)
    unreadable = {each["path"] for each in said.get("faults", []) if each["check"] == "unreadable"}
    expect(code == 3 and unreadable == {f"{people}/dee.md", table},
           f"records that are not in UTF-8: the checkup does not name each: {code} {said.get('faults')} {err[-160:]}")
    code, _, err = world.run(RENAME, two, "rename", f"{people}/alex.md".removeprefix("records/"), "alex-kim")
    expect(code == 0 and (two / people / "dee.md").read_bytes() == old(person("Zo\xeb", "Knows [[personhood/people/alex-kim]]")),
           f"a record renamed that one not in UTF-8 links to: the link did not follow, or more was changed: {code} {err[-160:]}")
    world.git(two, "add", "-A", "--", "records")
    world.git(two, "commit", "-q", "-m", f"people: Alex Kim\n\nSkill: people\n\n{NAMES}")

    # The settings page, saved by such a program: everything goes on, its letters are left alone, and that is said.
    page = two / "settings.md"
    text = re.sub(r"(?m)^full_name:.*$", "full_name: Zo\xeb Hale", page.read_text(encoding="utf-8"))
    page.write_bytes(old(re.sub(r"(?m)^nudges:.*$", "nudges: Light", text)))
    edited = world.sync(two, "pull")
    code, said, err = world.run(SETUP, two, "settings")
    expect(edited.get("settings_edited") is True and code == 0 and said.get("unreadable") is True
           and said.get("changed", {}).get("full_name") == "Zo\xeb Hale"
           and page.read_bytes() == old(re.sub(r"(?m)^nudges:.*$", "nudges: light", text)),
           f"a settings page not in UTF-8: it stops something, its letters were changed, or nothing says so: {edited} "
           f"{code} {said} {err[-160:]}")
    faults_there = [each["path"] for each in world.run(CHECKUP, two)[1].get("faults", []) if each["check"] == "unreadable"]
    expect("settings.md" in faults_there, f"a settings page not in UTF-8: the checkup does not name it: {faults_there}")

    # Setup, in a folder that has records of people in such letters already: it finishes, and leaves them as they are.
    for name, theirs in (("friend", False), ("myself", True)):
        folder = world.place(f"letters-{name}", world.kept("elsewhere", f"letters-{name}"))
        page = folder / people / "zoe.md"
        page.parent.mkdir(parents=True)
        page.write_bytes(old(f"---\nname: Zo\xeb\nto_me: [{name}]\n---\n\n# Zo\xeb\n"))
        was = page.read_bytes()
        code, said, err = world.run(SETUP, folder, "start", *BESIDE)
        pages = sorted(each.name for each in page.parent.glob("*.md"))
        expect(code == 0 and said.get("committed") is True and page.read_bytes() == was
               and pages == (["zoe.md"] if theirs else ["rowan-hale.md", "zoe.md"]),
               f"setup where the record of {name} is not in UTF-8: it did not finish, changed that record, or the "
               f"person has none or two of their own: {code} {pages} {err[-160:]}")


def names_used_again(world: World) -> None:
    """A name that one record had, and another has now. What a place did to the
    one is never taken for something done to the other, and what was written
    about one person is never in another's record."""
    both = TwoPlaces(world, "again", {"al": "Al", "bo": "Bo", "kim": "Kim", "jo": "Jo"})
    one, two = both.one, both.two
    keep, rename, forget, met = both.keep, both.rename, both.forget, both.met

    # One place gives a record its full name, and the short one to somebody new. The other adds a line to the first.
    rename(one, "al", "alex-kim")
    keep(one, "al", "Al", "Lives next door.")
    keep(two, "al", "Al", "Allergic to peanuts.")
    # One place renames a record and writes it anew in the same commit. The other adds a line to it.
    world.git(one, "mv", f"{both.people}/bo.md", f"{both.people}/robert-hale.md")
    (one / both.people / "robert-hale.md").write_text(
        "---\nname: Robert Hale\nto_me: neighbour\ncity: Lisbon\n---\n\n# Robert Hale\n\n"
        + "".join(f"{line}\n" for line in learned("Robert")), encoding="utf-8")
    world.git(one, "commit", "-q", "-am", f"people: Bo is Robert Hale\n\nSkill: people\n\n{NAMES}")
    keep(two, "bo", "Bo", "Sails on Sundays.")
    # One place removes a record, and puts it back as it was. The other adds a line to it.
    was = (one / both.people / "kim.md").read_text(encoding="utf-8")
    forget(one, "kim")
    world.write(one, f"{both.people}/kim-park.md", was, "people: Kim, put back")
    keep(two, "kim", "Kim", "Sings in a choir.")
    said, held = met()
    expect("peanuts" in held.get("alex-kim", "") and "peanuts" not in held.get("al", "peanuts")
           and "next door" in held["al"],
           f"a name given to somebody new once the first had a fuller one: what the other place wrote about the first "
           f"is not in the first one's record: {said}")
    expect("Sundays" in held.get("robert-hale", "") and "number 9" in held["robert-hale"] and "bo" not in held,
           f"a record renamed and written anew in one commit: what the other place added to it is not there: {said}")
    expect("choir" in held.get("kim-park", "") and "kim" not in held and "stayed_removed" not in said,
           f"a record that was removed and put back under another name: what the other place added is not in it: {said}")

    # Two people of one name, one kept in each place before either has met the other's. One place then gives its own a
    # fuller name, or forgets it. A line written about the other person stays with that one, whoever brings them in.
    for name in ("gus", "hal"):
        keep(one, name, name.capitalize(), "From work.")
        keep(two, name, name.capitalize(), "From the choir.")
    rename(two, "gus", "gus-from-the-choir")
    forget(two, "hal")
    # And one more: each place gives a record a name of its own, and one of them the first name to somebody new.
    rename(one, "jo", "jo-walsh")
    keep(one, "jo", "Jo", "Fixes bicycles.")
    rename(two, "jo", "joanna")
    world.sync(one, "push")
    world.sync(two, "push")
    for place, name, *notes in ((two, "gus", "Likes tea.", "From work."), (one, "gus", "From work.", "Leaves in May."),
                                (two, "hal", "Likes jazz.", "From work."), (one, "hal", "From work.", "Back in June."),
                                (two, "jo", "Likes rain.", "Fixes bicycles."),
                                (one, "jo", "Fixes bicycles.", "Open on Mondays.")):
        keep(place, name, name.capitalize(), *notes)
    world.sync(two, "push")
    said = world.sync(one, "push")
    held = met()[1]
    expect(all(line in held.get(name, "") for name, line in (("gus", "May"), ("hal", "June"), ("jo", "Mondays")))
           and "From the choir" in held.get("gus-from-the-choir", "") and "May" not in held["gus-from-the-choir"]
           and {"jo-walsh", "joanna"} <= held.keys() and "Mondays" not in held["jo-walsh"] + held["joanna"]
           and "stayed_removed" not in said,
           f"a name that another record had in one place, before that place had this one: what was done to that one was "
           f"taken as done to this: {sorted(held)} {said}")

    # Each place brings in what the other had, at the same moment, so that neither history begins where the other does.
    keep(one, "ivy", "Ivy")
    keep(two, "lou", "Lou")
    for place, ref in ((one, "one"), (two, "two")):
        world.git(place, "push", "-q", "origin", f"HEAD:refs/held/{ref}")
    for place, ref in ((one, "two"), (two, "one")):
        world.git(place, "fetch", "-q", "origin", f"refs/held/{ref}")
        world.git(place, "merge", "-q", "--no-ff", "-m", "instance: bring together changes made in two places", "FETCH_HEAD")
    for name, note in (("ivy", "Plays chess."), ("lou", "Bakes bread.")):
        called = name.capitalize()
        rename(one, name, f"{name}-marsh")
        keep(one, f"{name}-marsh", f"{called} Marsh", *learned(called))
        keep(two, name, called, note)
    expect(len(world.git(two, "merge-base", "--all", "HEAD", world.git(one, "rev-parse", "HEAD"), ok=False).split()) != 1,
           "two places that each brought in the other: the made-up histories begin in one place after all")
    said, held = met()
    expect("chess" in held.get("ivy-marsh", "") and "bread" in held.get("lou-marsh", "")
           and not {"ivy", "lou"} & held.keys() and all("number 9" in held[f"{name}-marsh"] for name in ("ivy", "lou")),
           f"two places that had each brought in the other before: a record one renamed, and the other added to, is not "
           f"one record with both: {sorted(held)} {said}")

    # One place removes a record, and then gives the name of its folder to another folder, where the other place has
    # just put a record named like the removed one. What is written in the new one later is still to be found.
    plants = "records/interests/houseplants"
    for shown in ("cuttings/fern", "plants/moss"):
        world.write(one, f"{plants}/{shown}.md", f"# {shown}\n", f"houseplants: {shown}")
    met()
    world.git(one, "rm", "-q", f"{plants}/cuttings/fern.md")
    world.git(one, "commit", "-q", "-m", f"houseplants: no more of it\n\nSkill: plain-text-records\n\n{NAMES}")
    world.git(one, "mv", f"{plants}/plants", f"{plants}/cuttings")
    world.git(one, "commit", "-q", "-m", f"houseplants: all cuttings\n\nSkill: plain-text-records\n\n{NAMES}")
    world.write(two, f"{plants}/plants/fern.md", "# Fern\n\nFrom the market.\n", "houseplants: a new fern")
    world.sync(two, "push")
    world.sync(one, "push")
    world.write(two, f"{plants}/plants/fern.md", "# Fern\n\nFrom the market.\n\nPut by the window.\n", "houseplants: fern")
    said = met()[0]
    expect([shown for shown in world.files(both.kept) if shown.endswith("/fern.md")
            and "by the window" in world.held(both.kept, shown)],
           f"a record put in a folder that was then given the name of another, with a removed record of the same name: "
           f"what was written in it later is lost: {said}")


def through_no_link(world: World) -> None:
    """Links among the records, in the folder for what is set aside and where
    git keeps its hooks. What one leads to is never written, in the instance
    or outside it."""
    people = "records/personhood/people"
    kept, one = a_copy(world, "links")
    outside = {name: world.base / f"links-outside-{name}.md" for name in ("first", "second", "third")}
    for name, page in outside.items():
        page.write_text(f"Kept outside, and in no repository: the {name} page.\n", encoding="utf-8")
    for name in ("sam", "dee"):
        world.write(one, f"{people}/{name}.md", f"# {name}\n", f"people: {name}")

    def link(place: Path, shown: str, to: str) -> None:
        (place / shown).parent.mkdir(parents=True, exist_ok=True)
        (place / shown).unlink(missing_ok=True)
        (place / shown).symlink_to(to)
        world.git(place, "add", "--", shown)
        world.git(place, "commit", "-q", "-m", f"people: a link\n\nSkill: plain-text-records\n\n{NAMES}")

    pages = {"friend.md": [str(outside[name]) for name in ("first", "second", "third")],
             "neighbour.md": [str(outside["first"]), "sam.md", "dee.md"],
             "calls.jsonl": [str(outside[name]) for name in ("first", "second", "third")]}
    for shown, to in pages.items():
        link(one, f"{people}/{shown}", to[0])
    world.sync(one, "push")
    two = world.place("links-two", kept, "session/two")
    world.sync(two, "pull")

    # The folder for what is set aside is a link of the person's own here, and no part of the instance. Something has
    # to be set aside: the link is in the way, and nothing is put where it leads.
    elsewhere = world.base / "links-elsewhere"
    elsewhere.mkdir()
    for place, line in ((one, "Say it plainly."), (two, "Say it warmly.")):
        world.write(place, "skills/people-user-pref/SKILL.md", f"---\nname: people-user-pref\n---\n\n{line}\n",
                    "people: how to say it")
    (two / "set-aside").symlink_to(elsewhere)
    world.sync(one, "push")
    code, said, err = world.run(SYNC, two, "push")
    expect(code == 0 and "set-aside" in said.get("uncommitted", []) and not any(elsewhere.iterdir())
           and (two / "set-aside").is_symlink(),
           f"the folder for what is set aside is a link: something was written where it leads, or it is not listed as "
           f"in the way: {code} {said} {err[:160]}")
    (two / "set-aside").unlink()
    said = world.sync(two, "push")
    expect(said.get("both_kept") and said.get("pushed") is True,
           f"the folder for what is set aside was a link: once it is gone, the two are not brought together: {said}")

    # Each place has the links lead somewhere else.
    world.sync(one, "pull")
    for shown, to in pages.items():
        link(one, f"{people}/{shown}", to[1])
        link(two, f"{people}/{shown}", to[2])
    before = {page: page.read_bytes() for page in (*outside.values(), two / people / "sam.md", two / people / "dee.md")}
    world.sync(one, "push")
    code, said, err = world.run(SYNC, two, "push")
    aside = {entry["path"]: entry["kept"] for entry in said.get("both_kept", [])}
    expect(code == 0 and all(page.read_bytes() == was for page, was in before.items())
           and world.git(two, "status", "--porcelain") == "",
           f"links that each place had lead somewhere else: a file one of them leads to was written: {code} {said} "
           f"{err[:160]}")
    expect(all((two / people / shown).is_symlink() and os.readlink(two / people / shown) == to[1]
               for shown, to in pages.items()),
           f"links that each place had lead somewhere else: the main line's do not stand, as links: {said}")
    expect(set(aside) == {f"{people}/{shown}" for shown in pages}
           and all(page.startswith("set-aside/") and pages[Path(shown).name][2] in world.held(kept, page)
                   for shown, page in aside.items()),
           f"links that each place had lead somewhere else: where the other one led is not kept beside them: {said}")

    # The hook that checks the settings page is not written through a link either: that is the person's own.
    for name, hook in (("a hook", two.parent / ".git/hooks/pre-commit"), ("the folder for hooks", one.parent / ".git/hooks")):
        place, target = (two, world.base / "links-no-hook.sh") if name == "a hook" else (one, world.base / "links-hooks")
        shutil.rmtree(hook) if hook.is_dir() else hook.unlink()
        if name != "a hook":
            target.mkdir()
        hook.symlink_to(target)
        world.sync(place, "pull")
        expect(hook.is_symlink() and not target.is_file() and not (target.is_dir() and any(target.iterdir())),
               f"{name} in git's own folder is a link of the person's own: something was written where it leads")


def ended_part_way(world: World) -> None:
    """A run that is ended, or that git gives up in, while two places are being
    brought together: this place is as it was, and the next run does it all."""
    people, plants = "records/personhood/people", "records/interests/houseplants/plants"
    kept, one = a_copy(world, "ended")
    for name in ("fern", "moss"):
        world.save(one, name, name.capitalize())
    world.write(one, f"{people}/dee.md", "---\nname: Dee\n---\n\n# Dee\n\n- Likes tea.\n", "people: Dee")
    world.sync(one, "push")
    two = world.place("ended-two", kept, "session/two")
    world.sync(two, "pull")
    for place, likes in ((one, "coffee"), (two, "cocoa")):
        world.write(place, f"{people}/dee.md", f"---\nname: Dee\n---\n\n# Dee\n\n- Likes {likes}.\n", "people: Dee")
    world.sync(one, "push")
    mine, wrote = world.git(two, "rev-parse", "HEAD"), (two / people / "dee.md").read_bytes()

    def left() -> list[Path]:
        return sorted((two.parent / ".git").glob("together-*"))

    for _ in range(2):
        wrapper = stand_in(world, ENDED_WHILE_MERGING)
        code, said, _ = world.run(SYNC, two, "push")
        wrapper.unlink()
        expect(code != 0 and not said and world.git(two, "rev-parse", "HEAD") == mine
               and (two / people / "dee.md").read_bytes() == wrote and world.git(two, "status", "--porcelain") == ""
               and not (two.parent / ".git" / "MERGE_HEAD").exists(),
               f"a run that was ended while it merged two places: something of it is left in this place: {code} "
               f"{world.git(two, 'status', '--porcelain')!r}")
    # What those runs left is inside git's own folder. One that may still be at work is left alone, and an older one goes.
    young = left()[-1:]
    for folder in left()[:-1]:
        os.utime(folder, (0, 0))
    said = world.sync(two, "push")
    held = world.held(kept, f"{people}/dee.md")
    expect(said.get("merged") is True and said.get("pushed") is True
           and [entry["path"] for entry in said.get("both_kept", [])] == [f"{people}/dee.md"]
           and "coffee" in held and "cocoa" in held and "<<<<<<<" not in held,
           f"a run that was ended while it merged two places: the next one did not bring them together: {said}")
    expect(len(young) == 1 and left() == young,
           f"a run that was ended while it merged two places: what it left was not taken away, or one that may still be "
           f"at work was: {[folder.name for folder in left()]}")

    # A record taken out of the folder and not committed. The other place changed it, and this one has nothing of its
    # own to bring together with that: the record does not come back with nothing said.
    world.sync(one, "pull")
    world.write(one, f"{plants}/moss.md", "---\nname: Moss\n---\n\n# Moss\n\nOn the north wall.\n", "houseplants: moss")
    world.sync(one, "push")
    (two / plants / "moss.md").unlink()
    said = world.sync(two, "pull")
    expect(said.get("uncommitted") == [f"{plants}/moss.md"] and "pulled" not in said and not world.has(two, "moss"),
           f"a record taken out of the folder and not committed, and changed in the other place: it came back, or is not "
           f"listed as in the way: {said}")
    world.git(two, "commit", "-q", "-am", f"houseplants: no moss any more\n\nSkill: plain-text-records\n\n{NAMES}")
    said = world.sync(two, "push")
    expect(said.get("stayed_removed") == [f"{plants}/moss.md"] and f"{plants}/moss.md" not in world.files(kept),
           f"a record taken out of the folder, once that is committed: it did not stay removed: {said}")

    # Git can write some of the files and not the next one: those it wrote are put back, and nothing else is touched.
    world.sync(one, "pull")
    world.write(one, f"{plants}/fern.md", "---\nname: Fern\n---\n\n# Fern\n\nRepotted.\n", "houseplants: fern repotted")
    for name in ("rue", "sage"):
        world.save(one, name, name.capitalize())
    world.sync(one, "push")
    for how in ("move up", "bring the two together"):
        if how != "move up":
            world.save(two, "mint", "Mint")
        (two / people / "dee.md").write_bytes(wrote)
        world.git(two, "checkout", "-q", "--", f"{people}/dee.md") if how != "move up" else None
        head, was = world.git(two, "rev-parse", "HEAD"), world.git(two, "status", "--porcelain")
        wrapper = stand_in(world, STOPS_PART_WAY)
        code, said, err = world.run(SYNC, two, "pull")
        wrapper.unlink()
        expect(code == 2 and not said and "Permission denied" in err and world.git(two, "rev-parse", "HEAD") == head
               and world.git(two, "status", "--porcelain") == was and not world.has(two, "rue"),
               f"git stopped part-way through writing files ({how}): what it had written is left in this place: {code} "
               f"{world.git(two, 'status', '--porcelain')!r} {err[:160]}")
    said = world.sync(two, "pull")
    expect(said.get("merged") is True and "Repotted" in world.read(two, "fern") and world.has(two, "sage"),
           f"git stopped part-way through writing files: the next run did not bring them: {said}")


SAYS_PRIVATE = """#!/bin/sh
# Stands for a GitHub that calls every repository private, and notes each time it is asked.
echo asked >> "NOTED"
echo '{"private": true, "fork": false}'
"""
SAYS_A_FORK = """#!/bin/sh
# Stands for a GitHub that calls every repository a fork of Centered: public, as a fork of it always is.
echo '{"private": false, "fork": true, "parent": {"full_name": "CENTERED"}, "source": {"full_name": "CENTERED"}}'
""".replace("CENTERED", "four-corner-circle/centered")
ANSWERS_FOR_NOTHING = """#!/bin/sh
# Stands for a git that will not answer for a folder that belongs to another account.
echo "fatal: detected dubious ownership in repository at '$PWD'" >&2
exit 128
"""
READ_BY_ANYONE = """#!/bin/sh
# Stands for a remote anyone can read: it answers a reading of its branches,
# and notes what it was handed to make the reading with.
for word in "$@"; do
  if [ "$word" = "ls-remote" ]; then
    env > "NOTED"
    echo "0000000000000000000000000000000000000000	refs/heads/main"
    exit 0
  fi
  if [ "$word" = "fetch" ]; then
    echo "fatal: unable to access the made-up host" >&2
    exit 128
  fi
done
exec REAL_GIT "$@"
"""


def where_kept(world: World, plain: Path) -> None:
    """Setup's look at where an instance is kept: what is GitHub's, a fork of
    Centered, a git that will not answer, and a reading made without signing
    in."""
    spec = importlib.util.spec_from_file_location("centered_setup_instance", SETUP)
    setup = importlib.util.module_from_spec(spec)
    sys.modules["centered_setup_instance"] = setup
    spec.loader.exec_module(setup)

    # An address is GitHub's by its host alone, with or without a port, and never by its path.
    for address in ("https://github.com/made_up/my-harbor.git", "git@github.com:made_up/my-harbor.git",
                    "ssh://git@github.com/made_up/my-harbor", "ssh://git@github.com:22/made_up/my-harbor.git",
                    "ssh://git@ssh.github.com:443/made_up/my-harbor.git", "https://GitHub.com/made_up/my-harbor/"):
        expect(setup.on_github(address) == ("made_up", "my-harbor"), f"{address}: not read as an address on GitHub")
    for address in ("/mnt/a-drive/github.com/made_up/my-harbor.git", "file:///srv/shared/github.com/made_up/my-harbor.git",
                    "https://git.example.invalid/mirrors/github.com/made_up/my-harbor.git",
                    "git@nas.example.invalid:backups/github.com/made_up/my-harbor.git",
                    "ssh://sam@nas.example.invalid/volume1/github.com/made_up/my-harbor",
                    "https://notgithub.com/made_up/my-harbor.git", "https://github.com.example.invalid/made_up/x.git",
                    "https://github.com@other.example.invalid/made_up/my-harbor.git",
                    "https://gist.github.com/abc123.git", "https://github.com/made_up",
                    "https://github.com/made_up/my-harbor/more", "github.com/made_up/my-harbor.git", ""):
        expect(setup.on_github(address) is None, f"{address!r}: read as an address on GitHub")
    expect(setup.classify("ssh://git@ssh.github.com:443/Four-Corner-Circle/Centered.git", None)[0] == "reference",
           "Centered's own repository, by GitHub's other port: not told as Centered itself")

    # A folder on this machine whose path has github.com in it, as a mirror or a shared drive may: GitHub is not
    # asked about the repository that path happens to name, and its word is not taken for this place.
    kept = world.kept("github", "a-mirror")
    folder = world.base / "kept-on-a-mirror"
    folder.mkdir()
    world.git(folder, "init", "-q", "-b", "main")
    world.git(folder, "remote", "add", "origin", str(kept))
    asked = world.base / "github-was-asked"
    tool = world.base / "bin" / "gh"
    as_it_was = tool.read_text(encoding="utf-8")
    tool.write_text(SAYS_PRIVATE.replace("NOTED", str(asked)), encoding="utf-8")
    _, found, _ = world.run(SETUP, folder, "look")
    code, said, err = world.run(SETUP, folder, "start", *[word for word in BESIDE if word != "--attested"])
    tool.write_text(as_it_was, encoding="utf-8")
    expect(found.get("github") is False and found.get("kind") == "unknown" and not asked.exists(),
           f"a folder whose path has github.com in it: GitHub was asked about another repository, or its word "
           f"taken for this place: {found.get('github')} {found.get('kind')} asked {asked.exists()}")
    expect(code == 4 and not (folder / C).exists() and not world.branches(kept),
           f"a folder whose path has github.com in it, and nobody vouching for it: setup went ahead: {code} "
           f"{err[:120]}")

    # A fork of Centered, as GitHub tells one: setup goes to another place, whoever vouches for this one, and writes
    # nothing. It is never told as a public repository, which a person is asked to make private. A fork cannot be.
    fork = world.base / "a-fork"
    fork.mkdir()
    world.git(fork, "init", "-q", "-b", "main")
    world.git(fork, "remote", "add", "origin", "https://github.com/made_up/centered.git")
    tool.write_text(SAYS_A_FORK, encoding="utf-8")
    _, found, _ = world.run(SETUP, fork, "look")
    _, step, _ = world.run(SETUP, fork, "ask", "--fresh", *BESIDE)
    code, _, err = world.run(SETUP, fork, "start", *BESIDE)
    tool.write_text(as_it_was, encoding="utf-8")
    words = f"{found.get('why')} {step.get('say')} {err}"
    expect(found.get("kind") == "fork" and "--new-folder" in step.get("start", "") and code == 4
           and "public" not in words and [path.name for path in fork.iterdir()] == [".git"],
           f"a fork of Centered: it was not told as a fork, setup went ahead on someone's word, or its words are "
           f"those for a public repository: {found.get('kind')} {step.get('start')} {code} {words[:160]}")

    # A folder git will not answer for is not a folder in no repository. Here it is a clone of Centered itself,
    # where setup must stop: it stops without knowing that, whoever vouches for the place, and writes nothing.
    for name, how in (("another-accounts", "refused"), ("a-damaged-git", "damaged")):
        copy = world.base / name
        shutil.copytree(plain, copy)
        wrapper = None
        if how == "refused":
            world.git(copy, "init", "-q", "-b", "main")
            world.git(copy, "remote", "add", "origin", "https://github.com/four-corner-circle/centered.git")
            wrapper = stand_in(world, ANSWERS_FOR_NOTHING)
        else:
            (copy / ".git").mkdir()
        _, found, _ = world.run(copy / INSIDE["setup"], copy, "look")
        _, step, _ = world.run(copy / INSIDE["setup"], copy, "ask", "--accepted", "--attested")
        code, said, err = world.run(copy / INSIDE["setup"], copy, "start", *BESIDE)
        if wrapper:
            wrapper.unlink()
        expect(found.get("git_refuses") is True and found.get("kind") == "unknown" and step.get("step") == "stop"
               and code == 4 and not said and "Git will not answer" in err
               and not (copy / C).exists(),
               f"a folder git will not answer for ({how}): it was taken for one in no repository, or setup went "
               f"ahead on someone's word: {found.get('git_refuses')} {found.get('kind')} {step.get('step')} {code} "
               f"{err[:120]}")

    # Whether a place can be read without signing in is asked with nothing that could sign git in: none of what
    # the environment holds for that, and a home with nothing in it. Where what is asked would go through a
    # proxy, it is not asked at all, and the place is not called open to anyone.
    folder = world.base / "kept-on-a-host"
    folder.mkdir()
    world.git(folder, "init", "-q", "-b", "main")
    world.git(folder, "remote", "add", "origin", "https://git.example.invalid/made_up/my-harbor.git")
    noted = world.base / "what-the-reading-was-handed"
    wrapper = stand_in(world, READ_BY_ANYONE.replace("NOTED", str(noted)))
    usual = dict(world.env)
    through = [name for name in usual if name.lower() in ("http_proxy", "https_proxy", "all_proxy", "ftp_proxy", "no_proxy")]
    try:
        for name in through:
            del world.env[name]
        world.env.update(GIT_ASKPASS="/bin/true", GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="http.extraHeader",
                         GIT_CONFIG_VALUE_0="Authorization: made-up", GH_TOKEN="made-up", A_SERVICE_TOKEN="made-up")
        _, found, _ = world.run(SETUP, folder, "look")
        handed = dict(line.split("=", 1) for line in noted.read_text(encoding="utf-8").splitlines()
                      if "=" in line) if noted.exists() else None
        expect(found.get("kind") == "public" and handed is not None
               and not {"GIT_ASKPASS", "GIT_CONFIG_COUNT", "GIT_CONFIG_VALUE_0", "GH_TOKEN", "A_SERVICE_TOKEN"} & set(handed)
               and handed.get("HOME") not in (None, usual.get("HOME")) and handed.get("GIT_CONFIG_GLOBAL") == os.devnull,
               f"a place anyone can read: it was not told as public, or the reading was handed what could sign "
               f"git in: {found.get('kind')} {sorted(set(handed or {}) & {'GIT_ASKPASS', 'GIT_CONFIG_COUNT', 'GH_TOKEN', 'A_SERVICE_TOKEN'})} "
               f"home {None if handed is None else handed.get('HOME') == usual.get('HOME')}")
        if noted.exists():
            noted.unlink()
        world.env["HTTPS_PROXY"] = "http://127.0.0.1:9"
        _, found, _ = world.run(SETUP, folder, "look")
        expect(found.get("kind") == "unknown" and not noted.exists(),
               f"a place reached through a proxy: the reading was made all the same, or the place called public on "
               f"the strength of it: {found.get('kind')} read {noted.exists()}")
    finally:
        world.env.clear()
        world.env.update(usual)
        wrapper.unlink()


def earlier_pages(world: World) -> None:
    """Every program that reads the person's pages reads those an older program saved just as it reads the same pages in
    UTF-8. The check for private words knows each name and word in them."""
    _, one = a_copy(world, "earlier-pages")
    logs = "records/interests/{}/log/2026-12.jsonl"

    def lines(*entries: dict) -> str:
        return "".join(json.dumps(entry, ensure_ascii=False) + "\n" for entry in entries)

    pages = {
        "records/personhood/people/zoe.md": "---\nname: Zo\xeb Okonjo-F\xe6r\xf8\nto_me: friend\n---\n\n# Zo\xeb\n",
        "records/personhood/words.jsonl": lines({"word": "gloaming", "means": "the hour\u2028after work"},
                                                {"word": "br\xfbl\xe9e", "means": "a good day"}),
        "records/personhood/log/2026-12.jsonl": lines({"at": "2026-12-20T10:00", "what": "tea at the caf\xe9", "minutes": 30}),
        logs.format("body-readings"): lines(*({"at": f"2026-12-{day}T08:00", "reading": "weight", "value": 70 + day / 10,
                                               "unit": "kg", "note": "apr\xe8s le caf\xe9"} for day in range(10, 20))),
        logs.format("food"): lines({"at": "2026-12-20T13:00", "ate": "cr\xeape", "kcal": 300}),
        logs.format("groceries"): lines({"at": "2026-12-19", "bought": "cr\xe8me fra\xeeche"}),
        "reports/drafts/a-caf\xe9.md".replace("\xe9", "e"): '---\nname: "tasks: caf\xe9 sorts last"\nkind: fault\nstate: draft\n---\n\n'
                                                          "A task named caf\xe9 sorts below the rest.\n",
        "skills/moss-user/SKILL.md": "---\nname: moss-user\ndescription: Keeps moss, \xe0 la carte.\nmetadata:\n"
                                     '  version: "0.1.0"\n  centered-type: user\n---\n\n# Moss\n',
        "settings.md": (one / "settings.md").read_text(encoding="utf-8") + "\n<!-- the caf\xe9 -->\n",
        "letter.md": "In the gloaming, so br\xfbl\xe9e, Zo\xeb and F\xe6r\xf8 rang.\n",
    }
    listing = json.loads((one / "manifest.json").read_text(encoding="utf-8"))
    listing["skills"].append({"name": "moss-user", "type": "user", "version": "0.1.0", "source": "local"})
    (one / "manifest.json").write_text(json.dumps(listing, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    def program(skill: str, name: str) -> Path:
        return TOP / "skills" / skill / "scripts" / name

    span = ("--from", "2026-12-10", "--to", "2026-12-21")
    calls = [(program("skill-updates", "skill_sync.py"), "update"), (program("skill-updates", "skill_sync.py"), "own"),
             (program("outbox", "outbox.py"), "list"), (program("outbox", "outbox.py"), "drafts"),
             (program("outbox", "outbox.py"), "ready"), (program("outbox", "outbox.py"), "text", "a-cafe"),
             (program("nudges", "nudges.py"), "--today", "2026-12-21"), (program("timeline", "timeline.py"), "day", "2026-12-20"),
             (program("timeline", "timeline.py"), "spans", "2026-12-20"),
             (program("body-reading-ranges", "usual_range.py"), "--reading", "weight", "--on", "2026-12-21", "--json"),
             (program("food-numbers", "food_totals.py"), *span, "--json"),
             (program("groceries-at-home", "at_home.py"), "--on", "2026-12-21", "--json"),
             (program("health", "side_by_side.py"), *span, "--json"),
             (program("improvement-reports", "usage_report.py"), "show"),
             (program("privacy-guard", "private_check.py"), "letter.md"),
             (program("privacy-guard", "private_check.py"), "--public", "letter.md")]
    said: dict[str, list] = {}
    # In UTF-8, as an older program saves them, and with one line of each saved so and the rest not.
    for way in ("utf-8", "cp1252", "both"):
        for shown, text in pages.items():
            (one / shown).parent.mkdir(parents=True, exist_ok=True)
            coded = [line.encode("cp1252" if "\u2028" not in line and (way == "cp1252" or way == "both" and at % 2) else "utf-8")
                     for at, line in enumerate(text.split("\n"))]
            (one / shown).write_bytes(b"\n".join(coded))
        if way == "utf-8":
            world.run(calls[0][0], one, "update")  # what there is to note is noted once
        said[way] = []
        for script, *words in calls:
            done = subprocess.run([sys.executable, str(script), *words], cwd=one, env=world.env, capture_output=True, text=True)
            said[way].append((done.returncode, done.stdout, done.stderr))
            expect("Traceback" not in done.stderr, f"{script.name} {words[0]}, with pages saved as {way}: it stops: {done.stderr[-160:]}")
    for way in ("cp1252", "both"):
        for (script, *words), was, now in zip(calls, said["utf-8"], said[way]):
            expect(was == now, f"{script.name} {words[0]} reads pages saved as {way} another way: {now[1][:200]!r}, not {was[1][:200]!r}")
    found = {item["text"].lower() for item in json.loads(said["cp1252"][-2][1])["found"]}
    expect(found == {"gloaming", "br\xfbl\xe9e", "zo\xeb", "f\xe6r\xf8"},
           f"the check for private words, with pages an older program saved: it finds {sorted(found)}")
    (one / "skills/moss-user/SKILL.md").write_bytes(pages["skills/moss-user/SKILL.md"].encode("cp1252"))
    code, checked, _ = world.run(program("skill-maker", "new_skill.py"), one, "check", "moss-user")
    expect(code != 0 and "UTF-8" in json.dumps(checked), f"a skill of their own not in UTF-8: the check does not say so: {code} {checked}")


def leftovers(world: World) -> None:
    """What a computer or Python leaves in a folder by itself is left out of git, beside the instance and in it. What the
    person wrote in their .gitignore stands, and only cache files go from Centered's own folder."""
    _, one = a_copy(world, "leftovers")
    top, centered = one.parent, world.base / "leftovers-centered"
    theirs = "!Thumbs.db\ndrafts/"  # the last line has no end
    (top / ".gitignore").write_text(theirs, encoding="utf-8")
    added = [".DS_Store", "Writing/.DS_Store", "Writing/Poems/._Rain.md", "Writing/Desktop.ini", f"{C}/records/.DS_Store",
             f"{C}/skills/moss-user/scripts/__pycache__/moss.cpython-312.pyc"]
    kept = ["Writing/Poems/Rain.md", "Writing/Thumbs.db", f"{C}/records/moss.md"]
    for name in ("system-checkup/scripts/checkup.py", "system-checkup/scripts/tidy.py", "catalog.json"):
        (centered / "skills" / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(TOP / "skills" / name, centered / "skills" / name)
    caches = [centered / "hooks" / "__pycache__", centered / "skills" / "dice" / "scripts" / "__pycache__"]
    for path in (*(top / name for name in added + kept), *(folder / "a.cpython-312.pyc" for folder in caches),
                 caches[1] / "a-note.txt"):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("-\n", encoding="utf-8")
    tidy = centered / "skills" / "system-checkup" / "scripts" / "tidy.py"
    code, said, err = world.run(tidy, one)
    shown = world.git(top, "status", "--porcelain", "--untracked-files=all").splitlines()
    expect(code == 0 and said == {"wrote": ["../.gitignore"], "cleared": 2}
           and sorted(line[3:] for line in shown) == sorted([".gitignore", *kept]),
           f"what a computer leaves behind still shows in git, or a file of the person's own does not: {code} {said} {shown} {err}")
    held = (top / ".gitignore").read_text(encoding="utf-8")
    again = world.run(tidy, one)[1]
    expect(held.startswith(theirs + "\n") and "\nThumbs.db" not in held and again == {"wrote": [], "cleared": 0}
           and (top / ".gitignore").read_text(encoding="utf-8") == held,
           f"the person's own .gitignore did not stay as it was, or is changed again each time: {again} {held!r}")
    expect(sorted(path.name for path in centered.rglob("*") if path.is_file())
           == ["a-note.txt", "catalog.json", "checkup.py", "tidy.py"] and not caches[0].exists(),
           "something other than a cache file went from Centered's own folder, or an empty folder of them is left")


def looked_at_first(world: World) -> None:
    """An instance is sent only to a place that was looked at: by setup, by
    "moved", or, for a clone with no note of either, one that has it already."""
    def saved(place: Path, name: str, action: str = "push") -> dict:
        world.save(place, name.lower(), name)
        return world.sync(place, action)

    def sent(kept: Path, place: Path) -> bool:
        return world.branches(kept).get("main") == world.git(place, "rev-parse", "HEAD")

    kept, one = a_copy(world, "looked-at")
    two = world.place("looked-at-two", kept)
    said = world.sync(two, "pull")
    note = two.parent / ".git" / "centered-looked-at.json"
    expect(set(said) == {"branch"} and note.is_file(),
           f"a new clone of where the instance is kept: it was not taken for that place, without a word: {said}")

    # The address is changed. Nothing goes there until somebody has looked, and it is private or vouched for.
    other = world.kept("elsewhere", "looked-at-other")
    world.git(one, "remote", "set-url", "origin", str(other))
    first, then = saved(one, "Fern"), world.sync(one, "pull")
    _, found, _ = world.run(SETUP, one, "look")
    code, _, _ = world.run(SETUP, one, "moved")
    after = world.sync(one, "push")
    expect(first == then == after == {"look_again": True} and found.get("looked_at") is False and code == 4
           and not world.branches(other),
           f"the address was changed after setup: something was sent there before anyone looked, or nothing said so: "
           f"{first} {then} looked_at {found.get('looked_at')} moved {code} {after} {sorted(world.branches(other))}")
    world.looked_at(one)
    said = world.sync(one, "push")
    _, found, _ = world.run(SETUP, one, "look")
    expect(said.get("pushed") is True and sent(other, one) and "looked_at" not in found,
           f"somebody looked at the new address, and the instance is not sent there: {said} {found.get('looked_at')}")

    # No remote is called origin, and one is added whose name comes first: the one looked at is still the one.
    world.git(one, "remote", "rename", "origin", "the-server")
    added = world.kept("elsewhere", "looked-at-added")
    world.git(one, "remote", "add", "a-backup", str(added))
    said = saved(one, "Ivy")
    expect(said.get("pushed") is True and sent(other, one) and not world.branches(added),
           f"a remote was added beside the one looked at: the instance went there, or no longer goes where it is "
           f"kept: {said} {sorted(world.branches(added))}")

    # What waits there on a branch of a place's own is found there, whichever remote comes first by name.
    all_there = ("fetch", "-q", "--prune", "the-server", "+refs/heads/*:refs/remotes/the-server/*")
    world.git(other, "update-ref", "refs/heads/aside", "main")
    world.git(other, "update-ref", "refs/heads/main", "main~1")
    world.git(one, *all_there)
    waits = world.off_main(one)
    world.git(other, "update-ref", "refs/heads/main", "aside")
    world.git(other, "update-ref", "-d", "refs/heads/aside")
    world.git(one, *all_there)
    expect([fault.get("commits") for fault in waits] == [1] and not world.off_main(one),
           f"a remote was added beside the one looked at: the checkup does not look where the instance is kept: "
           f"{waits}")

    # A second address to send to, beside the one looked at.
    for address in (other, added):
        world.git(one, "remote", "set-url", "--add", "--push", "the-server", str(address))
    said = saved(one, "Moss")
    _, found, _ = world.run(SETUP, one, "look")
    expect(said == {"look_again": True} and not world.branches(added) and not sent(other, one)
           and found.get("also_sent_to") == [str(added)] and found.get("looked_at") is False,
           f"a second address to send to: something was sent before anyone looked at it, or the look does not name "
           f"it: {said} {found.get('also_sent_to')} {found.get('looked_at')}")
    world.looked_at(one)
    said = world.sync(one, "push")
    expect(said.get("pushed") is True and sent(other, one) and sent(added, one),
           f"somebody looked at both addresses, and the instance is not sent to both: {said}")

    # A clone with no note, whose address was changed before it was first kept in step: one place that does not
    # have the instance, and a second address of a remote whose first one does.
    for name, more in (("looked-at-three", ()), ("looked-at-four", ("--add", "--push"))):
        place, empty = world.place(name, kept), world.kept("elsewhere", name)
        world.git(place, "remote", "set-url", *more, "origin", str(empty))
        if more:
            world.git(place, "remote", "set-url", *more, "origin", str(kept))
        said = saved(place, "Sage")
        expect(said == {"look_again": True} and not world.branches(empty) and not sent(kept, place),
               f"{name}, a clone with no note of what was looked at: it was sent to a place that did not have the "
               f"instance: {said} {sorted(world.branches(empty))}")

    # An instance kept nowhere but on this machine, whose privacy line is changed by hand, past the check, to say
    # that somebody looked. A remote it gains is looked at all the same, in a clone with no note too.
    for name in ("looked-at-by-hand", "looked-at-by-hand-before"):
        _, alone = a_copy(world, name)
        world.git(alone, "remote", "remove", "origin")
        code, said, _ = world.run(SETUP, alone, "moved")
        world.git(alone, "commit", "-q", "-am", f"instance: kept somewhere new\n\nSkill: centered-setup\n\n{NAMES}")
        kept_line = "privacy: local" in world.git(alone, "show", "HEAD:./settings.md").splitlines()
        page = alone / "settings.md"
        page.write_text(re.sub(r"(?m)^privacy:.*$", "privacy: attested", page.read_text(encoding="utf-8")), encoding="utf-8")
        world.git(alone, "commit", "-q", "--no-verify", "-am", f"instance: by hand\n\nSkill: centered-setup\n\n{NAMES}")
        if name.endswith("-before"):
            (alone.parent / ".git" / "centered-looked-at.json").unlink()
        new = world.kept("elsewhere", f"{name}-new")
        world.git(alone, "remote", "add", "origin", str(new))
        sent_it = world.sync(alone, "push")
        expect(code == 0 and said.get("privacy") == "local" and kept_line,
               f"{name}: what was found when somebody looked did not stay on the settings page once it was committed: "
               f"{code} {said.get('privacy')}")
        expect(sent_it == {"look_again": True} and not world.branches(new),
               f"{name}: a privacy line changed by hand let the instance be sent where nobody looked: {sent_it} "
               f"{sorted(world.branches(new))}")

    # A place that was looked at, and that anyone can read by now: "moved" refuses, and nothing is sent any more.
    tool = world.base / "bin" / "gh"
    as_it_was = tool.read_text(encoding="utf-8")
    world.git(two, "remote", "set-url", "origin", "https://github.com/made_up/looked-at.git")
    note.write_text('{"places": ["github.com/made_up/looked-at"], "privacy": "checked"}\n', encoding="utf-8")
    tool.write_text("#!/bin/sh\necho '{\"private\": false, \"fork\": false}'\n", encoding="utf-8")
    code, found, _ = world.run(SETUP, two, "moved")
    tool.write_text(as_it_was, encoding="utf-8")
    said = saved(two, "Dill")
    expect(code == 4 and found.get("kind") == "public" and said == {"look_again": True},
           f"a place that anyone can read by now: the instance would still be sent there: {code} "
           f"{found.get('kind')} {said}")


FETCHES_FROM_HERE = """#!/bin/sh
# Stands for a GitHub that git can fetch from: what is kept there is in a folder of this machine. Notes each fetch.
if [ "$1" = fetch ]; then
  echo fetched >> HERE/fetched
  exec REAL_GIT -c url.HERE/github.com/.insteadOf=https://github.com/ "$@"
fi
exec REAL_GIT "$@"
"""


def set_up_once(world: World) -> None:
    """An instance that is already kept where a folder is kept is brought here,
    and nobody is taken through setup a second time."""
    plants = "records/interests/houseplants/plants"

    def whole(folder: Path) -> dict[str, bytes]:
        return {path.relative_to(folder).as_posix(): path.read_bytes() for path in folder.rglob("*") if path.is_file()}

    def with_a_readme(name: str) -> Path:
        kept = world.kept("github", name)
        seed = world.base / f"{name}-begun"
        seed.mkdir()
        world.git(seed, "init", "-q", "-b", "main")
        (seed / "README.md").write_text("# My records\n", encoding="utf-8")
        world.git(seed, "add", "-A")
        world.git(seed, "commit", "-q", "-m", "Initial commit")
        world.git(seed, "push", "-q", str(kept), "main")
        return kept

    def set_up_from(name: str, kept: Path, branch: str) -> Path:
        """Set an instance up from a place that may send only to a branch of its own."""
        place = world.place(name, kept, branch)
        code, said, err = world.run(SETUP, place, "start", *BESIDE)
        if code != 0 or (said.get("sent") or {}).get("waiting_for_main") is None:
            raise RuntimeError(f"{name}: setup was not left waiting on a branch of its own: {said.get('sent')} {err[:120]}")
        return place

    # A first setup that could only be sent to a branch of its own, in a repository begun with a page. The next
    # place finds nothing on the main branch, and is told all the same that the instance is set up there: nothing is
    # asked, start writes nothing, and join brings the instance here. From then on every place has the same instance.
    kept = with_a_readme("set-up-elsewhere")
    world.refuses_main(kept)
    one = set_up_from("set-up-elsewhere-one", kept, "session/one")
    world.save(one, "fern", "Fern")
    world.sync(one, "push")
    world.refuses_main(kept, False)
    two = world.base / "set-up-elsewhere-two" / C
    world.git(world.base, "clone", "-q", str(kept), str(two.parent))
    _, found, _ = world.run(SETUP, two, "look")
    _, step, _ = world.run(SETUP, two, "ask")
    code, said, err = world.run(SETUP, two, "start", *BESIDE)
    expect(found.get("set_up") is False and found.get("set_up_there") == "session/one" and step.get("step") == "found"
           and "Run join," in str(step.get("do")) and code == 1 and not said
           and not (two / "manifest.json").exists() and world.git(two, "status", "--porcelain") == "",
           f"an instance set up from another place, waiting on a branch of its own: a second place was not told, or was "
           f"taken through setup again: {found.get('set_up_there')} {step.get('step')} {code} {err[:120]}")
    code, said, err = world.run(SETUP, two, "join")
    expect(code == 0 and said.get("joined") == "session/one" and said.get("set_up") is True and world.has(two, "fern")
           and world.git(two, "rev-parse", "HEAD") == world.git(one, "rev-parse", "HEAD"),
           f"an instance set up from another place: join did not bring it here as it is: {code} {said.get('joined')} "
           f"{err[:120]}")
    said = world.sync(two, "push")
    world.save(two, "moss", "Moss")
    world.sync(two, "push")
    again = world.sync(one, "pull")
    expect(said.get("pushed") is True and {"manifest.json", f"{plants}/fern.md", f"{plants}/moss.md"} <= world.files(kept)
           and world.has(one, "moss"),
           f"an instance brought here by join: the places did not end up with the same instance on the main branch: {said} "
           f"{again}")
    code, _, err = world.run(SETUP, two, "join")
    expect(code == 1, f"join in an instance that is set up: it did not say so: {code} {err[:120]}")
    (two / "manifest.json").unlink()
    code, said, err = world.run(SETUP, two, "join")
    back, _, _ = world.run(SETUP, two, "restore", "--attested")
    expect(code == 1 and not said and "restore puts it back" in err and back == 0 and (two / "manifest.json").is_file(),
           f"join in an instance that has lost its manifest.json: it did not say that restore puts it back: {code} "
           f"{err[:120]}")

    # An empty folder given the address of the repository that holds the instance, as the plugin's page has it for an
    # empty folder. Setup does not make a second instance there, which could never be sent: join brings the one there.
    # They looked round in that folder first, with the samples, and none of those is left beside their own records.
    empty = world.base / "an-empty-folder" / C
    empty.parent.mkdir()
    tried, _, _ = world.run(SETUP, empty, "try")
    lent = whole(empty)
    world.git(empty.parent, "init", "-q", "-b", "main")
    world.git(empty.parent, "remote", "add", "origin", str(kept))
    _, found, _ = world.run(SETUP, empty, "look")
    code, said, err = world.run(SETUP, empty, "start", *BESIDE)
    joined, brought, _ = world.run(SETUP, empty, "join")
    expect(found.get("set_up_there") == "main" and code == 1 and not said and joined == 0
           and brought.get("joined") == "main" and world.has(empty, "moss")
           and world.sync(empty, "pull").get("uncommitted") is None,
           f"an empty folder given the address of the instance's repository: a second instance was made, or the one there "
           f"was not brought here: {found.get('set_up_there')} {code} {joined} {err[:120]}")
    expect(tried == 0 and len(lent) > 5 and world.git(empty, "status", "--porcelain", "--untracked-files=all") == "",
           f"an instance brought to a folder they were looking round in: what was put there for that is still there: "
           f"{tried} {world.git(empty, 'status', '--porcelain')[:120]}")

    # The same where that repository has been made public since. It is told as theirs, nothing is asked, and it is
    # brought here, with its kind, so that nothing more is saved there unheard. Git finds here what is asked of GitHub.
    public = world.base / "made-public-since" / C
    public.parent.mkdir()
    world.git(public.parent, "init", "-q", "-b", "main")
    world.git(public.parent, "remote", "add", "origin", "https://github.com/made_up/set-up-elsewhere.git")
    tool = world.base / "bin" / "gh"
    as_it_was = tool.read_text(encoding="utf-8")
    tool.write_text("#!/bin/sh\necho '{\"private\": false, \"fork\": false}'\n", encoding="utf-8")
    noted = world.base / "fetched"
    noted.write_text("", encoding="utf-8")
    wrapper = stand_in(world, FETCHES_FROM_HERE.replace("HERE", str(world.base)))
    _, found, _ = world.run(SETUP, public, "look")
    code, step, _ = world.run(SETUP, public, "ask")
    joined, brought, err = world.run(SETUP, public, "join")
    fetched = noted.read_text(encoding="utf-8")
    world.git(world.base, "clone", "-q", str(world.kept("github", "a-big-project")), "a-big-project")
    project = world.base / "a-big-project"
    world.git(project, "commit", "-q", "--allow-empty", "-m", "A project")
    world.git(project, "remote", "set-url", "origin", "https://github.com/made_up/a-big-project.git")
    _, big, _ = world.run(SETUP, project, "look")
    waited = noted.read_text(encoding="utf-8") != fetched
    wrapper.unlink()
    tool.write_text(as_it_was, encoding="utf-8")
    expect(found.get("kind") == "public" and found.get("set_up_there") == "main" and code == 0
           and step.get("step") == "found" and joined == 0 and brought.get("kind") == "public"
           and "Looking again" in str(brought.get("do")) and world.has(public, "moss"),
           f"an instance whose repository is public now: another place was not told that it is there, or does not say "
           f"that it is public: {found.get('kind')} {found.get('set_up_there')} {code} {step.get('step')} {joined} "
           f"{brought.get('kind')} {err[:120]}")
    expect(big.get("kind") == "public" and not waited,
           f"a clone of a public project: every branch of it was fetched before a word was said: {big.get('kind')}")

    # A folder with work of its own that the instance did not begin from is left exactly as it is, and so is what was
    # put there for looking round.
    own = world.base / "work-of-its-own"
    own.mkdir()
    world.run(SETUP, own, "try")
    lent = whole(own / C)
    world.git(own, "init", "-q", "-b", "main")
    world.git(own, "remote", "add", "origin", str(kept))
    (own / "notes.md").write_text("Something of mine.\n", encoding="utf-8")
    world.git(own, "add", "notes.md")
    world.git(own, "commit", "-q", "-m", "A note")
    head = world.git(own, "rev-parse", "HEAD")
    code, said, err = world.run(SETUP, own, "join")
    began, _, _ = world.run(SETUP, own, "start", *BESIDE)
    expect(code == 5 and not said and "did not begin from" in err and began == 1
           and world.git(own, "rev-parse", "HEAD") == head and len(lent) > 5 and whole(own / C) == lent
           and world.git(own, "status", "--porcelain") == f"?? {C}/",
           f"a folder with work of its own, where the instance is kept: join or start changed it: {code} {began} "
           f"{err[:120]}")

    # Setup run in two places before either had the other's: each wrote and committed before anything of the
    # other's was where the instance is kept, and each waits on a branch of its own. A new place takes the one set
    # up first. Once the other place has brought the two together, a branch that waited from its own setup is
    # the instance's too, and is tidied away like any other.
    kept = with_a_readme("set-up-twice")
    places = []
    for number, (name, when) in enumerate((("one", "2030-01-01T09:00:00+00:00"), ("two", "2030-01-01T10:00:00+00:00"))):
        place = world.place(f"set-up-twice-{name}", kept, f"session/{name}")
        code, said, err = world.run(SETUP, place, "start", *BESIDE, "--no-commit")
        if code != 0:
            raise RuntimeError(f"set-up-twice-{name}: setup did not write its files: {err[:160]}")
        world.git(place, "add", "-A")
        world.env["GIT_COMMITTER_DATE"] = when
        world.git(place, "commit", "-q", "-m", f"instance: set up\n\nSkill: centered-setup {version()}\n\n{NAMES}")
        del world.env["GIT_COMMITTER_DATE"]
        places.append(place)
    first, second = places
    world.save(second, "sage", "Sage")
    world.git(first, "push", "-q", "origin", "HEAD:refs/heads/session/one")
    world.git(second, "push", "-q", "origin", "HEAD:refs/heads/session/two", "HEAD:refs/heads/session/two-earlier")
    third = world.base / "set-up-twice-three" / C
    world.git(world.base, "clone", "-q", str(kept), str(third.parent))
    _, found, _ = world.run(SETUP, third, "look")
    code, said, _ = world.run(SETUP, third, "join")
    expect(found.get("set_up_there") == "session/one" and code == 0 and said.get("joined") == "session/one",
           f"setup run in two places, each waiting on a branch of its own: a new place did not take the one set "
           f"up first: {found.get('set_up_there')} {code}")
    world.sync(third, "push")
    world.sync(second, "push")
    world.sync(third, "pull")
    world.save(third, "rue", "Rue")
    said = world.sync(third, "push")
    expect(world.has(third, "sage") and f"{plants}/sage.md" in world.files(kept)
           and set(world.branches(kept)) == {"main"},
           f"two setups brought together: a branch that waited from one of them was not taken for the instance's, and "
           f"is still there: {said} {sorted(world.branches(kept))}")

    # A repository that holds something else with a list of skills where an instance's would be, and no settings page
    # of an instance. An empty folder given its address is not told that the person's instance is kept there, and nothing
    # is brought in.
    kept = world.kept("github", "another-kind")
    seed = world.base / "another-kind-begun"
    (seed / C).mkdir(parents=True)
    world.git(seed, "init", "-q", "-b", "main")
    (seed / C / "manifest.json").write_text('{"name": "A made-up pack of tools", "skills": ["search"]}\n', encoding="utf-8")
    world.git(seed, "add", "-A")
    world.git(seed, "commit", "-q", "-m", "A pack of tools")
    world.git(seed, "push", "-q", str(kept), "main")
    empty = world.base / "another-kind-here"
    empty.mkdir()
    world.git(empty, "init", "-q", "-b", "main")
    world.git(empty, "remote", "add", "origin", str(kept))
    _, found, _ = world.run(SETUP, empty, "look")
    code, _, _ = world.run(SETUP, empty, "join")
    expect("set_up_there" not in found and code == 2 and not (empty / C).exists(),
           f"a repository that holds something else with a list of skills: an empty folder was told that an instance "
           f"is kept there, or it was brought in: {found.get('set_up_there')} {code}")


def own_page(world: World) -> None:
    """An instance has none of Centered's pages. A CLAUDE.md at the top of the
    repository is the person's own, like everything else beside the instance,
    and neither place's lines in it are dropped."""
    kept, one = a_copy(world, "own-page")
    world.write(one, "../CLAUDE.md", "# Notes of my own\n\n- Call the cat Biscuit.\n", "notes: a page of my own")
    world.sync(one, "push")
    two = world.place("own-page-two", kept, "session/two")
    world.sync(two, "pull")
    for place, line in ((one, "- Never suggest recipes with nuts.\n"), (two, "- Tuesdays are for the allotment.\n")):
        page = place.parent / "CLAUDE.md"
        page.write_text(page.read_text(encoding="utf-8") + line, encoding="utf-8")
        world.git(place, "commit", "-q", "-am", f"notes: one more line\n\nSkill: plain-text-records\n\n{NAMES}")
    world.sync(one, "push")
    said = world.sync(two, "push")
    everything = "\n".join(world.held(kept, shown) for shown in world.files(kept)
                           if shown == "../CLAUDE.md" or shown.startswith("set-aside/"))
    expect("took_remote" not in said and "recipes with nuts" in everything and "for the allotment" in everything
           and [each.get("path") for each in said.get("both_kept", [])] == ["../CLAUDE.md"],
           f"a page of the person's own beside the instance: it was taken for one of Centered's, and a line was "
           f"dropped: {said}")


def odd_places(world: World) -> None:
    """Places that are not on a branch of the usual kind, and a remote that
    will take nothing on its main branch."""
    kept, one = a_copy(world, "odd")

    # A branch that shares its name with a tag, which git's short names tell apart as heads/NAME.
    tagged = world.place("odd-tagged", kept, "v1")
    world.git(tagged, "tag", "v1")
    head = world.save(tagged, "fern", "Fern")
    said = world.sync(tagged, "push")
    expect(said == {"branch": "v1", "other_branch": "main", "pushed": True} and world.branches(kept) == {"main": head},
           f"a branch named as a tag is: what was saved there did not go to main under the branch's own name: {said}")

    # A place on no branch at all, where an app checked out a commit by itself.
    loose = world.place("odd-loose", kept)
    world.git(loose, "checkout", "-q", "--detach")
    world.save(one, "ivy", "Ivy")
    world.sync(one, "push")
    said = world.sync(loose, "pull")
    expect("branch" not in said and said.get("pulled") == 2 and world.has(loose, "ivy"),
           f"a place on no branch: it did not bring in what the main branch has: {said}")
    head = world.save(loose, "moss", "Moss")
    said = world.sync(loose, "push")
    expect(said.get("pushed") is True and world.branches(kept) == {"main": head}
           and world.git(loose, "symbolic-ref", "--quiet", "HEAD", ok=False) == "",
           f"a place on no branch: what it saved did not go to main, or it was put on a branch: {said}")
    world.refuses_main(kept)
    world.save(loose, "sage", "Sage")
    said = world.sync(loose, "push")
    expect(said.get("pushed") is False and said.get("waiting_to_push") == 1 and "waiting_for_main" not in said
           and world.branches(kept) == {"main": head},
           f"a place on no branch, where the remote will not take main: it does not say what is waiting: {said}")
    world.refuses_main(kept, False)
    world.sync(loose, "push")

    # A place on no branch, sending to a remote with nothing in it that does not say where it starts: main is made.
    bare = world.kept("elsewhere", "odd-nothing-yet", says=False)
    world.git(loose, "remote", "set-url", "origin", str(bare))
    world.looked_at(loose)
    said = world.sync(loose, "push")
    expect(said.get("pushed") is True and world.branches(bare) == {"main": world.git(loose, "rev-parse", "HEAD")},
           f"a place on no branch, and a remote with nothing in it: main was not made there: {said} "
           f"{sorted(world.branches(bare))}")
    world.git(loose, "remote", "set-url", "origin", str(kept))
    world.looked_at(loose)
    world.sync(loose, "pull")

    # All that the main branch lacks is on another place's own branch: nothing of this place's waits.
    world.sync(one, "pull")
    world.refuses_main(kept)
    world.save(one, "orchid", "Orchid")
    said = world.sync(one, "push")
    expect(said.get("waiting_for_main") == 1, f"a remote that will not take main: {said}")
    plain = world.place("odd-plain", kept)
    said = world.sync(plain, "pull")
    expect(said.get("also_from") == ["session/one"] and world.has(plain, "orchid") and "pushed" not in said
           and "waiting_to_push" not in said and said.get("waiting_for_main") == 1,
           f"a place that only brought in another's branch, where the remote will not take main: it says something "
           f"of its own could not be sent: {said}")
    world.refuses_main(kept, False)
    said = world.sync(plain, "push")
    expect(said.get("pushed") is True and "waiting_for_main" not in said
           and world.branches(kept).get("main") == world.git(plain, "rev-parse", "HEAD"),
           f"once the remote takes main again, what waited beside it did not go there: {said}")

    # Files not committed stand in the way of bringing two places together:
    # what is committed here is sent to this place's own branch meanwhile.
    two = world.place("odd-two", kept, "session/two")
    world.sync(two, "pull")
    world.save(one, "sorrel", "Sorrel")
    world.sync(one, "pull")
    world.sync(one, "push")
    main = world.branches(kept)["main"]
    world.save(two, "thyme", "Thyme")
    page = two / "records" / "interests" / "houseplants" / "plants" / "fern.md"
    page.write_text(page.read_text(encoding="utf-8") + "\nhalf a line\n", encoding="utf-8")
    said = world.sync(two, "push")
    expect(said.get("uncommitted") == ["records/interests/houseplants/plants/fern.md"] and "waiting_to_push" not in said
           and "half a line" in page.read_text(encoding="utf-8")
           and world.branches(kept).get("session/two") == world.git(two, "rev-parse", "HEAD")
           and world.branches(kept)["main"] == main,
           f"files not committed in the way: what was committed was not sent to the place's own branch, or "
           f"something else was touched: {said}")
    world.git(two, "commit", "-q", "-am", f"houseplants: the fern\n\nSkill: plain-text-records\n\n{NAMES}")
    said = world.sync(two, "push")
    expect(said.get("pushed") is True and world.branches(kept)["main"] == world.git(two, "rev-parse", "HEAD")
           and world.has(two, "sorrel"),
           f"once the files are committed, the two places were not brought together on main: {said}")


def beside_other_things(world: World) -> None:
    """A repository that holds other things of the person's own: a plan, a
    manifest.json of another kind, something staged and something not
    saved. Setup goes ahead there once they have said so. The instance is
    in its own folder at the top, and nothing of theirs is taken for the
    instance's, committed or changed. An instance's folder that is not at the top
    of the repository it is in is not kept in step at all."""
    moss = "records/interests/houseplants/plants/moss.md"
    kept = world.kept("github", "with-notes")
    top = world.base / "with-notes"
    (top / "notes").mkdir(parents=True)
    world.git(top, "init", "-q", "-b", "main")
    world.git(top, "remote", "add", "origin", str(kept))
    theirs = '{"manifest_version": 3, "name": "A made-up extension"}\n'
    (top / "plan.md").write_text("# The plan\n", encoding="utf-8")
    (top / "list.jsonl").write_text('{"to": "begin"}\n', encoding="utf-8")
    (top / "manifest.json").write_text(theirs, encoding="utf-8")
    world.git(top, "add", "-A")
    world.git(top, "commit", "-q", "-m", "A plan, a list and an extension")
    world.git(top, "push", "-q", "origin", "main")
    (top / "staged.md").write_text("Staged, and not the instance's.\n", encoding="utf-8")
    world.git(top, "add", "staged.md")
    (top / "notes" / "draft.md").write_text("Half done.\n", encoding="utf-8")
    place = top / C

    def untouched() -> bool:
        """What is theirs is as it was: the files, what is staged, and what is not saved."""
        return (top / "manifest.json").read_text(encoding="utf-8") == theirs \
            and world.git(top, "status", "--porcelain", "--untracked-files=all", "--", ".", f":!{C}") \
            == "A  staged.md\n?? notes/draft.md"

    # Before setup, none of the scripts takes the repository for an instance, whatever it holds.
    for script, words in ((SYNC, ["pull"]), (SYNC, ["push"]), (CHECKUP, [])):
        code, said, _ = world.run(script, top, *words)
        expect(code == 1 and not said, f"a repository that holds other things: {script.name} took it for an instance: "
                                       f"{code} {said}")

    # Setup asks whether the instance goes there, and once they have said so goes ahead, from any folder in it.
    _, found, _ = world.run(SETUP, top, "look")
    _, asks, _ = world.run(SETUP, top / "notes", "ask", "--fresh", *[word for word in BESIDE if word != "--here"])
    code, step, _ = world.run(SETUP, top / "notes", "ask", "--fresh", *BESIDE)
    expect(found.get("set_up") is False and found.get("others", 0) > 0 and "other_manifest" not in found
           and code == 0 and asks.get("place") == "beside" and step.get("step") == "ready",
           f"a repository that holds other things: setup does not ask whether the instance goes there, and then go on: "
           f"others {found.get('others')}, {code} {asks.get('place')} {step.get('step')}")
    code, said, err = world.run(SETUP, top / "notes", "start", *BESIDE)
    expect(code == 0 and said.get("committed") is True and (said.get("sent") or {}).get("pushed") is True
           and (place / "manifest.json").is_file() and not (top / "notes" / C).exists() and untouched(),
           f"a repository that holds other things: setup did not make the instance in its own folder at the top, or "
           f"touched what is theirs: {code} {said.get('sent')} {err[:160]}")
    held = world.files(kept)
    expect({"manifest.json", "settings.md", "../plan.md", "../manifest.json"} <= held
           and not {"../staged.md", "../notes/draft.md"} & held,
           f"a repository that holds other things: what setup sent is not the instance, beside what was there: "
           f"{sorted(held)}")

    # It is kept in step from any folder in it. What is theirs is not sent, and the checkup counts none of it.
    world.save(place, "fern", "Fern")
    said = world.sync(top / "notes", "push")
    (place / moss).write_text("---\nname: Moss\n---\n\n# Moss\n", encoding="utf-8")
    _, printed, _ = world.run(CHECKUP, top)
    unsaved = sorted(fault.get("path") for fault in printed.get("faults", []) if fault.get("check") == "uncommitted")
    expect(said.get("pushed") is True and unsaved == [moss] and untouched()
           and not {"../staged.md", "../notes/draft.md"} & world.files(kept),
           f"a repository that holds other things: what is theirs was sent, or the checkup takes it for the "
           f"instance's: {said} {unsaved}")
    (place / moss).unlink()

    # A file of theirs that two places changed stays theirs: the main line's version stands in it, and the other
    # is shown in the instance. That is so for one whose name ends as the instance's logs do: its lines are not joined.
    world.git(top, "add", "-A")
    world.git(top, "commit", "-q", "-m", "Mine, saved by me")
    world.sync(place, "push")
    two = world.place("with-notes-two", kept, "session/two")
    for at, word in ((place, "desk"), (two, "sofa")):
        for shown in ("plan.md", "list.jsonl"):
            page = at.parent / shown
            page.write_text(page.read_text(encoding="utf-8") + f'{{"from": "the {word}"}}\n', encoding="utf-8")
        world.git(at.parent, "commit", "-q", "-am", f"Mine, from the {word}")
    world.sync(place, "push")
    said = world.sync(two, "push")
    both = {each.get("path"): each.get("kept", "") for each in said.get("both_kept", [])}
    aside = "\n".join(world.held(kept, shown) for shown in both.values() if shown.startswith("set-aside/"))
    expect(said.get("pushed") is True and sorted(both) == ["../list.jsonl", "../plan.md"] and "joined" not in said
           and all(shown.startswith("set-aside/") for shown in both.values())
           and all("the desk" in world.held(kept, f"../{shown}") and "the sofa" not in world.held(kept, f"../{shown}")
                   for shown in ("plan.md", "list.jsonl")) and aside.count("the sofa") == 2,
           f"a file of the person's own that two places changed: it was joined as one of the instance's, or one "
           f"version was lost: {said}")

    # A file of theirs that is changed and not committed, where both places have moved, stands in the way. It is
    # listed by its name as it is, from the top of the instance, whatever that name holds.
    named = "notes/Café at noon.md"
    (top / named).write_text("A first line.\n", encoding="utf-8")
    world.git(top, "add", "--", named)
    world.git(top, "commit", "-q", "-m", "Mine, with a name of my own", "--", named)
    world.save(two, "ivy", "Ivy")
    world.sync(two, "push")
    (top / named).write_text("A first line.\nAnd one not saved.\n", encoding="utf-8")
    said = world.sync(place, "pull")
    expect(said.get("uncommitted") == [f"../{named}"] and "merged" not in said,
           f"a file of the person's own with a space and an accent in its name, not committed: it is not listed "
           f"by its name as it is: {said}")
    world.git(top, "checkout", "-q", "--", named)

    # An instance's folder that is not at the top of the repository it is in, as one put there by hand is. That
    # repository is not the instance's to keep in step: nothing is fetched, brought together or sent, and nothing of
    # the repository's is touched. The checkup takes neither its branches nor its files for the instance's.
    kept = world.kept("github", "a-project")
    outer = world.base / "a-project"
    outer.mkdir()
    world.git(outer, "init", "-q", "-b", "main")
    world.git(outer, "remote", "add", "origin", str(kept))
    (outer / "plan.md").write_text("# The plan\n", encoding="utf-8")
    world.git(outer, "add", "plan.md")
    world.git(outer, "commit", "-q", "-m", "The plan")
    world.git(outer, "push", "-q", "origin", "main")
    world.git(outer, "checkout", "-q", "-b", "work/unfinished")
    inner = outer / "life" / C
    shutil.copytree(place, inner)
    world.git(outer, "add", "-A")
    world.git(outer, "commit", "-q", "-m", "An instance put here by hand")
    world.git(outer, "push", "-q", "origin", "work/unfinished")
    (outer / "staged.md").write_text("Staged for the project, and not the instance's.\n", encoding="utf-8")
    world.git(outer, "add", "staged.md")
    head, there = world.git(outer, "rev-parse", "HEAD"), world.branches(kept)
    for action in ("pull", "push"):
        said = world.sync(inner, action)
        expect(said == {"inside": True} and world.git(outer, "rev-parse", "HEAD") == head
               and world.branches(kept) == there
               and world.git(outer, "status", "--porcelain", "--", "staged.md") == "A  staged.md"
               and world.git(outer, "config", "--get", "core.hooksPath", ok=False) == ""
               and not (outer / ".git" / "hooks" / "pre-commit").exists(),
               f"an instance's folder that is not at the top of its repository: keeping in step ({action}) did "
               f"something there: {said}")
    (inner / "manifest.json").rename(inner / "manifest.json.aside")
    _, found, _ = world.run(SETUP, inner, "look")
    (inner / "manifest.json.aside").rename(inner / "manifest.json")
    expect(found.get("set_up") is False and found.get("set_up_before") is True,
           f"an instance's folder that is not at the top of its repository, with its manifest lost: setup does not "
           f"say it was an instance: set_up_before {found.get('set_up_before')}")
    (outer / "app.md").write_text("The project's own unfinished file.\n", encoding="utf-8")
    (inner / moss).write_text("---\nname: Moss\n---\n\n# Moss\n", encoding="utf-8")
    _, printed, _ = world.run(CHECKUP, inner)
    unsaved = sorted(fault.get("path") for fault in printed.get("faults", []) if fault.get("check") == "uncommitted")
    expect(unsaved == [moss] and not world.off_main(inner),
           f"an instance's folder that is not at the top of its repository: the checkup takes the project's files or "
           f"branches for the instance's: {unsaved} {world.off_main(inner)}")
    settings = (outer / ".git" / "config").read_text(encoding="utf-8")
    world.run(SETUP, inner, "set", "full_name", "Sam", "Hale")
    expect((outer / ".git" / "config").read_text(encoding="utf-8") == settings,
           "an instance's folder that is not at the top of its repository: their new name changed that repository's own "
           "git settings")


def left_out(world: World) -> None:
    """What a rule of the person's own keeps out of git is said, where it is
    beside the instance. In the instance, every page it cannot do without is
    saved all the same."""
    kept = world.kept("github", "a-rule-of-its-own")
    place = world.place("a-rule-of-its-own", kept)
    (place.parent / ".gitignore").write_text("settings.md\n/AGENTS.md\n", encoding="utf-8")
    code, said, err = world.run(SETUP, place, "start", *BESIDE)
    held = world.files(kept)
    expect(code == 0 and said.get("committed") is True and said.get("left_out") == ["../AGENTS.md"]
           and said.get("left_out_why") and {"manifest.json", "settings.md"} <= held and "../AGENTS.md" not in held,
           f"what a rule of the person's own keeps out of git: setup does not say what it left out: {code} "
           f"{said.get('left_out')} {said.get('commit_problem', '')} {err[:120]}")


def every_record_saved(world: World) -> None:
    """A record is saved whatever it is called, and whatever rules git goes by:
    the person's own, those of this clone and those of the whole computer.
    One that git still leaves out is said, by setup and by the checkup."""
    def faults(place: Path) -> dict[str, list[dict]]:
        found: dict[str, list[dict]] = {}
        for fault in world.run(CHECKUP, place)[1].get("faults", []):
            found.setdefault(fault["check"], []).append(fault)
        return found

    def put(place: Path, *names: str) -> None:
        for name in names:
            (place / name).parent.mkdir(parents=True, exist_ok=True)
            text = "---\nname: Kept\n---\n\nKept.\n" if name.endswith(".md") else '{"kept": true}\n'
            (place / name).write_text(text, encoding="utf-8")

    def rules(place: Path, name: str) -> str:
        """Rules in the three places git reads them from."""
        theirs = "# Mine\nbuild/\n*-workspace/\n.an-app/\n"
        (place.parent / ".gitignore").write_text(theirs, encoding="utf-8")
        (place.parent / ".git" / "info").mkdir(exist_ok=True)
        (place.parent / ".git" / "info" / "exclude").write_text("tmp/\n", encoding="utf-8")
        whole = world.base / f"rules-of-the-computer-{name}"
        whole.write_text("feedback.json\nscratch/\n", encoding="utf-8")
        world.git(place.parent, "config", "core.excludesFile", str(whole))
        return theirs

    interests = "records/interests"
    under = [f"{interests}/shed/build/roof.md", f"{interests}/pottery/glaze-workspace/tests.jsonl",
             f"{interests}/woodwork/tmp/shelf-plan.md", f"{interests}/pottery/feedback.json",
             f"{interests}/scratch/projects/maze-game.md"]
    app = f"{interests}/.an-app/state.json"

    # Records that were there before setup, and one saved after it.
    kept = world.kept("github", "names-in-the-rules")
    place = world.place("names-in-the-rules", kept)
    theirs = rules(place, "one")
    put(place, *under, app)
    code, said, err = world.run(SETUP, place, "start", *BESIDE)
    held = world.files(kept)
    expect(code == 0 and said.get("committed") is True and ".gitignore" in said.get("wrote", [])
           and "records_left_out" not in said and "left_out" not in said and {*under, ".gitignore"} <= held,
           f"records whose names a rule leaves out: not every one was saved and sent: {code} "
           f"{sorted({*under, '.gitignore'} - held)} {said.get('records_left_out')} {said.get('commit_problem', '')} "
           f"{err[:120]}")
    expect("../.gitignore" not in said.get("wrote", []) and app not in held
           and (place.parent / ".gitignore").read_text(encoding="utf-8") == theirs,
           "records whose names a rule leaves out: the person's own rules were changed, or an app's file was let through")
    expect(not faults(place), f"records whose names a rule leaves out: the checkup finds a fault: {faults(place)}")
    put(place, f"{interests}/shed/build/door.md")
    world.git(place, "add", "--", f"{interests}/shed/build/door.md", ok=False)
    expect(world.git(place, "diff", "--cached", "--name-only", "--relative") == f"{interests}/shed/build/door.md",
           "a record saved after setup, under a name a rule leaves out: git does not take it")

    # An instance set up before its folder said so: the checkup lists each of them, by the rule that does it.
    kept, place = a_copy(world, "no-rules-of-its-own", None)
    world.git(place, "rm", "-q", "--ignore-unmatch", "--", ".gitignore")
    world.git(place, "commit", "-q", "--allow-empty", "-m", "As an older release left it")
    rules(place, "two")
    put(place, *under, app)
    listed = {(fault["path"], fault.get("line"), *fault.get("files", [])) for fault in
              faults(place).get("ignored-records", [])}
    whole = str(world.base / "rules-of-the-computer-two")
    expect(listed == {("../.gitignore", 2, under[0]), ("../.gitignore", 3, under[1]),
                      ("../.git/info/exclude", 1, under[2]), (whole, 1, under[3]), (whole, 2, under[4])},
           f"records a rule leaves out: the checkup does not list each with its rule: {sorted(listed)}")
    code, said, err = world.run(SETUP, place, "let-through")
    code_again, again, _ = world.run(SETUP, place, "let-through")
    found = faults(place)
    expect(code == 0 and said == {"wrote": [".gitignore"]} and code_again == 0 and again == {"wrote": []}
           and "ignored-records" not in found
           and set(under) <= {fault["path"] for fault in found.get("uncommitted", [])},
           f"records a rule leaves out: git does not take them once the instance says so: {code} {said} {again} "
           f"{found.get('ignored-records')} {err[:120]}")

    # What Centered keeps beside the records, in an instance whose .gitignore speaks of the records alone. A skill of
    # the person's own may leave a file out.
    kept, place = a_copy(world, "beside-the-records", None)
    page = place / ".gitignore"
    now = page.read_text(encoding="utf-8")
    first = now.index("!/catalogs/")
    before = "# Git saves every record, whatever a rule anywhere else leaves out.\n" + now[now.index("!/records/"):first]
    page.write_text(f"# Theirs\n{before}*.key\n", encoding="utf-8")
    world.git(place, "commit", "-q", "-am", "As an older release left it")
    (place.parent / ".gitignore").write_text("reports/\noutbox/\ndrafts/\n", encoding="utf-8")
    beside, own = ["outbox/a-wish.md", "reports/usage/2026-11.json"], "skills/moss-user/drafts/one.md"
    put(place, *beside, own)
    listed = {(fault["path"], fault.get("line"), *fault.get("files", [])) for fault in
              faults(place).get("ignored-records", [])}
    expect(listed == {("../.gitignore", 1, beside[1]), ("../.gitignore", 2, beside[0])},
           f"what is kept beside the records and a rule leaves out: the checkup does not list it: {sorted(listed)}")
    code, said, err = world.run(SETUP, place, "let-through")
    again = world.run(SETUP, place, "let-through")[1]
    found = faults(place)
    expect(code == 0 and said == {"wrote": [".gitignore"]} and again == {"wrote": []} and "ignored-records" not in found
           and page.read_text(encoding="utf-8") == f"# Theirs\n{now}*.key\n",
           f"what is kept beside the records and a rule leaves out: the instance's own rules do not let it through, or "
           f"more was changed: {code} {said} {again} {found.get('ignored-records')} {err[:120]}")
    world.git(place, "add", "--", *beside)
    world.git(place, "add", "--", own, ok=False)
    expect(world.git(place, "diff", "--cached", "--name-only", "--relative").splitlines() == beside,
           "what is kept beside the records and a rule left out: git does not take it, or takes a skill's own file")

    # What the instance's own rules cannot bring back in: a rule beside the records, and a repository among them,
    # with something committed in it or nothing yet.
    kept = world.kept("github", "a-rule-beside")
    place = world.place("a-rule-beside", kept)
    letters, songs = (f"{interests}/{name}" for name in ("letters", "songs"))
    put(place, f"{interests}/notes/one.md", f"{interests}/pottery/bowl.md", f"{letters}/old.md", f"{songs}/first.md")
    (place / interests / "notes" / ".gitignore").write_text("*.md\n", encoding="utf-8")
    for folder in (letters, songs):
        subprocess.run(["git", "init", "-q", str(place / folder)], env=world.env, check=True, capture_output=True)
    for words in (["add", "-A"], ["commit", "-q", "-m", "Letters"]):
        subprocess.run(["git", *words], cwd=place / letters, env=world.env, check=True, capture_output=True)
    code, said, err = world.run(SETUP, place, "start", *BESIDE)
    found, held = faults(place), world.files(kept)
    missing = [fault for check in ("ignored-records", "own-repository") for fault in found.get(check, [])]
    expect(code == 0 and said.get("committed") is True and f"{interests}/pottery/bowl.md" in held
           and not {letters, songs} & held,
           f"a git repository among the records: the others were not saved, or a link to it was: {code} "
           f"{said.get('commit_problem', '')} {sorted(name for name in held if name.startswith(interests))} {err[:120]}")
    expect(said.get("records_left_out") == missing and "uncommitted" not in found
           and [(fault["path"], fault.get("files")) for fault in missing]
           == [(f"{interests}/notes/.gitignore", [f"{interests}/notes/one.md"]), (letters, None), (songs, None)],
           f"records that git still does not take: setup and the checkup do not say which: "
           f"{said.get('records_left_out')} {missing} {found.get('uncommitted')}")

    # An instance that has a link to such a folder already: that is what is said, and not that a file is to be saved.
    world.git(place, "add", "--", letters)
    world.git(place, "commit", "-q", "-m", "A link", "--", letters)
    put(place, f"{letters}/new.md")
    found = faults(place)
    expect(letters in {fault["path"] for fault in found.get("own-repository", [])} and "uncommitted" not in found,
           f"a link to a git repository among the records: the checkup asks for what is in it to be committed, which "
           f"cannot be done: {found}")


def hidden_by_a_rule(world: World) -> None:
    """A repository whose own rules hide every name that begins with a dot,
    the instance's folder with them, and any folder of records: setup says at
    the end of that file that its folder is kept, and changes nothing else
    in it, so the instance is committed and sent, and so is a record made later."""
    kept = world.kept("github", "hides-dots")
    place = world.place("hides-dots", kept)
    rules = ".*\n!.gitignore\nrecords/"
    (place.parent / ".gitignore").write_text(rules, encoding="utf-8")
    code, said, err = world.run(SETUP, place, "start", *BESIDE)
    after = (place.parent / ".gitignore").read_text(encoding="utf-8")
    world.save(place, "fern", "Fern")
    sent = world.sync(place, "push")
    _, printed, _ = world.run(CHECKUP, place)
    held = world.files(kept)
    expect(code == 0 and said.get("committed") is True and "../.gitignore" in said.get("wrote", [])
           and "left_out" not in said and after.startswith(rules + "\n")
           and after.endswith("!/.centered/\n!/.centered/**\n") and sent.get("pushed") is True
           and {"manifest.json", "settings.md", "../.gitignore"} <= held
           and any(name.startswith("records/interests/") for name in held)
           and not [fault for fault in printed.get("faults", []) if fault.get("check") == "ignored-records"],
           f"a repository whose own rules hide the instance's folder: setup did not let it through, or changed their "
           f"rules: {code} {said.get('commit_problem', '')} {said.get('wrote')} {sorted(held)[:8]} {err[:120]}")


def pages_at_the_top(world: World, plain: Path) -> None:
    """The two pages that go at the top of a person's repository, beside the
    instance's folder. One is for the person: written once, and theirs from
    then on. One leads an assistant to Centered, and is kept as Centered
    has it. A page the person already has is left as it is."""
    commands = TOP / "skills" / "skill-updates" / "scripts" / "skill_sync.py"
    assets = TOP / "skills" / "centered-setup" / "assets"
    welcome = (assets / "top-README.md").read_text(encoding="utf-8")
    leads = (assets / "top-AGENTS.md").read_text(encoding="utf-8")
    both = {"../AGENTS.md", "../README.md"}

    def at_top(top: Path) -> dict[str, str]:
        return {path.name: path.read_text(encoding="utf-8") for path in top.iterdir() if path.is_file()}

    kept = world.kept("github", "pages")
    place = world.place("pages", kept)
    top = place.parent
    code, said, err = world.run(SETUP, place, "start", *BESIDE)
    expect(code == 0 and said.get("committed") is True and both <= set(said.get("wrote", []))
           and at_top(top) == {"README.md": welcome, "AGENTS.md": leads} and both <= world.files(kept)
           and world.git(top, "status", "--porcelain") == "",
           f"the pages at the top of a new repository: setup did not write, commit and send both: {code} "
           f"{said.get('wrote')} {sorted(at_top(top))} {err[:120]}")
    # Where Centered is on this machine is noted in the clone's own git settings, as the page for an assistant says.
    expect(world.git(top, "config", "--local", "--get", "centered.home", ok=False) == str(TOP)
           and "git config --get centered.home" in leads,
           "the pages at the top: keeping in step did not note where Centered is on this machine, for the page "
           f"that leads an assistant there: {world.git(top, 'config', '--local', '--get', 'centered.home', ok=False)!r}")

    # The person's page is theirs: changed, it stays as they have it. The assistant's is written again.
    (top / "README.md").write_text("# Mine now\n", encoding="utf-8")
    (top / "AGENTS.md").unlink()
    _, said, _ = world.run(commands, place, "commands")
    expect(said.get("commands") == {"written": ["../AGENTS.md"]}
           and at_top(top) == {"README.md": "# Mine now\n", "AGENTS.md": leads},
           f"the pages at the top: the person's own changes did not stand, or the page for an assistant was not "
           f"written again: {said}")
    # Removed, the person's page stays away: git's history says that the repository had one.
    world.git(top, "rm", "-q", "-f", "README.md")
    world.git(top, "commit", "-q", "-m", "No page here", "--", "README.md")
    _, said, _ = world.run(commands, place, "commands")
    expect(said == {"commands": {}} and sorted(at_top(top)) == ["AGENTS.md"],
           f"the pages at the top: the page a person removed was written again: {said}")
    # Where only a part of that history is here, git cannot say, and the page is not written.
    world.sync(place, "push")
    part = world.base / "pages-part-of-the-history"
    world.git(world.base, "clone", "-q", "--depth", "1", kept.as_uri(), str(part))
    _, said, _ = world.run(commands, part / C, "commands")
    expect(world.git(part, "rev-parse", "--is-shallow-repository") == "true" and said == {"commands": {}}
           and sorted(at_top(part)) == ["AGENTS.md"],
           f"the pages at the top, with only a part of the history here: the page a person removed was written "
           f"again: {said}")

    # An instance from before these pages gets both, the next time its commands are written.
    kept = world.kept("github", "pages-from-before")
    place = world.place("pages-from-before", kept)
    top = place.parent
    before = world.base / "centered-before-the-pages"
    shutil.copytree(plain, before)
    for page in ("top-README.md", "top-AGENTS.md"):
        (before / "skills" / "centered-setup" / "assets" / page).unlink()
    code, said, err = world.run(before / INSIDE["setup"], place, "start", *BESIDE)
    expect(code == 0 and said.get("committed") is True and not at_top(top),
           f"the pages at the top: a made-up Centered from before them could not set an instance up without them: "
           f"{code} {sorted(at_top(top))} {err[:120]}")
    _, said, _ = world.run(commands, place, "commands")
    expect(said.get("commands") == {"written": ["../AGENTS.md", "../README.md"]}
           and at_top(top) == {"README.md": welcome, "AGENTS.md": leads},
           f"the pages at the top: an instance from before them did not get both: {said}")

    # Pages the person already has are theirs, however a name is spelled: nothing goes over one, or beside it.
    kept = world.kept("github", "pages-of-their-own")
    place = world.place("pages-of-their-own", kept)
    top = place.parent
    theirs = {"Readme.txt": "Mine.\n", "AGENTS.md": "# How we work here\n"}
    for name, text in theirs.items():
        (top / name).write_text(text, encoding="utf-8")
    code, said, err = world.run(SETUP, place, "start", *BESIDE)
    expect(code == 0 and said.get("committed") is True and at_top(top) == theirs and not both & set(said.get("wrote", []))
           and not {"../Readme.txt", "../AGENTS.md", "../README.md"} & world.files(kept),
           f"pages of the person's own at the top: setup wrote over one or beside one, or committed theirs: {code} "
           f"{said.get('wrote')} {sorted(at_top(top))} {err[:120]}")


def only_its_own(world: World) -> None:
    """Setup's commit holds what setup wrote, and nothing else that was staged."""
    kept = world.kept("github", "staged-before")
    folder = world.place("staged-before", kept)
    (folder.parent / "README.md").write_text("# Mine, and not finished\n", encoding="utf-8")
    world.git(folder.parent, "add", "README.md")
    code, said, err = world.run(SETUP, folder, "start", *BESIDE)
    held = world.git(folder, "show", "--name-only", "--format=", "HEAD", ok=False).splitlines()
    expect(code == 0 and said.get("committed") is True and f"{C}/manifest.json" in held and "README.md" not in held
           and world.git(folder.parent, "status", "--porcelain", "--", "README.md") == "A  README.md",
           f"something staged before setup: it went into setup's commit, or is no longer staged: {held[:6]} "
           f"{err[:120]}")


def may_not_send(world: World) -> None:
    """A place that may bring things in and send nothing says so before anything is saved, and why."""
    kept, first = a_copy(world, "may-not-send", None)
    world.git(first, "config", "--local", "--unset", "centered.sends", ok=False)
    before = world.branches(kept)
    there = "fatal: unable to access 'https://github.com/made_up/my-harbor.git/': "
    for why, said in (("blocked", f"{there}The requested URL returned error: 403\n"),
                      ("blocked", f"{there}CONNECT tunnel failed, response 403\n"),
                      ("blocked", "remote: access denied by the git proxy: this repository is not one of this session's.\n"
                                  f"{there}The requested URL returned error: 403\n"),
                      ("sign_in", "fatal: could not read Username for 'https://github.com': terminal prompts disabled\n"),
                      ("refused", "remote: Permission to made_up/my-harbor.git denied to rowan-hale.\n"
                                  f"{there}The requested URL returned error: 403\n")):
        world.turned_away("push", said)
        pulled = world.sync(first, "pull")
        expect(pulled == {"branch": "main", "can_send": False, "why": why},
               f"a place that may not send ({why}): a pull does not say so before anything is saved: {pulled}")
        world.turned_away("fetch", said)
        pulled = world.sync(first, "pull")
        expect(pulled == {"branch": "main", "reached": False, "why": why},
               f"a place that may not reach where the instance is kept ({why}): it does not say why: {pulled}")
    world.turned_away("push", f"{there}Could not resolve host: github.com\n")
    pulled = world.sync(first, "pull")
    expect(pulled == {"branch": "main"}, f"a send that failed for a reason git's words do not tell: more is said: {pulled}")
    world.save(first, "clover", "Clover")
    world.turned_away("push", f"{there}The requested URL returned error: 403\n")
    sent = world.sync(first, "push")
    expect(sent == {"branch": "main", "pushed": False, "why": "blocked", "waiting_to_push": 1},
           f"a place that may not send: a push does not say why: {sent}")
    expect(world.branches(kept) == before, "a place that may not send: something was sent to find that out")
    world.turned_away("push", "")
    expect(world.sync(first, "push") == {"branch": "main", "pushed": True},
           "a place that may send again: what was waiting was not sent")
    world.turned_away("push", f"{there}The requested URL returned error: 403\n")
    pulled = world.sync(first, "pull")
    expect(pulled == {"branch": "main"}, f"a place that has sent before is asked again whether it can: {pulled}")
    world.turned_away("push", "")

    # Setup asks before its first question, in a repository that is new and holds nothing yet, or already holds something.
    for name in ("new", "with-a-page"):
        there_too = world.kept("github", f"to-set-up-{name}")
        folder = world.place(f"to-set-up-{name}", there_too, None)
        if name != "new":
            (folder.parent / "a-page.md").write_text("# A page\n", encoding="utf-8")
            world.git(folder, "add", "-A")
            world.git(folder, "commit", "-q", "-m", "A page of their own")
        before = world.branches(there_too)
        world.turned_away("push", "")
        code, found, err = world.run(SETUP, folder, "look")
        expect(code == 0 and found.get("set_up") is False and "cannot_send" not in found,
               f"{name}, a place that may send: setup's look says otherwise, or failed: {found} {err[:120]}")
        for word, said in (("blocked", "The requested URL returned error: 403"), (None, "Could not resolve host: github.com")):
            world.turned_away("push", f"{there}{said}\n")
            code, found, err = world.run(SETUP, folder, "look")
            expect(code == 0 and found.get("cannot_send") == word,
                   f"{name}, git said {said!r}: setup's look has cannot_send {found.get('cannot_send')!r} {err[:120]}")
        expect(world.branches(there_too) == before and not folder.exists(),
               f"{name}: setup's look sent something or wrote something here")
    world.turned_away("push", "")


def not_sent(world: World, plain: Path) -> None:
    """Setup says so when what it committed could not be sent on."""
    plugin = world.base / "a-plugin-that-cannot-send"
    shutil.copytree(plain, plugin)
    # Run, it prints something that reads as sent, and ends as a script that failed does.
    script = plugin / INSIDE["sync"]
    text, runs, _ = script.read_text(encoding="utf-8").partition('if __name__ == "__main__":\n')
    script.write_text(f"{text}{runs}    print('{{\"pushed\": true}}')\n"
                      "    print('this made-up script cannot send', file=sys.stderr)\n    sys.exit(2)\n",
                      encoding="utf-8")
    place = world.place("cannot-send", world.kept("github", "cannot-send"))
    code, said, err = world.run(plugin / INSIDE["setup"], place, "start", *BESIDE)
    expect(code == 0 and said.get("committed") is True and "sent" not in said
           and said.get("send_problem") == "this made-up script cannot send" and "send_problem" in said.get("then", ""),
           f"a send that could not be made: setup does not say so: sent {said.get('sent')!r}, "
           f"send_problem {said.get('send_problem')!r}, then {said.get('then')!r} {err[:120]}")


def begun_apart(world: World) -> None:
    """A folder begun by itself, with git init, for a repository that was
    begun too: with a page or two, as a host offers to, or with more."""
    kept = world.kept("github", "begun-with-a-readme")
    seed = world.base / "a-readme"
    seed.mkdir()
    world.git(seed, "init", "-q", "-b", "main")
    (seed / "README.md").write_text("# My records\n", encoding="utf-8")
    (seed / ".gitignore").write_text(".DS_Store\n", encoding="utf-8")
    world.git(seed, "add", "-A")
    world.git(seed, "commit", "-q", "-m", "Initial commit")
    world.git(seed, "push", "-q", str(kept), "main")
    top = world.base / "begun-apart"
    top.mkdir()
    world.git(top, "init", "-q", "-b", "main")
    world.git(top, "remote", "add", "origin", str(kept))
    (top / "README.md").write_text("# Harbor\n\nMine.\n", encoding="utf-8")
    world.git(top, "add", "README.md")
    world.git(top, "commit", "-q", "-m", "A page of my own")
    folder = top / C
    code, said, err = world.run(SETUP, folder, "start", *BESIDE)
    sent = said.get("sent") or {}
    expect(code == 0 and said.get("committed") is True and sent.get("pushed") is True and "uncommitted" not in sent
           and {"../README.md", "../.gitignore", "manifest.json", "settings.md"} <= world.files(kept)
           and world.git(folder, "status", "--porcelain") == "",
           f"a repository begun with a page of its own: the instance was not joined to it and sent: {sent} "
           f"{said.get('send_problem', '')} {err[:120]}")
    aside = [shown for shown in world.files(kept) if shown.startswith("set-aside/")]
    expect("Mine." in (top / "README.md").read_text(encoding="utf-8") and len(aside) == 1
           and "My records" in world.held(kept, aside[0]),
           f"a repository begun with a page this place has too: this place's own does not stand, with the other "
           f"set aside: {aside}")

    # The repository is made anew under the same address, with a page of its own: the instance is joined to it whole.
    shutil.rmtree(kept)
    world.git(world.base, "init", "-q", "--bare", "-b", "main", str(kept))
    anew = world.base / "a-readme-anew"
    anew.mkdir()
    world.git(anew, "init", "-q", "-b", "main")
    (anew / "README.md").write_text("# My records, made again\n", encoding="utf-8")
    world.git(anew, "add", "-A")
    world.git(anew, "commit", "-q", "-m", "Initial commit")
    world.git(anew, "push", "-q", str(kept), "main")
    world.save(folder, "moss", "Moss")
    said = world.sync(folder, "pull")
    expect(said.get("merged") is True and said.get("pushed") is True and world.has(folder, "moss")
           and (folder / "manifest.json").is_file()
           and {"manifest.json", "settings.md", "records/interests/houseplants/plants/moss.md"} <= world.files(kept),
           f"a repository made anew with a page of its own: the instance did not stay whole here and go there: {said}")
    world.save(folder, "fern", "Fern")
    said = world.sync(folder, "push")
    expect(said == {"branch": "main", "pushed": True}, f"a repository begun with a page of its own: {said}")

    # A repository that holds more than that is another history: nothing is joined, and it is said plainly.
    kept = world.kept("github", "begun-with-a-project")
    (seed / "plan.md").write_text("# A project of its own\n", encoding="utf-8")
    world.git(seed, "add", "-A")
    world.git(seed, "commit", "-q", "-m", "A project")
    world.git(seed, "push", "-q", str(kept), "main")
    there = world.branches(kept)
    top = world.base / "begun-apart-from-a-project"
    top.mkdir()
    world.git(top, "init", "-q", "-b", "main")
    world.git(top, "remote", "add", "origin", str(kept))
    folder = top / C
    code, said, err = world.run(SETUP, folder, "start", *BESIDE)
    expect(code == 0 and said.get("committed") is True and said.get("sent") == ANOTHER_THERE
           and "send_problem" not in said
           and "will never be sent" in said.get("then", "") and world.branches(kept) == there
           and not (top / "plan.md").exists() and world.git(folder, "status", "--porcelain") == "",
           f"a repository that holds something else: setup joined the instance to it, or did not say why it could not "
           f"send: {said.get('sent')} {said.get('send_problem')!r}")
    code, said, err = world.run(SYNC, folder, "pull")
    expect(code == 0 and said == ANOTHER_THERE and world.branches(kept) == there,
           f"a repository that holds something else: keeping in step did not stop and say so: {code} {said} {err[:160]}")

    # An address that only looks like one on GitHub is not looked up there.
    # It is a folder on this machine, so that no test asks anything of a host.
    folder = world.base / "a-look-alike"
    folder.mkdir()
    world.git(folder, "init", "-q", "-b", "main")
    world.git(folder, "remote", "add", "origin", str(world.base / "srv" / "notgithub.com" / "made_up" / "my-harbor.git"))
    code, said, err = world.run(SETUP, folder, "look")
    expect(said.get("github") is False and said.get("kind") == "unknown",
           f"an address that only looks like GitHub's: setup took it for one there: {said.get('kind')} "
           f"{said.get('github')}")


def not_a_copy(world: World) -> None:
    """A folder named as an instance's is, kept by something else, with a
    manifest.json of its own, as a browser extension has. The names do not
    make it an instance: none of the scripts treats it as one."""
    kept = world.kept("github", "an-extension")
    folder = world.base / "an-extension" / C
    folder.mkdir(parents=True)
    world.git(folder.parent, "init", "-q", "-b", "main")
    world.git(folder.parent, "remote", "add", "origin", str(kept))
    theirs = '{"manifest_version": 3, "name": "A made-up extension"}\n'
    (folder / "manifest.json").write_text(theirs, encoding="utf-8")
    world.git(folder, "add", "manifest.json")
    world.git(folder, "commit", "-q", "-m", "An extension")
    world.git(folder, "push", "-q", "origin", "main")
    world.git(folder, "checkout", "-q", "-b", "feature/experiment")
    (folder / "experiment.md").write_text("Not for main.\n", encoding="utf-8")
    world.git(folder, "add", "experiment.md")
    world.git(folder, "commit", "-q", "-m", "An experiment")
    world.git(folder, "push", "-q", "origin", "feature/experiment")
    world.git(folder, "checkout", "-q", "main")
    head, there = world.git(folder, "rev-parse", "HEAD"), world.branches(kept)
    for action in ("pull", "push"):
        code, said, _ = world.run(SYNC, folder, action)
        expect(code == 1 and not said, f"a project with a manifest.json of its own: keeping in step ({action}) took "
                                       f"it for an instance: {code} {said}")
    code, said, _ = world.run(CHECKUP, folder)
    expect(code != 0 and not said, f"a project with a manifest.json of its own: the checkup took it for an instance: {said}")
    _, found, _ = world.run(SETUP, folder, "look")
    code, _, _ = world.run(SETUP, folder, "start", *BESIDE)
    expect(found.get("set_up") is False and found.get("other_manifest") is True and code == 5
           and (folder / "manifest.json").read_text(encoding="utf-8") == theirs,
           f"a project with a manifest.json of its own: setup took it for an instance, or for a folder with nothing in "
           f"it: set_up {found.get('set_up')}, other_manifest {found.get('other_manifest')}, start {code}")
    expect(world.git(folder, "rev-parse", "HEAD") == head and world.branches(kept) == there
           and not (folder / "experiment.md").exists()
           and world.git(folder, "config", "--get", "core.hooksPath", ok=False) == "",
           "a project with a manifest.json of its own: something of the project's was changed")

    # The same where that file does not read as JSON, as a browser reads one with a comment in it: nothing in the
    # name can prove whose it is, so nothing is done. No action of setup writes anything into the project either.
    theirs = '// What the extension is.\n{"manifest_version": 3, "name": "A made-up extension"}\n'
    (folder / "manifest.json").write_text(theirs, encoding="utf-8")
    (folder / "settings.md").write_text("# Settings of the extension\n\nupdates: sometimes\n", encoding="utf-8")
    world.git(folder, "add", "settings.md")
    world.git(folder, "commit", "-q", "-am", "A comment, and a page about settings")
    world.git(folder, "push", "-q", "origin", "main")
    head, there = world.git(folder, "rev-parse", "HEAD"), world.branches(kept)
    for script, words in ((SYNC, ["pull"]), (SYNC, ["push"]), (CHECKUP, [])):
        code, said, err = world.run(script, folder, *words)
        expect(code == 1 and not said and "does not read as a Centered instance's list" in err,
               f"a project whose manifest.json does not read as JSON: {script.name} {' '.join(words)} took it for "
               f"an instance, or said there is no such file: {code} {said} {err[:120]}")
    _, found, _ = world.run(SETUP, folder, "look")
    expect(found.get("set_up") is False and found.get("set_up_before") is False and found.get("other_manifest") is True,
           f"a project whose manifest.json does not read as JSON: setup took it for an instance, or for one that lost "
           f"its manifest: {found.get('set_up')} {found.get('set_up_before')} {found.get('other_manifest')}")
    for words in (["ask"], ["try"], ["start", *BESIDE], ["restore", "--attested"], ["accept"], ["moved", "--attested"],
                  ["set", "nudges", "light"], ["set", "full_name", "Alex Kim"], ["settings"]):
        code, said, err = world.run(SETUP, folder, *words)
        expect(code != 0 and said.get("step", "stop") == "stop"
               and world.git(folder, "status", "--porcelain", "--untracked-files=all") == ""
               and (folder / "manifest.json").read_text(encoding="utf-8") == theirs,
               f"a project whose manifest.json is not an instance's: setup's {words[0]} went ahead, or wrote something "
               f"there: {code} {world.git(folder, 'status', '--porcelain', '--untracked-files=all')!r} {err[:120]}")
    expect(world.git(folder, "rev-parse", "HEAD") == head and world.branches(kept) == there,
           "a project whose manifest.json does not read as JSON: something of the project's was changed")

    # The same where that file lists skills, as another tool's may. No settings page of an instance is beside it or
    # anywhere in the history, so it is something else's: nothing is done, sent or written there.
    theirs = '{"name": "A made-up pack of tools", "skills": ["search", "summarise"]}\n'
    (folder / "manifest.json").write_text(theirs, encoding="utf-8")
    world.git(folder, "rm", "-q", "settings.md")
    world.git(folder, "commit", "-q", "-am", "A list of skills of its own, and no page about settings")
    head = world.git(folder, "rev-parse", "HEAD")
    _, found, _ = world.run(SETUP, folder, "look")
    expect(found.get("set_up") is False and found.get("set_up_before") is False and found.get("other_manifest") is True,
           f"a project whose manifest.json lists skills, with no settings page: setup took it for an instance, or for "
           f"one to restore: {found.get('set_up')} {found.get('set_up_before')} {found.get('other_manifest')}")
    for script, words in ((SYNC, ["pull"]), (SYNC, ["push"]), (CHECKUP, []), (SETUP, ["start", *BESIDE]),
                          (SETUP, ["restore", "--attested"]), (SETUP, ["set", "nudges", "light"]), (SETUP, ["settings"])):
        code, said, err = world.run(script, folder, *words)
        expect((code == 5 if words[0:1] in (["start"], ["restore"]) else code in (1, 2)) and not said
               and (script == SETUP or "no settings page of a Centered instance" in err)
               and world.git(folder, "status", "--porcelain", "--untracked-files=all") == ""
               and world.git(folder, "rev-parse", "HEAD") == head and world.branches(kept) == there,
               f"a project whose manifest.json lists skills, with no settings page: {script.name} "
               f"{' '.join(words[:1])} took it for an instance, or did not say why not: {code} {said} {err[:120]}")


def other_manifests(world: World, plain: Path) -> None:
    """A manifest.json that is not an instance's, where it could be taken for
    one: in a folder that holds Centered itself, in an instance whose own was
    damaged, and in the history of a repository that held something else."""
    plants = "records/interests/houseplants/plants"

    # A folder that holds Centered itself, and a file of something else's where an instance's list would be: nothing
    # is written over it.
    copy = world.base / "with-an-extension"
    shutil.copytree(plain, copy)
    theirs = '{"manifest_version": 3, "name": "A made-up extension"}\n'
    (copy / C).mkdir()
    (copy / C / "manifest.json").write_text(theirs, encoding="utf-8")
    _, found, _ = world.run(copy / INSIDE["setup"], copy, "ask", "--accepted")
    code, said, err = world.run(copy / INSIDE["setup"], copy, "start", *BESIDE)
    expect(found.get("step") == "stop" and code == 5 and not said and "writes nothing over it" in err
           and (copy / C / "manifest.json").read_text(encoding="utf-8") == theirs
           and not (copy / C / "settings.md").exists(),
           f"a folder that holds Centered itself, with a manifest.json of another kind: setup went ahead, or "
           f"wrote over the file: {found.get('step')} {code} {err[:160]}")

    # An instance whose own manifest is damaged is still known by its settings page, and is not kept in step or looked
    # over while it is: each line says to run restore. Restore puts back the last one committed that lists
    # skills, from before the damage where that was committed too, and everything goes on, with what was saved
    # in the meantime.
    kept, one = a_copy(world, "damaged")
    world.save(one, "fern", "Fern")
    world.sync(one, "push")
    whole = (one / "manifest.json").read_text(encoding="utf-8")
    for damage in ("{}\n", whole[: len(whole) // 2]):
        (one / "manifest.json").write_text(damage, encoding="utf-8")
        # Each damage is committed, so the last good one is one commit further back each time.
        world.git(one, "commit", "-q", "-am", f"instance: by mistake\n\nSkill: plain-text-records\n\n{NAMES}")
        if not world.has(one, "moss"):
            world.save(one, "moss", "Moss")
        mine, there = world.git(one, "rev-parse", "HEAD"), world.branches(kept)
        _, found, _ = world.run(SETUP, one, "look")
        expect(found.get("set_up") is False and found.get("set_up_before") is True and "other_manifest" not in found,
               f"an instance whose manifest.json is damaged: setup does not say it was set up before, for restore to "
               f"put right: {found.get('set_up')} {found.get('set_up_before')} {found.get('other_manifest')}")
        for script, words in ((SYNC, ["pull"]), (SYNC, ["push"]), (CHECKUP, []), (SETUP, ["start", *BESIDE])):
            code, said, err = world.run(script, one, *words)
            expect(code == 1 and not said and "restore" in err
                   and (one / "manifest.json").read_text(encoding="utf-8") == damage
                   and world.branches(kept) == there and world.git(one, "rev-parse", "HEAD") == mine,
                   f"an instance whose manifest.json is damaged: {script.name} {words[0] if words else ''} did "
                   f"something, or did not say to run restore: {code} {said} {err[:120]}")
        code, said, err = world.run(SETUP, one, "restore", "--attested")
        expect(code == 0 and said.get("restored") == ["manifest.json"]
               and (one / "manifest.json").read_text(encoding="utf-8") == whole,
               f"an instance whose manifest.json is damaged: restore did not put back the last one committed that "
               f"lists skills: {code} {said.get('restored')} {err[:120]}")
    world.git(one, "commit", "-q", "-am", f"instance: put back manifest.json\n\nSkill: centered-setup\n\n{NAMES}")
    said = world.sync(one, "push")
    expect(said.get("pushed") is True and f"{plants}/moss.md" in world.files(kept),
           f"an instance whose manifest.json was put back: what was saved meanwhile was not sent: {said}")

    # A privacy line that a commit changed, or took out, as an edit made on the host's own pages would. The instance
    # is still known by its history: nothing is sent while the line is wrong, setup says the instance was set up
    # before, and restore writes the line again with nothing asked. It is not taken for something else's.
    page = (one / "settings.md").read_text(encoding="utf-8")
    for changed in (re.sub(r"(?m)^privacy:.*$", "privacy: public", page), re.sub(r"(?m)^privacy:.*\n", "", page)):
        (one / "settings.md").write_text(changed, encoding="utf-8")
        world.git(one, "commit", "-q", "--no-verify", "-am", f"instance: by mistake\n\nSkill: plain-text-records\n\n{NAMES}")
        _, found, _ = world.run(SETUP, one, "look")
        code, _, err = world.run(SYNC, one, "push")
        put, _, said = world.run(SETUP, one, "restore", "--attested")
        _, after, _ = world.run(SETUP, one, "look")
        expect(found.get("set_up_before") is True and "other_manifest" not in found and code == 1
               and "restore" in err and put == 0 and after.get("set_up") is True,
               f"an instance whose privacy line a commit changed or took out: it was taken for something else's, or "
               f"restore did not write the line again: {found.get('set_up_before')} {found.get('other_manifest')} "
               f"{code} {put} {said[:120]} {after.get('set_up')}")
        world.git(one, "commit", "-q", "-am", f"instance: put back the privacy line\n\nSkill: centered-setup\n\n{NAMES}")
    said = world.sync(one, "push")
    expect(said.get("pushed") is True, f"an instance whose privacy line was put back is not kept in step again: {said}")

    # A pull that brings in the removal of manifest.json says what it brought, and does not end as a failure:
    # the instance has moved. The next look says it is no instance, and setup says its manifest was lost.
    two = world.place("damaged-two", kept, "session/two")
    world.sync(two, "pull")
    world.git(one, "rm", "-q", "manifest.json")
    world.git(one, "commit", "-q", "-m", f"instance: by mistake\n\nSkill: plain-text-records\n\n{NAMES}")
    world.git(one, "push", "-q", "origin", "HEAD:refs/heads/main")
    code, said, err = world.run(SYNC, two, "pull")
    _, found, _ = world.run(SETUP, two, "look")
    expect(code == 0 and said.get("pulled") == 1 and not (two / "manifest.json").exists()
           and found.get("set_up") is False and found.get("set_up_before") is True,
           f"a pull that takes manifest.json away: it ended as a failure, or setup does not say the file was "
           f"lost: {code} {said} {err[:120]} {found.get('set_up_before')}")

    # A repository that held a project of another kind, with a manifest.json where an instance's is and a branch of
    # its own, and was emptied before an instance was set up in it. The instance began with its own setup: that project's branch did not
    # begin from it, and is neither brought in nor removed, and the checkup counts none of its commits.
    kept = world.kept("github", "held-something-else")
    old = world.base / "held-something-else-before"
    old.mkdir()
    world.git(old, "init", "-q", "-b", "main")
    world.git(old, "remote", "add", "origin", str(kept))
    (old / C).mkdir()
    (old / C / "manifest.json").write_text(theirs, encoding="utf-8")
    world.git(old, "add", "-A")
    world.git(old, "commit", "-q", "-m", "An extension")
    world.git(old, "checkout", "-q", "-b", "feature/unfinished")
    (old / "experiment.js").write_text("// not finished\n", encoding="utf-8")
    world.git(old, "add", "-A")
    world.git(old, "commit", "-q", "-m", "An experiment")
    world.git(old, "checkout", "-q", "main")
    world.git(old, "rm", "-q", f"{C}/manifest.json")
    (old / "README.md").write_text("# For my records now\n", encoding="utf-8")
    world.git(old, "add", "-A")
    world.git(old, "commit", "-q", "-m", "Emptied")
    world.git(old, "push", "-q", "origin", "main", "feature/unfinished")
    place = world.base / "held-something-else" / C
    world.git(world.base, "clone", "-q", str(kept), str(place.parent))
    code, said, err = world.run(SETUP, place, "start", *BESIDE)
    world.save(place, "fern", "Fern")
    said = world.sync(place, "push")
    again = world.sync(place, "pull")
    _, checked, _ = world.run(CHECKUP, place)
    expect(code == 0 and said.get("pushed") is True and "also_from" not in {**said, **again}
           and "tidied" not in {**said, **again} and "feature/unfinished" in world.branches(kept)
           and not (place.parent / "experiment.js").exists() and checked.get("no_skill_line") == 0,
           f"a repository that held something else before the instance: that project's branch was taken for one of "
           f"the instance's, or its commits were counted as the instance's: {code} {said} {again} {err[:120]} "
           f"commits with no skill line {checked.get('no_skill_line')}")


def settings_by_hand(world: World) -> None:
    """A settings page the person changed by hand is checked against the
    page last committed: when the settings action is run, and by itself
    before a commit goes in, in a second working folder of the repository
    as well."""
    _, one = a_copy(world, "by-hand")
    page = one / "settings.md"

    def lines(text: str) -> dict[str, str]:
        return dict(re.findall(r"(?m)^([a-z_]+):[ \t]*(.*)$", text))

    def by_hand(page: Path = page, **wrote: str) -> None:
        text = page.read_text(encoding="utf-8")
        for name, value in wrote.items():
            text, found = re.subn(rf"(?m)^{name}:.*$", f"{name}: {value}", text)
            if found != 1:
                raise RuntimeError(f"by-hand: the settings page has no one line for {name}")
        page.write_text(text, encoding="utf-8")

    # A choice that is not the usual one, made as an assistant makes it, and committed.
    code, _, err = world.run(SETUP, one, "set", "nudges", "light")
    if code != 0:
        raise RuntimeError(f"by-hand: a choice could not be set: {err[:160]}")
    world.git(one, "commit", "-q", "-am", f"instance: fewer nudges\n\nSkill: centered-setup\n\n{NAMES}")
    was = lines(page.read_text(encoding="utf-8"))["privacy"]
    other = "checked" if was != "checked" else "local"

    # By hand: the privacy line, which is no choice; a word that is none of the choices; and a choice made rightly.
    # The settings action puts the first two back as they were last committed, and names the third as changed.
    by_hand(privacy=other, nudges="sometimes", telemetry="on")
    code, said, err = world.run(SETUP, one, "settings")
    now = lines(page.read_text(encoding="utf-8"))
    put_back = {entry.get("name"): entry.get("now") for entry in said.get("put_back", [])}
    expect(code == 0 and set(put_back) == {"privacy", "nudges"} and put_back["nudges"] == "light"
           and said.get("changed") == {"telemetry": "on"}
           and (now["privacy"], now["nudges"], now["telemetry"]) == (was, "light", "on"),
           f"a settings page changed by hand: the settings action did not go by the page last committed: put "
           f"back {put_back}, changed {said.get('changed')}, and the page now says privacy {now['privacy']} (it "
           f"was {was}), nudges {now['nudges']} (it was light): {code} {err[:120]}")

    # By hand again, and a commit made without the action: the check runs by itself before the commit goes in,
    # so the page in the history is the checked one.
    by_hand(privacy=other, nudges="sometimes")
    world.git(one, "commit", "-q", "-am", f"instance: a choice made by hand\n\nSkill: centered-setup\n\n{NAMES}")
    held = lines(world.git(one, "show", "HEAD:./settings.md"))
    left = world.git(one, "status", "--porcelain", "--untracked-files=all")
    expect((held.get("privacy"), held.get("nudges"), held.get("telemetry")) == (was, "light", "on") and left == "",
           f"a settings page changed by hand, then committed: the page in the commit is not the checked one: "
           f"privacy {held.get('privacy')} (it was {was}), nudges {held.get('nudges')} (it was light), telemetry "
           f"{held.get('telemetry')}; left uncommitted {left.splitlines()[:3]}")

    # The same in a second working folder of the repository, as some apps make one for each conversation. Before
    # a commit there git is told which repository it is in, and the page last committed has to be found all the same.
    second = one.parent.parent / "by-hand-two"
    world.git(one.parent, "worktree", "add", "-q", "-b", "session/two", str(second))
    two = second / C
    by_hand(two / "settings.md", privacy=other, nudges="sometimes")
    world.git(two, "commit", "-q", "-am", f"instance: a choice made by hand, elsewhere\n\nSkill: centered-setup\n\n{NAMES}")
    held = lines(world.git(two, "show", "HEAD:./settings.md"))
    left = world.git(two, "status", "--porcelain", "--untracked-files=all")
    expect((held.get("privacy"), held.get("nudges"), held.get("telemetry")) == (was, "light", "on") and left == "",
           f"a settings page changed by hand in a second working folder, then committed: the page in the commit is "
           f"not the checked one: privacy {held.get('privacy')} (it was {was}), nudges {held.get('nudges')} (it was "
           f"light), telemetry {held.get('telemetry')}; left uncommitted {left.splitlines()[:3]}")

    # A second privacy line, written by hand below the first. The last line for a setting is the one that is
    # read, so every line for it is put back, and the page in the history says one thing.
    page.write_text(page.read_text(encoding="utf-8").rstrip("\n") + f"\nprivacy: {other}\n", encoding="utf-8")
    world.git(one, "commit", "-q", "-am", f"instance: a second line by hand\n\nSkill: centered-setup\n\n{NAMES}")
    twice = re.findall(r"(?m)^privacy:[ \t]*(.*)$", world.git(one, "show", "HEAD:./settings.md"))
    expect(len(twice) == 2 and set(twice) == {was},
           f"a second privacy line written by hand, then committed: the page in the commit says {twice}, and "
           f"each line should say {was}")

    # Their name changed by hand is on their own record in people as well, its heading with it: when the settings
    # action is run, and when the page is committed without it. That commit does not hold the record, and says so.
    mine = one / "records" / "personhood" / "people" / "rowan-hale.md"
    page.write_text(page.read_text(encoding="utf-8").rsplit("\nprivacy: ", 1)[0] + "\n", encoding="utf-8")
    for new, how in (("Rowan Hale-Okafor", "settings"), ("Rowan E. Hale", "commit")):
        by_hand(full_name=new)
        if how == "settings":
            _, said, _ = world.run(SETUP, one, "settings")
            told = said.get("record")
            world.git(one, "add", "-A")
            world.git(one, "commit", "-q", "-m", f"instance: their own change to the settings\n\nSkill: centered-setup\n\n{NAMES}")
        else:
            done = subprocess.run(["git", "commit", "-am", f"instance: by hand\n\nSkill: centered-setup\n\n{NAMES}"],
                                  cwd=one, env=world.env, capture_output=True, text=True)
            told = "rowan-hale.md" if '"record": "records/personhood/people/rowan-hale.md"' in done.stderr else None
        held = mine.read_text(encoding="utf-8")
        waits = world.git(one, "status", "--porcelain", "--untracked-files=all").split()
        expect(told and f"\nname: {new}\n" in held and f"\n# {new}\n" in held
               and waits == ([] if how == "settings" else ["M", f"{C}/records/personhood/people/rowan-hale.md"]),
               f"their name changed by hand to {new}, and then {how}: their own record did not get it, or it was not "
               f"said: {told!r}, left {waits}, {held[:80]!r}")


def no_name_for_git(base: Path) -> None:
    """A machine where git has been told no name and no address."""
    world = World(base, told=False)
    kept = world.kept("github", "told-nothing")
    folder = world.place("told-nothing", kept)
    code, said, err = world.run(SETUP, folder, "start", *BESIDE)
    author = world.git(folder, "log", "-1", "--format=%an <%ae>", ok=False)
    expect(code == 0 and said.get("committed") is True and said.get("identity") == ["user.name", "user.email"]
           and author == "Rowan E. Hale <>",
           f"git told no name: setup did not commit as the person, with no address: {author!r} {err[:120]} "
           f"{said.get('commit_problem', '')}")

    # A place that comes to the instance later, on such a machine, can still bring two places together.
    first = folder
    later = world.place("told-nothing-later", kept)
    as_them = ["-c", "user.name=Rowan E. Hale", "-c", "user.email="]
    for place, name in ((first, "fern"), (later, "moss")):
        page = place / "records" / "interests" / "houseplants" / "plants" / f"{name}.md"
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(f"---\nname: {name}\n---\n\n# {name}\n", encoding="utf-8")
        world.git(place, "add", "-A")
        world.git(place, *as_them, "commit", "-q", "-m", f"houseplants: {name}\n\nSkill: plain-text-records\n\n{NAMES}")
    world.sync(first, "push")
    said = world.sync(later, "push")
    expect(said.get("merged") is True and said.get("pushed") is True and "uncommitted" not in said
           and world.has(later, "fern") and world.git(later, "log", "-1", "--format=%an <%ae>") == "Rowan E. Hale <>",
           f"git told no name, in a place that came later: the two places were not brought together: {said}")

    # A commit that cannot be made is said plainly, and the files are written all the same.
    kept = world.kept("github", "cannot-commit")
    folder = world.place("cannot-commit", kept)
    world.git(folder, "config", "commit.gpgsign", "true")
    world.git(folder, "config", "gpg.program", str(base / "no-such-program"))
    code, said, _ = world.run(SETUP, folder, "start", *BESIDE)
    expect(code == 0 and said.get("committed") is False and said.get("commit_problem") and "sent" not in said
           and (folder / "manifest.json").is_file() and not world.branches(kept),
           f"a commit that cannot be made: setup does not say so, or sent something: {said.get('commit_problem')}")


def a_name_left_behind(base: Path) -> None:
    """Their name changes on the settings page, on a machine that has told git
    none. The one Centered gave git follows, in each place once it has the
    new page. One the person gave git themselves stays, however they gave it,
    and whenever."""
    world, told = World(base, told=False), World(base)
    kept = world.kept("github", "left-behind")
    first = world.place("left-behind", kept)
    code, _, err = world.run(SETUP, first, "start", *BESIDE)
    if code != 0:
        raise RuntimeError(f"left-behind: a made-up instance could not be set up: {err[:160]}")
    noted = "centered.gavename"  # an earlier version gave git the same, and noted nothing

    def name(place: Path) -> str:
        return world.git(place, "config", "--local", "--get", "user.name", ok=False)

    # What git was told in a place before Centered came there, what became of it later, and the name it has in the end.
    places = []
    for at, (how, by, before, after, then) in enumerate((
            ("Centered gave it", world, {}, {}, "Sam Hale"),
            ("an earlier version gave it", world, {}, {noted: None}, "Sam Hale"),
            ("told for the whole computer", told, {}, {}, ""),
            ("told here, with an address", world, {"user.name": "Alex Kim", "user.email": "alex.kim@example.org"}, {},
             "Alex Kim"),
            ("told here the name on the page, and no address", world, {"user.name": "Rowan E. Hale"}, {},
             "Rowan E. Hale"),
            ("the same, met by an earlier version", world, {"user.name": "Rowan E. Hale"}, {noted: None},
             "Rowan E. Hale"),
            ("told here another, over the one Centered gave", world, {}, {"user.name": "Alex Kim"}, "Alex Kim"),
            ("the same, over an earlier version's", world, {}, {"user.name": "Alex Kim", noted: None}, "Alex Kim"))):
        place = world.place(f"left-behind-{at}", kept)
        for key, value in before.items():
            world.git(place, "config", "--local", key, value)
        by.sync(place, "pull")
        by.save(place, f"fern-{at}", "Fern")
        for key, value in after.items():
            world.git(place, "config", "--local", *((key, value) if value else ("--unset", key)), ok=bool(value))
        places.append((how, by, place, then))

    # In the first place an earlier version set the instance up. Beside it, on the same clone, a conversation is still
    # open in a working folder of its own, which has the older page.
    world.git(first, "config", "--local", "--unset", noted, ok=False)
    world.git(first.parent, "worktree", "add", "-q", "-b", "session/open", str(base / "left-behind-open"))
    for key, value in (("full_name", "Sam Hale"), ("called", "Sam")):
        world.run(SETUP, first, "set", key, *value.split())
    world.git(first, "commit", "-q", "-am",
              "instance: call them Sam\n\nSkill: centered-setup\n\nSam Hale, assisted by EF")
    world.sync(first, "push")
    still_open = base / "left-behind-open" / C
    world.save(still_open, "moss", "Moss")
    world.sync(still_open, "push")
    signed = [world.git(place, "log", "-1", "--format=%an, %cn") for place in (first, still_open)]
    expect(signed == ["Sam Hale, Sam Hale"] * 2,
           f"their name changed where Centered had given git the old one: the change itself, and then one brought "
           f"together in another working folder, are signed {signed}")
    for how, by, place, then in places:
        by.sync(place, "pull")
        expect(name(place) == then, f"their name changed, and in another place git's own was so: {how}. Once that "
                                    f"place has the new page it is {name(place)!r}, not {then!r}")

    # Both name lines emptied by hand: they want none for now, and the old one is on their own record no more.
    page = first / "settings.md"
    page.write_text(re.sub(r"(?m)^(full_name|called):.*$", r"\1:", page.read_text(encoding="utf-8")), encoding="utf-8")
    _, said, _ = world.run(SETUP, first, "settings")
    mine = (first / "records" / "personhood" / "people" / "rowan-hale.md").read_text(encoding="utf-8")
    expect("record" in said and "to_me: [myself]" in mine and not re.search(r"Sam|Rowan|name:|#", mine)
           and name(first) == "Centered",
           f"both name lines emptied by hand: the name is still on their own record, or in git here: {mine!r}, "
           f"{name(first)!r}")

    # A new one is on the page later, from elsewhere. The checkup says that their own record has not got it, and not
    # that this record has lost its name: that would have the old one put back.
    page.write_text(re.sub(r"(?m)^called:.*$", "called: Alex", page.read_text(encoding="utf-8")), encoding="utf-8")
    kinds = {fault["check"] for fault in world.run(CHECKUP, first)[1].get("faults", [])} - {"uncommitted"}
    expect(kinds == {"no-own-record"}, f"a name given after both lines were emptied: the checkup finds {sorted(kinds)}")


def changed_on_the_website(world: World) -> None:
    """Their name changed on the website their instance is kept on, where
    nothing of Centered's checks the page: the checkup notices that their
    own record has another, and what its page says to do puts it right. No
    word behind the name is lost, and nobody else is taken for them."""
    kept, one = a_copy(world, "on-the-website")
    people = one / "records" / "personhood" / "people"
    mine, friend, another = people / "rowan-hale.md", people / "dee-walsh.md", people / "r-h-vale.md"
    dee = "---\nname: Dee Walsh\nto_me: [friend, the one I can be myself around]\n---\n\n# Dee Walsh\n"
    vale = "---\nname: R. H. Vale\nto_me:\n  - myself\n---\n\n# R. H. Vale\n"
    friend.write_text(dee, encoding="utf-8")
    mine.write_text(mine.read_text(encoding="utf-8").replace("\nname: Rowan E. Hale\n", "\nname: Rowan E. Hale  # for Eve\n"),
                    encoding="utf-8")
    world.git(one, "add", "-A")
    world.git(one, "commit", "-q", "-m", f"people: Dee, next door\n\nSkill: people\n\n{NAMES}")
    world.sync(one, "push")

    def noticed() -> list[str]:
        return [fault["problem"] for fault in world.run(CHECKUP, one)[1].get("faults", [])
                if fault["check"] == "no-own-record"]

    before = noticed()
    there = world.place("on-the-website-itself", kept)
    page = there / "settings.md"
    typed = re.sub(r"(?m)^full_name:.*$", "full_name: Sam Hale", page.read_text(encoding="utf-8"))
    page.write_text(re.sub(r"(?m)^nudges:.*$", "Nudges: off", typed), encoding="utf-8")
    world.git(there, "commit", "-q", "--no-verify", "-am", "Update settings.md")
    world.git(there, "push", "-q", "origin", "HEAD:main")
    came = world.sync(one, "pull").get("settings_edited")
    first = noticed()
    row = re.search(r"(?m)^\| `no-own-record` .*$", (CHECKUP.parents[1] / "SKILL.md").read_text(encoding="utf-8"))
    remedy = re.search(r"`setup_instance\.py ([^`]+)`", row.group(0) if row else "")
    world.run(SETUP, one, *shlex.split(remedy.group(1).replace("<as on the page>", "Sam Hale") if remedy else "look"))
    held = mine.read_text(encoding="utf-8")
    expect(not before and len(first) == 1 and "\nname: Sam Hale  # for Eve\n" in held and "\n# Sam Hale\n" in held
           and not noticed(),
           f"their name changed on the website: the checkup did not notice, or did before there was anything, or its "
           f"remedy did not mend it: {before}, {first}, {held[:80]!r}, {noticed()}")
    world.run(SETUP, one, "settings")
    world.git(one, "commit", "-q", "-am", f"instance: as it was typed\n\nSkill: centered-setup\n\n{NAMES}")
    expect(came is True and "\nnudges: off\n" in (one / "settings.md").read_text(encoding="utf-8")
           and "settings_edited" not in world.sync(one, "pull"),
           f"a page changed on the website: the pull did not say so just once, or an answer was not heard: {came}")
    expect(friend.read_text(encoding="utf-8") == dee,
           f"a friend they can be themself around got their new name: {friend.read_text(encoding='utf-8')[:60]!r}")

    # A second record says that it is theirs. Which of the two to change cannot be told, so neither is, and the checkup
    # goes on saying so.
    another.write_text(vale, encoding="utf-8")
    world.run(SETUP, one, "set", "full_name", "Alex", "Hale")
    expect(another.read_text(encoding="utf-8") == vale and mine.read_text(encoding="utf-8") == held and noticed(),
           f"two records say they are the person's own: one of them was changed, or the checkup says nothing: "
           f"{another.read_text(encoding='utf-8')[:40]!r}, {mine.read_text(encoding='utf-8')[:40]!r}")


def sync_script():
    """The script that keeps an instance in step, loaded for what its own functions answer."""
    spec = importlib.util.spec_from_file_location("centered_sync_instance", SYNC)
    sync = importlib.util.module_from_spec(spec)
    sys.modules["centered_sync_instance"] = sync
    spec.loader.exec_module(sync)
    return sync


def first_send() -> None:
    """Which branch is sent first to a remote with nothing in it."""
    sync = sync_script()
    for address in ("https://github.com/made_up/my-harbor.git", "git@github.com:made_up/my-harbor.git",
                    "ssh://git@github.com/made_up/my-harbor"):
        expect(sync.first_branch(address, "session/first") == "main", f"{address}: its first branch is not main")
    for address in ("/srv/git/my-harbor.git", "https://git.example.invalid/made_up/my-harbor.git",
                    "https://notgithub.com/made_up/my-harbor.git", "https://github.com.example.invalid/made_up/x.git"):
        expect(sync.first_branch(address, "session/first") == "session/first",
               f"{address}: its first branch is not the one this place is on")


def one_place() -> None:
    """Which addresses lead to the same place, and that nothing that signs in is kept of one."""
    place_of = sync_script().place_of
    same = (("https://github.com/made_up/my-harbor.git", "git@github.com:made_up/my-harbor.git",
             "ssh://git@ssh.github.com:443/Made_Up/My-Harbor/", "https://x-access-token:made-up-key@github.com/made_up/my-harbor"),
            ("http://way_out@127.0.0.1:41963/git/made_up/my-harbor", "http://way_out@127.0.0.1:50211/git/made_up/my-harbor"),
            ("https://git.example.invalid/made_up/my-harbor", "git@git.example.invalid:made_up/my-harbor.git",
             "https://rowan:made-up-key@git.example.invalid/made_up/my-harbor.git"),
            ("sam@nas.example.invalid:my-harbor.git", "ssh://sam:made-up-key@nas.example.invalid/my-harbor.git"),
            ("/mnt/a-drive/github.com/made_up/my-harbor.git",), ("rowan@nas.example.invalid:my-harbor.git",),
            ("https://git.example.invalid:8443/made_up/my-harbor",), ("https://notgithub.com/made_up/my-harbor",),
            ("https://github.com.example.invalid/made_up/my-harbor",), ("https://github.com/made_up/my-harbour",),
            ("https://github.com@other.example.invalid/made_up/my-harbor",), ("C:\\backups\\my-harbor.git",))
    led = [{place_of(address) for address in addresses} for addresses in same]
    expect(all(len(places) == 1 for places in led) and len(set.union(*led)) == len(same),
           f"which addresses lead to the same place: {led}")
    expect(not any("made-up-key" in place for places in led for place in places),
           f"what signs in is kept with an address: {led}")


def one_rule() -> None:
    """What marks a folder as an instance is decided by the same lines in the three
    scripts, and the hook goes by the same line of the settings page."""
    for to, paths in ((r"^def signs\(.*?^    return [^\n]*\n", (SETUP, SYNC, CHECKUP)),
                      (r"\n", (SETUP, SYNC, CHECKUP, TOP / "hooks" / "session_start.py"))):
        found = {(re.search(rf"(?ms)^PRIVACY_LINE = .*?{to}", path.read_text(encoding="utf-8")) or [path.name])[0]
                 for path in paths}
        expect(len(found) == 1, f"what marks a folder as an instance is not decided by the same lines in "
                                f"{', '.join(path.name for path in paths)}")
    reads = [path for path in sorted((TOP / "skills").glob("*/scripts/*.py")) if path != SYNC
             and "def read_page(" in path.read_text(encoding="utf-8")]
    found = {re.search(r"(?ms)^def read_page\(.*?(?=^\S)", path.read_text(encoding="utf-8"))[0] for path in reads}
    expect(len(found) == 1, f"a page an older program saved is not read by the same lines in {', '.join(p.name for p in reads)}")


# Records of a made-up instance from when the sixth state was written "cancelled": one of every kind that has a
# state, a step of a task, a line of a table, and the note of what a word of the person's own stands for.
# Four places hold the word where it is no state: a sentence in a record, a line written on the day, a word of
# the person's own and what another one stands for.
WORD_BEFORE = {
    "interests/projects/projects/the-allotment.md": '---\nname: The allotment\nstate: cancelled\nended: "2026-11-02"\n---\n',
    "interests/tasks/tasks/put-up-the-curtains.md": (
        '---\nname: Put up the curtains\nstate: cancelled\nended: "2026-11-20"\nsteps:\n  - name: Measure the window\n'
        "    state: done\n  - name: Buy the pole\n    state: cancelled\n---\n\nThe blinds are fine as they are.\n"),
    "interests/plans/plans/haircut.md": (
        '---\nname: Haircut\nstate: cancelled\nwhen: "2026-11-24T14:30"\n---\n\nShe cancelled last week.\n'),
    "personhood/threads/dees-pasta-maker.md": (
        "---\nname: Dee's pasta maker\nstate: cancelled\nwhose_move: mine\n---\n\n# Dee's pasta maker\n\n"
        "- 2026-10-30: lent Dee the pasta maker.\n- 2026-11-18: cancelled, she can keep it.\n"),
    "personhood/pulls/sunday-evenings-always-feel-off.md": (
        "---\nname: Sunday evenings always feel off\nstate: cancelled\ncorners: [recover]\n---\n"),
    "personhood/questions/dees-new-flat.md": (
        '---\nname: Is Dee\'s new flat number 4 or 14?\nstate: cancelled\nasked: "2026-11-10"\n---\n\nI wrote down both.\n'),
    "personhood/nudges/put-up-the-curtains.md": (
        "---\nname: Put up the curtains\nstate: cancelled\nabout: interests/tasks/tasks/put-up-the-curtains\n---\n"),
    "personhood/skill-ideas.jsonl": (
        '{"at": "2026-11-05", "idea": "sourdough bakes", "state": "cancelled", "offered": ["2026-11-05"]}\n'
        '{"at": "2026-12-01", "idea": "seed swaps", "state": "open", "offered": ["2026-12-01"]}\n'),
    "personhood/words.jsonl": (
        '{"word": "on ice", "means": "state: paused"}\n{"word": "binned", "means": "state: cancelled"}\n'
        '{"word": "the cancelled one", "means": "the 08:12 train, cancelled most days"}\n'),
}


def word_from_before(world: World) -> None:
    """An instance from when the sixth state was written "cancelled" is
    brought over by what the checkup lists, and by nothing more: every
    place that holds the old word as a state, and no place that holds it
    as anything else."""
    _, place = a_copy(world, "word-from-before")
    for shown, text in WORD_BEFORE.items():
        world.write(place, f"records/{shown}", text, "tasks: what was dropped that month")
    _, printed, _ = world.run(CHECKUP, place)
    listed = [fault for fault in printed.get("faults", []) if fault.get("check") == "bad-state"]
    # As the checkup's page says: on each line it names, the state's old word becomes the new one.
    for fault in listed:
        lines = (place / fault["path"]).read_text(encoding="utf-8").split("\n")
        lines[fault["line"] - 1] = re.sub(r'(state"?: "?)cancelled', r"\1retired", lines[fault["line"] - 1])
        (place / fault["path"]).write_text("\n".join(lines), encoding="utf-8")
    world.git(place, "commit", "-q", "-a", "--allow-empty", "-m",
              f"checkup: the state cancelled is retired now\n\nSkill: system-checkup\n\n{NAMES}")
    _, again, _ = world.run(CHECKUP, place)
    left = [fault for fault in again.get("faults", []) if fault.get("check") == "bad-state"]
    held = {shown: (place / "records" / shown).read_text(encoding="utf-8") for shown in WORD_BEFORE}
    asked = {shown: text.replace("state: cancelled", "state: retired").replace('"state": "cancelled"', '"state": "retired"')
             for shown, text in WORD_BEFORE.items()}
    expect(len(listed) == 10 and all("cancelled" in fault["problem"] for fault in listed) and not left and held == asked,
           f"an instance that still holds the word a state had before: the checkup did not list each of the ten places "
           f"that hold it as a state and no other, or bringing each over by its list left one behind or changed "
           f"something else: listed {[(fault['path'], fault.get('line')) for fault in listed]}, left {left}, "
           f"not as asked {sorted(shown for shown in held if held[shown] != asked[shown])}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Check that an instance's history begins on its main branch and stays there.")
    parser.add_argument("--github", action="store_true", help="also print each fault as a GitHub annotation")
    args = parser.parse_args()
    first_send()
    one_place()
    one_rule()
    with tempfile.TemporaryDirectory() as folder:
        base = Path(folder).resolve()
        try:
            world = World(base)
            plain = centered(base)
            setup_details(world, plain)
            keeping_in_step(world, *setup_beside(world))
            split_before(world)
            elsewhere(world)
            renamed(world)
            hard_to_join(world)
            left_by_git(world)
            by_their_history(world)
            names_used_again(world)
            lines_and_letters(world)
            through_no_link(world)
            ended_part_way(world)
            own_page(world)
            tidied(world)
            odd_places(world)
            beside_other_things(world)
            only_its_own(world)
            left_out(world)
            hidden_by_a_rule(world)
            every_record_saved(world)
            pages_at_the_top(world, plain)
            may_not_send(world)
            not_sent(world, plain)
            begun_apart(world)
            not_a_copy(world)
            other_manifests(world, plain)
            where_kept(world, plain)
            leftovers(world)
            earlier_pages(world)
            looked_at_first(world)
            set_up_once(world)
            settings_by_hand(world)
            word_from_before(world)
            no_name_for_git(base)
            a_name_left_behind(base)
            changed_on_the_website(world)
        except (OSError, RuntimeError, LookupError, subprocess.SubprocessError) as error:
            faults.append(f"a made-up instance could not be built or used: {type(error).__name__}: {error}")
    for text in faults:
        print(f"::error::{text}" if args.github else text)
    if not faults:
        print("An instance's history begins on its main branch, and every place sends there and brings in the rest.")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
