"""Compare the stated facts and policy outcomes in a fictional JSON file."""
import argparse
import json
from pathlib import Path


def evaluate(row):
    conditions = [row[key] for key in ("covered", "sensitive", "unapproved")]
    if any(value is not None and type(value) is not bool for value in conditions):
        raise ValueError("Conditions must be true, false or null")
    match = False if False in conditions else None if None in conditions else True
    return {
        "id": row["id"],
        "match": match,
        "reported_action": row["reported_action"],
        "receipt": row["receipt"],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    path = parser.parse_args().input
    rows = json.loads(path.read_text(encoding="utf-8"))
    print(json.dumps([evaluate(row) for row in rows], indent=2))
