#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
#
"""Check setup: the page that holds every word it says, and how the setup
script leads somebody through it, in places made up for the purpose.

    check_interview.py [--github]

What setup says is held on one page, skills/centered-setup/assets/interview.json.
The setup script reads it and prints one message at a time. An assistant that
cannot run the script reads the same page. Each message that was settled on
stands in this check as it is heard, and what the script prints is held
against it word for word.

The page. A question at the end of a message stands in a paragraph of its own.
No message holds one of git's words, a place the page does not say how to fill,
or a word about the hidden folder. Whatever the page has an assistant run is an
action and an option the script has, and each heading it points to is there.
The hand-over holds together whatever the facts are: one line on their name, one on
the names, one on where the two of them are, and the offer with its question
only where the records have no home yet.

The walk, with a made-up GitHub, a made-up gh, GitHub's own program, and a
made-up git between them. Nothing outside this machine is asked:

- "set me up" on their own computer with nobody signed in: the welcome, the one
  question, the hand-over, the code, the name, and the last message, with everything
  sent to a private repository of theirs. Nothing is written before they agreed
  and answered, and nothing leaves before they said yes;
- somebody signed in all along, somebody with no gh, a name they gave by
  themself, which is not asked about again, and a name that is taken;
- a not now, which is kept with its day and comes back;
- a chat on a machine of its own, where they make the repository in the browser,
  or the app's own connection does;
- each kind of place they may begin in: a folder of their notes is asked about;
  one that holds all sorts, such as Documents, or that a service keeps in step,
  gives way to a new folder, and is left as it was; a
  repository of their own is asked about only where it holds other things, an
  organization owns it, or nobody can see that it is private;
- records they have already: in this folder, in another one on this computer, on
  their GitHub, and two of them. There is no welcome then and no question. What
  is asked of GitHub is one question, after one file. An instance begun afresh
  before they signed in gives way to theirs, with what was told in it put aside.
  Where it cannot be brought, all is as it was;
- "look for my records", one thing at a time, to its end;
- "just let me try it", and being set up after it;
- signing in that is not done yet, a code that ran out, and an app that ends what
  a command leaves running;
- a home that is not private, that others can open, or that nobody can see is
  private gets nothing until that is settled, an app that lets nothing be sent
  says so first, and a step that was cut off is gone on with.

Among their own notes. What was settled on for somebody who begins in a folder
of them stands word for word on the pages that hold it. Such a folder, in which
git was begun once and never finished, is walked from the question to its home
on GitHub, and on to a second computer:

- after their yes to a home, before anything is made or sent, they are asked one
  of two things, and "ok" is an answer to both: whether their journal stays, by its
  name, which has a bracket in it, and with none there whether all of it may go.
  What stays is never in git, nor is another journal beside it, with the same words
  in its name;
- everything else goes, just as it is, but for what an app keeps for itself, a
  file of 50 MB and a page that holds a password by its name: the last two are
  named once, and all that stays again in the words that say it is there;
- what they said at one computer is to stay counts at the other before
  anything new there is saved, also where only the other has it, before they
  were asked, for what an editor staged, and for the copy that one keeps beside
  a page. So it does where the list of it was thrown away or emptied, here or on
  GitHub's website, even before the other one had heard of it. And what stays
  is not gone when it is thrown away there;
- what another computer sends for a note that stays here is in that note too;
- a note written in on two computers holds what both wrote, as often as they
  wrote it, such as a log of each day and a song with a refrain, and each value
  at its very top is one thing. One thrown away on one of them stays where the
  other wrote in it, and is beside a folder that has its name by now;
- while they sort their pages on two computers, each goes by its path alone,
  whichever of the two sends first, and none is lost;
- a run that finds another at work takes nothing away that the other brought,
  and half of a page that one was ended in writing is never taken for theirs;
- a note whose name a computer cannot hold, as Windows cannot hold one with a
  question mark, is not taken for thrown away there;
- when more than a fifth of them is gone at once, no other place loses them,
  and what is written meanwhile goes along. They are put back, or let go, as
  they say, and until then it stays open, whatever comes in new;
- a great many go in rounds, and until the last has gone it is not said to be
  there;
- until somebody has said what should stay, nothing of theirs is saved along;
- a README that GitHub began gives way to theirs, and what is in a repository that
  holds other things is not joined with their notes;
- in a folder that iCloud keeps in step, they hear so, and it begins elsewhere.

The settings page. One that an earlier version wrote keeps its sentences: the
check of the page changes none of them, and knows the line that says how much
to tell of updates. Only when asked for today's words does the script write
today's sentences, with every answer as it was, and it lists each line that
is gone, one of the person's own among them. An answer that someone typed with
a capital or behind a dash is taken for what it is, and what else stood on the
line stays, on one of its own. A sentence that only begins like an answer is
left as it is. A yes to sending something with words behind it is none, and
none is put back where the person has written something else. The line on the
monthly summary is empty until they are asked, and stays so. A name that was
taken off the page on a website, or changed there, goes from the person's own
record too, also where the page was saved there more than once, or was looked
at in between; one that only the record ever had stays, and so does everything
where the history does not tell what a skill last saved.

Exit codes: 0 when all is well, 1 when something is not.
"""

from __future__ import annotations

import argparse
import contextlib
import datetime
import hashlib
import importlib.util
import io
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
from pathlib import Path

TOP = Path(__file__).resolve().parent.parent
SETUP = TOP / "skills" / "centered-setup"
SCRIPT = SETUP / "scripts" / "setup_instance.py"
SYNC = TOP / "skills" / "plain-text-records" / "scripts" / "sync_instance.py"
PAGE = SETUP / "assets" / "interview.json"
# The one folder, at the top of a person's repository, that holds their instance.
C = ".centered"
# Someone who said every name by themself, as the options start takes, for the checks of what comes after setup.
WHOLE = ["--accepted", "--called", "Rowan", "--full-name", "Rowan E. Hale", "--system-name", "Harbor",
         "--assistant-name", "Sol", "--telemetry", "on"]
faults: list[str] = []

# What was settled on, message by message, as somebody called Turnip hears it who opened the folder harbor.
WELCOME = (
    "Welcome to 4C² Centered. You talk, and I keep track, so that you don't have to hold it all in your head.",
    "Before we start: I'm an AI assistant, not a doctor, lawyer, therapist or financial adviser. I can get things wrong, "
    "nothing I say is professional advice, and this isn't an emergency service. This is intended to be used by adults who "
    "can accept the terms and conditions for themselves. It should not be the only place you keep something that matters. "
    "Keeping your records private and secure is yours to do. You use this at your own risk; "
    "https://centered.fourcornercircle.com/docs/at-your-own-risk.html has all of the terms and conditions for you to review.",
    "If you agree to these terms and conditions, say \"I agree\" and we'll begin. Say \"just let me try it\" to look round "
    "first with made-up sample data. If you're already using Centered, say \"look for my records\".")
WHILE_TRYING = ("You've been looking round with the made-up sample data, and you can carry on for as long as you like. If you "
                "agree to these terms and conditions, say \"I agree\" and we'll begin.")
WHAT_TO_CALL_YOU = "What should I call you?"
MEET = "It's nice to meet you, Turnip. Let me know later if you want me to call you something different."
NO_NAME = "That's fine. Let me know later if you'd like me to call you something."
NAMES = "My name is EF and this system is called Centered. You can change those names if you'd like to."
ONLY_HERE = "For now, we're only working together in this folder, \"harbor\", so start our conversations here."
IN_A_NEW_ONE = ("Your own things stay just as they are. I've made a folder for this, \"Centered\", in your home folder, and "
                "for now we're only working together there, so start our conversations there.")
THEIR_NOTES = ("Your notes stay just as they are, and I can look after all of this folder for you.",
               "Shall I keep what you tell me in it, beside them?")
THEIR_NOTES_AGAIN = ("If you'd rather not, what you tell me gets a new folder of its own.", "Shall I keep it here, beside your notes?")
TWO_PAGES = "The two new pages in it, README and AGENTS, are from me."
NOTES_GO = "Your notes go to GitHub now, and so does what you add later."
ALL_OF_IT = (f"{NOTES_GO} Only you can open them there.", "Is that all right, or should one stay here?")
IN_THIS_CHAT = "For now, we're only working together in this one chat, so come back to it."
A_HOME = ("If you'd like, we can give your records a private home on GitHub, so that they're safe if something happens to this "
          "computer. You would also be able to use Centered in the cloud and on your other devices.")
A_HOME_FROM_A_CHAT = A_HOME.replace("this computer", "this chat").replace("in the cloud", "on your own computer")
NOW = "Would you like to do that now?"
AFTER_THEIR_REPOSITORY = ("My name is EF and this system is called My Harbor, after your repository. You can change those names "
                          "if you'd like to.")
A_HOME_ALREADY = "Your records have a private home on GitHub already, in \"my-harbor\", and I'll keep it up to date."
CODE = ("Great! Open https://github.com/login/device in your browser, sign in, and type this code:", "ABCD-1234",
        "Then say yes to what it asks, and tell me when it's done.",
        "No GitHub account yet? Make one first at github.com. It's free.")
SIGNED_IN = "You're signed in, thank you."
MAKING_IT = "I'll make your home on GitHub now, and it'll be private, so only you can open it."
ITS_NAME = "Shall we keep the name \"Centered\" for it, or would you like to call your system something else?"
YOURS_TO_MAKE = ("This one is yours to make, in your browser:", "https://github.com/new?name=Centered&visibility=private",
                 "It's called \"Centered\" there already. If you'd like to call your system something else, type that in its "
                 "place. Check that it says \"Private\", press \"Create repository\", and tell me the name.", CODE[-1])
TAKEN = ("You have something called \"Centered\" on GitHub already.", "What else shall I call this?")
NO_PROGRAM = ("GitHub's own small program isn't on this computer yet. https://cli.github.com has it. Tell me when it's there, "
              "and I'll do the rest. Until then, everything stays in this folder.")
ITS_HOME = ("Your records now have their own private home on GitHub, called \"Centered\", and I'll keep it up to date. To see "
            "for yourself that it's private, look for the word \"Private\" beside its name there. If something happens to this "
            "computer, your records are safe.")
ANYWHERE = "You can now use Centered anywhere that you have the plugin installed. Just say \"set me up\" there."
NIGHTLY = ("One last thing: I'll look over your records by myself every night, so that it all stays in good order. If your app "
           "asks you about that, please click \"Approve\".")
TALK = "From here you just talk, Turnip. Say something like \"had lunch with Sam, she's moving in March\" and it's kept."
REFUSED = "That's fine, I'll do it while we talk instead."
LATER = "That's fine. Just say so whenever you'd like it."
ONCE_MORE = "Shall we give your records their private home on GitHub now?"
BACK_HERE = "Welcome back, Turnip! Your records are here, just as you left them."
BACK_THERE = "Welcome back, Turnip! Your records are in your folder \"harbor\" on this computer, just as you left them."
OPEN_IT = "Open that folder, and I'll go on there."
BACK_FROM_GITHUB = "Welcome back, Turnip! I found your records on GitHub, and they're here now, just as you left them."
WHICH = ("I found two: \"Centered\" and \"Harbor\".", "Which one shall we use?")
TOGETHER = "Let's find them together. "
SIGN_IN_TO_LOOK = (TOGETHER + "I've looked on this computer, and I don't see them here. To look on your GitHub, I need you to "
                   "sign in there. Open https://github.com/login/device in your browser, sign in, and type this code:",
                   *CODE[1:3])
ANOTHER_FOLDER = "Right now we're in the folder \"harbor\". Were they in another one? If you know its name, tell me."
NOT_YET_SEEN = TOGETHER + "I've looked on this computer and on your GitHub, and I don't see them yet. " + ANOTHER_FOLDER
NOT_THERE_EITHER = "Thank you. I don't see them on your GitHub either. " + ANOTHER_FOLDER
ITS_HOME_IS_CALLED = ("What's their home on GitHub called? It's \"Centered\", unless you gave it another name. \"I don't know\" "
                      "is fine.")
IN_THE_CLOUD = TOGETHER + "I've looked on your GitHub, and I don't see them yet. " + ITS_HOME_IS_CALLED
WHERE_WE_BEGAN = ("Then they're probably still where we began, in an earlier chat or on another computer. Say \"set me up\" "
                  "there, and we'll give them a home on GitHub. After that, I'll find them from anywhere. Or we start fresh "
                  "here, and bring them in when they turn up.")
LOOK_ROUND = ("Look round for as long as you like. The people and things in here are made up, and nothing you tell me is kept. "
              "Ask me \"who is Dee?\" or \"what's coming up?\", or just talk to me.",
              "When you'd like it for real, say \"set me up\".")

GITS_WORDS = ("git", "commit", "commits", "committed", "push", "pushed", "pull", "pulled", "branch", "branches",
              "merge", "merged", "clone", "fetch", "rebase", "remote")


def called(system: str, *words: str) -> list[str]:
    """The same words, for somebody who calls their system something else."""
    return [text.replace("to use Centered", f"to use {system}").replace("now use Centered", f"now use {system}") for text in words]


def fault(text: str) -> None:
    faults.append(text)


def message(*paragraphs: str) -> str:
    return "\n\n".join(paragraphs)


def load(path: Path):
    spec = importlib.util.spec_from_file_location("centered_setup_instance", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules["centered_setup_instance"] = module
    spec.loader.exec_module(module)
    return module


def run(script: Path, folder: Path, *words: str) -> tuple[int, dict, str]:
    """Run a script in a folder: its exit code, what it printed as
    JSON when it printed any, and what it said besides. One that is not done
    after two minutes never will be, and is ended."""
    try:
        done = subprocess.run([sys.executable, str(script), *words], cwd=folder, capture_output=True, text=True,
                              encoding="utf-8", timeout=120)
    except subprocess.TimeoutExpired:
        return 124, {}, f"{script.name} {' '.join(words)}: not done after two minutes"
    try:
        printed = json.loads(done.stdout)
    except ValueError:
        printed = {}
    return done.returncode, printed if isinstance(printed, dict) else {}, done.stderr.strip()


def git(folder: Path, *words: str) -> str:
    done = subprocess.run(["git", *words], cwd=folder, capture_output=True, text=True, encoding="utf-8")
    return done.stdout.strip()


def holds(folder: Path) -> dict[str, str]:
    """Every file in a folder outside .git, with a fingerprint of what it holds."""
    return {path.relative_to(folder).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in sorted(folder.rglob("*"))
            if path.is_file() and ".git" not in path.relative_to(folder).parts}


def beside(base: Path, name: str = "beside", kept: str = "my-harbor") -> Path:
    """A folder beside the plugin: empty, in a repository of its own whose
    remote cannot be checked from here, named my-harbor by the person."""
    copy = base / name
    copy.mkdir()
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=copy, check=True, capture_output=True)
    subprocess.run(["git", "remote", "add", "origin", str(base / f"{kept}.git")], cwd=copy, check=True,
                   capture_output=True)
    return copy


