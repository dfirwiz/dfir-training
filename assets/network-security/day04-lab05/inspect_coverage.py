"""Display which synthetic observation rows are visible at selected points."""
import argparse
import json
from pathlib import Path


def inspect(data, points):
    valid = set(data["points"])
    selected = set(points)
    if selected - valid:
        raise ValueError("unknown observation point")
    rows = data["observations"]
    if len({row["id"] for row in rows}) != len(rows):
        raise ValueError("duplicate observation ID")
    if any(row["point"] not in valid for row in rows):
        raise ValueError("observation references an unknown point")
    visible = [row for row in rows if row["point"] in selected]
    return dict(
        points=sorted(selected), visible=[row["id"] for row in visible],
        withheld=[row["id"] for row in rows if row["point"] not in selected],
        outcome_observations=[row["id"] for row in visible if row["outcome"] is True],
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("points", nargs="+")
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"))
        result = inspect(data, args.points)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
