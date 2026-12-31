#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
#
"""Check the setup interview: the page that holds it, and how the setup
script walks it, in instances made up for the purpose.

    check_interview.py [--github]

Setup asks a person a few things, and what it says and what becomes of each
answer is held on one page, skills/centered-setup/assets/interview.json. The
setup script reads it: "ask" prints one step at a time, and "start" writes the
instance's files. An assistant that cannot run the script reads the same page.

The page. Every question the script takes an answer for is there once, with
the option that holds its answer, the question as the settings page has it,
what to say, a second wording, and either a usual answer, which is the one
the script uses elsewhere, or leave to be left out, never both. The
questions with no usual come first, and what is said for one that has a
usual says what the usual is. The welcome, with the terms, asks nothing, what
is said for a question asks that question and no other, and what is said
about a place for what they tell asks one thing. Every option a reply adds is
one the script takes.

The walk, in a folder beside the plugin, in a repository the person named
and in one that has Centered's own name:

- the welcome comes first, with what the person is accepting, by itself,
  whatever kind of place this is;
- agreeing settles no question: the first is asked next, and "start" with
  nothing but agreement writes nothing;
- the questions come one at a time, in the page's order, each asked once,
  and one already answered is not asked;
- what is said ends with the question: the opening, and the hint that
  there is a usual for the rest, come before it;
- "the usual for the rest" takes the usual only where there is one, and a
  question with none is still asked;
- a question is settled by its answer, by its usual, or by being left out
  where it may be, and in no other way: anything else is refused;
- the usual for the rest gives way to an answer the person gives after it;
- a reply that does not settle a step gets its second wording, once, and
  every reply to that ends the asking;
- an instance named by the person is offered that name and told what it is
  called otherwise, and "the usual for the rest" never settles it;
- nothing is written by "ask", ever, nor by "start" while a question is open;
- with every question settled, "start" writes what was answered, and nothing
  that was not.

The hand-over. What setup says at the end is on the same page, under
hand_over: every sentence, with the facts it is said under, in the order
they are said. The "hand-over" action prints those words and holds none of
its own.

- the facts on the page are the ones the script goes by, and every line is
  said under facts the script has;
- the sentences the skill chose stand on the page word for word;
- no line holds an exclamation mark, one of git's words, or a place the
  page does not say how to fill;
- whatever the facts are, the words begin with the one line that says it
  is set up, say either how to talk to it or what is already kept, never
  both, and never hold two lines for one thing;
- where the records are is said with how to come back to them, and to ask
  before another device, and none of it is said while what was saved has
  gone nowhere from a machine that is not the person's;
- in instances made up for the purpose, the script prints the page's lines
  for what is true there, and nothing else: the names, the choices, a
  checkup, what was already kept, where the instance is kept, the folder to
  open, and what "start" found;
- a few words given by the assistant are held to a few plain words, from
  its own side, and something is said to be kept only once it is;
- it writes nothing, refuses an instance that is not set up, and prints the
  same words when run again.

The folder, beside the plugin. The instance is made in one hidden folder,
.centered, at the top of the repository the folder is in. What an app or an
editor keeps for a folder it has opened (.claude, .vscode, .idea and the
like) is not counted as something else of the person's. Where the folder
holds something else, its name is not offered as what to call the system, the
last step asks whether the instance goes there, and nothing is written until
the person has said so. Either way, what was there is left as it was, none of
it is committed, and the hand-over says that it is as it was.

The place, which is asked about last. With every question settled, in folders
made up for each kind of place, with a stand-in for what GitHub says of them:

- in no repository, looking round or not, in a public one, and in Centered
  itself or a fork of it, whoever vouches for that, the person is offered a
  new one named after what they called the system, or one they have;
- where nobody can tell whether the repository is private, they are asked,
  and where an organization owns it or it holds other things, whether the
  instance goes there: what is said names who could read it;
- the words are the page's, with every name and the link filled in, and a
  reply that settles nothing gets its second wording, once;
- in another repository nothing they answered is asked again, "the usual for
  the rest" among it, and what they said of the first one, that it is
  private or that the instance goes there, is not taken for it;
- the name for a new one is one that GitHub takes, and never the name of the
  repository here, and the person's own record has their name in the same
  letters;
- GitHub is asked before the terms, before the first question and once every
  question is settled, and not in between;
- "ask" writes nothing, nor does "start" while the place is open.

The settings page. One that an earlier version wrote keeps its sentences: the
check of the page changes none of them, and knows the line that says how much
to tell of updates. Only when asked for today's words does the script write
today's sentences, with every answer as it was, and it lists each line that
is gone, one of the person's own among them. An answer that someone typed with
a capital or behind a dash is taken for what it is, and what else stood on the
line stays, on one of its own. A sentence that only begins like an answer is
left as it is. A yes to sending something with words behind it is none, and
none is put back where the person has written something else. A name that was
taken off the page on a website, or changed there, goes from the person's own
record too, also where the page was saved there more than once, or was looked
at in between; one that only the record ever had stays, and so does everything
where the history does not tell what a skill last saved.

Exit codes: 0 when all is well, 1 when something is not.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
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
SETUP = TOP / "skills" / "centered-setup"
PAGE = SETUP / "assets" / "interview.json"
# The one folder, at the top of a person's repository, that holds their instance.
C = ".centered"
# Where a person can read the whole of the terms.
TERMS = "https://centered.fourcornercircle.com/docs/at-your-own-risk.html"
# What a made-up person answers to each question.
GIVEN = {"called": "Rowan", "full_name": "Rowan E. Hale", "system_name": "Harbor", "assistant_name": "Sol",
         "updates": "off", "telemetry": "on"}
faults: list[str] = []


def fault(text: str) -> None:
    faults.append(text)


def load(path: Path):
    spec = importlib.util.spec_from_file_location("centered_setup_instance", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules["centered_setup_instance"] = module
    spec.loader.exec_module(module)
    return module


def run(script: Path, folder: Path, *words: str) -> tuple[int, dict, str]:
    """Run the setup script in a folder: its exit code, what it printed as
    JSON when it printed any, and what it said besides."""
    done = subprocess.run([sys.executable, str(script), *words], cwd=folder, capture_output=True, text=True,
                          encoding="utf-8")
    try:
        printed = json.loads(done.stdout)
    except ValueError:
        printed = {}
    return done.returncode, printed if isinstance(printed, dict) else {}, done.stderr.strip()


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


# What the stand-in for GitHub says of a repository, as GitHub says it, and the stand-in itself: it answers for each
# name what is written in a page of that name, and notes what it was asked.
PRIVATE = {"private": True, "fork": False, "owner": {"type": "User"}}
SHARED = {"private": True, "fork": False, "owner": {"type": "Organization"}}
PUBLIC = {"private": False, "fork": False}
FORK = {"private": False, "fork": True, "parent": {"full_name": "four-corner-circle/centered"}}
STAND_IN = """#!/bin/sh
echo "$2" >> 'BASE/asked-of-github'
exec cat 'BASE/github-says/'"${2##*/}" 2>/dev/null
"""


def on_github(base: Path, name: str, says: dict | None) -> Path:
    """An empty folder in a repository of its own on GitHub, under this name,
    of which GitHub says this, or nothing. Nothing outside this machine is
    asked. Called again for the same name, only what GitHub says changes."""
    answers = base / "github-says"
    answers.mkdir(exist_ok=True)
    if says:
        (answers / name).write_text(json.dumps(says), encoding="utf-8")
    folder = base / "on-github" / name
    if not folder.is_dir():
        folder.mkdir(parents=True)
        git(folder, "init", "-q", "-b", "main")
        git(folder, "remote", "add", "origin", f"https://github.com/made_up/{name}.git")
    return folder


def answered(page: dict, **others: str) -> list[str]:
    """The terms agreed to and every question answered, as the options ask takes."""
    return ["--accepted", *(word for question in page["questions"]
                            for word in (question["option"], others.get(question["name"], GIVEN[question["name"]])))]


def welcomed(page: dict) -> str:
    """What the first step says: the welcome, what they would be accepting, and the two ways in."""
    return "\n\n".join(page["terms"][key] for key in ("welcome", "say", "ways_in"))


def settled_so_far(step: dict) -> list[str]:
    """What is settled, as a step printed it for the next one."""
    return shlex.split(step.get("so_far", ""))


def asked_about(shape: str, page: dict, code: int, step: dict, state: str, name: str, new: str,
                unclear: bool = False) -> None:
    """Whether a step asks about a place as the page has it for that kind of
    place, read here by hand: name is the repository's, and new the name for
    a new one."""
    part = page["place"]
    link = f"https://github.com/new?name={new}&visibility=private"
    own = part[state] if state in part else part["new"]
    first = "" if state in part else f"{part['start']} " + (
        f"{part['not_here'][state]} " if state in part["not_here"] else "")
    replies = [*own["replies"], *part["any_reply"]]
    if state == "public":
        replies.insert(len(own["replies"]) - 1, part["public_reply"])
    if unclear:
        said = {"say": own["again"]}
        replies = [*(reply for reply in replies if reply.get("add") != "--unclear"), part["after_again"]]
    else:
        said = {"before": own["before"], "say": first + own["say"], **(
            {"say_if_you_cannot": f"{first}{own['cannot']}\n\n{own['or_yours']}"} if first else {})}
    wanted = {"step": "place", "place": state, **said, "if_you_cannot": part["new"]["cannot"],
              "new": {"name": new, "link": link}, "if_asked": part["if_asked"], "left": 0}
    for key, value in wanted.items():
        if isinstance(value, str):
            value = value.replace("{name}", name).replace("{new}", new).replace("{link}", link)
        if code != 0 or step.get(key) != value:
            fault(f"{shape}: the place is not asked about as the page words it: {key} is {str(step.get(key))[:200]!r}")
            return
    printed = step.get("replies", [])
    if {*step} != {*wanted, "replies", "so_far"} or re.search(r"\{[a-z]+\}", json.dumps(printed)) \
            or [reply.get("they") for reply in printed] != [reply["they"] for reply in replies]:
        fault(f"{shape}: the replies are not the page's for this kind of place, or something is printed besides")


def check_page(page: dict, setup) -> None:
    for key in ("by_hand", "terms", "opening", "opening_before_a_place", "usual_hint", "no_usual", "questions",
                "any_question", "after_again", "place", "ready"):
        if not page.get(key):
            fault(f"the page has no {key}")
    questions = page.get("questions") or []
    names = [question.get("name") for question in questions]
    if sorted(names) != sorted(setup.ANSWERS):
        fault(f"the page's questions are {names}; the script takes answers for {sorted(setup.ANSWERS)}")
    settings = setup.SETTINGS_PAGE + setup.NAMES_PART + setup.UPDATES_PART
    asks = [str(question.get("asks", "")) for question in questions]
    has_usual = ["usual" in question for question in questions]
    if has_usual != sorted(has_usual):
        fault("a question with no usual comes after one that has one, so the hint about the rest would not be true")
    for question in questions:
        name = question.get("name")
        for key in ("option", "asks", "say", "again", "replies", "if_asked"):
            if not question.get(key):
                fault(f"{name}: the page gives it no {key}")
        if ("usual" in question) == bool(question.get("may_skip")):
            fault(f"{name}: a question has a usual answer or may be left out, one or the other")
        if "usual" in question and question["usual"] != setup.USUAL.get(name):
            fault(f"{name}: the page's usual is {question['usual']!r}; the script's is {setup.USUAL.get(name)!r}")
        if f"## {question.get('asks')}\n" not in settings:
            fault(f"{name}: the settings page has no heading '{question.get('asks')}', the question as it was asked")
        for key in ("say", "say_when_named"):
            said = str(question.get(key, ""))
            if said and (not said.startswith(str(question.get("asks"))) or any(other in said for other in asks
                                                                               if other != question.get("asks"))):
                fault(f"{name}: {key} asks its own question first, and no other")
            if said and "usual" in question \
                    and ("Usually" if name in setup.CHOICES else str(question["usual"])) not in said:
                fault(f"{name}: {key} does not say what the usual is, so it could be taken unheard")
        if question.get("asked_when_named") and not ("usual" in question and all(
                question.get(key) for key in ("say_when_named", "again_when_named", "replies_when_named"))):
            fault(f"{name}: a question always asked in an instance the person named has a usual, and words for that instance")
    terms = page.get("terms") or {}
    told = " ".join(str(terms.get(key, "")) for key in ("welcome", "say", "ways_in", "ways_in_when_trying"))
    if "?" in told or any(ask in told for ask in asks):
        fault("what is said for the terms asks something: it is said by itself")
    if '"I agree"' not in str(terms.get("ways_in")) or '"I agree"' not in str(terms.get("ways_in_when_trying")):
        fault("the ways in do not say that \"I agree\" is how to agree")
    if TERMS not in str(terms.get("say")):
        fault(f"what is said for the terms does not name {TERMS}, the whole of them")
    place = page.get("place") or {}
    for name in ("new", "unseen", "shared", "beside"):
        if any(str((place.get(name) or {}).get(key)).count("?") != 1 for key in ("say", "again")):
            fault(f"a place for what they tell, {name}: each wording asks one thing")
    for name, words in (("unseen", "could be seen by anyone"), ("shared", "other people in it may be able to open it"),
                        ("beside", "if only you can open this one")):
        if words not in str((place.get(name) or {}).get("say")):
            fault(f"a place for what they tell, {name}: it is not said who could read it there")
    new = place.get("new") or {}
    if "?" in f"{place.get('start')} {place.get('not_here')} {new.get('cannot')} {new.get('or_yours')}" \
            or "{link}" not in str(new.get("cannot")):
        fault("a place for what they tell: something is asked before the question, or where the assistant cannot make "
              "a new one, or they are not given the link then")
    if any('"just let me try it"' not in str(said) for said in (terms.get("ways_in"), place.get("any_reply"))):
        fault("looking round first is not taken up in the same words everywhere")


# The sentences the skill chose, which the page holds word for word.
CHOSEN = {
    "set_up": "You're set up, {called}: {choices}.",
    "just_talk": "From here you just talk. Say something like \"had lunch with Sam, she's moving in March\" and "
                 "it's kept.",
    "kept": "And I've got {kept}.",
    "checkup_daily": "I'll also look things over by myself once a day.",
    "away_here": "One thing to know: 4C² Centered is made and tested with a private repository on GitHub. Keeping "
                 "your records only on this computer works, but it isn't something 4C² Centered allows for as it changes, so it "
                 "could stop working at any point. I can put it in a private repository on GitHub whenever you like.",
    "repository": "Your records are kept in your private repository \"{repository}\" on GitHub.",
    "next_time": "Next time, start a conversation with it, or tell me its name, and I'll pick up where we left off.",
    **dict.fromkeys(("next_time_folder", "next_time_folder_on_computer"),
                    "Next time, start our conversation in that folder, and I'll pick up where we left off."),
    "next_time_beside": "Next time, start a conversation with \"{repository}\", or tell me that name, and I'll pick up "
                        "where we left off.",
    **dict.fromkeys(("next_time_folder_beside", "next_time_folder_beside_on_computer"),
                    "Next time, start our conversation in \"{folder}\", and I'll pick up where we left off."),
    **dict.fromkeys(("another_device", "another_device_on_computer"),
                    "If you'd like me on another device too, ask me how first."),
    "updates_with_the_plugin": "Centered's updates come with the plugin, so whether they arrive by themselves is "
                               "set in your app's settings for plugins.",
}
CHOSEN_CHOICES = ["no summary goes back to the people who make 4C² Centered",
                  "a short summary may go back to the people who make 4C² Centered"]
# Lines that say one thing in more than one way: how many of each may be said at once, at least and at most.
WHERE_KEPT = ("repository", "folder", "folder_on_computer")
NEXT_TIME = ("next_time", "next_time_beside", "next_time_folder", "next_time_folder_beside",
             "next_time_folder_on_computer", "next_time_folder_beside_on_computer")
ANOTHER_DEVICE = ("another_device", "another_device_on_computer")
FAMILIES = {
    ("set_up", "set_up_no_name"): (1, 1),
    ("names", "names_system", "names_assistant", "names_usual"): (1, 1),
    ("samples_gone",): (0, 1),
    ("records_kept",): (0, 1),
    ("just_talk", "just_talk_other_name", "kept"): (1, 1),
    ("checkup_daily", "checkup_weekly", "checkup_monthly"): (0, 1),
    ("updates_with_the_plugin",): (0, 1),
    ("no_commands",): (0, 1),
    ("not_saved", "not_saved_by_hand"): (0, 1),
    ("away_here", "away_elsewhere", "away_here_by_hand", "away_elsewhere_by_hand"): (0, 1),
    WHERE_KEPT: (0, 1),
    ("beside",): (0, 1),
    ("on_this_computer",): (0, 1),
    NEXT_TIME: (0, 1),
    ANOTHER_DEVICE: (0, 1),
    ("keep_what_was_said",): (0, 1),
}
GITS_WORDS = ("git", "commit", "commits", "committed", "push", "pushed", "pull", "pulled", "branch", "branches",
              "merge", "merged", "clone", "fetch", "rebase", "remote")
FILLED = {"{called}": "Rowan", "{system_name}": "Harbor", "{assistant_name}": "Sol", "{kept}": "Maya's birthday",
          "{repository}": "my-harbor", "{folder}": "my-harbor", "{folder_in}": "your home folder"}


def by_the_page(part: dict, facts: dict, fills: dict) -> tuple[str, list[str]]:
    """The hand-over read by hand, as by_hand has it: every line whose when
    holds, in the page's order, with its places filled, the lines of one
    paragraph joined with a space and paragraphs with an empty line."""
    def holds_here(when: dict) -> bool:
        return all(facts[name] in (value if isinstance(value, list) else [value]) for name, value in when.items())

    choices = ", ".join(each["say"] for each in part["choices"] if holds_here(each["when"]))
    paragraphs: dict[int, list[str]] = {}
    said = []
    for line in part["lines"]:
        if holds_here(line["when"]):
            text = line["say"].replace("{choices}", choices)
            for place, words in fills.items():
                text = text.replace(place, words)
            paragraphs.setdefault(line["paragraph"], []).append(text)
            said.append(line["name"])
    return "\n\n".join(" ".join(paragraphs[number]) for number in sorted(paragraphs)), said


def states(setup):
    """Every way the facts can stand together."""
    names = sorted(setup.FACTS)
    import itertools
    for values in itertools.product(*(setup.FACTS[name] for name in names)):
        yield dict(zip(names, values))


def check_hand_over(page: dict, setup) -> None:
    part = page.get("hand_over")
    if not isinstance(part, dict) or not all(part.get(key) for key in ("about", "facts", "fill", "choices", "lines",
                                                                       "then", "then_with_a_question")):
        fault("the page has no hand_over, or it lacks its facts, fill, choices, lines or what to do then")
        return
    if sorted(part["facts"]) != sorted(setup.FACTS):
        fault(f"hand_over: the page's facts and the script's differ: "
              f"{sorted(set(part['facts']) ^ set(setup.FACTS))}")
        return
    lines = part["lines"]
    names = [line.get("name") for line in lines]
    if len(set(names)) != len(names):
        fault("hand_over: two lines have one name")
    in_families = [name for family in FAMILIES for name in family]
    if sorted(in_families) != sorted(names):
        fault(f"hand_over: the lines on the page are not the ones this check knows how many of to expect: "
              f"{sorted(set(in_families) ^ set(names))}")
        return
    if [line["paragraph"] for line in lines] != sorted(line["paragraph"] for line in lines):
        fault("hand_over: the lines are not in the order of their paragraphs")
    used = set()
    for line in [*lines, *part["choices"]]:
        label = line.get("name") or line.get("say")
        said = str(line.get("say", ""))
        if not said or not isinstance(line.get("when"), dict) or (line in lines and not line["when"]):
            fault(f"hand_over, {label}: a line has what to say and the facts it is said under")
            continue
        for name, value in line["when"].items():
            allowed = setup.FACTS.get(name, ())
            if name not in setup.FACTS or any(each not in allowed for each in (value if isinstance(value, list)
                                                                              else [value])):
                fault(f"hand_over, {label}: it is said under {name} being {value!r}, which the script never finds")
        places = set(re.findall(r"\{[a-z_]+\}", said))
        used |= places
        if places - set(part["fill"]):
            fault(f"hand_over, {label}: the page does not say how to fill {sorted(places - set(part['fill']))}")
        words = set(re.findall(r"[a-z]+", said.lower()))
        if "!" in said or words & set(GITS_WORDS) or "us" "er" in words:
            fault(f"hand_over, {label}: it holds an exclamation mark, one of git's words, or a word for the person "
                  "that Centered never says")
        if line in lines and said[-1] not in ".?":
            fault(f"hand_over, {label}: a line is a whole sentence or more, and ends as one")
    if used != set(part["fill"]):
        fault(f"hand_over: fill names places no line has: {sorted(set(part['fill']) - used)}")
    by_name = {line["name"]: line for line in lines}
    for name, said in CHOSEN.items():
        if by_name[name]["say"] != said:
            fault(f"hand_over, {name}: the sentence the skill chose is not on the page word for word")
    updates = " ".join((TOP / "skills" / "skill-updates" / "SKILL.md").read_text(encoding="utf-8")
                       .replace("\n> ", " ").split())
    if CHOSEN["updates_with_the_plugin"] not in updates:
        fault("hand_over: what is said of updates is not what skill-updates has for it")
    if [each["say"] for each in part["choices"] if each["say"] in CHOSEN_CHOICES] != CHOSEN_CHOICES:
        fault("hand_over: the choices do not say whether a summary goes back, and to whom, word for word")
    last = [line for line in lines if line["say"].endswith("?")]
    if [line["name"] for line in last] != ["keep_what_was_said"] or lines[-1] is not last[0]:
        fault("hand_over: one line asks something, and it is the last one said")
    # Whatever the facts are, the words hold together.
    seen = 0
    for facts in states(setup):
        seen += 1
        text, said = by_the_page(part, facts, FILLED)
        for family, (least, most) in FAMILIES.items():
            if not least <= len([name for name in said if name in family]) <= most:
                fault(f"hand_over: with {facts}, of the lines {family}, {[n for n in said if n in family]} are said")
                return
        if said[0] not in ("set_up", "set_up_no_name") or "{" in text or "  " in text or "\n\n\n" in text \
                or ("keep_what_was_said" in said and said[-1] != "keep_what_was_said"):
            fault(f"hand_over: with {facts}, the words do not hold together: {text[:200]!r}")
            return
        # A folder that goes when the conversation does is not where the records are kept, and another device would
        # find none of them.
        nowhere_yet = facts["where"] == "waiting" and not facts["own_computer"]
        if any(bool({*family} & {*said}) == nowhere_yet for family in (WHERE_KEPT, NEXT_TIME, ANOTHER_DEVICE)) \
                or nowhere_yet and "beside" in said:
            fault(f"hand_over: with {facts}, it is not said where the records are kept, how to come back to them and to "
                  "ask before another device, or it is said while what was saved has gone nowhere yet")
            return
        if facts["commands"] and any(name == "no_commands" or name.endswith("_by_hand") for name in said):
            fault(f"hand_over: with {facts}, a line for an assistant that cannot run commands is said by one that can")
            return
        if not facts["commands"] and any(promise in text for promise in ("I can put it", "I can do that", "I'll try again")):
            fault(f"hand_over: with {facts}, an assistant that cannot run commands says that it will do what takes them")
            return
        if "left out" in text and "checkup is left out" in text.replace("regular ", "") and facts["checkup"] != "none":
            fault(f"hand_over: with {facts}, a checkup is said to run by itself and to be left out")
            return
    if seen < 1000:
        fault(f"hand_over: only {seen} ways the facts can stand were looked at")


def adds(page: dict) -> list[str]:
    """Every set of options a reply on the page says to add."""
    place = page["place"]
    replies = [*page["terms"]["replies"], *page["terms"]["replies_again"], *page["any_question"],
               *(reply for name in ("new", "unseen", "shared", "beside") for reply in place[name]["replies"]),
               place["public_reply"], *place["any_reply"]]
    for question in page["questions"]:
        replies += [*question["replies"], *question.get("replies_when_named", [])]
    return sorted({reply["add"] for reply in replies if reply.get("add")})


def walk(shape: str, script: Path, copy: Path, page: dict, named: bool, setup=None) -> None:
    """Walk the interview in one made-up instance, leaving it as it was. With
    named, the folder is in a repository the person named."""
    vouched = ["--attested"]
    asked = page["questions"]
    names = [question["name"] for question in asked]
    by_name = {question["name"]: question for question in asked}
    by_rest = [question["name"] for question in asked
               if "usual" in question and not (named and question.get("asked_when_named"))]
    not_by_rest = [name for name in names if name not in by_rest]
    before = holds(copy)

    def first_words(name: str) -> str:
        words = by_name[name].get("say_when_named") if named else None
        return (words or by_name[name]["say"]).replace("{name}", "my-harbor").replace("{offered}", "My Harbor")

    def own(name: str) -> list[str]:
        return [by_name[name]["option"], GIVEN[name]]

    def ask(*words: str) -> tuple[int, dict, str]:
        return run(script, copy, "ask", *vouched, *words)

    # The welcome comes first, with what the person is accepting, by itself, and nobody is asked about the place yet.
    terms = page["terms"]
    for words in (vouched, []):
        code, step, _ = run(script, copy, "ask", *words)
        if code != 0 or step.get("step") != "terms" or step.get("say") != welcomed(page):
            fault(f"{shape}: the first step is not the welcome with what the person is accepting, as the page words it")
        if step.get("left") != len(names):
            fault(f"{shape}: before anything is settled, {step.get('left')} questions are open, not {len(names)}")
    code, step, _ = ask("--unclear")
    if step.get("say") != terms["again"] or [reply.get("add") for reply in step.get("replies", [])][:1] != ["--accepted"]:
        fault(f"{shape}: a reply that is not agreeing does not get the second wording of the terms")

    # Agreeing settles no question.
    code, step, _ = ask("--accepted")
    if code != 0 or step.get("step") != "question" or step.get("question") != names[0] \
            or step.get("left") != len(names):
        fault(f"{shape}: after \"I agree\" alone, the first question is not asked with every one still open")
    if step.get("say") != f"{page['opening']}\n\n{first_words(names[0])}":
        fault(f"{shape}: the first question does not open with the page's opening for a place that is settled")
    if shlex.split(step.get("so_far", "")) != ["--accepted", *vouched]:
        fault(f"{shape}: after \"I agree\" alone, so_far holds more than the agreement: {step.get('so_far')}")
    old = ["--accepted", *vouched, "--telemetry", "off"]
    code, _, said = run(script, copy, "start", *old)
    if code != 2 or not all(name in said for name in ("called", "full_name", "system_name", "assistant_name")):
        fault(f"{shape}: start with nothing but agreement and the one choice did not refuse, naming what is open")

    # One at a time, in the page's order, each asked once.
    so_far: list[str] = ["--accepted"]
    for place, name in enumerate(names):
        code, step, _ = ask(*so_far)
        said = str(step.get("say", ""))
        if code != 0 or step.get("question") != name or step.get("left") != len(names) - place:
            fault(f"{shape}: question {place + 1} asked is {step.get('question')}, not {name}")
        if by_name[name]["asks"] not in said or any(other["asks"] in said for other in asked if other is not by_name[name]):
            fault(f"{shape}: the step for {name} does not ask that question and no other")
        if sorted(step.get("open", {})) != sorted(names[place:]):
            fault(f"{shape}: the step for {name} does not list just the questions still open")
        if (page["usual_hint"] in said) != (name == by_rest[0] and place < len(names) - 1):
            fault(f"{shape}: the hint about the usual is not said once, with the first question it would settle")
        if not said.endswith(first_words(name)):
            fault(f"{shape}: what is said for {name} does not end with the question, as the page words it")
        so_far += own(name)
    code, step, _ = ask(*so_far)
    if code != 0 or step.get("step") != "ready" or step.get("settled") != {name: GIVEN[name] for name in names}:
        fault(f"{shape}: with every question answered, ask is not ready with what was answered")
    if step.get("then") != page["ready"] or "say" in step:
        fault(f"{shape}: when ask is ready it does not say what to do next, or has more to say to the person")
    ready = shlex.split(step.get("start", ""))

    # A question already answered is not asked.
    code, step, _ = ask("--accepted", *own(names[0]), *own(names[2]))
    if step.get("question") != names[1] or names[2] in step.get("open", {}):
        fault(f"{shape}: a question answered ahead of its turn is asked again")

    # The usual for the rest takes the usual only where there is one, and
    # never settles what to call an instance the person named.
    no_usual = [question["name"] for question in asked if "usual" not in question]
    code, step, _ = ask("--accepted", "--usual", "rest")
    if step.get("question") != not_by_rest[0] or step.get("left") != len(not_by_rest) \
            or not str(step.get("say", "")).startswith(page["no_usual"]):
        fault(f"{shape}: \"the usual for the rest\" settled a question it does not settle, or left one it does")
    if any("--usual rest" in str(reply.get("add")) for reply in step.get("replies", [])):
        fault(f"{shape}: the usual for the rest is offered again once it is taken")
    code, _, said = run(script, copy, "start", "--accepted", *vouched, "--usual", "rest")
    if code != 2 or not all(name in said for name in not_by_rest) or any(name in said for name in by_rest):
        fault(f"{shape}: start with only the usual for the rest did not refuse, naming just what is still open")
    code, step, _ = ask("--accepted", "--usual", "rest", "--skipped", *no_usual)
    if named:
        if step.get("question") != "system_name" or step.get("left") != 1 \
                or step.get("say") != first_words("system_name"):
            fault(f"{shape}: the usual for the rest settled what to call an instance the person named")
        code, _, said = run(script, copy, "start", "--accepted", *vouched, "--usual", "rest", "--skipped", *no_usual)
        if code != 2 or "system_name" not in said:
            fault(f"{shape}: start took the usual for the rest as the name of an instance the person named")
        code, step, _ = ask("--accepted", "--usual", "system_name", "rest", "--skipped", *no_usual)
    usual = {name: by_name[name].get("usual", "") for name in names}
    if step.get("step") != "ready" or step.get("settled") != usual:
        fault(f"{shape}: the usual for the rest, with the names left out, is not ready with the usual answers")
    plain = shlex.split(step.get("start", ""))
    # Each question it settled is named in what is settled so far, and an answer given after it stands.
    code, step, _ = run(script, copy, "ask", *plain, *own("assistant_name"))
    if not {*by_rest, "rest"} <= set(plain) or code != 0 or step.get("settled") != {
            **usual, "assistant_name": GIVEN["assistant_name"]}:
        fault(f"{shape}: the usual for the rest does not name what it settled, or stands against a later answer")

    # No other way settles a question.
    wrong = [["--usual", no_usual[0]], ["--skipped", "system_name"], ["--usual", "everything"],
             ["--skipped", "rest"], ["--system-name", "Harbor", "--usual", "system_name"],
             ["--called", "Rowan", "--skipped", "called"]]
    for words in wrong:
        for action in ("ask", "start"):
            code, _, _ = run(script, copy, action, "--accepted", *vouched, *words)
            if code != 2:
                fault(f"{shape}: {action} took {' '.join(words)}, which settles nothing")
    code, step, _ = ask("--accepted", "--called", "")
    if step.get("question") != "called":
        fault(f"{shape}: an empty name settled what to call the person")

    # A reply that does not settle a question gets its second wording, once,
    # and every reply to that ends the asking.
    for name in names:
        earlier = [word for other in names[:names.index(name)] for word in own(other)]
        code, step, _ = ask("--accepted", *earlier, "--unclear")
        last = f"--usual {name}" if "usual" in by_name[name] else f"--skipped {name}"
        added = [str(reply.get("add")) for reply in step.get("replies", [])]
        if step.get("question") != name or any("--unclear" in each for each in added) or last not in added:
            fault(f"{shape}: the second wording for {name} does not end the asking, by its usual or by leaving it out")
        if name != names[-1]:
            rest = "--usual rest" if name in by_rest else f"{last} rest" if "usual" in by_name[name] \
                else f"{last} --usual rest"
            code, step, _ = ask("--accepted", *earlier, *shlex.split(rest))
            if rest not in added or code != 0 or step.get("question") == name:
                fault(f"{shape}: after the second wording for {name}, the usual for the rest does not end the asking")

    # An instance the person named is offered that name, and told what it is
    # called otherwise. Saying "the usual for the rest" there brings the
    # second wording, since it cannot say which of the two they mean.
    at_name = ["--accepted", *own("called"), *own("full_name")]
    code, step, _ = ask(*at_name)
    offered = [reply.get("add") for reply in step.get("replies", [])]
    if not named and ("Harbor" in str(step.get("say")) or "--usual system_name" not in offered
                      or "--usual rest" not in offered):
        fault(f"{shape}: an instance with no name of its own is offered one, or is not offered the usual")
    if named:
        if "My Harbor" not in str(step.get("say")) or '--system-name "My Harbor"' not in offered:
            fault(f"{shape}: an instance named my-harbor is not offered My Harbor as its name")
        if by_name["system_name"]["usual"] not in str(step.get("say")) or "--usual system_name" not in offered:
            fault(f"{shape}: an instance the person named is not told what it is called otherwise")
        if "--usual rest" in offered or "--usual rest --unclear" not in offered:
            fault(f"{shape}: at the name of an instance the person named, the usual for the rest settles it unasked")
        again = by_name["system_name"]["again_when_named"].replace("{offered}", "My Harbor")
        code, step, _ = ask(*at_name, "--usual", "rest", "--unclear")
        if step.get("question") != "system_name" or step.get("say") != again or step.get("left") != 1:
            fault(f"{shape}: the usual for the rest, said at the name of an instance the person named, is not asked about")

    # Every option a reply adds is one the script takes.
    for words in adds(page):
        code, _, said = ask("--accepted", *shlex.split(words))
        if code != 0:
            fault(f"{shape}: the page has a reply add {words}, which ask does not take ({said[:120]})")

    # Start writes nothing while a question is open.
    for name in names:
        rest = [word for other in names if other != name for word in own(other)]
        code, _, said = run(script, copy, "start", "--accepted", *vouched, *rest)
        if code != 2 or name not in said:
            fault(f"{shape}: start with {name} still open did not refuse and name it")
    if holds(copy) != before:
        fault(f"{shape}: asking wrote something: {sorted(set(holds(copy)) ^ set(before))[:5]}")

    # With every question settled, start writes what was answered.
    for label, words, expected in (("answered", ready, {name: GIVEN[name] for name in names}), ("usual", plain, usual)):
        made = copy.with_name(f"{copy.name}-{label}")
        shutil.copytree(copy, made, symlinks=True)
        code, _, said = run(script, made, "start", *words)
        if code != 0:
            fault(f"{shape}: start refused the options ask gave when it was ready ({said[:160]})")
            continue
        settings = (made / C / "settings.md").read_text(encoding="utf-8")
        for name, value in expected.items():
            if f"\n{name}: {value}".rstrip() + "\n" not in settings:
                fault(f"{shape}: settings.md does not hold {name} as it was settled ({value!r})")
        if "\nupdates:" in settings:
            fault(f"{shape}: settings.md holds a choice about updates, which the app brings")
        if not json.loads((made / C / "manifest.json").read_text(encoding="utf-8")).get("accepted"):
            fault(f"{shape}: manifest.json does not note that the terms were accepted")
        code, _, _ = run(script, made, "ask", *vouched)
        if code != 1:
            fault(f"{shape}: ask began again in an instance that is set up")
        closing(f"{shape}, {label}", script, made, page, setup, expected)


def git(folder: Path, *words: str) -> str:
    done = subprocess.run(["git", *words], cwd=folder, capture_output=True, text=True, encoding="utf-8")
    return done.stdout.strip()


def closing(shape: str, script: Path, made: Path, page: dict, setup, given: dict) -> None:
    """What the script says at the end, in an instance that start has just set
    up with the answers given: the page's lines for what is true there."""
    part = page["hand_over"]
    by_name = {line["name"]: line for line in part["lines"]}
    choices = [CHOSEN_CHOICES[given["telemetry"] == "on"]]
    system, assistant = given.get("system_name", ""), given.get("assistant_name", "")
    fills = {"{called}": given.get("called", ""), "{choices}": ", ".join(choices), "{system_name}": system,
             "{assistant_name}": assistant, "{folder}": made.name}
    opening = ["set_up" if given.get("called") else "set_up_no_name"]
    named = (system.lower() != "centered", assistant.lower() != "ef")
    opening += {(True, True): ["names"], (True, False): ["names_system"], (False, True): ["names_assistant"],
                (False, False): ["names_usual"]}[named]
    # A made-up instance is kept in a folder on this machine or nowhere, and a folder never reads as GitHub.
    away = ["away_elsewhere" if git(made, "remote") else "away_here"]
    found = ["folder", "next_time_folder", "another_device"]
    theirs = ["folder_on_computer", "next_time_folder_on_computer", "another_device_on_computer"]
    how: list[str] = []

    def worded(names: list[str], more: dict | None = None) -> str:
        paragraphs: dict[int, list[str]] = {}
        for name in names:
            text = by_name[name]["say"]
            for place, words in {**fills, **(more or {})}.items():
                text = text.replace(place, words)
            paragraphs.setdefault(by_name[name]["paragraph"], []).append(re.sub(r"([.!?])\.$", r"\1", text))
        return "\n\n".join(" ".join(paragraphs[number]) for number in sorted(paragraphs))

    def expect(label: str, words: list[str], names: list[str], more: dict | None = None) -> dict:
        code, step, said = run(script, made, "hand-over", *words)
        if code != 0 or step.get("lines") != names or step.get("say") != worded(names, more):
            fault(f"{shape}, the hand-over, {label}: it says {step.get('lines')} ({said[:120]}), where the page has "
                  f"{names} for what is true here; or the words are not the page's")
        return step

    def refused(label: str, *words: str) -> None:
        code, step, said = run(script, made, "hand-over", *words)
        if code != 2 or step or not said.endswith("Nothing was printed to say."):
            fault(f"{shape}, the hand-over, {label}: it was not refused with nothing printed ({code} {said[:120]})")

    # Setup's own commit is kept by its name for this action, so that something is said to be kept only once
    # it is, whatever the person has told git about reading what a commit says.
    if git(made, "config", "--local", "--get", "centered.setup.commit") != git(made, "rev-parse", "HEAD"):
        fault(f"{shape}, the hand-over: start did not keep which commit was setup's")
    for kept_by_name in (True, False):
        was = git(made, "config", "--local", "--get", "centered.setup.commit")
        git(made, "config", "--local", "grep.patternType", "fixed")
        if not kept_by_name:
            git(made, "config", "--local", "--unset", "centered.setup.commit")
        refused("something named as kept before anything is, where git has been told to read a pattern as plain "
                f"text ({'setup commit kept by name' if kept_by_name else 'found by what it says'})",
                *how, "--kept", "Maya's birthday")
        git(made, "config", "--local", "--unset", "grep.patternType")
        git(made, "config", "--local", "centered.setup.commit", was)
    before = holds(made), git(made, "config", "--local", "--list"), git(made, "rev-parse", "HEAD")
    plainly = [*opening, "just_talk", *away, *found]
    step = expect("as it stands", how, plainly)
    if step.get("then") != part["then"] or set(step.get("went_by", {})) != set(setup.FACTS):
        fault(f"{shape}, the hand-over: it does not print what to do then as the page has it, or every fact it went by")
    if run(script, made, "hand-over", *how)[1] != step:
        fault(f"{shape}, the hand-over: run again, it prints something else")
    expect("with what Away from GitHub says already said", [*how, "--away-said"], [*opening, "just_talk", *found])
    expect("in a folder on their own computer", ["--folder-in", "your home folder"],
           [*opening, "just_talk", *away, *theirs], {"{folder_in}": "your home folder"})
    expect("where they said something about updates", ["--about-updates"],
           [*opening, "just_talk", "updates_with_the_plugin", *away, *found])
    # The option that said a clone of Centered stands in the plugin's place is no longer taken.
    code, step, said = run(script, made, "hand-over", *how, "--clone")
    if code != 2 or step or "--clone" not in said:
        fault(f"{shape}, the hand-over, given --clone: it was taken, or something was printed ({code} {said[:120]})")
    refused("the folder's place named from the person's side", "--folder-in", "my home folder")
    refused("the folder's place not in a few plain words", "--folder-in", "the \"work\" drive")
    # An option that belongs to another action is refused by its name, and never passed over without a word.
    for option in (["--called", "Rowan"], ["--updates", "on"], ["--usual", "rest"], ["--unclear"]):
        code, step, said = run(script, made, "hand-over", *how, *option)
        if code != 2 or step or option[0] not in said or "\n" in said or not said.endswith("Nothing was printed to say."):
            fault(f"{shape}, the hand-over, given {option[0]}, which belongs to another action: it was not refused "
                  f"in one line that names it, with nothing printed ({code} {said[:120]})")
    # Something is said to be kept only once it is, and in a few words from the assistant's side.
    refused("something named as kept before anything is", *how, "--kept", "Maya's birthday")
    record = made / C / "records" / "personhood" / "people" / "maya-okafor.md"
    record.parent.mkdir(parents=True, exist_ok=True)
    record.write_text("---\nname: Maya Okafor\nbirthday: \"07-22\"\n---\n\n# Maya Okafor\n", encoding="utf-8")
    kept = [name for name in plainly if name != "just_talk"]
    kept.insert(len(opening), "kept")
    expect("with one thing kept", [*how, "--kept", "Maya's birthday"], kept, {"{kept}": "Maya's birthday"})
    expect("with two things kept", [*how, "--kept", "Maya's birthday", "--kept", "your mum's number"], kept,
           {"{kept}": "Maya's birthday and your mum's number"})
    expect("with three things kept", [*how, "--kept", "Maya's birthday", "--kept", "your mum's number", "--kept",
                                     "the vet's address"], kept,
           {"{kept}": "Maya's birthday, your mum's number and the vet's address"})
    # Capitals are gone by: a country, an illness and a numeral are nobody's side, and a place in braces that
    # the words happen to hold is said as it was given.
    expect("with things kept whose words only look like the person's side",
           [*how, "--kept", "your US visa appointment", "--kept", "your ME clinic visit", "--kept",
            "your Type I diabetes check"], kept,
           {"{kept}": "your US visa appointment, your ME clinic visit and your Type I diabetes check"})
    expect("with a thing kept whose words hold a place in braces", [*how, "--kept", "the {choices} list"], kept,
           {"{kept}": "the {choices} list"})
    code, step, said = run(script, made, "hand-over", *how, "--kept", "Maya's birthday", "your mum's number")
    if code != 2 or step:
        fault(f"{shape}, the hand-over, a second thing after one --kept: it was passed over without a word "
              f"({code} {said[:120]})")
    for label, words in (("from the person's side", "my mum's birthday"), ("with a quotation mark", 'the "blue" one'),
                         ("from the person's side, as a sentence begins", "My mum's birthday"),
                         ("from the person's side, further in", "what I need from Sam"),
                         ("from the person's side, shortened", "what we\u2019ll bring to Dee's"),
                         ("ending in a full stop", "Maya's birthday."), ("with an exclamation mark", "Maya's birthday!"),
                         ("far too long", "the name of every plant on the allotment and the day each one was planted"),
                         ("empty", " ")):
        refused(f"something kept, named {label}", *how, "--kept", words)
    record.unlink()
    # What they said while looking round is the assistant's to say: they may have looked round in another folder.
    step = expect("told of things said while looking round, somewhere else", [*how, "--told-while-trying"],
                  [*plainly, "keep_what_was_said"])
    if step.get("then") != part["then_with_a_question"]:
        fault(f"{shape}, the hand-over: it ends with a question, and does not say to wait for the reply")
    # A settings page that an older program saved, in letters of its own, is read all the same.
    page_of_theirs = made / C / "settings.md"
    as_it_was = page_of_theirs.read_bytes()
    page_of_theirs.write_bytes(as_it_was + "\n<!-- caf\u00e9 -->\n".encode("latin-1"))
    expect("with a settings page that is not in UTF-8", how, [*opening, "just_talk", "not_saved", *away, *found])
    page_of_theirs.write_bytes(as_it_was)
    if (holds(made), git(made, "config", "--local", "--list"), git(made, "rev-parse", "HEAD")) != before:
        fault(f"{shape}, the hand-over: it wrote something, or changed what git holds")
    # A checkup that runs by itself is said, as often as it runs; and setup that is not saved is said too.
    for often in ("daily", "weekly", "monthly"):
        run(script, made, "set", "checkup", often)
        git(made, "commit", "-q", "--no-verify", "-am", f"instance: a checkup, {often}")
        with_checkup = [*opening, "just_talk", f"checkup_{often}", *away, *found]
        expect(f"with a checkup {often}", how, with_checkup)
    run(script, made, "set", "checkup", "off")
    expect("with a change to the settings page that is not saved", how, [*opening, "just_talk", "not_saved", *away,
                                                                           *found])
    git(made, "commit", "-q", "--no-verify", "-am", "instance: no checkup")
    expect("once that is saved", how, plainly)
    # A settings page that a rule of the person's own keeps out of git is not saved, though git has nothing waiting.
    rules = made / ".git" / "info" / "exclude"
    rules_were = rules.read_text(encoding="utf-8") if rules.is_file() else ""
    rules.parent.mkdir(exist_ok=True)
    rules.write_text(rules_were + "settings.md\n", encoding="utf-8")
    git(made, "rm", "-q", "--cached", f"{C}/settings.md")
    git(made, "commit", "-q", "--no-verify", "-m", "instance: a rule of their own")
    if git(made, "status", "--porcelain") or not (made / C / "settings.md").is_file():
        fault(f"{shape}, the hand-over: the made-up instance whose settings page git leaves out was not made")
    expect("with a settings page that a rule of the person's own keeps out of git", how,
           [*opening, "just_talk", "not_saved", *away, *found])
    rules.write_text(rules_were, encoding="utf-8")
    git(made, "add", f"{C}/settings.md")
    git(made, "commit", "-q", "--no-verify", "-m", "instance: the settings page again")
    expect("once the page is in git again", how, plainly)
    # Where the instance is kept is told from its address alone, and nothing outside this machine is asked.
    was = git(made, "remote", "get-url", "origin")
    git(made, "remote", "remove" if was else "add", "origin", *([] if was else ["/srv/made-up/my-harbor.git"]))
    for address, lines, on_its_way in (("/srv/made-up/my-harbor.git", ["away_elsewhere"], False),
                                       ("https://github.com/made_up/my-harbor.git", [], True),
                                       ("", ["away_here"], False)):
        if address:
            git(made, "remote", "add", "origin", address)
        expect(f"kept at {address or 'no address'}", how, [*opening, "just_talk", *lines, *([] if on_its_way else found)])
        if on_its_way:
            expect("on its way to GitHub, in a folder on their own computer", ["--folder-in", "your home folder"],
                   [*opening, "just_talk", *theirs], {"{folder_in}": "your home folder"})
            # The repository there is named as where the records are kept only once what is saved has gone there.
            git(made, "update-ref", "refs/remotes/origin/main", "HEAD")
            expect("on GitHub, and sent", how, [*opening, "just_talk", "repository", "next_time", "another_device"],
                   {"{repository}": "my-harbor"})
            expect("on GitHub, and sent, in a folder on their own computer", ["--folder-in", "your home folder"],
                   [*opening, "just_talk", "repository", "on_this_computer", "next_time_folder_on_computer",
                    "another_device_on_computer"], {"{repository}": "my-harbor", "{folder_in}": "your home folder"})
        git(made, "remote", "remove", "origin")
    if was:
        git(made, "remote", "add", "origin", was)


