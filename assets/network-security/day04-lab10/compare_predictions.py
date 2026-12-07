"""Compare two predictions on synthetic integer triples."""
import argparse
import json
from pathlib import Path


def inspect(data):
    rows = []
    for triple in data["triples"]:
        if not isinstance(triple, list) or len(triple) != 3 or any(type(n) is not int for n in triple):
            raise ValueError("each test must contain three integers")
        a, b, c = triple
        increasing = a < b < c
        step_three = b - a == 3 and c - b == 3
        rows.append(dict(
            triple=triple, increasing=increasing, step_three=step_three,
            distinguishes=increasing != step_three,
        ))
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(inspect(json.loads(args.file.read_text(encoding="utf-8"))), indent=2))
    except ValueError as error:
        parser.error(str(error))
