"""Compare observations from fictional local and central log lookups."""
import json
from pathlib import Path
import sys


def compare(row):
    local, central = row["local"], row["central"]
    for value in (local, central):
        if type(value) is not bool and value is not None:
            raise ValueError("Observations must be true, false, or null")
    if local is None or central is None:
        status = "insufficient_coverage"
    elif local and central:
        status = "seen_in_both"
    elif local:
        status = "check_central_path"
    elif central:
        status = "check_local_retention"
    else:
        status = "check_generation_and_retention"
    return {"id": row["id"], "status": status}


if __name__ == "__main__":
    rows = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(json.dumps([compare(row) for row in rows], indent=2))
