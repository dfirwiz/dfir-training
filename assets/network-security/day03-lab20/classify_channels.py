"""Classify the fictional channel/ID examples used in this lesson."""
import argparse
import json
from pathlib import Path

CODE_INTEGRITY = "Microsoft-Windows-CodeIntegrity/Operational"
DEFENDER = "Microsoft-Windows-Windows Defender/Operational"
EXAMPLES = {
    (CODE_INTEGRITY, 3076): "audit",
    (CODE_INTEGRITY, 3077): "block",
    (DEFENDER, 1125): "audit",
    (DEFENDER, 1126): "block",
    ("Security", 4946): "policy_change",
}


def classify(row):
    event_id = row["event_id"]
    if type(event_id) is not int:
        raise ValueError("event_id must be an integer")
    return {"id": row["id"], "status": EXAMPLES.get((row["channel"], event_id), "unmapped")}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    rows = json.loads(parser.parse_args().file.read_text(encoding="utf-8"))
    print(json.dumps([classify(row) for row in rows], indent=2))
