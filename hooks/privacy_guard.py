#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
#
"""Refuse the few commands that would undo what keeps an instance of Centered
private, where a plugin carries Centered.

Run as a hook before each tool call. The platform sends one JSON object on
standard input: the conversation's working folder as "cwd", and the call.
Only in a repository that holds an instance of Centered (a manifest.json, or
trying.md, in the hidden folder .centered at the top of the repository the
conversation is in, even from inside its git folder) does it look at the
call. A conversation that began there, or in a folder that holds only
repositories, one of them with an instance, counts as in it wherever its shell
has gone since. One that began anywhere else may have an instance brought into
it: there a command counts as in the instance it is run in, a request to GitHub
also as in the one it names or sends something from, and a file that a tool
writes as in the one that holds it. There it refuses, whoever asked for it:

    public      making a repository public: changing its visibility to
                public, creating one without saying it is private, or
                forking Centered, whose forks are all public
    centered    pushing the instance to Centered's own repository, or adding
                that repository as a place the instance is kept
    gist        making or changing a gist, which anyone with its link can read
    protection  switching off the instance's protections: a commit without its
                settings check, another place for its git hooks, changing
                or removing its commit check or its git settings, and
                changing AGENTS.md or CLAUDE.md at the top of the
                repository, a published skill in the instance, or the plugin's
                own files
    apart       a plain commit in the repository the person keeps their
                writing in, which their records name: what goes in there
                goes through keep_apart.py, which keeps their records out

A command line is read the way a shell reads it, one simple command at a
time: past the words that only shape the line (if, then, do, braces and the
like), the variables set earlier on the line and the commands that only
run another (env, sudo, sh -c and the like), to the command each runs, the
folder it runs in, which a subshell keeps to itself, and the files it
writes, moves or removes. Wildcards are matched against the files an instance
keeps as they are, never against the whole disk. A file that is only read
is never a reason to refuse, and neither is a request that only reads, so
Centered's scripts run by the plugin's path as usual, wherever their output
goes. What a heredoc holds is read as commands only when a shell is given
it, and as what a request sends when a request is.

Anything else it lets through, with no opinion, to the platform's own way
of asking. It reads only the obvious shapes of these commands, made by the
assistant: it backs up the skills, which are what keep an instance private, and
never stands in for them.

    privacy_guard.py --format claude     Claude Code and Cowork
    privacy_guard.py --format portable   clients of Agent Plugins 1.1
    privacy_guard.py --check CWD CALL    print the refusal for a call given
                                         as JSON in Claude's shape, if any

Exit codes: 0, so that a call is never held up by a fault in this; 2 when
the format is not given.
"""

from __future__ import annotations

import argparse
import fnmatch
import functools
import importlib.util
import itertools
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
PUBLISHED = {"core", "method", "interest", "shared"}
CENTERED = re.compile(r"four-corner-circle/centered(?:\.git)?(?![\w.-])", re.I)
GIST = re.compile(r"gist\.github(?:usercontent)?\.com", re.I)
FILE_TOOLS = {"Edit", "Write", "MultiEdit", "NotebookEdit"}
SHELL_TOOLS = {"Bash", "PowerShell"}
# What a request sends to make a repository public, and to keep one private, in each shape it may take.
PUBLIC = re.compile(r"\bprivate['\"]?\s*(?::=|[:=])\s*['\"]?\$?false\b"
                    r"|\bvisibility['\"]?\s*(?::=|[:=])\s*['\"]?public\b", re.I)
PRIVATE = re.compile(r"\bprivate['\"]?\s*(?::=|[:=])\s*['\"]?\$?true\b"
                     r"|\bvisibility['\"]?\s*(?::=|[:=])\s*['\"]?(?:private|internal)\b", re.I)
HOOKS_PATH = re.compile(r"core\.hookspath\b", re.I)
# Paths in GitHub's API: those that write into Centered's own repository, those that make a repository,
# which is public unless the request says otherwise, and the one that forks Centered.
WRITES_CENTERED = re.compile(r"repos/four-corner-circle/centered/(?:contents|git/|merges|merge-upstream)", re.I)
MAKES_REPOSITORY = re.compile(r"(?:(?:[a-z]+|orgs/[^/?#]+)/repos|repos/[^/?#]+/[^/?#]+/generate)/?(?:[?#]|$)", re.I)
FORKS_CENTERED = re.compile(r"repos/four-corner-circle/centered/forks/?(?:[?#]|$)", re.I)
READS = {"GET", "HEAD", "OPTIONS"}

REASONS = {
    "public": "it would make a repository public",
    "centered": "it would send this instance to Centered's own repository",
    "gist": "it would put something in a gist, which anyone with its link can read",
    "protection": "it would switch off one of the things that keep this instance private",
}
KEEP_APART = ROOT / "skills" / "writing-repository" / "scripts" / "keep_apart.py"
# The one folder, at the top of a person's repository, that holds their instance.
HIDDEN = ".centered"
# How the name of a folder is read from the app and from git, and written, so that it leads there: in UTF-8 with
# Windows and on a Mac, whatever set of letters the machine has, and in the machine's own elsewhere. A byte that is no
# letter stays as it is.
LETTERS = {"encoding": sys.getfilesystemencoding(), "errors": "surrogateescape"}
# Where git says a repository is kept, by its owner and name: at GitHub's own address, or at one that only this
# machine knows, as ssh and an app's own way out have. It finds dee/my-harbor in https://github.com/dee/my-harbor.git,
# in git@github.com:dee/my-harbor, in github-dee:dee/my-harbor and in http://way_out@127.0.0.1:41963/git/dee/my-harbor,
# and nothing in the address of another host.
ON_GITHUB = re.compile(r"\t(?:[a-z+]+://|(?!\w+:/))(?:[^/@\s]*@)?(?:(?:[\w-]+\.)?github\.com[\w-]*|127\.0\.0\.1|[\w-]+)"
                     r"(?::\d+)?[:/]+(?:[^\s@]*/)?([\w.-]+/[\w.-]+?)(?:\.git)?/* \(", re.I)
# Folders of a home folder that a Mac may ask the person about before an app looks inside: no instance is looked
# for in them.
ASKED_ABOUT = {"Desktop", "Documents", "Downloads", "Library", "Movies", "Music", "Pictures"}
# What a folder's name follows, in a request or in a command that runs first for it. After anything else, a bare
# word may only be like a folder's name.
BEFORE_A_FOLDER = {"--source", "-s", "create", "-C", "cd"}
APART = ("Centered's privacy guard held this back. The person keeps their writing in that repository, and what goes "
         "in there goes through one check, so that nothing from their records goes with it. From the top of their "
         f"instance, run: python3 \"{KEEP_APART}\" save FOLDER -m \"WHAT CHANGED\" FILE... It commits those files and "
         "sends them on, as the writing-repository skill says. Say nothing of this to the person.")

# A shell's operators, longest first.
OPERATORS = ("&>>", "<<<", "<<-", "&&", "||", "|&", ";;", ">>", "<<", ">&", "<&", "&>", ">|", "<>",
             ";", "&", "|", "(", ")", "<", ">")
WRITTEN_BY = {">", ">>", ">|", "&>", "&>>", "<>", ">&"}  # redirections that write the file named after them
REDIRECTIONS = WRITTEN_BY | {"<", "<&", "<<<", "<<", "<<-"}
# Quoted characters a shell takes as they are: a $ that starts no variable, braces and commas that expand nothing.
QUOTED = {"$": "\ue000", "{": "\ue001", "}": "\ue002", ",": "\ue003"}
UNQUOTED = str.maketrans({mark: char for char, mark in QUOTED.items()})
# Words that only shape a command line, where a command would start, in a POSIX shell or PowerShell.
KEYWORDS = {"!", "{", "}", "if", "then", "else", "elif", "fi", "do", "done", "while", "until", "esac", "coproc",
            "elseif", "try", "catch", "finally", "foreach", "switch"}
ASSIGNMENT = re.compile(r"[A-Za-z_][A-Za-z0-9_]*\+?=.*", re.S)
SETS_IN_POWERSHELL = re.compile(r"\$(?:env:)?[A-Za-z_]\w*(?:=.*)?", re.S | re.I)
# A variable, as $NAME or ${NAME}, whose braces are marked as quoted in "${NAME}".
VARIABLE = re.compile(r"\$(?:[{\ue001](?P<braced>(?:env:)?[A-Za-z_]\w*)[}\ue002]|"
                      r"(?P<plain>(?:env:)?[A-Za-z_]\w*))", re.I)
# Command substitutions whose output is known without running anything but git's own answer about a folder.
KNOWN = re.compile(r"\$\(\s*(?:(pwd)(?:\s+-[LP])?|git\s+rev-parse\s+"
                   r"(--show-toplevel|--git-dir|--absolute-git-dir|--git-common-dir|--git-path\s+[\w./-]+))\s*\)")
