# Core skills

The core skills are what every copy of Centered needs: the skills that keep
the system itself running, and the skills for the people in your life.

Each skill is a folder that describes itself in its `SKILL.md`. This index
and [`catalog.json`](catalog.json) are built from those descriptions.

<!-- skills-index:start -->
| Skill | Version | What it is for |
|---|---|---|
| [`body-reading-ranges`](body-reading-ranges/SKILL.md) | 0.1.0 | Adds a person's own usual range to the body-readings skill, worked out from their history, so that a reading can be placed against what is normal for them. |
| [`body-readings`](body-readings/SKILL.md) | 0.1.1 | Keeps the numbers a person measures about their body - heart rate variability (HRV), weight, resting heart rate, blood pressure, temperature and the like - one line for each reading, so they can be looked back over. |
| [`bowel-movements`](bowel-movements/SKILL.md) | 0.1.1 | Keeps a person's bowel movements, one line for each, with its type on the Bristol stool scale when they give or describe it, so that patterns can be looked back over. |
| [`centered-setup`](centered-setup/SKILL.md) | 0.6.0 | Sets up a person's own private copy of Centered the first time, and checks that it is a safe place to keep private records. |
| [`everyday-capture`](everyday-capture/SKILL.md) | 0.3.0 | Notices what is worth keeping in ordinary conversation and makes sure each thing is recorded once, in the right place, without the person having to ask. |
| [`food`](food/SKILL.md) | 0.1.1 | Keeps what a person eats and drinks, one line for each time they mention it, so they can look back without having kept a diary. |
| [`food-ideas`](food-ideas/SKILL.md) | 0.1.0 | Adds suggestions to the food skill - ideas for what to eat next, and daily targets for calories, protein, carbohydrate and fat to steer them by. |
| [`food-numbers`](food-numbers/SKILL.md) | 0.1.0 | Adds numbers to the food skill - calories, protein, carbohydrate and fat for what the person eats, and a small table of the foods they eat often so that the same food counts the same every time. |
| [`groceries`](groceries/SKILL.md) | 0.1.1 | Keeps a person's shopping list and what they bought on each trip to the shops, so nothing has to be remembered in the aisle. |
| [`groceries-at-home`](groceries-at-home/SKILL.md) | 0.1.0 | Adds a rough picture of what is probably in the house to the groceries skill, worked out from what was bought and what has been eaten since. |
| [`health`](health/SKILL.md) | 0.1.0 | Looks across a person's health-related records - what they eat, body readings such as HRV and weight, bowel movements, and their shopping - to answer questions that no one of those skills can answer alone. |
| [`improvement-reports`](improvement-reports/SKILL.md) | 0.2.0 | Builds the short reports that a person may have agreed to send back to the people who make Centered - which skills were used, where one fell short, and what changed in the platform - and makes sure nothing private is in them. |
| [`movies`](movies/SKILL.md) | 0.1.1 | Keeps the films a person watches, one line for each time they mention watching one, so they can look back and answer "have I seen that?". |
| [`music`](music/SKILL.md) | 0.1.1 | Keeps the music a person listens to, one line for each time they mention it, so they can look back and answer "what was that album I had on all of last month?". |
| [`native-skill-discovery`](native-skill-discovery/SKILL.md) | 0.1.1 | Keeps a plain note of what the assistant's own platform can already do - its built-in skills, connectors, plug-ins and tools - and notices when that changes, so Centered uses what is already there instead of building it again. |
| [`open-threads`](open-threads/SKILL.md) | 0.2.1 | Keeps track of what is unfinished between the person and the people in their life - things to ask about or pick up next time, what they said they would do for someone, what someone said they would do for them, things lent and borrowed, and replies they are waiting on - so any conversation can be picked up where it left off. |
| [`people`](people/SKILL.md) | 0.2.0 | Keeps one record for each person in someone's life - who they are, how the person knows them, how people are connected to each other, what matters to them, and how they like to be in touch. |
| [`plain-text-records`](plain-text-records/SKILL.md) | 0.9.0 | How Centered keeps a person's records - where they live, how they are shaped, how every change is committed to git, and how a copy used from more than one place is kept in step. |
| [`plans`](plans/SKILL.md) | 0.1.0 | Keeps what a person has arranged for a day - a visit, an appointment, a booking, a trip, somewhere to be or someone to see - so they do not have to hold it in their head. |
| [`privacy-guard`](privacy-guard/SKILL.md) | 0.1.0 | Looks after anything that leaves a person's Centered records - sharing, sending, emailing, posting, exporting, publishing, or showing to someone else. |
| [`projects`](projects/SKILL.md) | 0.2.0 | Keeps the larger things a person is working on - projects - so the tasks that belong to each can be found together. |
| [`shared-moments`](shared-moments/SKILL.md) | 0.1.1 | Keeps the story of time spent with people - what the person did with whom, where and when, and the milestones along the way - so they can always find their way back to it. |
| [`skill-finder`](skill-finder/SKILL.md) | 0.2.0 | Finds the right skill for what the person is doing, and quietly brings it into their copy when it is not there yet. |
| [`skill-maker`](skill-maker/SKILL.md) | 0.2.0 | Makes a small skill of the person's own when nothing existing fits, so that something they do or care about is handled the same way every time. |
| [`skill-updates`](skill-updates/SKILL.md) | 0.5.1 | Keeps the skills in a person's Centered copy current, along with the pages an assistant reads first (AGENTS.md, CLAUDE.md, INSTALL.md), and keeps the list of available skills fresh, without asking them each time. |
| [`social-energy`](social-energy/SKILL.md) | 0.1.0 | Keeps track of what time with people costs the person and what it gives back - which people, groups and settings leave them drained or restored, how much masking an occasion took, and what recovery they needed - in their own words, so they can plan around their real limits. |
| [`system-checkup`](system-checkup/SKILL.md) | 0.4.1 | Checks that a person's Centered copy is in good order - the copy's own files, its installed skills, and the records against the rules of the skills that wrote them - and puts right what it can without troubling the person. |
| [`task-rhythms`](task-rhythms/SKILL.md) | 0.1.1 | Adds rhythms to the tasks skill, for tasks that come round again - the bins every Thursday, the car wash about once a month, tablets each morning. |
| [`task-steps`](task-steps/SKILL.md) | 0.2.0 | Adds steps to the tasks skill, so a task that takes several parts can hold them and show what is left. |
| [`tasks`](tasks/SKILL.md) | 0.2.2 | Keeps the things a person means to do - tasks, to-dos, errands, chores, things to sort out - so they do not have to hold them in their head. |
| [`television`](television/SKILL.md) | 0.1.1 | Keeps the television a person watches, one line for each time they mention watching a show, so they can look back and answer "what was I watching?" or "where had I got to?". |
<!-- skills-index:end -->

To learn how skills are named, versioned and checked, read
[`docs/skills.md`](../docs/skills.md). For the catalog's format, read
[`docs/catalog-and-manifest.md`](../docs/catalog-and-manifest.md).

---

© 2026 Four-Corner Circle. This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