# The made-up gh. What it is asked is noted. It answers for the made-up GitHub, a folder with a repository for each name,
# of which the page "says" has what GitHub says of it. Who is signed in is a page in the home folder. "auth login" waits
# for their part, which is a page as well: "yes", "over" once the code has run out, or "broken" where it cannot go on.
GH = """#!/bin/sh
echo "$*" | tr '\\n' ' ' >> 'BASE/asked'; echo >> 'BASE/asked'
hub='BASE/github' me=$(cat "$HOME/.signed-in" 2>/dev/null)
place() { ls -d "$hub/${1%%/*}"/*.git 2>/dev/null | grep -ixF "$hub/$1.git" | head -1 | grep .; }
case "$1 $2" in
'auth status') test -n "$me"; exit;;
'auth git-credential') cat > /dev/null; [ -z "$me" ] || { echo "username=$me"; echo password=made-up; }; exit;;
'auth login')
  echo "! First copy your one-time code: $(cat BASE/code 2>/dev/null || echo ABCD-1234)" >&2
  while [ -d 'BASE' ]; do
    case "$(cat 'BASE/their-part' 2>/dev/null)" in
    yes) echo made_up > "$HOME/.signed-in"; exit;;
    over) echo 'failed to authenticate via web browser: context deadline exceeded' >&2; exit 1;;
    broken) echo 'failed to save the token: no keyring' >&2; exit 1;;
    esac; sleep 0.2
  done; exit 1;;
esac
[ -n "$me" ] || { echo 'To get started with GitHub CLI, please run:  gh auth login' >&2; exit 4; }
case "$1 $2" in
'repo create')
  if place "$me/$3" > /dev/null; then echo 'GraphQL: Name already exists on this account (createRepository)' >&2; exit 1; fi
  git init -q --bare -b main "$hub/$me/$3.git"; echo "${4#--}" > "$hub/$me/$3.git/says"; echo "https://github.com/$me/$3";;
'api 'u*) echo "$me";;
'api graphql')
  for each in $(ls -td "$hub/$me"/*.git 2>/dev/null); do
    if git -C "$each" cat-file -e HEAD:.centered/manifest.json 2>/dev/null; then echo "$me/$(basename "$each" .git)"; fi; done;;
'api repos/'*)
  name=${2#repos/} rest=; case "$name" in */*/*) rest=${name#*/*/} name=${name%%"/$rest"};; esac
  each=$(place "$name") || { echo 'gh: Not Found (HTTP 404)' >&2; exit 1; }
  case "$rest" in
  commits) git -C "$each" rev-parse -q --verify HEAD; exit;;
  contents/*) git -C "$each" cat-file -e "HEAD:${rest#contents/}"; exit;;
  esac
  says=$(cat "$each/says"); private=true owner=Somebody; fork='"fork": false'
  case "$says" in public) private=false;; nothing) exit 1;; shared) owner=Organization;;
  fork) private=false fork='"fork": true, "parent": {"full_name": "four-corner-circle/centered"}';; esac
  case "$*" in *.private*) echo "$private";; *) echo "{\\"private\\": $private, $fork, \\"owner\\": {\\"type\\": \\"$owner\\"}}";; esac;;
esac
"""
# The made-up git: what would go to GitHub goes to the made-up one, where git has something to sign in with there, by its
# own settings in that place, or where the app signs it in. Where the page "git-says" is there, nothing can be sent at all.
GIT = """#!/bin/sh
for word in "$@"; do case "$word" in fetch|push|ls-remote)
  case "$* $('GIT' remote -v 2>/dev/null)" in *https://github.com/*) ;; *) exec 'GIT' "$@";; esac
  if [ -f 'BASE/git-says' ]; then cat 'BASE/git-says' >&2; exit 128; fi
  case "$*" in *four-corner-circle*) echo "fatal: could not read Username for 'https://github.com'" >&2; exit 128;; esac
  if [ ! -f 'BASE/the-app-signs-in' ] && ! printf 'protocol=https\\nhost=github.com\\n\\n' | 'GIT' credential fill > /dev/null 2>&1; then
    case "$(env)" in *ASKPASS=an-editor*) echo "$word" > 'BASE/asked-who';; esac
    echo "fatal: could not read Username for 'https://github.com': terminal prompts disabled" >&2; exit 128; fi
  exec 'GIT' -c 'url.BASE/github/.insteadOf=https://github.com/' "$@";; esac; done
exec 'GIT' "$@"
"""


class World:
    """A made-up computer of somebody's, and the GitHub that all of them share here."""

    def __init__(self, base: Path) -> None:
        self.base, self.hub, self.homes = base, base / "github", 0
        self.hub.mkdir()
        self.bin = base / "tools"
        self.bin.mkdir()
        for name, text in (("gh", GH), ("git", GIT)):
            (self.bin / name).write_text(text.replace("BASE", str(base)).replace("'GIT'", shlex.quote(shutil.which("git") or "git")),
                                         encoding="utf-8")
            (self.bin / name).chmod(0o755)
        # What git is told for the whole computer is a page of its own here, where anything written to it would be seen.
        self.everywhere = base / "gitconfig"
        self.everywhere.touch()
        os.environ["GIT_CONFIG_GLOBAL"] = str(self.everywhere)
        self.path = os.environ.get("PATH", "")
        os.environ["PATH"] = f"{self.bin}{os.pathsep}{self.path}"

    def computer(self, signed_in: bool = False, gh: bool = True, chat: bool = False) -> Path:
        """Another computer, or a chat's own machine: a home folder with nothing in it, and a folder harbor there."""
        self.homes += 1
        home = self.base / f"home-{self.homes}"
        (home / "harbor").mkdir(parents=True)
        (home / "tmp").mkdir()
        os.environ.update(HOME=str(home), TMPDIR=str(home / "tmp"))
        tempfile.tempdir = None
        for page in ("their-part", "code", "git-says", "the-app-signs-in"):
            (self.base / page).unlink(missing_ok=True)
        if signed_in:
            (home / ".signed-in").write_text("made_up\n", encoding="utf-8")
        if chat:
            (self.base / "the-app-signs-in").touch()
        # Without gh, a real one on this machine is never met: only what these checks need is on the PATH.
        bare = self.base / "without-gh"
        if not bare.is_dir():
            bare.mkdir()
            (bare / "git").symlink_to(self.bin / "git")
            for tool in ("sh", "cat", "env"):
                (bare / tool).symlink_to(shutil.which(tool) or f"/bin/{tool}")
        os.environ["PATH"] = f"{self.bin}{os.pathsep}{self.path}" if gh else str(bare)
        return home / "harbor"

    def says(self, name: str, what: str = "private", owner: str = "made_up") -> Path:
        """A repository on the made-up GitHub, and what GitHub says of it."""
        place = self.hub / owner / f"{name}.git"
        if not place.is_dir():
            subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(place)], check=True, capture_output=True)
        (place / "says").write_text(what, encoding="utf-8")
        return place

    def holding(self, name: str, files: dict[str, str], by: str = "turnip", what: str = "private") -> Path:
        """One that holds something already."""
        place, seed = self.says(name, what), self.base / f"seed-{name}"
        seed.mkdir()
        git(seed, "init", "-q", "-b", "main")
        for path, text in files.items():
            (seed / path).parent.mkdir(parents=True, exist_ok=True)
            (seed / path).write_text(text, encoding="utf-8")
        git(seed, "add", "-A")
        git(seed, "-c", f"user.name={by}", "-c", "user.email=turnip@example.org", "commit", "-q", "--no-verify", "-m", "theirs")
        git(seed, "push", "-q", str(place), "main")
        return place

    def folder_of(self, name: str, what: str = "private", owner: str = "made_up", files: dict[str, str] | None = None) -> Path:
        """An empty folder in a repository of its own on GitHub, under this name, with these files of theirs in it."""
        self.says(name, what, owner)
        folder = Path.home() / name
        folder.mkdir()
        git(folder, "init", "-q", "-b", "main")
        git(folder, "remote", "add", "origin", f"https://github.com/{owner}/{name}.git")
        for path, text in (files or {}).items():
            (folder / path).write_text(text, encoding="utf-8")
        return folder

    def asked(self) -> list[str]:
        """What GitHub was asked since the last time."""
        page = self.base / "asked"
        said = page.read_text(encoding="utf-8").splitlines() if page.is_file() else []
        page.write_text("", encoding="utf-8")
        return said


def heard(shape: str, there: Path, words: str | list[str], *wanted: str, code: int = 0, key: str = "say", **step) -> dict:
    """Run one action, and hold what it says to what was settled on, word for word, and the rest of it to what is given.
    Nothing in braces is ever left, and only the actions that say so write anything."""
    words = shlex.split(words) if isinstance(words, str) else words
    before = holds(there) if words[0] in ("ask", "find", "hand-over") else None
    found, printed, said = run(SCRIPT, there, *words)
    if found != code or wanted and printed.get(key) != message(*wanted):
        fault(f"{shape}: {' '.join(words)} ({found}) says {str(printed.get(key))[:400]!r}, and not {message(*wanted)[:400]!r} "
              f"{said[:200]}")
    for name, value in step.items():
        if printed.get(name) != value:
            fault(f"{shape}: {' '.join(words)}: {name} is {str(printed.get(name))[:200]!r}, and not {str(value)[:200]!r}")
    left = re.findall(r"\{[a-z_ ]+\}", json.dumps({name: value for name, value in printed.items() if name != "fill"}))
    if [place for place in left if place != "{setting}"]:
        fault(f"{shape}: {' '.join(words)}: a place is not filled in: {left}")
    if before is not None and holds(there) != before:
        fault(f"{shape}: {' '.join(words)} wrote something")
    return printed


def leads_to(shape: str, step: dict, *wanted: str) -> None:
    """Whether the replies a step prints lead to each of these."""
    told = " ".join(f"{reply.get('add', '')} {reply.get('do', '')}" for reply in step.get("replies", []))
    for words in wanted:
        if words not in told:
            fault(f"{shape}: no reply leads to {words!r}: {told[:300]}")


def set_up(shape: str, folder: Path, *words: str) -> Path:
    """Somebody who agreed and gave these answers, set up: the top of the folder their instance is in."""
    _, step, _ = run(SCRIPT, folder, "ask", "--fresh", "--accepted", *words)
    code, made, said = run(SCRIPT, folder, "start", *shlex.split(step.get("start", "")))
    if code != 0 or made.get("committed") is not True:
        fault(f"{shape}: start did not set them up: {step.get('step')} {code} {said[:200]}")
        raise RuntimeError(shape)
    return Path(made["copy"]).parent


def told(folder: Path, name: str = "Maya Okafor") -> None:
    """Something they told since, and it is kept."""
    page = folder / C / "records" / "personhood" / "people" / f"{name.split()[0].lower()}.md"
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text(f"---\nname: {name}\n---\n\n# {name}\n", encoding="utf-8")
    git(folder, "add", "-A", C)
    git(folder, "commit", "-q", "--no-verify", "-m", f"people: {name}")


def setting(folder: Path, name: str) -> str | None:
    found = re.search(rf"(?m)^{name}:[ ]?(.*)$", (folder / C / "settings.md").read_text(encoding="utf-8"))
    return found.group(1) if found else None


def texts(node, at: str = ""):
    """Every text on the page, with where it stands."""
    if isinstance(node, dict):
        for name, value in node.items():
            yield from texts(value, f"{at}.{name}" if at else name)
    elif isinstance(node, list):
        for number, value in enumerate(node):
            yield from texts(value, f"{at}[{number}]")
    elif isinstance(node, str):
        yield at, node


def check_page(page: dict, setup) -> None:
    """What holds for every text on the page, whoever hears it."""
    script = SCRIPT.read_text(encoding="utf-8")
    actions = set(re.findall(r'"([a-z-]+)"', re.search(r'choices=\["look"[^\]]*\]', script).group()))
    options = set(re.findall(r'add_argument\(\s*"(--[a-z-]+)"(?:, "(--[a-z-]+)")?', script))
    options = {option for pair in options for option in pair if option}
    pages = {"skill": "SKILL.md", "references/a-repository-of-their-own.md": "references/a-repository-of-their-own.md"}
    for at, text in texts(page):
        last = at.rsplit(".", 1)[-1]
        to_them = last.startswith(("say", "ways_in")) or last in ("welcome", "again", "great", "signed_in", "not_there", "anywhere",
                                                                  "nightly", "talk", "refused")
        if to_them:
            ends = text.split("\n\n")[-1]
            if text.endswith("?") and len(re.findall(r"[.!?](?=\s|$)", ends)) != 1:
                fault(f"{at}: the question at its end does not stand in a paragraph of its own: {ends!r}")
            words = set(re.findall(r"[a-z]+", text.lower().replace("https://github.com", "")))
            if words & set(GITS_WORDS) or "us" "er" in words or C in text or "hidden" in words or "sync" in words:
                fault(f"{at}: it holds one of git's words, a word about the hidden folder, or one for the person that Centered "
                      "never says")
            if "!" in text.replace("Welcome back, {called}!", "").replace("Great!", ""):
                fault(f"{at}: an exclamation mark that was not settled on")
        for action, rest in re.findall(r"\b[Rr]un (ask|find|join|try|home|start|hand-over|look|moved)\b((?: --?[a-z-]+| OWNER/\S+|"
                                       r" \"[^\"]*\")*)", text):
            if action not in actions or set(re.findall(r"--[a-z-]+", rest)) - options:
                fault(f"{at}: it has an assistant run {action}{rest}, which the script does not take")
        if last == "add" and set(re.findall(r"--[a-z-]+", text)) - options:
            fault(f"{at}: it adds {text}, which ask does not take")
        for heading, where in re.findall(r'"([A-Z][^"]+)" in (?:the )?(skill|references/a-repository-of-their-own\.md)\b', text):
            held = (SETUP / pages[where]).read_text(encoding="utf-8")
            if f"# {heading}\n" not in held and f"**{heading}" not in held:
                fault(f"{at}: it sends the assistant to \"{heading}\", which is not on {pages[where]}")
    if set(page["home"]["missing"]) != {"about", "not_found", "public", "unseen", "not_for_this", "shared", "apart", "joined", "saved", "sent"}:
        fault("home, missing: it is not said what to do about each thing that may stand in the way")


def check_hand_over(page: dict, setup) -> None:
    """The hand-over, whatever the facts are."""
    part = page["hand_over"]
    lines = {line["name"]: line for line in part["lines"]}
    if set(part["facts"]) != set(setup.FACTS) or len(lines) != len(part["lines"]):
        fault(f"hand_over: the page's facts and the script's differ, or two lines have one name: "
              f"{sorted(set(part['facts']) ^ set(setup.FACTS))}")
        return
    for name, line in lines.items():
        for fact, value in line["when"].items():
            if not set(value if isinstance(value, list) else [value]) <= set(setup.FACTS.get(fact, ())):
                fault(f"hand_over, {name}: it is said under {fact} being {value!r}, which the script never finds")
        places = set(re.findall(r"\{[a-z_]+\}", line["say"]))
        if places - set(part["fill"]) or not line["when"]:
            fault(f"hand_over, {name}: the page does not say how to fill {sorted(places)}, or when it is said")
    # How many of each of these are said at once, at least and at most.
    once = {("nice_to_meet_you", "no_name"): (1, 1), ("names", "names_after_repository"): (1, 1),
            ("new_folder", "this_folder", "this_chat", "on_github"): (1, 1), ("not_saved", "not_saved_by_hand"): (0, 1),
            ("offer_on_their_computer", "offer_in_a_chat"): (0, 1), ("new_pages", "new_page"): (0, 1)}
    facts = sorted(setup.FACTS)
    for values in itertools.product(*(setup.FACTS[name] for name in facts)):
        state = dict(zip(facts, values))
        _, said = setup.say_hand_over(part, state, {})
        wrong = [names for names, (least, most) in once.items() if not least <= len({*names} & {*said}) <= most]
        offered = state["where"] == "here"
        if wrong or ("question" in said) != offered or offered != bool({"offer_on_their_computer", "offer_in_a_chat"} & {*said}) \
                or offered and said[-1] != "question" or ("away_from_github" in said) != (state["where"] in ("stays", "elsewhere")):
            fault(f"hand_over: with {state}, the words do not hold together: {said}")
            return


