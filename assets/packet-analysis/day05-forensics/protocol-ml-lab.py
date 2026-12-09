#!/usr/bin/env python3
"""Offline exercises using original synthetic feature rows. No packet I/O."""

import argparse
import math

import numpy as np
from sklearn.decomposition import PCA
from sklearn.metrics import confusion_matrix
from sklearn.tree import DecisionTreeClassifier


def classification(rotation=1, show_rows=False):
    protocols = (1, 6, 17)
    labels = np.repeat(protocols, 4)

    def header_rows(dscp_by_class):
        rows = np.zeros((len(labels), 20), dtype=np.uint8)
        rows[:, 0] = 0x45  # IPv4 and a five-word base header
        rows[:, 1] = np.repeat(dscp_by_class, 4) << 2
        rows[:, 9] = labels
        return rows

    sensor_a = (8, 16, 24)
    train = header_rows(sensor_a)
    sensor_b = sensor_a[rotation:] + sensor_a[:rotation]
    shifted = header_rows(sensor_b)

    def dscp(rows):
        return (rows[:, [1]] >> 2)

    def protocol_bits(rows):
        bits = np.unpackbits(rows, axis=1, bitorder="big")
        assert bits.shape == (len(rows), 160)
        return bits[:, 72:80]

    print("Protocol classes:", list(protocols))
    for name, features in (("DSCP", dscp), ("Protocol bits", protocol_bits)):
        model = DecisionTreeClassifier(random_state=0)
        model.fit(features(train), labels)
        predictions = model.predict(features(shifted))
        score = model.score(features(shifted), labels)
        expected = 0.0 if name == "DSCP" and rotation else 1.0
        assert model.score(features(train), labels) == 1.0
        assert score == expected
        print(f"{name}: train=1.00, shifted={score:.2f}")
        print(confusion_matrix(labels, predictions, labels=protocols).tolist())
        if show_rows:
            print("row sensor ds_octet dscp protocol_bits actual predicted")
            for index, (header, actual, predicted) in enumerate(zip(shifted, labels, predictions), 1):
                print(f"B{index:02d} B 0x{header[1]:02x} {header[1] >> 2:2d} "
                      f"{header[9]:08b} {actual:2d} {predicted:2d}")

    row = train[:1].copy()
    row[0, 9] = 47
    scores = model.predict_proba(protocol_bits(row))[0]
    forced = model.classes_[scores.argmax()]
    assert 47 not in model.classes_ and scores.max() == 1.0
    print(f"Known classes {model.classes_.tolist()}, observed 47, "
          f"forced label {forced}, tree score {scores.max():.2f}")


def reconstruction(margin=0.0001, range_padding=None, holdout=False):
    train = {
        "A": [(0.30, 0.20), (0.40, 0.20), (0.50, 0.20), (0.60, 0.20), (0.70, 0.20)],
        "B": [(0.80, 0.30), (0.80, 0.40), (0.80, 0.50), (0.80, 0.60), (0.80, 0.70)],
    }
    calibration = {
        "A": [(0.35, 0.18), (0.55, 0.22), (0.65, 0.21)],
        "B": [(0.78, 0.35), (0.82, 0.55), (0.81, 0.65)],
    }
    models = {profile: PCA(n_components=1, svd_solver="full").fit(rows)
              for profile, rows in train.items()}

    def errors(profile, rows):
        model = models[profile]
        rows = np.asarray(rows, dtype=float)
        restored = model.inverse_transform(model.transform(rows))
        return np.mean((rows - restored) ** 2, axis=1)

    thresholds = {profile: errors(profile, rows).max() + margin
                  for profile, rows in calibration.items()}
    baseline = margin == 0.0001 and range_padding is None and not holdout

    # In this two-axis example, A varies along x and B varies along y.
    bounds = {
        profile: (axis, min(row[axis] for row in train[profile]),
                  max(row[axis] for row in train[profile]))
        for profile, axis in (("A", 0), ("B", 1))
    }

    def within_training_range(profile, point):
        if range_padding is None:
            return True
        axis, low, high = bounds[profile]
        return low - range_padding - 1e-12 <= point[axis] <= high + range_padding + 1e-12

    if baseline:
        assert np.allclose(list(thresholds.values()), [0.0003, 0.0003])
    print("Thresholds:", {profile: round(float(value), 5) for profile, value in thresholds.items()})

    cases = [
        ("known-a", (0.55, 0.21), 0, ("A",)),
        ("known-b", (0.79, 0.60), 0, ("B",)),
        ("unseen-far", (0.40, 0.70), 1, ()),
        ("known-drift", (0.45, 0.25), 0, ()),
        ("unseen-on-line", (0.98, 0.20), 1, ("A",)),
        ("ambiguous", (0.80, 0.20), None, ("A", "B")),
    ]
    if holdout:
        cases = [
            ("check-a", (0.50, 0.22), 0, None),
            ("check-b", (0.79, 0.68), 0, None),
            ("overnight-a", (0.89, 0.20), 0, None),
            ("drift-b", (0.84, 0.64), 0, None),
            ("new-far", (0.33, 0.73), 1, None),
            ("new-a-extension", (0.93, 0.20), 1, None),
            ("new-b-extension", (0.80, 0.94), 1, None),
            ("new-overlap", (0.56, 0.21), 1, None),
            ("check-ambiguous", (0.79, 0.21), None, None),
        ]
        print("Evaluation: separate synthetic holdout")
    truth = []
    predicted = []
    print("Case             error(A) error(B) matches")
    for name, point, unknown, expected in cases:
        scores = {profile: errors(profile, [point])[0] for profile in models}
        matches = tuple(profile for profile, score in scores.items()
                        if score <= thresholds[profile] and within_training_range(profile, point))
        if baseline:
            assert matches == expected
        print(f"{name:16} {scores['A']:.5f}  {scores['B']:.5f}  "
              f"{', '.join(matches) or 'none'}")
        if unknown is not None:
            truth.append(unknown)
            predicted.append(int(not matches))
    matrix = confusion_matrix(truth, predicted, labels=[0, 1])
    if baseline:
        assert matrix.tolist() == [[2, 1], [1, 1]]
    print("Unknown detection confusion matrix (ambiguity evaluated separately):")
    print(matrix.tolist())


def nonnegative_number(value):
    number = float(value)
    if not math.isfinite(number) or number < 0:
        raise argparse.ArgumentTypeError("expected a finite nonnegative number")
    return number


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="exercise", required=True)
    classifier = modes.add_parser("classification")
    classifier.add_argument("--rotation", type=int, choices=(0, 1, 2), default=1)
    classifier.add_argument("--rows", action="store_true", help="show each evaluated row")
    reconstructor = modes.add_parser("reconstruction")
    reconstructor.add_argument("--margin", type=nonnegative_number, default=0.0001)
    reconstructor.add_argument("--range-padding", type=nonnegative_number,
                               help="also check distance past the training range of the varying feature")
    reconstructor.add_argument("--holdout", action="store_true",
                               help="replay a separate set of labelled synthetic examples")
    args = parser.parse_args()
    if args.exercise == "classification":
        classification(args.rotation, args.rows)
    else:
        reconstruction(args.margin, args.range_padding, args.holdout)
