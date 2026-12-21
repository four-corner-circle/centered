#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
#
"""Check that a copy's history begins on its main branch and stays there,
in copies and remotes made up for the purpose.

    check_main_branch.py [--github]

A person may use their copy from more than one place. Some places start
every conversation on a branch of their own, in a clone made without the
rule that has git follow the remote's branches, and some may send to that
branch alone. A copy has one line of history all the same, on its main
branch, and that is where every place looks.

Setup (skills/centered-setup/scripts/setup_copy.py start):

- makes the setup commit itself, with its "Skill:" line and the names
  line, and after it, by themselves, any records that were already there,
  leaving out a file of the person's own that setup did not write, and
  whatever a hook of theirs would say about the commit;
- makes a folder that is in no git repository into one, on main, and where
  nothing was committed before and the folder holds Centered itself, puts
  all of it in that first commit;
- begins a history on main where git would begin it on master, in a copy
  kept nowhere else, and leaves a copy with a remote on the branch it is on;
- sends the commits on, so that the first branch of an empty repository on
  GitHub is main, whatever branch the place is on;
- gives the repository the person's name and no address, where git has
  been told neither, and says so plainly when a commit cannot be made;
- with --no-commit, writes the files and commits and sends nothing.

Keeping in step (skills/plain-text-records/scripts/sync_copy.py):

- sends what is here to the copy's main branch from whatever branch this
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
  leaves alone a branch that did not begin from this copy's setup: one
  with a history of its own, or one of Centered's that came along when the
  copy was made;
- where two places changed the same lines, has the copy's main line stand:
  over what is here when the main line is brought in, and over a branch
  that waited beside it when that branch is, with both versions of a
  record kept in the record;
- brings back together a copy whose history was split before, between the
  branch its remote starts from and a main branch made later;
- says so when the remote cannot be reached, and loses nothing.

The checkup (skills/system-checkup/scripts/checkup.py) finds commits that
were sent to a branch of their own and are not on the main one, and finds
nothing where all is on it, or where a commit has only not been sent yet.

Exit codes: 0 when all is well, 1 when something is not.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

TOP = Path(__file__).resolve().parent.parent
SETUP = TOP / "skills" / "centered-setup" / "scripts" / "setup_copy.py"
SYNC = TOP / "skills" / "plain-text-records" / "scripts" / "sync_copy.py"
CHECKUP = TOP / "skills" / "system-checkup" / "scripts" / "checkup.py"
INSIDE = {name: path.relative_to(TOP) for name, path in (("setup", SETUP), ("sync", SYNC))}
# A made-up person's answers, in a folder beside the plugin and in a copy that holds Centered's skills.
BESIDE = ["--accepted", "--attested", "--called", "Rowan", "--full-name", "Rowan E. Hale",
          "--usual", "system_name", "assistant_name", "telemetry"]
INSIDE_ANSWERS = [*BESIDE, "updates"]
NAMES = "Rowan E. Hale, assisted by EF"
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

    def git(self, folder: Path, *words: str, ok: bool = True) -> str:
        done = subprocess.run(["git", *words], cwd=folder, env=self.env, capture_output=True, text=True)
        if ok and done.returncode != 0:
            raise RuntimeError(f"git {' '.join(words)} in {folder.name}: {done.stderr.strip()}")
        return done.stdout.strip()

    def run(self, script: Path, folder: Path, *words: str) -> tuple[int, dict, str]:
        """Run one of Centered's scripts in a folder: its exit code, what it
        printed as JSON, and what it said besides."""
        done = subprocess.run([sys.executable, str(script), *words], cwd=folder, env=self.env, capture_output=True,
                              text=True, encoding="utf-8")
        try:
            printed = json.loads(done.stdout)
        except ValueError:
            printed = {}
        return done.returncode, printed if isinstance(printed, dict) else {}, done.stderr.strip()

    def sync(self, folder: Path, action: str, script: Path = SYNC) -> dict:
        code, printed, said = self.run(script, folder, action)
        expect(code == 0, f"{folder.name}: keeping in step ({action}) ended with {code}: {said[:160]}")
        return printed

    def kept(self, kind: str, name: str, first: str = "main", says: bool = True) -> Path:
        """Somewhere for a copy to be kept: a repository with nothing in it,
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
        """A place the person opens their copy in. With a branch, it is as
        some apps make one for every conversation: on a branch of its own,
        with no rule for following the remote's branches, and nothing noted
        of where they are. Without, it is a clone as git makes one."""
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
        return folder

    def save(self, folder: Path, name: str, text: str) -> str:
        """Keep a made-up record, as an assistant would: one file, one commit."""
        path = folder / "records" / "interests" / "houseplants" / "plants" / f"{name}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"---\nname: {text}\n---\n\n# {text}\n", encoding="utf-8")
        self.git(folder, "add", "--", path.relative_to(folder).as_posix())
        self.git(folder, "commit", "-q", "-m", f"houseplants: {text}\n\nSkill: plain-text-records\n\n{NAMES}")
        return self.git(folder, "rev-parse", "HEAD")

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
        self.git(folder, "commit", "-q", "-m", f"copy: time zone\n\nSkill: centered-setup\n\n{NAMES}")

    def zone(self, folder: Path) -> str:
        found = re.search(r"(?m)^time_zone:[ \t]*(\S+)", (folder / "settings.md").read_text(encoding="utf-8"))
        return found.group(1) if found else ""

    def off_main(self, folder: Path, script: Path = CHECKUP) -> list[dict]:
        _, printed, _ = self.run(script, folder)
        return [fault for fault in printed.get("faults", []) if fault.get("check") == "off-main"]