def after_trying(script: Path, tried: Path, page: dict) -> None:
    """An instance the person was looking round in, with a record of their own
    already there, set up by someone called Sam who gave both names."""
    shape = "an instance that was tried first"
    part = page["hand_over"]
    own = tried / C / "records" / "personhood" / "people" / "alex-kim.md"
    own.parent.mkdir(parents=True, exist_ok=True)
    own.write_text("---\nname: Alex Kim\n---\n\n# Alex Kim\n", encoding="utf-8")
    code, _, said = run(script, tried, "start", "--accepted", "--attested", "--called", "Sam", "--full-name",
                        "Sam Rivera", "--system-name", "Harbor", "--assistant-name", "Sol!", "--telemetry", "off")
    if code != 0:
        fault(f"{shape}: start refused ({said[:160]})")
        return
    if (git(tried, "config", "--local", "--get", "centered.setup.tried"),
            git(tried, "config", "--local", "--get", "centered.setup.ownrecords")) != ("true", "1"):
        fault(f"{shape}: start did not keep, for the hand-over, that the person was trying and had a record here")
    by_name = {line["name"]: line["say"] for line in part["lines"]}
    first = " ".join([by_name["set_up"].replace("{called}", "Sam").replace("{choices}", CHOSEN_CHOICES[0]),
                      "This is Harbor now, and I'm Sol!", by_name["samples_gone"], by_name["records_kept"],
                      by_name["just_talk_other_name"]])
    names = ["set_up", "names", "samples_gone", "records_kept", "just_talk_other_name", "away_elsewhere", "folder",
             "next_time_folder", "another_device"]
    last = " ".join([by_name["folder"].replace("{folder}", tried.name), by_name["next_time_folder"],
                     by_name["another_device"]])
    code, step, said = run(script, tried, "hand-over")
    if code != 0 or step.get("lines") != names \
            or step.get("say") != f"{first}\n\n{by_name['away_elsewhere']}\n\n{last}":
        fault(f"{shape}: the hand-over does not say that the samples are gone and their own records kept, give "
              f"both names their place, or keep the made-up friend's name off the person's own: {step.get('lines')} "
              f"{said[:120]}")
    if "Sam," not in by_name["just_talk"] or "Sam" in by_name["just_talk_other_name"]:
        fault("hand_over: the example names Sam, and its other wording does not")
    code, step, _ = run(script, tried, "hand-over", "--told-while-trying")
    if code != 0 or step.get("lines") != [*names, "keep_what_was_said"] or step.get("then") != part[
            "then_with_a_question"] or not str(step.get("say")).endswith(by_name["keep_what_was_said"]):
        fault(f"{shape}: told that things were said while trying, the hand-over does not end with the one question "
              "about keeping them, and say to wait for the reply")
    # In a clone made since, what start found is not known, and neither line is said.
    clone = tried.with_name("tried-cloned")
    subprocess.run(["git", "clone", "-q", str(tried), str(clone)], check=True, capture_output=True)
    code, step, _ = run(script, clone, "hand-over")
    if code != 0 or {"samples_gone", "records_kept"} & set(step.get("lines", [])):
        fault(f"{shape}: in a clone made since, the hand-over says what only start could know")


