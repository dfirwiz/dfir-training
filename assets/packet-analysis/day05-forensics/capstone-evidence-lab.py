#!/usr/bin/env python3
"""Analyze synthetic evidence records offline. No packets or network requests."""

import argparse
from collections import Counter
from csv import DictReader
from datetime import datetime, timedelta


TIMELINE = """utc,source,event,asset,ref,result
2026-01-12T09:14:00Z,firewall,probe,mail-gw,n01,blocked
2026-01-12T09:15:45Z,mail,delivery,desk-07,m02,accepted
2026-01-12T09:16:10Z,dns,lookup,desk-07,d03,success
2026-01-12T09:16:14Z,proxy,download,desk-07,w04,success
2026-01-12T09:16:14Z,ids,download-alert,desk-07,w04,matched
2026-01-12T09:16:23Z,endpoint,process-start,desk-07,e05,confirmed
2026-01-12T09:17:04Z,file-audit,read,desk-07,s06,success
2026-01-12T09:17:12Z,proxy,upload,desk-07,p07,blocked
2026-01-12T09:17:18Z,flow,outbound,desk-07,f08,observed
"""

FLOWS = """uid,src,dst,proto,sport,dport,bytes
c01,192.0.2.53,203.0.113.53,6,53000,53,640
c02,192.0.2.17,198.51.100.23,6,53000,53,260
c03,192.0.2.17,192.0.2.6,6,51514,445,1800
c04,192.0.2.6,192.0.2.17,6,445,51514,5200
c05,192.0.2.28,192.0.2.6,6,52514,445,10500
c06,192.0.2.6,192.0.2.28,6,445,52514,500
c07,192.0.2.17,192.0.2.53,17,53001,53,80
c08,192.0.2.28,192.0.2.53,17,53001,53,72
c09,192.0.2.17,192.0.2.6,1,0,0,96
"""

HOST_EVENTS = """raw_utc,host,event,logon_id,object
2026-01-12T11:24:10Z,file-srv,4624,0x31,-
2026-01-12T11:24:22Z,file-srv,4663,0x31,contracts.demo
2026-01-12T11:24:23Z,desk-28,4663,0x31,maintenance.demo
2026-01-12T11:24:24Z,desk-17,4688,0x19,update-demo.exe
2026-01-12T11:24:31Z,desk-17,4657,0x19,startup-setting.demo
"""


def timeline():
    events = list(DictReader(TIMELINE.splitlines()))
    events.sort(key=lambda row: row["utc"])  # these ISO-8601 UTC strings have fixed width
    for row in events:
        print(row["utc"], row["source"], row["event"], row["ref"], row["result"])
    browser_event = next(row for row in events if row["event"] == "download")
    process = next(row for row in events if row["event"] == "process-start")
    delay = datetime.fromisoformat(process["utc"]) - datetime.fromisoformat(browser_event["utc"])
    refs = {row["ref"] for row in events}
    assert len(events) == 9 and len(refs) == 8
    assert delay == timedelta(seconds=9)
    assert [row["result"] for row in events if row["event"] == "upload"] == ["blocked"]
    print(f"rows={len(events)} unique evidence references={len(refs)}")
    print(f"download-to-process seconds={int(delay.total_seconds())}")


def scope():
    flows = list(DictReader(FLOWS.splitlines()))
    counts = Counter(row["proto"] for row in flows)
    approved_dns = {("192.0.2.53", "203.0.113.53")}
    candidates = [
        row["uid"] for row in flows
        if row["proto"] == "6" and row["dport"] == "53"
        and (row["src"], row["dst"]) not in approved_dns
    ]
    peers = Counter()
    for row in flows:
        pair = tuple(sorted((row["src"], row["dst"])))
        internal = all(addr.startswith("192.0.2.") for addr in pair)
        smb_port = "445" in (row["sport"], row["dport"])
        if internal and row["proto"] == "6" and smb_port:
            peers[pair] += int(row["bytes"])
    print("protocol counts:", dict(sorted(counts.items())))
    print("unapproved TCP/53 candidate IDs:", candidates)
    print("internal SMB pair totals:", peers.most_common())
    assert dict(counts) == {"6": 6, "17": 2, "1": 1}
    assert candidates == ["c02"]
    assert [value for _, value in peers.most_common()] == [11000, 7000]

    events = list(DictReader(HOST_EVENTS.splitlines()))
    login = next(row for row in events if row["event"] == "4624")
    key = (login["host"], login["logon_id"])
    joined = [row for row in events if row["event"] == "4663"
              and (row["host"], row["logon_id"]) == key]
    assert len(joined) == 1 and joined[0]["object"] == "contracts.demo"
    workstation = [row for row in events if row["host"] == "desk-17"]
    assert [row["event"] for row in workstation] == ["4688", "4657"]
    assert {row["logon_id"] for row in workstation} == {"0x19"}
    for row in [login, *joined, *workstation]:
        normalized = datetime.fromisoformat(row["raw_utc"]) - timedelta(seconds=4)
        print(normalized.isoformat(), row["host"], row["event"], row["object"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exercise", choices=("timeline", "scope"))
    match parser.parse_args().exercise:
        case "timeline":
            timeline()
        case "scope":
            scope()