def centered(base: Path) -> Path:
    """A folder that holds Centered as someone has it just after copying
    it: the skills without their tests, the pages that come with them, and
    the samples. In no git repository."""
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


def setup_inside(world: World, plain: Path) -> None:
    """Setup in a copy that holds Centered's skills, kept nowhere else."""
    base = world.base
    # A folder that is in no git repository becomes one, on main, and its first commit holds the copy.
    copy = base / "a-plain-folder"
    shutil.copytree(plain, copy)
    code, said, err = world.run(copy / INSIDE["setup"], copy, "start", *INSIDE_ANSWERS)
    expect(code == 0 and said.get("committed") is True and said.get("git") is True,
           f"a plain folder: setup did not commit ({err[:160]} {said.get('commit_problem', '')})")
    expect(said.get("branch") == "main" and world.git(copy, "symbolic-ref", "--short", "HEAD", ok=False) == "main",
           f"a plain folder: the repository setup made is on {said.get('branch')}, not main")
    expect(said.get("commits") == ["copy: set up"], f"a plain folder: setup made {said.get('commits')}")
    check_setup_commit(world, "a plain folder", copy, ["copy: set up"])
    tracked = set(world.git(copy, "ls-files", ok=False).splitlines())
    expect({"AGENTS.md", "manifest.json", "settings.md", "skills/centered-setup/SKILL.md"} <= tracked,
           "a plain folder: the first commit does not hold the copy as it arrived")
    expect("sent" not in said, "a plain folder: setup sent something, and the copy is kept nowhere else")

    # A history that has not begun begins on main, where git would begin it on master.
    copy = base / "begun-on-master"
    shutil.copytree(plain, copy)
    world.git(copy, "init", "-q", "-b", "master")
    hook = copy / ".git" / "hooks" / "pre-commit"
    hook.parent.mkdir(exist_ok=True)
    hook.write_text("#!/bin/sh\n# A check of the person's own, made for another kind of work.\nexit 1\n", encoding="utf-8")
    hook.chmod(0o755)
    code, said, _ = world.run(copy / INSIDE["setup"], copy, "start", *INSIDE_ANSWERS)
    expect(code == 0 and said.get("branch") == "main"
           and world.git(copy, "symbolic-ref", "--short", "HEAD", ok=False) == "main",
           "a history not begun, kept nowhere else: it did not begin on main")
    expect(said.get("committed") is True, "a hook of the person's own that says no: setup did not commit")

    # A copy with a history: what setup did is one commit, and records already there are the next.
    copy = base / "with-records"
    shutil.copytree(plain, copy)
    world.git(copy, "init", "-q", "-b", "main")
    world.git(copy, "add", "-A")
    world.git(copy, "commit", "-q", "-m", "Copy of Centered")
    lily = copy / "records" / "interests" / "houseplants" / "plants" / "peace-lily.md"
    lily.parent.mkdir(parents=True)
    lily.write_text("---\nname: Peace lily\n---\n\n# Peace lily\n", encoding="utf-8")
    (copy / "a-note-of-mine.md").write_text("# A note of mine\n", encoding="utf-8")
    code, said, err = world.run(copy / INSIDE["setup"], copy, "start", *INSIDE_ANSWERS)
    expect(code == 0 and said.get("commits") == ["copy: set up", "copy: keep the records that were already here"],
           f"records already there: setup made {said.get('commits')} ({err[:120]})")
    check_setup_commit(world, "records already there", copy,
                       ["copy: set up", "copy: keep the records that were already here"], "?? a-note-of-mine.md")
    last = world.git(copy, "show", "--name-only", "--format=", "HEAD", ok=False).splitlines()
    first = world.git(copy, "show", "--name-status", "--format=", "HEAD~1", ok=False).splitlines()
    expect(last == [lily.relative_to(copy).as_posix()], f"records already there: the commit after setup holds {last}")
    expect(any(line.startswith("D") and "records-sample/" in line for line in first)
           and any(line.endswith("manifest.json") for line in first)
           and not any("peace-lily" in line for line in first),
           "records already there: the setup commit does not hold what setup wrote and removed, and that alone")

    # With --no-commit, the files are written and nothing is committed.
    copy = base / "left-to-the-tests"
    shutil.copytree(plain, copy)
    world.git(copy, "init", "-q", "-b", "main")
    world.git(copy, "add", "-A")
    world.git(copy, "commit", "-q", "-m", "Copy of Centered")
    code, said, _ = world.run(copy / INSIDE["setup"], copy, "start", *INSIDE_ANSWERS, "--no-commit")
    expect(code == 0 and said.get("committed") is False and said.get("commits") == []
           and (copy / "manifest.json").is_file()
           and world.git(copy, "log", "--format=%s", ok=False).splitlines() == ["Copy of Centered"],
           "--no-commit: setup committed something, or did not write the files")
    expect(str(said.get("message", "")).startswith("copy: set up\n\nSkill: centered-setup ")
           and str(said.get("message", "")).endswith(NAMES),
           "--no-commit: setup does not print the message the commit is to have")