def opened(script: Path, folder: Path, page: dict, setup) -> None:
    """A folder beside the plugin that apps and editors have had open: each
    has left its own folder there, with a page of its settings. Then the
    person's own notes are there as well."""
    shape = "a folder an editor has opened"
    # Two editors' folders are named here, so that neither can drop out of the script's list unseen.
    names = sorted(setup.APP_FOLDERS | setup.EDITOR_FOLDERS | {".vscode", ".idea"})
    left = [f"{name}/settings.json" for name in names]
    for shown in left:
        (folder / shown).parent.mkdir()
        (folder / shown).write_text("{}\n", encoding="utf-8")
    _, found, _ = run(script, folder, "look")
    code, step, _ = run(script, folder, "ask", "--attested", *answered(page))
    if found.get("others") != 0 or code != 0 or step.get("step") != "ready":
        fault(f"{shape}: what apps and editors keep there is taken for something else of the person's")

    # Something else in the folder does not stop setup. What to call the system is asked in the usual words there,
    # and the last step asks whether the instance goes there. Start writes nothing until they have said so.
    left.append("notes.txt")
    (folder / "notes.txt").write_text("Something of the person's own.\n", encoding="utf-8")
    before = holds(folder)
    answers = ["--attested", *answered(page)]
    code, step, _ = run(script, folder, "ask", *answers[:4], "--skipped", "full_name")
    if code != 0 or step.get("question") != "system_name" or "My Harbor" in str(step.get("say")):
        fault(f"{shape}: with something else there as well, its name is offered as what to call the system")
    code, step, _ = run(script, folder, "ask", *answers)
    asked_about(f"{shape}, with something else there as well", page, code, step, "beside", "my-harbor", "harbor")
    code, _, said = run(script, folder, "start", *answers)
    if code != 2 or "run ask" not in said:
        fault(f"{shape}: start did not refuse while nobody had said that it goes beside what is there ({code})")
    # That this repository is private does not go along to another, and is added by each reply that stays here.
    added = [str(reply["add"]) for reply in step.get("replies", []) if "add" in reply]
    if "--attested" in settled_so_far(step) or added != ["--attested --here", "--attested --unclear"]:
        fault(f"{shape}: that the repository here is private goes along to another one, or is lost here: {added}")
    code, step, _ = run(script, folder, "ask", *settled_so_far(step), *shlex.split(" ".join(added[:1])))
    if code != 0 or not {"--attested", "--here"} <= set(shlex.split(step.get("start", ""))):
        fault(f"{shape}: once they have said that it goes there, ask is not ready, or start is not told so")
    if holds(folder) != before:
        fault(f"{shape}: with something else there as well, asking wrote something")

    # Setup makes the instance in its own folder, leaves what was there as it was, and commits none of it.
    code, _, said = run(script, folder, "start", *answers, "--here")
    if code != 0 or not (folder / C / "manifest.json").is_file():
        fault(f"{shape}: start refused a folder that holds other things ({said[:160]})")
        return
    _, step, _ = run(script, folder, "hand-over")
    if step.get("lines", [])[-4:] != ["folder", "beside", "next_time_folder_beside", "another_device"]:
        fault(f"{shape}: the hand-over does not say that what was there is as it was: {step.get('lines')}")
    after = holds(folder)
    if any(after.get(shown) != before[shown] for shown in left):
        fault(f"{shape}: setup changed or removed what was there before it")
    made = sorted({shown.split("/")[0] for shown in after} - {shown.split("/")[0] for shown in before})
    if made != [C, "AGENTS.md", "README.md"]:
        fault(f"{shape}: setup made {made} at the top of the folder, not the instance's own folder and the two "
              "pages that go beside it")
    kept = subprocess.run(["git", "ls-files", "-z"], cwd=folder, capture_output=True).stdout.decode("utf-8")
    kept = kept.split("\0")
    if not {f"{C}/manifest.json", "AGENTS.md", "README.md"} <= set(kept) or any(shown in kept for shown in left):
        fault(f"{shape}: setup did not commit what it wrote, or committed what was there before it")


