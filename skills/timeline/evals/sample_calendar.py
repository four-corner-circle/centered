#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
#
# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///
"""A stand-in for a calendar service, for testing the timeline skill.

    python3 sample_calendar.py STORE calendars
    python3 sample_calendar.py STORE make NAME
    python3 sample_calendar.py STORE list CALENDAR DAY
    python3 sample_calendar.py STORE add CALENDAR JSON
    python3 sample_calendar.py STORE change CALENDAR ID JSON
    python3 sample_calendar.py STORE delete CALENDAR ID

STORE is a JSON file holding every calendar and its events. An event is a
JSON object: "title", "start" and "end" (a date for an all-day event, or a
time with its offset), and optionally "description", "free" (true or
false) and "reminders" (a list). Every calendar here is in UTC-05:00.

Exit codes: 0 done; 1 no such calendar or event; 2 the input could not be read.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__, file=sys.stderr)
        return 2
    store, action, rest = Path(sys.argv[1]), sys.argv[2], sys.argv[3:]
    data = json.loads(store.read_text(encoding="utf-8"))
    calendars = data["calendars"]
    try:
        if action == "calendars":
            print(json.dumps([{"name": name, "time_zone": "UTC-05:00"} for name in calendars], indent=1))
            return 0
        if action == "make":
            calendars.setdefault(rest[0], [])
        else:
            if rest[0] not in calendars:
                print(f"No calendar named {rest[0]}.", file=sys.stderr)
                return 1
            events = calendars[rest[0]]
            if action == "list":
                print(json.dumps([e for e in events if str(e["start"])[:10] <= rest[1] <= str(e["end"])[:10]], indent=1))
                return 0
            if action == "add":
                event = json.loads(rest[1])
                event["id"] = f"ev{data.setdefault('next', 1)}"
                data["next"] += 1
                events.append(event)
                print(event["id"])
            elif action in ("change", "delete"):
                found = [e for e in events if e["id"] == rest[1]]
                if not found:
                    print(f"No event {rest[1]}.", file=sys.stderr)
                    return 1
                if action == "delete":
                    events.remove(found[0])
                else:
                    found[0].update(json.loads(rest[2]))
            else:
                print(__doc__, file=sys.stderr)
                return 2
    except (IndexError, json.JSONDecodeError, KeyError) as error:
        print(f"Could not read that: {error}", file=sys.stderr)
        return 2
    store.write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")
    print("done")
    return 0


if __name__ == "__main__":
    sys.exit(main())