def setup_inside_kept(world: World, plain: Path) -> None:
    """Setup in a copy that holds Centered's skills and is kept on GitHub,
    made there from Centered with its history, in a place on a branch of its
    own. A branch of Centered's came along when the copy was made."""
    kept = world.kept("github", "from-the-template")
    seed = world.base / "seed"
    shutil.copytree(plain, seed)
    world.git(seed, "init", "-q", "-b", "main")
    world.git(seed, "add", "-A")
    world.git(seed, "commit", "-q", "-m", "Copy of Centered")
    world.git(seed, "remote", "add", "origin", str(kept))
    world.git(seed, "push", "-q", "origin", "main")
    world.git(seed, "checkout", "-q", "-b", "core/not-released-yet")
    (seed / "a-change-of-centered.md").write_text("# A change that is not released\n", encoding="utf-8")
    world.git(seed, "add", "a-change-of-centered.md")
    world.git(seed, "commit", "-q", "-m", "A change that is not released")
    world.git(seed, "push", "-q", "origin", "core/not-released-yet")

    place = world.place("a-template-session", kept, "session/template")
    code, said, err = world.run(place / INSIDE["setup"], place, "start", *INSIDE_ANSWERS)
    head = world.git(place, "rev-parse", "HEAD", ok=False)
    expect(code == 0 and said.get("sent") == {"branch": "session/template", "other_branch": "main", "pushed": True}
           and world.branches(kept).get("main") == head,
           f"a copy of the template kept on GitHub: setup did not send its commit to main, and nothing else: "
           f"{said.get('sent')} {err[:120]}")
    check_setup_commit(world, "a copy of the template kept on GitHub", place, ["copy: set up"])
    pulled = world.sync(place, "pull", place / INSIDE["sync"])
    expect(pulled == {"branch": "session/template", "other_branch": "main"}
           and not (place / "a-change-of-centered.md").exists(),
           f"a branch of Centered's that came along with the copy: it was brought into the records: {pulled}")