def places(script: Path, base: Path, page: dict, setup) -> None:
    """Every kind of place, with every question settled: what ask says of it,
    in the page's words, what becomes of each answer, and that nothing is
    written before the place is settled."""
    whole = answered(page)

    def asked(shape: str, folder: Path, words: list[str], state: str, name: str, new: str) -> dict:
        """Ask in one place that is open, twice: the second time their reply settled nothing."""
        before = holds(folder)
        code, step, _ = run(script, folder, "ask", *words)
        asked_about(shape, page, code, step, state, name, new)
        code, again, _ = run(script, folder, "ask", *words, "--unclear")
        asked_about(shape, page, code, again, state, name, new, unclear=True)
        code, _, _ = run(script, folder, "start", *words)
        if code not in (2, 4, 5) or holds(folder) != before:
            fault(f"{shape}: asking wrote something, or start did not refuse a place that is open ({code})")
        return step

    def goes_on(shape: str, folder: Path, words: list[str], privacy: str | None = None) -> None:
        """Nothing is open: ask is ready, and with privacy, start is run and says so on the settings page."""
        code, step, _ = run(script, folder, "ask", *words)
        if code != 0 or step.get("step") != "ready":
            fault(f"{shape}: something is asked again, or ask is not ready: {step.get('step')} {step.get('question')}")
        elif privacy:
            code, _, said = run(script, folder, "start", *shlex.split(step["start"]))
            page_of_theirs = folder / C / "settings.md"
            if code != 0 or f"\nprivacy: {privacy}\n" not in page_of_theirs.read_text(encoding="utf-8"):
                fault(f"{shape}: start did not go ahead with what ask gave it, or does not say how the place is known "
                      f"to be private ({code} {said[:160]})")

    # In no repository: the welcome and the questions come all the same, and then a new one is offered.
    shape, nowhere = "a folder in no repository", base / "in-no-repository"
    nowhere.mkdir()
    code, step, _ = run(script, nowhere, "ask")
    if code != 0 or step.get("say") != welcomed(page):
        fault(f"{shape}: the first step is not the welcome with the terms")
    settled = whole[:1]
    for question in page["questions"]:
        code, step, _ = run(script, nowhere, "ask", *settled)
        if code != 0 or step.get("question") != question["name"]:
            fault(f"{shape}: {question['name']} is not asked in its turn: {step.get('step')} {step.get('question')}")
        if len(settled) == 1 and step.get("say") != f"{page['opening_before_a_place']}\n\n{question['say']}":
            fault(f"{shape}: the first question does not open with the page's opening for a place that is still open")
        settled = [*settled_so_far(step), question["option"], GIVEN[question["name"]]]
    step = asked(shape, nowhere, settled, "nowhere", "", "harbor")
    if settled_so_far(step) != whole:
        fault(f"{shape}: what they answered is not all kept for the repository they choose: {step.get('so_far')}")
    goes_on("a new repository, private on GitHub", on_github(base, "harbor", PRIVATE), settled_so_far(step), "checked")
    # The usual for the rest, said there, opens nothing again in a repository with a name of its own.
    by_rest = [*whole[:3], "--skipped", "full_name", "--usual", "rest"]
    step = asked(f"{shape}, with the usual for the rest", nowhere, by_rest, "nowhere", "", "centered")
    goes_on("the usual for the rest, in a repository with a name of its own", on_github(base, "evergreen", PRIVATE),
            settled_so_far(step))

    # The same while they are looking round: no second welcome. The folder can then be the new one's.
    run(script, nowhere, "try")
    code, step, _ = run(script, nowhere, "ask")
    if step.get("say") != f"{page['terms']['say']}\n\n{page['terms']['ways_in_when_trying']}":
        fault(f"{shape}, being tried: they are welcomed again, or the ways in are not worded for someone looking round")
    asked(f"{shape}, being tried", nowhere, whole, "nowhere", "", "harbor")
    git(nowhere, "init", "-q", "-b", "main")
    git(nowhere, "remote", "add", "origin", "https://github.com/made_up/harbor.git")
    goes_on("the folder they were trying in, once it is a private repository's", nowhere, whole, "checked")

    # Centered itself, and a fork of it, are never the place, whoever vouches for it.
    itself = on_github(base, "centered", PRIVATE)
    (itself / "skills").mkdir()
    (itself / "skills" / "catalog.json").write_text("{}\n", encoding="utf-8")
    asked("a folder that holds Centered itself", itself, ["--attested", *answered(page, system_name="Centered")],
          "centered", "centered", "my-centered")
    asked("a fork of Centered", on_github(base, "a-fork", FORK), ["--attested", *whole], "centered", "a-fork", "harbor")

    # A public one is not, until they have made it private.
    public = on_github(base, "open-to-all", PUBLIC)
    asked("a public repository", public, whole, "public", "open-to-all", "harbor")
    on_github(base, "open-to-all", PRIVATE)
    goes_on("a public repository, once it is private", public, whole, "checked")

    # Where nobody can tell whether it is private, they are asked, and their word is noted.
    unseen = on_github(base, "mums-harbor", None)
    asked("a repository nobody can see is private", unseen, answered(page, system_name="Mum's Harbor"), "unseen",
          "mums-harbor", "my-mums-harbor")
    goes_on("a repository they said is private", unseen, ["--attested", *whole], "attested")

    # One that an organization owns may be open to other people: with nothing in it as well, only once they have said so.
    for name, more in (("our-harbor", {}), ("our-notes", {"notes.txt": "What was said at the meeting.\n"})):
        shape, shared = f"a repository an organization owns, {'with' if more else 'without'} other things", on_github(
            base, name, SHARED)
        for shown, text in more.items():
            (shared / shown).write_text(text, encoding="utf-8")
        asked(shape, shared, whole, "shared", name, "harbor")
        goes_on(f"{shape}, once they have said that it goes there", shared, ["--here", *whole], "checked")

    # What they said of one repository goes with each reply that stays there, and with no other.
    _, step, _ = run(script, on_github(base, "somewhere", None), "ask", "--here", *whole)
    added = [str(reply["add"]) for reply in step.get("replies", []) if "add" in reply]
    if added != ["--here --attested", "--here --unclear"] or {"--here", "--attested"} & set(settled_so_far(step)):
        fault(f"that Centered goes in one repository is lost there, or goes along to another: {added} {step.get('so_far')}")

    # Beside other things of theirs, only once they have said so.
    notes = on_github(base, "notes", PRIVATE)
    (notes / "notes.txt").write_text("Something of the person's own.\n", encoding="utf-8")
    asked("a repository of their notes", notes, answered(page, system_name="Notes"), "beside", "notes", "my-notes")
    goes_on("a repository of their notes, once they have said that it goes there", notes, ["--here", *whole], "checked")

    # GitHub is asked before the terms, before the first question and once every question is settled.
    often = on_github(base, "asked-how-often", PRIVATE)
    for words, times in (([], 1), (["--accepted"], 1), (["--accepted", "--called", "Rowan"], 0), (whole, 1)):
        noted = base / "asked-of-github"
        noted.write_text("", encoding="utf-8")
        run(script, often, "ask", *words)
        asked_for = noted.read_text(encoding="utf-8").split()
        if len(asked_for) != times:
            fault(f"ask {' '.join(words)}: GitHub is asked for {asked_for}, not {times} times")

    # The name for a new one is what they called the system, as GitHub takes it.
    for system, here, name in (("My Harbor", None, "my-harbor"), ("Mum's Harbor", None, "mums-harbor"),
                               ("Mum\u2019s Harbor", "notes", "mums-harbor"), ("Caf\u00e9", None, "cafe"),
                               ("Tom\u00e1s\u2019 caf\u00e9", None, "tomas-cafe"),
                               ("\u0141\u00f3d\u017a", None, "lodz"), ("Bj\u00f8rn's Harbor", None, "bjorns-harbor"),
                               ("Stra\u00dfe", None, "strasse"), ("\u00c6gir", None, "aegir"),
                               ("\u041c\u043e\u0439 \u0434\u043e\u043c", None, "centered"),
                               (" The 4 corners, and me! ", None, "the-4-corners-and-me"),
                               ("Harbor", "Harbor", "my-harbor"), ("My Notes", "my-notes", "notes"),
                               ("a" * 99 + " b", None, "a" * 99)):
        if setup.as_a_repository(system, here) != name:
            fault(f"a system called {system!r}, from a repository called {here}: the name for a new one is "
                  f"{setup.as_a_repository(system, here)!r}, not {name!r}")

    # The file of the person's own record has their name in the same letters.
    for name, kept in (("Tom\u00e1s Hale", "tomas-hale"), ("Bj\u00f8rn O'Hale", "bjorn-ohale")):
        theirs = base / kept / C
        theirs.mkdir(parents=True)
        (theirs / "settings.md").write_text(f"full_name: {name}\n", encoding="utf-8")
        made = setup.own_record(theirs)
        if made != f"records/personhood/people/{kept}.md":
            fault(f"someone called {name}: their own record is {made}, not {kept}.md")
    # Where others have such names already, none of their records is written over.
    for name in ("bjorn-ohale", "bjorn-ohale-me"):
        (theirs / "records" / "personhood" / "people" / f"{name}.md").write_text("---\nname: Alex Kim\n---\n", encoding="utf-8")
    if setup.own_record(theirs) != "records/personhood/people/bjorn-ohale-me-me.md":
        fault("someone whose name two other records have already: their own is written over one of them")


