# A one-time move

Now and then something has to be done once in an instance already in use:
records kept in one shape are kept in another from now on. `moves` in the
output of `check`, `update`, `own` and `add` lists each move still to make
here. Two things bring one.

**A version of a skill** asks for it. Centered came to keep something
another way, and the skill has a page for that version. An instance that
missed several versions gets the page of each, so that none in between is
left out:

```json
{"skill": "houseplants", "version": "1.0.0", "read": "skills/houseplants/references/moves/1.0.0.md"}
```

**An offer** was taken in, and `update` put the person's own version of the
skill away. What Centered published is rarely word for word what they
offered: a field renamed, records in another folder. Their records are
still in the shape of what they offered, and their other skills
may still name it:

```json
{"offer": "sha256:...", "skill": "locations", "from": "locations-user", "read": "skills/locations/references/moves/90337dfe56cf.md", "offered_at": "COMMIT"}
```

`read` is from the top of the plugin, which carries Centered's skills.
From this skill's own folder,
`skills/locations/references/moves/90337dfe56cf.md` is
`../locations/references/moves/90337dfe56cf.md`.

## Every move

Make them in the routine check, after the update is committed, and before
anything else is written in the skill's records.

- **One at a time, in the order they are listed.** Each starts from the
  shape the one before it leaves. Never make only the last, and never
  make several in one go.
- **Each is one commit of its own**, apart from the update and from any
  record the person gave today, and is marked made in that same commit.
- **The shape changes, and nothing they said does.** Change no value, and
  nothing the page does not name.
- **Following a move twice does no harm**: whatever is in the new shape
  already is left as it is. Where nothing here is in the old shape, all
  there is to do is to mark it made.
- **If one cannot be finished now, leave it listed**, with those after
  it. The next check comes back to them.

## For a version of a skill

1. **Follow the page at `read`.** It says how things were kept before that
   version, how they are kept from it on, and what to do. The skill may
   have moved on since. Where the two differ, go by the page: a later one
   on the list brings the rest. If it says to run a script, run it.
2. **If the page leaves something open, look in the history** before you
   guess. The instance's own shows what the records held and when. The
   history of the skill in Centered's repository, on GitHub, shows what
   changed in it.
3. **Their own copy may keep the old way.** Where a copy of the person's
   own is used in the skill's place and still says to keep things as they
   were, their way stands. Change nothing, and leave the move listed. Make
   it if they come to take Centered's.
4. **Mark it made**, by the skill and the version, and commit:

   ```bash
   python3 scripts/skill_sync.py moved houseplants 1.0.0
   ```

   ```
   skills: bring the houseplants records to 1.0.0

   Skill: skill-updates 0.38.2

   <their full name>, assisted by <your name>
   ```

   Then go on to the next.

Say nothing about it but what its page has you say. The rest is
housekeeping, whatever `news` says.

## For an offer

The offer id is a fingerprint both sides keep: Centered in
`taken-in.json`, the instance in the commit where it made the offer. The
page is Centered's instructions to the one instance that holds that
fingerprint: how to go from the skill as it was offered to the skill as
Centered published it.

1. **Start from what was offered.** `offered_at` is the commit in which
   this instance made the offer. The skill as offered is its folder there:

   ```bash
   git show OFFERED_AT:./skills/FROM/SKILL.md
   ```

   Anything the person changed in their skill after that commit is not
   in the move. Keep it, as step 4 says.
2. **If `read` names a page, follow it.** Centered wrote it for this
   fingerprint: how records kept by the skill as offered become records
   kept by the published one. If it says to run a script, run it.
   **If there is no page**, the published skill is the guide. Read it
   beside the skill as offered. Where the two keep the same thing in
   different places or under different names, move it to where the
   published skill keeps it, with `git mv` for whole files.
3. **Names.** When `from`, without `-user`, is not `skill`, change each
   mention of `from` to `skill` in the person's other skills of their own
   (`centered-type: user`) and their preferences.
4. **What has no place.** Anything the published skill leaves out, and
   anything the person changed in their skill after the offer, stays
   where it is, untouched. Ask about it once, in one short question, the
   next time the person is here: keep it as it is, or let it go.
5. **Mark it made**, by the offer's id, and commit:

   ```bash
   python3 scripts/skill_sync.py moved OFFER
   ```

   ```
   skills: move FROM records into SKILL's shape

   Skill: skill-updates 0.38.2

   <their full name>, assisted by <your name>
   ```

**What to tell.** This is someone who offered a skill, so `news` is
`open`: one line, glad, that what they offered is part of Centered and
everything they kept with it is still there. Say it as what Centered can
do, never by the names of fields, folders or files: the move itself is
housekeeping. With `quiet`, nothing.
