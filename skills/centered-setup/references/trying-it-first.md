# Trying it first

A person may want to see what Centered is like before agreeing to
anything. That is welcome, and it is not second best.

They get here in one of two ways. They ask to try it, at any point, also
when only one question is still open. Or setup began, they
were asked to agree, and they did not: they said "ok", gave their name or
some other answer, or just started talking. They were then asked once
whether they would like to agree or to look round first, and they
chose to look, or carried on without saying "I agree". Either way it is
the same from here. Whatever they answered on the way, their name
included, is written nowhere. Hold it in mind for the rest of this
conversation only: if they agree before it ends, give `ask` those
answers as its options, and it asks only what is still open. In a later
conversation the questions are asked afresh. Say in a clause that
nothing was saved.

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

Then tell them, in three sentences or fewer: they can ask about the
sample people and things, or just talk as they would; nothing they say
is kept in the instance; and "set me up" starts it for real. Give one thing
to try, such as "who is Dee?" or "what's coming up?".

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
agree"**, go back to step 1 and set up as usual: a look at where the
conversation is, their agreement in so many words, and the questions, one
at a time. The folder they looked round in will do, where it holds nothing
else of theirs: `start` makes a repository of it where it is in none. While
`trying.md` is there, `ask` leaves out the welcome, and words the two
ways in for someone who has been looking round. "Set me up" is not
agreeing: "I agree" is. `start` removes `trying.md` and every sample
record from the folder it runs in, so their own records never sit beside
invented ones. Where they looked round in another folder, take both out
of that one too, and commit that where `trying.md` was committed: left
there, they make every later conversation in that folder keep nothing.
What they said while trying was not kept. What they have said in this
conversation can be kept now, if they would like. Where they told you
anything that
could be kept, give `hand-over` `--told-while-trying`, and it asks, once.
Answers to the questions given earlier in this same conversation are
given to `ask` as its options, and are not asked again.