def older_words(script: Path, folder: Path) -> None:
    """A set-up instance whose settings page calls it a copy, as earlier
    versions did, with a line of the person's own between two answers."""
    shape, page = "a settings page in older words", folder / C / "settings.md"
    if not page.is_file():
        return  # setup was refused, and that is named already
    run(script, folder, "set", "update_news", "quiet")
    if run(script, folder, "settings")[1].get("put_back") != []:
        fault("the settings page: a line on it that Centered wrote, update_news among them, is taken for no setting")
    todays = page.read_text(encoding="utf-8").split("\n")
    older = [line.replace("instance", "copy") for line in todays]
    older.insert(older.index("nudges: auto") + 1, "I like these as they are. Dee helped me choose.")
    page.write_text("\n".join(older), encoding="utf-8")
    git(folder, "commit", "-q", "--no-verify", "-am", "instance: the page as an earlier version wrote it")
    run(script, folder, "settings")
    if page.read_text(encoding="utf-8").split("\n") != older:
        fault(f"{shape}: the check of the page changed more than an answer, unasked")
    _, said, _ = run(script, folder, "settings", "--todays-words")
    if said.get("reworded") is not True or page.read_text(encoding="utf-8").split("\n") != todays:
        fault(f"{shape}: asked for today's words, the page is not today's with every answer as it was")
    if said.get("taken_off") != [line for line in older if line not in todays]:
        fault(f"{shape}: the lines that are gone, the person's own among them, are not listed: {said.get('taken_off')}")


