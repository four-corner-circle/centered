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
"""Look at where a Centered instance lives, and set it up as someone's own.

An instance holds only the person's own files, and all of it is in one hidden
folder, .centered, at the top of a repository of theirs. Whatever else that
repository holds is the person's own: nothing here reads it or changes it.
Centered's skills are kept apart from the instance, where this
script is: in the plugin an app installed. Run it by its path, from anywhere
in the repository their instance is in, or from the folder one is to be set up
in: .centered is made at the top of the git repository that folder is in,
or in the folder itself.

    setup_instance.py look
        Report what kind of place this is, and, in an instance that is set up,
        whether the person has accepted docs/at-your-own-risk.md. "copy"
        is the folder the instance is in, or would be made in. Its
        "time_zone" is the zone this computer's clock is set to, given only
        when it names a place: a cloud machine set to UTC says nothing about
        where the person is. In an instance that is not set up, "set_up_before"
        says whether it was an instance once, for restore to put right (signs),
        and "own_records" how many files in records/ are not invented
        samples: records of the person's own, which setup keeps.
        "others" is how many things are at the top of the repository
        besides the instance's own folder, what a new repository may start
        with (a README, a LICENSE, a .gitignore), and a folder that an
        app or an editor keeps for the folder it has opened (.claude,
        .vscode, .idea and the like). They are the person's own, and
        are left as they are: above 0, "ask" asks whether Centered goes
        beside them, or, where that place is kept nowhere else, has the
        instance made in a folder of its own. "holds_centered" is true where the
        folder holds Centered itself, its skills and their list: a
        person's records are never kept there, so nothing is set up or
        tried. "organization" is there, and true, where GitHub says that an
        organization owns the repository, so that other people may be able
        to open it. "cannot_send" is there only where nothing can be sent from
        here to where the instance would be kept, and says why in the one
        word the plain-text-records script has for it: "blocked", "sign_in"
        or "refused". Git is asked to go as far as it can without sending
        anything. Changes nothing.

    setup_instance.py try
        The person has not agreed to the terms and wants to look round with
        the sample records first. Write trying.md at the top of the instance, a
        short page that says so, and copy the samples from records-sample/
        into records/, where the skills read them, with every date in them
        moved by the same number of days: the newest day in their logs is
        then yesterday. Samples that are here already stay as they are. --time-zone says which day it is
        where the person is. Git does not leave the samples
        alone there: only trying.md is to be committed. A file already in
        records/ is the person's: a .jsonl file
        gets the sample lines it does not have yet at its end, and any other
        is left as it is. "samples_placed" says how many files the samples
        went into. Nothing else is written: no manifest.json, no settings,
        no names and no records of theirs. "look" then prints "trying":
        true. "start" removes the page. Refuses in an instance that was set up
        before. The samples come from where Centered is kept, and a
        folder that holds Centered itself is refused.

    setup_instance.py join
        Where "look" printed "set_up_there": the place this folder is kept
        in already holds the person's instance, set up from another place. Bring
        it here as it is, and ask nothing: the folder moves up to the branch
        named, where it can without leaving anything of its own behind.
        trying.md and the samples, placed here for looking round, go as
        they do for "start". Prints "joined" and "set_up": true. Refuses,
        with exit code 5, a folder that holds work of its own which that
        instance did not begin from, and changes nothing there. Refuses, too,
        in an instance that was set up before, which "restore" puts right.

    setup_instance.py accept [--again | --asked]
        In an instance set up before acceptance was asked for: note in
        manifest.json that the person has now accepted it. Where the terms
        have changed since, --again notes that they agree to them as they
        are now: the day goes under "again", beside the first one, which
        stays. --asked notes the day they were asked that, so that a later
        conversation knows; --again takes it away.

    setup_instance.py hand-over [--kept WHAT ...] [--away-said] [--folder-in WHERE]
                            [--about-updates] [--told-while-trying]
        Print what to tell the person when setup is done, word for word,
        under "say": every sentence is on assets/interview.json, under
        hand_over, with the fact it is said under, and this action holds
        no words of its own. Most facts are read from the instance: the names
        and choices in settings.md,
        where the instance is kept by its address alone, and whether setup is
        committed. Three are what "start" found and kept for this action in
        the repository's own git settings, which are never committed or
        sent: whether the person was trying it first, whether records of
        their own were already here, and whether the repository held other
        things of theirs. The rest only the assistant knows.
        --kept names something they have already told it to keep, once it
        is kept, in a few words from the assistant's side that fit after
        "I've got", and may be given more than once. --away-said leaves
        out what "Away from GitHub" says, where it has been said already:
        in an instance with no remote, that is said to someone who wants
        none of it on GitHub, and they hear of no step to come.
        --folder-in says that the folder is on the person's own
        computer, and where, and --about-updates that they said something
        about updates, which are not theirs to choose in the instance:
        they are told where that is set. --told-while-trying, wherever
        they were looking round, adds the one question about
        what they said while looking round. "lines" names the lines said,
        "went_by" is every fact as it was taken, and "then" says what to
        do with the words, and when to offer the step on GitHub where that
        is still to come. An option that another action takes is refused
        by its name. Writes nothing, asks nothing outside this machine,
        and prints the same words when run again.

    setup_instance.py home [--going | --yes | --link | --later | --done]
                           [--own-computer]
        Word the step on GitHub, which comes once the person has started: a
        private repository of their own there, as the home of what they have
        been using. One part at a time, word for word, as
        assets/interview.json has it under home: with no option the offer;
        with --going the offer when they are about to go; with --yes what
        follows a yes; with --link the link again; with --later what is said
        to a not now; and with --done what is said once it is there.
        --own-computer says that the folder is on the person's own computer,
        where the offer and a not now are worded for that. "part" names what
        is printed, "do" is what the assistant does, "say" what to tell the
        person, and "replies" what they may answer, each with what to "do"
        then. After a yes there is "say_if_you_cannot" in place of "say", for
        where only the person can make the repository, and "new" has the name
        for it, after what they called the system, and the link to GitHub's
        own page for making it.
        On --yes it first looks whether this app lets nothing be sent to
        GitHub at all: git is asked to go as far as it can without sending
        anything. Only a plain refusal on the way there counts, and then
        "part" is "cannot_send". With --done it looks at the place first: that
        the instance leads to a repository on GitHub, that it is private, or
        vouched for and noted by "moved", and that everything is committed and
        has gone there. Where it is not so, it says nothing for the person,
        "missing" is the first of "remote", "private", "saved" and "sent"
        that is still to do, and it ends with exit code 4. In an instance that
        is kept somewhere already, there is nothing to offer, and "part" says
        where: "on_github" or "elsewhere". Where it leads to GitHub and has not
        got there yet, "part" is "on_its_way" in place of an offer. Writes
        nothing.

    setup_instance.py ask [--accepted] [--attested] [--here] [--called NAME]
                      [--full-name NAME] [--system-name NAME]
                      [--assistant-name NAME]
                      [--telemetry on|off] [--usual QUESTION ...]
                      [--skipped QUESTION ...] [--unclear]
        Lead the person through setup, one step at a time. Print the next
        thing to say to them, word for word, as assets/interview.json has
        it: first a welcome with what they are accepting, by itself, then
        each question that is still open, one at a time, and last, where they
        began in a repository of their own that may not be one for this, a
        question about the place. "say" is what to tell
        them. "replies" lists what they may answer, and for each the
        options to "add" or what to "do" instead. "so_far" holds the
        options that are settled: run "ask" again with those and what
        their reply added. "open" lists the questions not settled yet, each
        with the options that settle it, for a reply that answers more
        than one.
        A question is settled in one of three ways: by its own option, with
        what the person answered; by --usual and its name, where it has a
        usual answer and they took it; or by --skipped and its name, where
        they said to leave it out, which only their full name and what to
        call them allow. "--usual rest" takes the usual for every open
        question that has one. Nothing else settles a question, and none
        is settled for the person, but for one that two replies leave open:
        the replies to its second wording say with which option. Where they
        gave their instance a name of their own, what to call the system is
        always asked, with that name offered: "--usual rest" leaves it open
        there. A question settled once stays settled in any other folder.
        The place is settled where this folder holds nothing else of theirs
        and is in no repository, in one kept nowhere else, or in a private
        one of their own. Where it is not one for this and nothing has to be
        asked, it prints "step": "folder", with no words for the person: "do"
        is to make a new folder and to run "ask" again there, and "folder" is
        its path, in the home folder, called what they called the system as a
        repository would be. "place" says why: "centered", it is Centered
        itself, a fork of it or a copy of it; "public"; "nowhere", it holds
        other things of theirs, and is in no repository or in one kept
        nowhere else. In any other it prints "step": "place", and
        "place" is what is asked about: "unseen", it cannot be told
        from here whether it is private, until --attested says that it is;
        "shared", an organization owns it, until --here says that only they
        can open it and that they want Centered in it; "beside", it holds
        other things, until --here says that they want Centered beside
        them. "new" has the name and the "folder" of a new one, and "before"
        is what to do first.
        Where they go on in another folder or repository, run "ask" there with
        "so_far". --attested and --here were said of this one alone, so they
        are left out of that, and a reply that stays here adds them.
        --unclear says that their last reply did not settle the step, and
        prints its second wording. When every question and the place are
        settled it prints "step": "ready", the options for "start" under
        "start", to be given as they are, and what each question came to
        under "settled". Where they use Centered here already, or something
        stands in the way, it asks nothing and prints "step": "stop".
        GitHub is asked before the terms, before the first question and
        once no question is open, and not in between. Writes nothing, ever.

    setup_instance.py start --accepted [--agreed-on DAY] [--attested] [--here]
                        [--time-zone NAME] [--no-commit] and every
                        question settled, as for "ask"
        --accepted says that the person has been told what
        docs/at-your-own-risk.md says and has accepted it. Without it
        nothing is written. The day is noted in manifest.json: today, or,
        where an instance whose folder is gone is put back from the
        conversation, the day that --agreed-on says, such as 2026-12-03.
        Every question in assets/interview.json has to be settled, by the
        same options as for "ask": while one is open, nothing is written,
        and the questions still open are named. No name and no choice is
        taken as the usual unless --usual says the person took it.
        Write manifest.json and settings.md.
        Keep the names the person gave on settings.md: the usual is
        "Centered" for the system and "EF" for the assistant, and a name
        they left out stays empty. --time-zone is the person's time zone by
        its name, such as Europe/London; left out, the line stays empty. A
        name this machine does not know as a time zone is refused, and
        nothing is written.
        Clear any samples from records/: every file and every line
        marked as a sample, and the samples' own README. Anything else
        there is the person's, and stays as it is. "cleared" lists the
        files the samples were in, and "own_records" says how many files of
        the person's own were kept. "records" says whether records/ was
        "kept" or "made". Refuses unless "look" finds the
        place safe for private records, and in an instance that was set up
        before.
        Then commit it, as "instance: set up", with this skill's "Skill:" line
        and the names line that every commit in the instance ends with: what
        was written, removed and cleared. Any records of the person's own
        that were already there go in a commit of their own after it. The
        place stays on the branch it is on, since plain-text-records sends
        what is here to the instance's main branch whatever this one is
        called. On a machine where git has
        been told no name to put on a commit, this repository is given the
        person's, or the system's, and no address: "identity" lists what
        was set. The commits are sent on with
        the plain-text-records script, and "sent" is what that printed.
        Where that script could not be run or did not finish, there is no
        "sent", and "send_problem" is what was said. "branch" is the
        branch the place is on, left out where it is on none.
        "commits" lists the commits made, "committed" says whether they
        were, "message" is the first one's, and "commit_problem" is what
        git said when one could not be made: the files are written all the
        same. A .gitignore in the instance's folder says that git saves
        every record, and what Centered keeps in catalogs/, outbox/, reports/
        and set-aside/, whatever a rule anywhere else leaves out. Where git
        was told to leave that folder itself out, by a rule such as ".*",
        two lines that let it through are added at the end of the
        .gitignore at the top of the repository, and "wrote" lists that
        file as "../.gitignore": nothing else in it is changed. What of the
        person's own records git still does not take is listed under
        "records_left_out", as the checkup lists it: by a rule beside the
        records, or in a folder that is a git repository of its own.
        Two pages are written at the top of the repository, beside the
        instance's folder, and listed the same way: "../README.md", which the
        person sees first and which says how to use what is here, and
        "../AGENTS.md", which leads an assistant that was handed nothing
        to Centered. The skill-updates script writes both, with the
        commands, from assets/ here. One the person already has is theirs,
        and is left as it is.
        "left_out" lists what setup wrote and git would not take
        into the commit, with "left_out_why". "then" says what is left to
        do. With --no-commit nothing is
        committed or sent: the tests that build a made-up instance with a
        history of its own use it.
        Centered's skills stay where they are kept, in the plugin.
        manifest.json names the plugin and lists its skills, from its own
        catalog, and nothing of Centered's is put in the instance: no
        skills, no catalog and no pages. The instance is in .centered at the
        top of a repository. Where the folder is in none, "start" makes it
        there, on a branch called main, writes "privacy: local", and sends
        nothing, as in one that is kept nowhere else: its home on GitHub comes
        later, as "home" words it. Without git it writes nothing, and says
        that git is missing. It refuses a public repository, one that holds
        Centered itself, and a folder that holds other things and is kept
        nowhere else, and leaves whatever
        else a repository holds as it is. Where one that is kept somewhere
        holds other things,
        or an organization owns it, --here says that the person chose this
        one. Updates come with Centered
        itself, which the app brings with the plugin, so nothing is asked
        about them: settings.md says where they come from instead, and
        --updates off is refused.

    setup_instance.py moved [--attested]
        For an instance that is already set up and is now kept somewhere else:
        it has gained a remote, as when it gets its home on GitHub, lost one,
        or been pushed somewhere new.
        Look again, and if the place is safe for private records, write
        what was found to "privacy" in settings.md, and note the place in
        this clone's own git folder, for plain-text-records, which sends
        nothing to a place that is not noted. "start" and "restore" note
        it too. Refuses, and writes nothing, when it is not safe. Where
        anyone can read it, or it is Centered's own or a fork of it, the
        note is emptied, so that nothing is sent from this clone until a
        look finds the place safe. Makes no commit.

    setup_instance.py let-through
        For an instance that is set up, where the checkup finds that git
        leaves out what Centered keeps: write what "start" writes about that,
        where it is not there yet. "wrote" lists the files. Makes no commit.

    setup_instance.py restore [--attested]
        For an instance that was set up before: put back a lost or damaged
        manifest.json as last committed with its list of skills, and a lost
        settings.md.
        Nothing is asked again. Looks again first, and refuses, writing
        nothing, where the place is not safe for private records. Makes no
        commit.

    setup_instance.py set NAME [VALUE]
        Set one of the person's choices in settings.md, leaving every other
        word of the page as it is: "set nudges light", "set checkup_on
        example-desktop-app, example-phone-app". No VALUE empties it.
        A new name of theirs goes on their own record in people too, and
        the name Centered gave git here follows it.
        "set time_zone Europe/London" refuses a name that is not a time zone,
        and changes nothing. "set updates"
        is refused: updates come with Centered itself. Makes no commit.

    setup_instance.py settings [--todays-words]
        Check settings.md after the person may have changed it by hand,
        against the version last committed. A value that plainly means one
        of the choices ("Yes", "OFF.", "automatic") is written the usual
        way and listed under "mended". So is a line that is plainly an
        answer in a form of the person's own ("- Nudges : off"), typed
        over the setting's own line, or by itself where there is none.
        A value that cannot be understood
        is put back to what it was and listed under "put_back", with the
        choices there are. "privacy" is not a choice and is always put
        back, unless "moved" or "restore" wrote it. What else stood on the
        line goes on one of its own under the answer, word for word, and
        is listed with it as "kept". A yes to "telemetry" or
        "contributing" counts only by itself: anything else there is "off".
        "in_doubt" is there where a line may be an answer
        or a sentence of the person's own ("Called: the vet, twice"), and
        lists each: it is left as it is, and nothing goes by it. Where it
        was typed over a setting's own line, that line is back above it.
        "changed" lists what is
        now different from the committed page. Where that page was last
        saved by no skill, as on a website, and nobody has looked at it here
        since, it also has each name of the person's that a skill had saved
        there, or that was there at the last look, and that is gone from the
        page or is another one now. Where
        their full name or what they are called changed, their own record in
        people gets the new name, or has none where the page has none, as
        with "set", and "record" is its path, to be committed with the page.
        "unreadable" is there, and true, when the page is
        not text in UTF-8, as one an older program saved: it is left in
        the letters it has. Makes no commit. Every
        clone of an instance also runs this by itself before each commit
        that changes the page (--at-commit), so a change made by hand never
        goes into the history unchecked; it then prints a line starting
        "Centered settings:" only when something was mended, put back or
        left in doubt, the page is unreadable, or the person's own record
        got a new name, which that commit does not hold.
        The sentences that explain the choices are Centered's own, and a
        page keeps the ones it was written with: none of them is changed
        here but with --todays-words, which only a page of moves asks for.
        The page then has the sentences "start" writes today. Every answer
        stays as it is, by its whole line, at its place on today's page.
        One that has no place there goes under "Other" at the foot, where
        "set" puts such a line. "reworded" says whether this changed the
        page, and "taken_off" lists each line that is gone from it, in the
        page's order: an older sentence of Centered's, or anything the
        person wrote there themselves. A page that was never committed, has
        a change that is not committed or cannot be read as UTF-8 keeps the
        sentences it has, and "left" says which. Not taken with --at-commit.

"look" prints one JSON object. Its "name" is the name of the repository the
instance is kept in, when it has a remote, and "renamed" says whether that
differs from "centered": a person may name their instance what they want the
system called. An instance with no remote has no name here; a folder's name is
not taken as one. Its "kind" is one of:

    local-only  no remote: the instance exists only on this machine
    private     a private repository on GitHub that is not a fork of Centered
    reference   one of 4C²'s own repositories
    fork        a fork of one of them
    public      a public repository: GitHub says so, or it could be read
                without signing in
    unknown     it has a remote, and whether that is private could not be found out

GitHub is asked through the gh command when it is there. When it cannot
answer, the script tries to read the remote without signing in; a repository
that anyone can read is public wherever it is kept.

A remote may send to more than one address. Each is looked at, "kind" is of
the least safe one, "why" names it, and "also_sent_to" lists every one but
the first, which is "remote".

Its "github" says whether the instance is kept in a repository on GitHub, the one
place Centered is made and tested for. It is false for an instance with no remote,
and for one kept anywhere else: those can work, but Centered does not take
them into account as it changes, so they may stop working at any point.

Its "looked_at" is there only as false: this instance is set up, and would be
sent somewhere nobody looked at. "Looking again" in the skill is what to do.

"start", "moved" and "restore" go ahead for private and for local-only.
For unknown they go ahead only with --attested, which records that
the person has said, in so many words, that the repository is private and secure, or
that the assistant has seen on GitHub, through its app's connection, that it is private.
For local-only, "start" goes ahead only where the folder holds nothing else of theirs.

Exit codes:
  0  done
  1  already set up (manifest.json exists), or "start", "try" or "join" in an
     instance that was set up before, where "restore" is what it needs; nothing
     was changed
  2  bad usage, "moved", "let-through", "hand-over" or "home" in an instance
     that is not set up, "restore" in an instance that was never set up, or "start"
     in a repository that holds other things or that an organization owns,
     without --here
  3  skills/catalog.json was not found beside this script; this does not
     look like Centered
  4  this place is not safe for private records, or it holds other things of
     theirs and is kept nowhere else, or git does not work in it, as in one of
     another account's, and nothing of theirs was written; or, with "home
     --done", the step on GitHub is not done yet
  5  this folder holds Centered itself, or its .centered folder holds a
     manifest.json that is something else's; or, with "join", it holds work
     of its own that the instance did not begin from; nothing was written
  6  "start" found no git on this machine; nothing was written
"""

