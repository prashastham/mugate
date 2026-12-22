"""Load left/right motor imagery trials from the PhysioNet EEGMMI dataset."""

import mne
import numpy as np
from mne.datasets import eegbci

from mugate.config import (
    DATA_DIR,
    EXCLUDED_SUBJECTS,
    FS,
    IMAGERY_RUNS,
    LABELS,
    N_CHANNELS,
    WINDOW,
)
from mugate.filters import causal_bandpass


def load_runs(subject: int) -> list[mne.io.BaseRaw]:
    """Download (once) and open a subject's imagery runs."""
    if subject in EXCLUDED_SUBJECTS:
        raise ValueError(f"subject {subject} is excluded, see config.py")
    paths = eegbci.load_data(
        subject, list(IMAGERY_RUNS), path=DATA_DIR, update_path=False
    )
    raws = [mne.io.read_raw_edf(p, preload=True, verbose="ERROR") for p in paths]
    for raw in raws:
        eegbci.standardize(raw)  # "C3.." becomes "C3"
    return raws


def extract_trials(
    raw: mne.io.BaseRaw, backend: str = "scipy", bandpass: bool = True
) -> tuple[np.ndarray, np.ndarray]:
    """Cut one run into trials.

    Returns X in microvolts, shape (n_trials, n_channels, n_samples), and y (0 or 1).
    The whole run is filtered before cutting, so the filter has settled by the
    first trial, as it would in a live stream.
    """
    if raw.info["sfreq"] != FS or len(raw.ch_names) != N_CHANNELS:
        raise ValueError(f"expected {N_CHANNELS} channels at {FS} Hz")

    signal = raw.get_data() * 1e6
    if bandpass:
        signal = causal_bandpass(signal, backend)

    offset, length = round(WINDOW[0] * FS), round((WINDOW[1] - WINDOW[0]) * FS)
    trials, labels = [], []
    for onset, name in zip(raw.annotations.onset, raw.annotations.description):
        if name not in LABELS:
            continue  # T0 is rest
        start = round((onset - raw.first_time) * FS) + offset
        if start + length <= signal.shape[1]:
            trials.append(signal[:, start : start + length])
            labels.append(LABELS[name])
    return np.stack(trials), np.array(labels)


def load_subject(
    subject: int, backend: str = "scipy", bandpass: bool = True
) -> tuple[np.ndarray, np.ndarray]:
    """All left/right imagery trials for one subject."""
    parts = [extract_trials(raw, backend, bandpass) for raw in load_runs(subject)]
    return np.concatenate([x for x, _ in parts]), np.concatenate([y for _, y in parts])
