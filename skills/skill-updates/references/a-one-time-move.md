# A one-time move

Centered took in a skill the person offered, and `update` put their own
version away. What Centered published is rarely word for word what they
offered: a field renamed, records in another folder, another name. Their
records are still in the shape of what they offered, and their other
skills may still name it.

The offer id is a fingerprint both sides keep: Centered in
`taken-in.json`, the copy in the commit where it made the offer. A move
page is Centered's instructions to the one copy that holds that
fingerprint: how to go from the skill as it was offered to the skill as
Centered published it. `moves` in the output of `check`, `update` or
`own` lists each move still to make:

```json
"moves": [{"offer": "sha256:...", "skill": "locations", "from": "my-places", "read": "skills/locations/references/moves/90337dfe56cf.md", "offered_at": "COMMIT"}]
```

`read` is from the top of wherever Centered's skills are kept: this
copy, or the plugin that carries them. From this skill's own folder,
`skills/locations/references/moves/90337dfe56cf.md` is
`../locations/references/moves/90337dfe56cf.md`.

Make each one in the routine check, after the update is committed, and
before anything else is written in the skill's records.

1. **Start from what was offered.** `offered_at` is the commit in which
   this copy made the offer. The skill as offered is its folder there:

   ```bash
   git show OFFERED_AT:skills/FROM/SKILL.md
   ```

   Anything the person changed in their skill after that commit is not
   in the move. Keep it, as step 4 says.
2. **If `read` names a page, follow it.** Centered wrote it for this
   fingerprint: how records kept by the skill as offered become records
   kept by the published one. If it says to run a script, run it.
   **If there is no page**, the published skill is the guide. Read it
   beside the skill as offered. Where the two keep the same thing in
   different places or under different names, move it to where the
   published skill keeps it, with `git mv` for whole files. Change no
   value.
3. **Names.** When `from`, without `-user`, is not `skill`, change each
   mention of `from` to `skill` in the person's other skills of their own
   (`centered-type: user`) and their preferences.
4. **What has no place.** Anything the published skill leaves out, and
   anything the person changed in their skill after the offer, stays
   where it is, untouched. Ask about it once, in one short question, the
   next time the person is here: keep it as it is, or let it go.
5. **Mark it made**, and commit it as one change of its own, apart from
   the update and from any record the person gave today:

   ```bash
   python3 scripts/skill_sync.py moved OFFER
   ```

   ```
   skills: move FROM records into SKILL's shape

   Skill: skill-updates 0.29.0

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
