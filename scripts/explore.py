"""Day 1: plot C3 and C4 power for left and right imagery.

    python scripts/explore.py --subjects 1 2 3 4 5

Expect lower mu power (8-12 Hz) on the side opposite the imagined hand:
C3 dips for right, C4 dips for left. It is faint or missing in many people.
"""

import argparse

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.signal import welch

from mugate.config import CLASS_NAMES, FIGURES_DIR, FS
from mugate.data import load_runs, load_subject


def plot_subject(subject: int) -> None:
    channels = load_runs(subject)[0].ch_names
    X, y = load_subject(subject, bandpass=False)
    print(f"Subject {subject}: {(y == 0).sum()} left, {(y == 1).sum()} right trials")

    fig, axes = plt.subplots(1, 2, figsize=(10, 4), sharey=True, layout="constrained")
    for ax, channel in zip(axes, ("C3", "C4")):
        freqs, power = welch(X[:, channels.index(channel)], fs=FS, nperseg=160)
        shown = (freqs >= 4) & (freqs <= 35)
        for label, name in enumerate(CLASS_NAMES):
            mean = power[y == label].mean(axis=0)
            ax.semilogy(freqs[shown], mean[shown], label=f"{name} fist")
        ax.axvspan(8, 12, color="0.92", zorder=0)
        ax.set(title=channel, xlabel="Frequency (Hz)")
    axes[0].set_ylabel("Power (µV²/Hz)")
    axes[0].legend()
    fig.suptitle(f"Subject {subject}: imagined movement (mu band shaded)")

    path = FIGURES_DIR / f"subject_{subject:03d}.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"  saved {path}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--subjects", type=int, nargs="+", default=[1, 2, 3, 4, 5])
    for subject in parser.parse_args().subjects:
        plot_subject(subject)


if __name__ == "__main__":
    main()