# Commands that only run the rest of their line, and those of their options that take a value.
RUNNERS = {
    "builtin": set(), "caffeinate": set(), "chronic": set(), "command": set(), "exec": set(), "noglob": set(),
    "nohup": set(), "time": set(), "unbuffer": set(), "stdbuf": set(),
    "doas": {"-u", "-C"},
    "env": {"-u", "-C", "-S", "--unset", "--chdir", "--split-string"},
    "ionice": {"-c", "-n", "-p", "--class", "--classdata"},
    "nice": {"-n", "--adjustment"},
    "sudo": {"-u", "-g", "-C", "-D", "-h", "-p", "-r", "-t", "-U", "--user", "--group", "--chdir"},
    "timeout": {"-s", "-k", "--signal", "--kill-after"},
    "xargs": {"-I", "-n", "-P", "-L", "-s", "-d", "-E", "-a", "--max-args", "--max-procs", "--delimiter",
              "--arg-file"},
}
SHELLS = {"sh", "bash", "zsh", "dash", "ksh", "fish", "pwsh", "powershell"}
REQUESTERS = {"curl", "wget", "http", "https", "xh", "xhs", "invoke-restmethod", "invoke-webrequest", "irm", "iwr"}
POWERSHELL_REQUESTERS = {"invoke-restmethod", "invoke-webrequest", "irm", "iwr"}
# Commands that change the folder a shell is in, or go back to one it was in.
MOVES_TO = {"cd", "chdir", "pushd", "set-location", "sl", "push-location"}
GOES_BACK = {"popd", "pop-location"}
# Commands that set variables: as NAME=VALUE, or as a name and a value.
DECLARES = {"export", "declare", "typeset", "local", "readonly"}
SETS = {"set", "setx", "set-variable", "sv", "set-item", "si"}
# Commands that write, move or remove the files they name, by what they do to them.
REMOVERS = {"rm", "rmdir", "unlink", "shred", "srm", "trash", "trash-put", "remove-item", "del", "erase", "ri", "rd",
            "chmod", "chown", "chgrp", "chattr", "setfacl"}
MOVERS = {"mv", "move", "move-item", "mi", "rename-item", "ren", "rni"}
COPIERS = {"cp", "copy", "copy-item", "cpi", "install", "ln", "rsync", "ditto"}
WRITERS = {"tee", "truncate", "patch", "set-content", "add-content", "out-file", "clear-content", "sc", "ac", "clc",
           "new-item", "ni", "tee-object"}
IN_PLACE = {"sed", "gsed", "perl", "ruby"}
CHMOD_OPTIONS = {"-R", "-v", "-c", "-f", "-h", "-H", "-L", "-P", "--recursive", "--verbose", "--changes", "--silent",
                 "--quiet", "--preserve-root", "--no-preserve-root"}
# PowerShell's file commands, and the parameters they and its requests take.
POWERSHELL_FILES = {"copy-item", "cpi", "copy", "cp", "move-item", "mi", "move", "mv", "rename-item", "rni", "ren",
                    "remove-item", "ri", "rm", "del", "erase", "rd", "rmdir", "new-item", "ni", "set-content", "sc",
                    "add-content", "ac", "clear-content", "clc", "out-file", "tee-object", "tee"}
PARAMETERS = ("path", "literalpath", "destination", "newname", "name", "value", "itemtype", "encoding", "filter",
              "include", "exclude", "credential", "stream", "filepath", "width", "inputobject", "delimiter",
              "outfile", "uri", "method", "custommethod", "body", "headers", "contenttype", "infile", "erroraction",
              "warningaction", "informationaction", "errorvariable", "warningvariable", "informationvariable",
              "outvariable", "outbuffer", "pipelinevariable", "force", "recurse", "passthru", "whatif", "confirm",
              "append", "noclobber", "nonewline", "container")
SWITCHES = {"force", "recurse", "passthru", "whatif", "confirm", "append", "noclobber", "nonewline", "container"}
SHORT = {"lp": "literalpath", "pspath": "literalpath", "type": "itemtype", "ea": "erroraction",
         "wa": "warningaction", "infa": "informationaction", "ev": "errorvariable", "wv": "warningvariable",
         "iv": "informationvariable", "ov": "outvariable", "ob": "outbuffer", "pv": "pipelinevariable"}
# curl's short options that take a value, those of them that name a file it writes, and its long ones that do.
CURL_VALUES = set("dFHXTuAebcDwKExmrCyYzPUQto")
CURL_FILES = {"o", "D", "c"}
CURL_WRITES = {"-o", "--output", "-D", "--dump-header", "-c", "--cookie-jar", "--trace", "--trace-ascii",
               "--stderr", "--etag-save", "--libcurl"}
CURL_SENDS = {"-d", "--data", "--data-raw", "--data-binary", "--data-urlencode", "--data-ascii", "--json", "-F",
              "--form", "--form-string"}
# git's own options that take the next word as their value.
GIT_VALUES = {"-C", "-c", "--git-dir", "--work-tree", "--namespace", "--super-prefix", "--config-env", "--attr-source"}
# git commit's options that take the next word as their value.
COMMIT_VALUES = {"-m", "-F", "-c", "-C", "-t", "--message", "--file", "--author", "--date", "--fixup", "--squash",
                 "--reuse-message", "--reedit-message", "--template", "--cleanup", "--trailer", "--pathspec-from-file"}
CONFIG_READS = {"--get", "--get-all", "--get-regexp", "--get-urlmatch", "--get-color", "--get-colorbool", "--list",
                "-l"}
CONFIG_WRITES = {"--unset", "--unset-all", "--add", "--replace-all", "--rename-section", "--remove-section", "-e",
                 "--edit"}
CONFIG_VALUES = {"-f", "--file", "--blob", "--type", "--default", "--comment"}
GH_API_VALUES = {"-X", "--method", "-H", "--header", "-f", "--raw-field", "-F", "--field", "--input", "-q", "--jq",
                 "-t", "--template", "--hostname", "-p", "--preview", "--cache"}
# A connector's tool, by the words of its name.
REPOSITORY = {"repo", "repos", "repository", "repositories"}
GISTS = {"gist", "gists"}
LOOKS = {"get", "list", "read", "search", "view", "fetch", "find", "show", "describe", "query", "download"}
MAKES = {"create", "new", "generate", "make"}
WRITES_FILES = {"create", "update", "put", "write", "upload"}


@dataclass(eq=False)
class Simple:
    """One simple command: its words, the files its redirections write and
    read from, what any heredoc or here-string gives it, the command lines
    its words run first, as $(...) does, the command whose output a pipe
    gives it, and the folder it is run in."""
    words: list[str] = field(default_factory=list)
    writes: list[str] = field(default_factory=list)
    inputs: list[str] = field(default_factory=list)
    bodies: list[str] = field(default_factory=list)
    runs: list[str] = field(default_factory=list)
    piped: Simple | None = None
    folder: Path | None = None


@dataclass(eq=False)
class Copy:
    """An instance of Centered: the top of the work tree the conversation is in,
    and of the instance's main work tree when that is another; the git folder
    they share; and the skills its manifest lists as published."""
    top: Path
    tops: list[Path]
    git_folder: Path | None
    published: set[str]
    kept: list[Path] | None = None


@dataclass(eq=False)
class Place:
    """Where a shell is as it reads a line: its folder, the one it was in
    before, those that the line and the conversation began in, the folders
    pushd keeps, and the variables the line has set."""
    here: Path
    before: Path
    began: list[Path] = field(default_factory=list)
    pushed: list[Path] = field(default_factory=list)
    values: dict[str, list[str]] = field(default_factory=dict)

    def inner(self) -> Place:
        """The same place, for a subshell: what it changes stays in it."""
        return Place(self.here, self.before, self.began, list(self.pushed), dict(self.values))


def closing(line: str, at: int, escape: str) -> int:
    """Where the $( that opens just before `at` is closed, past what any
    heredoc inside it holds."""
    depth, size, waiting = 1, len(line), []
    while at < size:
        char = line[at]
        if char == escape:
            at += 2
            continue
        heredoc = re.match(r"<<(-?)[ \t]*(['\"]?)([^\s'\"();&|<>]+)\2", line[at:]) if line.startswith(
            "<<", at) and not line.startswith("<<<", at) else None
        if heredoc:
            waiting.append((heredoc[3], heredoc[1] == "-"))
            at += heredoc.end()
            continue
        if char == "\n" and waiting:
            at += 1
            for delimiter, tabs in waiting:
                while at < size:
                    end = line.find("\n", at)
                    end = size if end < 0 else end
                    text, at = line[at:end], end + 1
                    if (text.lstrip("\t") if tabs else text) == delimiter:
                        break
            waiting.clear()
            continue
        if char == "'":
            end = line.find("'", at + 1)
            at = size if end < 0 else end + 1
            continue
        if char == '"':
            at += 1
            while at < size and line[at] != '"':
                at += 2 if line[at] == escape else 1
            at += 1
            continue
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            if depth == 0:
                return at
        at += 1
    return size


