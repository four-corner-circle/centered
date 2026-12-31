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
"""Look through files for private details before they leave a Centered instance.

    private_check.py FILE [FILE ...] [--public] [--copy PATH]

Run from anywhere inside the instance. Each FILE is searched for:

    person       the names of the people in the records, where a name is
                 more than one word: the one on each person's record, and
                 the other names people-details keeps, such as a birth name.
    name-word    one word of a name: a first name, a surname or a nickname
                 of someone in the records, or of the person themself,
                 of three letters or more. The words that join a name
                 together, as in "Sam from the garden club", are not looked
                 for by themselves.
    name-chosen-at-setup
                 one of the four names kept in settings.md: the person's
                 full name, what they are called, and what they call
                 their assistant and their system, whatever its length,
                 and however the words of one are parted: by spaces, a
                 hyphen or the end of a line. A system called Centered
                 and an assistant called EF are the usual ones and are
                 not searched for.
    word         the person's own words, from records/personhood/words.jsonl
    record       the names of recorded things: tasks, plants, threads and so on
    address      a postal address people-details keeps, the person's own among
                 them: all of it, the house with its street, written out
                 (Lane) or short (Ln), the postcode, or another part of it
                 with a number in it, however the words are parted
    copy         what identifies this instance: the git user name and email, and
                 the owner and name of its remote. The word "centered" by
                 itself, the usual name of a repository and of the system, is
                 never searched for.
    email        anything shaped like an email address
    link         anything shaped like a web address
    number       a run of seven or more digits, with a space, a dash or a
                 dot between any two, or brackets round the first of them:
                 phone, account and identity numbers. A date in figures is
                 not one, nor are years such as 2019-2024, a time, and
                 nearly every decimal and version.

A program knows the words and cannot read them. "Summer" is a name in one
sentence and a season in the next, and the capital letter proves nothing:
people write names small and seasons large. So a name-word or a record's
name is listed under "found" wherever it stands, and whoever is writing
the text decides, sentence by sentence. The first choice is always to
write round the word. Where the text needs the word and no sentence uses
it for the person or the thing on record, say so in the file's own
frontmatter, which is never posted:

    read_in_context: [summer, bakes]

Those words are then listed under "look" with the kind "in-context", for
the person to see with the text, and no longer under "found". Only a
name-word or a record's name can be passed this way. A whole name, the
person's own words, a postal address, an email address, a link, a number
and what identifies the instance never can. Nor can a name chosen at
setup, also when it is one ordinary word: its entry has a "note" that
says so, and it is always written round.

With --public, for text that is to be posted where anyone can read it,
such as an issue for Centered, the check is stricter. A file's frontmatter
is not posted, so only its "name" line and its body are searched, and a
link to Centered's own repository is allowed, and so is the one address of
the license that Centered writes at the top of a script. A second list, "look", holds
things that are not certainly private and that someone must read before
the text goes:

    relation     a word for how people are related, or what someone is to
                 someone: sister, partner, carer, manager, therapist
    age          an age
    date         a date other than today's, in figures or with the name of the
                 month
    count        a count of records, such as "11 of 39"
    short-name   a name of two letters of someone in the records, such as
                 "Jo", where it has a capital letter: many are ordinary
                 words as well
    quoted       text in quotation marks that is also in the records or in
                 the person's preferences, where their standing
                 instructions are kept
    own-skill    the name of a skill of the person's own
    sensitive    a health, money, school or identity word
    platform     the name of an assistant or its maker, a platform named in
                 the instance's catalogs/native.json, by its whole name or by
                 its first word alone, or a "generated by" line
    in-context   a name-word or a record's name that the file says was read
                 in every place and is not about the person or the thing

Matching looks for whole words, on one line or over the end of it. It goes
by the letters: small or capital (but for a short-name), with their accents
or without, and with any kind of apostrophe.

Prints one JSON object: the files checked and a "found" list, each entry
with file, line, kind and the text that matched; with --public, a note as
well for a name chosen at setup, and a "look" list of the same shape.
Changes nothing.

This finds words it knows. It cannot read meaning: a sentence can give
someone away without naming them. Read the file as well.

Exit codes:
  0  nothing found
  1  this is not a set-up Centered instance (no .centered folder with a
     manifest.json here or above)
  2  bad usage, or a file could not be read
  3  something was found
  4  with --public: nothing certain was found, and "look" has things to read
"""