def check_settled(page: dict) -> None:
    """Each settled sentence that no walk below comes by stands on the page."""
    held = {text.replace("{called}", "Turnip").replace("{folder}", "harbor").replace("{system_name}", "Centered")
            for _, text in texts(page)}
    for text in (message("Here's a new code. Open https://github.com/login/device and type it there:", "{code}"), "Is there one more button on that page?",
                 "I can't get you signed in to GitHub just now, so it all stays in this folder."):
        if text not in held:
            fault(f"what was settled on is not on the page word for word: {text!r}")


def from_start_to_end(world: World) -> None:
    """On their own computer, with nobody signed in: from "set me up" to the last message."""
    shape, harbor = "on their own computer", world.computer()
    step = heard(shape, harbor, "ask --own-computer", *WELCOME, step="terms")
    if "connection to GitHub of its own" not in str(step.get("before")):
        fault(f"{shape}: nobody is signed in with gh, and the assistant is not told to look with its app's own connection")
    leads_to(shape, step, "--accepted", "Run try", "Run find --own-computer", "--unclear")
    heard(shape, harbor, "ask --fresh --unclear",
          "For this one I need the words \"I agree\". Or just look round, with the made-up sample data.")
    step = heard(shape, harbor, "ask --own-computer --fresh --accepted", WHAT_TO_CALL_YOU, step="question")
    leads_to(shape, step, "--called", "--no-name", "--unclear")
    heard(shape, harbor, "ask --fresh --accepted --unclear", "I didn't catch a name there.", WHAT_TO_CALL_YOU)
    for words in ("start --called Turnip", "start --accepted", "start --accepted --called ' '", "start --accepted --called T --no-name"):
        if run(SCRIPT, harbor, *shlex.split(words))[0] != 2 or any(harbor.iterdir()):
            fault(f"{shape}: {words} did not stop, or wrote something")
    step = heard(shape, harbor, "ask --own-computer --fresh --accepted --called Turnip", step="ready",
                 start="--accepted --own-computer --fresh --called Turnip")
    _, made, _ = run(SCRIPT, harbor, "start", *shlex.split(step["start"]))
    if (made.get("committed"), made.get("sent"), git(harbor, "status", "--porcelain"), git(harbor, "symbolic-ref", "HEAD")) != (
            True, {"remote": False}, "", "refs/heads/main"):
        fault(f"{shape}: start did not save all of it there, on a branch called main, or sent something: {made.get('sent')}")
    kept = {name: setting(harbor, name) for name in ("called", "full_name", "system_name", "assistant_name", "telemetry", "privacy")}
    if kept != {"called": "Turnip", "full_name": "", "system_name": "Centered", "assistant_name": "EF", "telemetry": "", "privacy": "local"}:
        fault(f"{shape}: the settings page does not hold their name and the usual for the rest: {kept}")
    step = heard(shape, harbor, "hand-over --nightly", MEET, NAMES, f"{ONLY_HERE} {A_HOME}", NOW)
    leads_to(shape, step, "Run home --own-computer --nightly --yes", "Run home --own-computer --nightly --later")
    world.asked()
    step = heard(shape, harbor, "home --nightly --yes", *CODE, part="sign_in")
    leads_to(shape, step, "Run home --own-computer --nightly --yes", "--yes --again", "--later")
    if [*world.hub.rglob("*.git")]:
        fault(f"{shape}: something is on GitHub before they have said what it is called")
    (world.base / "their-part").write_text("yes", encoding="utf-8")
    heard(shape, harbor, "home --yes", f"{SIGNED_IN} {MAKING_IT}", ITS_NAME, part="name")
    heard(shape, harbor, "home --name Centered --nightly", ITS_HOME, ANYWHERE, NIGHTLY, part="done", say_then=TALK,
          say_if_refused=message(REFUSED, TALK))
    there = world.hub / "made_up" / "Centered.git"
    if (there / "says").read_text(encoding="utf-8").strip() != "private" or git(there, "rev-parse", "main") != git(harbor, "rev-parse", "HEAD") \
            or git(harbor, "status", "--porcelain") or setting(harbor, "privacy") != "checked":
        fault(f"{shape}: the home is not private, or not everything went there")
    heard(shape, harbor, "home --yes", part="on_github", say=None)
    heard(shape, harbor, "ask --own-computer", BACK_HERE, where="here", replies=None)
    (Path.home() / ".signed-in").unlink()
    (world.base / "their-part").unlink()
    heard(f"{shape}, where their sign-in ran out", harbor, "home --yes", "I need you to sign in to GitHub once more, so that I can "
          "save there. " + CODE[0].removeprefix("Great! "), *CODE[1:3], part="sign_in")
    (world.base / "their-part").write_text("yes", encoding="utf-8")
    heard(f"{shape}, where their sign-in ran out", harbor, "home --yes", part="on_github", say=None)


def found_again(world: World) -> None:
    """Their records are somewhere already: no welcome, no terms and no question. The home made above is on GitHub."""
    shape, harbor = "another folder on the same computer", Path.home() / "harbor"
    letter = Path.home() / "Projects" / "letter"
    letter.mkdir(parents=True)
    (letter / "draft.txt").write_text("Something of their own.\n", encoding="utf-8")
    world.asked()
    step = heard(shape, letter, "ask --own-computer", BACK_THERE, where="this_computer", folder=str(harbor), say_if_you_cannot=OPEN_IT)
    leads_to(shape, step, "Run ask --own-computer --fresh")
    heard(shape, letter, "find --offline", BACK_THERE, where="this_computer")
    heard(f"{shape}, the home folder itself", Path.home(), "find --offline", BACK_THERE)
    if world.asked():
        fault(f"{shape}: GitHub was asked, though their records are on this computer")
    shutil.copytree(harbor, Path.home() / "Library")  # a Mac would ask them about that one, and no link is followed
    (Path.home() / "a-link").symlink_to(harbor, target_is_directory=True)
    heard(f"{shape}, with others that are not looked into", letter, "find --offline", BACK_THERE, where="this_computer")

    shape, harbor = "a second computer", world.computer(signed_in=True)
    step = heard(shape, harbor, "ask --own-computer", where="on_github", repository="made_up/Centered", say=None)
    asked = world.asked()
    if [line.partition("query")[0] for line in asked] != ["api graphql --paginate -f "] \
            or 'nodes { nameWithOwner object(expression: "HEAD:.centered/manifest.json") { __typename } }' not in asked[0]:
        fault(f"{shape}: it is not one question that looks for the hidden folder and nothing else: {asked}")
    if "Run join --own-computer made_up/Centered," not in str(step.get("do")):
        fault(f"{shape}: it is not said how to bring their records here: {step.get('do')}")
    heard(shape, harbor, "join made_up/Centered --own-computer", BACK_FROM_GITHUB, where="github", folder=str(harbor), set_up=True,
          say_if_you_cannot=None)
    told(harbor)
    if run(SYNC, harbor / C, "push")[1].get("pushed") is not True or world.everywhere.read_text(encoding="utf-8"):
        fault(f"{shape}: nothing can be saved from there, or git was told something for the whole computer")

    shape, harbor = "a third, in a folder with other things, with nobody signed in", world.computer()
    (harbor / "notes.txt").write_text("Something of their own.\n", encoding="utf-8")
    heard(shape, harbor, "find --own-computer", *SIGN_IN_TO_LOOK, step="looking", turn="sign_in")
    (world.base / "their-part").write_text("yes", encoding="utf-8")
    heard(shape, harbor, "find --own-computer", where="on_github", repository="made_up/Centered")
    small = world.hub / "made_up" / "centered.git"  # GitHub takes its name in either letters
    small.symlink_to("Centered.git")
    heard(shape, harbor, "join --own-computer https://github.com/made_up/centered.git", BACK_FROM_GITHUB, where="github",
          folder=str(Path.home() / "centered"), say_if_you_cannot="They're in the folder \"centered\", in your home folder. "
          "Open that one, and I'll go on there.")
    small.unlink()
    if [path.name for path in harbor.iterdir()] != ["notes.txt"]:
        fault(f"{shape}: the folder with other things was not left as it was")

    # Begun afresh before they signed in: theirs comes in its place, and what was told here is put aside for it.
    shape, harbor = "begun afresh, and then signed in", set_up("begun afresh", world.computer(), "--own-computer", "--called", "Nip")
    (Path.home() / ".signed-in").write_text("made_up\n", encoding="utf-8")
    heard(f"{shape}, with nothing told", harbor, "home --yes", where="on_github", repository="made_up/Centered")
    heard(f"{shape}, and they name the one they have", harbor, "home --at made_up/Centered", where="on_github",
          repository="made_up/Centered")
    told(harbor, "Dee Walsh")
    step = heard(shape, harbor, "home --yes", "You have records on GitHub already, in \"Centered\".",
                 "Shall we go on with those, and bring along what you've told me here?", part="already")
    leads_to(shape, step, "Run join --own-computer made_up/Centered", "Run home --own-computer --yes --fresh")
    step = heard(shape, harbor, "join made_up/Centered", BACK_FROM_GITHUB, folder=str(harbor))
    people = harbor / C / "records" / "personhood" / "people"
    aside = harbor / ".git" / "centered-before"
    if str(aside) not in str(step.get("do")) or not (aside / "records" / "personhood" / "people" / "dee.md").is_file() \
            or not (people / "maya.md").is_file() or (people / "dee.md").exists() or git(harbor, "status", "--porcelain"):
        fault(f"{shape}: theirs did not come in its place, or what was told here is not put aside and named: {step.get('do')}")

    # The same beside a page of their own: theirs goes in a new folder, and that page is where it was.
    shape, harbor = "begun afresh, beside things of their own", set_up("begun afresh", world.computer(), "--own-computer", "--called", "Nip")
    (Path.home() / ".signed-in").write_text("made_up\n", encoding="utf-8")
    (harbor / "novel.md").write_text("It was a dark night.\n", encoding="utf-8")
    git(harbor, "add", "novel.md")
    git(harbor, "commit", "-q", "--no-verify", "-m", "a novel")
    told(harbor, "Dee Walsh")
    step = heard(shape, harbor, "join made_up/Centered", BACK_FROM_GITHUB, folder=str(Path.home() / "Centered"))
    if not (harbor / "novel.md").is_file() or (harbor / C).exists() or git(harbor, "status", "--porcelain") \
            or str(harbor / ".git" / "centered-before") not in str(step.get("do")) \
            or not (harbor / ".git" / "centered-before" / "records" / "personhood" / "people" / "dee.md").is_file():
        fault(f"{shape}: a page of theirs is gone, or what was told there is not put aside: {step.get('do')}")
    heard(f"{shape}, in that folder later on", harbor, "ask --own-computer", BACK_THERE.replace("harbor", "Centered"), where="this_computer")
    shape, harbor = "begun afresh, with its first page written anew", set_up("begun afresh", world.computer(), "--own-computer", "--called", "Nip")
    (Path.home() / ".signed-in").write_text("made_up\n", encoding="utf-8")
    (harbor / "README.md").write_text("# Mine now\n", encoding="utf-8")
    git(harbor, "commit", "-q", "--no-verify", "-am", "my page")
    heard(shape, harbor, "join made_up/Centered", BACK_FROM_GITHUB, folder=str(Path.home() / "Centered"))
    if (harbor / "README.md").read_text(encoding="utf-8") != "# Mine now\n":
        fault(f"{shape}: it is gone")

    # They were found, and they want a new one all the same: a yes to a home makes one, and brings no other back.
    shape, harbor = "a new one, though they have one", set_up("a new one", world.computer(signed_in=True), "--own-computer", "--called", "Nip")
    heard(shape, harbor, "home --yes", f"Great! {MAKING_IT}", ITS_NAME, part="name")
    # Where nothing can be written but in the folder they opened, nobody is left with an error.
    shape, harbor = "a home folder that takes nothing", world.computer()
    (harbor / "notes.txt").write_text("Something of their own.\n", encoding="utf-8")
    was, closed = os.environ["HOME"], world.base / "closed"
    closed.write_text("", encoding="utf-8")
    os.environ["HOME"] = str(closed / "home")
    heard(shape, harbor, "join made_up/Centered", code=4, where="not_brought")
    code, _, said = run(SCRIPT, harbor, "start", "--accepted", "--fresh", "--new-folder", "--called", "Turnip")
    os.environ["HOME"] = was
    if code != 4 or "open a new, empty folder" not in said or "\n" in said or [path.name for path in harbor.iterdir()] != ["notes.txt"]:
        fault(f"{shape}: start does not say so in a line, or wrote something: {code} {said[:300]}")

    shape, harbor = "two of them on GitHub", world.computer(signed_in=True)
    other = harbor.with_name("other")
    git(harbor, "clone", "-q", str(world.hub / "made_up" / "Centered.git"), str(other))
    git(other, "push", "-q", str(world.says("Harbor")), "HEAD:main")
    shutil.rmtree(other)
    os.utime(world.hub / "made_up" / "Centered.git")
    step = heard(shape, harbor, "ask --own-computer", *WHICH, step="which")
    leads_to(shape, step, "Run join --own-computer made_up/Centered", "Run join --own-computer made_up/Harbor", "Run ask --own-computer --fresh")
    late = Path.home() / "late"
    late.mkdir()
    (Path.home() / ".signed-in").unlink()
    set_up(shape, late, "--own-computer", "--called", "Nip")
    (Path.home() / ".signed-in").write_text("made_up\n", encoding="utf-8")
    step = heard(f"{shape}, after a yes to a home", late, "home --yes --nightly", *WHICH, step="which")
    leads_to(shape, step, "Run home --own-computer --nightly --yes --fresh")
    shutil.rmtree(late)
    run(SCRIPT, harbor, "join", "made_up/Harbor")
    # One that cannot be brought leaves all as it was, also for somebody looking round.
    there = harbor.with_name("round")
    there.mkdir()
    run(SCRIPT, there, "try")
    (there / "README.md").write_text("# Something of their own\n", encoding="utf-8")
    before = holds(there)
    world.says("Harbor", "nothing")
    (world.base / "git-says").write_text("fatal: unable to access 'https://github.com/': Could not resolve host\n", encoding="utf-8")
    heard("records that cannot be brought here", there, "join made_up/Centered", code=4, where="not_brought")
    if holds(there) != before or (there / ".git").exists() or (Path.home() / "Centered").exists():
        fault("records that cannot be brought here: something was left behind, or what was there for looking round is gone")
    for folder, name in ((there, "notes.txt"), (Path.home() / "Centered", "README.md")):  # the new folder is there, with a page
        folder.mkdir(exist_ok=True)
        (folder / name).write_text("Something of their own.\n", encoding="utf-8")
    heard("records that cannot be brought here", there, "join made_up/Centered", code=4, where="not_brought")
    if [path.name for path in (Path.home() / "Centered").iterdir()] != ["README.md"]:
        fault("records that cannot be brought here: a page of theirs in the folder they would have gone to is gone")
    (world.base / "git-says").unlink()
    heard("two of them on this computer", there.parent, "find --offline", step="found")
    shutil.rmtree(world.hub / "made_up" / "Harbor.git")


