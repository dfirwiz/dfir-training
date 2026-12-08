"""Summarize a supplied synthetic event sheet without accessing any service."""

import argparse
import csv
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


def instant(value):
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("time must have an explicit UTC offset")
    return parsed.astimezone(timezone.utc)


def summarize(path, reference, start, end):
    if start >= end:
        raise ValueError("start must precede end")
    required = {
        "record_id", "occurred_at", "origin_key", "reported_by",
        "case_ref", "stage", "result",
    }
    seen_records = set()
    unique_events = {}
    matched = 0
    with path.open(encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source)
        fields = reader.fieldnames or []
        if len(fields) != len(required) or set(fields) != required:
            raise ValueError("unexpected event sheet columns")
        for row in reader:
            if set(row) != required or any(not value or not value.strip() for value in row.values()):
                raise ValueError(f"empty or extra field on line {reader.line_num}")
            record_id = row["record_id"]
            if record_id in seen_records:
                raise ValueError(f"duplicate record ID: {record_id}")
            seen_records.add(record_id)
            occurred_at = instant(row["occurred_at"])
            if row["case_ref"] != reference or not start <= occurred_at < end:
                continue
            matched += 1
            origin = row["origin_key"]
            signature = (occurred_at, row["stage"], row["result"])
            if unique_events.setdefault(origin, signature) != signature:
                raise ValueError(f"conflicting copies of event: {origin}")

    stages = Counter((stage, result) for _, stage, result in unique_events.values())
    return {
        "matched_rows": matched,
        "unique_origin_events": len(unique_events),
        "stage_counts": {
            f"{stage}/{result}": count for (stage, result), count in sorted(stages.items())
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sheet", type=Path, help="path to the local synthetic CSV")
    parser.add_argument("--ref", required=True, help="exact case reference in the sheet")
    parser.add_argument("--start", required=True, help="inclusive ISO 8601 time with offset")
    parser.add_argument("--end", required=True, help="exclusive ISO 8601 time with offset")
    args = parser.parse_args()
    try:
        result = summarize(args.sheet, args.ref, instant(args.start), instant(args.end))
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
