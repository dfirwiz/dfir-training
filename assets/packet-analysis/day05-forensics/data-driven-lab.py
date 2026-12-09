#!/usr/bin/env python3
"""Offline synthetic packet-row frequency, SYN time windows, and optional DNS clustering."""

import argparse
import cmath
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone
from ipaddress import IPv4Address, IPv4Network
from math import pi
from pathlib import Path


@dataclass(frozen=True)
class PacketRow:
    direction: str
    source_port: int
    destination_port: int
    sequence: int
    payload_hex: str = ""


PACKET_ROWS = (
    PacketRow("server", 443, 53000, 5000, "4c510901a0a1"),
    PacketRow("client", 53000, 443, 7000),
    PacketRow("server", 443, 53000, 5006, "4c510901b0b1"),
    PacketRow("client", 53000, 443, 7000),
    PacketRow("server", 443, 53000, 5006, "4c510901b0b1"),
    PacketRow("client", 53000, 443, 7000),
    PacketRow("server", 443, 53000, 5012, "4c510901c0c1"),
    PacketRow("client", 53000, 443, 7000),
    PacketRow("server", 443, 53000, 5018, "7a440102aabb"),
    PacketRow("client", 53000, 443, 7000),
    PacketRow("server", 443, 53000, 5024, "f0"),
)
START = int(datetime(2026, 12, 8, tzinfo=timezone.utc).timestamp())
DURATION = 4 * 3600
INTERNAL = IPv4Network("192.0.2.0/24")


@dataclass(frozen=True)
class SynRow:
    epoch: int
    source: str
    source_port: int
    destination: str
    destination_port: int
    ack: bool


def packet_frequencies():
    sequences = Counter((row.direction, row.sequence) for row in PACKET_ROWS)
    eligible = [row for row in PACKET_ROWS if len(row.payload_hex) >= 8]
    packet_prefixes = Counter(row.payload_hex[:8] for row in eligible)
    unique_rows = set(eligible)
    distinct_prefixes = Counter(row.payload_hex[:8] for row in unique_rows)
    print("sequence counts:", sorted(sequences.items()))
    print("prefix counts:", sorted(packet_prefixes.items()))
    print("prefix counts (exact repeats collapsed):", sorted(distinct_prefixes.items()))