from __future__ import annotations

import argparse
import bisect
import datetime
import functools
import json
import re
import subprocess
import sys
import unicodedata
import zoneinfo
from collections.abc import Callable, Iterator
from pathlib import Path

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
LINK = re.compile(r"\b(?:https?://|www\.)[^\s<>()\"']+", re.IGNORECASE)
# One space or one dash: the thin ones, the long ones and those that hold a line together as well.
GAP, DASH = "[ \u00a0\u2009\u202f\u2010-\u2013-]", "[\u2010-\u2013-]"
DD, MM, YYYY = r"(?:0?[1-9]|[12]\d|3[01])", r"(?:0?[1-9]|1[0-2])", r"(?:19|20)\d\d"
# A day in figures: 31.12.2026, 12/31/2026, 2026-12-31 and so on, and 20261231.
DAY = "(?:" + "|".join(rf"{DD}{dot}{DD}{dot}{YYYY}|{YYYY}{dot}{MM}{dot}{DD}" for dot in (r"\.", "-", "/")) + ")"
RUN_ON_DAY = rf"{YYYY}(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])"
# What has as many digits as a phone number and is none: a day or a span of days, years as in 2019-2024, and two amounts
# with a long dash between them.
NO_NUMBER = re.compile(
    rf"(?<![\w.+])(?<!\d{DASH})(?:{DAY}(?:{DASH}{DAY})?(?!\.?\d|-\d{{5}})"
    rf"|(?<!\d )(?:{RUN_ON_DAY}(?!\w|-\d| \d{{3,5}}(?!\d))"
    rf"|{YYYY}(?:{GAP}{YYYY})+(?!{GAP}?\d)|\d{{1,5}}[\u2012\u2013]\d{{1,5}}(?!{GAP}?\d)))")
# Seven digits or more, as phone, account and identity numbers are written. With dots, only as those have them, so that
# a time and nearly every decimal and version pass.
LONG_NUMBER = re.compile(
    r"(?:(?<![\w.])|(?<=[^\W\d_]\.))(?:"  # at the start of a word, or after "Tel."
    r"\d\d\.\d\d\.\d\d-\d{3}\.\d\d"  # some identity numbers, which begin as a day does
    r"|[A-Z]{2}\d\d(?=[A-Z\d]*\d{7})[A-Z\d]{11,30}"  # an account number in one piece, with its letters
    rf"|(?:\(\+?\d{{2,6}}\)|0\d{{2,5}} ?/ ?)(?:(?:{GAP}|\.)?\d){{5,}}"  # (01632) 960264, 01632/960264
    rf"|\+?\d(?:{GAP}?\d){{6,}}"  # 020 7946 0958
    r"|(?<!\d:)(?=\+?(?:\.?\d){7})(?:"  # and with dots, but not the seconds of a time:
    r"\+?\d{1,5}(?:\.\d{2,8}){2,}(?:-\d{1,6})?"  # 020.7946.0958
    r"|(?:\+|0)\d{1,5}(?:\.\d{1,12})+"  # 07700.900123, and any number of dots after a + or a 0
    r"|\d{3,4}\.\d{4}|\d{3}\.\d{7})"  # 555.0142
    r")(?!(?!x\d)\w|\.\d)")  # to the end of a word, or to an extension such as x12


class Numbers:
    """The long numbers in a text, asked for as a pattern is: the check on what arrives at Centered goes by them too."""

    def finditer(self, text: str) -> Iterator[re.Match]:
        return LONG_NUMBER.finditer(NO_NUMBER.sub(lambda match: "_" * len(match.group(0)), text))

    def findall(self, text: str) -> list[str]:
        return [match.group(0) for match in self.finditer(text)]


NUMBER = Numbers()
CENTERED = re.compile(r"^https://github\.com/four-corner-circle/centered(?:[/#?][^\s]*)?$", re.IGNORECASE)
LICENSE = "https://mozilla.org/MPL/2.0/"  # as it is in the notice at the top of every script; no other address there
RELATIONS = ("mother mum mom father dad parent parents sister brother sibling wife husband spouse partner girlfriend "
             "boyfriend fiance fiancee ex son daughter child children kid kids baby aunt uncle cousin niece nephew "
             "grandmother grandfather grandma grandpa grandparent neighbour neighbor friend flatmate roommate boss "
             "manager colleague coworker employer therapist counsellor counselor psychiatrist doctor nurse carer "
             "caregiver teacher tutor landlord lawyer").split()