def setup_beside(world: World) -> tuple[Path, Path]:
    """Setup beside the plugin, in a place on a branch of its own, with a
    repository on GitHub that has nothing in it yet."""
    kept = world.kept("github", "my-harbor")
    first = world.place("first-place", kept, "session/first")
    code, said, err = world.run(SETUP, first, "start", *BESIDE)
    sent = said.get("sent") or {}
    expect(code == 0 and said.get("committed") is True, f"beside the plugin: setup did not commit ({err[:160]})")
    check_setup_commit(world, "beside the plugin", first, ["copy: set up"])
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

    # A branch that did not begin from this copy's setup is not this copy's.
    apart = world.place("something-else", kept)
    world.git(apart, "checkout", "-q", "--orphan", "pages")
    world.git(apart, "rm", "-rfq", ".")
    (apart / "index.md").write_text("# Something else\n", encoding="utf-8")
    world.git(apart, "add", "index.md")
    world.git(apart, "commit", "-q", "-m", "Something else kept in the same repository")
    world.git(apart, "push", "-q", "origin", "pages")
    pulled = world.sync(first, "pull")
    expect(not (first / "index.md").exists() and "also_from" not in pulled and "uncommitted" not in pulled,
           f"a branch with another history: it was brought into the copy, or stood in the way: {pulled}")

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
    """A copy as the fault left it: set up from a place on a branch of its
    own, which became the branch its repository starts from, with a main
    branch made later by a place that sent to main."""
    kept = world.kept("github", "split-before")
    old = world.place("an-old-session", kept, "session/old")
    code, _, err = world.run(SETUP, old, "start", *BESIDE, "--no-commit")
    if code != 0:
        raise RuntimeError(f"a copy from before could not be set up: {err[:160]}")
    world.git(old, "add", "-A")
    world.git(old, "commit", "-q", "-m", f"copy: set up\n\nSkill: centered-setup\n\n{NAMES}")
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
           f"a copy split before: the checkup does not find what is on the old branch and not on main: {found}")

    pulled = world.sync(old, "pull")
    there = world.branches(kept)
    expect(pulled.get("other_branch") == "main" and pulled.get("pushed") is True and world.has(old, "oak")
           and there.get("main") == world.git(old, "rev-parse", "HEAD", ok=False) and not world.off_main(old),
           f"a copy split before: the place on the old branch did not bring main in and send all of it there: "
           f"{pulled}")
    new = world.place("a-new-place", kept)
    world.sync(new, "pull")
    expect(world.git(new, "symbolic-ref", "--short", "HEAD", ok=False) == "session/old"
           and world.has(new, "oak") and world.has(new, "elm"),
           "a copy split before: a place cloned from the branch the repository starts from does not get "
           "what main has")
    world.save(new, "ash", "Ash")
    sent = world.sync(new, "push")
    there = world.branches(kept)
    expect(sent.get("pushed") is True and there.get("main") == world.git(new, "rev-parse", "HEAD", ok=False)
           and there.get("session/old") != there.get("main"),
           f"a copy split before: a place on the old branch does not send to main: {sent}")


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

    # A commit that cannot be made is said plainly, and the files are written all the same.
    kept = world.kept("github", "cannot-commit")
    folder = world.place("cannot-commit", kept)
    world.git(folder, "config", "commit.gpgsign", "true")
    world.git(folder, "config", "gpg.program", str(base / "no-such-program"))
    code, said, _ = world.run(SETUP, folder, "start", *BESIDE)
    expect(code == 0 and said.get("committed") is False and said.get("commit_problem") and "sent" not in said
           and (folder / "manifest.json").is_file() and not world.branches(kept),
           f"a commit that cannot be made: setup does not say so, or sent something: {said.get('commit_problem')}")


def first_send() -> None:
    """Which branch is sent first to a remote with nothing in it."""
    spec = importlib.util.spec_from_file_location("centered_sync_copy", SYNC)
    sync = importlib.util.module_from_spec(spec)
    sys.modules["centered_sync_copy"] = sync
    spec.loader.exec_module(sync)
    for address in ("https://github.com/made_up/my-harbor.git", "git@github.com:made_up/my-harbor.git",
                    "ssh://git@github.com/made_up/my-harbor"):
        expect(sync.first_branch(address, "session/first") == "main", f"{address}: its first branch is not main")
    for address in ("/srv/git/my-harbor.git", "https://git.example.invalid/made_up/my-harbor.git"):
        expect(sync.first_branch(address, "session/first") == "session/first",
               f"{address}: its first branch is not the one this place is on")


def main() -> int:
    parser = argparse.ArgumentParser(description="Check that a copy's history begins on its main branch and stays there.")
    parser.add_argument("--github", action="store_true", help="also print each fault as a GitHub annotation")
    args = parser.parse_args()
    first_send()
    with tempfile.TemporaryDirectory() as folder:
        base = Path(folder).resolve()
        try:
            world = World(base)
            plain = centered(base)
            setup_inside(world, plain)
            setup_inside_kept(world, plain)
            keeping_in_step(world, *setup_beside(world))
            split_before(world)
            elsewhere(world)
            no_name_for_git(base)
        except (OSError, RuntimeError, LookupError, subprocess.SubprocessError) as error:
            faults.append(f"a made-up copy could not be built or used: {type(error).__name__}: {error}")
    for text in faults:
        print(f"::error::{text}" if args.github else text)
    if not faults:
        print("A copy's history begins on its main branch, and every place sends there and brings in the rest.")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
