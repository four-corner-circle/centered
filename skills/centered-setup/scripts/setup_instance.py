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
        beside them, or has the instance made in a folder of its own where
        that place is not one for it. "holds_centered" is true where the
        folder holds Centered itself, its skills and their list: a
        person's records are never kept there, so nothing is set up or
        tried. "organization" is there, and true, where GitHub says that an
        organization owns the repository, so that other people may be able
        to open it. "cannot_send" is there only where nothing can be sent from
        here to where the instance would be kept, and says why in the one
        word the plain-text-records script has for it: "blocked", "sign_in"
        or "refused". Git is asked to go as far as it can without sending
        anything. Changes nothing.

    setup_instance.py ask [--own-computer] [--fresh] [--accepted]
                      [--called NAME | --no-name] [--system-name NAME]
                      [--assistant-name NAME] [--full-name NAME]
                      [--telemetry on|off] [--attested] [--here]
                      [--new-folder] [--unclear]
        "Set me up". It looks first for records the person has already, as
        find does. Where it finds them, "step" is "found", with what to "say"
        and "do", or "which" where there is more than one. Otherwise it
        leads the person through setup, one step at a time. It prints the
        next thing to say to them, word for word, as assets/interview.json
        has it: the welcome with what they are accepting ("terms"), then the
        one question, what to call them ("question"), and, only where they
        began in a folder of their notes, or in a repository of their own that
        is not plainly the place for this, a question about that ("place"). "say" is what to tell them.
        "replies" lists what they may answer, and for each the options to
        "add" or what to "do" instead. "so_far" holds the options that are
        settled: run "ask" again with those and what their reply added.
        "before" is what to do before that is said. With the last one settled
        it prints "ready", and under "start" the options for start, to be
        given as they are. Where something stands in the way, "step" is "stop".
        --own-computer says that the folder is on the person's own
        computer. --fresh says that their records were looked for, or that
        they want a new one all the same: "ask" adds it to "so_far" by itself,
        and so it looks once. --unclear says that their last reply did not
        settle the step, and prints its second wording. What to call the
        system and the assistant, their full name and the monthly summary are
        never asked: the options hold what they said by themself. In a
        repository of their own that holds nothing else, and that they gave
        another name than Centered's, the system is called after it.
        Nothing is asked about the place where this folder holds nothing else
        of theirs and is in no repository, in one kept nowhere else, or in a
        private one of their own. In a folder that is left alone, a public
        repository and Centered itself, nothing is asked either: the options
        for start then have --new-folder. Left alone is a folder that a
        service keeps in step and, with other things of theirs in it, one
        where everything lands, a part of a larger repository, one with a
        history of its own that is kept nowhere else, one that cannot be
        written, one that holds too much, and any that is not on their own
        computer (see not_taken_on). In any other, "place" is what is
        asked about: "theirs", a folder of their own in no repository, with
        other things in it, until --here says that they want Centered beside
        them; "unseen", it cannot be told from here whether it is
        private, until --attested says that it is; "shared", an organization
        owns it, until --here says that only they can open it and that they
        want Centered in it; "beside", it holds other things, until --here
        says that they want Centered beside them. What was said of this one
        repository alone is left out of "so_far", and a reply that stays here
        adds it. Writes nothing, ever.

    setup_instance.py find [--own-computer] [--offline] [--folder WHAT]
                           [--repository WHAT] [--without-github] [--again]
        "Look for my records". It looks for the one file that marks an
        instance, and for nothing else: in this folder, in the folders just
        inside the home folder and just inside this one, and on the person's
        GitHub where somebody is signed in there with gh, in one question
        that asks of each repository they own only whether that file is in
        it. Prints "found" or "which", as ask does, and otherwise the next
        turn in looking together ("looking"), with "turn", "say" and
        "replies": with --own-computer signing in to GitHub, where nobody is,
        then whether they were in another folder, then what their home on
        GitHub is called, and last what else they can do. --folder and
        --repository say what they answered, and nothing where they don't
        know. --without-github says that they would rather not sign in, and
        --again that they need a new code. --offline looks on this computer
        only, and prints "none" where nothing is there: that is for somebody
        who tells something in another folder than theirs. Writes nothing.

    setup_instance.py join [OWNER/NAME] [--own-computer]
        Bring the person's instance here as it is, and print what to say. With
        a repository on GitHub, it is brought into this folder where that is
        in no repository, or in one with nothing in it, and holds nothing of
        theirs. Otherwise it goes into a new folder in the home folder, called
        what the repository is called, and "folder" says which. An instance
        begun afresh here that has no home yet gives way to it: in its own
        folder where that holds nothing else, and otherwise theirs goes into a new
        one, and nothing else here is touched. What was told in the one begun
        afresh is put aside, and "do" says where. Where it cannot
        be done from here, all is as it was, "where" is "not_brought", and the
        exit code is 4. Without a repository it is for a folder that "look"
        printed "set_up_there" for: the place this folder is kept in holds the
        instance already. The folder moves up to the branch named, and with
        exit code 5 one that holds work of its own, which that instance did
        not begin from, is left as it is. trying.md and the samples, placed
        here for looking round, go. Prints "joined" and "set_up": true. Refuses
        in an instance that was set up before, which "restore" puts right.

    setup_instance.py try
        The person wants to look round with the sample records first, and has
        not agreed to the terms. Write trying.md at the top of the instance, a
        short page that says so, and copy the samples from records-sample/
        into records/, where the skills read them, with every date in them
        moved by the same number of days: the newest day in their logs is
        then yesterday. Samples that are here already stay as they are. --time-zone says which day it is
        where the person is. Git does not leave the samples
        alone there: only trying.md is to be committed. A file already in
        records/ is the person's: a .jsonl file
        gets the sample lines it does not have yet at its end, and any other
        is left as it is. "samples_placed" says how many files the samples
        went into, and "say" what to tell them. Nothing else is written: no manifest.json, no settings,
        no names and no records of theirs. "look" then prints "trying":
        true. "start" removes the page. Refuses in an instance that was set up
        before. The samples come from where Centered is kept, and a
        folder that holds Centered itself is refused.

    setup_instance.py accept [--again | --asked]
        In an instance set up before acceptance was asked for: note in
        manifest.json that the person has now accepted it. Where the terms
        have changed since, --again notes that they agree to them as they
        are now: the day goes under "again", beside the first one, which
        stays. --asked notes the day they were asked that, so that a later
        conversation knows; --again takes it away.

    setup_instance.py hand-over [--own-computer] [--nightly] [--kept WHAT ...]
                                [--no-github]
        What to tell the person once the instance is written, word for word:
        every sentence is on assets/interview.json, under hand_over, with the
        facts it is said under. Most facts are read from the instance: the
        names in settings.md, where the instance is kept, by its address
        alone, and whether setup is committed. What only "start" knew, such as
        whether a new folder was made, it kept for this action in the
        repository's own git settings, which are never committed or sent.
        --kept names something they have already told the assistant to keep,
        once it is kept, in a few words from the assistant's side that fit
        after "I've got", and may be given more than once. --no-github says
        that they said by themself that they want none of it there. Where the
        records have no home yet it ends with the offer of one, and "replies"
        says what each answer leads to. Otherwise the last message of setup
        is part of it. --nightly says that this platform can run a prompt on a
        schedule that reaches the instance: then "say" ends with the words on
        the nightly look, the scheduled task is made after they are said, and
        "say_then", or "say_if_refused", is said after that. "lines" names
        the lines said, and "went_by" is every fact as it was taken. An
        option that another action takes is refused by its name. Writes
        nothing, and prints the same words when run again.

    setup_instance.py home [--yes | --name NAME | --at OWNER/NAME | --later |
                           --taken] [--told] [--own-computer] [--nightly]
                           [--again] [--fresh] [--can-make] [--attested]
                           [--here]
        The records' home on GitHub: a private repository of the person's own,
        called what they call the system. "part" names what is printed, "say"
        is what to tell them, "do" what the assistant does, and "replies" what
        they may answer. With no option it is the offer, as it is worded when
        it comes back.
        --yes says that they want it, or have done their part, and goes on to
        whatever comes next. Where other things of theirs are in the folder,
        that is a question first ("notes"): whether all of it may go, or, where
        something there is a journal by its name, whether that stays. "diary"
        names it, and --told says that they have answered. Nothing is made or
        sent before. On their own computer signing in comes next, where
        nobody is: gh, GitHub's own program, gives a code for them to type on
        GitHub's page, and waits for them by itself ("sign_in", "new_code",
        "not_yet", "cannot_sign_in"). Without gh it is "no_program". Elsewhere,
        where gh cannot do it, the person makes the repository in their
        browser ("yours_to_make"), or, with --can-make, the assistant does,
        through its app's own connection ("make"). Before that it looks
        whether this app lets nothing be sent to GitHub at all ("cannot_send"),
        and whether they have records there already. Then "name" asks what it
        is to be called, unless they gave the system a name before. --name is
        their answer. It makes the repository, private, and goes on as --at
        does. "taken" says that they have one of that name.
        --at says that the repository is there, and where. It is looked at
        before anything goes there. One that is not private, that nobody can
        see is private, or that other people may open gets nothing: "part" is
        "missing", "missing" says what stands in the way, and the exit code is
        4. --attested and --here settle that, as for "ask". What is in it
        already comes beside the instance, and a page that both had is theirs.
        The name of the system is brought in line with the name it got,
        everything is committed and sent, their own things too, and "done" has
        the last message of setup, which says what of theirs stays only here.
        Until then a place somewhere else that they chose before stays
        theirs, and where anything stands in the way it is as it was. Where git has nothing to sign in to GitHub with, it goes by gh,
        in this one repository. --fresh has them start with a repository of
        its own, whatever was found or begun. --again says that they need a
        new code.
        --later says not now. Where a repository was named and nothing has gone
        there, the instance leads there no more. The offer is kept with its day, as a question
        under records/personhood/questions/, and comes back as nudges says.

    setup_instance.py start --accepted (--called NAME | --no-name)
                            [--new-folder] [--own-computer] [--attested]
                            [--here] [--time-zone NAME] [--agreed-on DAY]
                            [--no-commit], and the other names as for "ask"
        --accepted says that the person has been told what
        docs/at-your-own-risk.md says and has accepted it. Without it
        nothing is written. The day is noted in manifest.json: today, or,
        where an instance whose folder is gone is put back from the
        conversation, the day that --agreed-on says, such as 2026-12-03.
        Nothing is written either while it is open what to call them.
        Write manifest.json and settings.md.
        Keep the names on settings.md: "Centered" for the system and "EF" for
        the assistant, unless they said otherwise, and no full name unless
        they gave one. The line on the monthly summary stays empty: they are
        asked about that later. --new-folder makes a folder in the home folder,
        called what the system is called, and everything goes there: "copy" is
        where the instance is, and whatever comes after is run from there.
        What was placed in the first folder for looking round is taken out of
        it. --time-zone is the person's time zone by its name, such as
        Europe/London. Left out, it is the one their own computer's clock is
        set to, with --own-computer, and otherwise the line stays empty. A name
        this machine does not know as a time zone is refused, and nothing is
        written.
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
        after that, with "home". Without git it writes nothing, and says
        that git is missing. It refuses a public repository, one that holds
        Centered itself, and a folder that "ask" leaves alone, and leaves
        whatever else is there as it is, and out of git until there is a
        home for it. Where a folder holds other things, or an organization
        owns the repository, --here says that the person chose this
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
For local-only, "start" goes ahead where the folder holds nothing else of theirs, or with --here.

