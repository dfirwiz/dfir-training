"""Check PRI arithmetic and UTF-8 lengths in the fictional Syslog examples."""
import argparse
import json
import re
from pathlib import Path


def describe(message):
    prefix = re.match(r"<(0|[1-9][0-9]{0,2})>", message)
    if not prefix or int(prefix[1]) > 191:
        raise ValueError("Expected a valid PRI at the beginning of the example")
    pri = int(prefix[1])
    facility, severity = divmod(pri, 8)
    return {
        "pri": pri,
        "facility": facility,
        "severity": severity,
        "characters": len(message),
        "utf8_bytes": len(message.encode("utf-8")),
    }


def analyze(examples):
    sample = examples["framing_example"]
    payload_bytes = len(sample.encode("utf-8"))
    prefix = f"{payload_bytes} "
    return {
        "messages": [describe(message) for message in examples["messages"]],
        "payload_bytes": payload_bytes,
        "frame": len(prefix.encode("ascii")) + payload_bytes,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    result = analyze(json.loads(parser.parse_args().file.read_text(encoding="utf-8")))
    print(json.dumps(result, indent=2))
