#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
#
"""Check the way of a usage report, from a made-up instance to the totals.

    check_usage.py [--github]

Nothing is sent anywhere: a stand-in on this machine takes the reports in, and
the program shown on docs/usage-relay.md is run here, in Node.js. What is tried:

- nothing is sent for a person who did not say yes, who has not been told yet
  that reports are sent, or who held one back, and nothing from an instance
  that is made up;
- one report goes for each month that has ended since they said yes, once, and
  is marked sent only when it was taken in. One that could not go stays, and
  goes the next time;
- nothing from before they said yes is counted, in whatever place and time zone
  it was saved, and whenever it was joined in: not after a stop and a second
  yes, and not where a clock was wrong;
- a report has the parts that docs/usage-report.md shows and no other, names no
  skill but Centered's own, and takes along nothing written into its file;
- the program takes in those reports, and refuses each of them with one thing
  in it changed. Nobody but our own job can read them or delete them;
- the totals say what the reports said, and a report that comes twice is not
  counted twice.

Exit codes: 0 when all is well, 1 when something is not.
"""

from __future__ import annotations

import argparse
import contextlib
import importlib.util
import io
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import date, timedelta
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from threading import Thread

TOP = Path(__file__).resolve().parent.parent
C = ".centered"  # the one folder, at the top of a person's repository, that holds their instance
PUBLISHED = {skill["name"]: skill for skill in json.loads((TOP / "skills" / "catalog.json").read_text(encoding="utf-8"))["skills"]}
OURS = PUBLISHED["improvement-reports"]["version"]
faults: list[str] = []


