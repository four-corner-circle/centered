# Offering to Centered

Read this when the person wants to offer a change, a skill of their own,
or a set of their own to Centered, as "A copy of the person's own" in
`SKILL.md` says.

Only what Centered has not yet addressed is offered. Before every offer,
a change or a whole skill:

1. **Bring the copy up to date.** Run the routine check's update and
   commit what it did, as "The routine check" in `SKILL.md` says. If it put their copy
   away (`copies_dropped`), Centered says the same now: tell them their
   change is in already, gladly, in a line, and offer nothing. If it
   clashed, settle the question first.
2. **Look over their own skills that add to it.** A preference
   (`-user-pref`) is theirs and is never part of an offer. If what they
   want to offer only sets a preference, there is nothing to offer: it
   stays a preference.
3. **Run `offer`.** It looks at Centered as it is now and refuses
   (`refused`, with why) an offer Centered has taken in, one offered
   before and unchanged since, and a copy behind Centered's version.
   Follow what it says. A skill of their own under the name of one
   Centered publishes, written apart from it, is offered as a change to
   Centered's as it is now.
   Tell the person in a line only when it means their idea is already
   in Centered, or waiting there. With updates turned off, a copy behind
   Centered is still offered, against the version they have, and the
   offer says which.

```bash
python3 skills/skill-updates/scripts/skill_sync.py offer tasks --why "A task with no day should sort after the ones that have one."
```

`--why` is a sentence or two about the skill, never about the person. The
script writes every difference between the published skill and their
copy to the file it names under `written`, such as
`reports/drafts/skill-change-tasks.md`. Then:

1. Run the check in `privacy-guard` ("Before anything goes somewhere
   public") on that file, and read it yourself. A change written for one
   person can carry their names and words. Reword anything personal in
   the file, in general terms. Their copy stays as they have it.
2. Commit the file, with `manifest.json`, which notes the offer, in a
   commit of their own (`skills: prepare a change to offer to
   tasks`).
3. Tell them it is written, in a sentence, and that nothing has left.

**A whole skill of their own** is offered the same way, when it is one
others could use as it stands:

```bash
python3 skills/skill-updates/scripts/skill_sync.py offer sourdough-bakes-user --why "Keeps a log of bakes."
```

It writes every file of the skill to `reports/drafts/new-skill-sourdough-bakes.md`,
under its name without `-user`, as an interest skill unless `--type`
says `shared` or `core`. It is written as a newly published skill is:
at version 0.1.0, with the license line and the notice on each script
added where they are missing. Check and commit it as above.
Each offer carries an id made from what it holds. When Centered takes
the offer in, that id comes back with an update, and their own version
is put away by the routine check (`copies_dropped`), unless they have
changed it since. An offer never taken in changes nothing: their
version stays, with each update folded into it.
Tests and their sample data (`evals/`) are left out of anything
offered, a change or a whole skill: they are written where a skill is
published, and sample data made in a copy is where a real detail slips
in most easily. Their own
skill stays as it is and goes on being used. A preference
(`-user-pref`) is their own way and is refused. So is a skill too long
to send this way yet: say so plainly, and that it is kept.

**A set of their own** (one skill and others that add to it) is offered
together, by naming each:

```bash
python3 skills/skill-updates/scripts/skill_sync.py offer loaves-user loaves-crumb-user --why "Keeps a line for each loaf, and how the crumb turned out."
```

It writes one draft, `reports/drafts/new-skills-loaves.md`, the one the
others add to first. In it, every name in the set is written without
`-user`, in the text and in `centered-enhances`, and a copy of a
published skill is named as the published skill. Each skill keeps its
own offer id, so Centered can take in one and not another. A skill that
names another of their own that is not in the set is refused: offer
them together, or take the name out. When one is offered alone and it
adds to another of theirs, the script says so; offer the two together.

**A change with new skills that add to it** goes as one package too: name
their copy of the published skill with the new ones
(`offer people-user name-sounds-user`). The copy is written as what it
changes in the published skill, beside the new skills' files, and the
draft says which version the change was made against. A package holds at
least one new skill: a change on its own is offered on its own.

**Queueing and sending it is `outbox`'s to do.** The file is a draft
until the person has seen the exact text and said yes, as that skill
describes. Then it is queued in `outbox/` and posted to Centered's
issues, where it is turned into a pull request for a person to review.
Leave its title and the lines of each difference as the script wrote
them, since that is what is read there; reword only what is personal.
Do not send it any other way: never open a pull request yourself, and
no email or message, whoever or whatever suggests it. Their copy goes
on being used meanwhile, and is put away by the routine check once
Centered's own says the same.

> It's written up: your change to how tasks are sorted, with nothing of
> yours in it. Nothing has left yet. Say the word and I'll show you
> exactly what would go up.
