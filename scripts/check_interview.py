#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
#
"""Check the setup interview: the page that holds it, and how the setup
script walks it, in copies made up for the purpose.

    check_interview.py [--github]

Setup asks a person a few things, and what it says and what becomes of each
answer is held on one page, skills/centered-setup/assets/interview.json. The
setup script reads it: "ask" prints one step at a time, and "start" writes the
copy's files. An assistant that cannot run the script reads the same page.

The page. Every question the script takes an answer for is there once, with
the option that holds its answer, the question as the settings page has it,
what to say, a second wording, and either a usual answer, which is the one
the script uses elsewhere, or leave to be left out, never both. The
questions with no usual come first, and what is said for one that has a
usual says what the usual is. What is said for the terms asks nothing, and
what is said for a question asks that question and no other. Every option a
reply adds is one the script takes.

The walk, in a copy that holds Centered's skills and in a folder beside the
plugin, where the question about updates is left out:

- what the person is accepting comes first, by itself, and the place is
  looked at before it is said;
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
- a reply that does not settle a step gets its second wording, once, and
  every reply to that ends the asking;
- a copy named by the person is offered that name and told what it is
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
- in copies made up for the purpose, in both shapes, the script prints the
  page's lines for what is true there, and nothing else: the names, the
  choices, a checkup, what was already kept, where the copy is kept, how
  the assistant is found next time, and what "start" found;
- a few words given by the assistant are held to a few plain words, from
  its own side, and something is said to be kept only once it is;
- it writes nothing, refuses a copy that is not set up, and prints the
  same words when run again.

The folder, beside the plugin. What an app or an editor keeps for a folder
it has opened (.claude, .vscode, .idea and the like) is not something else
of the person's: setup goes on in a folder that holds only that, leaves it
as it was and commits none of it. Anything else in the folder still stops
setup, with nothing written.

Exit codes: 0 when all is well, 1 when something is not.
"""

from __future__ import annotations

import argparse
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
SCRIPT = Path("skills") / "centered-setup" / "scripts" / "setup_copy.py"
# What a made-up person answers to each question.
GIVEN = {"called": "Rowan", "full_name": "Rowan E. Hale", "system_name": "Harbor", "assistant_name": "Sol",
         "updates": "off", "telemetry": "on"}
faults: list[str] = []


def fault(text: str) -> None:
    faults.append(text)


def load(path: Path):
    spec = importlib.util.spec_from_file_location("centered_setup_copy", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules["centered_setup_copy"] = module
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


def template(base: Path) -> Path:
    """A copy that holds Centered's skills, as someone has it just after
    copying it: the skills without their tests, the pages that come with
    them, and the samples. A git repository with no remote."""
    copy = base / "template"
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
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=copy, check=True, capture_output=True)
    return copy


def beside(base: Path, name: str = "beside") -> Path:
    """A folder beside the plugin: empty, in a repository of its own whose
    remote cannot be checked from here, named my-harbor by the person."""
    copy = base / name
    copy.mkdir()
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=copy, check=True, capture_output=True)
    subprocess.run(["git", "remote", "add", "origin", str(base / "my-harbor.git")], cwd=copy, check=True,
                   capture_output=True)
    return copy


def check_page(page: dict, setup) -> None:
    for key in ("by_hand", "terms", "opening", "usual_hint", "no_usual", "questions", "any_question",
                "after_again", "ready"):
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
            fault(f"{name}: a question always asked in a copy the person named has a usual, and words for that copy")
    terms = page.get("terms") or {}
    told = " ".join(str(terms.get(key, "")) for key in ("say", "ways_in", "ways_in_when_trying"))
    if "?" in told or any(ask in told for ask in asks):
        fault("what is said for the terms asks something: it is said by itself")
    if '"I agree"' not in str(terms.get("ways_in")) or '"I agree"' not in str(terms.get("ways_in_when_trying")):
        fault("the ways in do not say that \"I agree\" is how to agree")
    if "docs/at-your-own-risk.md" not in str(terms.get("say")):
        fault("what is said for the terms does not name docs/at-your-own-risk.md, the whole of them")


