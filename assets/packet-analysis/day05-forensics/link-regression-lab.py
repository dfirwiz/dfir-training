#!/usr/bin/env python3
"""Fit and evaluate hourly link-volume models using only synthetic local data."""

import argparse
from pathlib import Path

import numpy as np
from numpy.polynomial import Polynomial


DEGREES = (1, 2, 3, 15)
TRAIN_END = 20
VALIDATION_END = 26


def load_data(path):
    matrix = np.genfromtxt(path, delimiter=",", skip_header=1, ndmin=2)
    if matrix.shape != (32, 2) or not np.isfinite(matrix).all():
        raise ValueError("Expected 32 complete rows with elapsed_hour and bytes_total")
    hours, totals = matrix.T
    if not np.array_equal(hours, np.arange(32)) or (totals < 0).any():
        raise ValueError("Expected consecutive hours 0 through 31 and nonnegative byte counts")
    return matrix, hours, totals / 1_000_000


def mse(observed, predicted):
    return float(np.mean((observed - predicted) ** 2))


def show_linear(matrix, hours, volume):
    print(f"shape={matrix.shape}, ndim={matrix.ndim}")
    x_train, y_train = hours[:TRAIN_END], volume[:TRAIN_END]
    legacy_m, legacy_b = np.polyfit(x_train, y_train, 1)
    model = Polynomial.fit(x_train, y_train, 1)
    b, m = model.convert().coef
    assert np.allclose([m, b], [legacy_m, legacy_b])
    print(f"slope={m:.3f} MB/hour-index, intercept={b:.3f} MB")
    print(f"training MSE={mse(y_train, model(x_train)):.3f} MB^2")
    for hour in (0, 19, 20):
        print(f"hour {hour:2}: actual={volume[hour]:.3f}, predicted={model(hour):.3f}, "
              f"residual={volume[hour]-model(hour):+.3f} MB")
    return model


def compare_degrees(hours, volume):
    train_x, train_y = hours[:TRAIN_END], volume[:TRAIN_END]
    val_x, val_y = hours[TRAIN_END:VALIDATION_END], volume[TRAIN_END:VALIDATION_END]
    candidates = {}
    for degree in DEGREES:
        model = Polynomial.fit(train_x, train_y, degree)
        train_error = mse(train_y, model(train_x))
        val_error = mse(val_y, model(val_x))
        candidates[degree] = (model, val_error)
        print(f"degree {degree:2}: train MSE={train_error:.3f}, validation MSE={val_error:.3e} MB^2; "
              f"at -10h={model(-10):.3e}, 50h={model(50):.3e} MB")
    print(f"last-value baseline validation MSE={mse(val_y, train_y[-1]):.3f} MB^2")
    chosen = min(candidates, key=lambda degree: candidates[degree][1])
    final = Polynomial.fit(hours[:VALIDATION_END], volume[:VALIDATION_END], chosen)
    test_x, test_y = hours[VALIDATION_END:], volume[VALIDATION_END:]
    test_error = mse(test_y, final(test_x))
    print(f"selected degree={chosen}; refit-on-train-and-validation test MSE={test_error:.3f} MB^2, "
          f"RMSE={np.sqrt(test_error):.3f} MB")
    return {degree: pair[0] for degree, pair in candidates.items()}


def plot_results(hours, volume, models, output, linear_only):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    background = "#172338"
    foreground = "#e5edf9"
    fig, panels = plt.subplots(
        1 if linear_only else 2, 1, figsize=(8.8, 3.8 if linear_only else 7.4),
        layout="constrained", facecolor=background,
    )
    panels = np.atleast_1d(panels)
    colors = {1: "#62d6ed", 2: "#86ed94", 3: "#ffc66d", 15: "#f48bc7"}
    for ax in panels:
        ax.set_facecolor(background)
        ax.tick_params(colors=foreground)
        ax.grid(alpha=.2, color=foreground)
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["left", "bottom"]].set_color(foreground)
        ax.set_xlabel("Elapsed hour index", color=foreground)
    near = panels[0]
    near.scatter(hours[:TRAIN_END], volume[:TRAIN_END], color="#e5edf9", s=17, label="0–19 train", zorder=3)
    if linear_only:
        near.scatter(hours[TRAIN_END:VALIDATION_END], volume[TRAIN_END:VALIDATION_END],
                     color="#bcaaff", s=23, label="20–25 validation", zorder=3)
    domain = np.linspace(0, 25 if linear_only else 19, 400)
    for degree, model in models.items():
        near.plot(domain, model(domain), color=colors[degree], linewidth=1.7,
                  linestyle="--" if degree in (1, 3) else "-", label=f"Degree {degree}")
    near.set_ylabel("Volume per hour (MB)", color=foreground)
    near.set_title("Observed volume and fitted line" if linear_only else "Models inside the training window",
                   loc="left", color=foreground)
    near.legend(ncol=2, facecolor=background, labelcolor=foreground, fontsize=9)
    if not linear_only:
        wide = panels[1]
        outside = np.linspace(-10, 50, 400)
        for degree, model in models.items():
            wide.plot(outside, model(outside), color=colors[degree], linewidth=1.7,
                      linestyle="--" if degree in (1, 3) else "-")
        wide.axvspan(0, 19, color=foreground, alpha=.12, label="Training range")
        wide.scatter(hours[:VALIDATION_END], volume[:VALIDATION_END], color=foreground, s=10, zorder=3)
        wide.set_yscale("symlog", linthresh=100)
        wide.set_yticks([-1e9, -1e6, -1e3, 0, 1e3, 1e6, 1e9, 1e12, 1e15])
        wide.set_ylabel("Predicted MB (symmetric log scale)", color=foreground)
        wide.set_title("Extrapolation outside the training window", loc="left", color=foreground)
        wide.legend(loc="upper left", facecolor=background, labelcolor=foreground, fontsize=9)
    fig.savefig(output, dpi=150, metadata={"Software": "Matplotlib"})
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exercise", choices=("linear", "compare"))
    parser.add_argument("--csv", type=Path, default=Path(__file__).with_name("synthetic-link-volume.csv"))
    parser.add_argument("--plot", type=Path, help="draw the selected result (requires Matplotlib)")
    args = parser.parse_args()
    matrix, hours, volume = load_data(args.csv)
    if args.exercise == "linear":
        models = {1: show_linear(matrix, hours, volume)}
    else:
        models = compare_degrees(hours, volume)
    if args.plot:
        plot_results(hours, volume, models, args.plot, args.exercise == "linear")


if __name__ == "__main__":
    main()
