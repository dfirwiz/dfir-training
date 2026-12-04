"""Check references and group synthetic events for an analyst handoff."""
import argparse
from collections import defaultdict
from datetime import datetime, timezone
import json
from pathlib import Path


def instant(text):
    dt = datetime.fromisoformat(text)
    if dt.utcoffset() is None:
        raise ValueError("timestamp needs a UTC offset")
    return dt.astimezone(timezone.utc)


def inspect(data):
    rows = {}
    groups = defaultdict(list)
    unscoped = []
    for row in sorted(data["records"], key=lambda item: (instant(item["time"]), item["id"])):
        record_id = row["id"]
        if record_id in rows:
            raise ValueError(f"duplicate record ID: {record_id}")
        rows[record_id] = row
        key = (row["host"], row["boot"], row["session"])
        if any(part is None or part == "" for part in key):
            unscoped.append(record_id)
        else:
            groups[key].append(record_id)

    questions = []
    for question in data["questions"]:
        if question["state"] not in ("open", "checked"):
            raise ValueError("question state must be open or checked")
        if any(key not in rows for key in question["evidence"]):
            raise ValueError(f"evidence reference missing: {question['id']}")
        questions.append(question)

    return dict(
        records=len(rows),
        groups=[dict(host=host, boot=boot, session=session, ids=ids)
                for (host, boot, session), ids in sorted(groups.items())],
        unscoped=unscoped, open_questions=sum(q["state"] == "open" for q in questions),
        questions=questions,
    )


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