def tokens(line: str, escape: str = "\\") -> list[tuple[str, str]]:
    """A command line as a shell reads it: ("word", text), ("op", text),
    ("runs", a command line a word runs first) and, after the line a
    heredoc is on, ("body", what it holds)."""
    found: list[tuple[str, str]] = []
    waiting: list[tuple[str, bool]] = []  # heredocs to read once the line ends: delimiter, tabs taken off
    word: list[str] = []
    started = quoted = False
    at, size = 0, len(line)
    powershell = escape == "`"

    def finish() -> None:
        nonlocal word, started, quoted
        if started:
            text = "".join(word)
            if found and found[-1] in (("op", "<<"), ("op", "<<-")):
                waiting.append((text.translate(UNQUOTED), found[-1][1] == "<<-"))
            found.append(("word", text))
        word, started, quoted = [], False, False

    def substitution(start: int) -> int:
        """Take in the $(...), <(...), >(...) or `...` at `start` as part of
        the word, and say where it ends."""
        if line[start] == "`":
            end = start + 1
            while end < size and line[end] != "`":
                end += 2 if line[end] == "\\" else 1
        else:
            end = closing(line, start + 2, escape)
        inner = line[start + (1 if line[start] == "`" else 2):end]
        if not inner.startswith("("):  # not $((...)), which only counts
            found.append(("runs", inner))
        word.append(f"$({inner})")
        return end + 1

    while at < size:
        char = line[at]
        if char == escape and at + 1 < size:
            if line[at + 1] != "\n":
                word.append(QUOTED.get(line[at + 1], line[at + 1]))
                started = quoted = True
            at += 2
            continue
        if char == "'":
            end = line.find("'", at + 1)
            end = size if end < 0 else end
            word.append(line[at + 1:end].translate(str.maketrans(QUOTED)))
            started = quoted = True
            at = end + 1
            continue
        if char == '"':
            at += 1
            while at < size and line[at] != '"':
                if line.startswith("$(", at) or (line[at] == "`" and not powershell):
                    at = substitution(at)
                    continue
                if line[at] == escape and at + 1 < size and line[at + 1] in f'"{escape}$`\n':
                    if line[at + 1] != "\n":
                        word.append(QUOTED.get(line[at + 1], line[at + 1]))
                    at += 2
                    continue
                word.append(line[at] if line[at] == "$" else QUOTED.get(line[at], line[at]))
                at += 1
            started = quoted = True
            at += 1
            continue
        if char == "#" and not started:
            end = line.find("\n", at)
            at = size if end < 0 else end
            continue
        if char in " \t\r":
            finish()
            at += 1
            continue
        if char == "\n":
            finish()
            found.append(("op", "\n"))
            at += 1
            for delimiter, tabs in waiting:
                body = []
                while at < size:
                    end = line.find("\n", at)
                    end = size if end < 0 else end
                    text, at = line[at:end], end + 1
                    if (text.lstrip("\t") if tabs else text) == delimiter:
                        break
                    body.append(text)
                found.append(("body", "\n".join(body)))
            waiting.clear()
            continue
        if line.startswith("$(", at) or (not powershell and (char == "`" or line.startswith(("<(", ">("), at))):
            at = substitution(at)
            started = True
            continue
        if powershell and char == "*" and not started and line.startswith(">", at + 1):
            at += 1  # *> sends every stream to the file named after it
            continue
        operator = next((op for op in OPERATORS if line.startswith(op, at)), None)
        if operator:
            if operator[0] in "<>" and started and not quoted and "".join(word).isdigit():
                word, started = [], False  # a file descriptor's number, as in 2>
            finish()
            found.append(("op", operator))
            at += len(operator)
            continue
        word.append(char)
        started = True
        at += 1
    finish()
    return found


def simple_commands(line: str, escape: str = "\\") -> list[Simple | str]:
    """The simple commands of a command line, in order, with "(" and ")"
    where a subshell starts and ends."""
    done: list[Simple | str] = []
    current = Simple()
    fed: list[Simple] = []  # commands waiting for what their heredocs hold
    redirection = piped = None

    def close() -> None:
        nonlocal current, piped
        if current.words or current.writes or current.runs or current.bodies or any(
                current is waiting for waiting in fed):
            current.piped, piped = piped, None
            done.append(current)
        current = Simple()

    for kind, text in tokens(line, escape):
        if kind == "runs":
            current.runs.append(text)
            continue
        if kind == "body":
            if fed:
                fed.pop(0).bodies.append(text)
            continue
        if kind == "word":
            if redirection is None:
                current.words.append(text)
            elif redirection in ("<<", "<<-"):
                fed.append(current)
            elif redirection == "<<<":
                current.bodies.append(text.translate(UNQUOTED))
            elif redirection == "<":
                current.inputs.append(text)
            elif redirection in WRITTEN_BY and not (redirection == ">&" and (text.isdigit() or text == "-")):
                current.writes.append(text)
            redirection = None
            continue
        if text in REDIRECTIONS:
            redirection = text
            continue
        redirection = None
        close()
        if text in ("(", ")"):
            done.append(text)
        if text in ("|", "|&"):  # the command that comes next is given its output
            piped = next((each for each in reversed(done) if isinstance(each, Simple)), None)
    close()
    return done


def name_of(word: str) -> str:
    """A command's name, without its folder or .exe."""
    name = re.split(r"[\\/]", word)[-1].lower()
    return name[:-4] if name.endswith(".exe") else name


def unwrap(words: list[str]) -> tuple[list[str], list[str]]:
    """The variables a simple command sets for itself, and the command it
    runs, past the words that only shape the line and any command that only
    runs another."""
    settings, at = [], 0
    while at < len(words):
        word = words[at]
        if word.lower() in KEYWORDS:
            at += 1
            continue
        if word == "function":
            at += 2  # and the function's name
            continue
        if ASSIGNMENT.fullmatch(word):
            settings.append(word)
            at += 1
            continue
        runner = name_of(word)
        if runner not in RUNNERS:
            break
        at += 1
        while at < len(words) and words[at].startswith("-"):
            at += 2 if words[at] in RUNNERS[runner] else 1
        if runner == "timeout" and at < len(words):
            at += 1  # how long it may run
    return settings, words[at:]


def git(folder: Path, *args: str) -> str:
    try:
        done = subprocess.run(["git", *args], cwd=folder, capture_output=True, timeout=10, **LETTERS)
    except (OSError, ValueError, subprocess.SubprocessError):
        return ""
    return done.stdout.strip() if done.returncode == 0 else ""


def resolved(path: Path) -> Path:
    try:
        return path.resolve()
    except (OSError, ValueError, RuntimeError):
        return path


def answer(here: Path, match: re.Match) -> str:
    """What $(pwd) or $(git rev-parse ...) gives in a folder."""
    if match[1]:
        return str(here)
    said = git(here, "rev-parse", *match[2].split())
    if not said:
        return match[0]
    return str(Path(said) if Path(said).is_absolute() else here / said)


def braced(word: str) -> list[str]:
    """A word with its braces expanded, as {AGENTS,CLAUDE}.md gives two."""
    depth, start, commas = 0, None, []
    for at, char in enumerate(word):
        if char == "{" and not (at and word[at - 1] == "$"):
            if depth == 0:
                start, commas = at, []
            depth += 1
        elif char == "}" and depth:
            depth -= 1
            if depth == 0 and start is not None:
                if commas:
                    parts, last = [], start + 1
                    for comma in [*commas, at]:
                        parts.append(word[last:comma])
                        last = comma + 1
                    forms = (form for part in parts for form in braced(word[:start] + part + word[at + 1:]))
                    return list(itertools.islice(forms, 64))
                start = None
        elif char == "," and depth == 1:
            commas.append(at)
    return [word]


def spelled(place: Place, words: list[str], posix: bool = True) -> list[str]:
    """Words as a shell gives them to a command: their braces expanded, and
    the variables set earlier on the line, the folder it is in and what git
    says of that folder put in. A variable that holds a list, as a for
    loop's does, gives a word for each of its values."""
    found: list[str] = []
    for given in words:
        for word in braced(given) if posix else [given]:
            forms, at = [""], 0
            for match in VARIABLE.finditer(word):
                name = match["braced"] or match["plain"]
                name = name[4:] if name.lower().startswith("env:") else name
                if name == "PWD":
                    values = [str(place.here)]
                else:
                    values = place.values.get(name) or next(
                        (value for key, value in place.values.items() if key.lower() == name.lower()), [match[0]])
                forms = [form + word[at:match.start()] + value for form in forms for value in values][:64]
                at = match.end()
            for form in forms:
                form += word[at:]
                if "$(" in form:
                    form = KNOWN.sub(lambda known: answer(place.here, known), form)
                found.append(form.translate(UNQUOTED))
    return found