def syn_rows():
    rows = [
        SynRow(START + 60 * minute + 25, "192.0.2.20", 51000 + minute,
               "198.51.100.21", 443, False)
        for minute in range(DURATION // 60)
    ]
    for hour in range(4):
        hour_start = START + hour * 3600
        for offset, count in ((429, 6), (434, 4), (489, 4), (494, 2), (549, 2)):
            for index in range(count):
                rows.append(SynRow(hour_start + offset, "192.0.2.44", 53000 + index,
                                   "198.51.100.90", 8443, False))
        rows.extend((
            SynRow(hour_start + 430, "203.0.113.2", 53000, "192.0.2.44", 443, False),
            SynRow(hour_start + 431, "192.0.2.44", 443, "203.0.113.2", 53000, True),
        ))
    return sorted(rows, key=lambda row: row.epoch)


def select_syn(rows):
    return [row for row in rows
            if START <= row.epoch < START + DURATION
            and IPv4Address(row.source) in INTERNAL
            and not row.ack]


def bin_syn(rows, seconds):
    if seconds <= 0 or DURATION % seconds:
        raise ValueError("Window size must be a positive divisor of the observation span")
    counts = [0] * (DURATION // seconds)
    for row in rows:
        counts[(row.epoch - START) // seconds] += 1
    return counts


def dominant_period(counts, seconds):
    average = sum(counts) / len(counts)
    centered = [value - average for value in counts]
    if not any(centered):
        return None

    def magnitude(index):
        return abs(sum(value * cmath.exp(-2j * pi * index * n / len(counts))
                       for n, value in enumerate(centered)))

    frequency_bin = max(range(1, len(counts) // 2 + 1), key=magnitude)
    return seconds * len(counts) / frequency_bin


def time_frequencies(rows):
    selected = select_syn(rows)
    print(f"raw SYN rows: {len(rows)}, selected: {len(selected)}")
    for row in selected[:5]:
        print(row.epoch, f"{row.source}:{row.source_port}")
    for seconds in (3600, 60, 1):
        counts = bin_syn(selected, seconds)
        print(f"{seconds:4}s bins={len(counts):5} total={sum(counts):3} peak={max(counts):2}")
    print("dominant period (minute bins, seconds):", dominant_period(bin_syn(selected, 60), 60))
    print("selected by source:", sorted(Counter(row.source for row in selected).items()))
    return selected


def plot_windows(rows, filename):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    color = "#6bd4ef"
    text = "#e8eefb"
    face = "#192235"
    fig, axes = plt.subplots(3, 1, figsize=(9, 7), layout="constrained", facecolor=face)
    for ax in axes:
        ax.set_facecolor(face)
        ax.tick_params(colors=text)
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["left", "bottom"]].set_color("#8092ad")
        ax.grid(axis="y", alpha=.19, color=text)
        ax.set_ylabel("SYN rows", color=text)

    axes[0].bar(range(4), bin_syn(rows, 3600), width=.64, color=color)
    axes[0].set(xticks=range(4), xticklabels=["00:00", "01:00", "02:00", "03:00"], ylim=(0, 90))
    axes[0].set_title("3,600 s windows · entire capture", color=text, loc="left")
    axes[1].bar(range(240), bin_syn(rows, 60), width=1, color=color)
    axes[1].set(xticks=[0, 60, 120, 180, 240],
                xticklabels=["00:00", "01:00", "02:00", "03:00", "04:00"], xlim=(0, 240), ylim=(0, 12))
    axes[1].set_title("60 s windows · entire capture", color=text, loc="left")
    second_counts = bin_syn(rows, 1)
    axes[2].bar(range(420, 490), second_counts[420:490], width=1, color=color)
    axes[2].set(xticks=[420, 430, 440, 450, 460, 470, 480],
                xticklabels=["07:00", "07:10", "07:20", "07:30", "07:40", "07:50", "08:00"],
                xlim=(419, 490), ylim=(0, 7))
    axes[2].set_title("1 s windows · detail within the first hour (minute:second)", color=text, loc="left")
    fig.savefig(filename, dpi=150, metadata={"Software": "Matplotlib"})
    plt.close(fig)


def dns_clusters():
    from sklearn.cluster import DBSCAN
    from sklearn.preprocessing import StandardScaler

    names = (
        ("docs.example.test", "approved"),
        ("mail.example.test", "approved"),
        ("wiki.example.test", "approved"),
        ("portal.example.test", "approved"),
        ("job1234status5678.example.test", "approved"),
        ("job9876status9876.example.test", "approved"),
        ("srv1324report2468.example.test", "unattributed"),
        ("srv1357report4680.example.test", "unattributed"),
        ("a9q7.example.test", "unattributed"),
    )
    features = []
    for name, _ in names:
        label = name.split(".", 1)[0]
        features.append([len(label), sum(character.isdigit() for character in label) / len(label)])
    points = StandardScaler().fit_transform(features)
    labels = DBSCAN(eps=.5, min_samples=3).fit_predict(points)
    for (name, inventory), (length, ratio), label in zip(names, features, labels):
        print(f"{name:34} length={length:2} digit_ratio={ratio:.3f} cluster={label:2} {inventory}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exercise", choices=("packets", "windows", "dns"))
    parser.add_argument("--plot", type=Path, help="write the windows figure (requires Matplotlib)")
    args = parser.parse_args()
    if args.plot and args.exercise != "windows":
        parser.error("--plot requires the windows exercise")
    if args.exercise == "packets":
        packet_frequencies()
    elif args.exercise == "windows":
        selected = time_frequencies(syn_rows())
        if args.plot:
            plot_windows(selected, args.plot)
    else:
        dns_clusters()


if __name__ == "__main__":
    main()