Exit codes:
  0  done
  1  already set up (manifest.json exists), or "start", "try" or "join" in an
     instance that was set up before, where "restore" is what it needs; nothing
     was changed
  2  bad usage, "moved", "let-through", "hand-over" or "home" in an instance
     that is not set up, "restore" in an instance that was never set up, "join"
     where nothing is there to bring, or "start" in a place that holds other
     things, or in a repository that an organization owns, without --here
  3  skills/catalog.json was not found beside this script; this does not
     look like Centered
  4  this place is not safe for private records, or it is a folder that is
     left alone, or git does not work in it, as in one of
     another account's, or nothing can be written there, and nothing of theirs
     was written; or, with "home",
     something still stands in the way, and with "join", the repository could not
     be brought here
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
import time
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
# Letters that are more than a plain one with a mark on it, as people write them without: Łódź is Lodz.
PLAIN = {"ø": "o", "ł": "l", "đ": "d", "ð": "d", "ħ": "h", "ı": "i", "æ": "ae", "œ": "oe", "ß": "ss", "þ": "th"}
PLAIN_LETTERS = str.maketrans({**PLAIN, **{letter.upper(): plain.capitalize() for letter, plain in PLAIN.items()
                                           if letter not in "ıß"}})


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


def ask_gh(cwd: Path, *words: str) -> tuple[int, str, str]:
    """Run gh, GitHub's own program, about github.com, also for somebody whose
    company has a GitHub of its own."""
    try:
        done = subprocess.run(["gh", *words], cwd=cwd, capture_output=True, text=True, errors="replace", timeout=30,
                              stdin=subprocess.DEVNULL, env={**os.environ, "GH_HOST": "github.com"})
    except (OSError, subprocess.TimeoutExpired) as error:
        return 1, "", str(error)
    return done.returncode, done.stdout.strip(), done.stderr.strip()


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


# The names of the folders that a service keeps in step, and what it leaves in one. Its way and git's do not go together.
SERVICES = (("iCloud", r"mobile documents|icloud ?drive", ()), ("OneDrive", r"onedrive([ -].*)?", ()),
            ("Dropbox", r"dropbox( ?\(.*\)|-personal)?", (".dropbox.cache",)),
            ("Google Drive", r"google ?drive(-.*)?|my drive( \(.*\))?|meine ablage|mon drive|mi unidad|meu drive|il mio drive|"
                             r"mijn drive", (".tmp.drivedownload", ".tmp.driveupload")),
            ("Another service", r"cloudstorage|nextcloud|owncloud|pcloud ?drive|proton ?drive|synologydrive",
             (".stfolder", ".sync", ".nextcloudsync.log", ".owncloudsync.log")))
MOST = 1_000_000_000  # what a folder may hold, besides files too big to go along, and still have its home on GitHub


def service_of(folder: Path, bare: bool = False) -> str | None:
    """The service that keeps a folder in step, as far as the names on the way to it, and what such a service leaves
    there, can say. Empty where one may, and nobody here can look. With bare, the folder holds nothing of theirs: one in
    Documents, on the Desktop or in a Mac's Library, where a service often comes in later, counts as such a one."""
    home, way = Path.home().resolve(), [folder, *folder.parents]
    for each in way:
        for service, names, left in SERVICES:
            if re.fullmatch(names, each.name, re.IGNORECASE) or each not in (home, *home.parents) \
                    and any(os.path.lexists(each / name) for name in left):
                return service
    if bare and any(home / name in way for name in ("Desktop", "Documents", "Library")):
        return ""
    here = [name for name in ("Desktop", "Documents") if home / name in way]  # a Mac may keep these two in iCloud
    try:
        kept = os.listdir(home / "Library" / "Mobile Documents" / "com~apple~CloudDocs") if here else []
    except OSError as error:
        return None if isinstance(error, FileNotFoundError) else ""
    return "iCloud" if {*here} & {*kept} else None


