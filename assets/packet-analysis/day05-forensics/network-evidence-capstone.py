#!/usr/bin/env python3
"""Triage an original synthetic network evidence table. No network or packet I/O."""

import argparse
from collections import Counter
from csv import DictReader
from datetime import datetime, timedelta


FLOWS = """id,start,end,src,dst,proto,dport,ip_bytes,sensor,visibility
g01,15:04:10,15:04:15,198.51.100.24,192.0.2.10,tcp,80,25000,edge,full
g02,15:05:00,15:05:08,192.0.2.10,203.0.113.53,udp,53,9000,edge,full
g03,15:05:40,15:05:52,192.0.2.10,192.0.2.22,tcp,22,4200,east,full
g04,15:06:00,15:06:55,192.0.2.22,203.0.113.70,tcp,443,18000000,edge,midstream
g05,15:07:00,15:07:40,192.0.2.35,203.0.113.80,tcp,443,5900000,edge,full
g06,15:07:55,15:08:00,192.0.2.10,203.0.113.90,tcp,443,100000,edge,full
"""

EVIDENCE = """id,time,source,flow,observation
a01,15:04:11,web,g01,upload accepted
a02,15:04:14,web,g01,protected object response
a03,15:05:03,dns,g02,replies outside approved resolver path
a04,15:05:49,auth,g03,session accepted
a05,15:05:57,endpoint,g03,sensitive directory read
a06,15:06:03,endpoint,g04,socket linked to same login
a07,15:07:03,change,g05,approved transfer
"""


def rows(table):
    return list(DictReader(table.splitlines()))


def triage(degraded):
    flows = rows(FLOWS)
    evidence = rows(EVIDENCE)
    outbound = [row for row in flows if row["sensor"] == "edge"
                and row["src"].startswith("192.0.2.")
                and not row["dst"].startswith("192.0.2.")
                and row["proto"] == "tcp" and row["dport"] == "443"]
    sent = Counter()
    for row in outbound:
        sent[row["src"]] += int(row["ip_bytes"])
    asset, amount = sent.most_common(1)[0]
    total = sum(sent.values())
    candidate = next(row for row in outbound if row["src"] == asset)
    assert (candidate["id"], amount, total) == ("g04", 18_000_000, 24_000_000)
    print(f"outbound TCP/443: {amount} / {total} B = {amount / total:.0%}; {asset}")
    print("candidate visibility:", candidate["visibility"])

    if degraded:
        evidence = [row for row in evidence if row["source"] != "endpoint"]
    by_id = {row["id"]: row for row in evidence}
    by_flow = {row["id"]: row for row in flows}
    assert all(row["flow"] in by_flow for row in evidence)
    accepted = datetime.strptime(by_id["a04"]["time"], "%H:%M:%S")
    first_seen = datetime.strptime(candidate["start"], "%H:%M:%S")
    delta = first_seen - accepted
    assert delta == timedelta(seconds=11)
    print(f"g03 authentication to g04 first observation: {int(delta.total_seconds())} s")
    print("same-login socket evidence:", "present" if "a06" in by_id else "missing")
    print("exact transmitted objects: unverified")
    assert ("a06" in by_id) != degraded
    print("evidence IDs:", ", ".join(row["id"] for row in evidence))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--without-endpoint", action="store_true",
                        help="Remove endpoint records and compare what can still be attributed.")
    triage(parser.parse_args().without_endpoint)
