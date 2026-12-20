# Moving to the plugin

A copy made from Centered's template holds Centered's skills itself and
keeps them up to date itself. Where Centered is installed as a plugin,
the plugin can carry them instead. The copy then holds only what is the
person's: their records, their settings and any skills of their own.
The app that installed the plugin brings Centered's updates.

The move is made once, and only when the person asks for it. The copy's
history keeps everything as it was before.

## When

Only when the person asks for the plugin to carry Centered's skills, or
for their copy to hold only their own things. Never suggest it unasked.
If they only ask about the plugin, or whether to move, say what moving
would change, in a sentence or two: the plugin is the way Centered
recommends, and a copy that holds the skills itself is a full way too,
not an older one, for someone with a clear reason to keep it so. Leave
the choice with them.

Before moving, say one thing, in a sentence, and go ahead once they
agree: from then on their copy works wherever the plugin is installed,
so the plugin needs adding in each app they use Centered from.

> Happy to. One thing first: after this, Centered works wherever the
> plugin is installed, so it needs adding in each app you use it from.
> Shall I go ahead?

## Moving

1. Bring the copy up to date, as step 1 of `AGENTS.md` says, and commit
   anything not yet committed, as `plain-text-records` says.
2. Run this skill's script from the plugin, not from the copy, from the
   top of the copy. The plugin's script is in the plugin's own
   `skill-updates` folder, beside the page the conversation was pointed
   to when it began:

   ```bash
   python3 "/path/to/the/plugin/skills/skill-updates/scripts/skill_sync.py" to-plugin
   ```

   The copy's own `scripts/skill_sync.py` refuses (`not_the_plugin`).
3. Read the JSON it prints. When it was refused, nothing was changed:

| `refused` | What to do |
|---|---|
| `not_private`, with `kind` `local-only` | The copy is only on this computer. Beside a plugin, records are kept in a private repository, so the move waits until there is one. Say so in a sentence, and offer to help make one on GitHub, as `centered-setup` says in [when a plugin carries the skills](../../centered-setup/references/when-a-plugin-carries-the-skills.md). Once the copy is kept there, follow "Looking again" in `centered-setup`, then run the move again. |
| `not_private`, with `kind` `unknown` | The copy has been given a place since setup, and whether that place is private could not be found out. Ask as "Looking again" in `centered-setup` does. Only when the person says, in so many words, that it is private and secure, run the move again with `--attested`. A place that was checked or said to be private before is not asked about again. |
| `not_private`, any other `kind` | The copy is not kept privately. Move nothing, and follow "Is the copy itself still private" in `privacy-guard`. |
| `not_committed` | Commit what `files` lists, as `plain-text-records` says, and run the move again. |
| `not_whole` | Only part of the copy's history is here. Run `git fetch --unshallow`, then the move again. |
| `older` | The plugin the app has is older than this copy's skills, and `skills` says which. Say in a sentence that the move can be made once the app has brought a newer plugin. Nothing else to do. |
| `beside_a_plugin` | The move was made already, perhaps from another place. Nothing to do. |
| `not_the_plugin` | Run the plugin's script, as in step 2. |

## After moving

`moved` is `true`. Everything that changed is the move's: it starts only
from a copy with everything committed. So commit all of it, in one
commit, and send it on with the plugin's `sync_copy.py push`, by its
full path.

```bash
git add -A
```

```
skills: Centered's skills now come from the plugin

Skill: skill-updates 0.29.1

<their full name>, assisted by <your name>
```

Then:

- **Read the plugin's `AGENTS.md`** in place of the copy's, which is
  gone, and run every script by the plugin's path from now on. A new
  conversation is told this as it begins.
- **`set_aside`** lists a file for each skill or page of Centered's that
  had been changed by hand. Each was taken out with the rest, and its
  change is kept in that file. Talk to the person about it once, as "A
  skill changed in this copy" and "A page changed in this copy" in
  `SKILL.md` say, except that the skill or page now comes from the
  plugin.
- **`kept`** lists files that came with the copy and are no longer as
  Centered had them, most often a page the person changed or wrote.
  They stay where they are. Say nothing unless asked.
- **`withdrawn`** lists skills this copy had that the plugin does not
  carry. Their records stay. Say nothing, unless one was in use: then
  say in a line that it is not in the plugin.
- **`when_wanted`** lists Centered's interest and shared skills that
  this copy never used. They are off the list, and join it when wanted,
  as `skill-finder` says. Say nothing.
- **`github`** of `false`: the copy is kept somewhere other than GitHub.
  Say once what "Away from GitHub" in `centered-setup` says, in a short
  paragraph after the confirmation below.
- **`updates_were`** of `off`: the person had chosen to have no
  updates. Say in a sentence that Centered's updates come with the
  plugin now, and that whether they arrive by themselves is set in the
  app's settings for plugins.
- **The checkup.** Where this platform holds a scheduled checkup for the
  copy and lets you change it, give it the prompt that
  [setting it up](../../system-checkup/references/setting-it-up.md) in
  `system-checkup` gives now. Where it does not, leave it: the checkup
  still finds its way.

Tell the person in one sentence, with nothing to answer:

> Done: Centered's skills come from the plugin now, and everything of
> yours is just where it was.

## Gotchas

- **Nothing of the person's is taken out.** `records/`, `outbox/`,
  `reports/`, `set-aside/`, `settings.md` and their own skills stay as
  they are, and so does any file of theirs. Only what is plainly
  Centered's goes.
- **Never make the move by hand,** and never copy Centered's skills or
  pages back in. If the script refuses, the copy stays as it is.
- **Where a copy is used from more than one place,** each place brings
  the move in with its next pull. A place where the plugin is not
  installed finds none of Centered's skills until it is.