def looking_together(world: World) -> None:
    """"Look for my records", where none are found."""
    shape, harbor = "look for my records", world.computer(signed_in=True)
    os.rename(world.hub / "made_up", world.hub / "elsewhere")
    step = heard(shape, harbor, "find --own-computer", NOT_YET_SEEN, turn="folder")
    leads_to(shape, step, "Run find --own-computer --folder")
    heard(shape, harbor, ["find", "--own-computer", "--folder", "diary"], f"I don't see them there. {ITS_HOME_IS_CALLED}", turn="home")
    step = heard(shape, harbor, ["find", "--own-computer", "--folder", ""], ITS_HOME_IS_CALLED, turn="home")
    leads_to(shape, step, "Run find --own-computer --repository")
    step = heard(shape, harbor, ["find", "--own-computer", "--repository", ""], WHERE_WE_BEGAN, turn="last")
    leads_to(shape, step, "Run ask --own-computer --fresh,", "said the terms in this conversation already, run ask --own-computer --fresh --unclear")
    heard(f"{shape}, in a chat", harbor, "find", IN_THE_CLOUD, turn="home")
    heard(f"{shape}, by the address of one that is not their own", harbor, ["find", "--repository", "elsewhere/centered"],
          where="on_github", repository="elsewhere/centered")
    theirs = Path.home() / "Documents" / "Diary"
    shutil.copytree(set_up(shape, harbor, "--own-computer", "--called", "Turnip"), theirs)
    shutil.rmtree(harbor)
    harbor.mkdir()
    heard(f"{shape}, in a folder deeper down that they name", harbor, ["find", "--own-computer", "--folder", "diary"],
          BACK_THERE.replace("harbor", "Diary"), folder=str(theirs))
    os.rename(world.hub / "elsewhere", world.hub / "made_up")

    harbor = world.computer()
    heard(f"{shape}, signed in just now", harbor, "find --own-computer", *SIGN_IN_TO_LOOK)
    heard(f"{shape}, and they would rather not sign in", harbor, "find --own-computer --without-github", f"That's fine. {ANOTHER_FOLDER}")
    os.rename(world.hub / "made_up", world.hub / "elsewhere")
    (world.hub / "made_up").mkdir()
    (world.base / "their-part").write_text("yes", encoding="utf-8")
    heard(f"{shape}, signed in just now", harbor, "find --own-computer", NOT_THERE_EITHER, turn="folder")
    (world.hub / "made_up").rmdir()
    os.rename(world.hub / "elsewhere", world.hub / "made_up")


def looking_round(world: World, setup) -> None:
    """"Just let me try it", and being set up after that."""
    shape, harbor = "looking round", world.computer(signed_in=True)
    os.rename(world.hub / "made_up", world.hub / "elsewhere")
    step = heard(shape, harbor, "try", *LOOK_ROUND)
    if not step.get("samples_placed") or (harbor / C / "manifest.json").exists():
        fault(f"{shape}: no samples were placed, or an instance was set up")
    check_samples(harbor, setup)
    heard(shape, harbor, "ask --own-computer", WELCOME[1], WHILE_TRYING, step="terms")
    code, _, said = run(SCRIPT, harbor, "hand-over")
    if code != 2 or not said.endswith("Nothing was printed to say."):
        fault(f"{shape}: the hand-over is said before anybody is set up")
    mine = harbor / C / "records" / "personhood" / "people" / "alex-kim.md"
    mine.write_text("---\nname: Alex Kim\n---\n\n# Alex Kim\n", encoding="utf-8")
    place = set_up(shape, harbor, "--own-computer", "--called", "Sam")
    if place != harbor or not mine.is_file() or len([*(harbor / C / "records").rglob("*.*")]) != 2 or (harbor / C / "trying.md").exists():
        fault(f"{shape}: once they are set up, a sample is still there, or a record of their own is gone")
    heard(f"{shape}, with a record of their own there", harbor, "hand-over", MEET.replace("Turnip", "Sam"), NAMES,
          "The records you already had here are kept.", f"{ONLY_HERE} {A_HOME}", NOW)
    heard(f"{shape}, for somebody called Sam", harbor, "home --later", LATER, TALK.replace("Sam", "Alex").replace("Turnip", "Sam"))
    # In a folder that holds other things, and they want a new one: what was placed there goes, and nothing else does.
    round_ = Path.home() / "papers"
    round_.mkdir()
    (round_ / "notes.txt").write_text("Something of their own.\n", encoding="utf-8")
    run(SCRIPT, round_, "try")
    place = set_up(f"{shape} among other things", round_, "--own-computer", "--called", "Turnip", "--new-folder")
    if place != Path.home() / "Centered" or [path.name for path in round_.iterdir()] != ["notes.txt"]:
        fault(f"{shape} among other things: it did not go in a folder of its own, or something was left behind: {place}")
    heard(f"{shape} among other things", place, "hand-over", MEET, NAMES, f"{IN_A_NEW_ONE} {A_HOME}", NOW)
    os.rename(world.hub / "elsewhere", world.hub / "made_up")


def not_now(world: World) -> None:
    """A not now, and the same offer on another day; a name they gave by themself; a name that is taken; no gh."""
    shape = "signed in all along"
    harbor = set_up(shape, world.computer(signed_in=True), "--own-computer", "--no-name")
    heard(f"{shape}, with no name", harbor, "hand-over", NO_NAME, NAMES, f"{ONLY_HERE} {A_HOME}", NOW)
    heard(shape, harbor, "home --later --nightly", LATER, NIGHTLY, say_then=TALK.replace(", Turnip", ""))
    kept = harbor / C / "records" / "personhood" / "questions" / "a-home-on-github.md"
    words = kept.read_text(encoding="utf-8") if kept.is_file() else ""
    if not re.search(r'(?m)^state: paused\nasked: "\d{4}-\d\d-\d\d"$', words) or git(harbor, "status", "--porcelain"):
        fault(f"{shape}: a not now is not kept with its day: {words!r}")
    run(SCRIPT, harbor, "set", "checkup", "daily")
    heard(f"{shape}, on another day", harbor, "home", ONCE_MORE, part="offer")
    heard(f"{shape}, on another day", harbor, "ask --own-computer", BACK_HERE.replace(", Turnip", ""), A_HOME, NOW, where="here")
    heard(f"{shape}, a second not now", harbor, "home --later --nightly", LATER, say_then=None)
    heard(shape, harbor, "home --yes --fresh", f"Great! {MAKING_IT}", ITS_NAME, part="name")
    step = heard(shape, harbor, "home --name Centered", *TAKEN, part="taken")
    leads_to(shape, step, "Run home --own-computer --name")
    git(harbor, "commit", "-q", "--no-verify", "-am", "instance: a checkup")
    heard(f"{shape}, on another day", harbor, ["home", "--name", "Mum's Café", "--nightly"], ITS_HOME.replace("Centered", "Mum's Café"),
          *called("Mum's Café", ANYWHERE), part="done", say_then=None)
    log = git(harbor, "log", "--format=%s").splitlines()
    if not (world.hub / "made_up" / "Mums-Cafe.git").is_dir() or setting(harbor, "system_name") != "Mum's Café" \
            or "instance: call the system Mum's Café" not in log or "state: done" not in kept.read_text(encoding="utf-8"):
        fault(f"{shape}: the system and its home do not go by the one name they gave: {log}")

    shape, harbor = "names they gave by themself", world.computer(signed_in=True)
    harbor = set_up(shape, harbor, "--own-computer", "--called", "Turnip", "--system-name", "My Boat", "--assistant-name", "Sol!",
                    "--full-name", "Turnip Hale", "--telemetry", "on")
    told(harbor)
    heard(shape, harbor, ["hand-over", "--kept", "Maya's birthday", "--kept", "your mum's number"], MEET,
          "My name is Sol! and this system is called My Boat. You can change those names if you'd like to. I'll sign what I write "
          "down for you as Turnip Hale. A short summary may go back to the people who make 4C² Centered.",
          "I've got Maya's birthday and your mum's number.", *called("My Boat", f"{ONLY_HERE} {A_HOME}"), NOW)
    heard(f"{shape}, on another day", harbor, "ask --own-computer", BACK_HERE, *called("My Boat", A_HOME), NOW)
    for words in (["--kept", "my mum's birthday"], ["--kept", 'the "blue" one'], ["--kept", "Maya's birthday."], ["--called", "Rowan"],
                  ["--kept", "what I need from Sam"], ["soon"]):
        code, _, said = run(SCRIPT, harbor, "hand-over", *words)
        if code != 2 or not said.endswith("Nothing was printed to say."):
            fault(f"{shape}: hand-over took {words}")
    refused = harbor / C / "records" / "personhood" / "questions" / "a-look-every-night.md"  # so it is not spoken of again
    refused.parent.mkdir(parents=True, exist_ok=True)
    refused.write_text("---\nname: A look every night?\nstate: paused\n---\n", encoding="utf-8")
    git(harbor, "add", "-A", C)
    git(harbor, "commit", "-q", "--no-verify", "-m", "system-checkup: not every night")
    heard(shape, harbor, "home --yes --fresh --nightly", ITS_HOME.replace("Centered", "My Boat"), *called("My Boat", ANYWHERE), TALK, part="done",
          repository="made_up/My-Boat", say_then=None, say_if_refused=None)

    shape, harbor = "no gh on their computer", world.computer(gh=False)
    harbor = set_up(shape, harbor, "--own-computer", "--called", "Turnip")
    heard(shape, harbor, "home --yes", NO_PROGRAM, part="no_program")
    code, _, said = run(SCRIPT, harbor, "hand-over", "--kept", "Maya's birthday")
    if code != 2 or "nothing is kept yet" not in said:
        fault(f"{shape}: something is said to be kept before anything is")


def in_a_chat(world: World) -> None:
    """A chat on a machine of its own."""
    shape, harbor = "in a chat", world.computer(gh=False, chat=True)
    harbor = set_up(shape, harbor, "--called", "Turnip")
    heard(shape, harbor, "hand-over", MEET, NAMES, f"{IN_THIS_CHAT} {A_HOME_FROM_A_CHAT}", NOW)
    heard(f"{shape}, a not now", harbor, "home --later --nightly", LATER, TALK, say_then=None)  # no look reaches it there
    step = heard(shape, harbor, "home --yes", *YOURS_TO_MAKE, part="yours_to_make")
    leads_to(shape, step, "run home --at OWNER/NAME", "Run home --later")
    world.holding("boat", {"README.md": "# boat\n"})
    step = heard(shape, harbor, "home --at made_up/boat", "One look before anything goes there.",
                 "Does it say \"Private\" beside its name on GitHub?", code=4, missing="unseen")
    leads_to(shape, step, "Run home --yes --attested")
    if "main" not in git(world.hub / "made_up" / "boat.git", "log", "-1", "--format=%D%s") or run(SYNC, harbor / C, "push")[1] != {"look_again": True}:
        fault(f"{shape}: something may go to a repository that nobody has said is private")
    heard(shape, harbor, "home --yes --attested --nightly", ITS_HOME.replace("Centered", "Boat").replace("this computer", "this chat"),
          *called("Boat", ANYWHERE), NIGHTLY, part="done", say_then=None)
    if (harbor / "README.md").read_text(encoding="utf-8") != "# boat\n" or setting(harbor, "system_name") != "Boat" \
            or "theirs" not in git(harbor, "log", "--format=%s").splitlines():
        fault(f"{shape}: what was in it already did not come beside the instance, or the system is not called after it")

    shape, harbor = "in a chat whose app can make one", world.computer(gh=False, chat=True)
    harbor = set_up(shape, harbor, "--called", "Turnip")
    step = heard(shape, harbor, "home --yes --can-make", f"Great! {MAKING_IT}", ITS_NAME, part="name")
    leads_to(shape, step, "Run home --can-make --name \"Centered\"")
    step = heard(shape, harbor, "home --name Raft --can-make", part="make", say=None)
    if "called Raft, private" not in str(step.get("do")) or setting(harbor, "system_name") != "Raft":
        fault(f"{shape}: it is not said what to make: {step.get('do')}")
    heard(shape, harbor, "home --taken", *(line.replace("Centered", "Raft") for line in TAKEN), part="taken")

    # An app that lets nothing be sent says so first. That nobody is signed in, or an answer about one repository, is not that.
    shape, says = "an app that lets nothing be sent", world.base / "git-says"
    says.write_text("fatal: unable to access 'https://github.com/': CONNECT tunnel failed, response 403\n", encoding="utf-8")
    step = heard(shape, harbor, "home --yes", part="cannot_send")
    if not (step.get("fill") or {}).get("{setting}"):
        fault(f"{shape}: it is not said how to fill in where that setting is")
    for words in ("remote: Proxy Error: that repository is not one of this conversation's\nfatal: unable to access "
                  "'https://github.com/': The requested URL returned error: 403\n",
                  "fatal: could not read Username for 'https://github.com': terminal prompts disabled\n"):
        says.write_text(words, encoding="utf-8")
        heard(f"{shape}, where git says {words[:40]!r}", harbor, "home --yes", part="yours_to_make")
    says.unlink()


