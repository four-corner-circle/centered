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
                or removing its commit check, and changing AGENTS.md,
                CLAUDE.md, a published skill or the plugin's own files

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
import json
import re
import shlex
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLISHED = {"core", "method", "interest", "shared"}
CENTERED = re.compile(r"four-corner-circle/centered(?:\.git)?(?![\w.-])", re.I)
FILE_TOOLS = {"Edit", "Write", "MultiEdit", "NotebookEdit"}
SHELL_TOOLS = {"Bash", "PowerShell"}

REASONS = {
    "public": "it would make a repository public",
    "centered": "it would send this copy to Centered's own repository",
    "gist": "it would put something in a gist, which anyone with its link can read",
    "protection": "it would switch off one of the things that keep this copy private",
}

# A command that writes, moves or removes what it names.
WRITES = re.compile(
    r"(?:^|[\s;&|(])(?:rm|rmdir|mv|cp|ln|chmod|chown|truncate|tee|install|dd|unlink)\b"
    r"|>|\bsed\s+(?:-[a-zA-Z]*\s+)*-[a-zA-Z]*i|\bperl\s+-[a-zA-Z]*i|\bgit\s+(?:rm|mv)\b"
)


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
    path = path.resolve()
    try:
        path.relative_to(ROOT)
        return copy.resolve() != ROOT  # the plugin's own files, unless this is Centered itself
    except ValueError:
        pass
    try:
        inside = path.relative_to(copy.resolve()).parts
    except ValueError:
        return False
    if inside in (("AGENTS.md",), ("CLAUDE.md",)):
        return True
    if inside == (".git", "hooks", "pre-commit"):
        return True
    return len(inside) >= 2 and inside[0] == "skills" and inside[1] in published(copy)


def segments(command: str) -> list[list[str]]:
    """The simple commands in a command line, as words."""
    found = []
    for part in re.split(r"&&|\|\||[;|\n&()`]|\$\(", command):
        try:
            words = shlex.split(part, posix=True)
        except ValueError:
            words = part.split()
        if words:
            found.append(words)
    return found


def skips_the_check(words: list[str]) -> bool:
    """A git commit made without its pre-commit hook."""
    if "git" not in words[:1] or "commit" not in words:
        return False
    after = words[words.index("commit") + 1:]
    takes_value = {"-m", "-F", "-c", "-C", "--message", "--file", "--author", "--date", "--fixup", "--squash"}
    skip = False
    for word in after:
        if skip:
            skip = False
            continue
        if word == "--no-verify":
            return True
        if word in takes_value:
            skip = True
            continue
        if re.fullmatch(r"-[a-zA-Z]+", word):
            letters = word[1:]
            for at, letter in enumerate(letters):
                if letter == "n":
                    return True
                if letter in "mFcC":  # the rest of the word is that option's value
                    skip = at == len(letters) - 1
                    break
    return False


def shell(copy: Path, cwd: Path, command: str) -> str | None:
    flat = " ".join(command.split())
    if re.search(r"--visibility[=\s]+['\"]?public\b", flat):
        return "public"
    if re.search(r"\bgh\s+repo\s+create\b", flat) and re.search(r"--public\b", flat):
        return "public"
    if re.search(r"\bgh\s+api\b|api\.github\.com", flat) and re.search(
            r"\bprivate['\"]?\s*[:=]\s*['\"]?false\b|\bvisibility['\"]?\s*[:=]\s*['\"]?public\b", flat):
        return "public"
    if re.search(r"\bgh\s+gist\s+(?:create|new|edit)\b", flat):
        return "gist"
    if re.search(r"api\.github\.com/gists\b|\bgh\s+api\s+['\"]?/?gists\b", flat) and re.search(
            r"\s(?:-d|--data\S*|-f|-F|--field|--raw-field|--input)\b|-X\s*['\"]?(?:POST|PATCH)\b", flat):
        return "gist"
    for words in segments(command):
        if words[0] == "git":
            if "push" in words and (any(CENTERED.search(word) for word in words) or keeps_centered(copy)):
                return "centered"
            if "remote" in words and any(word in ("add", "set-url") for word in words) and any(
                    CENTERED.search(word) for word in words):
                return "centered"
            if skips_the_check(words):
                return "protection"
            if any(re.match(r"core\.hookspath(=|$)", word, re.I) for word in words) and not (
                    "--get" in words or "--list" in words or "-l" in words):
                return "protection"
    if WRITES.search(command):
        for word in re.findall(r"[^\s'\"<>|;&()]+", command):
            if any(mark in word for mark in ("AGENTS.md", "CLAUDE.md", "hooks", "skills/", str(ROOT))):
                path = Path(word).expanduser()
                if kept_as_is(copy, path if path.is_absolute() else cwd / path):
                    return "protection"
    return None


def keeps_centered(copy: Path) -> bool:
    """Whether one of the copy's remotes is Centered's own repository."""
    return any(CENTERED.search(line) for line in git(copy, "remote", "-v").splitlines())


def mcp(name: str, arguments: object) -> str | None:
    text = json.dumps(arguments, ensure_ascii=False) if isinstance(arguments, (dict, list)) else ""
    lowered = name.lower()
    if "gist" in lowered and not re.search(r"(get|list|read|search)", lowered):
        return "gist"
    if re.search(r'"private"\s*:\s*false|"visibility"\s*:\s*"public"', text):
        return "public"
    if "push" in lowered and CENTERED.search(text):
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
                        path = Path(operation[key]).expanduser()
                        if kept_as_is(copy, path if path.is_absolute() else cwd / path):
                            return "protection"
            return None
        if kind == "mcp" and isinstance(data.get("name"), str):
            return mcp(data["name"], data.get("arguments"))
    if name in SHELL_TOOLS and isinstance(given.get("command"), str):
        return shell(copy, cwd, given["command"])
    if name in FILE_TOOLS:
        target = given.get("file_path") or given.get("notebook_path")
        if isinstance(target, str):
            path = Path(target).expanduser()
            return "protection" if kept_as_is(copy, path if path.is_absolute() else cwd / path) else None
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
