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

Run from anywhere inside the copy.

    setup_copy.py look
        Report what kind of place this is, and, in a copy that is set up,
        whether the person has accepted docs/at-your-own-risk.md. Changes
        nothing.

    setup_copy.py try
        The person has not agreed to the terms and wants to look round with
        the sample records first. Write trying.md at the top of the copy, a
        short page that says so. Nothing else is written: no manifest.json,
        no settings, no names and no records. "look" then prints
        "trying": true. "start" removes the page.

    setup_copy.py accept
        In a copy set up before acceptance was asked for: note in
        manifest.json that the person has now accepted it.

    setup_copy.py start --accepted --updates on|off --telemetry on|off
                        [--attested] [--system-name NAME] [--full-name NAME]
                        [--called NAME] [--agent-name NAME]
        --accepted says that the person has been told what
        docs/at-your-own-risk.md says and has accepted it. Without it
        nothing is written. The day is noted in manifest.json.
        Write manifest.json and settings.md, and move skills/catalog.json to
        catalogs/, where a personal copy keeps its lists of available skills.
        Keep the names the person gave: their own in
        records/personhood/about-me.md, and their names for the system and
        for the agent in records/personhood/words.jsonl. A name that is
        left out, or is the usual one ("Centered", "EF"), is not written.
        Make the files of every skill read-only, since the skills a copy
        starts with change only by update. Refuses unless "look" finds the
        place safe for private records. Makes no commit.

    setup_copy.py moved [--attested]
        For a copy that is already set up and is now kept somewhere else:
        it has gained a remote, lost one, or been pushed somewhere new.
        Look again, and if the place is safe for private records, write
        what was found to "privacy" in settings.md. Refuses, and writes
        nothing, when it is not safe. Makes no commit.

    setup_copy.py set NAME [VALUE]
        Set one of the person's choices in settings.md, leaving every other
        word of the page as it is: "set nudges light", "set checkup_on
        example-desktop-app, example-phone-app". No VALUE empties it. A
        copy that still has settings.json from before gets settings.md in
        its place, with the same choices. Makes no commit.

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

"start" and "moved" go ahead for local-only and private. For unknown they go
ahead only with --attested, which records that the person has said, in so many words,
that the repository is private and secure.

Exit codes:
  0  done
  1  already set up (manifest.json exists); nothing was changed
  2  bad usage, or "moved" in a copy that is not set up
  3  skills/catalog.json was not found; this does not look like Centered
  4  this place is not safe for private records; nothing was written
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ORGANIZATION = "four-corner-circle"
REFERENCE_NAMES = {"centered", "centered-interests", "centered-shared"}
SYSTEM_NAME = "Centered"
AGENT_NAME = "EF"
GITHUB = re.compile(r"github\.com[:/]+([^/\s]+)/([^/\s]+?)(?:\.git)?/?$", re.IGNORECASE)


def run(args: list[str], cwd: Path) -> tuple[int, str]:
    try:
        done = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return 1, ""
    return done.returncode, done.stdout.strip()


def find_root(start: Path) -> Path | None:
    for folder in [start, *start.parents]:
        if (folder / "manifest.json").is_file() or (folder / "skills" / "catalog.json").is_file():
            return folder
    return None