SENSITIVE = ("diagnosis diagnosed medication prescription dose therapy surgery operation hospital clinic pregnant "
             "pregnancy miscarriage cancer depression anxiety adhd autism autistic disability rehab sober "
             "salary wage debt loan mortgage overdraft bankrupt bankruptcy benefits tax "
             "grade grades transcript expelled suspended passport licence license visa immigration").split()
PLATFORMS = ("claude anthropic chatgpt openai gemini copilot cursor codex llama mistral grok siri alexa").split()
MONTHS = ("(?i:january|february|april|june|july|august|september|october|november|december|"
          "jan|feb|apr|jun|jul|aug|sept?|oct|nov|dec)|March|Mar|May")  # "may" and "march" are words as well
LOOK = [
    ("relation", re.compile(r"(?<!\w)(?:" + "|".join(RELATIONS) + r")(?:'s)?(?!\w)", re.IGNORECASE)),
    ("age", re.compile(r"\b\d{1,3}[- ]years?[- ]old\b|\baged? \d{1,3}\b|\bturn(?:s|ed|ing)? \d{1,3}\b", re.IGNORECASE)),
    ("date", re.compile(rf"(?<!\w)(?<!\d\.)(?:{DAY}|{RUN_ON_DAY}|\d\d([.-])\d\d\1\d\d|\d\d?/\d\d?/\d\d)(?!\w|\.\d)"
                        rf"|\b\d{{1,2}}(?:st|nd|rd|th)?[ -](?:of )?(?:{MONTHS})\b"
                        rf"|\b(?:{MONTHS})\.?[ -]\d{{1,2}}(?:st|nd|rd|th)?\b")),
    ("count", re.compile(r"\b\d+ (?:of|out of) \d+\b", re.IGNORECASE)),
    ("sensitive", re.compile(r"(?<!\w)(?:" + "|".join(SENSITIVE) + r")(?!\w)", re.IGNORECASE)),
    ("platform", re.compile(r"(?<!\w)(?:" + "|".join(PLATFORMS) + r")(?!\w)|generated (?:by|with)|co-authored-by", re.IGNORECASE)),
]
QUOTED = re.compile(r"(?<=[\"\u201c])[^\"\u201c\u201d]{12,400}(?=[\"\u201d])")
REMOTE = re.compile(r"[:/]([^/:\s]+)/([^/\s]+?)(?:\.git)?/?$")


HIDDEN = ".centered"  # the one folder, at the top of a person's repository, that holds their instance


def find_copy(start: Path) -> Path | None:
    """The instance a folder is in or holds: looked for from inside the instance's
    own folder, and from the folders above it."""
    for folder in [start, *start.parents]:
        copy = folder if folder.name == HIDDEN else folder / HIDDEN
        if (copy / "manifest.json").is_file():
            return copy
    return None


def read_page(page: Path) -> str:
    """A page or a log of the person's as text. A line that is not in UTF-8 was
    saved by an older program, most often on Windows, and is read as those
    write one."""
    def text_of(line: bytes) -> str:
        try:
            return line.decode("utf-8")
        except UnicodeDecodeError:
            return line.decode("cp1252", errors="replace")

    return "\n".join(map(text_of, page.read_bytes().replace(b"\r\n", b"\n").replace(b"\r", b"\n").split(b"\n")))


def read_whole(page: Path) -> str:
    """A page as text, with each accent on its letter: some programs write the two apart."""
    return unicodedata.normalize("NFC", read_page(page))


# Signs that are typed one way here and another way there, and are read as one.
ALIKE = {**dict.fromkeys("\u00a0\u2009\u202f", " "), **dict.fromkeys("\u2010\u2011\u2012\u2013\u2014", "-"),
         **dict.fromkeys("\u2018\u2019\u02bc\u00b4`", "'"), "\u00f8": "o", "\u0142": "l", "\u0111": "d", "\u0131": "i",
         "\u03c2": "\u03c3"}


@functools.cache
def bare_sign(sign: str) -> str:
    parts = unicodedata.normalize("NFD", sign)
    if len(parts) > 1 and unicodedata.combining(parts[1]) and sign < "\u2000":  # an accent, and no letter of its own
        sign = parts[0]
    sign = sign.lower()[0]
    return ALIKE.get(sign, sign)


