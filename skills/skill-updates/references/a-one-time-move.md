# A one-time move

Centered took in a skill the person offered, and `update` put their own
version away. What Centered published is rarely word for word what they
had: a field renamed, records in another folder, another name. Their
records are still in the old shape, and their other skills may still name
the old one. `moves` in the output of `check`, `update` or `own` lists
each move still to make:

```json
"moves": [{"offer": "sha256:...", "skill": "locations", "from": "my-places", "read": "skills/locations/references/moves/90337dfe56cf.md"}]
```

Make each one in the routine check, after the update is committed, and
before anything else is written in the skill's records.

1. **If `read` names a page, follow it.** Centered wrote it for this
   offer: how records in the offered shape become records in the
   published one. If it says to run a script, run it.
2. **If there is no page**, the published skill is the guide. Read it,
   and read the person's own skill as it was before it went:

   ```bash
   git show "$(git log -1 --format=%H -- skills/FROM)^:skills/FROM/SKILL.md"
   ```

   Where the two keep the same thing in different places or under
   different names, move it to where the published skill keeps it, with
   `git mv` for whole files. Change no value.
3. **Names.** When `from`, without `-user`, is not `skill`, change each
   mention of `from` to `skill` in the person's other skills of their own
   (`centered-type: user`), their preferences, and `AGENTS-user.md`.
4. **What has no place.** Anything the published skill leaves out stays
   where it is, untouched. Ask about it once, in one short question, the
   next time the person is here: keep it as it is, or let it go.
5. **Mark it made**, and commit it as one change of its own, apart from
   the update and from any record the person gave today:

   ```bash
   python3 skills/skill-updates/scripts/skill_sync.py moved OFFER
   ```

   ```
   skills: move FROM records into SKILL's shape

   Skill: skill-updates 0.22.0

   <their full name>, assisted by <your name>
   ```

Following a move twice does no harm: whatever is already in the
published shape is left as it is. If it cannot be finished now, leave it
listed; the next check comes back to it.

**What to tell.** This is someone who offered a skill, so `news` is
`open`: one line, glad, that what they offered is part of Centered and
everything they kept with it is still there. Say it as what Centered can
do, never by the names of fields, folders or files: the move itself is
housekeeping. With `quiet`, nothing.