def places(world: World, setup) -> None:
    """Every kind of place they may begin in."""
    world.computer(signed_in=True)
    whole = ["--own-computer", "--fresh", "--accepted", "--called", "Turnip"]
    start = shlex.join(["--accepted", "--own-computer", "--fresh", "--new-folder", "--called", "Turnip"])

    shape, mine = "a private repository of their own with nothing in it", world.folder_of("my-harbor")
    for name in sorted(setup.APP_FOLDERS | setup.EDITOR_FOLDERS | {".vscode", ".idea"}):  # what an editor keeps is not theirs
        (mine / name).mkdir()
        (mine / name / "settings.json").write_text("{}\n", encoding="utf-8")
    git(mine, "config", "--local", "credential.https://github.com.helper", "!gh auth git-credential")
    set_up(shape, mine, "--own-computer", "--called", "Turnip")
    heard(shape, mine, "hand-over", MEET, AFTER_THEIR_REPOSITORY, A_HOME_ALREADY, *called("My Harbor", ANYWHERE), TALK)
    heard(shape, mine, "hand-over --nightly", MEET, AFTER_THEIR_REPOSITORY, A_HOME_ALREADY, *called("My Harbor", ANYWHERE), NIGHTLY, say_then=TALK)

    # A place that is not for this gives way to a new folder, without a question, and start goes nowhere else.
    synced = Path.home() / "Documents" / "harbor"
    synced.mkdir(parents=True)
    other, older, inside = Path.home() / "Documents", Path.home() / "a-project", Path.home() / "a-project" / "papers"
    inside.mkdir(parents=True)
    for folder in (other, inside):
        (folder / "notes.txt").write_text("Something of their own.\n", encoding="utf-8")
    git(older, "init", "-q", "-b", "main")
    git(older, "add", "-A")
    git(older, "-c", "user.name=turnip", "-c", "user.email=turnip@example.org", "commit", "-q", "-m", "theirs")
    copy = Path.home() / "a-copy"
    (copy / "skills").mkdir(parents=True)
    (copy / "skills" / "catalog.json").write_text("{}\n", encoding="utf-8")
    for shape, folder in (("an empty folder in Documents", synced), ("one that holds all sorts", other),
                          ("a repository with a history that is kept nowhere else", older), ("a part of one", inside),
                          ("a public repository", world.folder_of("open-to-all", "public")),
                          ("a copy of Centered", copy), ("a fork of it", world.folder_of("a-fork", "fork"))):
        heard(shape, folder, ["ask", *whole, "--attested"], step="ready", start=start)
        if run(SCRIPT, folder, "start", *whole, "--attested")[0] not in (4, 5) or (folder / C).exists():
            fault(f"{shape}: start set them up there all the same")

    # One of their own is asked about: once more in other words, and then not again.
    notes = world.folder_of("notes", files={"notes.txt": "Something of their own.\n"})
    for shape, folder, state, says, again, stays in (
            ("one that holds other things", notes, "beside", (
                "I can keep your records here in \"notes\", beside your other things, if only you can open it. Your own things stay "
                "just as they are, and I look after all of it for you. Or you can have a new place, just for this.", "Which would you like?"),
             "Shall we go with a new one?", "--here"),
            ("one that an organization owns", world.folder_of("team", "shared", "bakery"), "shared", (
                "\"team\" belongs to an organization, so other people in it may be able to open it, and to read what you tell me there. "
                "If only you can open it, and you'd like it here, say \"here\".", "Shall I make you a new place of your own?"),
             "Shall we go with a new place of your own?", "--here"),
            ("one that nobody can see is private", world.folder_of("unseen", "nothing"), "unseen", (
                "I can't see whether your repository \"unseen\" is private. If it isn't, your private information could be seen by "
                "anyone. If you'd rather have a new place for this, say \"a new one\".", "Is it private and secure, so that only you can open it?"),
             "Is it set to private, so that only you can open it?", "--attested")):
        step = heard(shape, folder, ["ask", *whole], *says, step="place", place=state)
        leads_to(shape, step, stays, "--new-folder", "--unclear")
        step = heard(shape, folder, ["ask", *whole, "--unclear"], place=state)
        if not str(step.get("say")).endswith(f"\n\n{again}") or "--new-folder" != step["replies"][-1].get("add"):
            fault(f"{shape}: the second wording is not the last, or does not end with a new place")
        if run(SCRIPT, folder, "start", *whole)[0] not in (2, 4) or (folder / C).exists():
            fault(f"{shape}: start went ahead before they said so")
        step = heard(shape, folder, ["ask", *whole, stays], step="ready")
        if "--new-folder" in step.get("start", "") or stays not in step.get("start", ""):
            fault(f"{shape}: what they said of it is not gone by: {step.get('start')}")
    # What was said of one repository goes along to no other.
    step = heard("one that holds other things", notes, ["ask", *whole, "--attested"], place="beside")
    if "--attested" in step.get("so_far", "") or not any(reply.get("add") == "--attested --here" for reply in step["replies"]):
        fault(f"what they said of one repository goes along to another: {step.get('so_far')}")
    git(notes, "config", "--local", "credential.https://github.com.helper", "!gh auth git-credential")
    set_up("one that holds other things", notes, "--own-computer", "--called", "Turnip", "--here")
    heard("one that holds other things", notes, "hand-over", MEET, NAMES, "Your own things stay just as they are. "
          + A_HOME_ALREADY.replace("my-harbor", "notes"), ANYWHERE, TALK)
    if (notes / "notes.txt").read_text(encoding="utf-8") != "Something of their own.\n" or "notes.txt" in git(notes, "ls-files"):
        fault("one that holds other things: what was there was changed, or taken in")

    # Somewhere else than GitHub that they chose, and nowhere at all by their own wish.
    shape, server = "a server of their own", beside(world.base, "a-server", "harbor")
    set_up(shape, server, "--own-computer", "--called", "Turnip", "--attested")
    away = ("One thing to know: 4C² Centered is made and tested with a private home on GitHub. Keeping your records somewhere else "
            "works, but it could stop working at any point. Just say so whenever you'd like a home there.")
    heard(shape, server, "hand-over", MEET, AFTER_THEIR_REPOSITORY.replace("My Harbor", "Harbor"),
          ONLY_HERE.replace("harbor", "a-server"), away, TALK)
    heard(shape, server, "home", part="elsewhere", say=None)
    # That place stays theirs until everything has gone to the new one.
    place = world.base / "harbor.git"
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(place)], check=True, capture_output=True)
    for name, what, words in (("unseen-too", "nothing", "unseen"), ("nope", "", "not_found"), ("for-all", "public", "public")):
        world.says(name, what) if what else None
        step = heard("a new home, where only the one before was vouched for", server, f"home --at made_up/{name}", code=4, missing=words)
        told(server, f"Alex{len(name)} Kim")
        if git(server, "remote", "-v").count(str(place)) != 2 or git(server, "remote") != "origin" \
                or run(SYNC, server / C, "push")[1].get("pushed") is not True or setting(server, "privacy") != "attested":
            fault(f"a server of their own, and a home that did not come about ({words}): their records go there no more")
        if words == "unseen":
            leads_to(shape, step, "Run home --own-computer --at made_up/unseen-too --attested")
    stuck = world.says("stuck") / "hooks" / "pre-receive"
    stuck.parent.mkdir(exist_ok=True)
    stuck.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
    stuck.chmod(0o755)
    heard(f"{shape}, and a home that takes nothing", server, "home --at made_up/stuck", code=4, missing="sent")
    if git(server, "remote", "-v").count(str(place)) != 2 or setting(server, "privacy") != "attested" \
            or setting(server, "system_name") != "Harbor" or run(SYNC, server / C, "push")[1].get("pushed") is not True:
        fault(f"{shape}, and a home that takes nothing: their records go there no more")
    stuck.unlink()
    heard(f"{shape}, and then a home", server, "home --at made_up/stuck", part="done")
    if git(server, "remote", "-v").count("made_up/stuck") != 2 or git(server, "remote") != "origin":
        fault(f"{shape}, and then a home: it does not lead there alone: {git(server, 'remote', '-v')}")
    git(server, "remote", "remove", "origin")
    heard("none of it on GitHub", server, "hand-over --no-github", MEET, NAMES.replace("Centered", "Stuck"),
          ONLY_HERE.replace("harbor", "a-server"), away, TALK)

    # The name of its home, and of a new folder, is what they call the system, spelled as GitHub takes it.
    for system, name in (("My Harbor", "My-Harbor"), ("Mum\u2019s Harbor", "Mums-Harbor"), ("Tom\u00e1s' caf\u00e9", "Tomas-cafe"),
                         ("\u0141\u00f3d\u017a", "Lodz"), ("\u00c6gir", "Aegir"), ("Stra\u00dfe", "Strasse"),
                         ("\u041c\u043e\u0439 \u0434\u043e\u043c", "Centered"), (" The 4 corners, and me! ", "The-4-corners-and-me"),
                         ("a" * 99 + " b", "a" * 99)):
        if setup.as_a_repository(system) != name:
            fault(f"a system called {system!r}: its home is called {setup.as_a_repository(system)!r}, not {name!r}")
    if [setup.as_people_know_it(*pair) for pair in (("My Harbor", "my-harbor"), ("\u041c\u043e\u0439 \u0434\u043e\u043c", "Centered"))] \
            != ["My Harbor", "Centered"]:
        fault("a home is not spoken of by the name they gave it, or by one that it does not have on GitHub")

    # The file of the person's own record has their name in the same letters, and is written over nobody else's.
    for name, kept in (("Tom\u00e1s Hale", "tomas-hale"), ("Bj\u00f8rn O'Hale", "bjorn-ohale")):
        theirs = world.base / kept / C
        theirs.mkdir(parents=True)
        (theirs / "settings.md").write_text(f"full_name: {name}\n", encoding="utf-8")
        if setup.own_record(theirs) != f"records/personhood/people/{kept}.md":
            fault(f"someone called {name}: their own record is not {kept}.md")
    for name in ("bjorn-ohale", "bjorn-ohale-me"):
        (theirs / "records" / "personhood" / "people" / f"{name}.md").write_text("---\nname: Alex Kim\n---\n", encoding="utf-8")
    if setup.own_record(theirs) != "records/personhood/people/bjorn-ohale-me-me.md":
        fault("someone whose name two other records have already: their own is written over one of them")


def in_the_way(world: World, setup) -> None:
    """What may go wrong on the way to a home on GitHub."""
    def at_once(shape: str, folder: Path, *wanted: str, part: str, words: tuple[str, ...] = ("home", "--yes")) -> dict:
        """The same as heard, in this very program, so that nobody waits here for GitHub to hear from them."""
        out, was = io.TextIOWrapper(io.BytesIO(), encoding="utf-8", write_through=True), (sys.argv, Path.cwd())
        sys.argv = [str(SCRIPT), *words]
        os.chdir(folder)
        try:
            with contextlib.redirect_stdout(out):
                setup.main()
        finally:
            sys.argv = was[0]
            os.chdir(was[1])
        step = json.loads(out.buffer.getvalue().decode("utf-8") or "{}")
        if step.get("part") != part or wanted and step.get("say") != message(*wanted):
            fault(f"{shape}: {step.get('part')} says {step.get('say')!r}, and not {message(*wanted)!r}")
        return step

    shape = "signing in"
    harbor = set_up(shape, world.computer(), "--own-computer", "--called", "Turnip")
    setup.PATIENCE = 1
    at_once(shape, harbor, *CODE, part="sign_in")
    step = at_once(f"{shape}, and not done yet", harbor, "Is there one more button on that page?", part="not_yet")
    leads_to(shape, step, "Run home --own-computer --yes --again", "Run home --own-computer --later")
    (world.base / "code").write_text("EFGH-5678", encoding="utf-8")
    (world.base / "their-part").write_text("over", encoding="utf-8")
    time.sleep(0.5)
    (world.base / "their-part").unlink()
    at_once(f"{shape}, and the code ran out", harbor, "Here's a new code. Open https://github.com/login/device and type it there:",
            "EFGH-5678", part="new_code")
    notes = setup.sign_in_notes()
    if (notes.stat().st_mode & 0o077) != 0:
        fault(f"{shape}: others on this machine can read what the program says")
    os.kill(int((notes / "pid").read_text(encoding="utf-8")), 9)
    step = at_once(f"{shape}, in an app that ends what a command leaves running", harbor,
                   "I can't get you signed in to GitHub just now, so it all stays in this folder.", TALK, part="cannot_sign_in")
    kept = (harbor / C / "records" / "personhood" / "questions" / "a-home-on-github.md").read_text(encoding="utf-8")
    if "state: paused" not in kept or "They said yes." not in kept:
        fault(f"{shape}: where it cannot go on, the offer is not kept for another day, or is kept as if they had said no: {kept}")
    at_once(shape, harbor, part="sign_in")
    (world.base / "their-part").write_text("broken", encoding="utf-8")
    time.sleep(0.5)
    at_once(f"{shape}, and the program cannot keep it", harbor, part="cannot_sign_in")
    (world.base / "their-part").unlink()
    if "gh auth login --hostname github.com" not in step.get("do", "") or "{code}" not in step.get("say_with_a_code", ""):
        fault(f"{shape}: an app that ends it is not told another way")
    os.environ["GIT_ASKPASS"] = os.environ["SSH_ASKPASS"] = "an-editor's-window"
    (Path.home() / ".signed-in").write_text("made_up\n", encoding="utf-8")
    world.says("Centered", "public")

    heard("a home of a name that is not there", harbor, "home --at made_up/Centred", "I can't see \"Centred\" from here yet. Would you "
          "open it in your browser and copy me the address from the top? It looks like github.com/your-name/my-notes.", code=4,
          missing="not_found")
    if git(harbor, "remote"):
        fault("a home of a name that is not there: what they have leads there all the same")
    shape = "a home that is not private"
    step = heard(shape, harbor, "home --at made_up/Centered", "\"Centered\" is open to everyone on GitHub, so nothing has gone there. "
                 "You can make it private in its settings. Tell me when it's done.", code=4, missing="public")
    heard(f"{shape}, and a not now", harbor, "home --later", LATER, part="later")
    if git(harbor, "remote") or run(SYNC, harbor / C, "push")[1] != {"remote": False}:
        fault(f"{shape}, and a not now: the instance leads there all the same")
    heard(shape, harbor, "home --at made_up/Centered", code=4, missing="public")
    world.says("Centered", "shared")
    step = heard("a home that others may open", harbor, "home --yes", "Other people may be able to open \"Centered\", so nothing has gone "
                 "there.", "Shall we make one that is only yours?", code=4, missing="shared")
    leads_to(shape, step, "--yes --fresh", "--yes --here")
    if git(world.hub / "made_up" / "Centered.git", "rev-parse", "--verify", "-q", "refs/heads/session/one"):
        fault(f"{shape}: something was sent there")
    world.says("Centered", "fork")
    heard("a home that is a fork of Centered", harbor, "home --yes --attested", code=4, missing="not_for_this", say=None)
    del os.environ["GIT_ASKPASS"], os.environ["SSH_ASKPASS"]
    if (world.base / "asked-who").exists():
        fault("git is asked in a way that may put up a window to sign in with")

    # A repository they have had for long: a page that both had is theirs, nothing of theirs is lost, and what was told so far
    # comes along. A rule of theirs that leaves records out of git is seen to.
    shape, told_of = "a repository they have had for long", {"README.md": "# My notes\n", "Journal/2026-11.md": "The boats came in.\n",
                                                            ".gitignore": "*.jsonl\n.centered/\n"}
    place = world.holding("long-had", told_of)
    log = harbor / C / "records" / "personhood" / "log" / "2026-12.jsonl"
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_text('{"at": "2026-12-03", "what": "lunch"}\n', encoding="utf-8")
    git(harbor, "add", "-A", C)
    git(harbor, "commit", "-q", "--no-verify", "-m", "log: lunch")
    heard(shape, harbor, "home --at made_up/long-had", ITS_HOME.replace("Centered", "long-had"), ANYWHERE, part="done")
    there = git(place, "ls-tree", "-r", "--name-only", "main").splitlines()
    if not {f"{C}/records/personhood/log/2026-12.jsonl", f"{C}/manifest.json", *told_of} <= {*there} \
            or any((harbor / path).read_text(encoding="utf-8") != text for path, text in told_of.items() if path != ".gitignore") \
            or setting(harbor, "system_name") != "Centered" \
            or not {"instance: set up", "theirs", "log: lunch"} <= {*git(place, "log", "main", "--format=%s").splitlines()}:
        fault(f"{shape}: something of theirs is not as it was, or what was told here did not go along: {there}")

    shape = "a repository that several people work in"
    harbor = set_up(shape, world.computer(signed_in=True), "--own-computer", "--called", "Turnip")
    world.holding("shared-plans", {"plan.md": "Ours.\n"}, by="Priya Raman")
    seed = world.base / "seed-shared-plans"
    git(seed, "-c", "user.name=Tomás Hale", "-c", "user.email=t@example.org", "commit", "-q", "--allow-empty", "-m", "ours")
    git(seed, "push", "-q", str(world.hub / "made_up" / "shared-plans.git"), "main")
    heard(shape, harbor, "home --at made_up/shared-plans", code=4, missing="shared")

    # Cut off on the way, it is gone on with. Where not everything went, nothing is said to be done.
    shape = "a step that was cut off"
    harbor = set_up(shape, world.computer(signed_in=True), "--own-computer", "--called", "Turnip")
    world.says("Raft")
    git(harbor, "remote", "add", "origin", "https://github.com/made_up/Raft.git")
    hook = world.hub / "made_up" / "Raft.git" / "hooks" / "pre-receive"
    hook.parent.mkdir(exist_ok=True)
    hook.write_text("#!/bin/sh\necho 'closed to changes' >&2\nexit 1\n", encoding="utf-8")
    hook.chmod(0o755)
    heard(f"{shape}, and cannot send", harbor, "home --yes", code=4, missing="sent", say=None)
    hook.unlink()
    (Path.home() / ".signed-in").unlink()
    git(harbor, "config", "--local", "--unset-all", "credential.https://github.com.helper")
    step = heard(f"{shape}, where nobody is signed in any more", harbor, "home --yes", *CODE, part="sign_in")
    leads_to(shape, step, "Run home --own-computer --at made_up/Raft")
    (Path.home() / ".signed-in").write_text("made_up\n", encoding="utf-8")
    heard(shape, harbor, "home --yes", part="done")

    # An empty private one that they made before is the one.
    shape = "an empty one of that name, made before"
    harbor = set_up(shape, world.computer(signed_in=True), "--own-computer", "--called", "Turnip")
    world.says("Kayak")
    heard(shape, harbor, "home --name Kayak", part="done", repository="made_up/Kayak")