def bare(text: str) -> str:
    """The text as names are looked for in it: in small letters without their accents, and with one kind of space,
    dash and apostrophe, so that Tomás is found as tomas, and O’Hale as O'Hale. Each sign stays one sign, so a place
    in the one is the same place in the other."""
    return "".join(map(bare_sign, unicodedata.normalize("NFC", text)))


def frontmatter(text: str) -> dict[str, str]:
    """The top-level fields of a record's frontmatter, as written."""
    if not text.startswith("---\n"):
        return {}
    head, found, _ = text[4:].partition("\n---")
    if not found:
        return {}
    fields = {}
    for line in head.split("\n"):
        match = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if match:
            fields[match.group(1)] = match.group(2).strip()
    return fields


def plain(value: str) -> str:
    return value.strip().strip("\"'").strip()


def listed(value: str) -> list[str]:
    """The items of an inline list such as [May, Mai], or the one value."""
    value = value.strip()
    if value.startswith("[") and value.endswith("]"):
        return [plain(item) for item in value[1:-1].split(",") if plain(item)]
    return [plain(value)] if plain(value) else []


def kept_lines(page: Path) -> list[dict]:
    """The lines of a table or a log that read as one entry each."""
    found = []
    for line in read_whole(page).split("\n") if page.is_file() else []:
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(entry, dict):
            found.append(entry)
    return found


def names_on_record(copy: Path) -> list[str]:
    """The name and the nicknames on each person's record, and the other names people-details keeps of them."""
    names = []
    for path in sorted((copy / "records" / "personhood" / "people").glob("*.md")):
        fields = frontmatter(read_whole(path))
        names += listed(fields.get("name", "")) + listed(fields.get("also_called", ""))
    kept = kept_lines(copy / "records" / "interests" / "people-details" / "other-names.jsonl")
    return names + [entry["name"].strip() for entry in kept if isinstance(entry.get("name"), str)]


# Words that join a name together, as in "Sam from the garden club" or in a surname with "van der", and are nobody's name.
JOINING = set("the The and for from with van der den von del los las bin ten".split())


def name_words(name: str) -> list[str]:
    """Each word of a name that is looked for by itself: Rob too, in 'Robert "Rob" Hale' and in "Hale, Rob"."""
    words = [part.strip(".,;:()[]\"'\u201c\u201d\u2018\u2019") for part in re.split(r"[\s/-]+", name)]
    return [word for word in words if word and (len(words) == 1 or word not in JOINING)]


def short_names(copy: Path) -> set[str]:
    """Each name of two letters on record, or word of a name, such as Jo. Many are ordinary words as well, so one is
    listed to be read, and only where it has a capital letter."""
    found = set()
    for words in map(name_words, names_on_record(copy)):
        found |= {bare(word) for word in words
                  if len(word) == 2 and word[0].isalpha() and (len(words) == 1 or not word[0].islower())}
    return found


# How a street is written out, and how it is written short.
STREETS = dict(street="st", road="rd", avenue="ave", lane="ln", drive="dr", close="cl", court="ct", place="pl",
               square="sq", crescent="cres", terrace="ter", gardens="gdns", grove="grv", boulevard="blvd", way="wy",
               highway="hwy")
STREETS.update({short: long for long, short in STREETS.items()})
HOUSE = re.compile(rf"\b\d+[a-z]?,? (?:[^\W\d_][\w'.-]* ){{1,3}}?(?:{'|'.join(STREETS)})\b", re.IGNORECASE)
# A postcode that is a few houses, or one, as the United Kingdom, Canada, Ireland and the Netherlands have them.
POSTCODE = re.compile(r"\b(?i:[a-z]{1,2}\d[a-z\d]? ?\d[a-z]{2}|[a-z]\d[a-z] ?\d[a-z]\d"
                      r"|[a-z]\d[\dw] ?(?=[a-z]*\d)[a-z\d]{4})\b|\b\d{4} ?[A-Z]{2}\b")
# Which flat or floor it is gives no place away by itself, and is left out as often as not. An address is taken apart
# there, as at a comma.
WITHIN = "flat apartment apt unit suite room floor level block house".split()
APART = re.compile(rf"[,;\n]|#\s*\w+|\b(?:{'|'.join(WITHIN)})\b\.?\s*(?:\d+[a-z]?|[a-z])(?!\w)", re.IGNORECASE)