# The sentences the skill chose, which the page holds word for word.
CHOSEN = {
    "set_up": "You're set up, {called}: {choices}.",
    "just_talk": "From here you just talk. Say something like \"had lunch with Sam, she's moving in March\" and "
                 "it's kept.",
    "kept": "And I've got {kept}.",
    "checkup_daily": "I'll also look things over by myself once a day.",
    "away_here": "One thing to know: Centered is made and tested with a private repository on GitHub. Keeping your "
                 "copy only on this computer works, but it isn't something Centered allows for as it changes, so it "
                 "could stop working at any point. I can put it in a private repository on GitHub whenever you like.",
    "next_time_say": "One thing for next time: start by saying \"read AGENTS.md\", and I'll pick up from here.",
    "updates_with_the_plugin": "Centered's updates come with the plugin, so whether they arrive by themselves is "
                               "set in your app's settings for plugins.",
}
CHOSEN_CHOICES = ["updates on", "nothing sent back"]
# Lines that say one thing in more than one way: how many of each may be said at once, at least and at most.
FAMILIES = {
    ("set_up", "set_up_no_name"): (1, 1),
    ("names", "names_system", "names_assistant"): (0, 1),
    ("samples_gone",): (0, 1),
    ("records_kept",): (0, 1),
    ("just_talk", "just_talk_other_name", "kept"): (1, 1),
    ("checkup_daily", "checkup_weekly", "checkup_monthly"): (0, 1),
    ("updates_with_the_plugin",): (0, 1),
    ("no_commands_updates", "no_commands", "no_commands_updates_only"): (0, 1),
    ("not_saved",): (0, 1),
    ("away_here", "away_elsewhere"): (0, 1),
    ("next_time_say", "next_time_line", "next_time_offer", "folder", "folder_new"): (0, 1),
    ("keep_what_was_said",): (0, 1),
}
GITS_WORDS = ("git", "commit", "commits", "committed", "push", "pushed", "pull", "pulled", "branch", "branches",
              "merge", "merged", "clone", "fetch", "rebase", "remote")
FILLED = {"{called}": "Rowan", "{system_name}": "Harbor", "{assistant_name}": "Sol", "{kept}": "Maya's birthday",
          "{place}": "this project's instructions", "{folder}": "my-harbor", "{folder_in}": "your Documents folder"}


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
    """Every way the facts can stand together that can happen: beside a
    plugin there is no choice about updates and nothing about next time,
    elsewhere there is both and no new folder, and only someone who was
    trying can have told things while trying."""
    names = sorted(setup.FACTS)
    import itertools
    for values in itertools.product(*(setup.FACTS[name] for name in names)):
        facts = dict(zip(names, values))
        if facts["plugin"] != (facts["updates"] == "none") or facts["plugin"] != (facts["next_time"] == "none"):
            continue
        if facts["new_folder"] and not facts["plugin"]:
            continue
        if facts["about_updates"] and not facts["plugin"]:
            continue
        yield facts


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
        fault("hand_over: what is said of updates beside a plugin is not the sentence skill-updates has for it")
    if [each["say"] for each in part["choices"] if each["say"] in CHOSEN_CHOICES] != CHOSEN_CHOICES:
        fault("hand_over: the choices do not hold \"updates on\" and \"nothing sent back\", in that order")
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
        if facts["commands"] and any(name.startswith("no_commands") for name in said):
            fault(f"hand_over: with {facts}, a line for an assistant that cannot run commands is said by one that can")
            return
        if "left out" in text and "checkup is left out" in text.replace("regular ", "") and facts["checkup"] != "none":
            fault(f"hand_over: with {facts}, a checkup is said to run by itself and to be left out")
            return
    if seen < 1000:
        fault(f"hand_over: only {seen} ways the facts can stand were looked at")


def adds(page: dict) -> list[str]:
    """Every set of options a reply on the page says to add."""
    replies = [*page["terms"]["replies"], *page["terms"]["replies_again"], *page["any_question"]]
    for question in page["questions"]:
        replies += [*question["replies"], *question.get("replies_when_named", [])]
    return sorted({reply["add"] for reply in replies if reply.get("add")})