def as_ever(world: World) -> None:
    """What is not setup's own way, and stays as it was."""
    # Put back from the conversation once the folder is gone, it keeps the day they agreed, and takes none still to come.
    folder = world.computer()
    for day in ("2999-01-01", "3 December", "20261203"):
        if run(SCRIPT, folder, "start", *WHOLE, "--agreed-on", day)[0] != 2 or any(folder.iterdir()):
            fault(f"start took {day} for the day they agreed, or wrote something")
    code, _, _ = run(SCRIPT, folder, "start", *WHOLE, "--agreed-on", "2026-12-03")
    made = json.loads((folder / C / "manifest.json").read_text(encoding="utf-8")) if code == 0 else {}
    if (made.get("accepted") or {}).get("on") != "2026-12-03":
        fault(f"an instance put back from the conversation does not keep the day they agreed: {code} {made.get('accepted')}")
    # The line on the summary stays empty until they are asked, and a word taken out of it by hand is a no.
    git(folder, "config", "user.useConfigOnly", "false")
    if setting(set_up("nobody was asked", world.computer(), "--own-computer", "--called", "Turnip"), "telemetry") != "":
        fault("somebody who was not asked about the summary has an answer to it on their settings page")
    here = Path.home() / "harbor"
    _, said, _ = run(SCRIPT, here, "settings")
    if setting(here, "telemetry") != "" or said.get("put_back"):
        fault(f"a check of the settings page fills in the line on the summary, which nobody was asked about: {said}")
    asks, began = TOP / "skills" / "nudges" / "scripts" / "nudges.py", datetime.date.today()
    for days, answer, wanted in ((20, "", []), (40, "", ["settings"]), (40, "off", [])):
        run(SCRIPT, here, "set", "telemetry", answer)
        _, step, _ = run(asks, here / C, "--today", (began + datetime.timedelta(days=days)).isoformat())
        if [offer.get("about") for offer in step.get("offer") or []] != wanted:
            fault(f"{days} days after setup, with {answer!r} on the line for the summary, nudges names {step.get('offer')}")
    # Their time zone is the one their own computer's clock is set to. With --usual system_name, as the made-up places of
    # other skills are built, the system has its usual name, also in a repository with another one.
    theirs = beside(world.base, "as-other-skills-do")
    subprocess.run([sys.executable, str(SCRIPT), "start", "--accepted", "--attested", "--own-computer", "--called", "Turnip",
                    "--usual", "system_name"], cwd=theirs, capture_output=True, env={**os.environ, "TZ": "Europe/London"})
    if (setting(theirs, "time_zone"), setting(theirs, "system_name")) != ("Europe/London", "Centered"):
        fault(f"on their own computer, set to London's time, with the usual name asked for, the settings page has "
              f"{setting(theirs, 'time_zone')!r} and {setting(theirs, 'system_name')!r}")
    # Without git nothing is written, and that is said in a line.
    empty = Path.home() / "without-git"
    empty.mkdir()
    done = subprocess.run([sys.executable, str(SCRIPT), "start", *WHOLE], cwd=empty, capture_output=True, text=True,
                          env={**os.environ, "PATH": str(empty)})
    if done.returncode != 6 or done.stdout or not done.stderr.startswith("git is missing") or any(empty.iterdir()) \
            or "\n" in done.stderr.strip():
        fault(f"without git, start does not stop before it writes anything, and say so in a line: {done.stderr[:200]}")
    # In a folder of another account's, git makes a repository and then will not work in it, nor in a new one here.
    os.environ["GIT_TEST_ASSUME_DIFFERENT_OWNER"] = "1"
    code, _, said = run(SCRIPT, empty, "start", *WHOLE)
    del os.environ["GIT_TEST_ASSUME_DIFFERENT_OWNER"]
    if code != 4 or (empty / C).exists() or "Nothing of theirs was written" not in said:
        fault(f"a folder git does not work in: start does not stop, or wrote there: {code} {said[:200]}")
    # A repository brought into the folder the instance is in is a place of its own.
    team = world.folder_of("team-plans", "shared", "bakery")
    shutil.move(str(team), str(here / "team-plans"))
    _, found, _ = run(SCRIPT, here / "team-plans", "look")
    if found.get("set_up") is not False:
        fault(f"a repository brought into the folder of an instance is taken for that instance: {str(found)[:200]}")
    if run(SCRIPT, here / C / "records", "look")[1].get("set_up") is not True:
        fault("from a folder deep inside the instance, the instance is not found")


# What was settled on for somebody with notes of their own, by the page that holds it.
AMONG_NOTES = {
    "skills/centered-setup/assets/interview.json": (
        "These stay only on this computer: {names}.", "This stays only on this computer: {names}.",
        "These stay only on this computer, for as long as they're called that: {names}.",
        "This stays only on this computer, for as long as it's called that: {names}.",
        "This is only in this chat, and goes when it does: {names}.",
        "The new page in it, {page}, is from me."),
    "skills/centered-setup/references/a-repository-of-their-own.md": (
        "What you change in the notes in that folder comes along whenever we talk. Your older folder \"My notes\" stays as "
        "it is.", "What you keep only on your other computer, like your journal, is still only there.",
        "Your journal is here as it was when it last went along. What you write in it stays on the computer you write it on."),
    "skills/centered-setup/assets/top-README.md": (
        "Once your records have their home, it is saved there with them, just as it is, except what you ask me to keep only "
        "here and a few things such as very large files.",),
    "skills/plain-text-records/references/keeping-in-step.md": (
        "Your letters can go to GitHub with the rest, and so can what you add later. Shall your \"Journal\" stay only on this "
        "computer?",
        "Your letters can go to GitHub with the rest, and so can what you add later. Only you can open them there. Is that "
        "all right, or should one stay here?",
        "21 of your notes are gone from this folder, or empty. I still have them. Shall I put them back?",
        "35 of your notes are back. If one is still missing, tell me, and I'll look further back.",
        "Your journal was only ever on this computer, so I have no copy of it.",
        "Then they go from your other computers too, and I can bring them back whenever you like.",
        "Your folder \"Journal\" stays only on this computer, for as long as it's called that.",
        "Your page \"Journal\" stays only on this computer, for as long as it's called that.",
        "From now on, what you write in your journal stays on the computer you write it on. What it says today is on GitHub "
        "already.", "Your journal isn't in this folder. It stays on the computer it's on.",
        "This is only in this chat, and goes when it does: \"film.mp4\".",
        "Your page from today is called \"01-05 (here)\" now, since one of that name came from your other computer.",
        "Your page \"Journal\" is called \"Journal (here)\" now, since a folder of that name came from your other computer."),
    "docs/leaving.md": (
        "If your own notes are in that folder, delete only `.centered` and `AGENTS.md` in it. The rest is yours, just as you "
        "have it",),
}


