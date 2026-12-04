"""Count fictional event rows in a UTC window without changing the input."""
import argparse
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path


def utc(text):
    value = datetime.fromisoformat(text)
    if value.utcoffset() is None:
        raise ValueError("timestamp requires a UTC offset")
    return value.astimezone(timezone.utc)


def inspect(rows, start, minutes):
    end = start + timedelta(minutes=minutes)
    all_events = {}
    selected = []
    for row in rows:
        when = utc(row["time"])
        key = (row["source"], row["id"])
        normalized = dict(row, time=when.isoformat())
        if key in all_events and all_events[key] != normalized:
            raise ValueError(f"conflicting event content: {key}")
        all_events[key] = normalized
        if start <= when < end:
            selected.append((when, key))

    unique = sorted(set(selected))
    return dict(
        start=start.isoformat(), end=end.isoformat(), selected=len(selected),
        unique=len(unique), duplicates=len(selected) - len(unique),
        events=[all_events[key] for _, key in unique],
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("start")
    parser.add_argument("minutes", type=int)
    args = parser.parse_args()
    if not 1 <= args.minutes <= 1440:
        parser.error("minutes must be from 1 to 1440")
    try:
        rows = json.loads(args.file.read_text(encoding="utf-8"))
        result = inspect(rows, utc(args.start), args.minutes)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