def addresses(copy: Path) -> list[str]:
    """Each postal address people-details keeps, and what gives the place away by itself: the house with its street,
    the postcode, and any other part with a number in it."""
    found = []
    for entry in kept_lines(copy / "records" / "interests" / "people-details" / "contact-information.jsonl"):
        value = entry.get("value")
        if entry.get("kind") != "address" or not isinstance(value, str):
            continue
        if re.search(r"\d", value) or len(value.split()) > 2:
            found.append(value)
        found += HOUSE.findall(value) + POSTCODE.findall(value)
        parts = [part.strip() for part in APART.split(value) if part.strip()]
        if len(parts) > 2 and not re.search(r"\d", parts[0]):
            found.append(" ".join(parts[:2]))  # a house that has a name, with its street
        for at, part in enumerate(parts):
            words = {word for word in re.findall(r"[^\W\d_]+", part.lower()) if len(word) > 1}
            if not re.search(r"\d", part):
                continue
            if words - {*WITHIN, "st", "nd", "rd", "th", "no", "nr"}:
                found.append(part)
            else:  # a number by itself, which goes with the street before it or after it
                found += [" ".join(pair) for pair in (parts[at - 1:at + 1], parts[at:at + 2]) if len(pair) == 2]
    return found


def git(copy: Path, *args: str) -> str:
    done = subprocess.run(["git", *args], cwd=copy, capture_output=True, text=True)
    return done.stdout.strip() if done.returncode == 0 else ""


USUAL = "centered"  # what a repository and the system are called unless the person says otherwise: nobody's own


def private_terms(copy: Path) -> dict[str, str]:
    """Everything to search for, mapped to its kind. Earlier kinds win,
    and a name chosen at setup wins over them all."""
    terms: dict[str, str] = {}

    def add(term: str, kind: str) -> None:
        term = bare(term.strip())
        if len(term) >= 3 and term != USUAL:
            terms.setdefault(term, kind)

    records = copy / "records"
    for name in names_on_record(copy):
        add(name, "person" if len(name.split()) > 1 else "name-word")
        for part in name_words(name):
            add(part, "name-word")
    for entry in kept_lines(records / "personhood" / "words.jsonl"):
        if isinstance(entry.get("word"), str):
            add(entry["word"], "word")
    for each in addresses(copy):
        add(each, "address")

    for path in sorted(records.rglob("*.md")) if records.is_dir() else []:
        if path.name == "README.md":
            continue
        fields = frontmatter(read_whole(path))
        add(plain(fields.get("name", "")), "record")

    page = copy / "settings.md"
    if page.is_file():
        for key, value in re.findall(r"^([a-z_]+):[ \t]*(.+)$", read_whole(page), re.M):
            usual = {"system_name": USUAL, "assistant_name": "ef"}.get(key)
            if key in ("full_name", "called", "system_name", "assistant_name") and value.strip().lower() != usual:
                if value.strip():  # whatever its length, and before any other kind
                    terms[bare(value.strip())] = CHOSEN
                if key in ("full_name", "called"):
                    for part in name_words(value):
                        add(part, "name-word")
    add(git(copy, "config", "user.name"), "copy")
    add(git(copy, "config", "user.email"), "copy")
    for url in git(copy, "remote", "-v").split():
        match = REMOTE.search(url)
        if match and "/" in url:
            add(match.group(1), "copy")
            add(match.group(2), "copy")
    return terms