def among_their_notes(world: World, setup) -> None:
    """A folder of somebody's notes, in which git was begun once: from a yes to its home on GitHub, on a second computer,
    and when most of them are gone."""
    for name, settled in AMONG_NOTES.items():
        on_it = " ".join(re.sub(r"(?m)^ *>", "", (TOP / name).read_text(encoding="utf-8")).split())
        for words in settled:
            if words not in on_it:
                fault(f"{name}: it does not hold what was settled on for somebody with notes of their own: {words}")

    shape, notes, two, keeping = "a folder of their notes", world.computer(signed_in=True), world.base / "a-second-computer", setup.keeping()
    os.rename(world.hub / "made_up", world.hub / "before") if (world.hub / "made_up").is_dir() else None
    kept, whole = world.hub / "made_up" / "Centered.git", ["--own-computer", "--fresh", "--accepted", "--called", "Turnip"]

    def write(folder: Path, name: str, text: str) -> None:
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        (folder / name).write_text(text, encoding="utf-8")

    def holds_now(folder: Path, name: str) -> str:
        return (folder / name).read_text(encoding="utf-8") if (folder / name).is_file() else ""

    def sent(folder: Path, *words: str) -> dict:
        """What the script prints that keeps it in step, without what it prints every day."""
        said = run(SYNC, folder / C, "push", *words)[1]
        return {key: value for key, value in said.items() if key not in ("branch", "pushed", "pulled", "merged")}

    def there() -> dict[str, str]:
        """What of theirs is in the repository on GitHub, by its name."""
        listed = subprocess.run(["git", "ls-tree", "-r", "-z", "main"], cwd=kept, capture_output=True).stdout
        found = {name: git(kept, "cat-file", "blob", about.split(" ")[2]) for about, _, name in (
            entry.partition("\t") for entry in listed.decode("utf-8").split("\0") if entry)}
        return {name: held for name, held in found.items() if not name.startswith(f"{C}/")
                and name not in ("AGENTS.md", "README.md", ".gitignore", ".gitattributes")}

    diary, log, song, day = "Journal [mine]", "Health/Meds.md", "Songs/Home.md", "Days/One.md"
    beds = {f"Garden/Bed {at}.md": f"Bed {at}.\n\nNothing yet.\n" for at in range(20)}
    for name, text in {**beds, f"{diary}/2026.md": "Mine alone.\n", f"Old {diary}/1.md": "Mine alone.\n",
                       "House/Caf\u00e9.txt": "The good one.\r\n",
                       "House/Wifi password.md": "For nobody.\n", ".obsidian/app.json": "{}\n", log: "# Meds\n",
                       song: "The kettle sings\nhey, the long way home\n", "Ideas/One.md": "Ideas.\n",
                       day: "---\ndate: 2027-01-05\ntags:\n  - daily\n---\nGrey.\n"}.items():
        write(notes, name, text)
    git(notes, "init", "-q")
    git(notes, "add", "-A")  # begun once, and never finished
    with open(notes / "Film.mp4", "wb") as film:
        film.truncate(50_000_000)
    mine = holds(notes)
    step = heard(shape, notes, ["ask", *whole], *THEIR_NOTES, step="place", place="theirs")
    leads_to(shape, step, "--here", "--new-folder", "--unclear")
    step = heard(shape, notes, ["ask", *whole, "--unclear"], *THEIR_NOTES_AGAIN)
    if step["replies"][-1].get("add") != "--new-folder" or run(SCRIPT, notes, "start", *whole)[0] != 2 or (notes / C).exists():
        fault(f"{shape}: start goes ahead before they said so, or the second wording does not end with a new folder")
    heard(f"{shape}, which is not on their own computer", notes, ["ask", *whole[1:]], step="ready",
          start="--accepted --fresh --new-folder --called Turnip")
    set_up(shape, notes, *whole, "--here")
    if any(holds(notes).get(name) != held for name, held in mine.items()) or git(notes, "log", "--format=%h", "--", "Garden", diary):
        fault(f"{shape}: something of theirs is not as it was, or was saved before they had heard where it goes")
    heard(shape, notes, "hand-over", MEET, NAMES, f"{ONLY_HERE} {TWO_PAGES} {A_HOME}", NOW)
    # After their yes a diary is asked about by its name, and "ok" has it stay. With none there any more that is called so,
    # they are asked whether all of it may go, and "ok" has it go. Another diary, beside the first, stays with that one.
    # However they got to this step, that comes first.
    for words in ("--yes", "--name 'My Lantern'", "--at made_up/Centered --attested"):
        step = heard(shape, notes, f"home {words}", NOTES_GO, f"Shall your \"{diary}\" stay only on this computer?", part="notes", diary=[diary])
        leads_to(shape, step, f"Run home --own-computer {words} --told", "--stays", "home --own-computer --later")
    if sent(notes, "--stays", diary) != {"stays": [f"../{diary}/"], "remote": False}:
        fault(f"{shape}: what they say is to stay only here is not taken up")
    step = heard(shape, notes, "home --yes", *ALL_OF_IT, part="notes", diary=None)
    leads_to(shape, step, "Run home --own-computer --yes --told", "--stays", "home --own-computer --later")
    heard(shape, notes, "home --later", LATER, TALK, part="later")
    for turn in range(2):  # what they answered holds as long as they go on, and after a not now they are asked again
        heard(f"{shape}, after a not now", notes, "home --yes", *ALL_OF_IT, part="notes")
        heard(shape, notes, "home --yes --told", f"Great! {MAKING_IT}", ITS_NAME, part="name")
        heard(shape, notes, "home --yes", f"Great! {MAKING_IT}", ITS_NAME, part="name")
        run(SCRIPT, notes, "home", "--later") if not turn else None
    if kept.exists():
        fault(f"{shape}: something is on GitHub before they have said what it is called")
    stays = (f"These stay only on this computer, for as long as they're called that: \"Film.mp4\", \"Wifi password.md\", \"Old {diary}\" "
             f"and \"{diary}\".")
    heard(shape, notes, "home --name Centered", f"{ITS_HOME} {stays}", ANYWHERE, part="done")
    if {*there()} != {*beds, "House/Caf\u00e9.txt", log, song, "Ideas/One.md", day}:
        fault(f"{shape}: something of theirs is not in its home, or what was to stay here is: {sorted(there())}")
    if {**(said := sent(notes)), "other_branch": "main"} != {"other_branch": "main"}:  # git began there on a branch of its own
        fault(f"{shape}: what stays only here is named more than once, or there is more to say: {said}")

    # On a second computer every byte is the same. Both write in one note, some of it in the same words, one adds a value
    # at its top and the other a tag. And one throws a note away, and makes one page of a folder that the other writes in.
    (world.base / "the-app-signs-in").touch()
    git(world.base, "clone", "-q", str(kept), str(two))
    git(two, "remote", "set-url", "origin", "https://github.com/made_up/Centered.git")
    sent(two)
    if not {*holds(notes).items()} >= {(name, held) for name, held in holds(two).items() if not name.startswith(C)}:
        fault(f"{shape}: on a second computer one of them is not as it was")
    entries = {notes: {log: "\n## Tuesday\n- morning ones\n- a headache\n", song: "\nThe bus is late\nhey, the long way home\n"},
               two: {log: "\n## Wednesday\n- morning ones\n- slept\n", song: "\nThe rain is soft\nhey, the long way home\n"}}
    for folder, wrote in entries.items():
        for name, text in wrote.items():
            write(folder, name, holds_now(folder, name) + text)
    write(notes, "Garden/Bed 1.md", "Bed 1.\n\nPeas.\n")
    write(two, "Garden/Bed 1.md", "Bed 1.\n\nBeans.\n")
    write(notes, "Garden/Bed 2.md", "Bed 2.\n\nNothing yet.\nOr leeks.\n")
    (two / "Garden" / "Bed 2.md").unlink()
    shutil.rmtree(two / "Ideas")
    write(two, "Ideas", "One page now.\n")
    write(notes, "Ideas/One.md", "Ideas.\nAnd more.\n")
    write(notes, day, holds_now(notes, day).replace("  - daily\n", "  - daily\npain: 3\n"))
    write(two, day, holds_now(two, day).replace("  - daily\n", "  - daily\n  - migraine\n"))
    said = [sent(notes), sent(two), sent(notes)]
    for folder in (notes, two):
        if holds_now(folder, "Garden/Bed 1.md") != "Bed 1.\n\nPeas.\nBeans.\n" \
                or "leeks" not in holds_now(folder, "Garden/Bed 2.md") \
                or (holds_now(folder, "Ideas~"), holds_now(folder, "Ideas/One.md")) != ("One page now.\n", "Ideas.\nAnd more.\n") \
                or holds_now(folder, day) != "---\ndate: 2027-01-05\ntags:\n  - daily\n  - migraine\npain: 3\n---\nGrey.\n" \
                or any(text not in holds_now(folder, name) for wrote in entries.values() for name, text in wrote.items()):
            fault(f"{shape}: what was written in a note on one of two computers is not in it in {folder.name}")
    if any(each.keys() - {"other_branch", "kept_renamed"} for each in said) or said[1].get("kept_renamed") != ["../Ideas~"]:
        fault(f"{shape}: there is something to say of a note that two computers wrote in: {said}")

    # They sort on both: one puts the only page of a folder at the top, and the other puts one from the top in that folder.
    # One is moved on the first and written in on the second. Each goes by its path alone, whichever of the two sends first.
    for turn, (one, other) in enumerate(((notes, two), (two, notes))):
        box, dee, bread, oven = f"Inbox {turn}", f"Call Dee {turn}.md", f"Bread {turn}.md", f"Oven {turn}.md"
        for name in (f"{box}/{dee}", bread, oven):
            write(notes, name, f"{name}.\n")
        sent(notes), sent(two)
        os.rename(notes / box / dee, notes / dee)
        os.rename(two / bread, two / box / bread)
        os.rename(notes / oven, notes / "Garden" / oven)
        write(two, oven, f"{oven}.\nFrom the other one.\n")
        sent(one), sent(other), sent(one)
        sorted_out = {dee: f"{box}/{dee}.\n", f"{box}/{bread}": f"{bread}.\n", f"Garden/{oven}": f"{oven}.\n",
                      oven: f"{oven}.\nFrom the other one.\n", f"{box}/{dee}": "", bread: ""}
        if any(holds_now(folder, name) != text for folder in (notes, two) for name, text in sorted_out.items()):
            fault(f"{shape}, sorted on two computers, where {one.name} sends first: a page is lost, or not where it was put")

    # What they say at one computer counts at the other, before anything new there is saved, also of what is only there, and
    # whatever an editor has staged. So it does where the list of it was thrown away or emptied, here or on the website, even
    # before the other had heard of it, for something new that has all its words, and for the copy that an editor keeps beside
    # a page. What the other had sent for a note that stays here is in that note too. And one that is thrown away on the
    # website is in both folders still.
    bed = "Garden/Bed 3.md"
    write(notes, "Poem.md", "A poem.\n")
    sent(notes)
    write(two, bed, "Bed 3.\n\nNothing yet.\nFrom the other one.\n")
    sent(two)
    write(notes, bed, "Bed 3.\n\nNothing yet.\nOnly for me.\n")
    if sent(notes, "--stays", bed, "--stays", "Poem.md").get("sent_before") != [f"../{bed}", "../Poem.md"]:
        fault(f"{shape}: it is not said that some of what stays here from now on was sent before")
    if any(line not in holds_now(notes, bed) for line in ("From the other one.", "Only for me.")):
        fault(f"{shape}: a note that stays here does not hold what came for it, and would take its place later")
    if sent(notes, "--stays", "Letters.md").get("not_there") != ["Letters.md"]:
        fault(f"{shape}: it is not said that nothing here has the name of what is to stay")
    sent(notes)
    for name in (bed, "Poem.md", "Letters.md"):
        write(two, name, "Only for me.\n")
    git(two, "add", "-A")
    sent(two)
    git(world.base, "clone", "-q", str(kept), "the-website")

    def on_the_website(_: Path) -> None:
        sent(notes, "--stays", "Plans.md")  # which the other computer has not heard of yet
        write(two, "Plans.md", "Only for me.\n")
        for words in (["pull", "-q"], ["rm", "-q", "--", ".gitignore", bed], ["commit", "-q", "-m", "Tidied up"], ["push", "-q"]):
            git(world.base / "the-website", "-c", "user.name=Rowan", "-c", "user.email=rowan@example.org", *words)
        sent(two)

    for turn, lost in enumerate((Path.unlink, lambda page: page.write_bytes(b""), on_the_website)):
        lost(two / ".gitignore")
        write(two, f"{diary} {2027 + turn}/1.md", "Only for me.\n")
        write(two, f"More/{turn}/Bed 3.md~", "Only for me.\n")
        if turn == 1:  # they name one thing more just then
            sent(two, "--stays", "Poems.md")
        said = sent(two).get("only_here")
        if any("Only for me." in held for held in there().values()) or "/Letters.md" not in holds_now(two, ".gitignore") \
                or said != [f"../{diary} {2027 + turn}", f"../More/{turn}/Bed 3.md~"]:
            fault(f"{shape}: what was to stay only where it is written went along from the other computer: {said}")
    sent(notes)
    beds.pop(bed)
    if bed in there() or any("Only for me." not in holds_now(folder, bed) for folder in (notes, two)):
        fault(f"{shape}: a note that stays only where it is went from a folder when it was thrown away on the website")

    # Another run has git's lock just now, and has written what comes: this one takes none of it away. And where a run was
    # ended as git wrote what comes, half of a page is not taken for what they wrote: a later one takes it back.
    new = "New.\n" * 9
    write(two, "New.md", new)
    sent(two)
    git(notes, "fetch", "-q", "origin")
    as_ever, lock = keeping.git, notes / ".git" / "index.lock"

    def beside_another(copy: Path, *words: str, **more):
        if "--ff-only" in words:
            lock.touch()
            write(notes, "New.md", new)
        return as_ever(copy, *words, **more)

    def ended(copy: Path, *words: str, **more):
        if "--ff-only" in words:
            write(notes, "New.md", "New.\nNe")
            raise KeyboardInterrupt
        return as_ever(copy, *words, **more)

    for instead, left in ((beside_another, new), (ended, "New.\nNe")):
        keeping.git = instead
        try:
            keeping.move_up(notes / C, "origin/main")
        except (keeping.GitFailed, KeyboardInterrupt):
            pass
        keeping.git = as_ever
        if holds_now(notes, "New.md") != left:
            fault(f"{shape}: a run that finds another at work takes away what that one brought")
        if instead is beside_another:
            (notes / "New.md").unlink(missing_ok=True)
        lock.unlink(missing_ok=True)
    sent(notes)
    if "New.md" not in there() or there()["New.md"] != new.strip():
        fault(f"{shape}: half of a page that came is saved as theirs, just after the run was ended that brought it")
    for note in (notes / ".git").glob(keeping.WRITING):  # ten minutes later, and more
        os.utime(note, (0, 0))
    sent(notes), sent(two)
    if holds_now(notes, "New.md") != new or holds_now(two, "New.md") != new:
        fault(f"{shape}: where a run was ended as git wrote what came, half of a page is what is left of it")

    # More than a fifth of them are gone here: no other place loses one, until they have said so. The question stays open
    # while only some are back, and where others come in new. And what had stayed only here is named.
    here = len([*(notes / "Garden").iterdir()])
    for words, many in (("--put-back", 12), ("--let-go", 17)):
        for name in [*[*beds][2:2 + many], "House/Wifi password.md"]:
            (notes / name).unlink(missing_ok=True)
        write(notes, "Inbox.md", f"Before {words}.\n")
        said, held = sent(notes), there()
        if said.get("gone") != many or not {*beds} <= {*held} or held.get("Inbox.md") != f"Before {words}.":
            fault(f"{shape}, with many of them gone: nobody is asked, or other places lose them too: {said}")
        if words == "--put-back":
            for at in range(20):
                write(notes, f"Photos/{at}.txt", f"{at}.\n")
            git(notes, "checkout-index", "--", *[*beds][6:2 + many])
            again = sent(notes)
            if again.get("gone") != 4 or not {*beds} <= {*there()}:
                fault(f"{shape}, with some of them back: the rest goes from other places without an answer: {again}")
        write(notes, "Poem.md", "Only for me.\n")
        git(notes, "add", "-A")  # an editor does, with all that is gone, and with what was to stay
        said = sent(notes, words)
        if "Only for me." in there().get("Poem.md", ""):
            fault(f"{shape}, with many of them gone: {words} sends what was to stay, since an editor has staged it")
        if words == "--put-back" and (said.get("put_back"), said.get("not_put_back")) != (4, ["../House/Wifi password.md"]):
            fault(f"{shape}, with many of them gone: it is not said how many are back, or what was only here: {said}")
        if len({*beds} & {*there()}) != (len(beds) if words == "--put-back" else len(beds) - many) \
                or len([*(notes / "Garden").iterdir()]) != (here if words == "--put-back" else here - many):
            fault(f"{shape}, with many of them gone: {words} does not do what it is for")

    # A great many go in rounds, the smallest first. It is there once all of them are.
    keeping.AT_ONCE, waits = 1000, []
    for at, size in enumerate((700, 600, 500)):
        write(notes, f"Long {at}.md", "x" * size)
    for _ in range(3):
        wait = keeping.save_beside(notes / C, []).get("still_to_go", 0)
        git(notes, "push", "-q", "origin", "HEAD:main")
        waits.append((wait, setup.still_missing(notes / C, {**setup.look(notes / C, here_only=True), "kind": "private"})))
    if waits != [(2, "sent"), (1, "sent"), (0, None)]:
        fault(f"{shape}: they do not go in rounds, or it is said to be there before all of it is: {waits}")

    # Somebody who began with nothing beside, or was set up before this, is asked first: until then nothing is saved, but
    # for the page that says what is to stay, since that counts on their other computers too.
    listed = json.loads((notes / C / "manifest.json").read_text(encoding="utf-8"))
    listed.pop("saved_along")
    write(notes, f"{C}/manifest.json", json.dumps(listed, indent=2) + "\n")
    git(notes, "commit", "-q", "--no-verify", "-m", "not told yet", "--", C)
    write(notes, "Later.md", "Later.\n")
    write(notes, "Mein Tagebuch/1.md", "Only for me.\n")
    asks = sent(notes)
    said, before = sent(notes, *(word for name in asks.get("diary", []) for word in ("--stays", name))), {*there()}
    wrong, still, after = sent(notes, "--told", "--stays", "Latter.md"), {*there()}, sent(notes, "--told")
    if (asks.get("tell_first"), asks.get("diary")) != (["../Later.md", "../Mein Tagebuch"], ["../Mein Tagebuch"]) \
            or (said.get("stays"), said.get("tell_first")) != (["../Mein Tagebuch/"], ["../Later.md"]) \
            or wrong.get("not_there") != ["Latter.md"] or "tell_first" in after or "Later.md" in {*before, *still} \
            or "Later.md" not in there() or "Mein Tagebuch/1.md" in there():
        fault(f"{shape}: what is theirs is saved before they have said what should stay, or not after it, or a diary is not "
              f"named: {asks} {said} {wrong} {after}")
    if "/Mein Tagebuch" not in git(kept, "show", "main:.gitignore"):
        fault(f"{shape}: what they said is to stay does not get to their other computers before they were asked")

    # One note has a name that the second computer cannot hold, as Windows cannot hold this one. It is missing there, and
    # nobody threw it away, so no other place loses it, whatever git has staged. Git may have given up there before it
    # wrote the one beside it, so that one goes only once they say so. Where the name can be held, a note that is gone is gone.
    odd = "Odd/What now?.md"
    for name in (odd, "Odd/Plain.md"):
        write(notes, name, f"{name}.\n")
    sent(notes), sent(two)
    (two / odd).unlink()
    (two / "Odd" / "Plain.md").unlink()

    def as_on_windows(name, *more, **and_more):
        if "?" in str(name):
            raise OSError(22, "Invalid argument")
        return open(name, *more, **and_more)

    for turn, (let_go, wanted) in enumerate(((False, {"gone": 1}), (True, {}), (False, {}))):
        write(two, "Later.md", f"Later, {turn}.\n")
        keeping.open = as_on_windows if turn < 2 else open
        said = keeping.save_beside(two / C, [], let_go)
        git(two, "push", "-q", "origin", "HEAD:main")
        git(two, "rm", "-q", "--cached", "--ignore-unmatch", "--", odd)  # as an app that stages by itself may
        if (odd in there()) != (turn < 2) or there().get("Later.md") != f"Later, {turn}." or ("Odd/Plain.md" in there()) != (turn < 1) or said != wanted:
            fault(f"{shape}: a note that a computer cannot hold by its name counts as thrown away there, or the one beside it "
                  f"goes unasked: {said}")
    del keeping.open
    if keeping.NOT_ON_WINDOWS.search("Caf\u00e9 (here), 5 & 6.md") or not all(map(
            keeping.NOT_ON_WINDOWS.search, ("What now?.md", "Dee: plans.md", "Ends here.", "con.md", "AUX"))):
        fault("the names that Windows does not take are not told from others")

    # A README that GitHub began is no reason to touch theirs, and what is in a repository that holds other things stays apart.
    shape, notes = "their notes, and a repository that they made", world.computer(signed_in=True)
    write(notes, "README.md", "My own.\n")
    write(notes, "Garden/Peas.md", "Peas.\n")
    set_up(shape, notes, *whole, "--here")
    heard(shape, notes, "hand-over", MEET, NAMES, f"{ONLY_HERE} The new page in it, AGENTS, is from me. {A_HOME}", NOW)
    world.holding("Old-things", {"README.md": "Old.\n", "Garden/Peas.md": "Old peas.\n"})
    step = heard(shape, notes, "home --at made_up/Old-things --told", "\"Old-things\" holds other things already. So that nothing is "
                 "mixed up, what we have here gets a home of its own.", code=4, missing="apart")
    place = world.holding("Just-begun", {"README.md": "# Just-begun\n"})
    heard(shape, notes, "home --at made_up/Just-begun", *called("Just Begun", ITS_HOME.replace("Centered", "Just Begun"), ANYWHERE), TALK, part="done")
    if (holds_now(notes, "README.md"), git(place, "show", "main:README.md"), holds_now(notes, "Garden/Peas.md")) != (
            "My own.\n", "My own.", "Peas.\n") or any((notes / C).glob("set-aside/*")) or not git(place, "ls-tree", "main", "Garden/Peas.md"):
        fault(f"{shape}: theirs does not stand, or not all of it is there")

    # A service keeps the folder in step already: they hear so, and it begins in a new one.
    cloud = Path.home() / "Library/Mobile Documents/iCloud~md~obsidian/Documents/Notes"
    write(cloud, "Peas.md", "Peas.\n")
    new = set_up("a folder in iCloud", cloud, *whole)
    heard("a folder in iCloud", new, "hand-over", MEET, NAMES, f"iCloud looks after this folder already. {IN_A_NEW_ONE} {A_HOME}", NOW)
    if [*cloud.iterdir()] != [cloud / "Peas.md"] or run(SCRIPT, cloud, "start", *whole, "--here")[0] != 4:
        fault("a folder in iCloud: something was written there")


