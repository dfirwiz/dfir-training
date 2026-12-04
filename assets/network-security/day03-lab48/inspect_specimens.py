"""Inspect bounded synthetic hex specimens in memory, without rendering them."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from zlib import crc32


PNG = bytes.fromhex("89 50 4E 47 0D 0A 1A 0A")


def inspect_png(data):
    if data == PNG:
        return "signature_only", []
    offset = len(PNG)
    chunks = []
    while offset < len(data):
        if offset + 12 > len(data):
            return "truncated_chunk", chunks
        size = int.from_bytes(data[offset:offset + 4], "big")
        end = offset + 12 + size
        if end > len(data):
            return "truncated_chunk", chunks
        kind = data[offset + 4:offset + 8]
        if len(chunks) == 0 and (kind != b"IHDR" or size != 13):
            return "unexpected_header", chunks
        expected = int.from_bytes(data[end - 4:end], "big")
        valid_crc = crc32(data[offset + 4:end - 4]) == expected
        chunks.append(dict(
            offset=offset, data_bytes=size,
            kind=kind.decode("ascii", errors="replace"), crc_match=valid_crc,
        ))
        if not valid_crc:
            return "crc_mismatch", chunks
        if kind == b"IEND":
            if size or not any(chunk["kind"] == "IDAT" for chunk in chunks):
                return "unexpected_end", chunks
            return ("structure_checked" if end == len(data) else "trailing_bytes"), chunks
        offset = end
    return "missing_end", chunks


def bounded_bytes(row):
    data = bytes.fromhex(row["hex"])
    if len(data) > 65536:
        raise ValueError("specimen exceeds 65536 bytes")
    if row["range"] not in ("full", "prefix"):
        raise ValueError("range must be full or prefix")
    return data


def inspect(data, specimen_id):
    if len({r["id"] for r in data}) != len(data):
        raise ValueError("duplicate specimen ID")
    index = {row["id"]: row for row in data}
    if specimen_id not in index or "A" not in index:
        raise ValueError("specimen ID and baseline A must exist")
    row, baseline = index[specimen_id], index["A"]
    raw, ref = bounded_bytes(row), bounded_bytes(baseline)
    h, ref_h = sha256(raw).hexdigest(), sha256(ref).hexdigest()
    if row["range"] != "full" or baseline["range"] != "full":
        comparison = "incomparable_scope"
    elif len(raw) == len(ref) and h == ref_h:
        comparison = "same_bytes"
    else:
        comparison = "different_bytes"
    chunks, printable = [], None
    if raw.startswith(PNG):
        state, chunks = inspect_png(raw)
    elif raw and all(b in (9, 10, 13) or 32 <= b <= 126 for b in raw):
        state, printable = "printable_text", raw.decode("ascii")
    else:
        state = "unclassified"
    return dict(
        id=specimen_id, name=row["name"], range=row["range"], size=len(raw),
        sha256=h, format_check=state, chunks=chunks, text=printable, comparison=comparison,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("specimen")
    args = parser.parse_args()
    try:
        if args.file.stat().st_size > 1048576:
            raise ValueError("training JSON exceeds 1 MiB")
        data = json.loads(args.file.read_text(encoding="utf-8"))
        result = inspect(data, args.specimen)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