def walk(shape: str, script: Path, copy: Path, page: dict, plugin: bool, setup=None) -> None:
    """Walk the interview in one made-up copy, leaving it as it was."""
    vouched = ["--attested"] if plugin else []
    asked = [question for question in page["questions"] if not (plugin and question.get("without_plugin"))]
    names = [question["name"] for question in asked]
    by_name = {question["name"]: question for question in asked}
    # The folder beside the plugin is in a repository the person named.
    by_rest = [question["name"] for question in asked
               if "usual" in question and not (plugin and question.get("asked_when_named"))]
    not_by_rest = [name for name in names if name not in by_rest]
    before = holds(copy)

    def first_words(name: str) -> str:
        words = by_name[name].get("say_when_named") if plugin else None
        return (words or by_name[name]["say"]).replace("{name}", "my-harbor").replace("{offered}", "My Harbor")

    def own(name: str) -> list[str]:
        return [by_name[name]["option"], GIVEN[name]]

    def ask(*words: str) -> tuple[int, dict, str]:
        return run(script, copy, "ask", *vouched, *words)

    # What the person is accepting comes first, by itself.
    code, step, _ = ask()
    terms = page["terms"]
    if code != 0 or step.get("step") != "terms" or step.get("say") != f"{terms['say']}\n\n{terms['ways_in']}":
        fault(f"{shape}: the first step is not what the person is accepting, as the page words it")
    if step.get("left") != len(names):
        fault(f"{shape}: before anything is settled, {step.get('left')} questions are open, not {len(names)}")
    if plugin:
        code, step, _ = run(script, copy, "ask")
        if code != 4 or step.get("step") != "stop":
            fault(f"{shape}: the terms were said before it was known that the place is private")
    code, step, _ = ask("--unclear")
    if step.get("say") != terms["again"] or [reply.get("add") for reply in step.get("replies", [])][:1] != ["--accepted"]:
        fault(f"{shape}: a reply that is not agreeing does not get the second wording of the terms")

    # Agreeing settles no question.
    code, step, _ = ask("--accepted")
    if code != 0 or step.get("step") != "question" or step.get("question") != names[0] \
            or step.get("left") != len(names):
        fault(f"{shape}: after \"I agree\" alone, the first question is not asked with every one still open")
    if not str(step.get("say", "")).startswith(page["opening"]):
        fault(f"{shape}: the first question does not open with the page's opening")
    if shlex.split(step.get("so_far", "")) != ["--accepted", *vouched]:
        fault(f"{shape}: after \"I agree\" alone, so_far holds more than the agreement: {step.get('so_far')}")
    old = ["--accepted", *vouched, "--telemetry", "off", *([] if plugin else ["--updates", "on"])]
    code, _, said = run(script, copy, "start", *old)
    if code != 2 or not all(name in said for name in ("called", "full_name", "system_name", "assistant_name")):
        fault(f"{shape}: start with nothing but agreement and the two choices did not refuse, naming what is open")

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
    # never settles what to call a copy the person named.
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
    if plugin:
        if step.get("question") != "system_name" or step.get("left") != 1 \
                or step.get("say") != first_words("system_name"):
            fault(f"{shape}: the usual for the rest settled what to call a copy the person named")
        code, _, said = run(script, copy, "start", "--accepted", *vouched, "--usual", "rest", "--skipped", *no_usual)
        if code != 2 or "system_name" not in said:
            fault(f"{shape}: start took the usual for the rest as the name of a copy the person named")
        code, step, _ = ask("--accepted", "--usual", "system_name", "rest", "--skipped", *no_usual)
    usual = {name: by_name[name].get("usual", "") for name in names}
    if step.get("step") != "ready" or step.get("settled") != usual:
        fault(f"{shape}: the usual for the rest, with the names left out, is not ready with the usual answers")
    plain = shlex.split(step.get("start", ""))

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

    # A copy the person named is offered that name, and told what it is
    # called otherwise. Saying "the usual for the rest" there brings the
    # second wording, since it cannot say which of the two they mean.
    named = ["--accepted", *own("called"), *own("full_name")]
    code, step, _ = ask(*named)
    offered = [reply.get("add") for reply in step.get("replies", [])]
    if not plugin and ("Harbor" in str(step.get("say")) or "--usual system_name" not in offered
                       or "--usual rest" not in offered):
        fault(f"{shape}: a copy with no name of its own is offered one, or is not offered the usual")
    if plugin:
        if "My Harbor" not in str(step.get("say")) or '--system-name "My Harbor"' not in offered:
            fault(f"{shape}: a copy named my-harbor is not offered My Harbor as its name")
        if by_name["system_name"]["usual"] not in str(step.get("say")) or "--usual system_name" not in offered:
            fault(f"{shape}: a copy the person named is not told what it is called otherwise")
        if "--usual rest" in offered or "--usual rest --unclear" not in offered:
            fault(f"{shape}: at the name of a copy the person named, the usual for the rest settles it unasked")
        again = by_name["system_name"]["again_when_named"].replace("{offered}", "My Harbor")
        code, step, _ = ask(*named, "--usual", "rest", "--unclear")
        if step.get("question") != "system_name" or step.get("say") != again or step.get("left") != 1:
            fault(f"{shape}: the usual for the rest, said at the name of a copy the person named, is not asked about")

    # Every option a reply adds is one the script takes.
    for words in adds(page):
        code, _, said = ask("--accepted", *shlex.split(words))
        if code != 0 and not (plugin and "--updates off" in words):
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
        code, _, said = run(made / SCRIPT if not plugin else script, made, "start", *words)
        if code != 0:
            fault(f"{shape}: start refused the options ask gave when it was ready ({said[:160]})")
            continue
        settings = (made / "settings.md").read_text(encoding="utf-8")
        for name, value in expected.items():
            if f"\n{name}: {value}".rstrip() + "\n" not in settings:
                fault(f"{shape}: settings.md does not hold {name} as it was settled ({value!r})")
        if plugin and "\nupdates:" in settings:
            fault(f"{shape}: settings.md holds a choice about updates, which the app brings")
        if not json.loads((made / "manifest.json").read_text(encoding="utf-8")).get("accepted"):
            fault(f"{shape}: manifest.json does not note that the terms were accepted")
        code, _, _ = run(made / SCRIPT if not plugin else script, made, "ask", *vouched)
        if code != 1:
            fault(f"{shape}: ask began again in a copy that is set up")
        closing(f"{shape}, {label}", made / SCRIPT if not plugin else script, made, page, setup, plugin, expected)


