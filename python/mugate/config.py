"""Settings shared by every script."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data"
FIGURES_DIR = ROOT / "figures"
FILTER_PATH = ROOT / "config" / "filter.json"

FS = 160.0  # Hz
N_CHANNELS = 64
BAND = (8.0, 30.0)  # Hz, covers mu and beta
FILTER_ORDER = 4

# Seconds after the cue. A 2 s window that skips the initial reaction.
WINDOW = (0.5, 2.5)

# Left vs right fist imagery. T1/T2 mean something else in runs 6, 10 and 14.
IMAGERY_RUNS = (4, 8, 12)
LABELS = {"T1": 0, "T2": 1}
CLASS_NAMES = ("left", "right")

# 89 is mislabelled. 88, 92 and 100 have different timing and sampling rate.
EXCLUDED_SUBJECTS = frozenset({88, 89, 92, 100})
SUBJECTS = tuple(s for s in range(1, 110) if s not in EXCLUDED_SUBJECTS)

SEED = 7
