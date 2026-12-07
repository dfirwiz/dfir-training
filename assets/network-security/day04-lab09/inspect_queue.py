"""Triage synthetic descriptions without querying or changing any system."""
import argparse
import json
from pathlib import Path


ORDER = {"escalate": 0, "fast_verify": 1, "verify": 2, "routine": 3}


def inspect(data):
    rows = []
    ids = set()
    for alert in data["alerts"]:
        identifier = alert["id"]
        tier, stage = alert["tier"], alert["stage"]
        ongoing, approved = alert["ongoing"], alert["approved"]
        origins = alert["origins"]
        if identifier in ids:
            raise ValueError("duplicate alert ID")
        ids.add(identifier)
        if tier not in ("critical", "ordinary", "unknown") or stage not in ("attempt", "session", "effect"):
            raise ValueError("unknown tier or observed stage")
        if type(ongoing) is not bool or type(approved) is not bool:
            raise ValueError("ongoing and approved must be booleans")
        if not isinstance(origins, list) or any(not isinstance(item, str) or not item.strip() for item in origins):
            raise ValueError("origins must identify the original sources")
        count = len(set(origins))
        if tier == "critical" and stage == "effect" and ongoing and count >= 2:
            label = "escalate"
        elif tier in ("critical", "unknown") or stage == "effect":
            label = "fast_verify"
        elif stage == "attempt" and approved:
            label = "routine"
        else:
            label = "verify"
        rows.append(dict(id=identifier, label=label, unique_origins=count))
    return sorted(rows, key=lambda row: ORDER[row["label"]])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(inspect(json.loads(args.file.read_text(encoding="utf-8"))), indent=2))
    except ValueError as error:
        parser.error(str(error))