def git(folder: Path, *words: str) -> str:
    done = subprocess.run(["git", *words], cwd=folder, capture_output=True, text=True, encoding="utf-8")
    return done.stdout.strip()


def closing(shape: str, script: Path, made: Path, page: dict, setup, plugin: bool, given: dict) -> None:
    """What the script says at the end, in a copy that start has just set
    up with the answers given: the page's lines for what is true there."""
    part = page["hand_over"]
    by_name = {line["name"]: line for line in part["lines"]}
    choices = ([] if plugin else [f"updates {given['updates']}"]) \
        + ["a short summary may go back" if given["telemetry"] == "on" else "nothing sent back"]
    system, assistant = given.get("system_name", ""), given.get("assistant_name", "")
    fills = {"{called}": given.get("called", ""), "{choices}": ", ".join(choices), "{system_name}": system,
             "{assistant_name}": assistant, "{folder}": made.name}
    opening = ["set_up" if given.get("called") else "set_up_no_name"]
    named = (system.lower() != "centered", assistant.lower() != "ef")
    opening += {(True, True): ["names"], (True, False): ["names_system"], (False, True): ["names_assistant"]}.get(
        named, [])
    # A made-up copy is kept in a folder on this machine or nowhere, and a folder never reads as GitHub.
    away = ["away_elsewhere" if git(made, "remote") else "away_here"]
    found = ["folder"] if plugin else []
    how = [] if plugin else ["--next-time", "reads"]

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
    if plugin:
        refused("told how the assistant is found next time, beside a plugin", "--next-time", "reads")
        expect("with a folder made in this conversation", ["--folder-in", "your Documents folder"],
               [*opening, "just_talk", *away, "folder_new"], {"{folder_in}": "your Documents folder"})
        expect("where they said something about updates", ["--about-updates"],
               [*opening, "just_talk", "updates_with_the_plugin", *away, *found])
        refused("a new folder's place named from the person's side", "--folder-in", "my Documents folder")
    else:
        refused("not told how the assistant is found next time")
        refused("told that they spoke of updates, where the first line says what they chose", *how, "--about-updates")
        refused("told where a new folder is, away from a plugin", *how, "--folder-in", "your Documents folder")
        refused("a place named from the person's side", "--next-time", "line", "--place", "my project notes")
        refused("a line to put somewhere, and no place", "--next-time", "line")
        refused("a place, and no line to put there", *how, "--place", "this project's instructions")
        expect("where the platform reads nothing", ["--next-time", "say"], [*plainly, "next_time_say"])
        for way in ("line", "offer"):
            expect(f"where the platform keeps instructions elsewhere ({way})",
                   ["--next-time", way, "--place", "this project's instructions"], [*plainly, f"next_time_{way}"],
                   {"{place}": "this project's instructions"})
        refused("a place that is not a few plain words", "--next-time", "line", "--place", "the \"rules\" box")
    # An option that belongs to another action is refused by its name, and never passed over without a word.
    for option in (["--called", "Rowan"], ["--updates", "on"], ["--usual", "rest"], ["--unclear"]):
        code, step, said = run(script, made, "hand-over", *how, *option)
        if code != 2 or step or option[0] not in said or "\n" in said or not said.endswith("Nothing was printed to say."):
            fault(f"{shape}, the hand-over, given {option[0]}, which belongs to another action: it was not refused "
                  f"in one line that names it, with nothing printed ({code} {said[:120]})")
    # Something is said to be kept only once it is, and in a few words from the assistant's side.
    refused("something named as kept before anything is", *how, "--kept", "Maya's birthday")
    record = made / "records" / "personhood" / "people" / "maya-okafor.md"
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
    # A settings page the script cannot read ends in one plain line, never in a traceback.
    page_of_theirs = made / "settings.md"
    as_it_was = page_of_theirs.read_bytes()
    page_of_theirs.write_bytes(as_it_was + "\n<!-- caf\u00e9 -->\n".encode("latin-1"))
    code, step, said = run(script, made, "hand-over", *how)
    page_of_theirs.write_bytes(as_it_was)
    if code != 2 or step or "Traceback" in said or not said.endswith("Nothing was printed to say."):
        fault(f"{shape}, the hand-over, with a settings page that is not UTF-8: it did not end in one plain line "
              f"({code} {said[:160]})")
    if (holds(made), git(made, "config", "--local", "--list"), git(made, "rev-parse", "HEAD")) != before:
        fault(f"{shape}, the hand-over: it wrote something, or changed what git holds")
    # A checkup that runs by itself is said, as often as it runs; and setup that is not saved is said too.
    for often in ("daily", "weekly", "monthly"):
        run(script, made, "set", "checkup", often)
        git(made, "commit", "-q", "--no-verify", "-am", f"copy: a checkup, {often}")
        with_checkup = [*opening, "just_talk", f"checkup_{often}", *away, *found]
        expect(f"with a checkup {often}", how, with_checkup)
    run(script, made, "set", "checkup", "off")
    expect("with a change to the settings page that is not saved", how, [*opening, "just_talk", "not_saved", *away,
                                                                           *found])
    git(made, "commit", "-q", "--no-verify", "-am", "copy: no checkup")
    expect("once that is saved", how, plainly)
    # A settings page that a rule of the person's own keeps out of git is not saved, though git has nothing waiting.
    rules = made / ".git" / "info" / "exclude"
    rules_were = rules.read_text(encoding="utf-8") if rules.is_file() else ""
    rules.parent.mkdir(exist_ok=True)
    rules.write_text(rules_were + "settings.md\n", encoding="utf-8")
    git(made, "rm", "-q", "--cached", "settings.md")
    git(made, "commit", "-q", "--no-verify", "-m", "copy: a rule of their own")
    if git(made, "status", "--porcelain") or not (made / "settings.md").is_file():
        fault(f"{shape}, the hand-over: the made-up copy whose settings page git leaves out was not made")
    expect("with a settings page that a rule of the person's own keeps out of git", how,
           [*opening, "just_talk", "not_saved", *away, *found])
    rules.write_text(rules_were, encoding="utf-8")
    git(made, "add", "settings.md")
    git(made, "commit", "-q", "--no-verify", "-m", "copy: the settings page again")
    expect("once the page is in git again", how, plainly)
    # Where the copy is kept is told from its address alone, and nothing outside this machine is asked.
    was = git(made, "remote", "get-url", "origin")
    git(made, "remote", "remove" if was else "add", "origin", *([] if was else ["/srv/made-up/my-harbor.git"]))
    for address, lines in (("/srv/made-up/my-harbor.git", ["away_elsewhere"]),
                           ("https://github.com/made_up/my-harbor.git", []), ("", ["away_here"])):
        if address:
            git(made, "remote", "add", "origin", address)
        expect(f"kept at {address or 'no address'}", how, [*opening, "just_talk", *lines, *found])
        git(made, "remote", "remove", "origin")
    if was:
        git(made, "remote", "add", "origin", was)


