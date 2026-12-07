"""List observed stages from pre-grouped synthetic metadata."""
import argparse
import json
from pathlib import Path

STAGES = (
    "delivered", "scanner_request", "page_request", "post_request",
    "submission_confirmed", "linked_signin",
)


def read_stages(data, case):
    identifiers = set()
    confirmed = set()
    for row in data["records"]:
        identifier, stage = row["id"], row["stage"]
        if identifier in identifiers:
            raise ValueError("event ID must be unique")
        identifiers.add(identifier)
        if stage not in STAGES:
            raise ValueError("unknown stage")
        if row["case"] == case:
            confirmed.add(stage)
    if not confirmed:
        raise ValueError("case not present")
    return {
        "seen": [stage for stage in STAGES if stage in confirmed],
        "unobserved": [stage for stage in STAGES if stage not in confirmed],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("case")
    args = parser.parse_args()
    try:
        source = json.loads(args.file.read_text(encoding="utf-8"))
        print(json.dumps(read_stages(source, args.case), indent=2))
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.error(str(error))
