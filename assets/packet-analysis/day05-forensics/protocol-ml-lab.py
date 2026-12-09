#!/usr/bin/env python3
"""Offline exercises using original synthetic feature rows. No packet I/O."""

import argparse

import numpy as np
from sklearn.decomposition import PCA
from sklearn.metrics import confusion_matrix
from sklearn.tree import DecisionTreeClassifier


def classification():
    protocols = (1, 6, 17)
    labels = np.repeat(protocols, 4)

    def header_rows(dscp_by_class):
        rows = np.zeros((len(labels), 20), dtype=np.uint8)
        rows[:, 0] = 0x45  # IPv4 and a five-word base header
        rows[:, 1] = np.repeat(dscp_by_class, 4) << 2
        rows[:, 9] = labels
        return rows

    train = header_rows((8, 16, 24))
    shifted = header_rows((16, 24, 8))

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
        expected = 0.0 if name == "DSCP" else 1.0
        assert model.score(features(train), labels) == 1.0
        assert score == expected
        print(f"{name}: train=1.00, shifted={score:.2f}")
        print(confusion_matrix(labels, predictions, labels=protocols).tolist())

    row = train[:1].copy()
    row[0, 9] = 47
    scores = model.predict_proba(protocol_bits(row))[0]
    forced = model.classes_[scores.argmax()]
    assert 47 not in model.classes_ and scores.max() == 1.0
    print(f"Known classes {model.classes_.tolist()}, observed 47, "
          f"forced label {forced}, tree score {scores.max():.2f}")


def reconstruction():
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

    thresholds = {profile: errors(profile, rows).max() + 0.0001
                  for profile, rows in calibration.items()}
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
    truth = []
    predicted = []
    print("Case             error(A) error(B) matches")
    for name, point, unknown, expected in cases:
        scores = {profile: errors(profile, [point])[0] for profile in models}
        matches = tuple(profile for profile, score in scores.items()
                        if score <= thresholds[profile])
        assert matches == expected
        print(f"{name:16} {scores['A']:.5f}  {scores['B']:.5f}  "
              f"{', '.join(matches) or 'none'}")
        if unknown is not None:
            truth.append(unknown)
            predicted.append(int(not matches))
    matrix = confusion_matrix(truth, predicted, labels=[0, 1])
    assert matrix.tolist() == [[2, 1], [1, 1]]
    print("Unknown detection confusion matrix (ambiguity evaluated separately):")
    print(matrix.tolist())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exercise", choices=("classification", "reconstruction"))
    exercise = parser.parse_args().exercise
    if exercise == "classification":
        classification()
    else:
        reconstruction()