def public_lines(text: str) -> list[tuple[int, str]]:
    """The lines of a file that would be posted: its name and its body."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return list(enumerate(lines, start=1))
    kept, inside = [], True
    for number, line in enumerate(lines[1:], start=2):
        if inside and line.strip() == "---":
            inside = False
        elif inside and line.startswith("name:"):
            kept.append((number, line[5:]))
        elif not inside:
            kept.append((number, line))
    return kept


def laid_out(path: Path, public: bool) -> tuple[str, Callable[[int], int]]:
    """What is searched of a file, and which line a place in it is on. The lines are read together, since a name, a
    quotation or a date may be broken over the end of one."""
    text = read_whole(path)
    lines = public_lines(text) if public else list(enumerate(text.splitlines(), start=1))
    begins = [0]
    for _, line in lines:
        begins.append(begins[-1] + len(line) + 1)
    return "\n".join(line for _, line in lines), lambda place: lines[bisect.bisect_right(begins, place) - 1][0]


def kept_text(copy: Path) -> str:
    """What the person has said and kept, for finding quoted text."""
    parts = []
    for own in [copy / "AGENTS-user.md", *sorted((copy / "skills").glob("*-user-pref/SKILL.md"))]:
        if own.is_file():
            parts.append(read_whole(own))
    records = copy / "records"
    for path in sorted(records.rglob("*")) if records.is_dir() else []:
        if path.suffix in (".md", ".jsonl") and path.name != "README.md" and path.stat().st_size < 400_000:
            text = read_whole(path)
            parts.append(text)
    return " ".join(bare(" ".join(parts)).split())


def own_skills(copy: Path) -> list[str]:
    try:
        manifest = json.loads((copy / "manifest.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    return [str(entry.get("name")) for entry in manifest.get("skills", [])
            if isinstance(entry, dict) and entry.get("type") == "user" and entry.get("name")]


# Words that begin the names of many apps, and say nothing by themselves.
PLAIN_WORDS = "app apps desktop mobile phone web cli code chat assistant the my".split()


def noted_platforms(copy: Path) -> list[re.Pattern]:
    """Each platform named in the instance's note of what its platforms offer:
    its whole name, the words joined by spaces or hyphens, and then its
    first word alone, which is how an app is mostly spoken of."""
    try:
        note = json.loads((copy / "catalogs" / "native.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    entries = note.get("platforms") if isinstance(note, dict) else None
    names = [re.findall(r"[^\s-]+", str(entry.get("platform") or ""))
             for entry in (entries if isinstance(entries, list) else []) if isinstance(entry, dict)]
    said = [parts for parts in names if parts]
    said += [parts[:1] for parts in names if len(parts) > 1 and len(parts[0]) > 2 and parts[0].lower() not in PLAIN_WORDS]
    return [re.compile(r"(?<!\w)" + r"[\s-]+".join(map(re.escape, parts)) + r"(?!\w)", re.IGNORECASE) for parts in said]


def look_through(path: Path, copy: Path, today: str) -> list[dict]:
    """Things that are not certainly private, for someone to read before the text is posted."""
    text, line_at = laid_out(path, True)
    line, small = text.replace("\n", " "), bare(text).replace("\n", " ")
    look: dict[tuple[int, str, str], tuple[int, dict]] = {}  # each thing once for a line
    kept = kept_text(copy)

    def note(kind: str, match: re.Match) -> None:
        at, text = line_at(match.start()), " ".join(line[match.start():match.end()].split())
        if not (kind == "date" and text == today):
            entry = {"file": str(path), "line": at, "kind": kind, "text": text}
            look.setdefault((at, kind, text.lower()), (match.start(), entry))

    for kind, pattern in LOOK:
        for match in pattern.finditer(line):
            note(kind, match)
    said: list[tuple[int, int]] = []  # a whole name is noted once, not again for its first word
    for pattern in noted_platforms(copy):
        for match in pattern.finditer(line):
            if not any(start <= match.start() and match.end() <= end for start, end in said):
                said.append(match.span())
                note("platform", match)
    for match in QUOTED.finditer(line):
        words = " ".join(small[match.start():match.end()].split())
        if len(words) > 11 and words in kept:
            note("quoted", match)
    own = [re.compile(r"(?<![\w-])" + re.escape(name) + r"(?![\w-])", re.IGNORECASE) for name in own_skills(copy)]
    for pattern in [*own, re.compile(r"(?<![\w-])[a-z0-9][a-z0-9-]*-user(?:-pref)?(?![\w-])")]:
        for match in pattern.finditer(line):
            note("own-skill", match)
    for name in short_names(copy):
        for match in places(name, "short-name", small):
            if not line[match.start()].islower():
                note("short-name", match)
    return [entry for _, entry in sorted(look.values(), key=lambda item: item[0])]


IN_CONTEXT = ("name-word", "record")  # the kinds a writer may pass after reading each place
CHOSEN = "name-chosen-at-setup"
WRITE_ROUND = "This is one of the names chosen at setup. It can never be passed: write round it."
# What may stand between two words of what is on record, where that is not just a space or the end of a line.
BETWEEN = {CHOSEN: r"[\s-]+", "address": r"[\s,;.-]*"}


def places(term: str, kind: str, small: str) -> list[re.Match]:
    """Where a term stands in a text, both as bare() has them. Its words stand one after the other, as whole words: no
    letter comes before the first or after the last. But where a script runs words together, as those of Hebrew,
    Arabic, Thai, Chinese, Japanese and Korean do, one may. A street may be written out or short."""
    between, either = BETWEEN.get(kind, r"\s+"), STREETS if kind == "address" else {}
    words = [term] if kind == "copy" else [word for word in re.split(between.replace("*", "+"), term) if word]
    # Most of what is on record is nowhere in a text, and that is quickly seen.
    if not words or not all(word in small or either.get(word, word) in small for word in words):
        return []
    said = between.join(f"(?:{word}|{either[word]})" if word in either else re.escape(word) for word in words)
    return list(re.finditer((r"(?<!\w)" if words[0][0] < "\u0590" else "") + said
                            + (r"(?!\w)" if words[-1][-1] < "\u0590" else ""), small))


def check(path: Path, terms: dict[str, str], public: bool = False) -> tuple[list[dict], list[dict]]:
    """What must come out, and what the file's writer has read in context and passed."""
    text, line_at = laid_out(path, public)
    small = bare(text)
    read = {" ".join(bare(word).split()) for word in listed(frontmatter(read_whole(path)).get("read_in_context", ""))}
    taken: list[tuple[int, int]] = []
    found: list[tuple[int, dict]] = []
    passed: list[tuple[int, dict]] = []

    def note(match: re.Match, kind: str) -> None:
        start, end = match.span()
        if any(start < until and since < end for since, until in taken):
            return
        taken.append((start, end))
        address = text[start:end].rstrip(".,)")
        if public and kind == "link" and (CENTERED.match(address) or address == LICENSE):
            return
        entry = {"file": str(path), "line": line_at(start), "kind": kind, "text": " ".join(text[start:end].split())}
        if public and kind in IN_CONTEXT and " ".join(small[start:end].split()) in read:
            passed.append((start, {**entry, "kind": "in-context"}))
        else:
            found.append((start, {**entry, **({"note": WRITE_ROUND} if public and kind == CHOSEN else {})}))

    for pattern, kind, where in ((EMAIL, "email", small), (LINK, "link", text)):
        for match in pattern.finditer(where):
            note(match, kind)
    for term, kind in sorted(terms.items(), key=lambda item: -len(item[0])):
        for match in places(term, kind, small):
            note(match, kind)
    for match in NUMBER.finditer(text):
        note(match, "number")
    found, passed = ([entry for _, entry in sorted(each, key=lambda item: item[0])] for each in (found, passed))
    return found, passed


