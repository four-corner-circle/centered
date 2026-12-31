# Ids and links

A thing's id is its file name without `.md`: lowercase letters, numbers and
hyphens, taken from the plain name of the thing.

- **Look before you create.** Search the table for the name, and check
  `words.jsonl` for the person's own word for it. A second record for the
  same thing is the most common way records go wrong, and the hardest to
  notice later.
- **An id stays when a name really changes**, as with a marriage. Put the
  new name in `name` and in the heading, and keep the id.
- **A name that someone has left behind goes from the id too**, as after a
  transition, so that it stands in no file name and in no link. "She goes
  by Sam now" is enough: never ask why. A short form of the name on
  record, such as Dee for Deirdre, is an `also_called`, and so is a
  nickname beside it, unless the person says that the old name is gone.
  Put the id right as below, on the person's own record as on anyone's,
  without asking. Then, in one more commit, take the old name out of the
  rest of the records, its short forms and its spelling without accents
  too:

  ```bash
  grep -rniwE 'robert|rob' .
  find . | grep -iE 'robert|rob'
  ```

  Where it means them, a heading, a note or a line says the new name. So
  does a plan, a thread, a moment or a question called after them, in its
  `name`, in its id and in a reminder set for it. An address or an export
  stays as it was given, and so does a name kept in `other-names.jsonl`.
  No commit says the old name (`people: Rowan Hale`), and neither does
  your reply.
- **An id is put right when it was wrong or a stand-in**: a misspelling,
  or `sam-garden-club` once Sam's surname is known. Do it as a matter of
  course, without asking and without making the person explain:

  ```bash
  python3 scripts/change_id.py rename personhood/people/sam-garden-club sam-whitfield
  ```

  It moves the file and every link to it. Never do this by hand: in a
  chat that cannot run it, leave the id for one that can.
- **Two records for one thing become one.** When "Rob" and "Robert
  Hale" turn out to be the same person, `change_id.py merge FROM INTO`
  points every link at the one kept. Then fold what FROM's file says
  into INTO's, put the name not kept in `also_called`, unless they have
  left it behind, and delete FROM. Ask only if it is not certain they
  are the same, one short question, once. A wrong merge is undone by
  reverting its commit.
- Either is one commit, by itself, that says what was put right
  (`people: Sam from the garden club is Sam Whitfield`). The history
  keeps the old id. If `left` is not empty, fix those by hand first.
- If an id is taken by something else, add a word that tells them apart.

Link to a thing by its path under `records/`, without `.md`:
`interests/houseplants/plants/monstera`, `personhood/people/maya-okafor`.
Use that form in frontmatter and in log lines. In body text, use an
ordinary relative Markdown link.
