"""Locate markers and basic printable rows in synthetic hex text."""
import argparse
import json
from pathlib import Path
import re


MARKS = {
    "PNG": bytes.fromhex("89 50 4E 47 0D 0A 1A 0A"),
    "PDF": b"%PDF-",
}


def inspect(row, minimum):
    data = bytes.fromhex(row["hex"])
    marks = [
        dict(label=label, offset=m.start(), place="interior" if m.start() else "start")
        for label, token in MARKS.items()
        for m in re.finditer(re.escape(token), data)
    ]
    count = str(minimum).encode("ascii")
    patterns = {
        "ascii": rb"[\x20-\x7e]{" + count + b",}",
        "utf16le": rb"(?:[\x20-\x7e]\x00){" + count + b",}",
        "utf16be": rb"(?:\x00[\x20-\x7e]){" + count + b",}",
    }
    codecs = {"ascii": "ascii", "utf16le": "utf-16-le", "utf16be": "utf-16-be"}
    runs = {
        encoding: [
            dict(offset=match.start(), text=match.group().decode(codecs[encoding]))
            for match in re.finditer(pattern, data)
        ]
        for encoding, pattern in patterns.items()
    }
    return dict(id=row["id"], size=len(data), marks=marks, runs=runs)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("minimum", type=int)
    args = parser.parse_args()
    if not 1 <= args.minimum <= 256:
        parser.error("minimum must be from 1 to 256")
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"))
        result = [inspect(row, args.minimum) for row in data]
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
