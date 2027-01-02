# Trying it first

A person may want to see what Centered is like before agreeing to
anything. That is welcome, and it is not second best.

They get here in one of two ways. They ask to try it, at any point. Or
setup began, they were asked to agree, and they did not: they said "ok",
gave their name, or just started talking. They were then asked once more,
and chose to look round, or carried on without saying "I agree". Either
way it is the same from here. Whatever they answered on the way, their
name included, is written nowhere. Hold it in mind for the rest of this
conversation only: if they agree before it ends, give `ask` their name as
its option, and it does not ask again.

```bash
python3 scripts/setup_instance.py try
```

The script makes the instance's folder, `.centered`, which `copy` names,
writes one page in it, `trying.md`, and copies the sample records from
`records-sample/`, at the top of Centered's folder, into its `records/`,
where the skills read them. Every date in them is moved, so that the
newest day is yesterday and a plan or two are still to come: where you
know their time zone, add `--time-zone` with its name. Work from that
folder from here on. Nothing
else is written: no manifest, no settings, no names, no records of
theirs. Commit `trying.md` by itself (`instance: trying with the sample
records`) if the folder is a git repository, naming it in the commit
(`git add trying.md && git commit -m "..." -- trying.md`), and nothing
under `records/`: git does not leave the samples alone by itself. It
works before there is a repository, and before the place is known to be
private, because nothing
of theirs is written, but not in a folder that holds Centered itself,
and never in a repository other people work in: from there, make a new,
empty folder somewhere else, and run it in that. Without a shell, write
the page yourself, as `.centered/trying.md`, two or three lines that say
the instance is being tried and the terms have not been agreed to, and copy
each file in `records-sample/` but its README to the same place under
`.centered/records/`, with the dates as they are.

Then say what `try` prints under `say`, as it is written, and nothing more.
Without a shell, `trying` in `assets/interview.json` has those words.

**In every conversation while `trying.md` is there:**

- **Keep nothing.** No record of theirs is added or changed, nothing of
  theirs is written under `records/`, no name is kept, and no commit is
  made. This holds even when they ask you to remember something: say in
  a sentence that you would once it is set up.
- **Answer from the samples** as the skills describe, with the few words
  that say it is sample data. Read a skill when what they say calls for
  it, exactly as in an instance that is set up.
- **Show what would have happened.** When they tell you something a
  skill would keep, answer as you would, and then say in one or two
  plain sentences what you would have done: what would be kept, in what
  kind of place, and anything that would follow from it later. No file
  paths, no field names.

  > **Them:** had coffee with my brother, he's moving to Leeds in March
  >
  > **You:** That's a big move for him. If this were set up, I'd have
  > kept that as a moment with your brother, noted the move on what I
  > know about him, and had it ready the next time March or Leeds came
  > up.

- **Change the samples if they want to play.** "Mark that as done" on a
  sample thing is theirs to try: do it, and leave it uncommitted.
  Nothing real goes into a sample's file. Every sample goes when the
  instance is set up, with whatever was tried on it.
- **Nothing runs by itself and nothing is sent.** No updates, no
  checkup, no nudges, no usage reports, nothing through `outbox`.
- **You are still an AI and can be wrong**, and `gentle-pointers` still
  applies if something they say needs it.
- **Do not press them to agree.** Saying what you would have done is
  enough, and it is where most replies end. Setting up is mentioned
  only when they ask, or when they tell you something they plainly want
  kept, and then in one short clause at most ("say 'set me up' when
  you'd like that kept"), once in a conversation. No account of what
  setup involves, no second suggestion in the same reply, and no "until
  then, try..." after it.

**When they say "set me up", "I'm ready to use it for real" or "I
agree"**, go back to step 1 of the skill, as for anybody: `ask` looks for
records of theirs first, and then needs their agreement in so many words.
"Set me up" is not agreeing: "I agree" is. While `trying.md` is there, it
leaves out the welcome, and words the way on for someone who has been
looking round. `start` removes `trying.md` and every sample record from
the folder it runs in, and from the one they looked round in where it
makes a new one, so their own records never sit beside invented ones.
Where they looked round somewhere else, take both out of that folder too,
and commit that where `trying.md` was committed: left there, they make
every later conversation in that folder keep nothing.

What they said while trying was not kept. Where they told you anything in
this conversation that could be, ask once, in your reply to the first thing
they say after the last message of setup:

> You told me a few things while you were looking round.
>
> Would you like me to keep them now?

On a yes, keep them as `everyday-capture` says. On a no, keep none of it,
and say no more about it.
