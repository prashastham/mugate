"""Design the bandpass filter and write the files Rust is tested against.

Run this again whenever you change the band or order in config.py.
"""

import json

import numpy as np
from scipy.signal import butter, sosfilt

from mugate.config import BAND, FILTER_ORDER, FILTER_PATH, FS, ROOT, SEED

FIXTURE_PATH = ROOT / "crates/dsp-core/tests/fixtures/sosfilt.json"


def main() -> None:
    sos = butter(FILTER_ORDER, BAND, btype="bandpass", fs=FS, output="sos")
    design = {"fs": FS, "band": BAND, "order": FILTER_ORDER, "sos": sos.tolist()}
    FILTER_PATH.write_text(json.dumps(design, indent=2) + "\n")

    # Shape (n_samples, n_channels), so ravel() gives interleaved samples.
    x = np.random.default_rng(SEED).normal(scale=20, size=(400, 3))
    fixture = {
        "sos": sos.tolist(),
        "n_channels": x.shape[1],
        "input": x.ravel().tolist(),
        "expected": sosfilt(sos, x, axis=0).ravel().tolist(),
    }
    FIXTURE_PATH.write_text(json.dumps(fixture) + "\n")
    print(f"Wrote {FILTER_PATH}\nWrote {FIXTURE_PATH}")


if __name__ == "__main__":
    main()