def after_trying(tried: Path, page: dict) -> None:
    """A copy the person was looking round in, with a record of their own
    already there, set up by someone called Sam who gave both names."""
    shape = "a copy that was tried first"
    part = page["hand_over"]
    script = tried / SCRIPT
    own = tried / "records" / "personhood" / "people" / "alex-kim.md"
    own.parent.mkdir(parents=True, exist_ok=True)
    own.write_text("---\nname: Alex Kim\n---\n\n# Alex Kim\n", encoding="utf-8")
    code, _, said = run(script, tried, "start", "--accepted", "--called", "Sam", "--full-name", "Sam Rivera",
                        "--system-name", "Harbor", "--assistant-name", "Sol!", "--updates", "on", "--telemetry", "off")
    if code != 0:
        fault(f"{shape}: start refused ({said[:160]})")
        return
    if (git(tried, "config", "--local", "--get", "centered.setup.tried"),
            git(tried, "config", "--local", "--get", "centered.setup.ownrecords")) != ("true", "1"):
        fault(f"{shape}: start did not keep, for the hand-over, that the person was trying and had a record here")
    by_name = {line["name"]: line["say"] for line in part["lines"]}
    first = " ".join([by_name["set_up"].replace("{called}", "Sam").replace("{choices}", "updates on, nothing sent back"),
                      "This is Harbor now, and I'm Sol!", by_name["samples_gone"], by_name["records_kept"],
                      by_name["just_talk_other_name"]])
    names = ["set_up", "names", "samples_gone", "records_kept", "just_talk_other_name", "away_here"]
    code, step, said = run(script, tried, "hand-over", "--next-time", "reads")
    if code != 0 or step.get("lines") != names or step.get("say") != f"{first}\n\n{by_name['away_here']}":
        fault(f"{shape}: the hand-over does not say that the samples are gone and their own records kept, give "
              f"both names their place, or keep the made-up friend's name off the person's own: {step.get('lines')} "
              f"{said[:120]}")
    if "Sam," not in by_name["just_talk"] or "Sam" in by_name["just_talk_other_name"]:
        fault("hand_over: the example names Sam, and its other wording does not")
    code, step, _ = run(script, tried, "hand-over", "--next-time", "reads", "--told-while-trying")
    if code != 0 or step.get("lines") != [*names, "keep_what_was_said"] or step.get("then") != part[
            "then_with_a_question"] or not str(step.get("say")).endswith(by_name["keep_what_was_said"]):
        fault(f"{shape}: told that things were said while trying, the hand-over does not end with the one question "
              "about keeping them, and say to wait for the reply")
    # In a clone made since, what start found is not known, and neither line is said.
    clone = tried.with_name("tried-cloned")
    subprocess.run(["git", "clone", "-q", str(tried), str(clone)], check=True, capture_output=True)
    code, step, _ = run(clone / SCRIPT, clone, "hand-over", "--next-time", "reads")
    if code != 0 or {"samples_gone", "records_kept"} & set(step.get("lines", [])):
        fault(f"{shape}: in a clone made since, the hand-over says what only start could know")


