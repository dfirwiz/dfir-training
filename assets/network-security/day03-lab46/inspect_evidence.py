"""Compare synthetic byte ranges without executing or transmitting files."""
import argparse
from hashlib import sha256
import json
from pathlib import Path


def inspect(data):
    reference = data["reference"].encode("ascii")
    reference_hash = sha256(reference).hexdigest()
    rows = []
    for row in data["observations"]:
        observed = row["ascii"].encode("ascii")
        extent = row["range"]
        observed_hash = sha256(observed).hexdigest()
        if extent == "prefix":
            comparison = "incomparable_scope"
        elif extent == "full":
            comparison = "same_bytes" if len(reference) == len(observed) and reference_hash == observed_hash else "different_bytes"
        else:
            raise ValueError(f"unknown range: {extent}")
        rows.append(dict(
            id=row["id"], name=row["name"], range=extent,
            size=len(observed), sha256=observed_hash, comparison=comparison,
        ))
    return dict(reference_size=len(reference), reference_sha256=reference_hash, observations=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"))
        result = inspect(data)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
