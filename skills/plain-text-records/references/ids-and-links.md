# Ids and links

A thing's id is its file name without `.md`: lowercase letters, numbers and
hyphens, taken from the plain name of the thing.

- **Look before you create.** Search the table for the name, and check
  `words.jsonl` for the person's own word for it. A second record for the
  same thing is the most common way records go wrong, and the hardest to
  notice later.
- **An id stays when a name really changes**, as with a marriage. Put the
  new name in `name` and keep the id.
- **A name that someone has left behind goes from the id too**, as after a
  transition, so that it stands in no file name and in no link. Put the
  id right as below, on the person's own record as on anyone's, without
  asking, and in a commit that says the new name alone.
- **An id is put right when it was wrong or a stand-in**: a misspelling,
  or `sam-garden-club` once Sam's surname is known. Do it as a matter of
  course, without asking and without making the person explain:

  ```bash
  python3 scripts/change_id.py rename personhood/people/sam-garden-club sam-whitfield
  ```

  It moves the file and every link to it. Never do this by hand.
- **Two records for one thing become one.** When "Rob" and "Robert
  Hale" turn out to be the same person, `change_id.py merge FROM INTO`
  points every link at the one kept. Then fold what FROM's file says
  into INTO's, put the name not kept in `also_called`, and delete FROM.
  Ask only if it is not certain they are the same, one short question,
  once. A wrong merge is undone by reverting its commit.
- Either is one commit, by itself, that says what was put right
  (`people: Sam from the garden club is Sam Whitfield`). The history
  keeps the old id. If `left` is not empty, fix those by hand first.
- If an id is taken by something else, add a word that tells them apart.

Link to a thing by its path under `records/`, without `.md`:
`interests/houseplants/plants/monstera`, `personhood/people/maya-okafor`.
Use that form in frontmatter and in log lines. In body text, use an
ordinary relative Markdown link.