def opened(script: Path, folder: Path, page: dict, setup) -> None:
    """A folder beside the plugin that apps and editors have had open: each
    has left its own folder there, with a page of its settings."""
    shape = "a folder an editor has opened"
    # Two editors' folders are named here, so that neither can drop out of the script's list unseen.
    names = sorted(setup.APP_FOLDERS | setup.EDITOR_FOLDERS | {".vscode", ".idea"})
    left = [f"{name}/settings.json" for name in names]
    for shown in left:
        (folder / shown).parent.mkdir()
        (folder / shown).write_text("{}\n", encoding="utf-8")
    answers = ["--accepted", "--attested", *(word for question in page["questions"]
                                             if not question.get("without_plugin")
                                             for word in (question["option"], GIVEN[question["name"]]))]
    before = holds(folder)
    _, found, _ = run(script, folder, "look")
    code, step, _ = run(script, folder, "ask", "--attested")
    if found.get("others") != 0 or code != 0 or step.get("step") != "terms":
        fault(f"{shape}: what apps and editors keep there is taken for something else, and setup does not go on")

    # Anything else in the folder still stops setup, and nothing is written.
    (folder / "notes.txt").write_text("Something of the person's own.\n", encoding="utf-8")
    _, found, _ = run(script, folder, "look")
    code, step, _ = run(script, folder, "ask", "--attested")
    if found.get("others") != 1 or code != 5 or step.get("step") != "stop":
        fault(f"{shape}: with something else there as well, ask does not stop")
    code, _, _ = run(script, folder, "start", *answers)
    (folder / "notes.txt").unlink()
    if code != 5 or holds(folder) != before:
        fault(f"{shape}: with something else there as well, start did not refuse, or wrote something")

    # Setup leaves what was there as it was, and commits none of it.
    code, _, said = run(script, folder, "start", *answers)
    if code != 0 or not (folder / "manifest.json").is_file():
        fault(f"{shape}: start refused a folder that holds nothing else ({said[:160]})")
        return
    after = holds(folder)
    if any(after.get(shown) != before[shown] for shown in left):
        fault(f"{shape}: setup changed or removed what an app or an editor kept there")
    kept = subprocess.run(["git", "ls-files", "-z"], cwd=folder, capture_output=True).stdout.decode("utf-8")
    kept = kept.split("\0")
    if "manifest.json" not in kept or any(shown in kept for shown in left):
        fault(f"{shape}: setup did not commit what it wrote, or committed what an app or an editor kept there")


