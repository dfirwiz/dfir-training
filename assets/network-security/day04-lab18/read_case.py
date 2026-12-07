"""Report independent evidence fields for a synthetic payment reference."""
import argparse
import json
from pathlib import Path

MAILBOX = ("rule_created", "rule_changed", "permission_changed", "app_consent")
FINANCE = ("draft", "approved", "sent")
BANK = ("bank_received", "recall_requested", "recall_completed")
ALLOWED = {
    "mailbox": MAILBOX, "approval": ("independently_verified",),
    "finance": FINANCE, "bank": BANK,
}


def read_case(data, transaction):
    identifiers = set()
    events = set()
    for row in data["records"]:
        identifier, source, event = row["id"], row["source"], row["event"]
        if identifier in identifiers:
            raise ValueError("event ID must be unique")
        identifiers.add(identifier)
        if event not in ALLOWED.get(source, ()):
            raise ValueError("event does not belong to that source")
        if row["transaction"] == transaction:
            events.add(event)
    if not events:
        raise ValueError("transaction not present")
    return {
        "mailbox_events": [event for event in MAILBOX if event in events],
        "independent_verification": "independently_verified" in events,
        "payment_evidence": [event for event in FINANCE + BANK if event in events],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("transaction")
    args = parser.parse_args()
    try:
        source = json.loads(args.file.read_text(encoding="utf-8"))
        print(json.dumps(read_case(source, args.transaction), indent=2))
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.error(str(error))
