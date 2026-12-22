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


def adds(page: dict) -> list[str]:
    """Every set of options a reply on the page says to add."""
    replies = [*page["terms"]["replies"], *page["terms"]["replies_again"], *page["any_question"]]
    for question in page["questions"]:
        replies += [*question["replies"], *question.get("replies_when_named", [])]
    return sorted({reply["add"] for reply in replies if reply.get("add")})


def walk(shape: str, script: Path, copy: Path, page: dict, plugin: bool) -> None:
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
    try:
        page = json.loads(PAGE.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        page = None
        fault(f"{PAGE.relative_to(TOP).as_posix()} does not read as JSON: {error}")
    setup = load(SETUP / "scripts" / "setup_copy.py")
    if page is not None:
        check_page(page, setup)
    if page is not None and not faults:
        with tempfile.TemporaryDirectory() as base:
            copy = template(Path(base))
            walk("a copy of the template", copy / SCRIPT, copy, page, plugin=False)
            # While the person is trying it first, the ways in are worded for that.
            run(copy / SCRIPT, copy, "try")
            code, step, _ = run(copy / SCRIPT, copy, "ask")
            if step.get("say") != f"{page['terms']['say']}\n\n{page['terms']['ways_in_when_trying']}":
                fault("a copy being tried: the ways in are not worded for someone who has been looking round")
            walk("beside the plugin", SETUP / "scripts" / "setup_copy.py", beside(Path(base)), page, plugin=True)
            opened(SETUP / "scripts" / "setup_copy.py", beside(Path(base), "opened"), page, setup)
    for text in faults:
        print(f"::error::{text}" if args.github else text)
    if not faults:
        print("Setup asks one thing at a time, and writes nothing until every question is settled, in both shapes. "
              "An editor's own folder is not taken for something else.")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