def not_taken_on(top: Path, opened: Path, is_git: bool) -> bool:
    """Whether a folder with things of theirs is left alone: one where everything lands, a part of a larger one, one with
    a history of its own, all of which would go along, one that cannot be written, or one that holds too much."""
    if top in (home := Path.home().resolve(), *home.parents) or top.name.lower() in (
            "desktop", "documents", "downloads", "pictures", "music", "movies", "videos") or opened != top \
            or not os.access(top, os.W_OK) or is_git and git(top, "rev-parse", "--verify", "--quiet", "HEAD")[0] == 0:
        return True
    size = 0
    for folder, inside, names in os.walk(top):
        inside[:] = [name for name in inside if not name.startswith(".")]
        paths = [path for path in (os.path.join(folder, name) for name in names) if os.path.lexists(path)]
        size += sum(each for path in paths if (each := os.lstat(path).st_size) < keeping().TOO_BIG)
        if size > MOST:
            return True
    return False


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
    """A name with no marks on its letters and no apostrophes, as a file or a
    repository is named after it: Café is Cafe, and O'Brien OBrien."""
    letters = unicodedata.normalize("NFKD", APOSTROPHES.sub("", name))
    return "".join(letter for letter in letters if not unicodedata.combining(letter)).translate(PLAIN_LETTERS)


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
        code, out, _ = ask_gh(top, "api", f"repos/{match[0]}/{match[1]}")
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
    was = not set_up and is_git and kept_for(root, "gaveway") != "true" and (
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
give, then your answer. Of these, setup asks only what to call you.
Whatever this page says is what happens, so long as it can be
understood. A word that cannot be is put back as it was, and a choice
about sending something is off then. Either way you are told.
{names}<<time_zone>>{updates_part}
## May a short summary go back to the people who make 4C² Centered?

It says which parts of 4C² Centered were used and which didn't work
well, so they can be improved. It never holds your records, names or
words, and you keep a copy of anything sent.
See https://centered.fourcornercircle.com/docs/usage-report.html for an
example.

- on: a summary goes once a month
- off: no summary goes
- empty: you have not been asked yet, and no summary goes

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
    words = [re.sub(r"[^a-z0-9]+", "", w) for w in in_plain_letters(name).lower().split()]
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
        elif meant is None or value == "" and (name == "nudges" or name == "telemetry" and before.get(name)):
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


# What is said to the person is on one page, for this script and for an assistant that cannot run it.
SET_UP = "instance: set up"
KEPT_RECORDS = "instance: keep the records that were already here"
HAND_OVER_NEXT = "Say nothing of setup being ready yet: run hand-over next, which words that."
THEN = {
    "committed": "Setup is committed: make no commit for it, and send nothing for it. Where the instance has a "
                 "remote, sent is what sending it printed. With \"pushed\": true there is nothing to do and nothing "
                 "to say. Otherwise read it as plain-text-records says under \"Keeping in step\". " + HAND_OVER_NEXT,
    "not_sent": "Setup is committed, and could not be sent on: send_problem is what was said. Make no commit for "
                "it. Run the plain-text-records script with push yourself, as step 2 of the skill says. "
                + HAND_OVER_NEXT,
    "another_there": "Setup is committed here, and it will never be sent: what is kept there did not begin from "
                     "this instance. Make no commit for it, and tell the person once, as plain-text-records says "
                     "for another_there. " + HAND_OVER_NEXT,
    "not_committed": "The files are written, and git could not make the commit: commit_problem is what it said. "
                     "Do as step 2 of the skill says for a commit that could not be made. " + HAND_OVER_NEXT,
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
    there = os.path.lexists(top / ".git")
    code, _, err = git(top, "init", "--quiet")
    if code == 0:
        code, _, err = git(top, "symbolic-ref", "HEAD", "refs/heads/main")
    if code == 0 or git(top, "rev-parse", "--git-dir")[0] == 0:  # another conversation may have made it just now
        return ""
    if not there:
        shutil.rmtree(top / ".git", ignore_errors=True)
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


def send_on(root: Path, told: bool = False) -> tuple[dict | None, str]:
    """Send what was committed to where the instance is kept, with the script
    plain-text-records sends every commit with: what it printed. Where it
    could not be run, or did not finish, None and what it said. With told, they
    have said what of their own things stays, and the rest goes along."""
    script = SKILLS / "plain-text-records" / "scripts" / "sync_instance.py"
    try:
        done = subprocess.run([sys.executable, str(script), "push", *["--told"] * told, "--copy", str(root)],
                              capture_output=True, text=True, encoding="utf-8", errors="replace",
                              timeout=900 if told else 300, stdin=subprocess.DEVNULL)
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
SET_UP_BEFORE = "This instance was set up before, and has lost manifest.json or its settings page: restore puts it back."
SET_UP_THERE = ("The person's instance is set up already, from another place, and is kept where this folder is kept. "
                "Run this script with join, which brings it here, and ask nothing again.")
NOT_FROM_HERE = ("The person's instance is set up already, and is kept where this folder is kept, but this folder "
                 "holds work of its own that the instance did not begin from, so the instance cannot be brought here. "
                 "Open the instance in a folder of its own, such as a new clone of where it is kept.")
NOT_AMONG_THESE = ("This folder is left as it is, and the instance goes in a folder of its own: run ask, whose start "
                   "options say so.")
CANNOT_WRITE = ("This app lets nothing be written where the instance would go. Say so in a sentence, with the one thing to do: "
                "open a new, empty folder, and say \"set me up\" there.")
NO_GIT = "git is missing on this machine, and Centered keeps every change with it."
NOT_SAFE = "This place is not safe for private records."
GIT_REFUSES = ("Git will not answer for this folder: it belongs to another account on this machine, or its .git "
               "is damaged. So where it is kept could not be looked at, and nobody's word can stand in for that. "
               "Once git works here, look again.")


def read_interview() -> dict | None:
    """The page that has every word setup says, or None when it cannot be read."""
    try:
        page = json.loads(INTERVIEW.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return page if isinstance(page, dict) and isinstance(page.get("question"), dict) else None


def show(step: dict) -> None:
    """Print one step with every name as it is written, whatever encoding
    this machine would choose by itself."""
    text = json.dumps(step, indent=2, ensure_ascii=False) + "\n"
    try:
        sys.stdout.buffer.write(text.encode("utf-8"))
        sys.stdout.flush()
    except (AttributeError, OSError):
        print(json.dumps(step, indent=2))


def filled(text: str, fills: dict[str, str]) -> str:
    """Words from the page with every place in braces filled in. Where they
    gave no name to call them, the comma before it goes as well, and a name
    that brings its own full stop takes no other."""
    if not fills.get("{called}", "-"):
        text = text.replace(", {called}", "")
    text = re.sub(r"(\{[a-z_ ]+\})\.(?=\s|$)", lambda place: f"{place.group(1)}." if
                  not fills.get(place.group(1), "").endswith((".", "?", "!")) else place.group(1), text)
    return re.sub(r"\{[a-z_]+\}", lambda place: fills.get(place.group(0), place.group(0)), text)


def steps(replies: list[dict], fills: dict[str, str]) -> list[dict]:
    """What they may reply, each with what it adds or what to do then."""
    return [{key: filled(text, fills) for key, text in reply.items()} for reply in replies]


def show_next(step: dict, own: bool, home_also: str = "") -> None:
    """Print one step. Each command that it has the assistant run carries on what
    only the assistant knows: that the folder is on the person's own computer,
    and, for home, what else it has said of this place."""
    def carried(text: str) -> str:
        return re.sub(r"\b([Rr]un (ask|find|join|home))\b", lambda run: run.group(1) + " --own-computer" * own
                      + home_also * (run.group(2) == "home"), text)

    show({**step, **{key: carried(step[key]) for key in ("before", "do") if key in step},
          **({"replies": [{key: carried(text) for key, text in reply.items()} for reply in step["replies"]]}
             if "replies" in step else {})})


# What start and join keep for the steps after them, in the repository's own git settings: never committed, never sent.
def kept_for(root: Path, name: str) -> str:
    return git(root, "config", "--local", "--get", f"centered.setup.{name}")[1]


def keep_for(root: Path, name: str, value: str) -> None:
    git(root, "config", "--local", f"centered.setup.{name}", value)


def on_their_computer(root: Path, args: argparse.Namespace) -> bool:
    """Whether the folder is on the person's own computer, as the assistant says or has said."""
    return args.own_computer or kept_for(root, "owncomputer") == "true"


def as_written(name: str) -> str:
    """A repository's name the way a person would write it: my-harbor is My Harbor."""
    return " ".join(word[:1].upper() + word[1:] for word in re.split(r"[-_\s]+", name) if word)


def spelled(system: str) -> str:
    """A name as GitHub takes one: My Harbor is My-Harbor, and Café is Cafe. Empty where it has no letter that GitHub takes."""
    return re.sub(r"[^A-Za-z0-9]+", "-", in_plain_letters(system)).strip("-")[:100].rstrip("-")


def as_a_repository(system: str) -> str:
    """What the person called the system, as the name of its repository and of
    a folder made for it, or Centered's own where GitHub takes none of it."""
    return spelled(system) or SYSTEM_NAME


def new_folder(name: str) -> Path:
    """A folder of its own for the instance, in the home folder. One of that
    name that holds something is passed by."""
    def free(folder: Path) -> bool:
        if folder.is_symlink() or (folder / ".git").exists() or any(signs(folder / HIDDEN)):
            return False
        return not folder.exists() or not others(folder)

    home = Path.home()
    return next(home / each for each in itertools.chain([name], (f"{name}-{n}" for n in itertools.count(2)))
                if free(home / each))


def is_centered(found: dict) -> bool:
    """Whether this place is Centered itself: its repository, a fork of it or a
    copy of it. No instance is ever kept there, whoever vouches for it."""
    return bool(found.get("holds_centered")) or found["kind"] in ("reference", "fork")


def what_they_said(args: argparse.Namespace, found: dict) -> dict[str, str]:
    """The names and the one choice, as they said them, or the usual for each
    they said nothing of. In a repository of their own that holds nothing
    else, and that they gave another name than Centered's, the system is
    called after it. The summary stays empty: they are asked later."""
    named = found["renamed"] and not (found.get("others") or is_centered(found) or args.new_folder
                                      or "system_name" in (args.usual or []))
    return {"called": one_line(args.called) or "", "full_name": one_line(args.full_name) or "",
            "system_name": one_line(args.system_name) or (as_written(found["name"]) if named else SYSTEM_NAME),
            "assistant_name": one_line(args.agent_name) or AGENT_NAME, "telemetry": args.telemetry or ""}


# What is said of one repository alone: that it is private, and that Centered goes there.
OF_THIS_ONE = ("attested", "here")


def options_so_far(args: argparse.Namespace, leaving: bool = False) -> str:
    """The options that hold everything they have said so far, for the next
    run of "ask" and then for "start". With leaving, they may go on in another
    repository: what they said of this one alone is left out."""
    words = [f"--{name.replace('_', '-')}" for name in
             ("accepted", *(() if leaving else OF_THIS_ONE), "own_computer", "fresh", "new_folder", "no_name")
             if getattr(args, name)]
    for option, given in (("--called", args.called), ("--full-name", args.full_name),
                          ("--system-name", args.system_name), ("--assistant-name", args.agent_name),
                          ("--telemetry", args.telemetry), ("--time-zone", zone_name(args.time_zone))):
        words += [option, one_line(given)] if one_line(given) else []
    return shlex.join(words)


def privacy_of(found: dict, attested: bool) -> str | None:
    """How it is known that this place is private, or None when it is not known."""
    privacy = {"local-only": "local", "private": "checked"}.get(found["kind"])
    if privacy is None and found["kind"] == "unknown" and attested:
        privacy = "attested"
    return privacy


def cannot_begin(found: dict) -> tuple[int, str] | None:
    """Why nothing is said or asked here, with the exit code "start" gives for
    it, or None where nothing stands in the way."""
    if found.get("set_up_before"):
        return 1, SET_UP_BEFORE
    if found.get("other_manifest"):
        return 5, OTHER_MANIFEST
    if found.get("git_refuses"):
        return 4, GIT_REFUSES
    return None


# What is asked about, of the folder or repository the person began in. Anywhere else that is not the place, nothing is
# asked: the instance goes in a new folder.
ASKED_ABOUT = ("unseen", "shared", "beside", "theirs")


def why_not_here(found: dict, args: argparse.Namespace) -> str | None:
    """Why this is not yet the place for what the person tells, or None where
    it is: a folder with nothing else of theirs that is in no repository or in
    one kept nowhere else, or a private repository of their own that holds
    nothing else, or that they chose all the same. One that an organization
    owns is not taken for their own unasked, and a folder of their notes only
    once they have said so, on their own computer."""
    if is_centered(found):
        return "centered"
    if found["kind"] == "local-only":
        top, theirs = Path(found["copy"]).parent, bool(found.get("others"))
        if service_of(top, bare=not theirs) is not None or theirs and not_taken_on(top, args.copy.resolve(), found["git"]):
            return "nowhere"
        return None if args.here or not theirs else "theirs" if args.own_computer else "nowhere"
    if found["kind"] == "public":
        return "public"
    if privacy_of(found, args.attested) is None:
        return "unseen"
    if args.here:
        return None
    return "shared" if found.get("organization") else "beside" if found.get("others") else None


# Looking for records the person has already: the one file that marks an instance, and nothing else.
# Folders of a home folder that a Mac may ask the person about before an app looks inside. No instance goes in one.
A_MAC_ASKS = {"Desktop", "Documents", "Downloads", "Library", "Movies", "Music", "Pictures"}
THEIR_REPOSITORIES = (
    "query($endCursor: String) { viewer { repositories(first: 100, after: $endCursor, ownerAffiliations: OWNER, "
    "orderBy: {field: PUSHED_AT, direction: DESC}) { nodes { nameWithOwner object(expression: "
    "\"HEAD:.centered/manifest.json\") { __typename } } pageInfo { hasNextPage endCursor } } } }")


def inside(folder: Path, but: set[str] | None = None) -> list[Path]:
    """The folders just inside one. A hidden one is left out, and so is a link,
    which may lead to a place that a service or a network looks after."""
    try:
        with os.scandir(folder) as held:
            return [Path(each.path) for each in held if not each.name.startswith(".")
                    and each.name not in (but or ()) and each.is_dir(follow_symlinks=False)]
    except (OSError, RuntimeError):
        return []


def used_last(copy: Path) -> int:
    """When something was last saved in an instance, as git counts it."""
    when = git(copy, "log", "-1", "--format=%ct")[1]
    return int(when) if when.isdigit() else 0


def on_this_computer(top: Path) -> list[Path]:
    """Each set-up instance in a folder just inside the home folder, or just
    inside the one they are in where that is no repository, the one used
    last first. Nothing deeper is looked at."""
    near = [] if (top / ".git").exists() or top == Path.home().resolve() else inside(top)
    places = [*near, *inside(Path.home(), A_MAC_ASKS)]
    return sorted((folder / HIDDEN for folder in dict.fromkeys(places) if all(signs(folder / HIDDEN))),
                  key=used_last, reverse=True)


def on_their_github(top: Path) -> list[str] | None:
    """Each repository the person owns on GitHub that holds an instance, as
    OWNER/NAME, the one changed last first. It is one question to GitHub, and
    asks of each only whether that one file is in it. None where nobody is
    signed in with gh, or GitHub did not answer."""
    code, out, _ = ask_gh(top, "api", "graphql", "--paginate", "-f", f"query={THEIR_REPOSITORIES}", "--jq",
                          ".data.viewer.repositories.nodes[] | select(.object) | .nameWithOwner")
    return [line for line in out.split() if line.count("/") == 1] if code == 0 else None


def where_theirs_are(root: Path, found: dict, offline: bool = False) -> tuple[list[dict], bool]:
    """Where the person's records are already, if anywhere: in this folder,
    where this folder is kept, in another folder of this computer, or on
    their GitHub. The first of these that has any is the answer. Then whether
    GitHub could be looked at."""
    if found["set_up"]:
        return [{"where": "here", "copy": root}], True
    if found.get("set_up_there"):
        return [{"where": "on_github", "repository": ""}], True
    near = on_this_computer(root.parent)
    if near or offline:
        return [{"where": "this_computer", "copy": copy} for copy in near], True
    there = on_their_github(root.parent)
    return [{"where": "on_github", "repository": name} for name in there or []], there is not None


def line_of(page: dict, name: str) -> str:
    """One line of the hand-over, by its name."""
    return next(line["say"] for line in page["hand_over"]["lines"] if line["name"] == name)


def the_offer(page: dict, own: bool, system: str) -> str:
    """The offer of a home on GitHub as the hand-over has it, with its question by itself."""
    offer = filled(line_of(page, "offer_on_their_computer" if own else "offer_in_a_chat"), {"{system_name}": system})
    return f"{offer}\n\n{line_of(page, 'question')}"


NUMBERS = ("none", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine")


def say_found(page: dict, theirs: list[dict], found: dict, own: bool, aside: Path | None = None,
              new: bool = False) -> dict:
    """What to say and do where the person has records already. With aside, an
    instance begun afresh here was put there; with new, theirs went into a new
    folder."""
    part, one = page["found"], theirs[0]
    if len(theirs) > 1:
        names = [each["repository"].split("/")[1] if "repository" in each else each["copy"].parent.name for each in theirs]
        if len(set(names)) < len(names):  # two folders of one name: each by its path
            names = [each.get("repository") or str(each["copy"].parent) for each in theirs]
        runs = [f"Run join {each['repository']}, and say what it prints." if "repository" in each else
                f"Run find --folder {shlex.quote(str(each['copy'].parent))}, and say what it prints." for each in theirs]
        which = part["which"]
        replies = [*({"they": which["one_of_them"].replace("{name}", name), "do": do} for name, do in zip(names, runs)),
                   {"they": which["not_sure"], "do": runs[0]}, *part["replies"]]
        return {"step": "which", "say": filled(which["say"], {
                    "{how_many}": NUMBERS[len(names)] if len(names) < len(NUMBERS) else str(len(names)),
                    "{names}": listed([f'"{name}"' for name in names])}),
                "do": which["do"], "replies": replies}
    if one["where"] == "on_github":
        return {"step": "found", "where": "on_github", "repository": one["repository"] or found["name"],
                "do": filled(part["on_github"]["do"], {"{join}": f"join {one['repository']}".strip()})}
    copy = one["copy"]
    step = {"step": "found", "where": one["where"], "copy": str(copy)}
    if one["where"] == "here" and (is_centered(found) or found["kind"] == "public"):
        return {**step, "kind": found["kind"], "why": found["why"], "do": part["here_and_not_private"]["do"]}
    fills = {"{called}": one_line(read_settings(copy).get("called")) or "", "{folder}": copy.parent.name,
             "{kept_aside}": str(aside)}
    words = part[one["where"]]
    say, do, replies = filled(words["say"], fills), [words["do"]], []
    if one["where"] == "here" and not found["remote"]:  # its home is still to come, and the offer is part of this
        system = one_line(read_settings(copy).get("system_name")) or SYSTEM_NAME
        say, do = f"{say}\n\n{the_offer(page, own, system)}", [part["here_without_a_home"]["do"]]
        replies = page["home"]["offer"]["replies"]
    elif one["where"] == "this_computer":
        replies = part["replies"]
    step.update({"folder": str(copy.parent)} if one["where"] != "here" else {}, say=say)
    if new or one["where"] == "this_computer":
        step["say_if_you_cannot"] = filled(words["say_if_you_cannot"], fills)
        do.append(part["outside"])
    do += [filled(part["github"]["kept_aside"], fills)] if aside else []
    return {**step, "do": " ".join(do), **({"replies": replies} if replies else {})}


def place_step(page: dict, found: dict, state: str, args: argparse.Namespace) -> dict:
    """What to ask about the place the person began in, in the page's
    words, and what each reply settles. What they said of the repository here
    goes with a reply that stays here, and with no other: another one is
    looked at afresh."""
    part = page["place"]
    own, fills = part[state], {"{name}": found["name"] or Path(found["copy"]).parent.name}
    replies = [*own["replies"], *part["any_reply"]]
    if args.unclear:
        # The second wording is the last: every reply to it ends the asking.
        said = {"say": own["again"]}
        replies = [*(reply for reply in replies if reply.get("add") != "--unclear"), part["after_again"]]
    else:
        said = {key: own[key] for key in ("before", "say") if key in own}
    stays = "".join(f"--{name} " for name in OF_THIS_ONE if getattr(args, name))
    return {"place": state, **{key: filled(text, fills) for key, text in said.items()},
            "replies": [{key: filled(f"{stays}{text}" if key == "add" and text != "--new-folder" else text, fills)
                         for key, text in reply.items()} for reply in replies],
            "if_asked": own.get("if_asked", part["if_asked"])}


# What the other actions take, as argparse names each. hand-over and home refuse these, and never pass one over.
NAMES_OF = {"agent_name": "assistant-name"}


def not_taken(args: argparse.Namespace, *takes: str) -> list[str]:
    """Each option that was given and that this action does not take."""
    return [f"--{NAMES_OF.get(name, name.replace('_', '-'))}" for name, given in vars(args).items()
            if name not in ("action", "setting", "copy", *takes) and given not in (None, False)]


# The facts hand-over goes by, each with what it may be. The page's lines are
# said under these, and under nothing else.
FACTS = {
    "has_name": (True, False), "after_repository": (True, False), "full_name": (True, False), "telemetry": ("on", "off"),
    "own_records": (True, False), "kept": (True, False), "own_things": (True, False),
    "new_pages": ("two", "one", "none"), "in_step": (True, False), "new_folder": (True, False),
    "own_computer": (True, False), "where": ("here", "github", "waiting", "stays", "elsewhere"),
    "saved": (True, False), "commands": (True, False),
}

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


def few_words(value: str | None, what: str) -> tuple[str | None, str | None]:
    """A few words given for the hand-over, as they will stand inside one of
    its sentences, or why they cannot: one line of 60 letters at most, with
    no quotation mark, no exclamation mark, and nothing at its end."""
    words = one_line(value)
    if not words:
        return None, f"{what} is empty"
    if len(words) > 60 or re.search(r'["\u201c\u201d!]', words) or words[-1] in ".,;:?":
        return None, (f"{what} has to be a few plain words: one line of 60 letters at most, with no quotation "
                      "mark, no exclamation mark and nothing at its end")
    if from_their_side(words):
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
        if holds(line["when"], facts):
            paragraphs.setdefault(int(line["paragraph"]), []).append(filled(line["say"], fills))
            said.append(line["name"])
    return "\n\n".join(" ".join(paragraphs[number]) for number in sorted(paragraphs)), said


NO_LOOK = "records/personhood/questions/a-look-every-night.md"  # kept where they refused the nightly look, as system-checkup says


def to_the_end(page: dict, root: Path, nightly: bool, own: bool, first: list[str], do: str, talk: bool = True) -> dict:
    """The last message of setup, after what comes first in it. The nightly look
    is spoken of only where one can be made, the settings have no word on it yet,
    and they have not refused it before. Records that are only in one chat are reached by no such look. The task
    for it is made right after those words, and the rest is said then, so it stands by itself. Without talk, how
    to go on was said before."""
    last, settings = page["last"], read_settings(root)
    theirs = [one_line(settings.get(key)) or "" for key in NAMES]
    friend = last["friend"]["where_sam_is_theirs" if any(re.search(r"(?i)\bsam\b", name) for name in theirs) else "usual"]
    goes_on = [filled(last["talk"], {"{called}": one_line(settings.get("called")) or "", "{friend}": friend})] if talk else []
    reached = own or keeping().kept_at(root.parent)[0]
    if not nightly or not reached or settings.get("checkup") or (root / NO_LOOK).is_file():
        return {"say": "\n\n".join([*first, *goes_on]), "do": do}
    return {"say": "\n\n".join([*first, last["nightly"]]), "do": f"{do} {last['do']}",
            **({"say_then": goes_on[0]} if goes_on else {}), "say_if_refused": "\n\n".join([last["refused"], *goes_on])}


def hand_over(root: Path, args: argparse.Namespace) -> int:
    """Print the hand-over, word for word from the page, and where no offer is part
    of it, the last message with it. Writes nothing."""
    def refuse(why: str, code: int = 2) -> int:
        print(f"{why} Nothing was printed to say.", file=sys.stderr)
        return code

    page = read_interview()
    if page is None:
        return refuse(f"assets/{INTERVIEW.name} could not be read beside this script.", 3)
    part = page["hand_over"]
    if args.setting:
        return refuse(f"hand-over takes no words by themselves, and was given {' '.join(args.setting)!r}: each "
                      "thing kept has a --kept of its own.")
    others_own = not_taken(args, "kept", "own_computer", "nightly", "no_github")
    if others_own:
        return refuse(f"hand-over was given {listed(others_own)}, which another action takes and this one does "
                      "not: run it again without.")
    if not all(signs(root)):
        return refuse("This instance is not set up yet.")
    kept, problems = [], []
    for given in args.kept or []:
        words, problem = few_words(given, "--kept")
        problems += [problem] if problem else []
        kept += [words] if words else []
    if problems:
        return refuse("; ".join(dict.fromkeys(problems)) + ".")
    if kept and not changed_since_setup(root):
        return refuse("Nothing under records/ has changed since setup, so nothing is kept yet. Keep it first, as "
                      "everyday-capture says, and then run hand-over again.")
    settings, found = read_settings(root), look(root, here_only=True)
    names = {key: one_line(settings.get(key)) or "" for key in NAMES}
    system = names["system_name"] or SYSTEM_NAME
    pages, service = kept_for(root, "pages").split(), kept_for(root, "instep")
    own_things, records = kept_for(root, "ownthings") == "true", kept_for(root, "ownrecords")
    # Saved is both files in the last commit, as they are: a settings page that a rule of the person's own
    # keeps out of git is in no commit, and git reports nothing waiting for it.
    committed = all(git(root, "rev-parse", "--verify", "--quiet", f"HEAD:./{name}")[0] == 0
                    for name in ("manifest.json", "settings.md")) \
        and not git(root, "status", "--porcelain", "--", "manifest.json", "settings.md")[1]
    facts = {
        "has_name": bool(names["called"]),
        "after_repository": found["renamed"] and not own_things and system == as_written(found["name"]),
        "full_name": bool(names["full_name"]),
        "telemetry": "on" if settings.get("telemetry") == "on" else "off",
        "own_records": records.isdigit() and int(records) > 0,
        "kept": bool(kept),
        "own_things": own_things and kept_for(root, "takenon") != "true",
        "new_pages": ("none", "one", "two")[len(pages)],
        "in_step": bool(service),
        "new_folder": kept_for(root, "newfolder") == "true",
        "own_computer": on_their_computer(root, args),
        "where": ("github" if committed and all_sent(root) else "waiting") if found["github"]
        else "elsewhere" if found["remote"] else "stays" if args.no_github else "here",
        "saved": committed,
        "commands": True,
    }
    fills = {"{called}": names["called"], "{full_name}": names["full_name"], "{system_name}": system,
             "{assistant_name}": names["assistant_name"] or AGENT_NAME, "{kept}": listed(kept) if kept else "",
             "{folder}": root.parent.name, "{repository}": found["name"] or "",
             "{page}": "".join(pages[:1]), "{service}": service}
    say, said = say_hand_over(part, facts, fills)
    if facts["where"] == "here":
        offer = page["home"]["offer"]
        words = {"say": say, "do": part["do"], "replies": offer["replies"], "if_asked": page["home"]["if_asked"]}
    else:
        anywhere = [filled(page["last"]["anywhere"], fills)] if facts["where"] == "github" else []
        words = to_the_end(page, root, args.nightly, facts["own_computer"], [say, *anywhere], part["do_to_the_end"])
    show_next({**words, "lines": said, "went_by": facts}, facts["own_computer"], " --nightly" * args.nightly)
    return 0


# Signing in to GitHub, on the person's own computer, with GitHub's own program. It gives a code, which they type on
# GitHub's page, and waits for that by itself.
SIGN_IN = ["gh", "auth", "login", "--hostname", "github.com", "--git-protocol", "https", "--web"]
A_CODE = re.compile(r"\b[0-9A-Z]{4}-[0-9A-Z]{4}\b")
RAN_OUT = re.compile(r"(?i)denied|expired|timed out|deadline")
ENDED = re.compile(rf"(?i)failed to|error|{RAN_OUT.pattern[4:]}")
PATIENCE = 20  # the seconds they are given, once they say that it is done, for GitHub to tell the program so
LATELY = 3600  # a code from longer ago than this is not spoken of any more


def sign_in_notes() -> Path:
    """The folder where the program's words are kept while it waits: each
    account on this machine has one of its own, which nobody else can open."""
    who = os.getuid() if hasattr(os, "getuid") else re.sub(r"\W+", "-", os.environ.get("USERNAME", "me"))
    return Path(tempfile.gettempdir()) / f"centered-sign-in-{who}"


def signed_in(top: Path) -> bool:
    """Whether somebody is signed in to GitHub here with gh, GitHub's own program."""
    return ask_gh(top, "auth", "status", "--hostname", "github.com")[0] == 0


def still_there(pid: str) -> bool:
    """Whether a program that was left waiting is still there. True where this cannot be told."""
    if not pid.isdigit() or os.name == "nt":  # there, asking in this way would end it
        return True
    try:
        os.kill(int(pid), 0)
    except ProcessLookupError:
        return False
    except OSError:
        pass
    return True


def begin_to_sign_in() -> tuple[str | None, str]:
    """Have gh begin, and leave it waiting: the code to type, or None, and what was said where there is none."""
    notes = sign_in_notes()
    try:
        shutil.rmtree(notes, ignore_errors=True)
        notes.mkdir(mode=0o700)
        apart = {"start_new_session": True} if os.name != "nt" else {
            "creationflags": subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.CREATE_NO_WINDOW}
        with open(notes / "said", "wb") as said:
            waits = subprocess.Popen(SIGN_IN, cwd=notes, stdin=subprocess.DEVNULL, stdout=said, stderr=said,
                                     env={**os.environ, "GH_PROMPT_DISABLED": "1", "NO_COLOR": "1"}, **apart)
        (notes / "pid").write_text(str(waits.pid), encoding="utf-8")
        for _ in range(100):
            words = (notes / "said").read_text(encoding="utf-8", errors="replace")
            code = A_CODE.search(words)
            if code or waits.poll() is not None:
                break
            time.sleep(0.2)
    except OSError as error:
        return None, str(error)
    return (code.group() if code else None), one_line(words) or "gh said nothing"


def signing_in(top: Path, again: bool) -> tuple[str, str]:
    """Where signing in stands, by the name the page has for it, with the code
    to say where there is one: signed_in, and just_now where a code of ours did
    it. Git asks nobody for anything, and nothing of what is signed in with is
    read here."""
    if shutil.which("gh") is None:
        return "no_program", ""
    notes = sign_in_notes()

    def held(name: str) -> str:
        try:
            page = notes / name
            return page.read_text(encoding="utf-8", errors="replace") if time.time() - page.stat().st_mtime < LATELY else ""
        except OSError:
            return ""

    begun = bool(A_CODE.search(held("said")))
    until = time.time() + (PATIENCE if begun and not again else 0)
    while not (done := signed_in(top)) and time.time() < until and still_there(held("pid")) and not ENDED.search(held("said")):
        time.sleep(1)
    if done:
        shutil.rmtree(notes, ignore_errors=True)
        return ("just_now" if begun else "signed_in"), ""
    words = held("said")
    if begun and not again and not RAN_OUT.search(words):
        if not ENDED.search(words) and still_there(held("pid")):
            return "not_yet", ""
        shutil.rmtree(notes, ignore_errors=True)
        return "cannot_sign_in", one_line(words.partition("login/device")[2]) or "This app ended the program that waited for them."
    code, said = begin_to_sign_in()
    return ("new_code" if begun else "sign_in", code) if code else ("cannot_sign_in", said)


def say_signing_in(page: dict, stands: str, code: str, again: str, instead: str, home_is_there: bool = False) -> dict:
    """One step of signing in, in the page's words: what to run again once they
    have done their part, and what instead where they would rather not. Where
    it cannot go on, code is what was said about that."""
    part, fills = page["home"], {"{code}": code, "{again}": again, "{instead}": instead}
    replies = part["while_signing_in"]
    words = part["sign_in_again" if home_is_there and stands == "sign_in" else stands]
    return {**{key: filled(text, fills if key == "say" else {}) for key, text in words.items()},
            **({"why": code} if stands == "cannot_sign_in" else {}),
            "replies": steps([replies[0], replies[-1]] if stands == "no_program" else replies, fills)}


QUIETLY = {"GIT_ASKPASS": "", "SSH_ASKPASS": "", "GCM_INTERACTIVE": "false"}  # no window comes up to sign git in with


def let_git_in(top: Path, address: str) -> bool:
    """See that git can reach a repository of theirs on GitHub, and say whether it
    can. Where it cannot by itself, and gh is signed in, git goes by gh for
    GitHub from here on, in this one repository: nothing else on the computer
    is changed."""
    def reached() -> bool:
        return keeping().git(top, "ls-remote", address, "HEAD", check=False, timeout=30, told=QUIETLY).returncode == 0

    if reached():
        return True
    if not signed_in(top):
        return False
    helper = "credential.https://github.com.helper"
    git(top, "config", "--local", "--replace-all", helper, "")  # what git was told to ask for everywhere is left out here
    git(top, "config", "--local", "--add", helper, f"!{shlex.quote(shutil.which('gh') or 'gh')} auth git-credential")
    return reached()


def signed(root: Path) -> str:
    """How every commit this script makes in a set-up instance ends."""
    listed = json.loads((root / "manifest.json").read_text(encoding="utf-8")).get("skills", [])
    version = next((skill.get("version") for skill in listed if skill.get("name") == "centered-setup"), "unknown")
    return f"Skill: centered-setup {version}\n\n{keeping().names_line(root)}"


def save(root: Path, what: str, *paths: str) -> None:
    """One commit under "instance:" of these files, where any of them changed."""
    git(root, "add", "--", *paths)
    git(root, "commit", "-q", "--no-verify", "-m", f"instance: {what}\n\n{signed(root)}", "--", *paths)


def call_it(root: Path, system: str) -> None:
    """Bring the settings page in line with what they call the system now, in a commit of its own."""
    if write_setting(root, "system_name", system):
        save(root, f"call the system {system}", "settings.md")


OFFERED = "records/personhood/questions/a-home-on-github.md"


def keep_offer(root: Path, page: dict, state: str, said: str = "They said not now.") -> bool:
    """The offer of a home on GitHub, kept with its day among the questions, as
    system-checkup keeps one: paused after a not now, or where it cannot be done
    yet, and done once the home is there. Returns whether it had been put off
    before."""
    kept, before = root / OFFERED, (root / OFFERED).is_file()
    day = today(read_settings(root).get("time_zone"))
    if before:
        text = keeping().read_page(kept)
        if state == "paused":  # with its new day, in whatever way the one before was written
            text = re.sub(r"(?m)^asked:.*\n", "", text, count=1)
            state = f'paused\nasked: "{day}"'
        kept.write_text(re.sub(r"(?m)^state:.*$", f"state: {state}", text, count=1), encoding="utf-8")
    elif state == "paused":
        kept.parent.mkdir(parents=True, exist_ok=True)
        kept.write_text(f"---\nname: {page['home']['offer']['say']}\nstate: paused\nasked: \"{day}\"\n---\n\n"
                        f"{said}\n", encoding="utf-8")
    if before or state != "done":
        save(root, "the home on GitHub is there" if state == "done" else "a home on GitHub, not now", OFFERED)
    return before


def as_people_know_it(system: str, repository: str) -> str:
    """What a repository of theirs is called when it is spoken of: what they call
    the system, and its own name only where it has another one."""
    return system if spelled(system).lower() == repository.lower() else repository


def make_on_github(top: Path, name: str) -> tuple[str, str]:
    """Make a private repository of their own with gh: "made" and its OWNER/NAME,
    "taken" where they have one of that name that holds something, or "no" and
    what GitHub said. One that is private and empty is taken for one made before."""
    code, out, said = ask_gh(top, "repo", "create", name, "--private")
    made = on_github(out.split()[-1] if out.split() else None)
    if code == 0 and made:
        return "made", "/".join(made)
    if "already exists" not in said:
        return "no", said
    who = ask_gh(top, "api", "user", "--jq", ".login")[1]
    private = ask_gh(top, "api", f"repos/{who}/{name}", "--jq", ".private")[:2] == (0, "true")
    empty = private and ask_gh(top, "api", f"repos/{who}/{name}/commits")[0] != 0
    return ("made", f"{who}/{name}") if who and empty else ("taken", "")


def join_what_is_there(root: Path, called: str, shared: bool) -> tuple[str, str, bool]:
    """Bring what is in the repository there beside the instance, such as a README
    they ticked a box for: "" where that is done or nothing is there. A page that
    both had is theirs. "theirs" where it holds an instance already, "shared" with
    the names where more than one person saved something there and they have not
    said that it is right, "apart" where it holds other things and so does this
    folder, since an older page there could take the place of one here, and "joined" with what git said where it could not be
    done. Then whether it held more than a new repository may start with."""
    top = root.parent
    code, _, said = git(top, "fetch", "--quiet", called, f"+refs/heads/*:refs/remotes/{called}/*")
    if code != 0:
        return "joined", said, False
    main = re.search(r"(?m)^ref: refs/heads/(\S+)\s+HEAD$", git(top, "ls-remote", "--symref", called, "HEAD")[1])
    holds_theirs = kept_there(root, called, fetch=False)
    there = f"refs/remotes/{called}/{holds_theirs or main and main.group(1)}"
    if not (holds_theirs or main) or git(top, "merge-base", "HEAD", there)[0] == 0:
        return "", "", False  # nothing in it yet, or what is here began from it
    if holds_theirs:
        return "theirs", "", False
    held = bool({*git(top, "ls-tree", "--name-only", "--full-tree", there)[1].splitlines()} - NEW_REPOSITORY)
    # Their own name there may be another one than here, and the same one in other letters.
    people = {line.partition("\t")[2].lower(): line.partition("\t")[2] for line in git(top, "shortlog", "-sn", there)[1].splitlines()}
    people.pop(keeping().name_for_git(root).lower(), None)
    if len(people) > 1 and not shared:
        return "shared", listed([*people.values()]), held
    if held and keeping().new_beside(root):
        return "apart", "", held
    code, _, said = git(top, "merge", "--quiet", "--allow-unrelated-histories", "-X", "theirs", "-m",
                        f"instance: joined with what was here\n\n{signed(root)}", there)
    if code != 0:
        git(top, "merge", "--abort")
        if not held and keeping().IN_THE_WAY.search(said):
            return "", "", held  # a README there and one of theirs here: what sends it all joins the two, and theirs stands
        return "joined", said, held
    return "", "", held


UNTIL_NOW = "before-home"  # what git calls the place they chose before, while a home on GitHub is being settled


def say_kept(root: Path, privacy: str) -> None:
    """Where a home did not come about, the settings page says again how the place before was found."""
    if write_setting(root, "privacy", privacy):
        save(root, "kept where it was before", "settings.md")


def give_back(root: Path, called: str = "origin") -> bool:
    """Have the instance lead again to the place they chose before, where a home
    on GitHub did not come about, or the step was cut off. Whether there was one."""
    if git(root, "remote", "get-url", UNTIL_NOW)[0] != 0:
        return False
    git(root, "remote", "remove", "origin")
    return git(root, "remote", "rename", UNTIL_NOW, called)[0] == 0


def in_quotes(names: list[str]) -> str:
    """Things of theirs by their names, in one phrase: the first three, where there are more than four."""
    names = [f'"{name}"' for name in names]
    return listed(names if len(names) < 5 else [*names[:3], f"{len(names) - 3} more"])


def ask_first(part: dict, diary: list[str], again: str) -> dict:
    """What they are asked before anything of theirs goes along: a journal is asked about by its name, and otherwise
    whether all of it may go. With what to run once they have answered."""
    words = part["a_diary" if diary else "notes"]
    places = {"{again}": again, "{diary}": in_quotes([re.sub(r"(?i)\.(?:md|txt)$", "", Path(name).name) for name in diary])
              if diary else ""}
    return {"do": words["do"], "say": filled(words["say"], places), **({"diary": diary} if diary else {}),
            "replies": steps([*words["replies"], *part["after_either"]], places), "if_asked": part["if_asked"]}


def settle_there(page: dict, root: Path, theirs: str, args: argparse.Namespace, own: bool) -> int:
    """Have the instance lead to a repository on GitHub, and settle it there. A
    place somewhere else that they chose before stays theirs until everything
    has gone to the new one: whatever stands in the way, all of that is as it was."""
    top, script, address = root.parent, keeping(), f"https://github.com/{theirs}.git"
    called, leads = script.kept_at(top)
    if called and [script.place_of(each) for each in leads.values()] == [script.place_of(address)]:
        return settle(page, root, theirs, args, own)
    note, was = script.note_of(top), read_settings(root)
    noted = note.read_bytes() if note.is_file() else None
    if called:
        chosen = not any(on_github(each) for each in leads.values())
        done, _, said = git(top, "remote", *(("rename", called, UNTIL_NOW) if chosen else ("remove", called)))
        if done != 0:
            raise OSError(said)
    git(top, "remote", "add", "origin", address)
    keep_for(root, "home", theirs.lower())
    try:
        return settle(page, root, theirs, args, own)
    finally:
        if called and give_back(root, called):
            say_kept(root, was["privacy"]) if was.get("privacy") else None
            call_it(root, was["system_name"]) if was.get("system_name") else None
            note.write_bytes(noted) if noted is not None else note.unlink(missing_ok=True)


def settle(page: dict, root: Path, theirs: str, args: argparse.Namespace, own: bool) -> int:
    """Give the records their home: the repository is looked at before anything
    is sent, and everything goes there. Prints the last message, or what is
    still in the way, with exit code 4."""
    part, top = page["home"], root.parent
    script, address = keeping(), f"https://github.com/{theirs}.git"
    called = script.kept_at(top)[0]
    chosen = git(top, "remote", "get-url", UNTIL_NOW)[0] == 0

    def missing(what: str, **more) -> int:
        words, places = part["missing"][what], {"{repository}": theirs.split("/")[1]}
        if chosen and what != "not_found":  # it leads back to the one before, so what comes next names this one
            words = json.loads(re.sub(r"\bhome --yes(?! --fresh| now)", f"home --at {theirs}", json.dumps(words)))
        show_next({"step": "home", "part": "missing", "missing": what, "remote": f"github.com/{theirs}", **more,
                   **{key: filled(text, places) for key, text in words.items() if isinstance(text, str)},
                   **({"replies": steps(words["replies"], places)} if "replies" in words else {})}, own, " --nightly" * args.nightly)
        return 4

    if not let_git_in(top, address):  # it has another name, or is not one that this app may reach
        git(top, "remote", "remove", called)
        return missing("not_found")
    found = look(root)
    # What the settings page says was said of the place before, unless somebody looked at this one.
    vouched = read_settings(root).get("privacy") == "attested" and found.get("looked_at") is not False
    privacy = privacy_of(found, args.attested or vouched)
    if privacy is None or is_centered(found):
        script.note_looked_at(top, ())  # nothing is sent from here until a look finds it safe
        return missing("not_for_this" if is_centered(found) else "public" if found["kind"] == "public" else "unseen",
                       why=found["why"])
    if found.get("organization") and not args.here:
        return missing("shared", why="An organization owns it.")
    what, why, held = join_what_is_there(root, called, args.here)
    if what in ("theirs", "apart"):
        git(top, "remote", "remove", called)
    if what == "theirs":
        show_next(say_found(page, [{"where": "on_github", "repository": theirs}], found, own), own)
        return 0
    if what:
        return missing(what, why=why)
    # The name they gave it is the system's from now on, unless it was named for what it held before.
    system = one_line(read_settings(root).get("system_name")) or SYSTEM_NAME
    if not held and spelled(system).lower() not in ("", theirs.split("/")[1].lower()):
        system = as_written(theirs.split("/")[1])
        call_it(root, system)
    write_setting(root, "privacy", privacy)
    note_place(root, privacy)
    save(root, "kept somewhere new", "settings.md", *let_through(root))
    put_off = keep_offer(root, page, "done")
    told, until = kept_for(root, "told") == "true", time.monotonic() + 60
    keep_for(root, "settling", "true")  # until all of it is there, a later run goes on from here
    sent, problem = send_on(root, told)
    # A README that GitHub began, where theirs was in its way: theirs stands, and what was there says nothing to anybody.
    aside = [each["kept"] for each in (sent or {}).get("both_kept", ()) if not held and each["kept"].startswith("set-aside/")]
    if aside:
        git(root, "rm", "-q", "--", *aside)
        save(root, "only the page of their own", *aside)
        sent, problem = send_on(root, told)
    while sent and sent.get("still_to_go") and sent.get("pushed") and time.monotonic() < until:  # theirs go in rounds
        sent, problem = send_on(root, told)
    still = still_missing(root, {**look(root, here_only=True), "kind": found["kind"]})
    if still:
        return missing(still, sent=sent or problem)
    git(top, "remote", "remove", UNTIL_NOW) if chosen else None
    keep_for(root, "settling", "false")
    words = part["done"]
    say = filled(words["say_on_their_computer" if own else "say"], {"{home}": as_people_know_it(system, theirs.split("/")[1])})
    left, named = script.only_here(root), script.named_in(top)
    stays = [Path(name).name for name in left]
    if stays:  # what they said is to stay does so for as long as it has that name
        which = "only_in_this_chat" if not own else "only_here_named" if any(map(named.get, left)) else "only_here"
        say += f" {part[which + '_one' * (len(stays) == 1)]}".replace("{names}", in_quotes(stays))
    show({"step": "home", "part": "done", "repository": theirs, **({"only_here": stays} if len(stays) > 4 else {}),
          **to_the_end(page, root, args.nightly, own, [say, filled(page["last"]["anywhere"], {"{system_name}": system})],
                       words["do"], talk=not put_off)})
    return 0


def home(root: Path, args: argparse.Namespace) -> int:
    """The home on GitHub: print what comes next, from the page, and once they
    have given it a name, make it and send everything there."""
    def refuse(why: str, code: int = 2) -> int:
        print(f"{why} Nothing was printed to say.", file=sys.stderr)
        return code

    page = read_interview()
    if page is None:
        return refuse(f"assets/{INTERVIEW.name} could not be read beside this script.", 3)
    which = [f"--{name}" for name in ("yes", "name", "at", "later", "taken") if getattr(args, name) not in (None, False)]
    others_own = not_taken(args, "yes", "name", "at", "later", "taken", "told", "again", "fresh", "can_make",
                           "own_computer", "nightly", "attested", "here")
    if len(which) > 1 or others_own or args.setting:
        return refuse(f"home takes one step at a time, and was given {listed([*which, *others_own, *args.setting])}.")
    if not all(signs(root)):
        return refuse("This instance is not set up yet.")
    give_back(root)
    part, top, own = page["home"], root.parent, on_their_computer(root, args)
    system = one_line(read_settings(root).get("system_name")) or SYSTEM_NAME
    found = look(root, here_only=True)

    def step(name: str, **more) -> int:
        show_next({"step": "home", "part": name, **more}, own,
                  " --nightly" * args.nightly + " --can-make" * (args.can_make and name != "make"))
        return 0

    def say(name: str, **fills: str) -> int:
        """One part of the page as it stands there, with its places filled in."""
        places = {"{system_name}": system, **{f"{{{place}}}": given for place, given in fills.items()}}
        words = part[name] if isinstance(part[name], dict) else {"do": part[name]}
        return step(name, **{key: filled(text, places) for key, text in words.items() if isinstance(text, str)},
                    **({"fill": words["fill"]} if "fill" in words else {}),
                    **({"replies": steps(words["replies"], places), "if_asked": part["if_asked"]} if "replies" in words else {}))

    def theirs_to_make() -> int:
        name = as_a_repository(system)
        return say("yours_to_make", new=name, link=f"https://github.com/new?name={name}&visibility=private")

    stands = ""  # how it stands with signing in, where that was looked at

    def not_signed_in(again: str, once_more: bool = False) -> bool:
        """On their own computer: whether nobody is signed in to GitHub. Then the next step of that is printed."""
        nonlocal stands
        stands, code = signing_in(top, args.again)
        if stands in ("signed_in", "just_now"):
            return False
        words = say_signing_in(page, stands, code, again, "home --later", once_more)
        if stands == "cannot_sign_in" and not once_more:  # it ends here for now, as after a not now
            before = keep_offer(root, page, "paused", "They said yes. Signing in to GitHub did not work yet.")
            words.update(to_the_end(page, root, args.nightly and not before, own, [words["say"]], words["do"], talk=not before))
        step(stands, **words)
        return True

    there = "/".join(on_github(found["remote"]) or ())  # where it leads on GitHub so far, if anywhere
    # Some of theirs may still be on its way there, where a run was ended or had more to send than goes at once.
    under_way = (args.yes or args.at) and kept_for(root, "settling") == "true" and kept_for(root, "home") == there.lower()
    if there and is_there(root) and not under_way:
        address = f"https://github.com/{there}.git"
        if args.yes and own and not let_git_in(top, address):  # a sign-in ran out, or there is none yet on this computer
            if not_signed_in("home --yes", once_more=True):
                return 0
            let_git_in(top, address)
        return say("on_github")
    if not which:
        return say("elsewhere" if found["remote"] and not there else "offer")
    if args.later:
        if there and kept_for(root, "home") == there.lower():  # nothing went there, so they are only here, as before
            git(top, "remote", "remove", keeping().kept_at(top)[0])
            say_kept(root, "local")
            note_place(root, "local")
            found["remote"] = None
        before = keep_offer(root, page, "paused")
        keep_for(root, "told", "false")  # by the next yes other things may be there, so they are asked again
        if found["remote"]:
            send_on(root)
        words = part["later"]
        return step("later", **to_the_end(page, root, args.nightly and not before, own, [words["say"]], words["do"], talk=not before))
    if args.taken:
        return say("taken")
    if args.yes and cannot_send_yet():
        return say("cannot_send")
    if args.at:
        there = "/".join(on_github(args.at) or on_github(f"https://github.com/{args.at.strip().strip('/')}") or ())
        if not there:
            return refuse("--at takes OWNER/NAME, or the address the repository has on GitHub.")
    if args.told:
        keep_for(root, "told", "true")
    along = keeping().new_beside(root)  # things of theirs go with it, and none of them before they have said what stays
    # A journal is asked about by its name, whatever else they have answered: one they did not speak of, or that came since.
    # But not where there is no computer of theirs: what stays in a chat is gone when the chat is.
    diary, asked = keeping().diaries(along) if own else [], json.loads(kept_for(root, "asked") or "[]")
    if along and (kept_for(root, "told") != "true" or {*diary} - {*asked}) and not keeping().heard(root):
        keep_for(root, "told", "false")
        keep_for(root, "asked", json.dumps(sorted({*diary, *asked})))
        again = shlex.join(["home", which[0], *[each for each in (args.name, args.at) if each], *(
            f"--{name}" for name in ("fresh", "attested", "here") if getattr(args, name)), "--told"])
        return step("notes", **ask_first(part, diary, again))
    if args.at or args.yes and there and not args.fresh:  # it is there, or was begun before and did not get there yet
        if own and not let_git_in(top, f"https://github.com/{there}.git") and not_signed_in(f"home --at {there}"):
            return 0
        return settle_there(page, root, there, args, own)
    if own and not_signed_in("home --yes"):
        return 0
    if not own and not args.can_make and (shutil.which("gh") is None or not signed_in(top)):
        return theirs_to_make()
    if args.yes:
        theirs = [] if args.fresh or kept_for(root, "anew") == "true" else on_their_github(top) or []
        if theirs and (len(theirs) > 1 or not changed_since_setup(root)):  # nothing was told here that would be left behind
            words = say_found(page, [{"where": "on_github", "repository": name} for name in theirs], found, own)
            if "replies" in words:  # a new one is the one they have here
                words["replies"][-1] = page["found"]["a_new_one_from_home"]
            show_next(words, own, " --nightly" * args.nightly + " --can-make" * args.can_make)
            return 0
        if theirs:
            return say("already", repository=theirs[0].split("/")[1], join=f"join {theirs[0]}")
        if system == SYSTEM_NAME:  # a name of their own is not asked about again
            words, places = part["name"], {"{system_name}": system}
            opening = words["signed_in" if stands == "just_now" else "great"]
            return step("name", say=f"{opening} {filled(words['say'], places)}", do=words["do"],
                        replies=steps(words["replies"], places))
    system = one_line(args.name) or system
    name = as_a_repository(system)
    if args.can_make:
        call_it(root, system)
        return say("make", new=name)
    made, what = make_on_github(top, name)
    if made == "made":
        call_it(root, system)
        return settle_there(page, root, what, args, own)
    if made == "taken":
        system = as_people_know_it(system, name)
        return say("taken")
    return theirs_to_make()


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
    return None if all_sent(root) and is_there(root) and not keeping().new_beside(root) else "sent"


def ask(root: Path, args: argparse.Namespace) -> int:
    """Print the next step of setup: what to say to the person now, and what
    each reply settles. Writes nothing."""
    page = read_interview()
    if page is None:
        print(f"assets/{INTERVIEW.name} could not be read beside this script. Nothing was written.", file=sys.stderr)
        return 3
    problem = cannot_be_so(args)
    if problem:
        print(f"{problem} Nothing was written.", file=sys.stderr)
        return 2
    found = look(root)
    stop = cannot_begin(found)
    if stop:
        code, why = stop
        show({"step": "stop", "why_not": why, **found})
        print(f"{why} Nothing was written.", file=sys.stderr)
        return code
    before = {}
    if found["set_up"] or found.get("set_up_there") or not args.fresh:
        theirs, looked = where_theirs_are(root, found)
        if theirs:
            own = on_their_computer(root, args)
            show_next(say_found(page, theirs, found, own), own)
            return 0
        before, args.fresh = {} if looked else {"before": page["terms"]["look_first"]}, True
    if not args.accepted:
        terms = page["terms"]
        if args.unclear:
            say, replies = terms["again"], terms["replies_again"]
        else:
            parts = ("say", "ways_in_when_trying") if found["trying"] else ("welcome", "say", "ways_in")
            say, replies = "\n\n".join(terms[part] for part in parts), terms["replies"]
        show_next({"step": "terms", **before, "say": say, "replies": replies, "so_far": options_so_far(args)}, args.own_computer)
        return 0
    if not one_line(args.called) and not args.no_name:
        question = page["question"]
        show_next({"step": "question", "question": question["name"], **before, "say": question["again" if args.unclear else "say"],
                   "replies": question["replies_again" if args.unclear else "replies"], "own_words": question["own_words"],
                   "if_asked": question["if_asked"], "so_far": options_so_far(args)}, args.own_computer)
        return 0
    state = None if args.new_folder else why_not_here(found, args)
    if state in ASKED_ABOUT:
        step = place_step(page, found, state, args)
        if before:
            step["before"] = " ".join([before["before"], step.get("before", "")]).strip()
        show_next({"step": "place", **step, "so_far": options_so_far(args, leaving=True)}, args.own_computer)
        return 0
    args.new_folder = args.new_folder or bool(state)
    show_next({"step": "ready", **before, "do": page["ready"], "start": options_so_far(args, leaving=args.new_folder)},
              args.own_computer)
    return 0


def cannot_be_so(args: argparse.Namespace) -> str | None:
    """What was given to ask or start that cannot be gone by, if anything."""
    if one_line(args.called) and args.no_name:
        return "--called and --no-name do not go together."
    if args.updates == "off":
        return f"{WITH_CENTERED} Leave --updates out."
    return None


def named_folder(what: str, top: Path) -> list[Path]:
    """The instance in a folder they named, by its path or by its name: in the
    home folder or beside the one they are in, or one folder further in. They
    named it, so here the folders that a Mac asks about are looked into too."""
    wanted = Path(what.strip().strip("\"'")).expanduser()
    near = [folder for base in (top, top.parent, Path.home()) for folder in (base, *inside(base))]
    places = [wanted] if wanted.is_absolute() else [
        *(folder / wanted for folder in near),
        *(each for folder in near for each in inside(folder) if each.name.lower() == str(wanted).lower())]
    copies = [find_root(place.resolve()) for place in dict.fromkeys(places) if os.path.isdir(place)]
    return [copy for copy in dict.fromkeys(copies) if copy and all(signs(copy))]


def named_repository(what: str, top: Path) -> list[str]:
    """The repository they named, as OWNER/NAME, where it is on GitHub and holds
    an instance: one of their own by its name alone, or any by its address."""
    what = what.strip().strip("\"'").strip("/")
    there = on_github(what) or on_github(f"https://github.com/{what}")
    if not there:
        code, who, _ = ask_gh(top, "api", "user", "--jq", ".login")
        there = (who, as_a_repository(what)) if code == 0 and who else None
    name = "/".join(there) if there else ""
    held = there and ask_gh(top, "api", f"repos/{name}/contents/{HIDDEN}/manifest.json", "--jq", ".name")[0] == 0
    return [name] if held else []


def find(root: Path, args: argparse.Namespace) -> int:
    """Look for the records the person says they have, and print what to say:
    that they were found, or the next turn in looking together. Writes nothing."""
    page = read_interview()
    wrong = not_taken(args, "offline", "folder", "repository", "without_github", "again", "own_computer")
    if page is None or wrong:
        print(f"find was given {listed(wrong)}, which another action takes." if wrong else
              f"assets/{INTERVIEW.name} could not be read beside this script.", file=sys.stderr)
        return 2 if wrong else 3
    part, top, own = page["looking"], root.parent, on_their_computer(root, args)
    found = look(root, here_only=args.offline)
    stop = cannot_begin(found)
    if stop:
        show({"step": "stop", "why_not": stop[1], **found})
        return stop[0]
    named = [{"where": "this_computer", "copy": copy} for copy in (named_folder(args.folder, top) if args.folder else [])] \
        + [{"where": "on_github", "repository": name} for name in (named_repository(args.repository, top) if args.repository else [])]
    theirs, looked, stands = named or where_theirs_are(root, found, offline=True)[0], True, ""
    if not theirs and not args.offline:
        if own and not args.without_github and args.folder is None and args.repository is None:
            stands, code = signing_in(top, args.again)
            if stands not in ("signed_in", "just_now"):
                words = say_signing_in(page, stands, code, "find", "find --without-github")
                if stands in part:  # the first words on it are this turn's own
                    words.update({key: filled(text, {"{code}": code}) for key, text in part[stands].items() if key == "say"})
                show_next({"step": "looking", "turn": stands, **words}, own)
                return 0
        theirs, looked = where_theirs_are(root, found)
    if theirs:
        show_next(say_found(page, theirs, found, own), own)
        return 0
    if args.offline:
        show({"step": "none"})
        return 0
    if args.repository is not None or args.folder is not None and not looked:
        turn, say = "last", "say"
    elif args.folder is not None or not own:
        turn, say = "home", "say" if args.folder is not None else "say_in_a_chat" if looked else "say_in_a_chat_without_github"
    else:
        turn = "folder"
        say = "say_after_signing_in" if stands == "just_now" else "say_without_github" if args.without_github else "say"
    words = filled(part[turn][say], {"{folder}": top.name})
    replies = part[turn]["replies"] if looked or turn != "home" else part[turn]["replies_without_github"]
    show_next({"step": "looking", "turn": turn, "say": f"{part['not_there']} {words}" if args.folder or args.repository else words,
               "do": part["do"], "replies": replies}, own)
    return 0


def clear_the_try(root: Path) -> dict[Path, bytes]:
    """Take out what was placed here for looking round, none of which is a record
    of theirs, and hand it back in case it has to be put there again."""
    samples, _ = sort_records(root)
    lent = {root / name: (root / name).read_bytes() for name in (*samples, TRYING) if (root / name).is_file()}
    sort_records(root, clear=True)
    (root / TRYING).unlink(missing_ok=True)
    return lent


def put_back(lent: dict[Path, bytes]) -> None:
    for page, was in lent.items():
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_bytes(was)


def brought(root: Path, args: argparse.Namespace, kind: dict, where: str, **more) -> int:
    """Print what to say once an instance is here as the other place left it."""
    if args.own_computer:
        keep_for(root, "owncomputer", "true")
    found = {**look(root, here_only=True), "kind": kind["kind"], "why": kind["why"]}
    if privacy_of(found, False) and read_settings(root).get("privacy") != "local":
        note_place(root, privacy_of(found, False))
    page = read_interview() or {}
    own = on_their_computer(root, args)
    if is_centered(found) or found["kind"] == "public":
        where, more = "here", {}
    said = say_found(page, [{"where": where, "copy": root}], found, own, **more) if page else {}
    show_next({**found, **said, **({"joined": kind["set_up_there"]} if kind.get("set_up_there") else {})}, own)
    return 0


def join(root: Path, args: argparse.Namespace) -> int:
    """Bring the instance that is kept elsewhere here, as it is."""
    found, named = look(root), " ".join(args.setting)
    stop = cannot_begin(found)
    if stop:
        print(f"{stop[1]} Nothing was changed.", file=sys.stderr)
        return stop[0]
    if named:
        return join_from_github(root, args, found, named)
    if found["set_up"]:
        print("This instance is already set up. Nothing was changed.", file=sys.stderr)
        return 1
    if not found.get("set_up_there"):
        print("No set-up instance was found where this folder is kept, so there is nothing to bring here. "
              "Nothing was changed.", file=sys.stderr)
        return 2
    lent = clear_the_try(root)
    # Only ever forwards: a folder that holds anything the instance did not begin from is left as it is.
    ref = f"{keeping().kept_at(root.parent)[0]}/{found['set_up_there']}"
    code, _, _ = git(root, "-c", "merge.autoStash=false", "merge", "--quiet", "--ff-only", ref)
    if code != 0 or not all(signs(root)):
        put_back(lent)
        print(f"{NOT_FROM_HERE} Nothing was changed.", file=sys.stderr)
        return 5
    return brought(root, args, found, "github" if found["github"] else "here")


def has_it_alone(root: Path) -> bool:
    """Whether an instance begun afresh has its folder to itself: nothing beside
    it but what setup wrote, and that as setup left it."""
    top, page = root.parent, root.parent / "AGENTS.md"
    ours = page.is_file() and b"<!-- Centered writes this page" in page.read_bytes()
    made = kept_for(root, "commit")
    return others(top) == int(ours) and bool(made) \
        and git(top, "diff", "--quiet", made, "--", ".", f":(exclude){HIDDEN}")[0] == 0


def join_from_github(root: Path, args: argparse.Namespace, found: dict, named: str) -> int:
    """Bring an instance from a repository on GitHub: into the folder they are in
    where that holds nothing of theirs, or only an instance begun afresh that
    has no home yet, and otherwise into a new folder in the home folder, called
    what the repository is called. The one begun afresh gives way either way, and
    nothing else in its folder is touched. Where it cannot be done, all is as it was."""
    def not_brought() -> int:
        part = (read_interview() or {"found": {"not_brought": {}}})["found"]["not_brought"]
        show_next({"step": "found", "where": "not_brought", "repository": "/".join(there),
                   **{key: filled(text, {"{repository}": there[1]}) for key, text in part.items()}}, args.own_computer)
        return 4

    top, there = root.parent, on_github(named) or on_github(f"https://github.com/{named.strip('/')}")
    if not there:
        print(f"{named!r} is not OWNER/NAME, or the address of a repository on GitHub. Nothing was changed.", file=sys.stderr)
        return 2
    begun = git(top, "rev-parse", "--verify", "--quiet", "HEAD")[0] == 0 and found["git"]
    afresh = found["set_up"] and not found["remote"]
    here = found["kind"] == "local-only" and service_of(top, bare=True) is None and (
        has_it_alone(root) if afresh else not begun and not found.get("others"))
    try:
        folder = top if here else new_folder(there[1])
        was_there = folder.exists()
        folder.mkdir(parents=True, exist_ok=True)
    except OSError:  # an app may let nothing be written outside the folder they opened
        return not_brought()
    copy, address, made = folder / HIDDEN, f"https://github.com/{'/'.join(there)}.git", not (folder / ".git").exists()
    aside = keeping().git_folder(top) / "centered-before" if afresh and (not here or changed_since_setup(root)) else None
    lent = clear_the_try(root) if here and not afresh else {}
    if aside:
        shutil.rmtree(aside, ignore_errors=True)
        shutil.copytree(root, aside)
    said = make_repository(folder) if made else ""
    git(folder, "remote", "add", "origin", address)
    let_git_in(folder, address)
    branch = None
    if not said and git(folder, "fetch", "--quiet", "origin")[0] == 0:
        branch = kept_there(copy, "origin", fetch=False)
    if not branch or git(folder, "checkout", "--quiet", "-B", branch, "--track", f"origin/{branch}")[0] != 0 or not all(signs(copy)):
        git(folder, "remote", "remove", "origin")
        for mine in (folder / ".git" if made else None, None if was_there else folder, aside):  # only what was made here goes
            shutil.rmtree(mine, ignore_errors=True) if mine else None
        put_back(lent)
        return not_brought()
    git(folder, "config", "--local", "--remove-section", "centered.setup")
    if afresh and not here:
        ends = signed(root)
        keep_for(root, "gaveway", "true")
        shutil.rmtree(root, ignore_errors=True)
        git(top, "commit", "-q", "--no-verify", "-m", f"instance: gone on with the one they had\n\n{ends}", "--", HIDDEN)
    keeping().give_identity(folder, keeping().name_for_git(copy))
    return brought(copy, args, look(copy), "github", aside=aside, new=not here)


def start(root: Path, args: argparse.Namespace) -> int:
    """Write the instance, and commit and send it."""
    def refuse(why: str, code: int, step: dict | None = None) -> int:
        if step:
            print(json.dumps(step, indent=2))
        print(why, file=sys.stderr)
        return code

    found = look(root)
    stop = None if args.new_folder else cannot_begin(found)
    if stop and stop[0] != 4:
        return refuse(f"{stop[1]} Nothing was changed.", stop[0])
    if not found["set_up"] and (shutil.which("git") is None or not found.get("git_refuses") and git(root, "--version")[0] != 0):
        return refuse(f"{NO_GIT} Nothing was written.", 6)
    if stop:
        return refuse(f"{stop[1]} Nothing was changed.", 4)
    if found.get("set_up_there") and not args.new_folder:
        return refuse(f"{SET_UP_THERE} Nothing was changed.", 1)
    zone = zone_name(args.time_zone) if args.time_zone or not args.own_computer else machine_zone() or ""
    if zone is None:
        return refuse(f"{args.time_zone!r} is not a time zone this machine knows. Give its name, such as Europe/London. "
                      "Nothing was written.", 2)
    if not args.accepted:
        return refuse(f"start needs --accepted: the person has not accepted {ACCEPTED_PAGE}. Nothing was written.", 2)
    if args.agreed_on:
        now = datetime.date.fromisoformat(today(args.time_zone))
        try:  # where no time zone is known, it may be tomorrow already where they are
            has_been = datetime.date.fromisoformat(args.agreed_on) <= now + datetime.timedelta(days=1)
        except ValueError:
            has_been = False
        if not has_been or len(args.agreed_on) != 10:
            return refuse("--agreed-on takes a day that has been, such as 2026-12-03. Nothing was written.", 2)
    problem = cannot_be_so(args)
    if problem:
        return refuse(f"{problem} Nothing was written.", 2)
    if not one_line(args.called) and not args.no_name:
        return refuse("start needs to know what to call them: --called, or --no-name where they would rather not say. Run "
                      "ask with what they have said: it asks, and then prints the options for start, to be given as they "
                      "are. Nothing was written.", 2)
    if found["set_up"] and not args.new_folder:
        return refuse("manifest.json already exists. Nothing was changed.", 1)
    said, began, own_things = what_they_said(args, found), None, bool(found.get("others"))
    # Their records were looked for. Where some are there, they said that they want a new one all the same, and home goes by it.
    anew = args.fresh and bool(where_theirs_are(root, found)[0])
    in_step = service_of(root.parent) if args.new_folder and own_things and found["kind"] == "local-only" else None
    if args.new_folder:  # what is private, and whose, is looked at there, and not in the one they began in
        began, root = root, new_folder(as_a_repository(said["system_name"])) / HIDDEN
        own_things, args.attested, args.here = bool(others(began.parent)), False, False
        root.parent.mkdir(parents=True, exist_ok=True)
        problem = make_repository(root.parent)
        if problem:
            shutil.rmtree(root.parent / ".git", ignore_errors=True)
            return refuse(f"Git does not work here: {one_line(problem)}. Nothing of theirs was written.", 4)
        found = look(root)
    if found.get("holds_centered"):
        return refuse(HOLDS_CENTERED, 5)
    why_not = why_not_here(found, args)
    if why_not == "nowhere":
        return refuse(f"{NOT_AMONG_THESE} Nothing was written.", 4, found)
    privacy = privacy_of(found, args.attested)
    if privacy is None:
        return refuse(f"{NOT_SAFE} Nothing was written.", 4, found)
    if why_not:
        return refuse(("An organization owns this repository, so other people may be able to open it." if why_not == "shared"
                       else "This folder already holds other things of the person's.")
                      + " Whether Centered goes here is theirs to say: run ask, which words it. Nothing was written.", 2)
    if not (root.parent / ".git").exists():
        if make_repository(root.parent):  # git does not work in this folder, as in one of another account's: a new one, then
            args.new_folder = True
            return start(root, args)
        found["git"] = True
    branch, taken_on = branch_here(root), bool(found.get("others")) and found["kind"] == "local-only"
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
    settings = SETTINGS_PAGE.format(updates_part=UPDATES_PART, telemetry=said["telemetry"], privacy=privacy,
                                    names=names_part(said), time_zone=zone)
    (root / "settings.md").write_text(re.sub(r"(?m)[ \t]+$", "", settings), encoding="utf-8")
    wrote = ["manifest.json", "settings.md"]
    tried = (root / TRYING).is_file()
    if tried:
        (root / TRYING).unlink()
    # The invented samples placed in records/ for trying go now. Anything
    # else in records/ is the person's: brought from before, it stays as it is.
    cleared, own = sort_records(root, clear=True)
    # What only this run knows, kept for the steps after it.
    for name, value in (("ownrecords", str(own)), ("ownthings", own_things), ("newfolder", bool(began)),
                        ("owncomputer", args.own_computer), ("anew", anew), ("gaveway", False),
                        ("takenon", taken_on), ("instep", in_step or "")):
        keep_for(root, name, value if isinstance(value, str) else "true" if value else "false")
    note_place(root, privacy)
    (root / "records").mkdir(exist_ok=True)
    record = own_record(root)
    if record:
        wrote.append(record)
    commands = write_commands(root)
    wrote += commands["written"]
    keep_for(root, "pages", " ".join(
        page for page in ("README", "AGENTS") if taken_on and f"../{page}.md" in commands["written"]))
    wrote += let_through(root)
    if taken_on and not os.path.lexists(root.parent / ".gitattributes"):  # before anything of theirs is saved
        (root.parent / ".gitattributes").write_bytes(keeping().AS_IT_IS)
        wrote.append("../.gitattributes")
    removed = [*([TRYING] if tried else []), *commands["removed"]]
    version = next((entry["version"] for entry in manifest["skills"] if entry["name"] == "centered-setup"), "unknown")
    ends = f"Skill: centered-setup {version}\n\n{names_line(said)}"
    if began and (began / TRYING).is_file():  # left there, it has every later conversation in that folder keep nothing
        clear_the_try(began)
        began.rmdir() if not any(began.iterdir()) else None
        git(began, "commit", "-q", "--no-verify", "-m", f"instance: looking round is over\n\n{ends}", "--", TRYING)
    saved: dict = {"committed": False, "commits": [], "then": THEN["left"]}
    if not args.no_commit:
        given = give_identity(root, said["full_name"] or said["called"] or said["system_name"])
        saved = commit_setup(root, f"{SET_UP}\n\n{ends}", f"{KEPT_RECORDS}\n\n{ends}",
                             [*wrote, *removed, *cleared])
        saved["committed"] = bool(saved["commits"]) and "commit_problem" not in saved
        still_out = records_left_out(root)
        if still_out:
            saved["records_left_out"] = still_out
        if saved["commits"]:
            # Kept for the hand-over, which says a thing is kept only where something changed after this.
            keep_for(root, "commit", git(root, "rev-parse", "HEAD")[1])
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
    found.pop("looked_at", None)  # it has been now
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


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Look at where a Centered instance lives, and set it up as someone's own.",
        epilog=__doc__.split("Exit codes:")[1].join(["Exit codes:", ""]),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("action",
                        choices=["look", "find", "ask", "start", "try", "join", "moved", "let-through", "restore", "accept",
                                 "set", "settings", "hand-over", "home"])
    parser.add_argument("setting", nargs="*",
                        help="with set: the name of a setting, then its value; with join: OWNER/NAME on GitHub")
    parser.add_argument("--updates", choices=["on", "off"],
                        help="not a choice kept in the instance: updates come with Centered itself, and off is refused")
    parser.add_argument("--telemetry", choices=["on", "off"],
                        help="with ask and start: only what they said of it by themself")
    parser.add_argument(
        "--attested",
        action="store_true",
        help="the person has said plainly that the repository is private and secure, or you have seen on GitHub, "
             "through your app's connection, that it is private",
    )
    parser.add_argument("--here", action="store_true",
                        help="with ask, start and home: this place holds other things, or an organization owns the "
                             "repository, and they said that only they can open it and to keep Centered here")
    parser.add_argument("--accepted", action="store_true",
                        help="with ask and start: the person has accepted docs/at-your-own-risk.md")
    parser.add_argument("--agreed-on", metavar="DAY",
                        help="with start: the day they accepted it, where the instance is put back from the conversation")
    parser.add_argument("--again", action="store_true",
                        help="with accept: the terms have changed, and the person agrees to them as they are now; with "
                             "find and home: they need a new code to sign in with")
    parser.add_argument("--asked", action="store_true",
                        help="with accept: the person was asked today whether they still agree")
    parser.add_argument("--called", help="what the person wants to be called")
    parser.add_argument("--no-name", action="store_true", help="they would rather not say what to call them")
    parser.add_argument("--system-name", help="what the person calls the system, where they said so by themself")
    parser.add_argument("--full-name", help="the person's full name, where they said it by themself")
    parser.add_argument("--agent-name", "--assistant-name", dest="agent_name",
                        help="what the person calls the agent, where they said so by themself")
    # From before, and named on no page: with system_name, the system keeps its usual name whatever the repository's is.
    parser.add_argument("--usual", nargs="+", action="extend", help=argparse.SUPPRESS)
    parser.add_argument("--unclear", action="store_true",
                        help="with ask: their last reply did not settle the step; print its second wording")
    parser.add_argument("--fresh", action="store_true",
                        help="with ask and home: their records were looked for, or they want a new one all the same")
    parser.add_argument("--new-folder", action="store_true",
                        help="with ask and start: not in the folder they began in, but in a new one in their home folder")
    parser.add_argument("--own-computer", action="store_true", help="the folder is on the person's own computer")
    parser.add_argument("--time-zone", help="with start and try: the person's time zone by its name, such as Europe/London")
    parser.add_argument("--no-commit", action="store_true",
                        help="with start: write the files, and commit and send nothing")
    parser.add_argument("--at-commit", action="store_true",
                        help="with settings: called by git before a commit; print only when something was mended or put back")
    parser.add_argument("--todays-words", action="store_true",
                        help="with settings: also bring Centered's own sentences on the page up to today's, every "
                             "answer as it is, and list the lines that are gone; for a page of moves alone")
    parser.add_argument("--offline", action="store_true", help="with find: look on this computer only")
    parser.add_argument("--folder", metavar="WHAT", help="with find: the folder they named, or nothing where they don't know")
    parser.add_argument("--repository", metavar="WHAT",
                        help="with find: the name of its home on GitHub, as they said it, or nothing where they don't know")
    parser.add_argument("--without-github", action="store_true", help="with find: they would rather not sign in there")
    parser.add_argument("--kept", action="append", metavar="WHAT",
                        help="with hand-over: something they have already told you to keep, once it is kept, in a "
                             "few words from your side that fit after \"I've got\"; may be given more than once")
    parser.add_argument("--no-github", action="store_true",
                        help="with hand-over: they said by themself that they want none of it on GitHub")
    parser.add_argument("--nightly", action="store_true",
                        help="with hand-over and home: this platform can run a prompt on a schedule that reaches the instance")
    parser.add_argument("--yes", action="store_true", help="with home: they said yes to it; print what comes next")
    parser.add_argument("--name", metavar="NAME", help="with home: what it is called, as they answered")
    parser.add_argument("--at", metavar="OWNER/NAME", help="with home: it is there, and this is where")
    parser.add_argument("--told", action="store_true",
                        help="with home: they have said whether one of their own things should stay only here")
    parser.add_argument("--can-make", action="store_true",
                        help="with home: a tool of your app's connection to GitHub can make a repository")
    parser.add_argument("--taken", action="store_true", help="with home: GitHub says that they have one of that name")
    parser.add_argument("--later", action="store_true", help="with home: they said not now")
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the instance")
    args = parser.parse_intermixed_args()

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
    if args.action in ("ask", "start", "join"):
        try:
            return {"ask": ask, "start": start, "join": join}[args.action](root, args)
        except OSError as error:
            print(f"{CANNOT_WRITE} ({type(error).__name__}: {error})", file=sys.stderr)
            return 4
    if args.action in ("find", "hand-over", "home"):
        try:
            return {"find": find, "hand-over": hand_over, "home": home}[args.action](root, args)
        except Exception as error:  # noqa: BLE001
            # Never a traceback where an assistant is waiting for words to say: one plain line.
            print(f"{args.action} could not go on here ({type(error).__name__}: {error}). "
                  "Nothing was printed to say.", file=sys.stderr)
            return 2
    found = look(root)
    if args.action == "look":
        if found["remote"] and found["kind"] in ("private", "unknown") and not found["set_up"] \
                and not any(found.get(key) for key in ("set_up_before", "set_up_there", "git_refuses", "holds_centered")):
            found.update(cannot_send(root))
        print(json.dumps(found, indent=2))
        return 0
    if args.action == "try" and found.get("set_up_before"):
        print(f"{SET_UP_BEFORE} Nothing was changed.", file=sys.stderr)
        return 1
    if args.action in ("try", "restore") and found.get("other_manifest"):
        print(f"{OTHER_MANIFEST} Nothing was changed.", file=sys.stderr)
        return 5
    if args.action in ("try", "restore", "moved") and found.get("git_refuses"):
        print(f"{GIT_REFUSES} Nothing was changed.", file=sys.stderr)
        return 4
    if args.action == "try":
        zone = zone_name(args.time_zone)
        if zone is None:
            print(f"{args.time_zone!r} is not a time zone this machine knows. Give its name, such as Europe/London. "
                  "Nothing was written.", file=sys.stderr)
            return 2
        if found["set_up"] or found.get("set_up_there"):
            print(f"{'This instance is already set up.' if found['set_up'] else SET_UP_THERE} Nothing was changed.",
                  file=sys.stderr)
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
        show({**found, "trying": True, "wrote": [TRYING], "samples_placed": placed, **(read_interview() or {}).get("trying", {})})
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
    privacy = privacy_of(found, args.attested)
    if privacy is None:
        if args.action == "moved" and found["kind"] != "unknown":
            keeping().note_looked_at(root.parent, ())  # nothing is sent from here until a look finds it safe
        print(json.dumps(found, indent=2))
        print(f"{NOT_SAFE} Nothing was written.", file=sys.stderr)
        return 4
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
    changed = read_settings(root).get("privacy") != privacy or not (root / "settings.md").is_file()  # moved
    if changed:
        write_setting(root, "privacy", privacy)
    note_place(root, privacy)
    print(json.dumps({**found, "privacy": privacy, "wrote": ["settings.md"] if changed else []}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
