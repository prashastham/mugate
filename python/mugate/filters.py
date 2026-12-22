"""Causal bandpass filtering.

Uses only past samples, like a live system. Don't swap in `filtfilt` or
`raw.filter()` with default settings: both look into the future.
"""

import json
from typing import Literal

import numpy as np
from scipy.signal import sosfilt

from mugate.config import FILTER_PATH


def load_sos() -> np.ndarray:
    """Coefficients shared by Python, Rust and the browser."""
    return np.array(json.loads(FILTER_PATH.read_text())["sos"])


def causal_bandpass(
    data: np.ndarray, backend: Literal["scipy", "rust"] = "scipy"
) -> np.ndarray:
    """Filter a continuous recording of shape (n_channels, n_samples)."""
    sos = load_sos()
    if backend == "scipy":
        return sosfilt(sos, data, axis=-1)
    if backend == "rust":
        # Available after: maturin develop --release -m crates/dsp-py/Cargo.toml
        from mugate_dsp import MultiChannelFilter

        frames = np.array(data.T, dtype=np.float64, order="C")
        MultiChannelFilter(sos.tolist(), frames.shape[1]).process_chunk(frames)
        return frames.T
    raise ValueError(f"unknown backend: {backend}")