def typed_by_hand(script: Path, folder: Path) -> None:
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
    _, said, _ = run(script, folder, "settings")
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
    _, said, _ = run(script, folder, "settings")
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
        run(script, folder, "settings")
    if "light or usual" not in typed or "walking" not in typed or page.read_text(encoding="utf-8") != wanted:
        fault(f"{shape}: what was saved before and cannot be understood does not go back to the usual, with their "
              "words kept once")


def on_a_website(script: Path, base: Path, page: dict) -> None:
    """Their name changed on the website the instance is kept on, in a commit
    that no skill made: what the check of the page says of it, and what their
    own record has then."""
    made = {}
    for kind, words in (("named", answered(page)), ("nameless", [
            "--accepted", "--skipped", "full_name", "called", "--system-name", "Harbor", "--usual", "rest"])):
        made[kind] = beside(base, f"website-{kind}")
        code, _, said = run(script, made[kind], "start", "--attested", *words)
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

    none, sam, whole = {"full_name": "", "called": ""}, {"full_name": "Sam Hale"}, GIVEN["full_name"]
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
        _, said, _ = run(script, folder, "settings")
        held = mine.read_text(encoding="utf-8")
        found = re.findall(r"(?m)^(?:name:|#) (.*)$", held)
        if said.get("changed") != changed or found != [name] * 2 * bool(name) or "to_me: [myself]" not in held \
                or said.get("record") != (None if held == was else (people / mine.name).relative_to(C).as_posix()):
            fault(f"{shape}: {said.get('changed')} is said to have changed, their own record, said to be "
                  f"{said.get('record')}, has the name {found}")
        if changed == none and whole in git(folder, "config", "--local", "--get", "user.name"):
            fault(f"{shape}: what is saved from here on is still signed with it")
        _, again, _ = run(script, folder, "settings")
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
        run(script, folder, "settings")
        if by_hand:
            mine.write_text(mine.read_text(encoding="utf-8").replace("---\n", f"---\nname: {by_hand}\n", 1),
                            encoding="utf-8")
        git(folder, "commit", "-q", "--no-verify", "-am", "people: their own record\n\nSkill: people 1.9.0")
        saved(folder, then)
        _, said, _ = run(script, folder, "settings")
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
        hook.write_text(f"#!/bin/sh\nexec {shlex.quote(sys.executable)} {shlex.quote(str(script))} settings --at-commit "
                        f"--copy {C}\n", encoding="utf-8")
        hook.chmod(0o755)
        git(folder, "-c", f"core.hooksPath={hook.parent}", "commit", "-q", "--allow-empty", "-m", "A commit")
        if whole in (folder / people / "rowan-hale.md").read_text(encoding="utf-8"):
            fault(f"a page changed on a website, looked at only before a commit ({name}): the name is still on their record")