def older_words(folder: Path) -> None:
    """A set-up instance whose settings page calls it a copy, as earlier
    versions did, with a line of the person's own between two answers."""
    shape, page = "a settings page in older words", folder / C / "settings.md"
    if not page.is_file():
        return  # setup was refused, and that is named already
    run(SCRIPT, folder, "set", "update_news", "quiet")
    if run(SCRIPT, folder, "settings")[1].get("put_back") != []:
        fault("the settings page: a line on it that Centered wrote, update_news among them, is taken for no setting")
    todays = page.read_text(encoding="utf-8").split("\n")
    older = [line.replace("instance", "copy") for line in todays]
    older.insert(older.index("nudges: auto") + 1, "I like these as they are. Dee helped me choose.")
    page.write_text("\n".join(older), encoding="utf-8")
    git(folder, "commit", "-q", "--no-verify", "-am", "instance: the page as an earlier version wrote it")
    run(SCRIPT, folder, "settings")
    if page.read_text(encoding="utf-8").split("\n") != older:
        fault(f"{shape}: the check of the page changed more than an answer, unasked")
    _, said, _ = run(SCRIPT, folder, "settings", "--todays-words")
    if said.get("reworded") is not True or page.read_text(encoding="utf-8").split("\n") != todays:
        fault(f"{shape}: asked for today's words, the page is not today's with every answer as it was")
    if said.get("taken_off") != [line for line in older if line not in todays]:
        fault(f"{shape}: the lines that are gone, the person's own among them, are not listed: {said.get('taken_off')}")


def typed_by_hand(folder: Path) -> None:
    """The same instance, its settings page changed by hand, as people type:
    answers in a form of their own, one with words behind it, a yes that is
    none, a no over a yes, a note over a setting's line, and sentences that
    begin like an answer."""
    shape, page = "a settings page changed by hand", folder / C / "settings.md"
    if not page.is_file():
        return  # setup was refused, and that is named already
    git(folder, "commit", "-q", "--no-verify", "-am", "instance: the page in today's words")
    typed = wanted = page.read_text(encoding="utf-8")
    for was, wrote, now in (
            ("called: Rowan", "Called: Ro", "called: Ro"),
            ("telemetry: on", "Telemetry: not any more", "telemetry: off\nTelemetry: not any more"),
            ("contributing: off", "contributing: on second thoughts, no", "contributing: off\non second thoughts, no"),
            ("nudges: auto", "- Nudges : Light, until the exams are over",
             "nudges: light\nuntil the exams are over"),
            ("checkup:", "Checkup: Tuesday", "checkup:\nCheckup: Tuesday")):
        typed = typed.replace(f"\n{was}\n", f"\n{wrote}\n")
        wanted = wanted.replace(f"\n{was}\n", f"\n{now}\n")
    theirs = ["- Nudges: off", "Called: the vet, twice"]  # where the settings' own lines are there as well
    page.write_text("\n".join([typed, *theirs, ""]), encoding="utf-8")
    _, said, _ = run(SCRIPT, folder, "settings")
    if page.read_text(encoding="utf-8") != "\n".join([wanted, *theirs, ""]):
        fault(f"{shape}: an answer is not taken for what it is, a word is gone, a line of the person's own changed, "
              "or a yes to sending something was put back")
    mended, put_back = ([entry.get("wrote") for entry in said.get(key, [])] for key in ("mended", "put_back"))
    if (mended, put_back, said.get("in_doubt")) != (["Called: Ro", "- Nudges : Light, until the exams are over"],
                                                    ["on second thoughts, no"],
                                                    ["Telemetry: not any more", "Checkup: Tuesday", *theirs]):
        fault(f"{shape}: what was mended, put back and left in doubt is not said: {said}")
    # The part on what to call them is taken out, and a sentence that begins with its name stands in its place.
    alone = re.sub(r"(?s)\n## What should I call you\?.*?(?=\n## )", f"\n{theirs[1]}\n",
                   page.read_text(encoding="utf-8").replace(f"\n{theirs[1]}\n", "\n"))
    page.write_text(alone, encoding="utf-8")
    _, said, _ = run(SCRIPT, folder, "settings")
    if page.read_text(encoding="utf-8") != alone or theirs[1] not in said.get("in_doubt", []):
        fault(f"{shape}: a sentence of the person's own is taken for what to call them, or not named as in doubt")
    # Two answers in one, and a word that is none, saved on a website, where no check runs: the usual stands again,
    # and what they wrote stays, once. A time zone is left alone, since it may be that only this machine lacks it.
    typed = re.sub(r"(?m)^time_zone:.*$", "time_zone: Europe/Nowhere", alone).replace(
        "\nnudges: light\n", "\nnudges: light or usual\n").replace("\nnudges_without:\n", "\nnudges_without: walking\n")
    wanted = typed.replace("nudges: light or usual", "nudges: auto\nlight or usual").replace(
        "nudges_without: walking", "nudges_without:\nwalking")
    page.write_text(typed, encoding="utf-8")
    git(folder, "commit", "-q", "--no-verify", "-am", "instance: a change made on a website")
    for _ in range(2):
        run(SCRIPT, folder, "settings")
    if "light or usual" not in typed or "walking" not in typed or page.read_text(encoding="utf-8") != wanted:
        fault(f"{shape}: what was saved before and cannot be understood does not go back to the usual, with their "
              "words kept once")


def on_a_website(base: Path) -> None:
    """Their name changed on the website the instance is kept on, in a commit
    that no skill made: what the check of the page says of it, and what their
    own record has then."""
    made = {}
    for kind, words in (("named", WHOLE), ("nameless", ["--accepted", "--no-name", "--system-name", "Harbor"])):
        made[kind] = beside(base, f"website-{kind}")
        code, _, said = run(SCRIPT, made[kind], "start", "--attested", *words)
        if code != 0:
            fault(f"a page changed on a website: a made-up instance could not be set up ({code} {said[:160]})")
            return
    people = Path(C, "records", "personhood", "people")

    def saved(folder: Path, typed: dict[str, str]) -> None:
        """The page saved on the website, with these lines typed there."""
        text = (folder / C / "settings.md").read_text(encoding="utf-8")
        for name, value in typed.items():
            text = re.sub(rf"(?m)^{name}:.*$", f"{name}: {value}".rstrip(), text)
        (folder / C / "settings.md").write_text(text, encoding="utf-8")
        git(folder, "commit", "-q", "--no-verify", "-am", "Update settings.md")

    none, sam, whole = {"full_name": "", "called": ""}, {"full_name": "Sam Hale"}, "Rowan E. Hale"
    # What was saved there, one commit after the other, the name on their own record before, where it is not the
    # page's, and then what is said to have changed, and the name on their record.
    for at, (shape, kind, commits, by_hand, changed, name) in enumerate((
            ("both names taken off", "named", [none], None, none, ""),
            ("both names taken off, one after the other", "named", [{"full_name": ""}, {"called": ""}], None, none, ""),
            ("another name, and then none", "named", [sam, none], None, none, ""),
            ("the full name taken off", "named", [{"full_name": ""}], None, {"full_name": ""}, "Rowan"),
            ("another name", "named", [sam], None, sam, "Sam Hale"),
            ("a name taken off and put back", "named", [none, {"full_name": whole, "called": "Rowan"}], None, {}, whole),
            ("both taken off, and another name on the record", "named", [none], "R. H. Vale", none, "R. H. Vale"),
            ("no name touched", "nameless", [{"nudges": "light"}], "R. H. Vale", {}, "R. H. Vale"),
            ("a history too short to tell", "named", [none], None, {}, whole))):
        shape = f"a page changed on a website, {shape}"
        folder = base / f"website-{at}"
        shutil.copytree(made[kind], folder)
        mine = folder / people / "rowan-hale.md"
        if by_hand:
            mine.parent.mkdir(parents=True, exist_ok=True)
            mine.write_text(f"---\nname: {by_hand}\nto_me: [myself]\n---\n\n# {by_hand}\n", encoding="utf-8")
            git(folder, "add", "-A")
            git(folder, "commit", "-q", "--no-verify", "-m", "people: my name\n\nSkill: people 1.9.0")
        for typed in commits:
            saved(folder, typed)
        if "too short" in shape:
            whole_one, folder = folder, base / "website-short"
            git(base, "clone", "-q", "--depth", "1", whole_one.as_uri(), str(folder))
            mine = folder / people / "rowan-hale.md"
        was = mine.read_text(encoding="utf-8")
        _, said, _ = run(SCRIPT, folder, "settings")
        held = mine.read_text(encoding="utf-8")
        found = re.findall(r"(?m)^(?:name:|#) (.*)$", held)
        if said.get("changed") != changed or found != [name] * 2 * bool(name) or "to_me: [myself]" not in held \
                or said.get("record") != (None if held == was else (people / mine.name).relative_to(C).as_posix()):
            fault(f"{shape}: {said.get('changed')} is said to have changed, their own record, said to be "
                  f"{said.get('record')}, has the name {found}")
        if changed == none and whole in git(folder, "config", "--local", "--get", "user.name"):
            fault(f"{shape}: what is saved from here on is still signed with it")
        _, again, _ = run(SCRIPT, folder, "settings")
        if again.get("changed") != {} or "record" in again or mine.read_text(encoding="utf-8") != held:
            fault(f"{shape}: looked at a second time, there is something left to do: {again}")

    # The page looked at here in between: what is held against it is that page, and not the one a skill saved before it.
    for shape, typed, by_hand, then, changed, name in (
            ("another name looked at, and the first one back", sam, None, {"full_name": whole}, {"full_name": whole},
             whole),
            ("no name looked at, one put on the record after, and no name touched", none, whole, {"nudges": "light"},
             {}, whole)):
        folder = base / f"website-between-{len(changed)}"
        shutil.copytree(made["named"], folder)
        mine = folder / people / "rowan-hale.md"
        saved(folder, typed)
        run(SCRIPT, folder, "settings")
        if by_hand:
            mine.write_text(mine.read_text(encoding="utf-8").replace("---\n", f"---\nname: {by_hand}\n", 1),
                            encoding="utf-8")
        git(folder, "commit", "-q", "--no-verify", "-am", "people: their own record\n\nSkill: people 1.9.0")
        saved(folder, then)
        _, said, _ = run(SCRIPT, folder, "settings")
        found = re.findall(r"(?m)^name: (.*)$", mine.read_text(encoding="utf-8"))
        if said.get("changed") != changed or found != [name]:
            fault(f"a page changed on a website, {shape}: {said.get('changed')} is said to have changed, their own "
                  f"record has the name {found}")

    # The check before a commit is as good, where nobody looked before it, also in a second working folder of the
    # repository, where git tells it which repository it is in.
    for name in ("website-at-commit", "website-second-folder"):
        folder = base / name
        if "second" in name:
            git(made["named"], "worktree", "add", "-q", "-b", "session/two", str(folder))
        else:
            shutil.copytree(made["named"], folder)
        saved(folder, none)
        hook = base / f"{name}-hooks" / "pre-commit"
        hook.parent.mkdir()
        hook.write_text(f"#!/bin/sh\nexec {shlex.quote(sys.executable)} {shlex.quote(str(SCRIPT))} settings --at-commit "
                        f"--copy {C}\n", encoding="utf-8")
        hook.chmod(0o755)
        git(folder, "-c", f"core.hooksPath={hook.parent}", "commit", "-q", "--allow-empty", "-m", "A commit")
        if whole in (folder / people / "rowan-hale.md").read_text(encoding="utf-8"):
            fault(f"a page changed on a website, looked at only before a commit ({name}): the name is still on their record")


def check_samples(tried: Path, setup) -> None:
    """The samples are dated from the day a try began, and stay so when it is asked for again."""
    def records(root: Path) -> dict[str, str]:
        return {page.relative_to(root / "records").as_posix(): page.read_text(encoding="utf-8")
                for page in sorted((root / "records").rglob("*")) if page.is_file()}

    instance, source = tried / ".centered", TOP / setup.SAMPLES
    before = records(instance)
    run(SCRIPT, tried, "try", "--time-zone", "Asia/Tokyo")
    if records(instance) != before:
        fault("an instance being tried: asking to try it again changed the samples")
    kept = sum(len(page.read_text(encoding="utf-8").splitlines()) for page in source.rglob("*.jsonl"))
    for day in ("2026-11-30", "2027-03-01", "2028-02-29", "2031-01-01"):
        yesterday = (datetime.date.fromisoformat(day) - datetime.timedelta(days=1)).isoformat()
        placed = setup.samples_from(source, day, "Europe/London")
        lines = {(place, line) for place, text in placed.items() if place.endswith(".jsonl") for line in text.splitlines()}
        logged = [(place, json.loads(line)["at"]) for place, line in lines if "/log/" in place]
        if len(lines) != kept or any(at[:7] != Path(place).stem for place, at in logged):
            fault(f"the samples on {day}: a line of a log is lost, or not in the file of its month")
        if max(at for _, at in logged)[:10] != yesterday:
            fault(f"the samples on {day}: the newest day in their logs is not the day before")
        if f'when: "{day}"' not in "".join(placed.values()):
            fault(f"the samples on {day}: nothing is planned for that day")
        picnic = next(at for place, line in lines if "birthday picnic" in line for at in [json.loads(line)["at"]])
        if f'"-{picnic[4:]}"' not in placed["personhood/people/maya-okafor.md"]:
            fault(f"the samples on {day}: a date that comes round every year did not move with the rest")


def main() -> int:
    parser = argparse.ArgumentParser(description="Check setup, and walk it in made-up places.")
    parser.add_argument("--github", action="store_true", help="also print each fault as a GitHub annotation")
    args = parser.parse_args()
    # The made-up places are built with git as it ships: none of the settings of whoever runs this reach them.
    # And nothing outside this machine is asked: what goes to a web address goes to a door on it that is closed.
    closed = {name: "http://127.0.0.1:9" for name in ("https_proxy", "HTTPS_PROXY", "http_proxy", "HTTP_PROXY")}
    for name in [name for name in os.environ if name.startswith(("GH_", "GITHUB_"))]:
        del os.environ[name]
    os.environ.update(GIT_CONFIG_NOSYSTEM="1", GIT_TERMINAL_PROMPT="0", no_proxy="", NO_PROXY="", **closed)
    try:
        page = json.loads(PAGE.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        page = None
        fault(f"{PAGE.relative_to(TOP).as_posix()} does not read as JSON: {error}")
    setup = load(SCRIPT)
    if page is not None:
        check_page(page, setup)
        check_hand_over(page, setup)
        check_settled(page)
    if not faults:
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder).resolve()
            world = World(base)
            try:
                for walk in (from_start_to_end, found_again, looking_together, not_now, in_a_chat, as_ever):
                    walk(world)
                for walk in (looking_round, places, in_the_way, among_their_notes):
                    walk(world, setup)
                world.computer()
                used = beside(base, "used")
                if run(SCRIPT, used, "start", *WHOLE, "--attested")[0] == 0:
                    older_words(used)
                    typed_by_hand(used)
                on_a_website(base)
            except RuntimeError as error:
                fault(f"{error}: nothing after this was looked at")
    for text in faults:
        print(f"::error::{text}" if args.github else text)
    if not faults:
        print("Setup looks for somebody's records first. Otherwise it welcomes them, asks one thing, and sets them up where "
              "they are: it writes nothing until then, and sends nothing before they said yes to a home and that one is "
              "private. Every message is the one that was settled on, word for word.")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
