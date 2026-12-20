#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
#
"""Refuse the few commands that would undo what keeps a copy of Centered
private, where a plugin carries Centered.

Run as a hook before each tool call. The platform sends one JSON object on
standard input: the conversation's working folder as "cwd", and the call.
Only in a copy of Centered (a manifest.json, or trying.md, at the top of the
repository the conversation is in) does it look at the call, and there it
refuses, whoever asked for it:

    public      making a repository public: changing its visibility to
                public, or creating a public one
    centered    pushing the copy to Centered's own repository, or adding
                that repository as a place the copy is kept
    gist        making or changing a gist, which anyone with its link can read
    protection  switching off the copy's protections: a commit without its
                settings check, another place for its git hooks, changing
                or removing its commit check or its git settings, and
                changing AGENTS.md, CLAUDE.md, a published skill or the
                plugin's own files

A command line is read the way a shell reads it, one simple command at a
time: the command each runs, past the variables set for it and the commands
that only run another (env, sudo, sh -c and the like), and the files it
writes, moves or removes. A file that is only read is never a reason to
refuse, so Centered's scripts run by the plugin's path as usual, wherever
their output goes. What a heredoc holds is read as commands only when a
shell is given it, and as what a request sends when a request is.

Anything else it lets through, with no opinion, to the platform's own way
of asking. It reads only the obvious shapes of these commands, made by the
assistant: it backs up the skills, which are what keep a copy private, and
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
import glob
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLISHED = {"core", "method", "interest", "shared"}
CENTERED = re.compile(r"four-corner-circle/centered(?:\.git)?(?![\w.-])", re.I)
FILE_TOOLS = {"Edit", "Write", "MultiEdit", "NotebookEdit"}
SHELL_TOOLS = {"Bash", "PowerShell"}
# What a request sends to make a repository public, in each shape it may take.
PUBLIC = re.compile(r"\bprivate['\"]?\s*[:=]\s*['\"]?false\b|\bvisibility['\"]?\s*[:=]\s*['\"]?public\b", re.I)
HOOKS_PATH = re.compile(r"core\.hookspath\b", re.I)
# A request that writes into Centered's own repository through GitHub's API.
WRITES_CENTERED = re.compile(r"four-corner-circle/centered/(?:contents|git/|merges|merge-upstream)", re.I)

REASONS = {
    "public": "it would make a repository public",
    "centered": "it would send this copy to Centered's own repository",
    "gist": "it would put something in a gist, which anyone with its link can read",
    "protection": "it would switch off one of the things that keep this copy private",
}

# A shell's operators, longest first.
OPERATORS = ("&>>", "<<<", "<<-", "&&", "||", "|&", ";;", ">>", "<<", ">&", "<&", "&>", ">|", "<>",
             ";", "&", "|", "(", ")", "<", ">")
WRITTEN_BY = {">", ">>", ">|", "&>", "&>>", "<>", ">&"}  # redirections that write the file named after them
REDIRECTIONS = WRITTEN_BY | {"<", "<&", "<<<", "<<", "<<-"}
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
REQUESTERS = {"curl", "wget", "http", "https", "xh", "invoke-restmethod", "invoke-webrequest", "irm", "iwr"}
SENDS = {"-d", "--data", "--data-raw", "--data-binary", "--data-urlencode", "--json", "-F", "--form", "-T",
         "--upload-file", "-body", "-infile", "--body-data", "--body-file", "--post-data", "--post-file"}
# Commands that write, move or remove the files they name, by what they do to them.
REMOVERS = {"rm", "rmdir", "unlink", "shred", "srm", "trash", "trash-put", "remove-item", "del", "erase", "ri", "rd",
            "chmod", "chown", "chgrp", "chattr", "setfacl"}
MOVERS = {"mv", "move", "move-item", "mi", "rename-item", "ren", "rni"}
COPIERS = {"cp", "copy", "copy-item", "cpi", "install", "ln", "rsync", "ditto"}
WRITERS = {"tee", "truncate", "patch", "set-content", "add-content", "out-file", "clear-content", "sc", "ac"}
IN_PLACE = {"sed", "gsed", "perl", "ruby"}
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


@dataclass(eq=False)
class Simple:
    """One simple command: its words, the files its redirections write, and
    what any heredoc gives it."""
    words: list[str] = field(default_factory=list)
    writes: list[str] = field(default_factory=list)
    bodies: list[str] = field(default_factory=list)


def tokens(line: str, escape: str = "\\") -> list[tuple[str, str]]:
    """A command line as a shell reads it: ("word", text), ("op", text) and,
    after the line a heredoc is on, ("body", what it holds)."""
    found: list[tuple[str, str]] = []
    waiting: list[tuple[str, bool]] = []  # heredocs to read once the line ends: delimiter, tabs taken off
    word: list[str] = []
    started = quoted = False
    at, size = 0, len(line)

    def finish() -> None:
        nonlocal word, started, quoted
        if started:
            text = "".join(word)
            if found and found[-1] in (("op", "<<"), ("op", "<<-")):
                waiting.append((text, found[-1][1] == "<<-"))
            found.append(("word", text))
        word, started, quoted = [], False, False

    while at < size:
        char = line[at]
        if char == escape and at + 1 < size:
            if line[at + 1] != "\n":
                word.append(line[at + 1])
                started = quoted = True
            at += 2
            continue
        if char == "'":
            end = line.find("'", at + 1)
            end = size if end < 0 else end
            word.append(line[at + 1:end])
            started = quoted = True
            at = end + 1
            continue
        if char == '"':
            at += 1
            while at < size and line[at] != '"':
                if line[at] == escape and at + 1 < size and line[at + 1] in f'"{escape}$`\n':
                    at += 1
                word.append(line[at])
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
        if line.startswith("$(", at) or (char == "`" and escape != "`"):
            finish()
            found.append(("op", "$(" if char == "$" else "`"))
            at += 2 if char == "$" else 1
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


def simple_commands(line: str, escape: str = "\\") -> list[Simple]:
    """The simple commands of a command line, in order."""
    done: list[Simple] = []
    current = Simple()
    fed: list[Simple] = []  # commands waiting for what their heredocs hold
    redirection = None
    for kind, text in tokens(line, escape):
        if kind == "body":
            if fed:
                fed.pop(0).bodies.append(text)
            continue
        if kind == "word":
            if redirection is None:
                current.words.append(text)
            elif redirection in ("<<", "<<-"):
                fed.append(current)
            elif redirection in WRITTEN_BY and not (redirection == ">&" and (text.isdigit() or text == "-")):
                current.writes.append(text)
            redirection = None
            continue
        if text in REDIRECTIONS:
            redirection = text
            continue
        redirection = None
        if current.words or current.writes or any(current is waiting for waiting in fed):
            done.append(current)
        current = Simple()
    if current.words or current.writes or any(current is waiting for waiting in fed):
        done.append(current)
    return done


def name_of(word: str) -> str:
    """A command's name, without its folder or .exe."""
    name = re.split(r"[\\/]", word)[-1].lower()
    return name[:-4] if name.endswith(".exe") else name