from __future__ import annotations

import argparse
import datetime
import difflib
import importlib.util
import itertools
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import unicodedata
import zoneinfo
from pathlib import Path

ORGANIZATION = "four-corner-circle"
REFERENCE_NAMES = {"centered", "centered-interests", "centered-shared"}
PUBLISHED = f"https://github.com/{ORGANIZATION}/centered.git"  # where Centered itself is, for everyone to read
SYSTEM_NAME = "Centered"
AGENT_NAME = "EF"  # the assistant starts out as EF: it supports the person's executive function
# GitHub's own hosts: the one its addresses name, and the one it takes ssh on, by another port.
GITHUB_HOSTS = {"github.com", "www.github.com", "ssh.github.com"}
# A git address with its host said outright: SCHEME://[WHO@]HOST[:PORT]/PATH, or [WHO@]HOST:PATH as ssh takes it.
WITH_SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*://(?:[^/@]*@)?(\[[^\]]*\]|[^/:@]*)(?::\d*)?/(.*)$")
AS_SSH_TAKES_IT = re.compile(r"^(?:[^/@:]+@)?([^/:@\\]+):(?!/)(.*)$")
ZONE = re.compile(r"[A-Za-z_]+(?:/[A-Za-z0-9_+-]+)+")
APOSTROPHES = re.compile("['`\u00b4\u2018\u2019\u02bb\u02bc\uff07]")
# Letters that are more than a plain one with a mark on it, as people write them without: Łódź is lodz.
PLAIN_LETTERS = str.maketrans({"ø": "o", "ł": "l", "đ": "d", "ð": "d", "ħ": "h", "ı": "i", "æ": "ae", "œ": "oe",
                               "ß": "ss", "þ": "th"})


def zone_name(value: str | None) -> str | None:
    """A time zone's own name ("Europe/London") when the value plainly is
    one, "" for none, or None when it cannot be told. Where this machine has
    no list of zones, a name is taken as written."""
    word = (value or "").strip().strip("\"'`.,;!").strip()
    if not word:
        return ""
    known = zoneinfo.available_timezones()
    if not known:
        return word
    return {zone.lower(): zone for zone in known}.get(word.lower().replace(" ", "_"))


def machine_zone() -> str | None:
    """The zone this computer's clock is set to, when it names a place. A
    cloud machine is usually set to UTC, which says nothing about where the
    person is, so that is never given."""
    name = (os.environ.get("TZ", "").lstrip(":") or os.path.realpath("/etc/localtime")).split("zoneinfo/", 1)[-1]
    for prefix in ("posix/", "right/"):
        name = name[len(prefix):] if name.startswith(prefix) else name
    if not ZONE.fullmatch(name) or name.startswith("Etc/"):
        return None
    return zone_name(name) or None


def today(zone: str | None = None) -> str:
    """Today's date where the person is, when their time zone is known."""
    if zone:
        try:
            return datetime.datetime.now(zoneinfo.ZoneInfo(zone)).date().isoformat()
        except (zoneinfo.ZoneInfoNotFoundError, ValueError):
            pass
    return datetime.date.today().isoformat()  # no time zone kept


def on_github(remote: str | None) -> tuple[str, str] | None:
    """The owner and the name of the repository an address names on GitHub,
    or None where the address is not GitHub's. An address is GitHub's by its
    host alone, with or without a port. A folder, or a path on another host,
    that only has github.com somewhere in it is not: GitHub would be asked
    about some other repository in its place, and its answer taken for this
    one's."""
    address = (remote or "").strip()
    found = WITH_SCHEME.match(address)
    if found and address.lower().startswith("file:"):
        return None
    found = found or AS_SSH_TAKES_IT.match(address)
    if not found or found.group(1).lower().rstrip(".") not in GITHUB_HOSTS:
        return None
    parts = re.sub(r"\.git$", "", found.group(2).strip("/"), flags=re.IGNORECASE).split("/")
    if len(parts) != 2 or not all(parts) or any(re.search(r"\s", part) for part in parts):
        return None
    return parts[0], parts[1]


def git_refuses(root: Path) -> bool:
    """Whether a folder that git would not answer for is in a repository all
    the same: a .git is here or above it. Git refuses a folder that belongs
    to another account on the machine, and one whose .git is damaged. That
    is not a folder with no repository, and what it is kept in cannot be
    looked at."""
    return any((folder / ".git").exists() or (folder / ".git").is_symlink() for folder in [root, *root.parents])


def kept_there(root: Path, remote: str, fetch: bool = True) -> str | None:
    """The branch of a remote that already holds the person's set-up instance,
    or None. Every branch there is looked at, and not only the one this
    place is on: a first setup may have been sent to a branch of its own,
    where the remote would not take its main one. Where more than one
    branch holds an instance, the remote's main one is taken, then the one that
    holds all the others, and then the one that was set up first: the rest
    come in when the instance is next kept in step, or by the places they wait
    for. Nothing is said where the remote cannot be reached. Without fetch,
    only the branches this folder knows of are looked at."""
    if fetch and git(root, "fetch", "--quiet", remote, f"+refs/heads/*:refs/remotes/{remote}/*")[0] != 0:
        return None
    # Asked from the folder the instance's own folder is in, by its name: that one may not be here yet.
    top, own = root.parent, root.name
    listed = git(top, "for-each-ref", "--format=%(refname)", f"refs/remotes/{remote}")[1].splitlines()
    holds = [ref for ref in listed if not ref.endswith("/HEAD")
             and lists_skills(git(top, "show", f"{ref}:./{own}/manifest.json")[1])
             and PRIVACY_LINE.search(git(top, "show", f"{ref}:./{own}/settings.md")[1].encode())]  # both signs
    if not holds:
        return None
    short = len(f"refs/remotes/{remote}/")
    for ref in holds:
        if ref[short:] == "main":
            return "main"
    for ref in holds:
        if all(git(top, "merge-base", "--is-ancestor", other, ref)[0] == 0 for other in holds):
            return ref[short:]

    def began(ref: str) -> str:
        added = git(top, "-c", "log.showRoot=true", "log", "--full-history", "--diff-filter=A",
                    "--format=%ct %H", ref, "--", f"{own}/manifest.json")[1].splitlines()
        return min(added) if added else "~"

    return min(holds, key=began)[short:]


def run(args: list[str], cwd: Path) -> tuple[int, str]:
    try:
        done = subprocess.run(args, cwd=cwd, capture_output=True, text=True, errors="replace", timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return 1, ""
    return done.returncode, done.stdout.strip()


# The line setup writes on the settings page of every instance, and nothing else would.
PRIVACY_LINE = re.compile(rb"(?m)^privacy:[ \t]*(?:local|checked|attested)[ \t]*\r?$")


def lists_skills(held: str | bytes) -> bool:
    """Whether what a manifest.json holds is an instance's list of skills. Other
    things go by that name, a browser extension's among them, and nothing
    in a file of that name can prove whose it is. So only one that reads as
    a list of skills is taken for an instance's, and only beside the settings
    page of one: see signs."""
    try:
        found = json.loads(held)
    except ValueError:
        return False
    return isinstance(found, dict) and isinstance(found.get("skills"), list)


def signs(folder: Path) -> tuple[bool, bool]:
    """The two signs of a set-up instance at the top of a folder: a manifest.json
    that reads as a list of skills, and the privacy line that setup writes
    in settings.md. An instance has both. The list alone is something else's.
    The line alone is an instance whose manifest.json is lost or damaged."""
    def held(name: str) -> bytes:
        try:
            return (folder / name).read_bytes()
        except OSError:
            return b""
    return lists_skills(held("manifest.json")), bool(PRIVACY_LINE.search(held("settings.md")))


# The one folder, at the top of a person's repository, that holds their instance:
# their records, their settings, their list of skills and everything else
# Centered keeps for them. It is hidden, so that the rest of what is at the
# top of that repository is theirs to see and to use.
HIDDEN = ".centered"


def places(start: Path) -> list[Path]:
    """Where an instance may be, looking from a folder: the hidden folder each
    folder on the way up holds, or that folder itself where it is one. It
    ends at the top of the repository the folder is in. One that was brought
    into the folder an instance is in is a place of its own, to be looked at
    as such, unless it is inside that instance."""
    way = [start, *start.parents]
    inside = HIDDEN in start.parts
    top = next((n for n, folder in enumerate(way) if not inside and os.path.lexists(folder / ".git")), len(way))
    return [folder if folder.name == HIDDEN else folder / HIDDEN for folder in way[:top + 1]]


def find_root(start: Path) -> Path | None:
    """The instance a folder is in or holds, if there is one: set up, or set up
    once and known by its settings page, with its list of skills lost or
    damaged. It is looked for from anywhere in the repository it is in:
    from inside the instance's own folder, and from the folders above that."""
    return next((copy for copy in places(start) if signs(copy)[1]), None)


def plugin_folder(start: Path) -> Path | None:
    """The folder a person's own instance is set up in, beside the plugin that
    carries Centered's skills: the hidden folder at the top of the git
    repository the folder is in, or in the folder itself. None where this
    script is not among Centered's skills."""
    if not (SKILLS / "catalog.json").is_file():
        return None
    if start.name == HIDDEN:
        return start
    code, out = run(["git", "rev-parse", "--show-toplevel"], start)
    return (Path(out).resolve() if code == 0 and out else start) / HIDDEN


def others(folder: Path) -> int:
    """How many things at the top of a folder are neither an instance's own
    folder, nor what a new repository may start with, nor what an app or an
    editor keeps for a folder it has opened. They are the person's own:
    setup asks whether it goes beside them, and leaves them as they are.
    The note that begins a conversation offers Centered by itself only in
    a folder that holds nothing yet. A folder that cannot be read counts as
    holding something."""
    counted_out = {HIDDEN} | NEW_REPOSITORY | APP_FOLDERS | EDITOR_FOLDERS
    try:
        return sum(1 for path in folder.iterdir() if path.name not in counted_out)
    except OSError:
        return 1


def write_commands(root: Path) -> dict[str, list[str]]:
    """The commands that let the person or an assistant call each skill by
    its name, written from manifest.json as skill-updates keeps them: what was
    written and what was taken away."""
    try:
        spec = importlib.util.spec_from_file_location(
            "centered_skill_sync", SKILLS / "skill-updates" / "scripts" / "skill_sync.py")
        sync = importlib.util.module_from_spec(spec)
        sys.modules["centered_skill_sync"] = sync
        spec.loader.exec_module(sync)
        manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
        return sync.write_commands(root, manifest)
    except Exception:  # without skill-updates the checkup finds them missing, and writes them
        sys.modules.pop("centered_skill_sync", None)
        return {"written": [], "removed": []}


def borrowed(skill: str, script: str):
    """Another skill's script, so that what it finds is found here the same way."""
    name = f"centered_{script}"
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, SKILLS / skill / "scripts" / f"{script}.py")
        sys.modules[name] = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(sys.modules[name])
    return sys.modules[name]


def keeping():
    """The script plain-text-records fetches and sends with. It is asked which
    remote an instance is kept at and every place that leads to, so that what
    is looked at here is what is sent to, and it is told what was looked at."""
    return borrowed("plain-text-records", "sync_instance")


def note_place(root: Path, privacy: str) -> None:
    """The place this instance is kept was looked at and is safe: note every
    address it is sent to, and plain-text-records sends to no other. What
    was found is noted too, for the check of a settings page changed by
    hand, which puts back a privacy line this script did not write."""
    keeping().note_looked_at(root.parent, keeping().kept_at(root.parent)[1], privacy)


