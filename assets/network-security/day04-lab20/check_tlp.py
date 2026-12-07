"""Compare a fixed synthetic recipient classification with a TLP 2.0 label."""
import argparse
import json
from pathlib import Path

RECIPIENTS = frozenset(("participant", "internal", "client", "peer", "public"))
SCOPE = {
    "TLP:RED": {"participant"},
    "TLP:AMBER+STRICT": {"participant", "internal"},
    "TLP:AMBER": {"participant", "internal", "client"},
    "TLP:GREEN": {"participant", "internal", "peer"},
    "TLP:CLEAR": RECIPIENTS,
}
NEED = {"TLP:AMBER", "TLP:AMBER+STRICT"}


def review(data, identifier):
    selected = [row for row in data["shares"] if row["id"] == identifier]
    if len(selected) != 1:
        raise ValueError("one matching share ID is required")
    row = selected[0]
    label, recipient, need = row["label"], row["recipient"], row["need_to_know"]
    if label not in SCOPE or recipient not in RECIPIENTS or type(need) is not bool:
        raise ValueError("unexpected label, recipient or need-to-know value")
    return {
        "label": label,
        "recipient": recipient,
        "within_label": recipient in SCOPE[label] and (label not in NEED or need),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("id")
    args = parser.parse_args()
    try:
        source = json.loads(args.file.read_text(encoding="utf-8"))
        print(json.dumps(review(source, args.id), indent=2))
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.error(str(error))
