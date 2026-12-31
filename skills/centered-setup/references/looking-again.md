# Looking again

Where an instance is kept can change after setup: a repository is made
public, its address is changed, the instance is sent to a second place as
well, or one that lived on a single machine is given a remote. When there
is any sign of that, or `sync_instance.py` prints `look_again`, run `look`
again and read its `kind` as the table in step 1 of `SKILL.md` does. Where
it prints `also_sent_to`, the instance goes to more than one place: `kind`
is of the least safe of them, and `why` names that one.

- **`private` or `local-only`.** Record it, commit when `wrote` names a
  file, and carry on:

  ```bash
  python3 scripts/setup_instance.py moved
  ```

  Say nothing on `private`: where it has just got its home on GitHub,
  `home --done` has the words, as
  [a repository of their own](a-repository-of-their-own.md) says. On
  `local-only`, the instance was taken off its remote and is only on this
  machine now: say what "Away from GitHub" says. One whose home on GitHub
  is still to come has not moved, and nothing is said of it here.

- **`unknown`.** Nothing can show whether the new place is private, and an
  `attested` in `settings.md` was said of the place before it. Go on
  recording what the person says, here, and send nothing there. Tell
  them that you cannot tell whether the place their instance is now kept is
  private, that their records would be open to anyone who can read it,
  and that nothing goes there until they say it is private and secure.
  That is two sentences, counting everything you say about it, after
  your reply to whatever else they said: "I can't tell whether your
  server is private, and your records would be open to anyone who can
  read it. So nothing goes there until you tell me it's private and
  secure."
- **`unknown`, and they have said it.** Only when the person says, in so
  many words, that the place is private and secure, or when you made it
  private yourself or your app shows that it is private and theirs, run
  `moved --attested`, commit, and send what has been waiting with
  `sync_instance.py push`. Confirm in one short sentence: "Done, your instance
  is kept there as well now." Do not repeat the caution, do not thank
  them for saying so, and do not ask them to tell you if things change.
  Their saying where they put it is not them saying it is private. Where
  `github` is false, add only what "Away from GitHub" says, once, in a
  short paragraph of its own.
- **`public`, `fork` or `reference`.** Stop writing records and send
  nothing. Run `moved` all the same: it refuses, and after it
  `sync_instance.py` sends nothing from here until a look finds the place
  safe. Tell the person plainly what you found and what would fix it.

The commit is `instance: kept somewhere new`, with this skill's `Skill:`
line and the names line that every commit in the instance ends with, as
`plain-text-records` describes: look the names up, never assume them.

`moved` writes what it found to `privacy` in `settings.md`, and refuses
when the place is not safe. It also notes the place in this clone's own
git folder, and `sync_instance.py` sends nowhere else: a line changed by hand
in `settings.md` opens no way out.