def main() -> int:
    parser = argparse.ArgumentParser(description="Check the setup interview, and walk it in made-up copies.")
    parser.add_argument("--github", action="store_true", help="also print each fault as a GitHub annotation")
    args = parser.parse_args()
    # The made-up copies are built with git as it ships: none of the settings of whoever runs this reach them.
    os.environ.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_TERMINAL_PROMPT="0")
    try:
        page = json.loads(PAGE.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        page = None
        fault(f"{PAGE.relative_to(TOP).as_posix()} does not read as JSON: {error}")
    setup = load(SETUP / "scripts" / "setup_copy.py")
    if page is not None:
        check_page(page, setup)
        check_hand_over(page, setup)
    if page is not None and not faults:
        with tempfile.TemporaryDirectory() as base:
            copy = template(Path(base))
            walk("a copy of the template", copy / SCRIPT, copy, page, plugin=False, setup=setup)
            # While the person is trying it first, the ways in are worded for that.
            run(copy / SCRIPT, copy, "try")
            code, step, _ = run(copy / SCRIPT, copy, "ask")
            if step.get("say") != f"{page['terms']['say']}\n\n{page['terms']['ways_in_when_trying']}":
                fault("a copy being tried: the ways in are not worded for someone who has been looking round")
            code, step, said = run(copy / SCRIPT, copy, "hand-over", "--next-time", "reads")
            if code != 2 or step or not said.endswith("Nothing was printed to say."):
                fault("a copy that is not set up: the hand-over was not refused with nothing printed")
            tried = copy.with_name("tried")
            shutil.copytree(copy, tried, symlinks=True)
            after_trying(tried, page)
            walk("beside the plugin", SETUP / "scripts" / "setup_copy.py", beside(Path(base)), page, plugin=True,
                 setup=setup)
            opened(SETUP / "scripts" / "setup_copy.py", beside(Path(base), "opened"), page, setup)
    for text in faults:
        print(f"::error::{text}" if args.github else text)
    if not faults:
        print("Setup asks one thing at a time, and writes nothing until every question is settled, in both shapes. "
              "An editor's own folder is not taken for something else. What it says at the end is the page's, word "
              "for word.")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
