"""Group and enrich fictional authentication logs for a chart, using only local input."""
import argparse
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path


OUTCOMES = ("success", "failure", "unknown")


def instant(text):
    moment = datetime.fromisoformat(text)
    if moment.utcoffset() is None:
        raise ValueError("timestamps require a UTC offset")
    return moment.astimezone(timezone.utc)


def bucket_start(moment, width):
    midnight = moment.replace(hour=0, minute=0, second=0, microsecond=0)
    minutes = (moment - midnight).seconds // 60
    return midnight + timedelta(minutes=minutes // width * width)


def asset_status(address, moment, assets):
    matches = [
        row for row in assets
        if row["ip"] == address and instant(row["start"]) <= moment < instant(row["end"])
    ]
    state = {0: "missing", 1: "matched"}.get(len(matches), "ambiguous")
    return state, sorted({row["asset"] for row in matches})


def inspect(data, width):
    seen = {}
    buckets = {}
    events = []
    duplicates = excluded = 0
    for row in data["events"]:
        key = row["source"], row["event_id"]
        if key in seen:
            if row != seen[key]:
                raise ValueError(f"conflicting event evidence: {key}")
            duplicates += 1
            continue
        seen[key] = row
        if row["category"] != "authentication":
            excluded += 1
            continue

        moment = instant(row["time"])
        start = bucket_start(moment, width).isoformat()
        outcome = row["outcome"] if row["outcome"] in OUTCOMES else "unknown"
        counts = buckets.setdefault(start, dict.fromkeys(OUTCOMES, 0))
        counts[outcome] += 1
        state, assets = asset_status(row["ip"], moment, data["assets"])
        events.append(dict(
            source=key[0], event_id=key[1], time=row["time"], ip=row["ip"], outcome=outcome,
            bucket=start, asset_state=state, asset_ids=assets,
        ))
    return dict(
        accepted_rows=len(events), duplicates=duplicates, excluded=excluded, events=events,
        buckets=[dict(start=start, **buckets[start]) for start in sorted(buckets)],
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("minutes", type=int)
    args = parser.parse_args()
    if not 1 <= args.minutes <= 1440:
        parser.error("minutes must be from 1 to 1440")
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"))
        result = inspect(data, args.minutes)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