def load(path: Path):
    spec = importlib.util.spec_from_file_location(f"centered_{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


reports = load(TOP / "skills" / "improvement-reports" / "scripts" / "usage_report.py")
EARLIEST, EARLIER, LAST = reports.ended(date.today())


def same(what: str, found, wanted) -> None:
    if found != wanted:
        faults.append(f"{what}: {found}, and not {wanted}")


def block(page: str, language: str) -> str:
    """The one block of code in this language on a page in docs/."""
    return re.search(rf"^```{language}\n(.*?)^```$", (TOP / "docs" / page).read_text(encoding="utf-8"), re.S | re.M).group(1)


class StandIn(BaseHTTPRequestHandler):
    """Takes a report in where the website would, and answers as it is told to."""
    answer = 202
    taken: list[dict] = []

    def do_POST(self) -> None:
        body = self.rfile.read(int(self.headers["Content-Length"]))
        self.taken.append({"body": body.decode(), "type": self.headers["Content-Type"], "from": self.headers["User-Agent"]})
        if self.answer is None:
            return  # and nobody answers
        self.send_response(self.answer)
        self.send_header("Location", "/a-page")
        self.end_headers()

    def do_GET(self) -> None:
        self.send_response(200)
        self.end_headers()

    def log_message(self, *_) -> None:
        pass


def git(where: Path, *args: str, day: str = LAST + "-01", written: str = "") -> None:
    when, written = (each if "T" in each else f"{each}T12:00:00+00:00" for each in (day, written or day))
    subprocess.run(["git", *args], cwd=where, check=True, capture_output=True,
                   env={**os.environ, "GIT_AUTHOR_DATE": written, "GIT_COMMITTER_DATE": when})


def instance(top: Path, telemetry: str = "on", version: str = OURS, address: str = "sam@example.org", **more) -> Path:
    """An instance set up three months ago, whose person came to this answer a month later."""
    copy = top / C
    skill = copy / "skills" / "harbor-log-user"
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text('---\nname: harbor-log-user\nmetadata:\n  centered-enhances: "people someone-elses"\n---\n', encoding="utf-8")
    listed = [{"name": "people", "type": "core", "version": "1.6.1"}, {"name": "improvement-reports", "type": "core", "version": version},
              {"name": "harbor-log-user", "type": "user", "version": "0.1.0"}, {"name": "someone-elses", "type": "shared", "version": "1.0.0"}]
    (copy / "manifest.json").write_text(json.dumps({"skills": listed, **more}), encoding="utf-8")
    git(top, "init", "--quiet")
    for name, value in (("user.name", "Sam Rivera"), ("user.email", address), ("commit.gpgsign", "false")):
        git(top, "config", name, value)

    def keep(day: str, message: str, path: str = f"{C}/records/log.md") -> None:
        (top / path).parent.mkdir(parents=True, exist_ok=True)
        with (top / path).open("a", encoding="utf-8") as page:
            page.write(f"{message}\n")
        git(top, "add", "--all")
        git(top, "commit", "--quiet", "--message", message, day=day)

    settings = copy / "settings.md"
    settings.write_text("telemetry: off\n", encoding="utf-8")
    keep(f"{EARLIEST}-02", "instance: set up\n\nSkill: centered-setup 0.38.0")
    keep(f"{EARLIER}-03", "people: add Maya, before they said yes\n\nSkill: people 1.6.0")
    settings.write_text(f"telemetry: {telemetry}\n", encoding="utf-8")
    keep(f"{EARLIER}-04", "instance: their answer about reports\n\nSkill: centered-setup 0.38.0")
    keep(f"{EARLIER}-05", "people: tea with Maya Okafor\n\nSkill: people 1.6.1\nSkill: harbor-log-user 0.1.0")
    keep(f"{EARLIER}-06", "people: what Maya likes\n\nSkill: people 1.6.1")
    keep(f"{EARLIER}-07", "harbor: high water at 7 Nowhere Lane\n\nMade-with: Lantern Notes")
    keep(f"{EARLIER}-08", "log: from elsewhere\n\nSkill: someone-elses 1.0.0")
    keep(f"{EARLIER}-09", "checkup: put three things right\n\nFault: people, guessed detail (1)\nFault: harbor-log-user, wrong fields (2)\n"
                          "Fault: people, tea with maya (9)\n\nSkill: system-checkup 0.31.3")
    keep(f"{EARLIER}-10", "a poem, which is none of Centered's\n\nSkill: people 1.6.1", "Writing/Poems/Harbor.md")
    keep(f"{LAST}-05", "people: a walk with Maya\n\nSkill: people 1.6.1")
    return copy


def run(copy: Path, action: str = "send") -> tuple[int, dict, int]:
    """What the script says, and how many reports it tried to send."""
    before, said = len(StandIn.taken), io.StringIO()
    sys.argv = ["usage_report.py", action, "--copy", str(copy)]
    with contextlib.redirect_stdout(said), contextlib.redirect_stderr(io.StringIO()):
        code = reports.main()
    return code, json.loads(said.getvalue() or "{}"), len(StandIn.taken) - before


def check_sending(base: Path) -> list[dict]:
    """Who sends a report, when, and what stays behind. Returns the reports that went."""
    server = HTTPServer(("127.0.0.1", 0), StandIn)
    Thread(target=server.serve_forever, daemon=True).start()
    os.environ["no_proxy"] = "127.0.0.1"
    reports.PLACE = f"http://127.0.0.1:{server.server_port}/"
    both = [f"{reports.FOLDER}/{month}.json" for month in (EARLIER, LAST)]

    same("where the person did not say yes", run(instance(base / "no", telemetry="off")), (4, {}, 0))
    untold = {"move": reports.MOVE}
    same("with a version from before reports were sent", run(instance(base / "before", version="0.3.9")), (0, untold, 0))
    waits = [{"skill": "improvement-reports", "version": "0.4.0", "read": reports.MOVE}]
    same("where the person was not told yet", run(instance(base / "untold", moves=waits)), (0, untold, 0))
    if not (TOP / reports.MOVE).is_file():
        faults.append(f"{reports.MOVE} is not there")
    same("in an instance that is made up", run(instance(base / "made-up", address="sam@example.invalid")), (0, {"waiting": both}, 0))

    copy = instance(base / "yes")
    for answer, what, tried in ((None, "where nobody answers", 1), (500, "where the website has a fault", 2),
                                (400, "where a report is refused", 2), (302, "where a page is shown in its place", 2)):
        StandIn.answer = answer
        same(what, run(copy), (0, {"waiting": both}, tried))
        same(f"{what}, a report is marked", {json.loads((copy / name).read_text(encoding="utf-8"))["state"] for name in both}, {"ready"})
    for name in both:
        written = json.loads((copy / name).read_text(encoding="utf-8"))
        written["used"].append({"name": "maya-okafor", "version": "1.0.0", "commits": 1})
        (copy / name).write_text(json.dumps({**written, "notes": "Maya's own words"}), encoding="utf-8")
    StandIn.answer = 202
    same("where the reports are taken in", run(copy), (0, {"sent": both}, 2))
    gone = StandIn.taken[-2:]
    same("how a report goes", {(each["type"], each["from"]) for each in gone}, {("application/json", "Centered")})
    same("the copies that are kept", [json.loads((copy / name).read_text(encoding="utf-8")) for name in both],
         [{"state": "sent", **json.loads(each["body"])} for each in gone])
    same("once they have gone", run(copy), (0, {}, 0))

    held = instance(base / "held")
    (held / both[1]).parent.mkdir(parents=True)
    (held / both[1]).write_text('{"state": "cancelled"}\n', encoding="utf-8")
    same("where one was held back", run(held), (0, {"sent": both[:1]}, 1))
    git(held.parent, "add", "--all")
    git(held.parent, "commit", "--quiet", "--message", "reports: one")
    git(base, "clone", "--quiet", "--depth", "3", (base / "held").as_uri(), "cut-short")
    (base / "held").rename(base / "away")
    git(base / "cut-short", "rm", "-r", "--quiet", f"{C}/reports")
    same("where part of the history cannot be had", run(base / "cut-short"), (0, {}, 0))
    server.shutdown()
    return [json.loads(each["body"]) for each in gone]


def counted(top: Path, zone: str, *steps: tuple) -> dict[str, int]:
    """A made-up instance used from two places, here and elsewhere, step by step. Returns how many changes each report counts."""
    copy, places = top / C, []
    copy.mkdir(parents=True)
    (copy / "manifest.json").write_text(json.dumps({"skills": [{"name": "improvement-reports", "type": "core", "version": OURS}]}), encoding="utf-8")
    git(top, "init", "--quiet")
    for name, value in (("user.name", "Sam Rivera"), ("user.email", "sam@example.invalid"), ("commit.gpgsign", "false")):
        git(top, "config", name, value)
    for number, (place, what, day, *written) in enumerate([("here", "off", f"{EARLIEST}-02"), *steps]):
        git(top, "checkout", "--quiet", *([] if place in places else ["-b"]), place)
        places = sorted({*places, place})
        if what == "join":  # what the other place has saved is brought in
            git(top, "merge", "--quiet", "--no-ff", "--no-edit", next(each for each in places if each != place), day=day)
            continue
        if what in ("on", "off"):
            (copy / "settings.md").write_text(f"telemetry: {what}\ntime_zone: {zone}\n", encoding="utf-8")
        else:
            (copy / f"{number}.md").write_text(f"{what}\n", encoding="utf-8")
        if day:
            git(top, "add", "--all")
            git(top, "commit", "--quiet", "--message", f"{what}\n\nSkill: people 1.6.1", day=day, written="".join(written))
    run(copy)
    made = (json.loads(page.read_text(encoding="utf-8")) for page in sorted((copy / reports.FOLDER).glob("*.json")))
    return {report["month"]: sum(each["commits"] for each in report["used"]) for report in made}


def check_from_the_yes(base: Path) -> None:
    """What was saved before the person said yes, in another place or by another clock, and joined in after it."""
    yes, join, later = ("here", "on", f"{LAST}-10"), ("here", "join", f"{LAST}-12"), ("here", "a walk", f"{LAST}-13")
    last_day = date.fromisoformat(f"{LAST}-01") - timedelta(days=1)
    for number, (what, zone, steps, wanted) in enumerate((
        ("saved elsewhere a month before the yes", "", [("elsewhere", "tea", f"{EARLIER}-20"), yes, join, later], {LAST: 1}),
        ("saved elsewhere after the yes", "", [("elsewhere", "tea", f"{LAST}-11"), yes, join, later], {LAST: 2}),
        ("saved elsewhere on the day of the yes by its own zone, and hours before it", "",
         [("elsewhere", "tea", f"{LAST}-10T07:30:00+14:00"), ("here", "on", f"{LAST}-10T00:30:00+01:00"), join, later], {LAST: 1}),
        ("a yes on the first of a month where the person is, and on the last of the one before where it was saved", "Pacific/Auckland",
         [("here", "on", f"{last_day}T12:30:00+00:00"), ("here", "tea", f"{last_day}T13:00:00+00:00")], {}),
        ("a second yes, where another place never heard of the stop", "",
         [("here", "on", f"{EARLIER}-02"), ("elsewhere", "tea", f"{EARLIER}-20"), ("here", "off", f"{EARLIER}-10"), yes,
          ("elsewhere", "join", f"{LAST}-12"), ("elsewhere", "a walk", f"{LAST}-13")], {LAST: 1}),
        ("a second yes that is not saved yet", "",
         [("here", "on", f"{EARLIER}-02"), ("here", "off", f"{EARLIER}-10"), ("here", "tea", f"{LAST}-10"), ("here", "on", "")], {}),
        ("a stop, and a yes from before it that was written anew since in a place that never heard of it", "",
         [("elsewhere", "on", f"{LAST}-10", f"{LAST}-03"), ("here", "on", f"{LAST}-05"), ("here", "off", f"{LAST}-08"), join, later], {}),
        ("a yes saved by a clock that was years behind", "",
         [("here", "tea", f"{LAST}-03"), ("elsewhere", "tea", f"{LAST}-08"), ("here", "on", "2020-01-01"), join, later], {LAST: 1}),
        ("saved before the yes, and written anew on top of it", "", [yes, ("here", "tea", f"{LAST}-12", f"{EARLIER}-20"), later], {LAST: 1}),
    )):
        same(f"what the reports count, {what}", counted(base / f"yes-{number}", zone or "Europe/London", *steps), wanted)


def parts(value):
    """The shape of a report: its parts, and what is in them, without the values."""
    if isinstance(value, dict):
        return {name: parts(each) for name, each in value.items()}
    return [parts(each) for each in value[:1]] if isinstance(value, list) else type(value).__name__


def check_holds(earlier: dict, last: dict, shown: dict) -> None:
    same("the parts of a report", parts({**earlier, "changed_for_themselves": shown["changed_for_themselves"]}), parts(shown))
    same("a report about the month they said yes in", earlier, {
        "report_version": shown["report_version"], "month": EARLIER,
        "installed": [{"name": "improvement-reports", "type": "core", "version": OURS}, {"name": "people", "type": "core", "version": "1.6.1"}],
        "used": [{"name": "people", "version": "1.6.1", "commits": 2}, {"name": "system-checkup", "version": "0.31.3", "commits": 1}],
        "user_skills": {"installed": 1, "commits": 2},
        "faults": [{"skill": "not known", "kind": "no skill line", "count": 1}, {"skill": "people", "kind": "guessed detail", "count": 1},
                   {"skill": "user skill", "kind": "wrong fields", "count": 2}],
        "changed_for_themselves": {"overridden": [], "enhanced": ["people"]},
    })
    same("what was used in the month after", (last["month"], last["used"]), (LAST, [{"name": "people", "version": "1.6.1", "commits": 1}]))


# Runs the program from docs/usage-relay.md, with a store, a clock and a GitHub of our own around it.
DRIVER = """
import { readFileSync } from "node:fs"
import * as relay from "./relay.mjs"
const { reports, broken, page } = JSON.parse(readFileSync("cases.json", "utf8"))
const address = "https://fourcornercircle.com/usage-report"
const kept = new Map(), ends = []
const USAGE_REPORTS = {
  put: async (id, report, { expiration }) => { kept.set(id, report); ends.push(expiration) },
  get: async (ids) => new Map(ids.map((id) => [id, kept.has(id) ? JSON.parse(kept.get(id)) : null])),
  list: async ({ limit }) => ({ keys: [...kept.keys()].slice(0, limit).map((name) => ({ name })) }),
  delete: async (id) => kept.delete(id),
}
const RS = { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256", modulusLength: 2048, publicExponent: new Uint8Array([1, 0, 1]) }
const [github, other] = await Promise.all([1, 2].map(() => crypto.subtle.generateKey(RS, true, ["sign", "verify"])))
const jwk = { ...(await crypto.subtle.exportKey("jwk", github.publicKey)), kid: "one" }
globalThis.fetch = async (where) => {
  if (where !== "https://token.actions.githubusercontent.com/.well-known/jwks") throw new Error(`asked ${where}`)
  return Response.json({ keys: [jwk] })
}
const text = (value) => Buffer.from(value).toString("base64url")
const now = () => Math.floor(Date.now() / 1000)
async function token(change = {}, key = github) {
  const claims = { iss: "https://token.actions.githubusercontent.com", aud: address, repository_owner_id: "366112120",
    repository_visibility: "private", ref: "refs/heads/main", exp: now() + 300, ...change }
  const whole = `${text(JSON.stringify({ alg: "RS256", kid: "one" }))}.${text(JSON.stringify(claims))}`
  return `${whole}.${text(new Uint8Array(await crypto.subtle.sign(RS.name, key.privateKey, Buffer.from(whole))))}`
}
const ask = (method, more = {}) => {
  const answer = relay[`onRequest${method[0]}${method.slice(1).toLowerCase()}`] ?? relay.onRequest
  return answer({ request: new Request(address, { method, ...more }), env: { USAGE_REPORTS } })
}
const json = { "content-type": "application/json" }
const wrong = []
const see = (what, found, wanted) => found === wanted || wrong.push(`${what}: ${found}, and not ${wanted}`)
for (const [what, body] of broken) see(`the relay, given ${what}`, (await ask("POST", { headers: json, body })).status, 400)
see("the relay, given a form", (await ask("POST", { body: JSON.stringify(reports[0]) })).status, 400)
see("what the relay kept of all that", kept.size, 0)
for (const report of reports) see(`the relay, given ${JSON.stringify(report).slice(0, 300)}`, (await ask("POST", { headers: json, body: JSON.stringify(report) })).status, 202)
see("days until a report goes by itself, at most and at least", ends.every((end) => end > now() + 28 * 86400 && end <= now() + 30 * 86400), true)
const strangers = { "no token": undefined, "another owner": await token({ repository_owner_id: "1" }), "a public repository": await token({ repository_visibility: "public" }),
  "another branch": await token({ ref: "refs/heads/try" }), "a token for another place": await token({ aud: "https://example.org" }),
  "an old token": await token({ exp: now() - 5 }), "a token GitHub did not sign": await token({}, other), "nonsense": "a.b.c" }
const headers = (bearer) => (bearer ? { headers: { authorization: `Bearer ${bearer}` } } : {})
for (const [who, bearer] of Object.entries(strangers)) {
  const answer = await ask("GET", headers(bearer))
  see(`the relay, asked for the reports with ${who}`, `${answer.status} ${answer.headers.get("location")}`, `302 ${page}`)
  see(`the relay, told to delete with ${who}`, (await ask("DELETE", { ...headers(bearer), body: JSON.stringify([...kept.keys()]) })).status, 403)
}
const waiting = await (await ask("GET", headers(await token()))).json()
see("what our job is handed", JSON.stringify(Object.values(waiting)), JSON.stringify(reports))
await ask("DELETE", { ...headers(await token()), body: JSON.stringify(Object.keys(waiting).slice(1)) })
see("what is left once our job has had all but one deleted", kept.size, 1)
console.log(JSON.stringify({ wrong, waiting }))
"""


def broken(good: dict) -> list[tuple[str, str]]:
    """One report again and again, each time with one thing in it that does not belong."""
    found = [("no JSON", "people: 2"), ("nothing", ""), ("a list", json.dumps([good])),
             ("one that is too long", json.dumps({**good, "used": good["used"][:1] * 900}))]

    def walk(value, path: tuple) -> None:
        for key in (value if isinstance(value, dict) else range(len(value))):
            for change in ("Maya Okafor", "tea with maya", "sam@example.org", -1, 1.5, 10 ** 6, None, True, {}, [None], "gone", "more"):
                if change == "gone" and not isinstance(value, dict):
                    continue
                copy = json.loads(json.dumps(good))
                here = copy
                for step in path:
                    here = here[step]
                if change == "gone":
                    del here[key]
                elif change != "more":
                    here[key] = change
                elif isinstance(here[key], dict):
                    here[key]["notes"] = 1
                else:
                    here[key] = [here[key]]
                found.append((f"{change!r} at {'.'.join(map(str, (*path, key)))}", json.dumps(copy)))
            if isinstance(value[key], (dict, list)):
                walk(value[key], (*path, key))

    walk(good, ())
    return found


def check_relay(base: Path, taken: list[dict]) -> dict:
    """What the program on docs/usage-relay.md takes in, and who may have it. Returns what our job is handed."""
    every = {"installed": [{part: skill[part] for part in ("name", "type", "version")} for skill in PUBLISHED.values()],
             "used": [{"name": name, "version": skill["version"], "commits": 999} for name, skill in PUBLISHED.items()],
             "faults": [{"skill": "user skill", "kind": kind, "count": 9} for kind in sorted(reports.KINDS)],
             "changed_for_themselves": {"overridden": sorted(PUBLISHED), "enhanced": sorted(PUBLISHED)}}
    (base / "relay.mjs").write_text(block("usage-relay.md", "js"), encoding="utf-8")
    (base / "driver.mjs").write_text(DRIVER, encoding="utf-8")
    page = "https://centered.fourcornercircle.com/docs/usage-report.html"
    (base / "cases.json").write_text(json.dumps({"reports": [*taken, {**taken[0], **every}], "broken": broken(taken[0]), "page": page}), encoding="utf-8")
    done = subprocess.run(["node", "driver.mjs"], cwd=base, capture_output=True, text=True)
    if done.returncode:
        faults.append(f"the program on docs/usage-relay.md does not run: {done.stderr.strip()[:600]}")
        return {}
    said = json.loads(done.stdout)
    faults.extend(said["wrong"])
    return said["waiting"]


def check_totals(base: Path, waiting: dict) -> None:
    folder = base / "totals-kept"
    folder.mkdir()
    (folder / "README.md").write_text("# Made up\n\n<!-- totals -->\n<!-- end of totals -->\n\nThe rest.\n", encoding="utf-8")

    def add(more: dict) -> tuple[int, list]:
        (base / "waiting.json").write_text(json.dumps(more), encoding="utf-8")
        done = subprocess.run([sys.executable, str(TOP / "scripts" / "usage_totals.py"), str(base / "waiting.json"), "--folder", str(folder)],
                              capture_output=True, text=True)
        return done.returncode, json.loads(done.stdout or "[]")

    def kept() -> dict[str, str]:
        return {path.name: path.read_text(encoding="utf-8") for path in folder.rglob("*.*")}

    same("what the totals say they added", add(waiting), (0, sorted(waiting)))
    total = json.loads((folder / "totals" / f"{EARLIER}.json").read_text(encoding="utf-8"))
    people = total["skills"]["people"]
    same("the totals of people", {what: people.get(what) for what in ("installed", "used", "commits", "enhanced", "overridden")},
         {"installed": 3, "used": 3, "commits": 999 + 2 + 9, "enhanced": 2, "overridden": 1})
    same("how many reports there were", total["reports"], 3)
    before = kept()
    same("the reports that come a second time", (add(waiting), kept()), ((0, sorted(waiting)), before))
    odd = {"new": {**waiting[min(waiting)], "month": EARLIER, "installed": [{"name": "maya-okafor", "type": "core", "version": "1.0.0"}],
                   "used": [], "faults": [], "changed_for_themselves": {"overridden": [], "enhanced": []}}}
    add(odd)
    total = json.loads((folder / "totals" / f"{EARLIER}.json").read_text(encoding="utf-8"))
    same("a name that is no skill of Centered's", ("maya" in "".join(kept().values()), total.get("left_out"), total["reports"]), (False, 1, 4))


def main() -> int:
    parser = argparse.ArgumentParser(description="Check the way of a usage report, from a made-up instance to the totals.")
    parser.add_argument("--github", action="store_true", help="also print each fault as a GitHub annotation")
    args = parser.parse_args()
    shown = json.loads(block("usage-report.md", "json"))
    with tempfile.TemporaryDirectory() as folder:
        base = Path(folder)
        earlier, last = check_sending(base)
        check_holds(earlier, last, shown)
        check_from_the_yes(base)
        waiting = check_relay(base, [earlier, last, {**shown, "month": EARLIER}])
        if waiting:
            check_totals(base, waiting)
    for text in faults:
        print(f"::error::{text}" if args.github else text)
    if not faults:
        print("Usage reports go only where the person said yes, count nothing from before it, hold only what the page shows, "
              "and are added up right.")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
