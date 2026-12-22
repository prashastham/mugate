# mugate

Motor imagery decoding that runs in the browser and holds back when it shouldn't be trusted.

The name combines the **mu** rhythm (8–12 Hz activity that drops when you imagine moving) with the **gate** that turns uncertain or motion-contaminated predictions into `HOLD`.

**Status:** starter. There is no trained model yet, and the web page uses sliders in place of real signals.

```
recorded EEG → causal filter (Rust) → 2 s window → CNN (ONNX) → gate → LEFT / RIGHT / HOLD
                                                        motion ────┘
```

## Layout

| Path | What it holds |
|---|---|
| `python/mugate/` | Data loading, filtering, subject splits |
| `scripts/` | The scripts you run each day |
| `crates/dsp-core/` | The filter in plain Rust. **Your exercises are here** |
| `crates/dsp-py/` | Python bindings for `dsp-core` |
| `crates/dsp-wasm/` | Browser bindings for `dsp-core` |
| `web/` | The browser app |
| `config/filter.json` | Filter coefficients shared by all three |

## Setup

You need Python 3.10+, Rust and Node.js 22+.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
python -m pytest
```

One test is skipped until you build the Rust bindings on Day 3.

## Plan

### Day 1: see the signal

```bash
python scripts/explore.py --subjects 1 2 3 4 5
```

This downloads three recordings per person into `data/` and saves plots to `figures/`.

- [ ] Compare C3 and C4 in the mu band for left and right
- [ ] Note which subjects show a clear difference

### Day 2: write the filter in Rust

`cargo test` fails until you finish the exercises. Do them in this order:

- [ ] `biquad.rs`, then run `cargo test --lib`
- [ ] `sos.rs`, then run `cargo test single_channel`
- [ ] `multichannel.rs`, then run `cargo test`

### Day 3: baseline

```bash
maturin develop --release -m crates/dsp-py/Cargo.toml
python -m pytest
python scripts/baseline.py --n-subjects 20 --backend rust
```

- [ ] Rust and SciPy agree
- [ ] Record the validation score on all subjects (leave out `--n-subjects`)

### Day 4: CNN

```bash
pip install -e ".[model]"
```

- [ ] Train a small CNN on the same split
- [ ] Export to ONNX and check it matches PyTorch

### Day 5: model in the browser

```bash
cd web
npm install
npm run dev
```

- [ ] Run the model with `onnxruntime-web` in a Web Worker

### Day 6: filter in the browser

```bash
cargo install wasm-pack
rustup target add wasm32-unknown-unknown
cd web && npm run wasm
```

- [ ] The browser output matches Python on the same recording

### Day 7: replay and gate

- [ ] Replay a recording at real speed
- [ ] Choose the thresholds in `web/src/gate.ts` from validation data

### Day 8: measure and ship

- [ ] Score the test set once, with `--test`
- [ ] Report p50, p95 and p99 latency per stage
- [ ] Deploy, then record a short demo

## Rules that keep the results honest

- Split by person, never by trial.
- Filter causally everywhere. No `filtfilt`, and no `raw.filter()` with default settings.
- Choose settings on validation subjects. Leave the test subjects for the end.
- Report model time and end-to-end delay separately.

## Limits

- The EEG is recorded and any motion signal is live, so the two are not from the same moment. The gate shows the behaviour, not a validated artefact detector.
- This is a research demo, not a medical device.

## Data

[EEG Motor Movement/Imagery Dataset](https://physionet.org/content/eegmmidb/1.0.0/), PhysioNet, under the Open Data Commons Attribution License v1.0.
