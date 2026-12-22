import numpy as np
import pytest

from mugate.config import FS
from mugate.filters import causal_bandpass


def test_keeps_mu_and_removes_slow_drift():
    t = np.arange(0, 10, 1 / FS)
    mu, drift = causal_bandpass(np.stack([np.sin(2 * np.pi * f * t) for f in (12, 1)]))
    settled = slice(len(t) // 2, None)
    assert mu[settled].std() > 0.6
    assert drift[settled].std() < 0.01


def test_output_never_depends_on_future_samples():
    x = np.random.default_rng(0).normal(size=(2, 500))
    changed = x.copy()
    changed[:, 300:] = 0
    np.testing.assert_array_equal(
        causal_bandpass(x)[:, :300], causal_bandpass(changed)[:, :300]
    )


def test_rust_matches_scipy():
    """Skipped until you build the bindings on Day 3."""
    pytest.importorskip("mugate_dsp")
    x = np.random.default_rng(0).normal(size=(64, 1000))
    np.testing.assert_allclose(
        causal_bandpass(x, "rust"), causal_bandpass(x, "scipy"), atol=1e-9
    )
