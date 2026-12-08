"""List confirmed states from synthetic records, entirely offline."""
import argparse
import json
from pathlib import Path

STATES = {
    "submission": ("request", "received", "published", "third_party_access", "removal_confirmed"),
    "containment": ("requested", "a_applied", "b_applied", "followup_checked"),
}


def summarize(data, identifier):
    selected = [row for row in data["cases"] if row["id"] == identifier]
    if len(selected) != 1:
        raise ValueError("one matching case ID is required")
    row = selected[0]
    states = STATES[row["type"]]
    observed = row["events"]
    if not isinstance(observed, list) or any(event not in states for event in observed):
        raise ValueError("unknown case state")
    return {
        "confirmed": [state for state in states if state in observed],
        "unconfirmed": [state for state in states if state not in observed],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("id")
    args = parser.parse_args()
    try:
        print(json.dumps(summarize(json.loads(args.file.read_text(encoding="utf-8")), args.id), indent=2))
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.error(str(error))