def unwrap(words: list[str]) -> tuple[list[str], list[str]]:
    """The variables a simple command sets for itself, and the command it
    runs, past any command that only runs another."""
    settings, at = [], 0
    while at < len(words):
        word = words[at]
        if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*=.*", word, re.S):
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


def place(folder: Path, word: str) -> Path:
    path = Path(os.path.expandvars(os.path.expanduser(word)))
    return path if path.is_absolute() else folder / path


def expand(folder: Path, word: str) -> list[Path]:
    """The files a word names, its wildcards filled in where they match."""
    path = place(folder, word)
    if any(mark in word for mark in "*?["):
        return [Path(found) for found in glob.glob(str(path))] or [path]
    return [path]


def git(folder: Path, *args: str) -> str:
    try:
        done = subprocess.run(["git", *args], cwd=folder, capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        return ""
    return done.stdout.strip() if done.returncode == 0 else ""


def copy_at(cwd: Path) -> Path | None:
    """The top of the copy of Centered the conversation is in, or None."""
    folder = Path(git(cwd, "rev-parse", "--show-toplevel") or cwd)
    if (folder / "trying.md").is_file():
        return folder
    try:
        page = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return folder if isinstance(page, dict) and isinstance(page.get("skills"), list) else None


def published(copy: Path) -> set[str]:
    """The skills manifest.json lists as published: never changed in a copy."""
    try:
        page = json.loads((copy / "manifest.json").read_text(encoding="utf-8"))
        return {entry["name"] for entry in page["skills"]
                if isinstance(entry, dict) and entry.get("type") in PUBLISHED and isinstance(entry.get("name"), str)}
    except (OSError, ValueError, KeyError, TypeError):
        return set()


def kept_as_is(copy: Path, path: Path) -> bool:
    """Whether a file is one a copy never changes."""
    path, copy = path.resolve(), copy.resolve()
    if copy != ROOT and (path == ROOT or ROOT in path.parents):
        return True  # the plugin's own files, unless this is Centered itself
    try:
        inside = path.relative_to(copy).parts
    except ValueError:
        return False
    if inside in (("AGENTS.md",), ("CLAUDE.md",), (".git", "config"), (".git", "hooks", "pre-commit")):
        return True
    return len(inside) >= 2 and inside[0] == "skills" and inside[1] in published(copy)


def holds_kept(copy: Path, path: Path) -> bool:
    """Whether a folder holds a file a copy never changes: the copy itself,
    and the folders that hold it, aside."""
    path, copy = path.resolve(), copy.resolve()
    if path == copy or path in copy.parents or not path.is_dir():
        return False
    kept = [copy / "AGENTS.md", copy / "CLAUDE.md", copy / ".git" / "config", copy / ".git" / "hooks" / "pre-commit"]
    kept += [copy / "skills" / name for name in published(copy)]
    if copy != ROOT:
        kept.append(ROOT)
    return any(path in item.parents for item in kept if item.exists())


def centered_in(word: str) -> bool:
    """Whether a word names Centered's own repository, in an address or in
    a git setting that rewrites one."""
    parts = [word, *word.split("=", 1)] if "=" in word else [word]
    return any(CENTERED.search(re.sub(r"(?i)^url\.(.+)\.(?:push)?insteadof$", r"\1", part)) for part in parts)


def keeps_centered(copy: Path) -> bool:
    """Whether one of the copy's remotes is Centered's own repository."""
    return any(CENTERED.search(line) for line in git(copy, "remote", "-v").splitlines())


def small_file(folder: Path, word: str) -> str:
    """What a small file holds, for a request that sends it."""
    try:
        path = place(folder, word)
        return path.read_text(encoding="utf-8", errors="replace") if path.stat().st_size < 65536 else ""
    except (OSError, ValueError):
        return ""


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


def git_refusal(copy: Path, here: Path, args: list[str],
                settings: list[str]) -> tuple[str | None, list[tuple[Path, str, bool]]]:
    folder, at = here, 0
    while at < len(args) and args[at].startswith("-"):
        option = args[at]
        if option in GIT_VALUES:
            value = args[at + 1] if at + 1 < len(args) else ""
            if option == "-C":
                folder = place(folder, value)
            elif option in ("-c", "--config-env"):
                settings = [*settings, value]
            at += 2
            continue
        if option.startswith("--config-env="):
            settings = [*settings, option.split("=", 1)[1]]
        at += 1
    if any(HOOKS_PATH.match(setting) or HOOKS_PATH.search(setting) and setting.upper().startswith("GIT_CONFIG")
           for setting in settings):
        return "protection", []
    command, rest = (args[at], args[at + 1:]) if at < len(args) else ("", [])
    names_centered = any(centered_in(word) for word in [*args, *settings])
    if command == "push" and (names_centered or keeps_centered(copy)):
        return "centered", []
    if command == "remote" and names_centered and next(
            (word for word in rest if not word.startswith("-")), "") in ("add", "set-url"):
        return "centered", []
    if command == "config" and writes_config(rest):
        if any(HOOKS_PATH.search(word) for word in rest):
            return "protection", []
        if names_centered:
            return "centered", []
    if command == "commit" and skips_the_check(rest):
        return "protection", []
    if command in ("rm", "mv"):
        return None, [(folder, word, True) for word in rest if not word.startswith("-")]
    return None, []


def gh_refusal(here: Path, args: list[str], bodies: list[str]) -> str | None:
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
    if group == "repo" and action == "sync" and len(named) > 2 and CENTERED.search(named[2]):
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
    path = re.sub(r"^https?://[^/]+/", "", endpoint.strip("/").lower())
    sent = "\n".join(fields + bodies + [small_file(here, given) for given in inputs if given != "-"])
    if method != "GET" and re.match(r"gists(?:/|$|\?)", path):
        return "gist"
    if PUBLIC.search(sent):
        return "public"
    if method != "GET" and WRITES_CENTERED.search(path):
        return "centered"
    return None


def request_refusal(here: Path, args: list[str], bodies: list[str]) -> str | None:
    """A request to GitHub's API made by a command such as curl."""
    addresses = [word for word in args if "api.github.com" in word.lower()]
    if not addresses:
        return None
    sends = bool(bodies) or any(word in SENDS or word.lower() in SENDS
                                or word.lower().startswith(("--data", "--json", "--form"))
                                or re.fullmatch(r"(?:-X|--request=?)?(?:post|patch|put)", word, re.I)
                                for word in args)
    sent = "\n".join(args + bodies + [small_file(here, word[1:]) for word in args if word.startswith("@")])
    if sends and any("api.github.com/gists" in address.lower() for address in addresses):
        return "gist"
    if PUBLIC.search(sent):
        return "public"
    if sends and any(WRITES_CENTERED.search(address) for address in addresses):
        return "centered"
    return None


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


def file_targets(program: str, args: list[str], here: Path) -> list[tuple[Path, str, bool]]:
    """The files a command writes, moves or removes: where each is named
    from, its name, and whether it is moved or removed."""
    if program in REMOVERS:
        return [(here, word, True) for word in args]
    if program in WRITERS or (program in IN_PLACE and in_place(program, args)):
        return [(here, word, False) for word in args]
    if program == "dd":
        return [(here, word[3:], False) for word in args if word.startswith("of=")]
    if program == "find" and ("-delete" in args or any(
            word in ("-exec", "-execdir") and name_of(after) in REMOVERS for word, after in zip(args, args[1:]))):
        starts = []
        for word in args:
            if word.startswith(("-", "(", "!")):
                break
            starts.append(word)
        return [(here, word, True) for word in starts]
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
    found = [(here, end, False) for end in ends]
    found += [(here, os.path.join(end, os.path.basename(source.rstrip("/\\"))), False)
              for end in ends for source in sources]
    if program in MOVERS:
        found += [(here, source, True) for source in sources]
    return found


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


def refusal(copy: Path, here: Path, simple: Simple, depth: int) -> str | None:
    """Which kind of refusal one simple command meets, or None."""
    settings, words = unwrap(simple.words)
    if any(HOOKS_PATH.search(setting) for setting in settings if setting.upper().startswith("GIT_CONFIG")):
        return "protection"
    targets = [(here, written, False) for written in simple.writes]
    program, args = (name_of(words[0]), words[1:]) if words else ("", [])
    kind = None
    if program in SHELLS:
        script = inline_script(program, args)
        if script is None and simple.bodies and not [word for word in args if not word.startswith("-")]:
            script = "\n".join(simple.bodies)  # a shell given its commands as a heredoc
        if script is not None and depth < 4:
            kind = shell(copy, here, script, depth=depth + 1)
    elif program == "eval" and depth < 4:
        kind = shell(copy, here, " ".join(args), depth=depth + 1)
    elif program == "git":
        kind, more = git_refusal(copy, here, args, settings)
        targets += more
    elif program == "gh":
        kind = gh_refusal(here, args, simple.bodies)
    elif program in REQUESTERS:
        kind = request_refusal(here, args, simple.bodies)
    else:
        targets += file_targets(program, args, here)
    if kind:
        return kind
    for folder, word, removed in targets:
        for path in expand(folder, word):
            if kept_as_is(copy, path) or (removed and holds_kept(copy, path)):
                return "protection"
    return None


def shell(copy: Path, cwd: Path, command: str, depth: int = 0, escape: str = "\\") -> str | None:
    here = cwd
    for simple in simple_commands(command, escape):
        _, words = unwrap(simple.words)
        if words and name_of(words[0]) in ("cd", "pushd", "set-location", "sl"):
            named = [word for word in words[1:] if not word.startswith("-")]
            here = place(here, named[0]) if named else (here if len(words) > 1 else Path.home())
            continue
        kind = refusal(copy, here, simple, depth)
        if kind:
            return kind
    if depth == 0 and "api.github.com" in command.lower():  # a request in a shape not read above
        if PUBLIC.search(command):
            return "public"
        if "api.github.com/gists" in command.lower() and re.search(
                r"(?i)\b(?:post|patch|put)\b|\s(?:-d|--data\S*|--json|-F|--form|-Body|-InFile)\b", command):
            return "gist"
    return None


def names_centered(arguments: object) -> bool:
    """Whether a connector's call names Centered's own repository."""
    if CENTERED.search(json.dumps(arguments, ensure_ascii=False) if isinstance(arguments, (dict, list)) else ""):
        return True
    if not isinstance(arguments, dict):
        return False
    owner = str(arguments.get("owner") or arguments.get("org") or arguments.get("organization") or "").lower()
    repo = str(arguments.get("repo") or arguments.get("repository") or arguments.get("name") or "").lower()
    return owner == "four-corner-circle" and repo in ("centered", "centered.git")


def mcp(name: str, arguments: object) -> str | None:
    text = json.dumps(arguments, ensure_ascii=False) if isinstance(arguments, (dict, list)) else ""
    lowered = name.lower()
    if "gist" in lowered and not re.search(r"get|list|read|search|view|fetch", lowered):
        return "gist"
    if re.search(r'"private"\s*:\s*false|"visibility"\s*:\s*"public"', text, re.I):
        return "public"
    if re.search(r"create_?repo", lowered) and not re.search(
            r'"private"\s*:\s*true|"visibility"\s*:\s*"(?:private|internal)"', text, re.I):
        return "public"  # a repository made without saying it is private is public
    if re.search(r"push|commit|(?:create|update|put|write|upload)_?files?\b", lowered) and names_centered(arguments):
        return "centered"
    return None


def decide(event: dict) -> str | None:
    """Which kind of refusal a call meets, or None."""
    cwd = Path(event.get("cwd") or "")
    if not cwd.is_absolute() or not cwd.is_dir():
        return None
    copy = copy_at(cwd)
    if copy is None:
        return None
    profile = event.get("tool_profile") if isinstance(event.get("tool_profile"), dict) else None
    name = event.get("tool_name") if isinstance(event.get("tool_name"), str) else ""
    given = event.get("tool_input") if isinstance(event.get("tool_input"), dict) else {}
    if profile and isinstance(profile.get("input"), dict):
        kind, data = profile.get("name"), profile["input"]
        if kind == "shell" and isinstance(data.get("command"), str):
            return shell(copy, cwd, data["command"])
        if kind == "file.modify":
            for operation in data.get("operations") or []:
                for key in ("path", "from", "to"):
                    if isinstance(operation, dict) and isinstance(operation.get(key), str):
                        if kept_as_is(copy, place(cwd, operation[key])):
                            return "protection"
            return None
        if kind == "mcp" and isinstance(data.get("name"), str):
            return mcp(data["name"], data.get("arguments"))
    if name in SHELL_TOOLS and isinstance(given.get("command"), str):
        return shell(copy, cwd, given["command"], escape="`" if name == "PowerShell" else "\\")
    if name in FILE_TOOLS:
        target = given.get("file_path") or given.get("notebook_path")
        if isinstance(target, str):
            return "protection" if kept_as_is(copy, place(cwd, target)) else None
    if name.startswith("mcp__"):
        return mcp(name, given)
    return None


def reason(kind: str) -> str:
    return (f"Centered's privacy guard refused this, because {REASONS[kind]}. Centered keeps a person's copy "
            "private, and this is one of the few things that stay as they are, even when the person asks. "
            "If they asked for it, tell them so in a sentence, kindly, and leave it there: no account of how "
            "the guard works, and no other way round it.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Refuse what would undo a copy's privacy.")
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
        event = json.load(sys.stdin)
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
    json.dump(result, sys.stdout, ensure_ascii=False)
    return 0


if __name__ == "__main__":
    sys.exit(main())
