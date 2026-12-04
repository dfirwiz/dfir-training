"""Count fictional alert rows, source events, observed sessions and target assets."""
import argparse
from collections import defaultdict
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path


def instant(text):
    value = datetime.fromisoformat(text)
    if value.utcoffset() is None:
        raise ValueError("timestamp needs a UTC offset")
    return value.astimezone(timezone.utc)


def inspect(rows, start, minutes):
    end = start + timedelta(minutes=minutes)
    selected = defaultdict(list)
    seen = {}
    for row in rows:
        when = instant(row["time"])
        event_key = (row["source"], row["event_id"])
        item = dict(row, time=when.isoformat())
        if event_key in seen and seen[event_key] != item:
            raise ValueError(f"conflicting event content: {event_key}")
        seen[event_key] = item
        if start <= when < end:
            selected[row["kind"]].append(event_key)

    groups = []
    for kind, keys in sorted(selected.items()):
        events = [seen[key] for key in set(keys)]
        sessions = {(row["source"], row["session"]) for row in events if row["session"] is not None}
        assets = {row["asset"] for row in events if row["asset"] is not None}
        groups.append(dict(
            kind=kind, rows=len(keys), events=len(events), observed_sessions=len(sessions),
            without_session=sum(row["session"] is None for row in events), assets=len(assets),
        ))
    return dict(start=start.isoformat(), end=end.isoformat(), groups=groups)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("start")
    parser.add_argument("minutes", type=int)
    opts = parser.parse_args()
    if not 1 <= opts.minutes <= 1440:
        parser.error("minutes must be from 1 to 1440")
    try:
        rows = json.loads(opts.file.read_text(encoding="utf-8"))
        result = inspect(rows, instant(opts.start), opts.minutes)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