def check_samples(script: Path, tried: Path, setup) -> None:
    """The samples are dated from the day a try began, and stay so when it is asked for again."""
    def records(root: Path) -> dict[str, str]:
        return {page.relative_to(root / "records").as_posix(): page.read_text(encoding="utf-8")
                for page in sorted((root / "records").rglob("*")) if page.is_file()}

    instance, source = tried / ".centered", TOP / setup.SAMPLES
    before = records(instance)
    run(script, tried, "try", "--time-zone", "Asia/Tokyo")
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
    parser = argparse.ArgumentParser(description="Check the setup interview, and walk it in made-up instances.")
    parser.add_argument("--github", action="store_true", help="also print each fault as a GitHub annotation")
    args = parser.parse_args()
    # The made-up instances are built with git as it ships: none of the settings of whoever runs this reach them.
    # And nothing outside this machine is asked: what goes to a web address goes to a door on it that is closed.
    closed = {name: "http://127.0.0.1:9" for name in ("https_proxy", "HTTPS_PROXY", "http_proxy", "HTTP_PROXY")}
    os.environ.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_TERMINAL_PROMPT="0",
                      no_proxy="", NO_PROXY="", **closed)
    try:
        page = json.loads(PAGE.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        page = None
        fault(f"{PAGE.relative_to(TOP).as_posix()} does not read as JSON: {error}")
    setup = load(SETUP / "scripts" / "setup_instance.py")
    if page is not None:
        check_page(page, setup)
        check_hand_over(page, setup)
    if page is not None and not faults:
        with tempfile.TemporaryDirectory() as base:
            tools = Path(base) / "tools"
            tools.mkdir()
            (tools / "gh").write_text(STAND_IN.replace("BASE", base), encoding="utf-8")
            (tools / "gh").chmod(0o755)
            os.environ["PATH"] = f"{tools}{os.pathsep}{os.environ.get('PATH', '')}"
            script = SETUP / "scripts" / "setup_instance.py"
            walk("in a repository the person named", script, beside(Path(base)), page, named=True, setup=setup)
            walk("in a repository with Centered's own name", script, beside(Path(base), "plain", "centered"), page,
                 named=False, setup=setup)
            # While the person is trying it first, the ways in are worded for that.
            tried = beside(Path(base), "tried")
            run(script, tried, "try")
            check_samples(script, tried, setup)
            code, step, said = run(script, tried, "hand-over")
            if code != 2 or step or not said.endswith("Nothing was printed to say."):
                fault("an instance that is not set up: the hand-over was not refused with nothing printed")
            after_trying(script, tried, page)
            used = beside(Path(base), "opened")
            opened(script, used, page, setup)
            older_words(script, used)
            typed_by_hand(script, used)
            on_a_website(script, Path(base), page)
            places(script, Path(base), page, setup)
    for text in faults:
        print(f"::error::{text}" if args.github else text)
    if not faults:
        print("Setup welcomes the person, asks one thing at a time, and settles the place last: it writes nothing "
              "until then. An editor's own folder is not taken for something else. What it says at the end is the "
              "page's, word for word.")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
