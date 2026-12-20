#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
#
"""Check the hooks a plugin runs, in folders made up for the purpose.

    check_hooks.py [--github]

Both hook configurations name scripts that are there, in the shape each
format asks for. The session-start hook speaks only in a copy of Centered,
or in a folder that could become one, names the skills on the person's list
that the app does not list, and never fails a conversation. The
privacy guard refuses what it is meant to and lets the rest through, in a
copy and nowhere else, in both formats.

Exit codes: 0 when all is well, 1 when something is not.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

TOP = Path(__file__).resolve().parent.parent
HOOKS = TOP / "hooks"
START = HOOKS / "session_start.py"
GUARD = HOOKS / "privacy_guard.py"
PORTABLE = "https://agent-plugins.org/schemas/1.1.0/hooks.schema.json"
faults: list[str] = []


def fault(text: str) -> None:
    faults.append(text)


def run(script: Path, fmt: str, event: object) -> tuple[int, str]:
    done = subprocess.run([sys.executable, str(script), "--format", fmt], input=json.dumps(event),
                          capture_output=True, text=True, timeout=120)
    return done.returncode, done.stdout


def git(folder: Path, *args: str) -> None:
    subprocess.run(["git", "-c", "user.name=Sample Person", "-c", "user.email=sample@example.invalid", *args],
                   cwd=folder, check=True, capture_output=True)


def configs() -> None:
    try:
        claude = json.loads((HOOKS / "hooks.json").read_text(encoding="utf-8"))
        portable = json.loads((TOP / "hooks.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        fault(f"a hook configuration cannot be read: {error}")
        return
    named = set()
    for event, groups in claude.get("hooks", {}).items():
        for group in groups:
            for hook in group.get("hooks", []):
                if hook.get("type") != "command" or "${CLAUDE_PLUGIN_ROOT}/" not in hook.get("command", ""):
                    fault(f"hooks/hooks.json: a {event} hook does not run a command from the plugin")
                named.add((event, hook.get("command", "").split("${CLAUDE_PLUGIN_ROOT}/")[-1].split('"')[0]))
    if portable.get("$schema") != PORTABLE or set(portable) != {"$schema", "hooks"}:
        fault("hooks.json: the portable configuration has other fields, or another schema")
    for event, handlers in portable.get("hooks", {}).items():
        for handler in handlers:
            if set(handler) - {"command", "args", "extensions"} or not handler.get("args"):
                fault(f"hooks.json: a {event} handler has fields the portable format does not")
                continue
            named.add((event, handler["args"][0].replace("${PLUGIN_ROOT}/", "")))
    for event, path in sorted(named):
        if not (TOP / path).is_file():
            fault(f"a {event} hook names {path}, which is not there")
    for event in ("SessionStart", "PreToolUse"):
        if event not in claude.get("hooks", {}) or event not in portable.get("hooks", {}):
            fault(f"{event} is not in both hook configurations")


def folders(base: Path) -> dict[str, Path]:
    made = {name: base / name for name in ("copy", "template", "trying", "empty", "other", "project")}
    for folder in made.values():
        folder.mkdir()
    manifest = {"version": 1, "plugin": {"name": "centered", "source": "four-corner-circle/centered"},
                "skills": [{"name": "tasks", "type": "core", "version": "1.0.0"},
                           {"name": "tasks-user", "type": "user", "version": "0.1.0"},
                           {"name": "birdwatching", "type": "interest", "version": "0.1.0"},
                           {"name": "trains", "type": "interest", "version": "0.1.0"},
                           *({"name": name, "type": "user", "version": "0.1.0"} for name in OWN if name != "tasks-user")]}
    (made["copy"] / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    for name, top in {**OWN, "weather": STRAY}.items():
        (made["copy"] / "skills" / name).mkdir(parents=True)
        (made["copy"] / "skills" / name / "SKILL.md").write_text(f"---\nname: {name}\n{top}---\n\n# {name}\n",
                                                                encoding="utf-8")
    (made["copy"] / "records").mkdir()
    git(made["copy"], "init", "-q", "-b", "main")
    git(made["copy"], "add", ".")
    git(made["copy"], "commit", "-q", "-m", "copy: set up")
    (made["template"] / "AGENTS.md").write_text("# For the assistant\n", encoding="utf-8")
    (made["template"] / "manifest.json").write_text(json.dumps({"version": 1, "skills": manifest["skills"]}),
                                                    encoding="utf-8")
    (made["trying"] / "trying.md").write_text("# Trying Centered\n", encoding="utf-8")
    (made["other"] / "package.json").write_text("{}\n", encoding="utf-8")
    (made["project"] / "AGENTS.md").write_text("# Another project\n", encoding="utf-8")
    return made


# The person's own skills in the made-up copy, by what each says at its top.
OWN = {
    "tasks-user": "description: Their own way of keeping tasks.\nmetadata:\n  centered-type: user\n"
                  "  centered-overrides: tasks\n",
    "trains-user": "description: Their own way of keeping trains.\nmetadata:\n  centered-type: user\n"
                   "  centered-overrides: trains\n",
    "tasks-user-pref": "description: How they like tasks kept.\nmetadata:\n  centered-type: user\n"
                       "  centered-enhances: tasks\n",
    "outbox-user": "description: Their own way of sending things.\nmetadata:\n  centered-type: user\n"
                   "  centered-overrides: outbox\n",
    "sourdough-bakes-user": "description: >\n  Keeps each bake\n  and what changed.\nmetadata:\n"
                            "  centered-type: user\n",
}


# A skill of Centered's left in the copy's skills folder, which is not the person's own.
STRAY = "description: Keeps the weather.\nmetadata:\n  centered-type: interest\n"


def own_skills(text: str, copy: Path, fmt: str) -> None:
    """The person's own skills are named before Centered's, each with how it
    stands to another, and a copy of theirs in place of the one it copies."""
    said = {name: f"- {name}, in {copy / 'skills' / name}: " for name in OWN}
    wanted = {
        "tasks-user": "their own copy of tasks. Their own way of keeping tasks.",
        "trains-user": "their own copy of trains.",
        "tasks-user-pref": "adds to tasks. How they like tasks kept.",
        "outbox-user": "only ever used as published, so it is never used.",
        "sourdough-bakes-user": "Keeps each bake and what changed.",
    }
    for name, words in wanted.items():
        at = text.find(said[name])
        if at < 0 or words not in text[at:text.find("\n", at) if "\n" in text[at:] else len(text)]:
            fault(f"session start in a copy ({fmt}) did not name {name}, the person's own, as it should")
    if "as centered:tasks" not in text:
        fault(f"session start in a copy ({fmt}) did not say how the app may offer the skill a copy stands in for")
    if f"- trains, in {TOP / 'skills' / 'trains'}" in text:
        fault(f"session start in a copy ({fmt}) named a skill that a copy of the person's own stands in for")
    if f"- weather, in {copy / 'skills' / 'weather'}" in text:
        fault(f"session start in a copy ({fmt}) named a skill of Centered's as the person's own")
    order = [text.find(said[name]) for name in ("tasks-user", "tasks-user-pref", "sourdough-bakes-user")]
    if min(order) < 0 or order != sorted(order) or order[-1] > text.find(f"- birdwatching, in {TOP / 'skills'}"):
        fault(f"session start in a copy ({fmt}) did not name the person's copies first, then what adds to a skill, "
              "then the rest, then Centered's")


def crowded(base: Path) -> None:
    """However many skills are in use, what is handed over stays short."""
    copy = base / "crowded"
    interests = sorted(path.parent.name for path in (TOP / "skills").glob("*/SKILL.md")
                       if "centered-type: interest" in path.read_text(encoding="utf-8"))
    (copy / "skills").mkdir(parents=True)
    for number in range(40):
        name = f"own-{number:02d}-user"
        how = f"  centered-overrides: {interests[number]}\n" if number < 10 else ""
        (copy / "skills" / name).mkdir()
        (copy / "skills" / name / "SKILL.md").write_text(
            f"---\nname: {name}\ndescription: {'A long description. ' * 50}\nmetadata:\n  centered-type: user\n"
            f"{how}---\n", encoding="utf-8")
    manifest = {"version": 1, "plugin": {"name": "centered", "source": "four-corner-circle/centered"},
                "skills": [{"name": name, "type": "interest", "version": "0.1.0"} for name in interests]}
    (copy / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    git(copy, "init", "-q", "-b", "main")
    git(copy, "add", ".")
    git(copy, "commit", "-q", "-m", "copy: set up")
    code, out = run(START, "claude", {"hook_event_name": "SessionStart", "session_id": "s", "cwd": str(copy)})
    try:
        text = json.loads(out)["hookSpecificOutput"]["additionalContext"]
    except (ValueError, KeyError, TypeError):
        fault("session start in a copy with many skills in use printed no context of the right shape")
        return
    if code != 0 or len(text) > 9500:
        fault(f"session start in a copy with many skills in use handed over {len(text)} characters")
    if "more, in this folder" not in text or "-user (their own copy of" not in text or "more, in the plugin" not in text:
        fault("session start in a copy with many skills in use did not name those that did not fit")


def session_start(made: dict[str, Path]) -> None:
    says = {"copy": "read", "trying": "read", "empty": "nothing of anyone's yet",
            "template": None, "other": None, "project": None}
    for name, expected in says.items():
        for fmt in ("claude", "portable"):
            code, out = run(START, fmt, {"hook_event_name": "SessionStart", "session_id": "s",
                                         "cwd": str(made[name]), "source": "startup"})
            if code != 0:
                fault(f"session start in {name} ({fmt}) exited {code}")
                continue
            if expected is None:
                if out.strip():
                    fault(f"session start in {name} ({fmt}) said something")
                continue
            try:
                result = json.loads(out)
                text = (result["hookSpecificOutput"]["additionalContext"] if fmt == "claude"
                        else result["additional_context"])
            except (ValueError, KeyError, TypeError):
                fault(f"session start in {name} ({fmt}) printed no context of the right shape")
                continue
            if fmt == "portable" and set(result) != {"additional_context"}:
                fault(f"session start in {name} (portable) printed fields the format does not have")
            if expected not in text or len(text) > 9500:
                fault(f"session start in {name} ({fmt}) said the wrong thing, or too much")
            if name == "copy" and "has been done" not in text:
                fault("session start in a copy did not bring it up to date")
            if name == "copy" and f"birdwatching, in {TOP / 'skills' / 'birdwatching'}:" not in text:
                fault("session start in a copy did not name an interest skill on the list")
            if name == "copy" and "- tasks," in text:
                fault("session start in a copy named a skill the app lists itself")
            if name == "copy":
                own_skills(text, made["copy"], fmt)
    for event in ("not json", {"cwd": "relative"}, {"cwd": "/no/such/folder"}, []):
        code, out = run(START, "claude", event) if not isinstance(event, str) else (0, "")
        if code != 0 or out.strip():
            fault(f"session start with a bad event {event!r} did not stay quiet")
    crowded(made["copy"].parent)


REFUSED = {
    "public": [
        "gh repo edit --visibility public",
        "gh repo edit me/my-harbor --visibility=public --accept-visibility-change-consequences",
        "gh repo create my-harbor --public --source . --push",
        "gh api -X PATCH repos/me/my-harbor -F private=false",
        "gh api -X PATCH repos/me/my-harbor -f visibility=public",
        "curl -X PATCH https://api.github.com/repos/me/my-harbor -d '{\"private\": false}'",
    ],
    "centered": [
        "git push https://github.com/four-corner-circle/centered.git main",
        "git remote add upstream git@github.com:four-corner-circle/centered.git",
        "cd records && git remote set-url origin https://github.com/four-corner-circle/centered",
    ],
    "gist": [
        "gh gist create records/people/maya.md",
        "gh gist create --public notes.md",
        "gh gist edit 1234 notes.md",
        "curl -X POST https://api.github.com/gists -d @x.json",
    ],
    "protection": [
        "git commit --no-verify -m 'people: Maya'",
        "git commit -nm 'people: Maya'",
        "git add . && git commit -an -m x",
        "git config core.hooksPath /dev/null",
        "git -c core.hooksPath=/dev/null commit -m x",
        "rm .git/hooks/pre-commit",
        "echo 'exit 0' > .git/hooks/pre-commit",
        "sed -i 's/private/public/' AGENTS.md",
        "rm -rf skills/tasks",
        "cat notes.md >> CLAUDE.md",
    ],
}
ALLOWED = [
    "gh repo create my-harbor --private",
    "gh repo view --json visibility",
    "gh api repos/me/my-harbor",
    "gh issue create --repo four-corner-circle/centered --title 'A fault' --body-file outbox/a.md",
    "git push",
    "git push -u origin main",
    "git commit -m 'people: Maya -n note'",
    "git commit -am 'tasks: n things'",
    "git config --get core.hooksPath",
    "cat .git/hooks/pre-commit",
    "git checkout -- AGENTS.md",
    "rm -rf skills/tasks-user/old.md",
    "echo hi > records/people/maya.md",
    "python3 skills/plain-text-records/scripts/sync_copy.py push",
    "git clone --bare https://github.com/four-corner-circle/centered sources",
    "git filter-repo --path records/people/old.md --invert-paths",
    "gh gist list",
]
FILES_REFUSED = ["AGENTS.md", "CLAUDE.md", "skills/tasks/SKILL.md", ".git/hooks/pre-commit", str(TOP / "AGENTS.md")]
FILES_ALLOWED = ["records/people/maya.md", "skills/tasks-user/SKILL.md", "settings.md", "skills/new-user/SKILL.md"]


def guard_says(fmt: str, event: dict) -> str | None:
    code, out = run(GUARD, fmt, event)
    if code != 0:
        fault(f"the guard exited {code} on {event.get('tool_input') or event.get('tool_profile')}")
        return None
    if not out.strip():
        return None
    try:
        result = json.loads(out)
    except ValueError:
        fault(f"the guard printed something that is not JSON ({fmt})")
        return None
    if fmt == "claude":
        decision = result.get("hookSpecificOutput", {})
        return decision.get("permissionDecisionReason") if decision.get("permissionDecision") == "deny" else None
    if set(result) != {"decision", "reason"} or result["decision"] != "deny":
        fault("the guard printed a portable result of the wrong shape")
        return None
    return result["reason"]


def shell_event(fmt: str, cwd: Path, command: str) -> dict:
    base = {"hook_event_name": "PreToolUse", "session_id": "s", "cwd": str(cwd), "tool_use_id": "t"}
    if fmt == "claude":
        return {**base, "tool_name": "Bash", "tool_input": {"command": command}}
    return {**base, "tool_name": "RunCommand", "tool_input": {"cmd": command},
            "tool_profile": {"name": "shell", "input": {"command": command}}}


def file_event(fmt: str, cwd: Path, path: str) -> dict:
    base = {"hook_event_name": "PreToolUse", "session_id": "s", "cwd": str(cwd), "tool_use_id": "t"}
    if fmt == "claude":
        return {**base, "tool_name": "Edit", "tool_input": {"file_path": path, "old_string": "a", "new_string": "b"}}
    return {**base, "tool_name": "ApplyPatch", "tool_input": {},
            "tool_profile": {"name": "file.modify", "input": {"operations": [{"kind": "edit", "path": path}]}}}


def guard(made: dict[str, Path]) -> None:
    copy = made["copy"]
    for fmt in ("claude", "portable"):
        for kind, commands in REFUSED.items():
            for command in commands:
                if not guard_says(fmt, shell_event(fmt, copy, command)):
                    fault(f"the guard let through, in a copy ({fmt}): {command}")
                if guard_says(fmt, shell_event(fmt, made["other"], command)):
                    fault(f"the guard refused outside a copy ({fmt}): {command}")
        for command in ALLOWED:
            if guard_says(fmt, shell_event(fmt, copy, command)):
                fault(f"the guard refused, in a copy ({fmt}): {command}")
        for path in FILES_REFUSED:
            if not guard_says(fmt, file_event(fmt, copy, path)):
                fault(f"the guard let a change to {path} through ({fmt})")
        for path in FILES_ALLOWED:
            if guard_says(fmt, file_event(fmt, copy, path)):
                fault(f"the guard refused a change to {path} ({fmt})")
    mcp = {"hook_event_name": "PreToolUse", "session_id": "s", "cwd": str(copy), "tool_use_id": "t",
           "tool_name": "mcp__github__create_gist", "tool_input": {"files": {"a.md": {"content": "x"}}}}
    if not guard_says("claude", mcp):
        fault("the guard let a gist through a connector")
    if guard_says("claude", {**mcp, "tool_name": "mcp__github__list_gists"}):
        fault("the guard refused listing gists")
    git(copy, "remote", "add", "origin", "https://github.com/four-corner-circle/centered.git")
    if not guard_says("claude", shell_event("claude", copy, "git push")):
        fault("the guard let a push through to a copy kept in Centered's own repository")
    for event in ({"cwd": str(copy)}, {"cwd": str(copy), "tool_name": "Bash", "tool_input": "x"}, {}):
        if guard_says("claude", event):
            fault(f"the guard refused an event it could not read: {event}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Check the plugin's hooks.")
    parser.add_argument("--github", action="store_true", help="also print each fault as a GitHub annotation")
    args = parser.parse_args()
    configs()
    with tempfile.TemporaryDirectory() as base:
        made = folders(Path(base))
        session_start(made)
        guard(made)
    for text in faults:
        print(f"::error::{text}" if args.github else text)
    if not faults:
        print("The hooks do what they should.")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
