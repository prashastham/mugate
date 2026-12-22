//! Checks the Rust filter against SciPy's `sosfilt`.
//! Regenerate the fixture with `python scripts/design_filter.py`.

use dsp_core::{MultiChannelFilter, SosFilter};
use serde::Deserialize;

const TOLERANCE: f64 = 1e-9;

#[derive(Deserialize)]
struct Fixture {
    sos: Vec<[f64; 6]>,
    n_channels: usize,
    /// Interleaved samples.
    input: Vec<f64>,
    expected: Vec<f64>,
}

fn fixture() -> Fixture {
    serde_json::from_str(include_str!("fixtures/sosfilt.json")).expect("valid fixture")
}

fn assert_close(actual: &[f64], expected: &[f64]) {
    assert_eq!(actual.len(), expected.len());
    for (i, (a, e)) in actual.iter().zip(expected).enumerate() {
        assert!((a - e).abs() < TOLERANCE, "sample {i}: got {a}, expected {e}");
    }
}

#[test]
fn single_channel_matches_scipy() {
    let f = fixture();
    let mut filter = SosFilter::new(&f.sos);
    let first = |v: &[f64]| v.iter().copied().step_by(f.n_channels).collect::<Vec<_>>();
    let actual: Vec<f64> = first(&f.input).iter().map(|&x| filter.process(x)).collect();
    assert_close(&actual, &first(&f.expected));
}

#[test]
fn all_channels_match_scipy() {
    let f = fixture();
    let mut data = f.input.clone();
    MultiChannelFilter::new(&f.sos, f.n_channels).process_chunk(&mut data);
    assert_close(&data, &f.expected);
}

#[test]
fn chunk_size_does_not_change_the_output() {
    let f = fixture();
    for frames in [1, 7, 16] {
        let mut data = f.input.clone();
        let mut filter = MultiChannelFilter::new(&f.sos, f.n_channels);
        for chunk in data.chunks_mut(frames * f.n_channels) {
            filter.process_chunk(chunk);
        }
        assert_close(&data, &f.expected);
    }
}
