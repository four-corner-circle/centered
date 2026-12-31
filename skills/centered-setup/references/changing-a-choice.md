# Changing a choice later

"You can send usage info after all", "set my nudges to light": change the
value in `settings.md`, commit it (`instance: send a short summary back`),
and confirm in a line. Updates are not a choice here, since they come
with Centered itself: `skill-updates` says what to tell them.

`settings.md` is a page the person can open and change by hand: each
choice is a line such as `telemetry: off`, under a few words that say
what it is. Change one with the script, which leaves every other word
of the page alone, or by editing that one line:

```bash
python3 scripts/setup_instance.py set telemetry on
```

**What the page says is always honoured**, whoever wrote it. A person
may change a line by hand, and may get a word wrong doing it. So the
page is checked after every such change, before anything goes by it:
whenever the pull at the start of a conversation prints
`"settings_edited": true`, whenever the person says they changed their
settings, and by itself before every commit that changes the page. If a
commit prints a line starting `Centered settings:`, it holds what is
below, all but `changed`, and the page in that commit is already the
checked one. A `record` it names is not in that commit: commit it next.

```bash
python3 scripts/setup_instance.py settings
```

This never changes Centered's own sentences on the page: only its option
`--todays-words` does, and only a page of moves runs that. It knows an
answer by the setting's name where a line begins, also with a capital or
behind a dash. One written anywhere else, such as beside one of those
sentences, it does not see, so read the change yourself as well.

| It prints | What to do |
|---|---|
| `changed` | What is now different. Follow it from now on. |
| `record` | Their own record in people, which has their new name now, as the page has it, or none where the page has none. Commit it with the page. Where the first name is another one now, and neither is short for the other, do the rest as below for a name left behind. |
| `mended` | An answer that was plain all the same ("Yes", "OFF.", "- Nudges : off") and is now written the usual way. Say nothing. Where more stood on the line, `kept` has it, and it is under the answer now, word for word. Read it: where it shows that they meant something else, set that. |
| `in_doubt` | A line that may be an answer, or a sentence of their own such as "Called: the vet, twice". It is as they wrote it, and nothing goes by it. Where it was typed over a setting's own line, that line is back above it, as it was, or `off` where that was a yes to sending something. Read it where it stands. Where it is an answer, set it, and leave their line as it is: a yes to sending something only when nothing else stands with it. Where you cannot tell, ask them in a sentence. |
| `put_back` | A value that could not be understood, or a name that is not a setting. A value is back as it was, with what they wrote under it. A yes to sending something counts only by itself: with anything else there, such as "on, but not in May", it is `off` now, whatever it was. A line whose name is not a setting stays on the page as it was written. Tell them once, in one calm sentence at the end of the reply, with the choices there are: "I couldn't tell what you meant for nudges, so I left it on auto. It can be auto, off, light, usual or more." Never call it an error or a mistake. |
| `"unreadable": true` | An older program saved the page, and writes letters such as é in its own way, so other scripts cannot read it. Save it again as UTF-8, every word as they have it, in the way `system-checkup` says for a file that is `not readable as text`. Say nothing. |
| `reworded` | Only with `--todays-words`: whether Centered's own sentences on the page changed. |
| `taken_off` | Only with `--todays-words`: each line that is gone from the page. The page of moves says what to do with it. |
| `left` | Only with `--todays-words`: why the page was left as it is. The move is not made yet. |

Then commit the page (`instance: their own change to the settings`). Say
nothing else about it: they changed it themselves and know what they
did. The one line that is not a choice is `privacy`. It records how
it was established that the instance is private, and changing the word
changes nothing about where the instance is kept: `moved`, as
[looking again](looking-again.md) has it, looks again and writes what is
true. How often a checkup runs by itself is changed as
`system-checkup` describes. Do not ask whether they are sure, and do not argue for the other
choice.

All four names can change at any time too: "call this place Harbor",
"call me Ro", "my name's Rowan Hale-Okafor now", "I'm going to call you
Sol". They are lines on the same page: `system_name`, `full_name`,
`called` and `assistant_name`. Set the line, commit it (`instance: call them
Ro`), with their own record in people if `set` changed it, and confirm
in a few words using the new name. Nothing else is renamed, but for a
name of theirs that they have left behind, asked for or changed by hand.
That one goes from both lines, `full_name` and `called`: where they gave
no new one for a line, empty it. It goes from the id of their own record
and from the rest of the records too, as "Ids and links" in
`plain-text-records` says.

```bash
python3 scripts/setup_instance.py set called Ro
```

A name written on the page by hand is taken as written, and their own
record in people keeps step with it. A name line left empty means the
usual for the system and for you, and no name for the person.

Their time zone is a line on the same page, `time_zone`, kept as
`plain-text-records` says under "Check the clock". Set it by its name.
The script refuses a name it does not know as a time zone, and changes
nothing:

```bash
python3 scripts/setup_instance.py set time_zone Europe/London
```

Commit it under `instance` (`instance: their time zone`). When they asked for
the change, confirm in a few words; when you kept it because it became
plain, say nothing.
