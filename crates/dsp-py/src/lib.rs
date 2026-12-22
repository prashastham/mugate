//! Python bindings. Build with: `maturin develop --release -m crates/dsp-py/Cargo.toml`

use numpy::{PyReadwriteArray2, PyUntypedArrayMethods};
use pyo3::{exceptions::PyValueError, prelude::*};

#[pyclass]
struct MultiChannelFilter(dsp_core::MultiChannelFilter);

#[pymethods]
impl MultiChannelFilter {
    #[new]
    fn new(sos: Vec<[f64; 6]>, n_channels: usize) -> PyResult<Self> {
        if n_channels == 0 || sos.iter().any(|row| row[3] != 1.0) {
            return Err(PyValueError::new_err("need n_channels > 0 and a0 == 1"));
        }
        Ok(Self(dsp_core::MultiChannelFilter::new(&sos, n_channels)))
    }

    /// Filter a C-contiguous float64 array of shape (n_samples, n_channels) in place.
    fn process_chunk(&mut self, mut chunk: PyReadwriteArray2<'_, f64>) -> PyResult<()> {
        if chunk.shape()[1] != self.0.n_channels() {
            return Err(PyValueError::new_err("wrong number of channels"));
        }
        if !chunk.is_c_contiguous() {
            return Err(PyValueError::new_err("array must be C-contiguous"));
        }
        self.0.process_chunk(chunk.as_slice_mut()?);
        Ok(())
    }

    fn reset(&mut self) {
        self.0.reset();
    }
}

#[pymodule]
fn mugate_dsp(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<MultiChannelFilter>()
}
