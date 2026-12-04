"""Compare the stages of a fictional log collection pipeline as of a cutoff."""
import argparse
from collections import Counter
from datetime import datetime
import json
from pathlib import Path


def instant(value):
    parsed = datetime.fromisoformat(value)
    if parsed.utcoffset() is None:
        raise ValueError("timestamps require a UTC offset")
    return parsed


def inspect(rows, cutoff):
    stages = {name: Counter() for name in ("source", "collector", "indexed", "reject")}
    for row in rows:
        if instant(row["time"]) <= cutoff:
            stages[row["stage"]][row["id"]] += 1
    original = stages["source"].keys()
    collector = stages["collector"].keys() & original
    indexed = stages["indexed"].keys() & original
    rejected = (stages["reject"].keys() & original) - indexed
    observed_downstream = stages["collector"].keys() | stages["indexed"].keys() | stages["reject"].keys()
    return dict(
        source_count=len(original),
        collector_rows=sum(stages["collector"][key] for key in collector),
        collector_distinct=len(collector),
        indexed_distinct=len(indexed),
        duplicates=sorted(key for key in collector if stages["collector"][key] > 1),
        rejected=sorted(rejected),
        received_only=sorted(collector - indexed - rejected),
        source_only=sorted(original - observed_downstream),
        without_source=sorted(observed_downstream - original),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("cutoff")
    args = parser.parse_args()
    try:
        rows = json.loads(args.file.read_text(encoding="utf-8"))
        result = inspect(rows, instant(args.cutoff))
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
