"""Count conflicts in an offline, synthetic evidence matrix."""
import argparse
import json
from pathlib import Path


def compare(data, excluded):
    hypotheses = data["hypotheses"]
    if not hypotheses or len(set(hypotheses)) != len(hypotheses):
        raise ValueError("hypothesis IDs must be present and unique")
    conflicts = dict.fromkeys(hypotheses, 0)
    seen = set()
    for row in data["evidence"]:
        identifier, marks = row["id"], row["marks"]
        if identifier in seen or len(marks) != len(hypotheses):
            raise ValueError("evidence IDs must be unique and widths must match")
        if any(mark not in ("+", "-", "?") for mark in marks):
            raise ValueError("expected +, - or ?")
        seen.add(identifier)
        if identifier not in excluded:
            for name, mark in zip(hypotheses, marks):
                conflicts[name] += mark == "-"
    if excluded - seen:
        raise ValueError("unknown evidence ID")
    if not (seen - excluded):
        raise ValueError("at least one evidence row must remain")
    lowest = min(conflicts.values())
    return dict(conflicts=conflicts, fewest_conflicts=[
        name for name, conflicts_count in conflicts.items() if conflicts_count == lowest
    ])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--exclude", action="append", default=[])
    args = parser.parse_args()
    try:
        matrix = json.loads(args.file.read_text(encoding="utf-8"))
        print(json.dumps(compare(matrix, set(args.exclude)), indent=2))
    except (OSError, KeyError, ValueError, TypeError) as error:
        parser.error(str(error))