def their_today(copy: Path) -> datetime.date:
    """Today where the person is: in the time zone on their settings page,
    or by the machine's own clock when none is kept."""
    page = copy / "settings.md"
    text = read_page(page) if page.is_file() else ""
    found = re.search(r"^time_zone:[ \t]*(\S+)[ \t]*$", text, re.MULTILINE)
    if found:
        try:
            return datetime.datetime.now(zoneinfo.ZoneInfo(found.group(1))).date()
        except (zoneinfo.ZoneInfoNotFoundError, ValueError):
            pass
    return datetime.date.today()  # no time zone kept


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Look through files for private details before they leave a Centered instance.",
        epilog="Exit codes: 0 nothing found; 1 not a set-up instance; 2 bad usage or unreadable file; 3 something found; "
               "4 with --public, nothing certain found and things to read.",
    )
    parser.add_argument("--public", action="store_true",
                        help="the text is to be posted where anyone can read it: check its name and body, and list what to read")
    parser.add_argument("--today", help="today's date as YYYY-MM-DD, for testing")
    parser.add_argument("files", nargs="+", type=Path, help="the files to look through")
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the instance")
    args = parser.parse_args()

    copy = find_copy(args.copy.resolve())
    if copy is None:
        print(f"No {HIDDEN} folder with a manifest.json here or above: this is not a set-up Centered instance.", file=sys.stderr)
        return 1

    terms = private_terms(copy)
    found: list[dict] = []
    passed: list[dict] = []
    for path in args.files:
        if not path.is_file():
            print(f"{path} is not a file that can be read.", file=sys.stderr)
            return 2
        here, read = check(path, terms, args.public)
        found += here
        passed += read

    result = {"checked": [str(path) for path in args.files], "found": found}
    if args.public:
        today = args.today or their_today(copy).isoformat()
        result["look"] = passed + [item for path in args.files for item in look_through(path, copy, today)]
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 3 if found else 4 if result.get("look") else 0


if __name__ == "__main__":
    sys.exit(main())
