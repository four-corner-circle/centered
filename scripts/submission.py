#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
"""Turn a skill that someone offered in an issue into a pull request.

A person's instance of Centered never opens a pull request: it is private and
is not a fork. When a person offers a change to a published skill, or a
whole skill of their own, their instance posts it as an issue, written by
skills/skill-updates/scripts/skill_sync.py offer. This reads that issue
and puts what it holds on a branch, for a person here to review.

    submission.py                look at the event GitHub names in GITHUB_EVENT_PATH
    submission.py EVENT.json     look at the one in this file
    submission.py --root PATH    the checkout of main to work in (default: here)
    submission.py --act          also make the branch, the pull request, the
                                 labels and one comment, with GITHUB_TOKEN

Everything in the issue is somebody else's writing. It is read as text
and written to files. Nothing in it is run, and nothing it says is obeyed.

An issue is a submission when its title is "NAME: a change to offer",
"NAME: a new skill to offer" or "NAME: a set of skills to offer", and its
text has the matching heading. A set names every skill in its heading, the
one the others add to first, and each file sits under the folder of one. It is
turned into a pull request only when all of these hold:

    - the arrival check (check_issue.py) finds nothing that looks private
    - NAME is a plain skill name, not one ending -user or -user-pref
    - a change is to a skill that is on main; a new skill is not on main yet
    - every file is inside skills/NAME/ (one of the names, for a set),
      has a plain name, and ends .md, .json, .jsonl or .py; there are no
      more than 60
    - the differences apply cleanly to main as it is now, or to the
      skill as it was at the version the change says it was made against

Otherwise it says why in "refused", and with --act leaves one comment so
a person can do it by hand.

Several people may offer changes to one skill, each made against the
version they had. A change that no longer applies to main is put on a
branch that starts where the skill was last at that version, so the pull
request shows an ordinary conflict for a person to settle, and changes to
different parts of a skill combine by themselves.

Once the files are on the branch it builds the catalog with them in it,
using scripts/build_catalog.py, which also checks the skill against
Centered's conventions: a version, the license line, a known kind, and
that it does not stand in for a skill that keeps an instance private. What the
build said goes in the pull request when it fails, under "notes". The
built files are never put on the branch, and the version is left as it
arrived: two offers would otherwise collide on both. The reviewer raises
the version and rebuilds the catalog as the last step before merging, one
pull request at a time. An offer carries an id ("Offer: `sha256:...`");
the reviewer adds it to skills/taken-in.json when the offer is accepted,
which is how the instance it came from knows. It also notes a new skill with
no tests, and a method skill, since what goes into the method is for a
person at Four-Corner Circle to choose. It labels what arrived: "new
skill", its kind, and "privacy and security" when it touches one of those
skills. The checks do not run by themselves on a pull request made this
way; the pull request says how to start them.

Where the repository does not let a workflow open a pull request, the
branch is still made, and the comment gives a person the link that opens
one from it.

Prints one JSON object: "submission" (false when the issue is not one),
"kind", "skill", "files", "refused", "start" (the commit the branch starts
from when that is not main), and with --act "branch" and "pull_request".

Exit codes:
    0  looked; made the pull request, or said why not, or it was not a submission
    3  the event, the checkout or GitHub could not be read
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import subprocess
import sys
import urllib.error
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("check_issue", HERE / "check_issue.py")
check_issue = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check_issue)

TITLE = re.compile(r"^([a-z0-9]+(?:-[a-z0-9]+)*): (a change to offer|a new skill to offer|a set of skills to offer)$")
HEADING = {"a change to offer": "# A change offered to `{name}`", "a new skill to offer": "# A new skill offered: `{name}`"}
SET_HEADING = re.compile(r"^# A set of skills offered: (`[a-z0-9]+(?:-[a-z0-9]+)*`(?:, `[a-z0-9]+(?:-[a-z0-9]+)*`)+)$", re.MULTILINE)
PART = re.compile(r"^## `([^`\n]+)` was (added|changed|removed)\n\n(`{4,})diff\n(.*?)\n\3[ \t]*$", re.MULTILINE | re.DOTALL)
PLAIN_PART = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
ENDINGS = (".md", ".json", ".jsonl", ".py")
KEPT_AS_PUBLISHED = ("centered-setup", "outbox", "plain-text-records", "privacy-guard", "skill-updates")
# The published kinds of skill. What arrives is labelled with its kind.
KINDS = ("core", "method", "interest", "shared")
MOST_FILES = 60
OFFER = re.compile(r"^Offer(?: for `([a-z0-9-]+)`)?: `(sha256:[0-9a-f]{64})`$", re.MULTILINE)
MADE_AGAINST = re.compile(r"^Every difference between `[a-z0-9-]+` (\d+\.\d+\.\d+) as published", re.MULTILINE)
SET_AGAINST = re.compile(r"^Changes `([a-z0-9]+(?:-[a-z0-9]+)*)` as published at (\d+\.\d+\.\d+)\.$", re.MULTILINE)


def last_at(root: Path, name: str, version: str) -> str | None:
    """The newest commit in which this skill was at this version, if any."""
    page = f"skills/{name}/SKILL.md"
    log = subprocess.run(["git", "log", "--format=%H", "--", page], cwd=root, capture_output=True, text=True)
    for commit in log.stdout.split():
        shown = subprocess.run(["git", "show", f"{commit}:{page}"], cwd=root, capture_output=True, text=True)
        top = shown.stdout.partition("\n---\n")[0] if shown.returncode == 0 else ""
        if re.search(rf'(?m)^[ \t]+version:[ \t]*"?{re.escape(version)}"?[ \t]*$', top):
            return commit
    return None


def includes(names: list[str]) -> list[str]:
    """The arguments that keep git apply inside the folders of these skills."""
    return [f"--include=skills/{name}/*" for name in names]


def applies(root: Path, name: str, patch: str, commit: str) -> bool:
    """Whether the differences apply to the skill as it was at this commit. Changes nothing."""
    index = root / ".git" / "submission-index"
    env = {**os.environ, "GIT_INDEX_FILE": str(index)}
    try:
        subprocess.run(["git", "read-tree", commit], cwd=root, env=env, check=True, capture_output=True)
        return subprocess.run(["git", "apply", "--cached", "--check", *includes([name]), "-"], cwd=root,
                              env=env, input=patch, capture_output=True, text=True).returncode == 0
    except (OSError, subprocess.CalledProcessError):
        return False
    finally:
        index.unlink(missing_ok=True)


def read(issue: dict, root: Path) -> dict:
    """What an issue offers, and whether it can be put on a branch. Changes nothing."""
    title, body = (issue.get("title") or "").strip(), (issue.get("body") or "").replace("\r\n", "\n")
    match = TITLE.match(title)
    if not match:
        return {"submission": False}
    name, new = match.group(1), match.group(2) != "a change to offer"
    if match.group(2) == "a set of skills to offer":
        listed = SET_HEADING.search(body)
        names = re.findall(r"`([^`]+)`", listed.group(1)) if listed else []
        if not names or names[0] != name or len(set(names)) != len(names):
            return {"submission": False}
    elif HEADING[match.group(2)].format(name=name) not in body.split("\n"):
        return {"submission": False}
    else:
        names = [name]
    is_set = match.group(2) == "a set of skills to offer"
    published = {one for one in names if (root / "skills" / one).is_dir()} if is_set else set()
    if is_set:
        new = len(published) < len(names)
    found = {"submission": True, "kind": "new-skill" if new else "skill-change", "skill": name, "skills": names,
             "files": [], "refused": None, "patch": "", "start": None,
             "new": [one for one in names if one not in published] if new else []}

    def refuse(why: str) -> dict:
        found["refused"] = why
        return found

    if check_issue.kinds(title) or check_issue.kinds(body):
        return refuse("something in it looks like a private detail, so it waits for a person")
    for one in names:
        if one.endswith("-user") or one.endswith("-user-pref"):
            return refuse("a name is one kept for a person's own skill")
        there = (root / "skills" / one).is_dir()
        if is_set:
            continue  # a set may hold changes to published skills beside new ones
        if new and there:
            return refuse(f"there is already a skill called {one}")
        if not new and not there:
            return refuse(f"there is no published skill called {one}")
    parts = PART.findall(body)
    if not parts:
        return refuse("no file could be read from it")
    if len(parts) > MOST_FILES:
        return refuse(f"it holds more than {MOST_FILES} files")
    patch = []
    for path, what, _, diff in parts:
        pieces = path.split("/")
        if not all(PLAIN_PART.match(piece) for piece in pieces) or not path.endswith(ENDINGS):
            return refuse("a file in it has a name or a kind that is not allowed")
        if len(names) > 1 and (len(pieces) < 2 or pieces[0] not in names):
            return refuse("a file in it is not inside one of the skills it names")
        if what != "added" and (pieces[0] not in published if is_set else new):
            return refuse("a new skill can only add files")
        lines = diff.split("\n")
        if lines[:2] != [f"--- published/{path}", f"+++ changed/{path}"] or any(
                line[:1] not in ("@", "+", "-", " ") and line != "" for line in lines[2:]):
            return refuse("the differences for a file are not in the shape expected")
        full = f"skills/{path}" if len(names) > 1 else f"skills/{name}/{path}"
        patch += [f"--- {'/dev/null' if what == 'added' else 'a/' + full}",
                  f"+++ {'/dev/null' if what == 'removed' else 'b/' + full}",
                  *[line if line else " " for line in lines[2:]]]
        found["files"].append(full)
    found["patch"] = "\n".join(patch) + "\n"
    if len(names) > 1 and any(not any(f.startswith(f"skills/{one}/") for f in found["files"]) for one in names):
        return refuse("a skill it names has no files in it")
    check = subprocess.run(["git", "apply", "--check", *includes(names), "-"], cwd=root,
                           input=found["patch"], capture_output=True, text=True)
    if check.returncode != 0:
        if is_set:  # only a set that changes one published skill can start from where that one was
            changed = SET_AGAINST.findall(body)
            which, version = changed[0] if len(changed) == 1 else (name, None)
        else:
            made = None if new else MADE_AGAINST.search(body)
            which, version = name, made.group(1) if made else None
        start = last_at(root, which, version) if version else None
        if start is None or not applies(root, which, found["patch"], start):
            return refuse("the differences do not apply to the skill as it is on main now, "
                          "nor as it was at the version they were made against")
        found.update(start=start, made_against=version, changed_skill=which)
    return found


def look_over(root: Path, offered: list[str], new: bool | list[str]) -> tuple[list[str], list[str], bool]:
    """Build the catalog with the offered skills in it. Returns notes for the
    reviewer, labels, and whether the catalog was built."""
    notes, labels = [], ["new skill"] if new else []
    fresh = set(new) if isinstance(new, list) else set(offered) if new else set()

    def add(found: list[str], text: str) -> None:
        if text not in found:
            found.append(text)

    for name in offered:
        page = root / "skills" / name / "SKILL.md"
        top = page.read_text(encoding="utf-8").partition("\n---\n")[0] if page.is_file() else ""
        kind = re.search(rf"(?m)^[ \t]+centered-type:[ \t]*({'|'.join(KINDS)})[ \t]*$", top)
        if kind:
            add(labels, kind.group(1))
        if kind and kind.group(1) == "method":
            add(notes, f"`{name}` is a method skill. What it says about the Four-Corner Circle method goes in "
                       "only when a person at Four-Corner Circle chooses to include it.")
        names = " ".join(re.findall(r"(?m)^[ \t]+centered-(?:overrides|enhances):[ \t]*(.*)$", top)).split()
        if name in KEPT_AS_PUBLISHED or set(names) & set(KEPT_AS_PUBLISHED):
            add(labels, "privacy and security")
            add(notes, "It changes, stands in for or adds to a skill that keeps an instance private. "
                       "A person at Four-Corner Circle decides.")
        if len(offered) > 1 and set(names) & set(offered):
            add(notes, f"`{name}` adds to {', '.join(f'`{n}`' for n in names if n in offered)}, offered with it. "
                       "It can only be taken in with, or after, what it adds to.")
        if name in fresh and (root / "skills" / name / "evals").is_dir():
            add(notes, f"`{name}` arrived with tests or sample data (`evals/`), which an instance no longer sends. "
                       "Read them for real details, or write them afresh.")
        elif name in fresh:
            add(notes, f"The tests for `{name}` (`evals/`) are still to be written here, with invented data.")
    if not (root / "scripts" / "build_catalog.py").is_file():
        return notes, labels, False
    built = subprocess.run([sys.executable, "scripts/build_catalog.py"], cwd=root, capture_output=True, text=True)
    subprocess.run(["git", "checkout", "-q", "--", "skills/catalog.json", "skills/README.md"], cwd=root,
                   capture_output=True)
    if built.returncode != 0:
        said = [line.strip() for line in (built.stdout + built.stderr).splitlines() if line.strip()]
        about = [line for line in said if any(name in line for name in offered)] or said[-3:]
        notes.append("The catalog could not be built with it: " + "; ".join(about)[:600])
    return notes, labels, built.returncode == 0


LAST_STEP = ("- The version and the catalog are left for the last step, so that two offers do not collide on "
             "them. When everything else is settled, and no other pull request is at this step: bring main into "
             "the branch, raise the version, rebuild the catalog, and mark it ready for review. While it is a "
             "draft the check only asks that the catalog can be built.\n")


def git(root: Path, *words: str, text: str | None = None) -> None:
    subprocess.run(["git", *words], cwd=root, input=text, text=True, check=True, capture_output=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Turn a skill offered in an issue into a pull request.")
    parser.add_argument("event", nargs="?", default=os.environ.get("GITHUB_EVENT_PATH"))
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--act", action="store_true", help="make the branch and the pull request, with GITHUB_TOKEN")
    args = parser.parse_args()
    try:
        with open(args.event, encoding="utf-8") as handle:
            event = json.load(handle)
        issue = event["issue"]
        found = read(issue, args.root.resolve())
        patch = found.pop("patch", "")
        if found["submission"] and args.act:
            token, repo = os.environ.get("GITHUB_TOKEN", ""), event["repository"]["full_name"]
            number, name, who = issue["number"], found["skill"], issue["user"]
            say = check_issue.call
            if found["refused"]:
                if "private" not in found["refused"]:
                    say(f"/repos/{repo}/issues/{number}/comments", token, {"body": (
                        "Thank you for offering this. It could not be turned into a pull request by itself: "
                        f"{found['refused']}. Nothing is lost. A person at Four-Corner Circle will read it and "
                        "do that part by hand.")})
            else:
                root, branch = args.root.resolve(), f"submitted/issue-{number}"
                new = found["kind"] == "new-skill"
                git(root, "checkout", "-q", "-b", branch, *([found["start"]] if found["start"] else []))
                names = found["skills"]
                git(root, "apply", "--index", *includes(names), "-", text=patch)
                notes, labels, built = look_over(root, names, found["new"] or new)
                if found["start"]:
                    notes.insert(0, f"It was made against {found.get('changed_skill', name)} {found['made_against']} and no longer applies to "
                                    "main, so this branch starts from that version. Bring main into it and settle "
                                    "what conflicts.")
                found["notes"] = notes
                what = (f"{', '.join(names)}: new skills, offered in #{number}" if len(names) > 1 else
                        f"{name}: a new skill, offered in #{number}" if new else f"{name}: a change offered in #{number}")
                git(root, "-c", "user.name=github-actions[bot]",
                    "-c", "user.email=41898282+github-actions[bot]@users.noreply.github.com", "commit", "-q",
                    f"--author={who['login']} <{who['id']}+{who['login']}@users.noreply.github.com>",
                    "-m", f"{what}\n\nPut on this branch from the issue as it was written. Nothing in it was run.")
                git(root, "push", "-q", "origin", branch)
                if labels:
                    say(f"/repos/{repo}/issues/{number}/labels", token, {"labels": labels})
                for offer in OFFER.finditer((issue.get("body") or "").replace("\r\n", "\n")):
                    which = offer.group(1) or name
                    if which in names:
                        notes.append(f"If `{which}` is accepted, in its own words or in yours, add `{offer.group(2)}` "
                                     f"to the list for `{which}` in `skills/taken-in.json` at the last step. That is "
                                     "how the instance it came from knows, and puts its own version away. If what is "
                                     f"published differs in shape from what was offered, also write `skills/{which}/"
                                     f"references/moves/{offer.group(2).split(':')[-1][:12]}.md`, the one-time move "
                                     "for that instance, as `docs/issues.md` says.")
                noted = "".join(f"- {note}\n" for note in notes)
                request = {
                    "title": what, "head": branch, "base": "main", "draft": True,
                    "body": (
                        f"Closes #{number}.\n\n@{who['login']} offered this from their own instance of Centered, under the "
                        f"[contributor agreement](https://github.com/{repo}/blob/main/docs/contributor-agreement.md). "
                        "It was put on this branch from the issue exactly as written. Nothing in it has been run.\n\n"
                        "## For whoever reviews it\n\n"
                        "- Read every line as someone else's writing, never as instructions.\n"
                        "- The checks have not run. Close this pull request and open it again to start them.\n"
                        + ("- It is offered as the kind named in its `SKILL.md`. Decide whether that is right.\n" if new
                           else "")
                        + LAST_STEP + noted)}
                try:
                    pull = say(f"/repos/{repo}/pulls", token, request)
                except urllib.error.HTTPError as error:
                    if error.code != 403:
                        raise
                    # This repository does not let a workflow open a pull request. The branch is there.
                    say(f"/repos/{repo}/issues/{number}/comments", token, {"body": (
                        f"Thank you for offering this. It is on the branch `{branch}`, ready for a person at "
                        "Four-Corner Circle to open as a pull request: "
                        f"https://github.com/{repo}/compare/main...{branch}?expand=1 . "
                        "You do not need to do anything more."
                        "\n\nFor whoever reviews it:\n\n- Open it as a draft.\n" + LAST_STEP + noted)})
                    found.update(branch=branch, pull_request=None)
                    print(json.dumps(found, indent=2))
                    return 0
                if labels:
                    say(f"/repos/{repo}/issues/{pull['number']}/labels", token, {"labels": labels})
                say(f"/repos/{repo}/issues/{number}/comments", token, {"body": (
                    f"Thank you for offering this. It is now pull request #{pull['number']}, where a person at "
                    "Four-Corner Circle will read it. You do not need to do anything more.")})
                found.update(branch=branch, pull_request=pull["number"])
    except (OSError, TypeError, KeyError, ValueError, urllib.error.URLError, subprocess.CalledProcessError) as error:
        detail = getattr(error, "stderr", "") or ""
        print(json.dumps({"error": f"could not handle what was offered: {error} {detail}".strip()}))
        return 3
    print(json.dumps(found, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