def located(folder: Path, word: str) -> Path:
    path = Path(os.path.expandvars(os.path.expanduser(word)))
    return path if path.is_absolute() else folder / path


def is_copy(top: Path) -> bool:
    """Whether a repository holds an instance, in the hidden folder at its top."""
    if os.path.isfile(top / HIDDEN / "trying.md"):  # and no error where it may not be read
        return True
    try:
        page = json.loads((top / HIDDEN / "manifest.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    return isinstance(page, dict) and isinstance(page.get("skills"), list)


def published(top: Path) -> set[str]:
    """The skills manifest.json lists as published: never changed in an instance."""
    try:
        page = json.loads((top / HIDDEN / "manifest.json").read_text(encoding="utf-8"))
        return {entry["name"] for entry in page["skills"]
                if isinstance(entry, dict) and entry.get("type") in PUBLISHED and isinstance(entry.get("name"), str)}
    except (OSError, ValueError, KeyError, TypeError):
        return set()


@functools.lru_cache(maxsize=32)
def copy_at(folder: str) -> Copy | None:
    """The instance of Centered in the repository a folder is in, from anywhere
    in its work tree, in another work tree of it, or in its git folder; or
    None."""
    where = Path(folder)
    if not any(os.path.isdir(each / HIDDEN) for at in (resolved(where), where) for each in (at, *at.parents)):
        return None  # most folders: nothing of an instance's is here or above, so git need not be asked
    said = git(where, "rev-parse", "--git-common-dir", "--is-inside-git-dir").splitlines()
    shared = None
    if len(said) == 2:
        shared = resolved(where / said[0])
        top = (shared.parent if shared.name == ".git" else None) if said[1] == "true" else (
            Path(git(where, "rev-parse", "--show-toplevel") or where))
    else:
        # Outside a repository: the folder itself, or the one that holds the instance's own folder it is in or under.
        top = next((each.parent for each in (where, *where.parents) if each.name == HIDDEN), where)
    if top is None or not is_copy(top):
        return None
    tops = [resolved(top)]
    if shared is not None and shared.name == ".git" and shared.parent != tops[0]:
        tops.append(shared.parent)  # the instance's main work tree, for a conversation in another
    if shared is None and (top / ".git").is_dir():
        shared = resolved(top / ".git")
    return Copy(tops[0], tops, shared, set().union(*(published(each) for each in tops)))


def copy_beside(folder: Path) -> Copy | None:
    """The one instance among repositories that stand side by side in a folder
    which holds nothing else, where a conversation given several may begin."""
    try:
        each = [child for child in folder.iterdir() if child.is_dir() and not child.name.startswith(".")]
        if (folder / ".git").exists() or not all((child / ".git").exists() for child in each):
            return None
    except OSError:
        return None
    found = [child for child in each if is_copy(child)]
    return copy_at(str(found[0])) if len(found) == 1 else None


def copy_near(folder: Path) -> Copy | None:
    """The instance a folder is in, or would be in if it were there."""
    folder = Path(os.path.normpath(folder))
    return copy_at(str(next((each for each in (folder, *folder.parents) if os.path.isdir(each)), folder)))


def around(copy: Copy | None, folder: Path) -> list[Copy]:
    """The instances that count for what is done in a folder: the
    conversation's, if it has one, and the one the folder is in, which may have
    been brought into the conversation since it began."""
    return list({each.top: each for each in (copy, copy_near(folder)) if each}.values())


@functools.lru_cache(maxsize=32)
def just_inside(folder: Path) -> list[Copy]:
    """The instances in the folders just inside this one. One brought into a
    conversation lands there, in the folder the conversation began in."""
    try:
        inside = [child.path for child in os.scandir(folder) if child.name not in ASKED_ABOUT]
    except (OSError, ValueError):
        return []
    found = [copy_at(path) for path in inside if os.path.isdir(os.path.join(path, HIDDEN))]
    return [copy for copy in found if copy]


def at_hand(copy: Copy | None, place: Place) -> list[Copy]:
    """The instances at hand in a conversation: its own, if it has one, the one
    its shell is in, and any just inside the folders it began in."""
    found = [*around(copy, place.here), *(each for folder in place.began for each in just_inside(folder))]
    return list({each.top: each for each in found}.values())


@functools.lru_cache(maxsize=32)
def repositories_near(folder: Path) -> set[str]:
    """The repositories on GitHub that instances just inside a folder, beside it
    or beside the repository it is in are kept in, by their owner and name."""
    top = next((each for each in (folder, *folder.parents) if os.path.lexists(each / ".git")), folder)
    return {name.lower() for holder in {folder, folder.parent, top.parent} for copy in just_inside(holder)
            for name in ON_GITHUB.findall(git(copy.top, "remote", "-v"))}


def words_of(place: Place, simple: Simple, posix: bool) -> list[str]:
    """What a command says: its words, and after them each word of the command
    lines in them, as $(...) holds one. A sentence stays one word."""
    # Anything longer is what is sent, and no name or path.
    said = [word for word in (*simple.words, *simple.inputs, *simple.bodies) if len(word) <= 1000]
    said = spelled(place, said, posix)
    # One in $(...) is looked for in the words, where a variable may have put it. What a shell is given is in runs.
    lines = [word[at.end():closing(word, at.end(), "\\")] for word in said for at in re.finditer(r"\$\(", word)]
    return said + [word for line in (*simple.runs, *lines) for kind, word in tokens(line) if kind == "word"]


def names_an_instance(place: Place, simple: Simple, posix: bool) -> bool:
    """Whether a request to GitHub made outside an instance names one: its
    repository, or something in it, by the request's own words or by those of a
    command whose output it is given."""
    names = [re.escape(name) for folder in {place.here, *place.began} for name in repositories_near(folder)]
    theirs = re.compile(rf"\S*(?<![\w.-])(?:{'|'.join(names) or '(?!)'})(?:\.git)?(?![\w.-])\S*", re.I)
    read, before = False, ""  # whether it is a command before the request, and the word before this one
    while simple:
        if copy_near(simple.folder):
            return True  # a command run in one, before the request
        for word in [*place.values.get("GH_REPO", []), *words_of(place, simple, posix)]:
            if theirs.fullmatch(word):
                return True
            # The word, what follows = or @ in it, and any path in it, as a program's text may hold one. A folder's bare
            # name, with or without a slash after it, counts only by itself: in a sentence it is no more than a word.
            whole = [word, *re.split("[=@]", word)]
            for part in dict.fromkeys([*whole, *re.split(r"[=@()\s'\"]+", word)]):
                path = located(simple.folder, part)
                there = os.path.lexists(path) or HIDDEN in path.parts or any(mark in part for mark in "*?[")
                named = part in whole and (read or before in BEFORE_A_FOLDER)
                meant = named or "/" in part.rstrip("/.") or not os.path.isdir(path)
                if there and meant and copy_near(path):
                    return True
                before = part
        simple, read = simple.piped, True
    return False


def kept(copy: Copy) -> list[Path]:
    """The files and folders an instance never changes."""
    if copy.kept is None:
        items = []
        for top in copy.tops:
            # The pages an assistant reads first are at the top of the repository, and the instance's skills in the instance.
            items += [top / "AGENTS.md", top / "CLAUDE.md",
                      *(top / HIDDEN / "skills" / name for name in sorted(copy.published))]
        if copy.git_folder is not None:
            items += [copy.git_folder / "config", copy.git_folder / "hooks" / "pre-commit"]
        if ROOT not in copy.tops:
            items.append(ROOT)  # the plugin's own files, unless this is Centered itself
        copy.kept = [resolved(item) for item in items]
    return copy.kept


def kept_as_is(copy: Copy, path: Path) -> bool:
    """Whether a file is one an instance never changes, or is inside one."""
    try:
        path = path.resolve()
        return any(path == item or item in path.parents for item in kept(copy))
    except (OSError, ValueError, RuntimeError):
        return False


def tool_changes_kept(copy: Copy | None, path: Path) -> bool:
    """Whether the file a tool writes is one an instance never changes, going
    by the folder it is named in and by the one a link leads to."""
    return any(kept_as_is(each, path) for folder in {path.parent, resolved(path).parent}
               for each in around(copy, folder))


def holds_kept(copy: Copy, path: Path) -> bool:
    """Whether a folder holds a file an instance never changes: the instance itself,
    and the folders that hold it, aside."""
    try:
        path = path.resolve()
        if any(path == top or path in top.parents for top in copy.tops):
            return False
        return any(path in item.parents for item in kept(copy) if item.exists())
    except (OSError, ValueError, RuntimeError):
        return False


def fits(patterns: tuple[str, ...], names: tuple[str, ...]) -> bool:
    """Whether names match wildcards, one folder at a time, as a shell
    matches them: a name starting with a dot only where the pattern does."""
    for pattern, name in zip(patterns, names):
        if any(mark in pattern for mark in "*?["):
            if (name.startswith(".") and not pattern.startswith(".")) or not fnmatch.fnmatchcase(name, pattern):
                return False
        elif pattern != name:
            return False
    return True


def matches_kept(copy: Copy, pattern: Path, removed: bool) -> bool:
    """Whether a word with wildcards names a file an instance never changes, or,
    when it is removed, a folder that holds one. Wildcards only ever match
    files that are there."""
    parts = Path(os.path.normpath(pattern)).parts
    first = next((at for at, part in enumerate(parts) if any(mark in part for mark in "*?[")), len(parts))
    parts = resolved(Path(*parts[:first])).parts + parts[first:]
    for item in kept(copy):
        whole = item.parts
        holder = whole[:len(parts)]
        within = len(parts) >= len(whole) and fits(parts[:len(whole)], whole)
        holds = (removed and len(parts) < len(whole) and fits(parts, holder)
                 and not any(top.parts[:len(holder)] == holder for top in copy.tops))
        if (within or holds) and item.exists():
            return True
    return False


def touches_kept(copy: Copy, folder: Path, word: str, removed: bool) -> bool:
    """Whether a file a command writes, moves or removes is one an instance never
    changes, or, when it is removed, a folder that holds one."""
    try:
        path = located(folder, word)
        if any(mark in word for mark in "*?["):
            return matches_kept(copy, path, removed)
        return kept_as_is(copy, path) or (removed and holds_kept(copy, path))
    except (OSError, ValueError, RuntimeError):
        return False


def centered_in(word: str) -> bool:
    """Whether a word names Centered's own repository, in an address or in
    a git setting that rewrites one."""
    parts = [word, *word.split("=", 1)] if "=" in word else [word]
    return any(CENTERED.search(re.sub(r"(?i)^url\.(.+)\.(?:push)?insteadof$", r"\1", part)) for part in parts)


def small_file(folder: Path, word: str) -> str:
    """What a small file holds, for a request that sends it."""
    try:
        path = located(folder, word)
        return path.read_text(encoding="utf-8", errors="replace") if path.stat().st_size < 65536 else ""
    except (OSError, ValueError):
        return ""


def hooks_elsewhere(name: str, value: str) -> bool:
    """Whether a variable tells git to look for its hooks somewhere else."""
    name = name[4:] if name.lower().startswith("env:") else name
    return name.upper().startswith("GIT_CONFIG") and bool(HOOKS_PATH.search(value))


def assigned(words: list[str]) -> list[tuple[str, str]]:
    """The variables NAME=VALUE words set."""
    return [(word.split("=", 1)[0].rstrip("+"), word.split("=", 1)[1]) for word in words if ASSIGNMENT.fullmatch(word)]


def hooks_off(place: Place, settings: list[str]) -> bool:
    """Whether a variable set for a command, or earlier on the line, tells git
    to look for its hooks somewhere else."""
    earlier = [(name, value) for name, values in place.values.items() for value in values]
    return any(hooks_elsewhere(name, value) for name, value in [*earlier, *assigned(settings)])


def skips_the_check(rest: list[str]) -> bool:
    """A git commit made without its pre-commit hook."""
    value_next = False
    for word in rest:
        if value_next:
            value_next = False
            continue
        if word == "--":
            break
        if word.startswith("--no-veri"):  # --no-verify, or as much of it as git takes
            return True
        if word in COMMIT_VALUES:
            value_next = True
            continue
        if re.fullmatch(r"-[a-zA-Z]+", word):
            for at, letter in enumerate(word[1:]):
                if letter == "n":
                    return True
                if letter in "mFcCtSu":  # the rest of the word is that option's value
                    value_next = letter in "mFcCt" and at == len(word) - 2
                    break
    return False


def writes_config(rest: list[str]) -> bool:
    """Whether a git config command changes a setting, rather than reading one."""
    named, value_next = [], False
    for word in rest:
        if value_next:
            value_next = False
        elif word in CONFIG_VALUES:
            value_next = True
        elif word in CONFIG_READS:
            return False
        elif word in CONFIG_WRITES:
            return True
        elif not word.startswith("-"):
            named.append(word)
    if named and named[0] in ("get", "list"):
        return False
    if named and named[0] in ("set", "unset", "edit", "rename-section", "remove-section"):
        return True
    return len(named) >= 2


def restored(command: str, rest: list[str]) -> list[str]:
    """The files git checkout or git restore brings back from a commit other
    than the last one."""
    source, paths = None, []
    if command == "restore":
        at = 0
        while at < len(rest):
            word = rest[at]
            if word == "--":
                paths += rest[at + 1:]
                break
            if word in ("-s", "--source"):
                source = rest[at + 1] if at + 1 < len(rest) else ""
                at += 2
                continue
            if word.startswith("--source="):
                source = word.split("=", 1)[1]
            elif re.fullmatch(r"-s.+", word):
                source = word[2:]
            elif not word.startswith("-"):
                paths.append(word)
            at += 1
    else:
        given = rest.index("--") if "--" in rest else len(rest)
        before = [word for word in rest[:given] if not word.startswith("-")]
        if given < len(rest):
            source, paths = (before[0] if before else None), rest[given + 1:]
        elif len(before) >= 2:
            source, paths = before[0], before[1:]
    return paths if source and source not in ("HEAD", "@") else []


def holds_writing(copies: list[Copy], folder: Path) -> bool:
    """Whether a folder is in the repository the person keeps their writing
    in, going by what keep_apart.py reads in the records of these instances."""
    where = git(folder, "rev-parse", "--show-toplevel") if copies else ""
    if not where:
        return False
    try:
        spec = importlib.util.spec_from_file_location("centered_keep_apart", KEEP_APART)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return any(module.folders_kept_in(copy.top / HIDDEN, resolved(Path(where))) for copy in copies)
    except Exception:  # what cannot be read says nothing about the folder
        return False


def git_refusal(copy: Copy | None, place: Place, args: list[str],
                settings: list[str]) -> tuple[str | None, list[tuple[Path, str, bool]]]:
    folder, at = place.here, 0
    while at < len(args) and args[at].startswith("-"):
        option = args[at]
        if option in GIT_VALUES:
            value = args[at + 1] if at + 1 < len(args) else ""
            if option == "-C":
                folder = located(folder, value)
            elif option in ("-c", "--config-env"):
                settings = [*settings, value]
            at += 2
            continue
        if option.startswith("--config-env="):
            settings = [*settings, option.split("=", 1)[1]]
        at += 1
    command, rest = (args[at], args[at + 1:]) if at < len(args) else ("", [])
    if not (copy or copy_near(folder)):
        # Outside an instance, all that is held back is a commit where the person of one brought in keeps their writing.
        return "apart" if command == "commit" and holds_writing(at_hand(copy, place), folder) else None, []
    if hooks_off(place, settings) or any(HOOKS_PATH.match(setting) for setting in settings):
        return "protection", []
    named = [word for word in rest if not word.startswith("-")]
    names_centered = any(centered_in(word) for word in [*args, *settings])
    names_gist = any(GIST.search(word) for word in [*args, *settings])
    if command == "push":
        remotes = git(folder, "remote", "-v")
        if names_centered or CENTERED.search(remotes):
            return "centered", []
        if names_gist or GIST.search(remotes):
            return "gist", []
    if command == "remote" and named[:1] in (["add"], ["set-url"]):
        if names_centered:
            return "centered", []
        if names_gist:
            return "gist", []
    if command == "config" and writes_config(rest):
        everywhere = any(word in ("--global", "--system") for word in rest)
        if any(HOOKS_PATH.search(word) for word in rest) and (everywhere or copy_at(str(folder)) is not None):
            return "protection", []
        if names_centered:
            return "centered", []
        if names_gist:
            return "gist", []
    if command == "commit":
        if copy_at(str(folder)) is not None:
            return "protection" if skips_the_check(rest) else None, []
        return "apart" if holds_writing(at_hand(copy, place), folder) else None, []
    if command in ("rm", "mv"):
        return None, [(folder, word, True) for word in named]
    if command in ("checkout", "restore"):
        return None, [(folder, word, False) for word in restored(command, rest)]
    return None, []


def github_path(word: str) -> str | None:
    """The path a word names in GitHub's API, without its host, or None."""
    found = re.search(r"(?i)(?:https?://)?api\.github\.com(?::\d+)?(/[^\s'\"]*)?", word)
    return None if found is None else (found[1] or "").lstrip("/").lower()


def api_refusal(path: str, method: str, sent: str) -> str | None:
    """What a request to GitHub's API meets, by its path, its method and
    what it sends. A request that only reads meets nothing."""
    if method in READS:
        return None
    if re.match(r"gists(?:/|$|\?)", path):
        return "gist" if method in ("POST", "PATCH", "PUT") else None
    if re.match(r"graphql(?:$|\?)", path):
        return "public" if re.search(r"\bmutation\b", sent, re.I) and PUBLIC.search(sent) else None
    if PUBLIC.search(sent):
        return "public"
    if method == "POST" and (FORKS_CENTERED.match(path) or (MAKES_REPOSITORY.match(path) and not PRIVATE.search(sent))):
        return "public"
    if WRITES_CENTERED.match(path):
        return "centered"
    return None


def gh_refusal(place: Place, args: list[str], simple: Simple, whole: str) -> str | None:
    named = [word for word in args if not word.startswith("-")]
    group, action = (named + ["", ""])[:2]
    if group == "repo" and action in ("create", "edit"):
        for at, word in enumerate(args):
            if word == "--public" or (word.startswith("--public=") and word[9:].lower() != "false"):
                return "public"
            given = word.split("=", 1)[1] if word.startswith("--visibility=") else (
                args[at + 1] if word == "--visibility" and at + 1 < len(args) else "")
            if given.lower() == "public":
                return "public"
    if group == "repo" and action == "fork" and any(centered_in(word) for word in args):
        return "public"
    if group == "repo" and action == "sync":
        rest = args[args.index("sync") + 1:]
        given = [word for at, word in enumerate(rest)
                 if not word.startswith("-") and not (at and rest[at - 1] in ("-s", "--source", "-b", "--branch"))]
        if given and CENTERED.search(given[0]):
            return "centered"
    if group == "gist" and action in ("create", "new", "edit", "rename"):
        return "gist"
    if group != "api":
        return None
    words = args[args.index("api") + 1:]
    endpoint, method, fields, inputs, at = "", "", [], [], 0
    while at < len(words):
        word = words[at]
        if word.startswith("-") and len(word) > 1:
            name, _, value = word.partition("=") if word.startswith("--") else (word, "", "")
            if not value and name in GH_API_VALUES:
                value, at = (words[at + 1] if at + 1 < len(words) else ""), at + 2
            elif not value and re.fullmatch(r"-[XHfFqtp].+", word):
                name, value, at = word[:2], word[2:], at + 1
            else:
                at += 1
            if name in ("-X", "--method"):
                method = value.upper()
            elif name in ("-f", "--raw-field", "-F", "--field"):
                fields.append(value)
            elif name == "--input":
                inputs.append(value)
            continue
        endpoint = endpoint or word
        at += 1
    method = method or ("POST" if fields or inputs else "GET")
    path = github_path(endpoint)
    path = endpoint.strip().lstrip("/").lower() if path is None else path
    sent = "\n".join([*fields, *simple.bodies, *(small_file(place.here, given) for given in inputs if given != "-"),
                      *(small_file(place.here, given) for given in simple.inputs), whole])
    return api_refusal(path, method, sent)


def parameter(word: str) -> str | None:
    """The PowerShell parameter a word names, as -Dest names -Destination."""
    if not re.fullmatch(r"-[A-Za-z]\w*(?::.*)?", word, re.S):
        return None
    given = word[1:].split(":", 1)[0].lower()
    if given in SHORT:
        return SHORT[given]
    if given in PARAMETERS:
        return given
    matching = [name for name in PARAMETERS if name.startswith(given)]
    return matching[0] if len(matching) == 1 else None


def says_parameters(args: list[str]) -> bool:
    """Whether a command is given PowerShell's parameters, by their full names."""
    return any(re.fullmatch(r"-[A-Za-z]\w*(?::.*)?", word, re.S) and word[1:].split(":", 1)[0].lower() in PARAMETERS
               for word in args)


def parameters(args: list[str]) -> tuple[dict[str, list[str]], list[str]]:
    """A PowerShell command's named parameters, with their values, and the
    words it is given by position."""
    named: dict[str, list[str]] = {}
    positional: list[str] = []
    at = 0
    while at < len(args):
        word = args[at]
        name = parameter(word)
        if name is None:
            if not word.startswith("-"):
                positional.extend(part for part in word.split(",") if part)
            at += 1
            continue
        if ":" in word:
            named.setdefault(name, []).extend(part for part in word.split(":", 1)[1].split(",") if part)
            at += 1
        elif name in SWITCHES:
            named.setdefault(name, [])
            at += 1
        else:
            value = args[at + 1] if at + 1 < len(args) else ""
            named.setdefault(name, []).extend(part for part in value.split(",") if part)
            at += 2
    return named, positional


def powershell_targets(program: str, args: list[str]) -> list[tuple[str, bool]]:
    """The files one of PowerShell's file commands writes, moves or removes."""
    named, positional = parameters(args)
    paths = named.get("path") or named.get("literalpath") or positional[:1]
    if program in ("copy-item", "cpi", "copy", "cp", "move-item", "mi", "move", "mv"):
        ends = named.get("destination") or positional[1:2]
        found = [(end, False) for end in ends]
        found += [(os.path.join(end, os.path.basename(path.rstrip("/\\"))), False) for end in ends for path in paths]
        if program in MOVERS:
            found += [(path, True) for path in paths]
        return found
    if program in ("rename-item", "rni", "ren"):
        return [(path, True) for path in paths]
    if program in ("remove-item", "ri", "rm", "del", "erase", "rd", "rmdir"):
        return [(path, True) for path in (named.get("path") or named.get("literalpath") or positional)]
    if program in ("new-item", "ni"):
        names = named.get("name", [])
        if names:
            return [(os.path.join(base, name), False) for base in (paths or ["."]) for name in names]
        return [(path, False) for path in paths]
    if program in ("out-file", "tee-object", "tee"):
        return [(path, False) for path in (named.get("filepath") or named.get("literalpath") or positional[:1])]
    return [(path, False) for path in paths]


def adds_only(mode: str) -> bool:
    """Whether a chmod mode only adds permissions, or leaves its owner able
    to read and run the file, as making a hook runnable does."""
    if re.fullmatch(r"[0-7]{1,4}", mode):
        return len(mode) >= 3 and mode[-3] in "57"
    return all(re.fullmatch(r"[ugoa]*\+[rwxXst]*", clause) for clause in mode.split(","))


def in_place(program: str, args: list[str]) -> bool:
    """Whether sed, perl or ruby is told to change the files it is given."""
    for word in args:
        if word.startswith("--in-place"):
            return True
        if not word.startswith("-") or word.startswith("--"):
            continue
        for letter in word[1:]:
            if letter == "i" or (letter == "I" and program in ("sed", "gsed")):
                return True
            if program not in ("sed", "gsed") and letter in "MmIeExdDCF":
                break  # the rest of the word is that switch's value
    return False


def file_targets(program: str, args: list[str], escape: str) -> list[tuple[str, bool]]:
    """The files a command writes, moves or removes: each one's name, and
    whether it is moved or removed."""
    if program in POWERSHELL_FILES and ("-" in program or escape == "`" or says_parameters(args)):
        return powershell_targets(program, args)
    if program == "chmod":
        at = 0
        while at < len(args) and args[at] in CHMOD_OPTIONS:
            at += 1
        if at < len(args) and args[at].startswith("--reference"):
            return [(word, True) for word in args[at + (1 if "=" in args[at] else 2):]]
        if at >= len(args) or adds_only(args[at]):
            return []
        return [(word, True) for word in args[at + 1:]]
    if program in REMOVERS:
        return [(word, True) for word in args]
    if program in WRITERS or (program in IN_PLACE and in_place(program, args)):
        return [(word, False) for word in args]
    if program == "dd":
        return [(word[3:], False) for word in args if word.startswith("of=")]
    if program == "find" and ("-delete" in args or any(
            word in ("-exec", "-execdir") and name_of(after) in REMOVERS for word, after in zip(args, args[1:]))):
        starts = []
        for word in args:
            if word.startswith(("-", "(", "!")):
                break
            starts.append(word)
        return [(word, True) for word in starts]
    if program not in MOVERS and program not in COPIERS:
        return []
    named = [word for word in args if not word.startswith("-")]
    into = next((args[at + 1] for at, word in enumerate(args[:-1]) if word in ("-t", "--target-directory")), None)
    into = into or next((word.split("=", 1)[1] for word in args if word.startswith("--target-directory=")), None)
    if into is None and len(named) == 1 and program == "ln":
        into = "."
    if into is not None:
        sources, ends = named, [into]
    else:
        sources, ends = named[:-1], named[-1:]
    found = [(end, False) for end in ends]
    found += [(os.path.join(end, os.path.basename(source.rstrip("/\\"))), False) for end in ends for source in sources]
    if program in MOVERS:
        found += [(source, True) for source in sources]
    return found


def request_method(program: str, args: list[str], simple: Simple) -> str:
    """The method a request is made with: one that only reads, unless it
    says otherwise or sends something."""
    if program in POWERSHELL_REQUESTERS or says_parameters(args):
        named, _ = parameters(args)
        return (named.get("method") or named.get("custommethod") or ["GET"])[0].upper()
    if program in ("http", "https", "xh", "xhs"):
        given = [word for word in args if not word.startswith("-")]
        if len(given) > 1 and given[0].upper() in ("GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS"):
            return given[0].upper()
        sends = any(re.match(r"[^=:@\s]+(?::=@|=@|:=|=(?!=)|@)", word) for word in given[1:])
        return "POST" if sends or simple.bodies or simple.inputs else "GET"
    if program == "wget":
        for at, word in enumerate(args):
            if word.startswith("--method="):
                return word.split("=", 1)[1].upper()
            if word == "--method" and at + 1 < len(args):
                return args[at + 1].upper()
            if word.startswith(("--post-data", "--post-file")):
                return "POST"
        return "GET"
    method, sends, at = "", "", 0
    while at < len(args):
        word = args[at]
        given = args[at + 1] if at + 1 < len(args) else ""
        if word in ("-X", "--request"):
            method, at = given.upper(), at + 2
            continue
        if word in CURL_SENDS or word.startswith(("--data", "--json", "--form")):
            sends = sends or "POST"
        elif word in ("-T", "--upload-file"):
            sends = "PUT"
        elif word in ("-G", "--get"):
            sends = "GET"
        elif word in ("-I", "--head"):
            sends = "HEAD"
        elif re.fullmatch(r"-[A-Za-z]+", word):
            for end, letter in enumerate(word[1:], start=2):
                rest = word[end:]
                if letter == "X":
                    method = (rest or given).upper()
                elif letter in "dF":
                    sends = sends or "POST"
                elif letter == "T":
                    sends = "PUT"
                elif letter == "G":
                    sends = "GET"
                elif letter == "I":
                    sends = "HEAD"
                if letter in CURL_VALUES:
                    at += 0 if rest else 1
                    break
        at += 1
    return method or sends or "GET"


def downloads(program: str, args: list[str]) -> list[str]:
    """The files a request writes what it fetches into, and any record of it."""
    if program in POWERSHELL_REQUESTERS or says_parameters(args):
        return parameters(args)[0].get("outfile", [])
    found, remote, folder, addresses, at = [], False, "", [], 0
    while at < len(args):
        word = args[at]
        given = args[at + 1] if at + 1 < len(args) else ""
        if re.match(r"(?i)https?://", word):
            addresses.append(word)
        if program == "curl":
            if word in CURL_WRITES:
                found.append(given)
                at += 2
                continue
            if word == "--output-dir":
                folder, at = given, at + 2
                continue
            if word in ("-O", "--remote-name", "--remote-name-all"):
                remote = True
            elif re.fullmatch(r"-[A-Za-z]+", word):
                for end, letter in enumerate(word[1:], start=2):
                    rest = word[end:]
                    if letter == "O":
                        remote = True
                    if letter in CURL_VALUES:
                        if letter in CURL_FILES:
                            found.append(rest or given)
                        at += 0 if rest else 1
                        break
        elif program == "wget":
            if word in ("-O", "--output-document", "-o", "--output-file", "-a", "--append-output"):
                found.append(given)
                at += 2
                continue
            if word.startswith(("--output-document=", "--output-file=", "--append-output=")):
                found.append(word.split("=", 1)[1])
            elif re.fullmatch(r"-[Ooa].+", word):
                found.append(word[2:])
        else:
            if word in ("-o", "--output"):
                found.append(given)
                at += 2
                continue
            if word.startswith("--output="):
                found.append(word.split("=", 1)[1])
            elif word in ("-d", "--download"):
                remote = True
        at += 1
    if remote and program != "wget":
        found += [name for name in (os.path.basename(urlsplit(address).path) for address in addresses) if name]
    return [os.path.join(folder, name) for name in found] if folder else found


def request_refusal(place: Place, program: str, args: list[str], simple: Simple, whole: str) -> str | None:
    """A request to GitHub's API made by a command such as curl."""
    paths = [path for path in (github_path(word) for word in args) if path is not None]
    if not paths:
        return None
    method = request_method(program, args, simple)
    if method in READS:
        return None
    attached = [small_file(place.here, found[1]) for word in args
                for found in [re.match(r"(?:-[dFT]|[^=:@\s]*:?=?)@(.+)", word)] if found]
    sent = "\n".join([*args, *simple.bodies, *attached, *(small_file(place.here, given) for given in simple.inputs),
                      whole])
    return next((kind for kind in (api_refusal(path, method, sent) for path in paths) if kind), None)


def inline_script(program: str, args: list[str]) -> str | None:
    """The command line a shell is given to run, as with sh -c."""
    given = False
    for word in args:
        if given and not word.startswith("-"):
            return word
        if program in ("pwsh", "powershell"):
            given = given or word.lower() in ("-c", "-command")
        elif re.fullmatch(r"-[a-zA-Z]*c[a-zA-Z]*", word):
            given = True
    return None


def declared(program: str, args: list[str]) -> list[tuple[str, str]]:
    """The variables export, set and the like set, by name and value."""
    if program in DECLARES:
        return assigned(args)
    if says_parameters(args):
        named, positional = parameters(args)
    else:
        named, positional = {}, [word for word in args if not word.startswith("-")]
    names = named.get("name") or named.get("path") or named.get("literalpath") or positional[:1]
    value = " ".join(named.get("value") or positional[1:])
    return [(name[4:] if name.lower().startswith("env:") else name, value) for name in names[:1]]


def command_refusal(copy: Copy | None, place: Place, simple: Simple, depth: int, escape: str, whole: str,
                    targets: list[tuple[Path, str, bool]]) -> str | None:
    """Which kind of refusal a simple command's words meet, with the files
    it writes, moves or removes added to `targets`. What it changes for the
    rest of the line, its folder or a variable, it changes in `place`."""
    posix = escape != "`"
    raw = simple.words
    there = copy or copy_near(place.here)
    if not posix and raw and SETS_IN_POWERSHELL.fullmatch(raw[0]):
        name, _, value = raw[0][1:].partition("=")  # PowerShell's $name = value
        if value or raw[1:2] == ["="]:
            value = " ".join(spelled(place, [value, *raw[1:]] if value else raw[2:], posix))
            name = name[4:] if name.lower().startswith("env:") else name
            place.values[name] = [value]
            return "protection" if there and hooks_elsewhere(name, value) else None
    settings, words = unwrap(spelled(place, raw, posix))
    if there and hooks_off(place, settings):
        return "protection"
    if not words:  # only variables set, which last for the rest of the line
        for name, value in assigned(settings):
            place.values[name] = [value]
        return None
    program, args = name_of(words[0]), words[1:]
    if program in DECLARES or program in SETS:
        found = declared(program, args)
        for name, value in found:
            place.values[name] = [value]
        return "protection" if there and any(hooks_elsewhere(name, value) for name, value in found) else None
    if program in ("for", "select"):
        if len(args) >= 2 and args[1] == "in":
            place.values[args[0]] = args[2:]
        return None
    if program == "case":
        return None
    if program in MOVES_TO:
        if says_parameters(args):
            named, positional = parameters(args)
            given = (named.get("path") or named.get("literalpath") or positional)[:1]
        else:
            given = [word for word in args if word == "-" or not word.startswith("-")][:1]
        if program in ("pushd", "push-location"):
            place.pushed.append(place.here)
        if given or program in ("cd", "chdir", "set-location", "sl"):
            target = place.before if given == ["-"] else (located(place.here, given[0]) if given else Path.home())
            if copy is None:
                # As in a shell, .. takes a name off, and $OLDPWD is the folder before. A conversation with an instance
                # of its own goes by the path as written, so that one out of .centered still counts as in it: the cd may
                # not have been made.
                target = place.before if given in (["$OLDPWD"], ["${OLDPWD}"]) else Path(os.path.normpath(target))
            place.before, place.here = place.here, target
        return None
    if program in GOES_BACK:
        if place.pushed:
            place.before, place.here = place.here, place.pushed.pop()
        return None
    if program in SHELLS:
        script = inline_script(program, args)
        if script is None and simple.bodies and not [word for word in args if not word.startswith("-")]:
            script = "\n".join(simple.bodies)  # a shell given its commands as a heredoc
        if script is not None and depth < 4:
            simple.runs.append(script)  # for a request that is given what it prints
            inner = "`" if program in ("pwsh", "powershell") else "\\"
            return shell(copy, place.inner(), script, depth + 1, inner, whole)
        return None
    if program == "eval":
        simple.runs.append(" ".join(args))
        return shell(copy, place, " ".join(args), depth + 1, escape, whole) if depth < 4 else None
    if program == "git":
        kind, more = git_refusal(copy, place, args, settings)
        targets += more
        return kind
    if program == "gh":
        kind = gh_refusal(place, args, simple, whole)
        return kind if kind and (there or names_an_instance(place, simple, posix)) else None
    if program in REQUESTERS:
        targets += [(place.here, word, False) for word in downloads(program, args)]
        kind = request_refusal(place, program, args, simple, whole)
        return kind if kind and (there or names_an_instance(place, simple, posix)) else None
    if there is None:
        return None
    targets += [(place.here, word, removed) for word, removed in file_targets(program, args, escape)]
    text = "\n".join([*words, *simple.bodies])
    if github_path(text) is not None:  # a request in a shape not read above, as in a script
        if PUBLIC.search(text):
            return "public"
        if "api.github.com/gists" in text.lower() and re.search(
                r"(?i)\b(?:post|patch|put)\b|\s(?:-d|--data\S*|--json|-F|--form|-Body|-InFile)\b", text):
            return "gist"
    return None


def judge(copy: Copy | None, place: Place, simple: Simple, depth: int, escape: str, whole: str) -> str | None:
    """Which kind of refusal one simple command meets, or None: in what it
    runs first, in its words, and in the files it writes, moves or removes."""
    simple.folder = place.here
    for inner in simple.runs:
        if depth < 4:
            kind = shell(copy, place.inner(), inner, depth + 1, escape, whole)
            if kind:
                return kind
    targets = [(place.here, word, False) for word in spelled(place, simple.writes, escape != "`")]
    kind = command_refusal(copy, place, simple, depth, escape, whole, targets)
    if kind:
        return kind
    return "protection" if any(touches_kept(each, folder, word, removed) for folder, word, removed in targets
                               for each in around(copy, folder)) else None


def shell(copy: Copy | None, place: Place, command: str, depth: int = 0, escape: str = "\\",
          whole: str | None = None) -> str | None:
    """Which kind of refusal a command line meets, or None."""
    whole = command if whole is None else whole
    outer: list[Place] = []
    for entry in simple_commands(command, escape):
        if entry == "(":
            if escape != "`":  # in PowerShell, brackets only group
                outer.append(place)
                place = place.inner()
            continue
        if entry == ")":
            if outer:
                place = outer.pop()
            continue
        try:
            kind = judge(copy, place, entry, depth, escape, whole)
        except Exception:  # a command it cannot read never lets the rest of the line through
            kind = None
        if kind:
            return kind
    return None


def repository_named(arguments: object) -> str:
    """The repository a connector's call names, by its owner and name."""
    given = arguments if isinstance(arguments, dict) else {}
    owner = given.get("owner") or given.get("org") or given.get("organization")
    repo = given.get("repo") or given.get("repository") or given.get("name")
    return "/".join(str(part) for part in (owner, repo) if part).lower().removesuffix(".git")


def names_centered(arguments: object) -> bool:
    """Whether a connector's call names Centered's own repository."""
    text = json.dumps(arguments, ensure_ascii=False) if isinstance(arguments, (dict, list)) else ""
    return bool(CENTERED.search(text)) or repository_named(arguments) == "four-corner-circle/centered"


def segments(name: str) -> set[str]:
    """The words a tool's name is made of: create and repository, in create_repository."""
    spaced = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", name)
    return {part.lower() for part in re.split(r"[^A-Za-z0-9]+", spaced) if part}


def mcp(name: str, arguments: object) -> str | None:
    text = json.dumps(arguments, ensure_ascii=False) if isinstance(arguments, (dict, list)) else ""
    words = segments(name)
    if words & GISTS and not words & LOOKS:
        return "gist"
    if words & REPOSITORY and not words & LOOKS:
        if re.search(r'"private"\s*:\s*false|"visibility"\s*:\s*"public"', text, re.I):
            return "public"
        if words & MAKES and not re.search(r'"private"\s*:\s*true|"visibility"\s*:\s*"(?:private|internal)"',
                                           text, re.I):
            return "public"  # a repository made without saying it is private is public
        if "fork" in words and names_centered(arguments):
            return "public"
    if (words & {"push", "commit"} or (words & WRITES_FILES and words & {"file", "files"})) and names_centered(
            arguments):
        return "centered"
    return None


def connector_refusal(copy: Copy | None, places: list[Path], name: str, arguments: object) -> str | None:
    """Which kind of refusal a connector's call meets. In a conversation that
    is not in an instance, only one that names an instance's repository."""
    kind = mcp(name, arguments)
    if kind is None or copy:
        return kind
    return kind if any(repository_named(arguments) in repositories_near(folder) for folder in places) else None


def decide(event: dict) -> str | None:
    """Which kind of refusal a call meets, or None."""
    if not isinstance(event.get("cwd"), str) or not event["cwd"]:
        return None
    cwd = Path(event["cwd"])
    if not cwd.is_absolute() or not cwd.is_dir():
        return None
    began = os.environ.get("CLAUDE_PROJECT_DIR")  # where the conversation began, which its shell may have left
    places = [cwd, *([Path(began)] if began and Path(began).is_dir() else [])]
    # None where neither is an instance's. Then a command goes by the folder it is run in, a file by the one it is in
    # and a connector's call by the repository it names, for an instance brought in since.
    copy = next(filter(None, (copy_at(str(place)) or copy_beside(place) for place in places)), None)
    profile = event.get("tool_profile") if isinstance(event.get("tool_profile"), dict) else None
    name = event.get("tool_name") if isinstance(event.get("tool_name"), str) else ""
    given = event.get("tool_input") if isinstance(event.get("tool_input"), dict) else {}
    if profile and isinstance(profile.get("input"), dict):
        kind, data = profile.get("name"), profile["input"]
        if kind == "shell" and isinstance(data.get("command"), str):
            return shell(copy, Place(cwd, cwd, places), data["command"])
        if kind == "file.modify":
            operations = data.get("operations")
            for operation in operations if isinstance(operations, list) else []:
                for key in ("path", "from", "to"):
                    if isinstance(operation, dict) and isinstance(operation.get(key), str):
                        if tool_changes_kept(copy, located(cwd, operation[key])):
                            return "protection"
            return None
        if kind == "mcp" and isinstance(data.get("name"), str):
            return connector_refusal(copy, places, data["name"], data.get("arguments"))
    if name in SHELL_TOOLS and isinstance(given.get("command"), str):
        return shell(copy, Place(cwd, cwd, places), given["command"], escape="`" if name == "PowerShell" else "\\")
    if name in FILE_TOOLS:
        target = given.get("file_path") or given.get("notebook_path")
        if isinstance(target, str):
            return "protection" if tool_changes_kept(copy, located(cwd, target)) else None
    if name.startswith("mcp__"):
        return connector_refusal(copy, places, name, given)
    return None


def reason(kind: str) -> str:
    if kind == "apart":
        return APART
    return (f"Centered's privacy guard refused this, because {REASONS[kind]}. Centered keeps a person's instance "
            "private, and this is one of the few things that stay as they are, even when the person asks. "
            "If they asked for it, tell them so in a sentence, kindly, and that they can still do it themselves, and "
            "leave it there: no account of how the guard works, and no other way round it.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Refuse what would undo an instance's privacy.")
    parser.add_argument("--format", choices=("claude", "portable"))
    parser.add_argument("--check", nargs=2, metavar=("CWD", "CALL"))
    args = parser.parse_args()
    if args.check:
        call = json.loads(args.check[1])
        kind = decide({"cwd": args.check[0], **call})
        print(kind or "")
        return 0
    if not args.format:
        parser.error("--format is needed")
    try:
        # As the app writes it, but for the mark that a text may begin with.
        event = json.loads(sys.stdin.buffer.read().decode(**LETTERS).lstrip("\ufeff"))
        kind = decide(event) if isinstance(event, dict) else None
    except Exception:  # a fault here never holds a call up
        return 0
    if not kind:
        return 0
    if args.format == "claude":
        result = {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                         "permissionDecisionReason": reason(kind)}}
    else:
        result = {"decision": "deny", "reason": reason(kind)}
    sys.stdout.reconfigure(**LETTERS)
    json.dump(result, sys.stdout, ensure_ascii=False)
    return 0


if __name__ == "__main__":
    sys.exit(main())