def open_to_all(remote: str) -> bool:
    """True when the remote can be read with no sign-in at all."""
    url = remote
    scp_like = re.match(r"^(?:ssh://)?git@([^:/]+)[:/](.+)$", remote)
    if scp_like:
        url = f"https://{scp_like.group(1)}/{scp_like.group(2)}"
    if not url.lower().startswith(("https://", "http://")):
        return False
    url = re.sub(r"//[^/@]*@", "//", url, count=1)
    env = {
        **os.environ,
        "GIT_TERMINAL_PROMPT": "0",
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CONFIG_NOSYSTEM": "1",
    }
    try:
        done = subprocess.run(
            ["git", "-c", "credential.helper=", "-c", "core.askPass=", "ls-remote", "--heads", url],
            cwd=tempfile.gettempdir(),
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


def old_names(root: Path) -> dict:
    """The four names as copies kept them before they moved to settings.md:
    two lines in the word list and two fields in about-me."""
    found = {}
    about = root / "records" / "personhood" / "about-me.md"
    if about.is_file():
        head = about.read_text(encoding="utf-8").partition("\n---")[0]
        for key, value in re.findall(r"^(full_name|called):[ \t]*(.+)$", head, re.MULTILINE):
            value = value.strip()
            try:
                value = json.loads(value) if value.startswith('"') else value.strip("'")
            except ValueError:
                pass
            found[key] = str(value)
    words = root / "records" / "personhood" / "words.jsonl"
    if words.is_file():
        for line in words.read_text(encoding="utf-8").splitlines():
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            if isinstance(entry, dict) and entry.get("word"):
                if entry.get("means") == "name: system":
                    found["system_name"] = str(entry["word"])
                elif entry.get("means") == "name: agent":
                    found["assistant_name"] = str(entry["word"])
    return found


def drop_old_names(root: Path) -> list[str]:
    """Take the names out of the places they used to be kept. Returns the
    files changed. A file left with nothing in it is removed."""
    changed = []
    about = root / "records" / "personhood" / "about-me.md"
    if about.is_file():
        text = about.read_text(encoding="utf-8")
        head, mark, rest = text.partition("\n---")
        kept = re.sub(r"^(full_name|called):.*\n?", "", head + "\n", flags=re.MULTILINE).rstrip("\n")
        if kept != head:
            fields = [line for line in kept.splitlines()[1:] if line.strip()]
            if not rest.strip("-\n \t") and all(line.startswith(("name:", "sensitivity:")) for line in fields):
                about.unlink()
            else:
                about.write_text(kept + mark + rest, encoding="utf-8")
            changed.append(about.relative_to(root).as_posix())
    words = root / "records" / "personhood" / "words.jsonl"
    if words.is_file():
        lines = words.read_text(encoding="utf-8").splitlines()
        kept_lines = []
        for line in lines:
            try:
                entry = json.loads(line)
            except ValueError:
                entry = None
            if isinstance(entry, dict) and entry.get("means") in ("name: system", "name: agent"):
                continue
            kept_lines.append(line)
        if len(kept_lines) != len(lines):
            if kept_lines:
                words.write_text("\n".join(kept_lines) + "\n", encoding="utf-8")
            else:
                words.unlink()
            changed.append(words.relative_to(root).as_posix())
    return changed


def classify(remote: str | None, facts: dict | None, readable: bool = False) -> tuple[str, str]:
    """Decide the kind of place from the remote's address, what GitHub says,
    and whether the remote could be read without signing in."""
    if not remote:
        return "local-only", "There is no remote, so the copy exists only on this machine."
    match = GITHUB.search(remote)
    if match:
        owner, name = match.group(1).lower(), match.group(2).lower()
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


def look(root: Path) -> dict:
    code, _ = run(["git", "rev-parse", "--git-dir"], root)
    is_git = code == 0
    remote = None
    if is_git:
        code, out = run(["git", "remote", "get-url", "origin"], root)
        if code != 0:
            code, names = run(["git", "remote"], root)
            first = names.splitlines()[0] if code == 0 and names else None
            code, out = run(["git", "remote", "get-url", first], root) if first else (1, "")
        remote = out if code == 0 and out else None
    facts = None
    match = GITHUB.search(remote) if remote else None
    if match:
        code, out = run(["gh", "api", f"repos/{match.group(1)}/{match.group(2)}"], root)
        if code == 0:
            try:
                facts = json.loads(out)
            except json.JSONDecodeError:
                facts = None
    readable = False
    if remote and facts is None and not classify(remote, None)[0] == "reference":
        readable = open_to_all(remote)
    kind, why = classify(remote, facts, readable)
    name = remote_name(remote)
    accepted = None
    if (root / "manifest.json").is_file():
        try:
            accepted = bool(json.loads((root / "manifest.json").read_text(encoding="utf-8")).get("accepted"))
        except (ValueError, AttributeError):
            accepted = False
    return {
        "trying": (root / TRYING).is_file() and not (root / "manifest.json").is_file(),
        "set_up": (root / "manifest.json").is_file(),
        **({} if accepted is None else {"accepted": accepted}),
        "git": is_git,
        "remote": remote,
        "name": name,
        "renamed": bool(name) and name.lower() != SYSTEM_NAME.lower(),
        "kind": kind,
        "why": why,
    }


ACCEPTED_PAGE = "docs/at-your-own-risk.md"
TRYING = "trying.md"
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


def read_settings(copy: Path) -> dict:
    """The person's choices: the 'key: value' lines of settings.md. A copy
    from before that page has them in settings.json."""
    page = copy / "settings.md"
    if not page.is_file():
        try:
            found = json.loads((copy / "settings.json").read_text(encoding="utf-8"))
            return found if isinstance(found, dict) else {}
        except (OSError, ValueError):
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
{names}
## Shall skills keep themselves up to date?

Skills are the small sets of instructions Centered works from. They get
better over time, and new ones are published.

- on: improvements and new skills arrive by themselves, quietly
- off: this copy stays exactly as it is until you say otherwise

updates: {updates}

## May a short summary go back to the people who make Centered?

It says which skills were used and where one fell short, so they can be
improved. It never holds your records, names or words, and you keep a
copy of anything sent. docs/usage-report.md shows an example.

- on: a summary may be made now and then
- off: nothing leaves

telemetry: {telemetry}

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
line with commas between them. The kinds are: back (back to something
that was helping), slow-down, low-energy (one small thing when you are
worn out), encouragement and set-aside (bringing back something you
wanted and had no time for). Leave it empty to get all of them.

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

assistant_name: {assistant_name}
"""
NAMES = ("system_name", "full_name", "called", "assistant_name")
USUAL = {"updates": "on", "telemetry": "off", "nudges": "auto", "system_name": SYSTEM_NAME, "assistant_name": AGENT_NAME}


def names_part(names: dict) -> str:
    text = NAMES_PART.format(**{key: one_line(names.get(key)) or USUAL.get(key, "") for key in NAMES})
    return re.sub(r"[ \t]+$", "", text, flags=re.MULTILINE)


def move_names(root: Path) -> list[str]:
    """A copy from before the names lived on settings.md: put them there,
    above the other choices, and take them out of where they were. Returns
    the files changed; nothing when there is nothing to move."""
    page = root / "settings.md"
    if not page.is_file():
        return []
    text = page.read_text(encoding="utf-8")
    if re.search(r"^system_name:", text, re.MULTILINE):
        return []
    at = text.find("\n## ")
    part = names_part(old_names(root))
    text = text[:at] + part.rstrip("\n") + "\n" + text[at:] if at >= 0 else text.rstrip("\n") + "\n" + part
    page.write_text(text, encoding="utf-8")
    return ["settings.md", *drop_old_names(root)]


def write_setting(root: Path, key: str, value: str) -> bool:
    """Set one line of settings.md, leaving every other word as it is."""
    page = root / "settings.md"
    old = root / "settings.json"
    if not page.is_file():
        had = json.loads(old.read_text(encoding="utf-8")) if old.is_file() else {}
        text = SETTINGS_PAGE.format(updates=had.get("updates", "on"), telemetry=had.get("telemetry", "off"),
                                    privacy=had.get("privacy", "local"), names=names_part(old_names(root)))
        page.write_text(text, encoding="utf-8")
        drop_old_names(root)
        for name, kept in had.items():
            if name not in ("settings_version", "updates", "telemetry", "privacy"):
                write_setting(root, name, ", ".join(kept) if isinstance(kept, list) else str(kept))
        if old.is_file():
            old.unlink()
    move_names(root)
    text = page.read_text(encoding="utf-8")
    line = f"{key}: {value}".rstrip()
    found = re.search(rf"^{re.escape(key)}:[ \t]*.*$", text, re.MULTILINE)
    if found:
        changed = text[:found.start()] + line + text[found.end():]
    else:
        more = "" if "\n## Other\n" in text else "\n## Other\n\n"
        changed = text.rstrip("\n") + "\n" + more + line + "\n"
    if changed != text:
        page.write_text(changed, encoding="utf-8")
    return changed != text


CHOICES = {
    "updates": ("on", "off"),
    "telemetry": ("on", "off"),
    "nudges": ("auto", "off", "light", "usual", "more"),
    "checkup": ("daily", "weekly", "monthly", "off"),
    "privacy": ("local", "checked", "attested"),
}
LISTS = {"nudges_without": ("back", "slow-down", "low-energy", "encouragement", "set-aside"), "checkup_on": None, "sources": None}
SAME_AS = {"yes": "on", "true": "on", "enabled": "on", "no": "off", "false": "off", "disabled": "off", "none": "off",
           "never": "off", "automatic": "auto", "normal": "usual", "less": "light", "lighter": "light",
           "every day": "daily", "every week": "weekly", "every month": "monthly", "slow down": "slow-down",
           "slowdown": "slow-down", "low energy": "low-energy", "set aside": "set-aside",
           "setaside": "set-aside"}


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
    moved = move_names(root)
    text = page.read_text(encoding="utf-8")
    now = settings_lines(text)
    if moved:
        before.update({name: now.get(name, "") for name in NAMES})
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
        else:
            known = [*NAMES, *CHOICES, *LISTS]
            close = [key for key in known if key.startswith(name) or name.startswith(key) or key.replace("_", "") == name]
            put_back.append({"name": name, "wrote": value, "why": "not a setting", "did_you_mean": close})
    changed = {name: value for name, value in settings_lines(page.read_text(encoding="utf-8")).items()
               if before and value != before.get(name, "")}
    return {"changed": changed, "mended": mended, "put_back": put_back, **({"names_moved": moved} if moved else {})}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Look at where a Centered copy lives, and set it up as someone's own.",
        epilog=__doc__.split("Exit codes:")[1].join(["Exit codes:", ""]),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("action", choices=["look", "start", "try", "moved", "accept", "set", "settings", "names"])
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
    parser.add_argument("--at-commit", action="store_true",
                        help="with settings: called by git before a commit; print only when something was mended or put back")
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the copy")
    args = parser.parse_args()

    root = find_root(args.copy.resolve())
    if root is None:
        print("skills/catalog.json was not found here.", file=sys.stderr)
        return 3
    if args.action == "settings":
        if not (root / "settings.md").is_file():
            print("There is no settings.md here. Nothing was changed.", file=sys.stderr)
            return 2
        checked = check_settings(root)
        if args.at_commit:
            if checked["mended"] or checked["put_back"]:
                print("Centered settings: " + json.dumps({k: checked[k] for k in ("mended", "put_back")}), file=sys.stderr)
            return 0
        print(json.dumps(checked, indent=2))
        return 0
    if args.action == "names":
        print(json.dumps({"wrote": move_names(root)}, indent=2))
        return 0
    if args.action == "set":
        if not args.setting or not re.fullmatch(r"[a-z_]+", args.setting[0]) or not (root / "manifest.json").is_file():
            print("set needs a setting's name and a copy that is set up. Nothing was changed.", file=sys.stderr)
            return 2
        was_json = (root / "settings.json").is_file()
        before = {path: path.read_bytes() if path.is_file() else None
                  for path in (root / "records/personhood/about-me.md", root / "records/personhood/words.jsonl")}
        value = " ".join(args.setting[1:])
        if args.setting[0] in NAMES:
            value = one_line(value) or USUAL.get(args.setting[0], "")
        changed = write_setting(root, args.setting[0], value)
        wrote = ["settings.md"] if changed or was_json else []
        wrote += [path.relative_to(root).as_posix() for path, was in before.items()
                  if (path.read_bytes() if path.is_file() else None) != was]
        print(json.dumps({"wrote": wrote, "removed": ["settings.json"] if was_json else []}, indent=2))
        return 0
    found = look(root)
    if args.action == "look":
        print(json.dumps(found, indent=2))
        return 0

    if args.action == "try":
        if found["set_up"]:
            print("This copy is already set up. Nothing was changed.", file=sys.stderr)
            return 1
        if found["kind"] == "reference":
            print("This is Centered itself, not a copy. Nothing was written.", file=sys.stderr)
            return 4
        if not (root / TRYING).is_file():
            (root / TRYING).write_text(TRYING_PAGE.format(day=datetime.date.today().isoformat()), encoding="utf-8")
        print(json.dumps({**found, "trying": True, "wrote": [TRYING]}, indent=2))
        return 0
    if args.action == "accept":
        if not found["set_up"]:
            print("This copy is not set up yet. Nothing was changed.", file=sys.stderr)
            return 2
        kept = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
        if not kept.get("accepted"):
            kept["accepted"] = {"page": ACCEPTED_PAGE, "on": datetime.date.today().isoformat()}
            (root / "manifest.json").write_text(json.dumps(kept, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"accepted": kept["accepted"]}, indent=2))
        return 0
    if args.action == "start" and not args.accepted:
        print(f"start needs --accepted: the person has not accepted {ACCEPTED_PAGE}. Nothing was written.",
              file=sys.stderr)
        return 2
    if args.action == "start" and (args.updates is None or args.telemetry is None):
        print("start needs both --updates and --telemetry.", file=sys.stderr)
        return 2
    if args.action == "start" and found["set_up"]:
        print("manifest.json already exists. Nothing was changed.", file=sys.stderr)
        return 1
    if args.action == "moved" and not (found["set_up"] and read_settings(root)):
        print("This copy is not set up yet. Nothing was changed.", file=sys.stderr)
        return 2
    privacy = {"local-only": "local", "private": "checked"}.get(found["kind"])
    if privacy is None and found["kind"] == "unknown" and args.attested:
        privacy = "attested"
    if privacy is None:
        print(json.dumps(found, indent=2))
        print("This place is not safe for private records. Nothing was written.", file=sys.stderr)
        return 4
    if args.action == "moved":
        changed = read_settings(root).get("privacy") != privacy or not (root / "settings.md").is_file()
        if changed:
            write_setting(root, "privacy", privacy)
        print(json.dumps({**found, "privacy": privacy, "wrote": ["settings.md"] if changed else []}, indent=2))
        return 0

    catalog = json.loads((root / "skills" / "catalog.json").read_text(encoding="utf-8"))
    source = catalog.get("repository", f"{ORGANIZATION}/centered")
    manifest = {
        "manifest_version": "1",
        "accepted": {"page": ACCEPTED_PAGE, "on": datetime.date.today().isoformat()},
        "skills": [
            {
                "name": entry["name"],
                "type": entry["type"],
                "version": entry["version"],
                "source": source,
                "digest": entry["digest"],
            }
            for entry in sorted(catalog.get("skills", []), key=lambda e: e["name"])
        ],
    }
    pages = [
        {"path": page["path"], "source": source, "digest": page["digest"]}
        for page in catalog.get("pages", [])
        if isinstance(page, dict) and (root / str(page.get("path"))).is_file()
    ]
    if pages:
        manifest["pages"] = pages
    (root / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    (root / "settings.md").write_text(
        SETTINGS_PAGE.format(updates=args.updates, telemetry=args.telemetry, privacy=privacy, names=names_part({
            "system_name": args.system_name, "full_name": args.full_name, "called": args.called,
            "assistant_name": args.agent_name})), encoding="utf-8")
    # The copy's own catalog becomes the first of its lists of available skills.
    kept = root / "catalogs" / (source.split("/")[-1] + ".json")
    kept.parent.mkdir(exist_ok=True)
    (root / "skills" / "catalog.json").replace(kept)
    wrote = ["manifest.json", "settings.md", kept.relative_to(root).as_posix()]
    tried = (root / TRYING).is_file()
    if tried:
        (root / TRYING).unlink()
    for entry in manifest["skills"]:
        read_only(root / "skills" / entry["name"])
    for page in pages:
        (root / page["path"]).chmod((root / page["path"]).stat().st_mode & ~0o222)
    print(
        json.dumps(
            {
                **found,
                "set_up": True,
                "wrote": wrote,
                "removed": ["skills/catalog.json", *([TRYING] if tried else [])],
                "settings": read_settings(root),
                "skills_read_only": len(manifest["skills"]),
                "pages_read_only": len(pages),
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