def plugin_entry(source: str) -> dict:
    """The plugin that carries the published skills, as its own manifest
    names it: its name, its version when it gives one, and where it is
    published from."""
    entry = {"name": source.split("/")[-1]}
    for page in (SKILLS.parent / ".claude-plugin" / "plugin.json", SKILLS.parent / "plugin.json"):
        try:
            given = json.loads(page.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(given, dict):
            if isinstance(given.get("name"), str) and given["name"]:
                entry["name"] = given["name"]
            if isinstance(given.get("version"), str) and given["version"]:
                entry["version"] = given["version"]
            break
    entry["source"] = source
    return entry


# What an environment may sign git in with, or send what it asks through: none of it is handed on.
SIGNS_IN = re.compile(r"(?i)^(GIT_|SSH_|GH_|GITHUB_|GCM_|.*(?:TOKEN|PASSWORD|CREDENTIAL|ASKPASS|NETRC)).*$")
GOES_THROUGH = re.compile(r"(?i)^(?:https?|all|ftp|no)_proxy$")


def without_sign_in(address: str) -> str:
    """A web address without who signs in there and with what."""
    return re.sub(r"(?i)^(https?://)[^/@]*@", r"\1", address)


def open_to_all(remote: str) -> bool:
    """True when the remote can be read with no sign-in at all. The reading
    is made with nothing that could sign git in: none of the settings and
    none of the environment a sign-in can come from, and a home with nothing
    in it. Where what is asked would go through a proxy, the reading is not
    made, and the answer is no: some proxies sign in by themselves, and what
    they let through says nothing about who else can read it."""
    if any(GOES_THROUGH.match(name) and value for name, value in os.environ.items()):
        return False
    url = remote
    scp_like = re.match(r"^(?:ssh://)?git@([^:/]+)[:/](.+)$", remote)
    if scp_like:
        url = f"https://{scp_like.group(1)}/{scp_like.group(2)}"
    if not url.lower().startswith(("https://", "http://")):
        return False
    url = without_sign_in(url)
    with tempfile.TemporaryDirectory() as nobody:
        env = {
            **{name: value for name, value in os.environ.items() if not SIGNS_IN.match(name)},
            "GIT_TERMINAL_PROMPT": "0",
            "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_CONFIG_NOSYSTEM": "1",
            "HOME": nobody,
            "XDG_CONFIG_HOME": nobody,
        }
        try:
            done = subprocess.run(
                ["git", "-c", "credential.helper=", "-c", "core.askPass=", "ls-remote", "--heads", url],
                cwd=nobody,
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


def one_line(value: str | None) -> str | None:
    value = " ".join((value or "").split())
    return value or None


def in_plain_letters(name: str) -> str:
    """A name in small letters, with no marks on them and no apostrophes, as a
    file or a repository is named after it: Café is cafe, and O'Brien obrien."""
    letters = unicodedata.normalize("NFKD", APOSTROPHES.sub("", name))
    return "".join(letter for letter in letters if not unicodedata.combining(letter)).lower().translate(PLAIN_LETTERS)


def classify(remote: str | None, facts: dict | None, readable: bool = False) -> tuple[str, str]:
    """Decide the kind of place from the remote's address, what GitHub says,
    and whether the remote could be read without signing in."""
    if not remote:
        return "local-only", "There is no remote, so the instance exists only on this machine."
    match = on_github(remote)
    if match:
        owner, name = match[0].lower(), match[1].lower()
        if owner == ORGANIZATION and name in REFERENCE_NAMES:
            return "reference", "This is one of 4C²'s own repositories, not a personal instance."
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
        return "fork", "This repository is a fork of one of 4C²'s own."
    if facts.get("private") is True:
        return "private", "GitHub reports this repository as private."
    if facts.get("private") is False:
        return "public", "GitHub reports this repository as public."
    return "unknown", "GitHub did not say whether this repository is private."


# The kinds of place, the least safe first.
KINDS = ("reference", "fork", "public", "unknown", "private", "local-only")


def look_at(remote: str | None, top: Path, here_only: bool) -> tuple[str, str, bool]:
    """The kind of place one address leads to, and why: what GitHub says of a
    repository there, and otherwise whether it can be read without signing in.
    Then whether GitHub says that an organization owns it."""
    facts = None
    match = on_github(remote)
    if match and not here_only:
        code, out = run(["gh", "api", f"repos/{match[0]}/{match[1]}"], top)
        if code == 0:
            try:
                facts = json.loads(out)
            except json.JSONDecodeError:
                facts = None
    readable = False
    if remote and facts is None and not here_only and not classify(remote, None)[0] == "reference":
        readable = open_to_all(remote)
    owned = ((facts or {}).get("owner") or {}).get("type") == "Organization"
    return (*classify(remote, facts, readable), owned)


def last_committed(root: Path, name: str, wanted=None) -> bytes | None:
    """A file at the top of the instance as it was when last committed, if the history has
    it: from HEAD, or else from just before the commit that took it away.
    With wanted, the last one committed that passes it, looking back
    through the history as far as it must."""
    # Asked from the folder the instance's own folder is in, by its name: that one may be gone.
    top, name = root.parent, f"{root.name}/{name}"

    def show(spec: str) -> bytes | None:
        try:
            done = subprocess.run(["git", "show", f"{spec}:./{name}"], cwd=top, capture_output=True, timeout=30)
        except (OSError, subprocess.TimeoutExpired):
            return None
        return done.stdout if done.returncode == 0 and (wanted is None or wanted(done.stdout)) else None

    found = show("HEAD")
    if found is not None:
        return found
    code, changed = run(["git", "rev-list", "HEAD", "--", name], top)
    for commit in changed.split()[:None if wanted else 1] if code == 0 else []:
        found = show(commit) or show(f"{commit}^1") or show(f"{commit}^2")
        if found:
            return found
    return None


def had_the_line(root: Path) -> bool:
    """Whether the instance's history holds a settings.md with the privacy line
    that setup writes, however far back: a line that a later commit changed
    or took out does not make the instance something else's."""
    return last_committed(root, "settings.md", PRIVACY_LINE.search) is not None


def sample_line(line: str) -> bool:
    try:
        return json.loads(line).get("sample") is True
    except (ValueError, AttributeError):
        return False


def sort_records(root: Path, clear: bool = False) -> tuple[list[str], int]:
    """Before setup, tell the invented samples in records/ from what is the
    person's own. A sample is marked: "sample: true" in a Markdown file's
    frontmatter, or "sample": true on a line of a .jsonl file; and
    records/README.md is the samples' own page. With clear, the samples go:
    a file that holds only samples is removed, with a folder that leaves
    empty, and a file that also holds lines of the person's own keeps those.
    Nothing of the person's is ever changed. Returns the files the samples
    were in, and how many files hold something of the person's own."""
    records = root / "records"
    if not records.is_dir():
        return [], 0
    samples: list[str] = []
    own = 0
    for path in sorted(p for p in records.rglob("*") if p.is_file() and not p.name.startswith(".")):
        shown = path.relative_to(root).as_posix()
        if "/.git/" in shown:
            continue  # what a git repository of the person's own holds
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            own += 1  # not a page Centered wrote: the person's, left as it is
            continue
        if shown == SAMPLES_PAGE and text.startswith(SAMPLES_TITLE):
            keep = ""
        elif path.suffix == ".md":
            front = FRONTMATTER.search(text)
            keep = "" if front and SAMPLE_MARK.search(front.group(1)) else text
        elif path.suffix == ".jsonl":
            lines = [line for line in text.split("\n") if line.strip()]
            theirs = [line for line in lines if not sample_line(line)]
            keep = text if len(theirs) == len(lines) else "".join(line + "\n" for line in theirs)
        else:
            keep = text
        if keep == text:
            own += 1
            continue
        samples.append(shown)
        own += 1 if keep else 0
        if clear:
            if keep:
                path.write_text(keep, encoding="utf-8")
            else:
                path.unlink()
    for folder in (each for shown in samples if clear for each in (root / shown).parents):
        if records in folder.parents and folder.is_dir() and not any(folder.iterdir()):
            folder.rmdir()
    if clear and not any(records.iterdir()):
        records.rmdir()
    return samples, own



def samples_from(source: Path, day: str, zone: str | None) -> dict[str, str]:
    """The samples as they are on a given day, by their place in records/.
    Every date in them is moved by the same number of days, so that the
    newest day in their logs is the day before that one; a date that comes
    round every year moves as it falls in that same year. A line of a log
    goes to the file of the month it is now in, and a time gets the offset
    of the person's own zone, or of this machine's."""
    pages = {path.relative_to(source).as_posix(): path.read_text(encoding="utf-8")
             for path in sorted(source.rglob("*")) if path.is_file() and not path.name.startswith(".")}
    pages.pop("README.md", None)
    logged = [json.loads(line)["at"][:10] for place, text in pages.items() if MONTH_FILE.search(place)
              for line in text.split("\n") if line.strip()]
    if not logged:
        return pages
    newest = datetime.date.fromisoformat(max(logged))
    by = datetime.date.fromisoformat(day) - datetime.timedelta(days=1) - newest

    def moved(found: re.Match) -> str:
        year, rest, time = found.groups()
        date = (datetime.date.fromisoformat(f"{newest.year if year == '-' else year}{rest}") + by).isoformat()
        if year == "-":
            return f"-{date[4:]}"
        if not time:
            return date
        there = datetime.datetime.fromisoformat(f"{date}{time[:9]}")
        return (there.replace(tzinfo=zoneinfo.ZoneInfo(zone)) if zone else there.astimezone()).isoformat()

    placed: dict[str, str] = {}
    for place, text in pages.items():
        text = A_DATE.sub(moved, text)
        if not MONTH_FILE.search(place):
            placed[place] = text
            continue
        for line in filter(None, text.split("\n")):
            month = MONTH_FILE.sub(f"/log/{json.loads(line)['at'][:7]}.jsonl", place)
            placed[month] = f"{placed.get(month, '')}{line}\n"
    return placed


def place_samples(root: Path, source: Path, day: str, zone: str | None = None) -> int:
    """For trying: copy the samples from records-sample/ into records/, where
    the skills read them, dated from the day given. A file already in
    records/ is the person's: a .jsonl file gets the sample lines it does
    not have yet at its end, where it is text in UTF-8, and any other is
    left as it is. Returns how many files the samples went into. Centered
    keeps them beside its skills."""
    if not source.is_dir():
        return 0
    placed = 0
    for relative, text in samples_from(source, day, zone).items():
        target = root / "records" / relative
        if not target.exists():
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
        elif target.suffix == ".jsonl" and target.is_file() and keeping().is_text(target.read_bytes()):
            there = target.read_text(encoding="utf-8")
            have = set(there.split("\n"))
            new = [line for line in text.split("\n") if line.strip() and line not in have]
            if not new:
                continue
            joined = there if not there or there.endswith("\n") else there + "\n"
            target.write_text(joined + "".join(line + "\n" for line in new), encoding="utf-8")
        else:
            continue
        placed += 1
    return placed


def cannot_send(root: Path) -> dict:
    """Whether nothing can be sent from here, asked before the first question:
    {"cannot_send": why}, or nothing where something can, or where what git
    said does not tell. Every branch here is named at once, so that a new
    repository with nothing in it yet still has git ask."""
    script, top = keeping(), root.parent
    called, _ = script.kept_at(top)
    tried = script.git(top, "push", "--quiet", "--dry-run", "--no-verify", called, "refs/heads/*:refs/heads/*",
                       check=False, timeout=20, told=script.PLAINLY)
    why = script.why_not(tried) if tried.returncode != 0 else None
    return {"cannot_send": why} if why else {}


def cannot_send_yet() -> bool:
    """The same, asked before there is a repository to send to: whether this
    app lets nothing be sent to GitHub. It is asked at Centered's own public
    address, from an empty repository, with no account and nothing to send.
    Only what stands in the way before GitHub counts. That nobody is signed
    in does not: nobody is, here, and it is GitHub that says so. Nor does an
    answer about that one repository, passed on in lines that begin
    "remote:": it says nothing of one of the person's own."""
    script = keeping()
    nobody = {**script.PLAINLY, "GIT_ASKPASS": "", "SSH_ASKPASS": ""}  # an editor may put up a window to sign in with
    with tempfile.TemporaryDirectory() as empty:
        git(Path(empty), "init", "-q")
        tried = script.git(Path(empty), "-c", "credential.helper=", "push", "--quiet", "--dry-run", "--no-verify",
                           PUBLISHED, "refs/heads/*:refs/heads/*", check=False, timeout=10, told=nobody)
    return tried.returncode != 0 and script.why_not(tried) == "blocked" \
        and not re.search(rb"(?m)^remote: ", tried.stderr)


def look(root: Path, here_only: bool = False) -> dict:
    """What kind of place this is: root is the instance's own folder, which may
    not be there yet, and the place is the repository that folder is at the
    top of. With here_only, nothing outside this machine is asked: the
    kind is then only what the folder itself shows."""
    top = root.parent
    code, _ = run(["git", "rev-parse", "--git-dir"], top)
    is_git = code == 0
    refused = not is_git and git_refuses(top)
    # Every address the instance is sent to is looked at, and it is no safer than the least safe of them.
    called, leads = keeping().kept_at(top) if is_git else (None, {})
    remote, *more = leads.values() or [None]
    found = {address: look_at(address, top, here_only) for address in (remote, *more)}
    least = min(found, key=lambda address: KINDS.index(found[address][0]))
    kind, why, _ = found[least]
    if more:
        why = f"{why} That is {without_sign_in(least)}."
    if refused:
        kind, why = "unknown", GIT_REFUSES
    name = remote_name(remote)
    accepted = None
    listed, page = signs(root)
    set_up = listed and page
    if set_up:
        try:
            accepted = bool(json.loads((root / "manifest.json").read_text(encoding="utf-8")).get("accepted"))
        except (ValueError, AttributeError):
            accepted = False
    # The person may have set their instance up from another place already, and it may not have reached this one:
    # every branch where it is kept is looked at, before anything is asked, in a repository that is public now as
    # well. Not in Centered's own or a fork of it, where none is kept. A clone of a public project is gone by as it
    # is: to fetch every branch of a big one could keep the person waiting for the welcome.
    there = None
    if remote and not set_up and not here_only and kind not in ("reference", "fork"):
        begun = git(root, "rev-parse", "--verify", "--quiet", "HEAD")[0] == 0
        there = kept_there(root, called, fetch=kind != "public" or not begun)
    # Whether this was an instance once, for restore to put right: the settings line is here, and manifest.json is
    # gone or is a file of its own that is damaged; or a list of skills is here, and a page in the history
    # has the line; or neither is here, and the manifest.json last committed lists skills.
    manifest = root / "manifest.json"
    here = manifest.exists() or manifest.is_symlink()
    was = not set_up and is_git and (
        (not here or manifest.is_file() and not manifest.is_symlink()) if page
        else had_the_line(root) if listed
        else not here and lists_skills(last_committed(root, "manifest.json") or b""))
    # A manifest.json that is here and is not an instance's, nor one that was: a file of something else's.
    other = not set_up and not was and here
    before = {} if set_up else {
        "set_up_before": was,
        "own_records": sort_records(root)[1],
        "others": others(top),
        **({"other_manifest": True} if other else {}),
        **({"holds_centered": True} if (top / "skills" / "catalog.json").is_file() else {}),
    }
    return {
        "copy": str(root),
        "trying": (root / TRYING).is_file() and not set_up,
        "set_up": set_up,
        **before,
        **({"git_refuses": True} if refused else {}),
        **({"set_up_there": there} if there else {}),
        **({} if accepted is None else {"accepted": accepted}),
        "git": is_git,
        "remote": remote and without_sign_in(remote),
        **({"also_sent_to": [without_sign_in(address) for address in more]} if more else {}),
        **({"looked_at": False} if set_up and keeping().to_look_at(root, leads) else {}),
        "name": name,
        "renamed": bool(name) and name.lower() != SYSTEM_NAME.lower(),
        "kind": kind,
        "why": why,
        **({"organization": True} if any(owned for _, _, owned in found.values()) else {}),
        "github": bool(on_github(remote)),
        "time_zone": machine_zone(),
    }


ACCEPTED_PAGE = "docs/at-your-own-risk.md"
TRYING = "trying.md"
SAMPLES = "records-sample"  # where Centered keeps its invented samples
SAMPLES_PAGE = "records/README.md"  # the samples' page, in records/ before they moved
SAMPLES_TITLE = "# Sample records"
MONTH_FILE = re.compile(r"/log/\d{4}-\d{2}\.jsonl$")
# A day in a sample, with the time and the offset after it where it has them: "2026-11-28", or "--07-22" every year.
A_DATE = re.compile(r"(?<![\w-])(\d{4}|-)(-\d{2}-\d{2})(T\d{2}:\d{2}:\d{2}[+-]\d{2}:\d{2})?(?![\d-])")
FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---\s*$", re.DOTALL | re.MULTILINE)
SAMPLE_MARK = re.compile(r"^sample:\s*true\s*$", re.MULTILINE)
TRYING_PAGE = """# Trying 4C² Centered

This instance is being tried with the sample records that come with
4C² Centered. Its terms, at
https://centered.fourcornercircle.com/docs/at-your-own-risk.html, have
not been agreed to.

While this page is here:

- nothing you say is kept in this instance, and no record of yours is
  added or changed;
- the people and things in `records/` are invented samples;
- your assistant says what it would have kept, so that you can see how
  4C² Centered works.

To use 4C² Centered for real, say "set me up". This page then goes.

Trying since {day}.
"""
SETTING_LISTS = ("sources", "checkup_on", "nudges_without")
# The folder this skill sits in, beside every other published skill. That
# folder is the plugin's, and the instance holds none of them.
SKILLS = Path(__file__).resolve().parents[2]
# The kinds of the plugin's skills that the app does not list, and that join
# the person's list only when they are wanted. Every other kind is listed
# from the start.
WHEN_WANTED = ("interest", "shared")
# What a new repository may start with: a page or two its host offers to
# begin with.
NEW_REPOSITORY = {".git", ".gitignore", ".gitattributes", ".DS_Store", "README", "README.md", "LICENSE",
                  "LICENSE.md", "LICENSE.txt"}
# Where an app keeps what it reads for a folder, such as Claude Code's settings
# for it, and where the commands that call each skill by name are written.
APP_FOLDERS = {".claude", ".agents"}
# What an editor keeps in a folder it has opened: its own settings for that
# folder, which say nothing of what the folder is for. A new folder opened
# in one before setup is still a folder of the person's own.
EDITOR_FOLDERS = {".vscode", ".idea", ".zed", ".obsidian"}
OTHER_MANIFEST = ("The manifest.json here is not a Centered instance's list of skills, and setup writes "
                  "nothing over it. If this is the person's instance, that file is damaged: put back the one last "
                  "committed that lists skills. If it is something else's, this is not a folder for Centered.")
HOLDS_CENTERED = ("This folder holds Centered itself, its skills and their list. Centered keeps a person's records "
                  "apart from it, in a repository of their own. Nothing was written.")


def read_settings(copy: Path) -> dict:
    """The person's choices: the 'key: value' lines of settings.md."""
    page = copy / "settings.md"
    if not page.is_file():
        return {}
    found = {}
    for line in keeping().read_page(page).splitlines():
        match = re.match(r"^([a-z_]+):[ \t]*(.*)$", line)
        if not match or not match.group(2).strip():
            continue
        key, value = match.group(1), match.group(2).strip()
        found[key] = [part.strip() for part in value.split(",") if part.strip()] if key in SETTING_LISTS else value
    return found


SETTINGS_PAGE = """# Your settings

This page holds your choices for this instance of 4C² Centered. Nothing
here can break anything, and nothing here is urgent.

**To change something**, do either of these:

- Ask. "Call me Ro" or "set my nudges to light" is enough.
- Or change it here yourself: find the line that looks like
  `name: value`, change the word after the colon, and save.

Each choice below starts with a question, then the answers you can
give, then your answer. Of these, setup asks only about the four names
and the summary. Whatever this page says is what happens, so long as it
can be understood. A word that cannot be is put back as it was, and a
choice about sending something is off then. Either way you are told.
{names}<<time_zone>>{updates_part}
## May a short summary go back to the people who make 4C² Centered?

It says which parts of 4C² Centered were used and which didn't work
well, so they can be improved. It never holds your records, names or
words, and you keep a copy of anything sent.
See https://centered.fourcornercircle.com/docs/usage-report.html for an
example.

- on: a summary goes once a month
- off: no summary goes

telemetry: {telemetry}
<<contributing>>
## How much should Centered speak first?

Now and then Centered may say one soft sentence without being asked:
about something that was helping you, about slowing down, or about
something that went well. This was not asked at set-up. It starts on
auto.

- auto: Centered looks after it for you. Ask it to stop, and it rests
  for weeks or months, then comes back lightly
- off: never
- light: about once a fortnight at most
- usual: about once a week at most
- more: every few days at most

nudges: auto

If there are kinds you would rather not get, name them on the next
line with commas between them. The kinds are: centering (a gentle move
back to center), back (back to something that was helping), slow-down,
low-energy (one small thing when you are worn out), encouragement and
set-aside (bringing back something you wanted and had no time for).
Leave it empty to get all of them.

nudges_without:

## How often should Centered check itself over?

Where your assistant can run things on a schedule, and Centered is
there when they run, Centered looks over your records and its own files
between conversations, and puts right small slips of its own, such as a
detail it guessed. You do not have to do anything.

- daily, weekly or monthly
- off: only when you ask, or when something turns out to be broken
- empty: not set up anywhere yet, so about once a month, while you talk

checkup:

Centered fills in the next line itself. It lists where that schedule
lives.

checkup_on:

## Where this instance is kept

This one is not a choice. Centered writes down how it knows this instance
is private:

- local: it is only on this machine
- checked: the place it is kept says it is private
- attested: you said it is private and secure, or your assistant saw on
  GitHub that it is private

Changing the word here does not move anything or make anything public
or private. Centered looks again whenever where the instance is kept
changes.

privacy: {privacy}
"""


CONTRIBUTING_PART = """
## May what you offer become part of 4C² Centered?

Now and then you may offer the people who make 4C² Centered a change to
a skill, or a skill of your own. For it to be used, you agree to
the contributor agreement,
at https://centered.fourcornercircle.com/docs/contributor-agreement.html:
it is your own work, you give it freely, and 4C² may license it
commercially as well as openly. This was not asked at set-up. You are
asked the first time you offer one, and only reminded after that.

A fault you found, an idea or a comment needs no agreement. It is sent
only when you have seen it and said yes, whatever the answer here.

- on: you have agreed, and what you offer may be used
- off: you have not agreed, or have taken it back. No change and no
  skill of yours is sent. What was sent while it was on stays as it was
  given.

contributing: off
"""
TIME_ZONE_PART = """
## What time zone are you in?

Days and times are worked out in it, wherever your assistant happens to
run. This was not asked at set-up: Centered fills it in when it can
tell, as a name such as Europe/London. Leave it empty and the machine's
own clock is used.

time_zone: {time_zone}
"""
# Updates come with Centered itself, which the app brings with the plugin:
# there is nothing to choose, so the page says where they come from.
UPDATES_PART = """
## Where do updates come from?

Skills are the small sets of instructions 4C² Centered works from. They
come with 4C² Centered itself, which is kept apart from your records, and
they improve when it is updated. 4C² Centered comes as a plugin for your
assistant's app: the app updates it, and whether that happens by itself
is set in the app's settings for plugins, not here.
"""
WITH_CENTERED = ("Updates come with Centered itself: the app brings them with the plugin, when its settings for "
                 "plugins say so. No choice about them is kept here.")
SETTINGS_PAGE = SETTINGS_PAGE.replace("<<contributing>>\n", CONTRIBUTING_PART + "\n")
SETTINGS_PAGE = SETTINGS_PAGE.replace("<<time_zone>>", TIME_ZONE_PART)
# A choice added after an instance was set up arrives with its whole explanation.
LATER_PARTS = {"contributing": CONTRIBUTING_PART, "time_zone": TIME_ZONE_PART}


NAMES_PART = """
## What would you like to call this?

Any name you like. It is used when we talk. No file or folder is
renamed.

system_name: {system_name}

## What's your full name?

What I write down for you is signed with it, and it is on your own
record among the people in your life. It goes nowhere else unless you
ask. Leave it empty, and what I call you stands there instead.

full_name: {full_name}

## What should I call you?

Leave it empty and no name is used.

called: {called}

## What would you like to call me?

I start out as EF: I'm here to support your executive function. Any
name you like.

assistant_name: {assistant_name}
"""
NAMES = ("system_name", "full_name", "called", "assistant_name")
USUAL = {"telemetry": "off", "contributing": "off", "nudges": "auto", "system_name": SYSTEM_NAME, "assistant_name": AGENT_NAME}


def names_part(names: dict) -> str:
    text = NAMES_PART.format(**{key: one_line(names.get(key)) or USUAL.get(key, "") for key in NAMES})
    return re.sub(r"[ \t]+$", "", text, flags=re.MULTILINE)


def write_setting(root: Path, key: str, value: str) -> bool:
    """Set one line of settings.md, leaving every other word as it is: what
    stood behind the answer before goes on a line of its own under it."""
    page = root / "settings.md"
    if not page.is_file():
        page.write_text(SETTINGS_PAGE.format(updates_part=UPDATES_PART, telemetry="off", privacy="local",
                                             names=names_part({}), time_zone=""), encoding="utf-8")
    text = page.read_text(encoding="utf-8", errors="surrogateescape")  # what is not in UTF-8 stays as it is
    line = f"{key}: {value}".rstrip()
    written = re.compile(rf"^{re.escape(key)}:[ \t]*(.*)$", re.MULTILINE)
    if written.search(text):
        # Every line there is for it: a page changed by hand may have two, and the last is the one that is read.
        changed = written.sub(lambda was: f"{line}\n{besides(key, was.group(1).strip())}".rstrip("\n"), text)
    elif key in LATER_PARTS:
        changed = text.rstrip("\n") + "\n" + re.sub(rf"^{key}:.*$", line, LATER_PARTS[key], flags=re.MULTILINE)
    else:
        more = "" if "\n## Other\n" in text else "\n## Other\n\n"
        changed = text.rstrip("\n") + "\n" + more + line + "\n"
    if changed != text:
        page.write_text(changed, encoding="utf-8", errors="surrogateescape")
    return changed != text


# A record is the person's own where "myself" is what it says they are to them, alone or in a list, on its line or
# below it. "The one I can be myself around" is a friend.
MYSELF = re.compile(r"""(?m)^to_me:(?:(?:.*[\[,])?|[ \t]*\n(?:[ \t]*-.*\n)*?[ \t]*-)"""
                    r"""[ \t]*["']?myself["']?[ \t]*(?:[\],#].*)?$""")
# The name at the top of a record, in quotation marks or without, and a comment behind it.
NAMED = re.compile(r"""(?m)^name:[ \t]*(?:"((?:[^"\\]|\\.)*)"|'((?:[^']|'')*)'|(.*?))([ \t]+#.*)?[ \t]*$""")


THEIRS = ("full_name", "called")  # the two lines of the settings page that have the person's own name


def bare(name: str) -> str:
    """A name without the quotation marks somebody typed around it."""
    return one_line(re.sub(r"""\A(["'`])((?:(?!\1).)*)\1\Z""", r"\2", name)) or ""


def their_name(root: Path) -> str:
    """The name their own record has: their full name on the settings page, or
    what they are called. One typed on a website, where nothing checks the
    page, may stand there in quotation marks."""
    settings = read_settings(root)
    return next(filter(None, (bare(settings.get(key, "")) for key in THEIRS)), "")


def own_records(root: Path) -> list[tuple[Path, str]]:
    """Each record in people that says it is the person's own, with the top of it."""
    folder = root / "records" / "personhood" / "people"
    tops = [(path, keeping().read_page(path).partition("\n---\n")[0])
            for path in (sorted(folder.glob("*.md")) if folder.is_dir() else [])]
    return [(path, top) for path, top in tops if top.startswith("---\n") and MYSELF.search(top)]


def name_on(top: str) -> tuple[str, str]:
    """The name at the top of a record, and the comment behind it."""
    found = NAMED.search(top)
    double, single, bare, comment = found.groups(default="") if found else ("",) * 4
    return re.sub(r"\\(.)", r"\1", double) or single.replace("''", "'") or bare, comment


def has_name(top: str, name: str) -> bool:
    """Whether a record has this name, or none where the name is empty."""
    said, comment = name_on(top)
    # In a name such as "Unit #4" the end only looks like a comment.
    return name == said or bool(name and re.fullmatch(re.escape(name) + r"(?:[ \t]+#.*)?", said + comment))


def names_elsewhere(root: Path) -> tuple[dict[str, str], set[str]]:
    """Where the settings page was last saved by no skill, as on a website,
    and nobody has looked at it here since: each of the person's two name
    lines that had a name when a skill last saved the page, or when it was
    looked at here after that, and has none or another now, with what it says
    now. And every name that those lines ever had. Neither anywhere else, nor
    where the history does not tell."""
    # Before a commit git may have been told which repository it is in, and takes the folder it is run in for its top:
    # that is left out while this is asked, since it is asked from inside the instance's own folder.
    told = os.environ.pop("GIT_DIR", None)
    try:
        elsewhere = keeping().typed_elsewhere(root)
    finally:
        os.environ.update({"GIT_DIR": told} if told is not None else {})
    if not elsewhere:
        return {}, set()
    # Asked for from the folder the instance's own folder is in, by its name, as check_settings asks.
    top, page = root.parent, f"{root.name}/settings.md"
    saved = run(["git", "rev-list", "-1", "--basic-regexp", "--grep=^Skill: ", "HEAD", "--", page], top)[1]
    if saved:  # what was looked at here since then has been followed already
        seen = git(root, "config", "--local", "--get", keeping().LOOKED)[1]
        since = run(["git", "rev-list", f"{saved}..HEAD", "--", page], top)[1].split()
        saved = next((one for one in since if seen
                      and run(["git", "rev-parse", f"{one}:./{page}"], top)[1] == seen), saved)
    was = settings_lines(run(["git", "show", f"{saved}:./{page}"], top)[1]) if saved else {}
    now = settings_lines(keeping().read_page(root / "settings.md"))
    other = {name: now[name] for name in THEIRS
             if name in now and was.get(name) and bare(was[name]) != bare(now[name])}
    if not other:
        return {}, set()
    pages = run(["git", "-c", "log.showRoot=true", "log", "-p", "--no-color", "--no-ext-diff", "--format=", "--", page],
                top)[1]
    return other, {bare(name) for name in re.findall(rf"(?m)^[-+ ](?:{'|'.join(THEIRS)}):[ \t]*(\S.*)$", pages)}


def own_record(root: Path, had: set[str] | None = None) -> str | None:
    """The person's own record in people, kept in step with the names in
    settings.md, which win: made once they have given a name, its name
    changed when theirs is, and taken off when the page has none any more.
    Where more than one record says it is theirs, this cannot tell which to
    change, and changes none: the checkup says so. With had, the names that
    the page has had, a name on the record that is none of them stays.
    Returns the path written, if any."""
    name, own, folder = their_name(root), own_records(root), root / "records" / "personhood" / "people"
    if len(own) > 1 or any(has_name(top, name) for _, top in own):
        return None
    if own and had is not None and not any(has_name(own[0][1], one) for one in {"", *had}):
        return None  # the page never had that name, so it cannot have lost it
    if own:
        path = own[0][0]
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            return None  # an older program saved it, in letters of its own: it is left as it is
        head = text.partition("\n---\n")[0]
        body, was, (old, comment) = text[len(head):], NAMED.search(head), name_on(head)
        line = f"\nname: {name}{comment}" if name else f"\n{comment.strip()}" if comment else ""
        head = head[:was.start() - 1] + line + head[was.end():] if was else head.replace("---", f"---{line}", 1)
        # The heading this script writes is the name as well: where it still is just that, it goes along.
        old = re.escape(old)
        if name:
            body = re.sub(rf"\A(\n---\n+# ){old}(?=[ \t]*(?:\n|\Z))", lambda found: found.group(1) + name, body)
        else:
            body = re.sub(rf"\A(\n---\n)\n*# {old}[ \t]*(?:\n|\Z)", r"\1", body)
        path.write_text(head + body, encoding="utf-8")
        return path.relative_to(root).as_posix()
    if not name:
        return None
    words = [re.sub(r"[^a-z0-9]+", "", w) for w in in_plain_letters(name).split()]
    words = [w for w in words if w]
    stem = "-".join(words[:1] + words[1:][-1:]) or "me"
    path = folder / f"{stem}.md"
    while path.exists():  # another record's
        path = path.with_name(f"{path.stem}-me.md")
    folder.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\nname: {name}\nto_me: [myself]\nsensitivity: sensitive\n---\n\n# {name}\n",
                    encoding="utf-8")
    return path.relative_to(root).as_posix()


CHOICES = {
    "updates": ("on", "off"),
    "telemetry": ("on", "off"),
    "contributing": ("on", "off"),
    "nudges": ("auto", "off", "light", "usual", "more"),
    "checkup": ("daily", "weekly", "monthly", "off"),
    "privacy": ("local", "checked", "attested"),
    # There only where the person asked to hear more or less of updates: skill-updates has it written then, and
    # setup neither writes it nor asks about it.
    "update_news": ("open", "quiet"),
}
LISTS = {"nudges_without": ("centering", "back", "slow-down", "low-energy", "encouragement", "set-aside"),
         "checkup_on": None, "sources": None}
SAME_AS = {"yes": "on", "true": "on", "enabled": "on", "no": "off", "false": "off", "disabled": "off", "none": "off",
           "never": "off", "stop": "off", "automatic": "auto", "normal": "usual", "less": "light", "lighter": "light",
           "every day": "daily", "every week": "weekly", "every month": "monthly", "slow down": "slow-down",
           "slowdown": "slow-down", "low energy": "low-energy", "set aside": "set-aside",
           "setaside": "set-aside", "centring": "centering", "back to center": "centering",
           "back to centre": "centering"}
SETTINGS = (*NAMES, *CHOICES, *LISTS, "time_zone")
# On an older page or for testing, and no choice of the person's: never written for them.
NOT_ASKED = ("updates", "sources")
# The choices about sending something. A yes to one has to be plain and stand by itself: anything else there is a no.
SENDING = ("telemetry", "contributing")
# The line of a setting as a person may type it: with a capital, as a phone begins one, behind a dash, with a space
# of any kind before the colon, or with a space in its name.
TYPED = re.compile(r"\s*(?:[-*+\u2022\u2013\u2014]\s+)?([A-Za-z]+(?:[ _-][A-Za-z]+)*)\s*:\s*(.*)")


def settings_lines(text: str) -> dict:
    return {m.group(1): m.group(2).strip() for m in re.finditer(r"^([a-z_]+):[ \t]*(.*)$", text, re.MULTILINE)}


# An answer with more behind it, and what would make that no answer: another one, joined to it or straight after it.
WITH_MORE = re.compile(r"[\"'`]*([A-Za-z]+(?:-[A-Za-z]+)*)[\"'`]*(?=[\s,;:.!()\[\]{}\u2026\u2013\u2014]|-\s)(.*)")
ANOTHER = re.compile(r"[\s,;]*((?:or|and|to)\s+|(?:[/&+\u2192]|[-=]+>)\s*)?([\w-]+)")
# What only parts an answer from the words behind it, and is not one of them.
PARTING = re.compile(r"^(?:[\s,;:.!\u2026\u2013\u2014]|-+(?=\s|$)|#+(?=\s|$))+")


def plain(value: str, allowed) -> tuple[str | None, str]:
    """What a hand-written value plainly means, or None when it cannot be told,
    and the words behind the answer: "light (until the exams are over)" is
    light. Two answers in one ("light or usual") are none, nor is "more" with
    a word straight behind it, as in "more gently". A yes stands by itself:
    "on second thoughts, no" is not one."""
    word = value.strip().strip("\"'`.,;!").strip().lower()
    word = SAME_AS.get(word, word)
    if word in allowed:
        return word, ""
    if re.fullmatch(r"[a-z-]{2,}\??", word):  # one word: "week" is weekly, and "lightly" light
        near = [choice for choice in allowed if choice != "on" and (choice.startswith(word) or word.startswith(choice))]
        if len(near) != 1 or word[len(near[0]):] in allowed:  # "autooff" is typed on to what stood there
            return None, ""
        return near[0], ""
    found = WITH_MORE.fullmatch(value.strip())
    first, more = (found.group(1).lower(), found.group(2)) if found else ("", "")
    answer = SAME_AS.get(first, first) if "on" in allowed else first  # "no, thank you" is as plain as "off"
    if answer not in allowed or answer == "on" or answer == "more" and re.match(r"\s+\w", more):
        return None, ""
    after = ANOTHER.match(more.lower())
    joined, other = after.groups() if after else (None, "")
    if joined:  # "off and on", "more or less", "auto -> light"
        another = SAME_AS.get(other, other) in {*allowed, "on"} - {answer}
    else:  # "light, usual", but "off on Sundays"
        another = other in {*allowed} - {answer, "on"}
    if another:
        return None, ""
    return answer, PARTING.sub("", more).rstrip() if answer == first else value


def understood(name: str, value: str) -> tuple[str | None, str]:
    """What the line of a setting that is no name says: its answer, the usual
    way, or None when that cannot be told, and what else stands on the line."""
    if not value:
        return "", ""
    if name in CHOICES:
        return plain(value, CHOICES[name])
    if name == "time_zone":
        zone, (first, _, more) = zone_name(value), value.partition(" ")
        if zone is None and "/" in first and "/" not in more:  # "Europe/London until May"; two of them are none
            return zone_name(first), more.strip()
        return zone, ""
    if not LISTS[name]:
        return ", ".join(part.strip() for part in value.split(",") if part.strip()), ""
    # Commas between the kinds, or "and". One in brackets stands between other words.
    parts = [plain(part, LISTS[name]) for part in re.split(r"(?:[,;&]|\band\b)(?![^()]*\))", value) if part.strip()]
    if not all(meant for meant, _ in parts):
        return None, ""
    return ", ".join(meant for meant, _ in parts), "\n".join(more for _, more in parts if more)


def besides(name: str, value: str) -> str:
    """What stays, on a line of its own, when the line of a setting is written
    anew: the words behind the answer, or all of them where no answer could be
    told. An old name goes as a whole."""
    if name in NAMES or name not in SETTINGS:
        return ""
    meant, more = understood(name, value)
    return re.sub(r"(?m)^([a-z_]+:.*)$", r"(\1)", value if meant is None else more)  # never read as a setting's line


def typed_for(line: str) -> tuple[str, str]:
    """The setting a line is for and what it says, where a person typed it in a
    form of their own: "- Nudges : off" is for nudges."""
    found = None if settings_lines(line) else TYPED.fullmatch(line)
    name = re.sub("[ -]", "_", found.group(1)).lower() if found else ""
    return (name, found.group(2).strip()) if name in SETTINGS else ("", "")


def typed_by_hand(page: Path, was: str, last) -> tuple[dict[str, str], list[str]]:
    """Write an answer the usual way that a person typed in a form of their own,
    where the page has no other line for that setting. It has to be plain that
    it is one, and was, the page last committed, helps to tell. Either it was
    typed over the setting's own line, and nothing else of that page went with
    it. Or none of their own words stand beside it, and it says what the
    setting's line said before, or gives one of the choices and no more.
    Any other stays word for word, since it may be a sentence of theirs:
    "Called: the vet, twice". Where it was typed over the setting's own line,
    that line is put back above it, with what last says for it. Returns the
    lines written anew, as they were typed, by their setting, and those that
    were left in doubt."""
    lines = keeping().read_page(page).split("\n")
    places = [at for at, line in enumerate(lines) if line.strip()]
    before = [line for line in was.split("\n") if line.strip()]
    had, has = settings_lines(was), {*settings_lines("\n".join(lines))}
    gone: dict[int, set[str]] = {}  # for a place, the settings whose own line stood there, and is nowhere now
    over: set[int] = set()  # the places where nothing but such a line stood
    for what, a, b, c, d in difflib.SequenceMatcher(None, before, [lines[at] for at in places], False).get_opcodes():
        if what == "replace":
            gone.update(dict.fromkeys(places[c:d], {*settings_lines("\n".join(before[a:b]))} - has))
            over.update(places[c:d] if all(map(settings_lines, before[a:b])) else ())

    def apart(at: int) -> bool:
        """Whether a line has none of their own words beside it: it stands by itself, or among other settings' lines."""
        first = next((n + 1 for n in range(at, -1, -1) if not lines[n].strip()), 0)
        return all(settings_lines(line) or typed_for(line)[0] for line in itertools.takewhile(str.strip, lines[first:]))

    def plainly(name: str, value: str) -> bool:
        """Whether what a line says is an answer wherever it stands apart. Any words at all may stand behind the name
        of some settings, and a yes to sending something is taken only in its place."""
        if value == had.get(name):
            return True
        if name in (*NAMES, "privacy", "checkup_on"):
            return False
        meant, more = understood(name, value)
        return bool(meant) and not more and not (name in SENDING and meant == "on")

    in_place: dict[str, list[int]] = {}
    elsewhere: dict[str, list[int]] = {}
    for at in places:
        name, value = typed_for(lines[at])
        if at in over and name in gone[at]:
            in_place.setdefault(name, []).append(at)
        elif name and name not in has and apart(at) and plainly(name, value):
            elsewhere.setdefault(name, []).append(at)
    text = page.read_text(encoding="utf-8", errors="surrogateescape")  # what is not in UTF-8 stays so
    held, typed = text.split("\n"), {}
    for name, found in {**elsewhere, **in_place}.items():
        at, value = found[0], typed_for(held[found[0]])[1]
        if name in NOT_ASKED:
            continue
        if len(found) == 1 and (apart(at) if name in NAMES else understood(name, value)[0] is not None):
            typed[name] = at
            held[at] = f"{name}: {value}".rstrip()
        elif name in in_place:
            held[at] = f"{name}: {last(name)}".rstrip() + f"\n{held[at]}"
    if "\n".join(held) != text:
        page.write_text("\n".join(held), encoding="utf-8", errors="surrogateescape")
    in_doubt = []
    for at in places:
        name = typed_for(lines[at])[0]
        if at in typed.values() or settings_lines(lines[at]):
            continue
        # One that was on the page last committed has been read, unless its setting still has no line.
        if gone.get(at, set()) - {*typed} or name and (
                lines[at] not in before or name not in {*has, *typed, *NOT_ASKED}):
            in_doubt.append(lines[at])
    return {name: lines[at] for name, at in typed.items()}, in_doubt


def check_settings(root: Path) -> dict:
    """Read settings.md the way a person may have left it. Mend what is
    plainly meant, put back what cannot be understood, and say which."""
    page = root / "settings.md"
    found = keeping().last_look(root.parent).get("privacy") or None  # what this script last wrote as "privacy"
    # Asked for from the folder the instance's own folder is in, by its name, as last_committed asks. Git reads a
    # bare name from the top of the repository. Before a commit it may also be told which repository it is in,
    # as in a second working folder of one, and it then takes the folder it is run in for that top.
    was = run(["git", "show", f"HEAD:./{root.name}/settings.md"], root.parent)[1]
    before = settings_lines(was)

    def last(name: str) -> str:
        """What a setting goes back to: its answer on the page last committed,
        or the usual where that is none either. No check runs before a commit
        that is made on a website. A yes to sending something is never put
        back: the person has written something else in its place. And a time
        zone stays, since it may be one that only this machine does not know."""
        told = "" if name in SENDING else before.get(name, "")
        as_it_was = name in NAMES or name == "time_zone" and ZONE.fullmatch(told)
        return (told if as_it_was else understood(name, told)[0]) or {**USUAL, "privacy": found}.get(name) or ""

    typed, in_doubt = typed_by_hand(page, was, last)
    now = settings_lines(keeping().read_page(page))
    mended, put_back = [], []
    for name, value in now.items():
        if name in NOT_ASKED:
            continue
        if name not in SETTINGS:
            close = [key for key in SETTINGS
                     if key.startswith(name) or name.startswith(key) or key.replace("_", "") == name]
            put_back.append({"name": name, "wrote": value, "why": "not a setting", "did_you_mean": close})
            continue
        if name in NAMES:
            meant = one_line(re.sub(r"^([\"'`])(.*)\1$", r"\2", value)) or USUAL.get(name, "")  # 't Hart keeps its mark
        else:
            meant = understood(name, value)[0]
        entry, more = {"name": name, "wrote": typed.get(name, value)}, besides(name, value)
        kept = {"kept": more} if more and value != last(name) else {}
        if name == "privacy" and value not in (before.get(name, value), last(name), found):
            put_back.append({**entry, "why": "not a choice: run the moved action to look again", **kept})
            write_setting(root, name, last(name))
        elif meant is None or (value == "" and name in ("telemetry", "nudges")):
            why = {"why": "not a time zone: give its name, such as Europe/London"} if name == "time_zone" \
                else {"choices": list(CHOICES.get(name) or LISTS[name])}
            put_back.append({**entry, **why, "now": last(name), **kept})
            if value != last(name):
                write_setting(root, name, last(name))
        elif meant != value or name in typed:
            mended.append({**entry, "now": meant, **kept})
            write_setting(root, name, meant)
    changed = {name: value for name, value in settings_lines(keeping().read_page(page)).items()
               if before and value != before.get(name, "")}
    return {"changed": changed, "mended": mended, "put_back": put_back, **({"in_doubt": in_doubt} if in_doubt else {}),
            **({} if keeping().is_text(page.read_bytes()) else {"unreadable": True})}


def todays_words(root: Path, found: bytes) -> dict:
    """Bring Centered's own sentences on settings.md up to the ones setup
    writes today: a page keeps those it was written with until this is asked
    for. The page is then today's, with every line there is for a setting at
    that setting's place, just as it stands. A line today's page has no place
    for goes at the foot, where write_setting puts one. found is the page
    before the check mended anything on it: where the history does not hold
    just that, nothing is written over, since a person may have typed there.
    Returns whether the page changed, and each line that is gone from it."""
    page, as_it_is = root / "settings.md", {"reworded": False, "taken_off": []}
    if not keeping().is_text(found):
        return {**as_it_is, "left": "the page cannot be read as UTF-8"}
    held = keeping().read_page(page).split("\n")
    answers: dict[str, list[str]] = {}
    for line in held:
        if re.match(r"[a-z_]+:", line):  # as settings_lines finds one
            answers.setdefault(line.partition(":")[0], []).append(line)
    fresh: list[str] = []
    for line in SETTINGS_PAGE.format(updates_part=UPDATES_PART, telemetry=USUAL["telemetry"], privacy="",
                                     names=names_part({}), time_zone="").split("\n"):
        fresh += answers.pop(line.partition(":")[0], [line.rstrip()])
    if answers:
        fresh += ["## Other", "", *(line for lines in answers.values() for line in lines), ""]
    if fresh == held:
        return as_it_is
    kept = last_committed(root, "settings.md")
    if kept is None:
        return {**as_it_is, "left": "the page was never committed"}
    if kept.replace(b"\r\n", b"\n") != found.replace(b"\r\n", b"\n"):
        return {**as_it_is, "left": "the page has a change that is not committed"}
    page.write_bytes(("\r\n" if b"\r\n" in found else "\n").join(fresh).encode("utf-8"))
    return {"reworded": True, "taken_off": [line for line in held if line.strip() and line not in fresh]}


# The setup interview: what is said to the person, in order, and what each
# reply settles. One page holds it, for this script and for an assistant that
# cannot run it.
SET_UP = "instance: set up"
KEPT_RECORDS = "instance: keep the records that were already here"
HAND_OVER_NEXT = ("Tell the person nothing about setup being ready yet: when step 4 is done, hand-over words "
                  "that, as step 5 says.")
THEN = {
    "committed": "Setup is committed: make no commit for it, and send nothing for it. Go on to step 4 of the "
                 "skill. Where the instance has a remote, sent is what sending it printed. With \"pushed\": true "
                 "there is nothing to do and nothing to say. Otherwise read it as plain-text-records says under "
                 "\"Keeping in step\". " + HAND_OVER_NEXT,
    "not_sent": "Setup is committed, and could not be sent on: send_problem is what was said. Make no commit for "
                "it. Go on to step 4 of the skill, and run the plain-text-records script with push yourself after "
                "it, as step 3 says. " + HAND_OVER_NEXT,
    "another_there": "Setup is committed here, and it will never be sent: what is kept there did not begin from "
                     "this instance. Make no commit for it. Go on to step 4 of the skill, and tell the person once, as "
                     "plain-text-records says for another_there. " + HAND_OVER_NEXT,
    "not_committed": "The files are written, and git could not make the commit: commit_problem is what it said. "
                     "Do as step 3 of the skill says for a commit that could not be made. " + HAND_OVER_NEXT,
    "left": "Nothing was committed or sent: --no-commit leaves both to whoever ran this.",
}
# Where an assistant works once the instance is written: said first, whatever came of the commit.
WORK_THERE = "The instance is the folder under copy: from here on, run every script and every git command in it. "
THEN = {key: WORK_THERE + text for key, text in THEN.items()}


def git(root: Path, *words: str) -> tuple[int, str, str]:
    """Run git in the instance: its exit code, what it printed, and what it said
    besides. Where the instance's own folder is not there yet, git is run in the
    folder it will be in: only what does not name a file is asked then."""
    try:
        done = subprocess.run(["git", *words], cwd=root if root.is_dir() else root.parent,
                              capture_output=True, text=True, timeout=120,
                              stdin=subprocess.DEVNULL, env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
    except (OSError, subprocess.TimeoutExpired) as error:
        return 1, "", str(error)
    return done.returncode, done.stdout.strip(), done.stderr.strip()


def make_repository(top: Path) -> str:
    """Make a repository of a folder that is in none, on a branch called main:
    what git said where it could not, or "". A git older than 2.28 cannot be
    told a branch as it makes one, so the branch is named straight after."""
    code, _, err = git(top, "init", "--quiet")
    if code == 0:
        code, _, err = git(top, "symbolic-ref", "HEAD", "refs/heads/main")
    if code == 0 or git(top, "rev-parse", "--git-dir")[0] == 0:  # another conversation may have made it just now
        return ""
    return err or "git could not make a repository here"


def branch_here(root: Path) -> str:
    """The branch this place is on, which is left as it is: some places start
    every conversation on a branch of their own and may send from no other,
    and plain-text-records sends what is here to the instance's main branch
    whatever this one is called. Empty where the place is on no branch at
    all."""
    # By its whole name: git's short one is "heads/NAME" beside a tag called NAME.
    head = git(root, "symbolic-ref", "--quiet", "HEAD")[1]
    return head[len("refs/heads/"):] if head.startswith("refs/heads/") else ""


def give_identity(root: Path, name: str) -> list[str]:
    """Git puts a name on every commit. Where it was told none, it is given
    this one, and one that was given so before follows it, as
    plain-text-records does both. Returns what was set."""
    try:
        return keeping().give_identity(root, name)
    except OSError:  # there is no git here
        return []


def sign_as_now(root: Path) -> None:
    """Their name changed on the settings page: the one Centered gave git here
    goes along. A repository that holds the instance's folder deeper down, put
    there by hand, has settings of its own, and they stay as they are."""
    if (root.parent / ".git").exists():
        give_identity(root, keeping().name_for_git(root))


def looked_at(root: Path) -> None:
    """Note, where git keeps its own settings here, which settings page was
    looked at: a pull asks for one saved on a website to be looked at once."""
    if (root.parent / ".git").exists():
        git(root, "config", "--local", keeping().LOOKED, git(root, "hash-object", "settings.md")[1])


def names_line(names: dict) -> str:
    """The line every commit in the instance ends with."""
    person = one_line(names.get("full_name")) or one_line(names.get("called"))
    agent = one_line(names.get("assistant_name")) or AGENT_NAME
    return f"{person}, assisted by {agent}" if person else f"Assisted by {agent}"


# What an instance's own .gitignore says. It comes before a rule in any file further up, and before the computer's own.
# A name that begins with a dot is an app's, and stays as those rules have it.
def saved_in(folder: str) -> str:
    return (f"!/{folder}/\n!/{folder}/**/[!.]*/\n"
            f"!/{folder}/**/[!.]*.md\n!/{folder}/**/[!.]*.json\n!/{folder}/**/[!.]*.jsonl\n")


# The folders only Centered writes in. skills/ is not one: a skill of the person's own may rightly leave a file out.
KEPT = ("records", "catalogs", "outbox", "reports", "set-aside")
SAVE_RECORDS = ("# Git saves every record, and what Centered keeps beside them, whatever a rule anywhere else leaves out.\n"
                + "".join(map(saved_in, KEPT)))
# What it said before it spoke of more than the records.
SAVED_BEFORE = "# Git saves every record, whatever a rule anywhere else leaves out.\n" + saved_in("records")
LET_THROUGH = ("# Centered keeps what is yours in the folder .centered. These two lines let git save it.\n"
               "!/.centered/\n!/.centered/**\n")


def let_through(root: Path) -> list[str]:
    """Git may be told to leave files out, by a rule of the person's own, such
    as one for every folder called build, or by one for the whole computer.
    A record it leaves out is never committed or sent, and git does not say
    so. So the instance's own .gitignore says that every record is saved,
    and so is what waits in the outbox, a report, and the like.
    Where a rule leaves out the instance's folder itself, or what makes it an
    instance, git never reads that file: then the end of the .gitignore at
    the top of the repository says that the folder is kept, since what that
    file says last comes before every other rule. Nothing else in either is
    changed. Returns the files written, each by its path from the top of the
    instance."""
    def add(page: Path, lines: str, again: bool) -> bool:
        try:
            if page.is_symlink() or (page.exists() and not page.is_file()):
                return False
            held = page.read_bytes() if page.exists() else b""
            if lines.encode() in held and not again:
                return False
            if SAVED_BEFORE.encode() in held and lines == SAVE_RECORDS:  # the new lines take their place
                page.write_bytes(held.replace(SAVED_BEFORE.encode(), lines.encode(), 1))
                return True
            page.write_bytes(held + (b"\n" if held and not held.endswith(b"\n") else b"") + lines.encode())
        except OSError:
            return False
        return True

    wrote = [".gitignore"] if add(root / ".gitignore", SAVE_RECORDS, again=False) else []
    if any(git(root, "check-ignore", "-q", "--no-index", "--", name)[0] == 0
           for name in (".gitignore", "manifest.json", "settings.md", *(f"{folder}/a-new-page.md" for folder in KEPT))) \
            and add(root.parent / ".gitignore", LET_THROUGH, again=True):
        wrote.append("../.gitignore")
    return wrote


def records_left_out(root: Path) -> list[dict]:
    """What is in the records and git still did not take, as the checkup finds it."""
    try:
        return borrowed("system-checkup", "checkup").left_out(root)
    except Exception:  # noqa: BLE001 - setup is done and committed by now, and the checkup says it at its next run
        return []


def commit_setup(root: Path, message: str, kept: str, paths: list[str]) -> dict:
    """Commit what setup wrote, and then, by themselves, any records of the
    person's own that were already here. Returns the first line of each commit made, and what git said if
    one could not be made. A folder of theirs that is a git repository of its
    own is left as it is: git would take in a link to it, and nothing that
    is in it."""
    made: list[str] = []
    said: list[str] = []
    taken: list[str] = []

    left: list[str] = []

    def add(*what: str, but: list[str] | None = None) -> None:
        code, _, err = git(root, "add", "-A", "--", *what, *(but or []))
        if code != 0:
            said.append(err or "git could not take in a file")
            left.extend(what)
        else:
            taken.extend(what)

    def commit(text: str) -> str | None:
        """Commit what was just taken in, by its paths, so that nothing else
        that was already staged goes with it: the repository holds the
        person's own files too, and those may be their unfinished work."""
        what, taken[:] = list(taken), []
        if not what or git(root, "--literal-pathspecs", "diff", "--cached", "--quiet", "--", *what)[0] == 0:
            return said[0] if said else "git found nothing of it to commit"
        # Each name as it is: one that begins with a colon, or holds a star, is a name here and no more.
        code, _, err = git(root, "--literal-pathspecs", "commit", "-q", "--no-verify", "-m", text, "--", *what)
        if code != 0:
            return err or "git could not make the commit"
        made.append(text.partition("\n")[0])
        return None

    for shown in paths:
        if (root / shown).exists() or git(root, "ls-files", "--error-unmatch", "--", shown)[0] == 0:
            add(shown)
    problem = commit(message)
    apart = [f":(exclude,literal){fault['path']}" for fault in records_left_out(root)
             if fault["check"] == "own-repository"]
    if problem is None and git(root, "status", "--porcelain", "--untracked-files=all", "--", "records", *apart)[1]:
        add("records", but=apart)
        problem = commit(kept)
    # What git would not take is said, and not passed over: a rule of the
    # person's own may leave a path out that setup wrote.
    return {"commits": made, **({"commit_problem": problem} if problem else {}),
            **({"left_out": left, "left_out_why": said[0]} if left and not problem else {})}


def send_on(root: Path) -> tuple[dict | None, str]:
    """Send what was committed to where the instance is kept, with the script
    plain-text-records sends every commit with: what it printed. Where it
    could not be run, or did not finish, None and what it said."""
    script = SKILLS / "plain-text-records" / "scripts" / "sync_instance.py"
    try:
        done = subprocess.run([sys.executable, str(script), "push", "--copy", str(root)], capture_output=True,
                              text=True, encoding="utf-8", errors="replace", timeout=300, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired) as error:
        return None, one_line(str(error)) or "the script could not be run"
    try:
        sent = json.loads(done.stdout)
    except ValueError:
        sent = None
    if done.returncode != 0 or not isinstance(sent, dict):
        said = [line.strip() for line in done.stderr.splitlines() if line.strip()]
        return None, said[-1] if said else f"the script ended with {done.returncode} and said nothing"
    return sent, ""


INTERVIEW = Path(__file__).resolve().parents[1] / "assets" / "interview.json"
# Where each question's own answer is held among this script's options.
ANSWERS = {"called": "called", "full_name": "full_name", "system_name": "system_name",
           "assistant_name": "agent_name", "telemetry": "telemetry"}
SET_UP_BEFORE = "This instance was set up before, and has lost manifest.json or its settings page: restore puts it back."
SET_UP_THERE = ("The person's instance is set up already, from another place, and is kept where this folder is kept. "
                "Run this script with join, which brings it here, and ask nothing again.")
NOT_FROM_HERE = ("The person's instance is set up already, and is kept where this folder is kept, but this folder "
                 "holds work of its own that the instance did not begin from, so the instance cannot be brought here. "
                 "Open the instance in a folder of its own, such as a new clone of where it is kept.")
NOT_AMONG_THESE = ("This folder holds other things of the person's, and is kept nowhere else, so the instance goes in a "
                   "folder of its own: run ask, which says where.")
NO_GIT = "git is missing on this machine, and Centered keeps every change with it."
NOT_SAFE = "This place is not safe for private records."
GIT_REFUSES = ("Git will not answer for this folder: it belongs to another account on this machine, or its .git "
               "is damaged. So where it is kept could not be looked at, and nobody's word can stand in for that. "
               "Once git works here, look again.")


def read_interview() -> dict | None:
    """The setup interview as its page has it, or None when it cannot be read."""
    try:
        page = json.loads(INTERVIEW.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return page if isinstance(page, dict) and isinstance(page.get("questions"), list) else None


def as_written(name: str) -> str:
    """A repository's name the way a person would write it: my-harbor is My Harbor."""
    return " ".join(word[:1].upper() + word[1:] for word in re.split(r"[-_\s]+", name) if word)


def as_a_repository(system: str, here: str | None) -> str:
    """What the person called the system, as the name of a new repository: My
    Harbor is my-harbor, and Café is cafe. A name with nothing in it that
    GitHub takes is Centered's own. The repository here has its name already,
    and GitHub refuses a second one of that name: my- goes in front of it,
    or comes off where it is there."""
    name = re.sub(r"[^a-z0-9]+", "-", in_plain_letters(system)).strip("-")[:100].rstrip("-") or SYSTEM_NAME.lower()
    if name != (here or "").lower():
        return name
    return name[3:] if name.startswith("my-") else f"my-{name}"[:100].rstrip("-")


def new_folder(name: str) -> Path:
    """A folder of its own for the instance, in the home folder. One of that
    name that holds something is passed by, but for one that holds a set-up
    instance: that is most likely theirs, and "ask" says so there."""
    def free(folder: Path) -> bool:
        if not folder.exists() and not folder.is_symlink():
            return True
        try:
            held = {path.name for path in folder.iterdir()}
        except OSError:
            return False
        return held <= {HIDDEN} or all(signs(folder / HIDDEN))

    home = Path.home()
    return next(home / each for each in itertools.chain([name], (f"{name}-{n}" for n in itertools.count(2)))
                if free(home / each))


def is_centered(found: dict) -> bool:
    """Whether this place is Centered itself: its repository, a fork of it or a
    copy of it. No instance is ever kept there, whoever vouches for it."""
    return bool(found.get("holds_centered")) or found["kind"] in ("reference", "fork")


def named_for_this(found: dict) -> bool:
    """Whether the person may have named this repository for their instance, so
    that its name is offered as what to call the system. One that holds
    other things was named for those, and Centered itself by its makers."""
    return found["renamed"] and not found.get("others") and not is_centered(found)


def answer(args: argparse.Namespace, name: str) -> str | None:
    """What the options hold as a question's own answer, if anything."""
    given = getattr(args, ANSWERS[name], None)
    return one_line(given) if name in NAMES else given


def rest_settles(question: dict, named: bool) -> bool:
    """Whether "the usual for the rest" settles this question. It does where
    the question has a usual, but for one that is always asked in an instance the
    person named themselves."""
    return "usual" in question and not (named and question.get("asked_when_named"))


def settle(args: argparse.Namespace, page: dict, named: bool = False) -> tuple[dict, list[str], list[str]]:
    """How each question stands, by the options given: what each settled one
    came to, which are still open, and what was given that cannot be gone
    by. A question is settled by its own answer, by the usual where it has
    one and the person took it, or by being left out where it may be and
    they said so. Nothing else settles one. In an instance the person named,
    named is true, and the usual for the rest leaves open what to call
    the system. That usual never stands against an answer of theirs, before
    it or after it: the options so far name each question it settled."""
    usual, skipped = set(args.usual or []), set(args.skipped or [])
    if "rest" in usual:
        usual -= {question["name"] for question in page["questions"] if answer(args, question["name"]) is not None}
    names = [question["name"] for question in page["questions"]]
    problems = [f"--usual names {name}, which is not a question" for name in sorted(usual - {*names, "rest"})]
    problems += [f"--skipped names {name}, which is not a question" for name in sorted(skipped - set(names))]
    settled: dict = {}
    still_open: list[str] = []
    for question in page["questions"]:
        name = question["name"]
        given = answer(args, name)
        if (given is not None) + (name in usual) + (name in skipped) > 1:
            problems.append(f"{name} was answered more than one way")
        elif given is not None:
            settled[name] = given
        elif name in usual and "usual" not in question:
            problems.append(f"{name} has no usual: it takes an answer, or --skipped {name}")
        elif name in skipped and not question.get("may_skip"):
            problems.append(f"{name} is not left out: it takes an answer, or --usual {name}")
        elif name in usual or ("rest" in usual and rest_settles(question, named)):
            settled[name] = question["usual"]
        elif name in skipped:
            settled[name] = ""
        else:
            still_open.append(name)
    return settled, still_open, problems


# What is said of one repository alone: that it is private, and that Centered goes there.
OF_THIS_ONE = ("attested", "here")


def options_so_far(args: argparse.Namespace, page: dict, still_open: list[str], leaving: bool = False) -> str:
    """The options that hold everything settled so far, in the order of the
    questions, for the next run of "ask" and then for "start". Each question
    that the usual for the rest settled is named, so that it stays settled in
    another folder, whatever the repository there is called. With leaving,
    they may go on in another repository: what they said of this one alone
    is left out."""
    words = [f"--{name}" for name in ("accepted", *(() if leaving else OF_THIS_ONE)) if getattr(args, name)]
    usual, skipped = args.usual or [], args.skipped or []
    asked = page["questions"]
    for question in asked:
        given = answer(args, question["name"])
        if given is not None:
            words += [question["option"], given]
    named = [question["name"] for question in asked if answer(args, question["name"]) is None and (
        question["name"] in usual or "rest" in usual and "usual" in question and question["name"] not in still_open)]
    named += ["rest"] if "rest" in usual else []
    left_out = [question["name"] for question in asked if question["name"] in skipped]
    words += [*(["--usual", *named] if named else []), *(["--skipped", *left_out] if left_out else [])]
    zone = zone_name(args.time_zone)
    return shlex.join([*words, *(["--time-zone", zone] if zone else [])])


def privacy_of(found: dict, attested: bool) -> str | None:
    """How it is known that this place is private, or None when it is not known."""
    privacy = {"local-only": "local", "private": "checked"}.get(found["kind"])
    if privacy is None and found["kind"] == "unknown" and attested:
        privacy = "attested"
    return privacy


def cannot_begin(found: dict) -> tuple[int, str] | None:
    """Why nothing is asked here, with the exit code "start" gives for it, or
    None: they use Centered here already, or something stands in the way. A
    place that is only not one for their records is no such reason: that
    is settled last."""
    if found.get("set_up_before"):
        return 1, SET_UP_BEFORE
    if found["set_up"]:
        return 1, "This instance is already set up."
    if found.get("other_manifest"):
        return 5, OTHER_MANIFEST
    if found.get("git_refuses"):
        return 4, GIT_REFUSES
    if found.get("set_up_there"):
        return 1, SET_UP_THERE
    return None


# What is asked about, of a repository the person began in. Anywhere else that is not the place, nothing is asked: the
# instance goes in a new folder.
ASKED_ABOUT = ("unseen", "shared", "beside")


def why_not_here(found: dict, args: argparse.Namespace) -> str | None:
    """Why this is not yet the place for what the person tells, by the name
    the interview page has for it, or None where it is: a folder with nothing
    else of theirs that is in no repository or in one kept nowhere else, or a
    private repository of their own that holds nothing else, or that they
    chose all the same. One that an organization owns is not taken for their
    own unasked."""
    if is_centered(found):
        return "centered"
    if found["kind"] == "local-only":
        return "nowhere" if found.get("others") else None
    if found["kind"] == "public":
        return "public"
    if privacy_of(found, args.attested) is None:
        return "unseen"
    if args.here:
        return None
    return "shared" if found.get("organization") else "beside" if found.get("others") else None


def filled(text: str, fills: dict[str, str]) -> str:
    """Words from the interview page with every name in braces filled in."""
    return re.sub(r"\{[a-z]+\}", lambda place: fills.get(place.group(0), place.group(0)), text)


def link_for(name: str) -> str:
    """GitHub's own page for making a repository, with its name and "Private" filled in."""
    return f"https://github.com/new?name={name}&visibility=private"


def folder_step(page: dict, state: str, system: str, tried: bool) -> dict:
    """What to do where this is not a folder for their records and there is
    nothing to ask: make a new one. No words for the person. With tried,
    they were looking round in this one."""
    part = page["place"]["folder"]
    folder = new_folder(as_a_repository(system, None))
    inside = run(["git", "rev-parse", "--git-dir"], folder.parent)[0] == 0
    do = [part["do"], *([part["in_a_repository"]] if inside else []), *([part["after_a_try"]] if tried else [])]
    return {"place": state, "folder": str(folder), "do": filled(" ".join(do), {"{folder}": str(folder)})}


def place_step(page: dict, found: dict, state: str, system: str, args: argparse.Namespace) -> dict:
    """What to ask about the repository the person began in, in the page's
    words with every name filled in, and what each reply settles. What they
    said of the repository here goes with a reply that stays here, and with
    no other: another one is looked at afresh."""
    part = page["place"]
    own, name = part[state], as_a_repository(system, found["name"])
    folder = str(new_folder(name))
    fills = {"{name}": found["name"] or Path(found["copy"]).parent.name, "{new}": name, "{folder}": folder}
    replies = [*own["replies"], *part["any_reply"]]
    if args.unclear:
        # The second wording is the last: every reply to it ends the asking.
        said = {"say": own["again"]}
        replies = [*(reply for reply in replies if reply.get("add") != "--unclear"), part["after_again"]]
    else:
        said = {key: own[key] for key in ("before", "say") if key in own}
    stays = "".join(f"--{name} " for name in OF_THIS_ONE if getattr(args, name))
    return {
        "place": state,
        **{key: filled(text, fills) for key, text in said.items()},
        "new": {"name": name, "folder": folder},
        "replies": [{key: filled(f"{stays}{text}" if key == "add" else text, fills) for key, text in reply.items()}
                    for reply in replies],
        "if_asked": filled(part["if_asked"], fills),
    }


def show(step: dict) -> None:
    """Print one step with every name as it is written, whatever encoding
    this machine would choose by itself."""
    text = json.dumps(step, indent=2, ensure_ascii=False) + "\n"
    try:
        sys.stdout.buffer.write(text.encode("utf-8"))
        sys.stdout.flush()
    except (AttributeError, OSError):
        print(json.dumps(step, indent=2))


# The facts hand-over goes by, each with what it may be. The page's lines are
# said under these, and under nothing else.
FACTS = {
    "has_name": (True, False), "about_updates": (True, False), "telemetry": ("on", "off"), "tried": (True, False),
    "own_records": (True, False), "kept": (True, False), "sam_here": (True, False),
    "checkup": ("daily", "weekly", "monthly", "none"), "commands": (True, False), "saved": (True, False),
    "where": ("github", "waiting", "here", "stays", "elsewhere"), "away_said": (True, False), "own_computer": (True, False),
    "beside": (True, False), "told_while_trying": (True, False),
}
# What the other actions take, as argparse names each. hand-over refuses these, and never passes one over.
OTHER_ACTIONS = ("updates", "telemetry", "attested", "accepted", "agreed_on", "system_name", "full_name", "called",
                 "agent_name", "usual", "skipped", "unclear", "here", "time_zone", "no_commit", "at_commit",
                 "todays_words", "again", "asked", "going", "yes", "link", "later", "done", "own_computer")
# And what only hand-over takes, which home refuses in the same way.
HAND_OVERS_OWN = ("kept", "away_said", "folder_in", "about_updates", "told_while_trying")
# Words of the person's own side, which a thing named for the hand-over must not hold.
# Words from the person's side, as English writes them in a sentence. Capitals are gone by: US is a country
# and ME an illness, and a name may hold "Our" or "My". At the very start of the words a capital is only how a
# sentence begins.
FIRST_PERSON = re.compile(r"(?<![\w'\u2019])(?:my|myself|me|we|us|our|ours|ourselves)(?!\w)"
                          r"|\A(?:My|Myself|Me|We|Us|Our|Ours|Ourselves)(?!\w)")
ALSO_I = re.compile(r"(?<![\w'\u2019])I(['\u2019](?:m|ve|d|ll))?(?!\w)")


def from_their_side(words: str) -> bool:
    """Whether a few words speak as the person does: "my mum's birthday",
    "what I need". An I that follows a word with a capital, or a number, is
    a numeral ("Type I", "World War I"), and is not that."""
    if FIRST_PERSON.search(words):
        return True
    for found in ALSO_I.finditer(words):
        before = words[:found.start()].split()
        if found.group(1) or not before or not (before[-1][0].isupper() or before[-1][0].isdigit()):
            return True
    return False


def few_words(value: str | None, what: str, from_your_side: bool = False) -> tuple[str | None, str | None]:
    """A few words given for the hand-over, as they will stand inside one of
    its sentences, or why they cannot: one line of 60 letters at most, with
    no quotation mark, no exclamation mark, and nothing at its end."""
    words = one_line(value)
    if not words:
        return None, f"{what} is empty"
    if len(words) > 60 or re.search(r'["\u201c\u201d!]', words) or words[-1] in ".,;:?":
        return None, (f"{what} has to be a few plain words: one line of 60 letters at most, with no quotation "
                      "mark, no exclamation mark and nothing at its end")
    if from_your_side and from_their_side(words):
        return None, f"{what} has to be worded from your side: their \"my\" is \"your\""
    return words, None


def listed(things: list[str]) -> str:
    """Several things as one phrase: A; A and B; A, B and C."""
    return things[0] if len(things) == 1 else f"{', '.join(things[:-1])} and {things[-1]}"


def changed_since_setup(root: Path) -> bool:
    """Whether anything under records/ has changed since setup's own commits:
    committed since, or waiting to be. True where setup made no commit, since
    nothing can then be told."""
    last = git(root, "config", "--local", "--get", "centered.setup.commit")[1]
    if not last or git(root, "cat-file", "-e", f"{last}^{{commit}}")[0] != 0:
        # An instance whose setup commit was made by hand: found by what it says, with git's own way of reading it.
        # Before this skill's version 0.39.0 such a commit began "copy:".
        code, last, _ = git(root, "-c", "grep.patternType=basic", "-c", "log.showSignature=false", "log", "-1",
                            "--format=%H", *(f"--grep=^{area}: {words}$" for area in ("instance", "copy") for words in
                                             ("set up", "keep the records that were already here")))
        if code != 0 or not last:
            return True
    return git(root, "diff", "--quiet", last, "--", "records")[0] != 0 \
        or bool(git(root, "status", "--porcelain", "--untracked-files=all", "--", "records")[1])


def holds(when: dict, facts: dict) -> bool:
    """Whether everything a line is said under holds: each fact is what the
    line names, or one of the things it lists."""
    return all(facts.get(name) in (value if isinstance(value, list) else [value]) for name, value in when.items())


def say_hand_over(part: dict, facts: dict, fills: dict) -> tuple[str, list[str]]:
    """The words of the hand-over for these facts, as the page has them: each
    line whose when holds, in the page's order, with its places filled;
    lines of one paragraph joined with a space, and paragraphs with an empty
    line. Also the names of the lines said."""
    paragraphs: dict[int, list[str]] = {}
    said = []
    for line in part["lines"]:
        if not holds(line["when"], facts):
            continue
        text = re.sub(r"\{[a-z_]+\}", lambda place: fills.get(place.group(0), place.group(0)), line["say"])
        # A name of theirs that ends a sentence may bring its own full stop, or a mark in its place.
        text = re.sub(r"([.!?])\.$", r"\1", text)
        paragraphs.setdefault(int(line["paragraph"]), []).append(text)
        said.append(line["name"])
    return "\n\n".join(" ".join(paragraphs[number]) for number in sorted(paragraphs)), said


def hand_over(root: Path, args: argparse.Namespace) -> int:
    """Print what to tell the person when setup is done, word for word, from
    the page. Writes nothing."""
    def refuse(why: str, code: int = 2) -> int:
        print(f"{why} Nothing was printed to say.", file=sys.stderr)
        return code

    page = read_interview()
    part = page.get("hand_over") if page else None
    if not isinstance(part, dict):
        return refuse(f"assets/{INTERVIEW.name} could not be read beside this script, or has no hand_over.", 3)
    if args.setting:
        return refuse(f"hand-over takes no words by themselves, and was given {' '.join(args.setting)!r}: each "
                      "thing kept has a --kept of its own.")
    not_its_own = [f"--{name.replace('_', '-')}" for name in OTHER_ACTIONS if getattr(args, name) not in (None, False)]
    if not_its_own:
        return refuse(f"hand-over was given {listed(not_its_own)}, which another action takes and this one does "
                      "not: run it again without.")
    if not all(signs(root)):
        return refuse("This instance is not set up yet.")
    settings = read_settings(root)
    fills, problems = {}, []
    for option, given, place in (("--folder-in", args.folder_in, "{folder_in}"),):
        if given is not None:
            words, problem = few_words(given, option, from_your_side=True)
            problems += [problem] if problem else []
            fills[place] = words or ""
    kept = []
    for given in args.kept or []:
        words, problem = few_words(given, "--kept", from_your_side=True)
        problems += [problem] if problem else []
        kept += [words] if words else []
    if problems:
        return refuse("; ".join(dict.fromkeys(problems)) + ".")
    if kept and not changed_since_setup(root):
        return refuse("Nothing under records/ has changed since setup, so nothing is kept yet. Keep it first, as "
                      "everyday-capture says, and then run hand-over again.")
    tried = git(root, "config", "--local", "--get", "centered.setup.tried")[1] == "true"
    own = git(root, "config", "--local", "--get", "centered.setup.ownrecords")[1]
    beside = git(root, "config", "--local", "--get", "centered.setup.beside")[1] == "true"
    found = look(root, here_only=True)
    names = {key: one_line(settings.get(key)) or "" for key in NAMES}
    checkup = settings.get("checkup")
    # Saved is both files in the last commit, as they are: a settings page that a rule of the person's own
    # keeps out of git is in no commit, and git reports nothing waiting for it.
    committed = all(git(root, "rev-parse", "--verify", "--quiet", f"HEAD:./{name}")[0] == 0
                    for name in ("manifest.json", "settings.md")) \
        and not git(root, "status", "--porcelain", "--", "manifest.json", "settings.md")[1]
    gone = committed and all_sent(root)
    facts = {
        "has_name": bool(names.get("called")),
        "about_updates": bool(args.about_updates),
        "telemetry": "on" if settings.get("telemetry") == "on" else "off",
        "tried": tried,
        "own_records": own.isdigit() and int(own) > 0,
        "kept": bool(kept),
        "sam_here": any(re.search(r"(?i)\bsam\b", name) for name in names.values()),
        "checkup": checkup if checkup in ("daily", "weekly", "monthly") else "none",
        "commands": True,
        "saved": committed,
        "where": ("github" if gone else "waiting") if found["github"] else "elsewhere" if found["remote"]
        else "stays" if args.away_said else "here",
        "away_said": bool(args.away_said),
        "own_computer": bool(args.folder_in),
        "beside": beside,
        "told_while_trying": bool(args.told_while_trying),
    }
    fills.update({"{called}": names.get("called", ""), "{system_name}": names.get("system_name") or SYSTEM_NAME,
                  "{assistant_name}": names.get("assistant_name") or AGENT_NAME,
                  "{kept}": listed(kept) if kept else "", "{folder}": root.parent.name,
                  "{repository}": found["name"] or ""})
    say, said = say_hand_over(part, facts, fills)
    then = part["then_with_a_question" if say.endswith("?") else "then"]
    if facts["where"] == "here":
        then = f"{then} {with_the_computer(part['then_until_home'], facts['own_computer'])}"
    show({"say": say, "lines": said, "went_by": facts, "then": then})
    return 0


# What each part of the step on GitHub is asked for with, as argparse names it. With none of them it is the offer.
PARTS_OF_HOME = ("going", "yes", "link", "later", "done")


def with_the_computer(text: str, own_computer: bool) -> str:
    """What the assistant is told to run next of the step on GitHub, with the
    option that says that the folder is on the person's own computer."""
    return re.sub(r"\brun home\b(?: --[a-z]+)?", r"\g<0> --own-computer", text, flags=re.IGNORECASE) if own_computer else text


def home(root: Path, args: argparse.Namespace) -> int:
    """Print one part of the step on GitHub, from the page: what to say to the
    person now, what each reply asks for, and what the assistant does.
    Writes nothing."""
    page = read_interview()
    part = page.get("home") if page else None
    if not isinstance(part, dict):
        print(f"assets/{INTERVIEW.name} could not be read beside this script, or has no home.", file=sys.stderr)
        return 3
    which = [name for name in PARTS_OF_HOME if getattr(args, name)]
    others_own = [f"--{name.replace('_', '-')}" for name in (*OTHER_ACTIONS, *HAND_OVERS_OWN)
                  if name not in (*PARTS_OF_HOME, "own_computer") and getattr(args, name) not in (None, False)]
    if len(which) > 1 or others_own or args.setting:
        print(f"home words one part of the step at a time, and was given "
              f"{listed([*(f'--{name}' for name in which), *others_own, *args.setting])}. Nothing was printed to say.",
              file=sys.stderr)
        return 2
    if not all(signs(root)):
        print("This instance is not set up yet. Nothing was printed to say.", file=sys.stderr)
        return 2
    asked = which[0] if which else "offer"
    found = look(root, here_only=asked != "done")
    system = read_settings(root).get("system_name") or SYSTEM_NAME
    name = as_a_repository(system, None)
    if root.parent.name == as_a_repository(system, name):
        name = root.parent.name  # the folder is called that where a repository of theirs has the other name already
    link = link_for(name)
    fills = {"{new}": name, "{link}": link, "{repository}": found["name"] or "", "{folder}": root.parent.name}

    def worded(text: str) -> str:
        return with_the_computer(filled(text, fills), args.own_computer)

    if asked == "done":
        missing = still_missing(root, found)
        if missing:
            show({"step": "home", "part": "done", "missing": missing, "do": part["missing"][missing],
                  "kind": found["kind"], "why": found["why"]})
            return 4
    elif found["github"] and is_there(root) or not found["github"] and found["remote"] and asked not in ("yes", "link"):
        asked = "on_github" if found["github"] else "elsewhere"
        show({"step": "home", "part": asked, "do": part[asked]})
        return 0
    elif found["github"] and asked in ("offer", "going"):  # they said yes, and it did not get there yet
        show({"step": "home", "part": "on_its_way", "do": worded(part["on_its_way"])})
        return 0
    elif asked == "yes" and cannot_send_yet():
        asked = "cannot_send"
    words = dict(part[asked])
    theirs = words.pop("say_on_their_computer", None)
    if theirs and args.own_computer:
        words["say"] = theirs
    replies = [{key: worded(text) for key, text in reply.items()} for reply in words.pop("replies")]
    show({"step": "home", "part": asked,
          **{key: worded(value) if isinstance(value, str) else value for key, value in words.items()},
          **({"new": {"name": name, "link": link}} if asked in ("yes", "link") else {}),
          "replies": replies, "if_asked": part["if_asked"]})
    return 0


def all_sent(root: Path) -> bool:
    """Whether what is saved here has gone where git notes each of its commits
    to be, as the script that sends them has it do."""
    return git(root, "rev-list", "--max-count=1", "HEAD", "--not", "--remotes")[:2] == (0, "")


def is_there(root: Path) -> bool:
    """Whether the place the instance leads to has it, by what git knows here of
    that place. An address alone says only where it is meant to go."""
    called = keeping().kept_at(root.parent)[0]
    return bool(called) and kept_there(root, called, fetch=False) is not None


def still_missing(root: Path, found: dict) -> str | None:
    """What the step on GitHub still waits for, or None where it is done. Each
    waits for the one before it. Git says nothing of a file that a rule of
    the person's own leaves out, so that is asked by itself."""
    if not found["github"]:
        return "remote"
    vouched = found["kind"] == "unknown" and read_settings(root).get("privacy") in ("attested", "checked")
    if not (found["kind"] == "private" or vouched) or found.get("looked_at") is False:
        return "private"
    if git(root, "status", "--porcelain", "--untracked-files=all", "--", ".")[:2] != (0, "") \
            or any(git(root, "rev-parse", "--verify", "--quiet", f"HEAD:./{name}")[0] != 0
                   for name in ("manifest.json", "settings.md")) \
            or any(fault["check"] == "ignored-records" for fault in records_left_out(root)):
        return "saved"
    return None if all_sent(root) and is_there(root) else "sent"


def ask(root: Path, args: argparse.Namespace) -> int:
    """Print the next step of the setup interview: what to say to the person
    now, and what each reply settles. Writes nothing."""
    page = read_interview()
    if page is None:
        print(f"assets/{INTERVIEW.name} could not be read beside this script. Nothing was written.", file=sys.stderr)
        return 3
    if args.updates == "off":
        print(f"{WITH_CENTERED} Leave --updates out. Nothing was written.", file=sys.stderr)
        return 2
    # Asking GitHub takes a moment: the place is looked at in full only before the terms, before the first question
    # and once every question is settled, and in between only at what the folder itself shows.
    found = look(root, here_only=args.accepted)
    settled, still_open, problems = settle(args, page, named_for_this(found))
    if problems:
        print("; ".join(problems) + ". Nothing was written.", file=sys.stderr)
        return 2
    between = args.accepted and settled and still_open
    if args.accepted and not between:
        found = look(root)
        settled, still_open, problems = settle(args, page, named_for_this(found))
    named = named_for_this(found)
    so_far = options_so_far(args, page, still_open)
    stop = cannot_begin(found)
    if stop:
        code, why = stop
        show({"step": "stop", "why_not": why, **(look(root) if between else found)})
        print(f"{why} Nothing was written.", file=sys.stderr)
        return code
    if not args.accepted:
        terms = page["terms"]
        if args.unclear:
            say, replies = terms["again"], terms["replies_again"]
        else:
            parts = ("say", "ways_in_when_trying") if found["trying"] else ("welcome", "say", "ways_in")
            say, replies = "\n\n".join(terms[part] for part in parts), terms["replies"]
        show({"step": "terms", "say": say, "replies": replies, "so_far": so_far, "left": len(still_open)})
        return 0
    state = why_not_here(found, args)
    if not still_open and state:
        system = settled["system_name"]
        step = {"step": "place", **place_step(page, found, state, system, args)} if state in ASKED_ABOUT \
            else {"step": "folder", **folder_step(page, state, system, found["trying"])}
        show({**step, "so_far": options_so_far(args, page, still_open, leaving=True), "left": 0})
        return 0
    if not still_open:
        show({"step": "ready", "then": page["ready"], "start": so_far, "settled": settled})
        return 0
    questions = {question["name"]: question for question in page["questions"]}
    name = still_open[0]
    question = questions[name]
    has_usual = "usual" in question
    offered = named and "say_when_named" in question
    by_rest = rest_settles(question, named)

    def worded(text: str) -> str:
        return text.replace("{name}", found["name"] or "").replace("{offered}", as_written(found["name"] or ""))

    replies = [dict(reply) for reply in question["replies_when_named" if offered else "replies"]]
    taken = "rest" in (args.usual or [])  # the usual for the rest is not offered a second time
    others = [{key: value for key, value in reply.items() if key != "more_open"}
              for reply in page["any_question"]
              if (len(still_open) > 1 or not reply.get("more_open"))
              and not (taken and reply.get("add") == "--usual rest")]
    if args.unclear:
        # The second wording is the last: every reply to it ends the asking.
        say = question["again_when_named" if offered else "again"]
        last = page["after_again"]
        ends = {"do": last["usual" if has_usual else "skip"],
                "add": f"--usual {name}" if has_usual else f"--skipped {name}"}
        replies.append({"they": last["they"], **ends})
        for reply in others:
            if reply.get("add") == "--usual rest" and not by_rest:
                reply = {"they": reply["they"], "do": ends["do"],
                         "add": f"--usual {name} rest" if has_usual else f"--skipped {name} --usual rest"}
            if reply.get("add") != "--unclear":
                replies.append(reply)
    else:
        parts = [page["opening_before_a_place" if state in ASKED_ABOUT else "opening"]] \
            if not settled and len(still_open) > 1 else []
        by_the_rest = [each["name"] for each in page["questions"] if rest_settles(each, named)]
        if by_rest and len(still_open) > 1 and not any(each in settled for each in by_the_rest):
            parts.append(page["usual_hint"])
        ahead = f"{page['no_usual']} " if taken and not has_usual else ""
        parts.append(ahead + question["say_when_named" if offered else "say"])
        say = "\n\n".join(parts)
        # Where the usual for the rest does not settle a question that has
        # a usual, saying so in reply to it brings the second wording.
        replies += [{**reply, "add": "--usual rest --unclear"}
                    if reply.get("add") == "--usual rest" and has_usual and not by_rest else reply
                    for reply in others]

    def settles(each: dict) -> list[str]:
        own = [f'{each["option"]} {choice}' for choice in CHOICES[each["name"]]] if each["name"] in CHOICES \
            else [f'{each["option"]} "THEIR ANSWER"']
        return [*own, *([f"--usual {each['name']}"] if "usual" in each else []),
                *([f"--skipped {each['name']}"] if each.get("may_skip") else [])]

    show({
        "step": "question",
        "question": name,
        "say": worded(say),
        "replies": [{key: worded(value) for key, value in reply.items()} for reply in replies],
        "if_asked": question.get("if_asked", ""),
        "open": {each: settles(questions[each]) for each in still_open},
        "so_far": so_far,
        "left": len(still_open),
    })
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Look at where a Centered instance lives, and set it up as someone's own.",
        epilog=__doc__.split("Exit codes:")[1].join(["Exit codes:", ""]),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("action",
                        choices=["look", "ask", "start", "try", "join", "moved", "let-through", "restore", "accept",
                                 "set", "settings", "hand-over", "home"])
    parser.add_argument("setting", nargs="*", help="with set: the name of a setting, then its value")
    parser.add_argument("--updates", choices=["on", "off"],
                        help="not a choice kept in the instance: updates come with Centered itself, and off is refused")
    parser.add_argument("--telemetry", choices=["on", "off"])
    parser.add_argument(
        "--attested",
        action="store_true",
        help="the person has said plainly that the repository is private and secure, or you have seen on GitHub, "
             "through your app's connection, that it is private",
    )
    parser.add_argument("--here", action="store_true",
                        help="with ask and start: their repository holds other things, or an organization owns it, and "
                             "they said that only they can open it and to keep Centered here")
    parser.add_argument("--accepted", action="store_true",
                        help="with start: the person has accepted docs/at-your-own-risk.md")
    parser.add_argument("--agreed-on", metavar="DAY",
                        help="with start: the day they accepted it, where the instance is put back from the conversation")
    parser.add_argument("--again", action="store_true",
                        help="with accept: the terms have changed, and the person agrees to them as they are now")
    parser.add_argument("--asked", action="store_true",
                        help="with accept: the person was asked today whether they still agree")
    parser.add_argument("--system-name", help="what the person calls the system, if not Centered")
    parser.add_argument("--full-name", help="the person's full name")
    parser.add_argument("--called", help="what the person wants to be called")
    parser.add_argument("--agent-name", "--assistant-name", dest="agent_name",
                        help="what the person calls the agent, if not EF")
    parser.add_argument("--usual", nargs="+", action="extend", metavar="QUESTION",
                        help="with ask and start: the person took the usual answer for these questions, by name; "
                             "'rest' is every question still open that has one")
    parser.add_argument("--skipped", nargs="+", action="extend", metavar="QUESTION",
                        help="with ask and start: the person said to leave these out: full_name, called")
    parser.add_argument("--unclear", action="store_true",
                        help="with ask: their last reply did not settle the step; print its second wording")
    parser.add_argument("--time-zone", help="with start and try: the person's time zone by its name, such as Europe/London")
    parser.add_argument("--no-commit", action="store_true",
                        help="with start: write the files, and commit and send nothing")
    parser.add_argument("--at-commit", action="store_true",
                        help="with settings: called by git before a commit; print only when something was mended or put back")
    parser.add_argument("--todays-words", action="store_true",
                        help="with settings: also bring Centered's own sentences on the page up to today's, every "
                             "answer as it is, and list the lines that are gone; for a page of moves alone")
    parser.add_argument("--kept", action="append", metavar="WHAT",
                        help="with hand-over: something they have already told you to keep, once it is kept, in a "
                             "few words from your side that fit after \"I've got\"; may be given more than once")
    parser.add_argument("--away-said", action="store_true",
                        help="with hand-over: what \"Away from GitHub\" says has been said in this conversation")
    parser.add_argument("--folder-in", metavar="WHERE",
                        help="with hand-over: the folder is on the person's own computer, and this is where, in a "
                             "few words that fit after \"in\"")
    parser.add_argument("--about-updates", action="store_true",
                        help="with hand-over: they said something about updates during setup")
    parser.add_argument("--told-while-trying", action="store_true",
                        help="with hand-over: they told you things while looking round that could be kept now")
    parser.add_argument("--going", action="store_true", help="with home: they say that they are about to go")
    parser.add_argument("--yes", action="store_true", help="with home: they said yes to a home on GitHub")
    parser.add_argument("--link", action="store_true", help="with home: they need the link again")
    parser.add_argument("--later", action="store_true", help="with home: they said not now")
    parser.add_argument("--done", action="store_true", help="with home: it is on GitHub now")
    parser.add_argument("--own-computer", action="store_true",
                        help="with home: the folder is on the person's own computer")
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the instance")
    args = parser.parse_args()

    root = find_root(args.copy.resolve()) or plugin_folder(args.copy.resolve())
    if root is None:
        print("skills/catalog.json was not found beside this script.", file=sys.stderr)
        return 3
    if args.action == "settings":
        if args.todays_words and args.at_commit:
            print("--todays-words and --at-commit do not go together: the check before a commit never changes "
                  "Centered's own sentences on the page. Nothing was changed.", file=sys.stderr)
            return 2
        listed, page = signs(root)  # a privacy line changed by hand is put back here, from the page last committed
        if not (root / "settings.md").is_file() or not listed or not (page or had_the_line(root)):
            print("There is no settings.md of a set-up instance here. Nothing was changed.", file=sys.stderr)
            return 2
        as_found = (root / "settings.md").read_bytes()
        checked = check_settings(root)
        typed_here = {*THEIRS} & {*checked["changed"]}
        other, had = names_elsewhere(root)
        checked["changed"] = {**other, **checked["changed"]}
        if typed_here or other:
            sign_as_now(root)
            record = own_record(root, None if typed_here else had)
            if record:
                checked["record"] = record
        if args.todays_words:
            checked.update(todays_words(root, as_found))
        looked_at(root)
        if args.todays_words:
            show(checked)  # each line as it is written, to go back word for word
            return 0
        if args.at_commit:
            del checked["changed"]
            if any(checked.values()):
                print("Centered settings: " + json.dumps(checked), file=sys.stderr)
            return 0
        print(json.dumps(checked, indent=2))
        return 0
    if args.action == "set":
        if not args.setting or not re.fullmatch(r"[a-z_]+", args.setting[0]) or not all(signs(root)):
            print("set needs a setting's name and an instance that is set up. Nothing was changed.", file=sys.stderr)
            return 2
        if args.setting[0] == "updates":
            print(f"{WITH_CENTERED} Nothing was changed.", file=sys.stderr)
            return 2
        value = " ".join(args.setting[1:])
        if args.setting[0] in NAMES:
            value = one_line(value) or USUAL.get(args.setting[0], "")
        elif args.setting[0] == "time_zone":
            zone = zone_name(value)
            if zone is None:
                print(f"{value!r} is not a time zone this machine knows. Give its name, such as Europe/London. "
                      "Nothing was changed.", file=sys.stderr)
                return 2
            value = zone
        changed = write_setting(root, args.setting[0], value)
        record = None
        if args.setting[0] in THEIRS:
            sign_as_now(root)
            record = own_record(root)
        print(json.dumps({"wrote": (["settings.md"] if changed else []) + ([record] if record else []),
                          "removed": []}, indent=2))
        return 0
    if args.action == "let-through":
        if not all(signs(root)):
            print("let-through needs an instance that is set up. Nothing was changed.", file=sys.stderr)
            return 2
        print(json.dumps({"wrote": let_through(root)}, indent=2))
        return 0
    if args.action == "ask":
        return ask(root, args)
    if args.action == "hand-over":
        try:
            return hand_over(root, args)
        except Exception as error:  # noqa: BLE001
            # Never a traceback where an assistant is waiting for words to say: one plain line.
            print(f"The hand-over could not be worded here ({type(error).__name__}: {error}). "
                  "Nothing was printed to say.", file=sys.stderr)
            return 2
    if args.action == "home":
        return home(root, args)
    found = look(root)
    if args.action == "look":
        if found["remote"] and found["kind"] in ("private", "unknown") and not found["set_up"] \
                and not any(found.get(key) for key in ("set_up_before", "set_up_there", "git_refuses", "holds_centered")):
            found.update(cannot_send(root))
        print(json.dumps(found, indent=2))
        return 0

    if args.action in ("start", "try", "join") and found.get("set_up_before"):
        print(f"{SET_UP_BEFORE} Nothing was changed.", file=sys.stderr)
        return 1
    if args.action in ("start", "try", "restore") and found.get("other_manifest"):
        print(f"{OTHER_MANIFEST} Nothing was changed.", file=sys.stderr)
        return 5
    if args.action == "start" and not found["set_up"] and (
            shutil.which("git") is None or not found.get("git_refuses") and git(root, "--version")[0] != 0):
        print(f"{NO_GIT} Nothing was written.", file=sys.stderr)
        return 6
    if args.action in ("start", "try", "restore", "moved") and found.get("git_refuses"):
        print(f"{GIT_REFUSES} Nothing was changed.", file=sys.stderr)
        return 4
    if args.action in ("start", "try") and found.get("set_up_there"):
        print(f"{SET_UP_THERE} Nothing was changed.", file=sys.stderr)
        return 1
    if args.action == "join":
        if found["set_up"]:
            print("This instance is already set up. Nothing was changed.", file=sys.stderr)
            return 1
        if not found.get("set_up_there") or found.get("other_manifest"):
            print("No set-up instance was found where this folder is kept, so there is nothing to bring here. "
                  "Nothing was changed.", file=sys.stderr)
            return 2
        ref = f"{keeping().kept_at(root.parent)[0]}/{found['set_up_there']}"
        # What was placed here for looking round goes first, as it does for start: none of it is a record of theirs.
        samples, _ = sort_records(root)
        lent = {name: (root / name).read_bytes() for name in (*samples, TRYING) if (root / name).is_file()}
        sort_records(root, clear=True)
        (root / TRYING).unlink(missing_ok=True)
        # Only ever forwards: a folder that holds anything the instance did not begin from is left as it is.
        code, _, err = git(root, "-c", "merge.autoStash=false", "merge", "--quiet", "--ff-only", ref)
        if code != 0 or not all(signs(root)):
            for name, was in lent.items():
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_bytes(was)
            print(f"{NOT_FROM_HERE} Nothing was changed.", file=sys.stderr)
            return 5
        print(json.dumps({**look(root, here_only=True), "kind": found["kind"], "why": found["why"],
                          "joined": found["set_up_there"],
                          "then": "The instance is here as the other place left it. Ask nothing, and say of setup "
                                  "only what \"They already use Centered\" in references/a-repository-of-their-own.md "
                                  "has for it. Go on as AGENTS.md says for an instance that is set up, from the top "
                                  "of that part."}, indent=2))
        return 0
    zone = zone_name(args.time_zone)
    if args.action in ("start", "try") and zone is None:
        print(f"{args.time_zone!r} is not a time zone this machine knows. Give its name, such as Europe/London. "
              "Nothing was written.", file=sys.stderr)
        return 2
    if args.action == "try":
        if found["set_up"]:
            print("This instance is already set up. Nothing was changed.", file=sys.stderr)
            return 1
        if found["kind"] == "reference":
            print("This is Centered itself, not an instance. Nothing was written.", file=sys.stderr)
            return 4
        if found.get("holds_centered"):
            print(HOLDS_CENTERED, file=sys.stderr)
            return 5
        root.mkdir(exist_ok=True)
        if not (root / TRYING).is_file():
            (root / TRYING).write_text(TRYING_PAGE.format(day=today(zone)), encoding="utf-8")
        # Samples that are here already keep the dates they were given.
        placed = 0 if sort_records(root)[0] else place_samples(root, SKILLS.parent / SAMPLES, today(zone), zone)
        print(json.dumps({**found, "trying": True, "wrote": [TRYING], "samples_placed": placed}, indent=2))
        return 0
    if args.action == "accept":
        if not found["set_up"]:
            print("This instance is not set up yet. Nothing was changed.", file=sys.stderr)
            return 2
        try:
            kept = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
        except ValueError:
            print("manifest.json cannot be read as it is. Nothing was changed.", file=sys.stderr)
            return 2
        if args.asked and not kept.get("accepted"):
            print("Nobody has agreed to the terms here yet, so there is no asking again. Nothing was changed.",
                  file=sys.stderr)
            return 2
        day = today(read_settings(root).get("time_zone"))
        agreed = dict(kept.get("accepted") or {"page": ACCEPTED_PAGE, "on": day})
        if args.again:  # beside the first day, never in its place
            agreed.pop("asked", None)
            if day not in (agreed.get("on"), *agreed.get("again", [])):
                agreed["again"] = [*agreed.get("again", []), day]
        elif args.asked:
            agreed["asked"] = day
        if agreed != kept.get("accepted"):
            kept["accepted"] = agreed
            (root / "manifest.json").write_text(json.dumps(kept, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"accepted": kept["accepted"]}, indent=2))
        return 0
    if args.action == "start" and not args.accepted:
        print(f"start needs --accepted: the person has not accepted {ACCEPTED_PAGE}. Nothing was written.",
              file=sys.stderr)
        return 2
    if args.action == "start" and args.agreed_on:
        now = datetime.date.fromisoformat(today(args.time_zone))
        try:  # where no time zone is known, it may be tomorrow already where they are
            has_been = datetime.date.fromisoformat(args.agreed_on) <= now + datetime.timedelta(days=1)
        except ValueError:
            has_been = False
        if not has_been or len(args.agreed_on) != 10:
            print("--agreed-on takes a day that has been, such as 2026-12-03. Nothing was written.", file=sys.stderr)
            return 2
    if args.action == "start" and args.updates == "off":
        print(f"{WITH_CENTERED} Leave --updates out. Nothing was written.", file=sys.stderr)
        return 2
    settled: dict = {}
    if args.action == "start":
        page = read_interview()
        if page is None:
            print(f"assets/{INTERVIEW.name} could not be read beside this script. Nothing was written.",
                  file=sys.stderr)
            return 3
        settled, still_open, problems = settle(args, page, named_for_this(found))
        if problems:
            print("; ".join(problems) + ". Nothing was written.", file=sys.stderr)
            return 2
        if still_open:
            print(f"start needs every question settled, and {'this is' if len(still_open) == 1 else 'these are'} "
                  f"still open: {', '.join(still_open)}. Run ask with what the person has said: it says what to "
                  "ask next, and once nothing is open it prints the options for start, to be given as they "
                  "are. Nothing was written.", file=sys.stderr)
            return 2
    if args.action == "start" and found["set_up"]:
        print("manifest.json already exists. Nothing was changed.", file=sys.stderr)
        return 1
    if args.action == "moved" and not (found["set_up"] and read_settings(root)):
        print("This instance is not set up yet. Nothing was changed.", file=sys.stderr)
        return 2
    if args.action == "restore" and found["set_up"]:
        print("manifest.json is there: this instance is set up. Nothing was changed.", file=sys.stderr)
        return 1
    if args.action == "restore" and not found.get("set_up_before"):
        print("This instance has never been set up, so there is nothing to put back. Nothing was changed.",
              file=sys.stderr)
        return 2
    if args.action == "start" and found.get("holds_centered"):
        print(HOLDS_CENTERED, file=sys.stderr)
        return 5
    if args.action == "start" and why_not_here(found, args) == "nowhere":
        print(json.dumps(found, indent=2))
        print(f"{NOT_AMONG_THESE} Nothing was written.", file=sys.stderr)
        return 4
    privacy = privacy_of(found, args.attested)
    if privacy is None:
        if args.action == "moved" and found["kind"] != "unknown":
            keeping().note_looked_at(root.parent, ())  # nothing is sent from here until a look finds it safe
        print(json.dumps(found, indent=2))
        print(f"{NOT_SAFE} Nothing was written.", file=sys.stderr)
        return 4
    still = why_not_here(found, args) if args.action == "start" else None
    if still:
        print(("An organization owns this repository, so other people may be able to open it." if still == "shared"
               else "This repository already holds other things of the person's.")
              + " Whether Centered goes here is theirs to say: run ask, which words it. Nothing was written.",
              file=sys.stderr)
        return 2
    found.pop("looked_at", None)  # it has been now
    if args.action == "restore":
        restored = []
        # A list of skills that is gone or damaged is put back as it last was in good order, however far back.
        for name, lost, good in (("manifest.json", not signs(root)[0], lists_skills),
                                 ("settings.md", not (root / "settings.md").is_file(), None)):
            kept = last_committed(root, name, good) if lost else None
            if kept is not None:
                (root / name).write_bytes(kept)
                restored.append(name)
            elif lost and good:
                print("No manifest.json that lists skills is in this instance's history, so restore has nothing to "
                      "put back. Nothing was changed.", file=sys.stderr)
                return 2
        wrote = []
        if read_settings(root).get("privacy") != privacy:
            write_setting(root, "privacy", privacy)
            wrote.append("settings.md")
        note_place(root, privacy)
        commands = write_commands(root)
        wrote += commands["written"] + commands["removed"]
        print(json.dumps({**found, "set_up": True, "privacy": privacy, "restored": restored,
                          "wrote": [name for name in wrote if name not in restored]}, indent=2))
        return 0
    if args.action == "moved":
        changed = read_settings(root).get("privacy") != privacy or not (root / "settings.md").is_file()
        if changed:
            write_setting(root, "privacy", privacy)
        note_place(root, privacy)
        print(json.dumps({**found, "privacy": privacy, "wrote": ["settings.md"] if changed else []}, indent=2))
        return 0

    if not found["git"]:
        problem = make_repository(root.parent)
        if problem:
            show({"step": "folder", **folder_step(page, "nowhere", settled["system_name"], found["trying"])})
            print(f"Git does not work in this folder: {one_line(problem)}. Nothing of theirs was written. Do what do "
                  "says.", file=sys.stderr)
            return 4
        found["git"] = True
    branch = branch_here(root)
    catalog = json.loads((SKILLS / "catalog.json").read_text(encoding="utf-8"))
    source = catalog.get("repository", f"{ORGANIZATION}/centered")
    manifest = {
        "manifest_version": "1",
        "accepted": {"page": ACCEPTED_PAGE, "on": args.agreed_on or today(zone)},
        "plugin": plugin_entry(source),
        "skills": [
            {
                "name": entry["name"],
                "type": entry["type"],
                "version": entry["version"],
                "source": source,
                "digest": entry["digest"],
            }
            for entry in sorted(catalog.get("skills", []), key=lambda e: e["name"])
            if entry.get("type") not in WHEN_WANTED
        ],
    }
    root.mkdir(exist_ok=True)
    (root / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    (root / "settings.md").write_text(
        SETTINGS_PAGE.format(
            updates_part=UPDATES_PART,
            telemetry=settled["telemetry"], privacy=privacy,
            names=names_part({name: settled.get(name) for name in NAMES}), time_zone=zone), encoding="utf-8")
    wrote = ["manifest.json", "settings.md"]
    tried = (root / TRYING).is_file()
    if tried:
        (root / TRYING).unlink()
    # The invented samples placed in records/ for trying go now. Anything
    # else in records/ is the person's: brought from before, it stays as it is.
    cleared, own = sort_records(root, clear=True)
    # Three things only this run knows, kept for hand-over in the repository's
    # own git settings: they are never committed, and never sent anywhere.
    git(root, "config", "--local", "centered.setup.tried", "true" if tried else "false")
    git(root, "config", "--local", "centered.setup.ownrecords", str(own))
    git(root, "config", "--local", "centered.setup.beside", "true" if found.get("others") else "false")
    note_place(root, privacy)
    (root / "records").mkdir(exist_ok=True)
    record = own_record(root)
    if record:
        wrote.append(record)
    commands = write_commands(root)
    wrote += commands["written"]
    wrote += let_through(root)
    removed = [*([TRYING] if tried else []), *commands["removed"]]
    version = next((entry["version"] for entry in manifest["skills"] if entry["name"] == "centered-setup"), "unknown")
    ends = f"Skill: centered-setup {version}\n\n{names_line(settled)}"
    saved: dict = {"committed": False, "commits": [], "then": THEN["left"]}
    if not args.no_commit:
        person = one_line(settled.get("full_name")) or one_line(settled.get("called"))
        given = give_identity(root, person or one_line(settled.get("system_name")) or SYSTEM_NAME)
        saved = commit_setup(root, f"{SET_UP}\n\n{ends}", f"{KEPT_RECORDS}\n\n{ends}",
                             [*wrote, *removed, *cleared])
        saved["committed"] = bool(saved["commits"]) and "commit_problem" not in saved
        still_out = records_left_out(root)
        if still_out:
            saved["records_left_out"] = still_out
        if saved["commits"]:
            # Kept for the hand-over, which says a thing is kept only where something changed after this.
            git(root, "config", "--local", "centered.setup.commit", git(root, "rev-parse", "HEAD")[1])
        if given:
            saved["identity"] = given
        saved["then"] = THEN["committed" if saved["committed"] else "not_committed"]
        if saved["committed"]:
            sent, problem = send_on(root)
            if sent is None:
                saved["send_problem"] = problem
                saved["then"] = THEN["not_sent"]
            else:
                saved["sent"] = sent
                if sent.get("another_there"):
                    saved["then"] = THEN["another_there"]
    show(
        {
            **found,
            "set_up": True,
            "trying": False,
            "wrote": wrote,
            "removed": removed,
            "samples_cleared": len(cleared),
            "cleared": cleared,
            "own_records": own,
            "records": "kept" if own else "made",
            "settings": read_settings(root),
            **({"branch": branch} if branch else {}),
            "message": f"{SET_UP}\n\n{ends}",
            **saved,
        }
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
