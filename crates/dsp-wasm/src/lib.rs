//! Browser bindings. Build with: `npm run wasm` inside `web/`

use wasm_bindgen::prelude::*;

#[wasm_bindgen]
pub struct MultiChannelFilter(dsp_core::MultiChannelFilter);

#[wasm_bindgen]
impl MultiChannelFilter {
    /// `sos` is flattened: six numbers per section.
    #[wasm_bindgen(constructor)]
    pub fn new(sos: &[f64], n_channels: usize) -> Result<MultiChannelFilter, JsError> {
        let rows: Vec<[f64; 6]> = sos
            .chunks(6)
            .map(|row| row.try_into())
            .collect::<Result<_, _>>()
            .map_err(|_| JsError::new("sos length must be a multiple of 6"))?;
        if n_channels == 0 || rows.iter().any(|row| row[3] != 1.0) {
            return Err(JsError::new("need n_channels > 0 and a0 == 1"));
        }
        Ok(Self(dsp_core::MultiChannelFilter::new(&rows, n_channels)))
    }

    /// Filter an interleaved Float64Array in place.
    ///
    /// wasm-bindgen copies the array into WASM memory and back on every call.
    /// Avoiding those copies is a good later exercise.
    pub fn process_chunk(&mut self, chunk: &mut [f64]) -> Result<(), JsError> {
        if chunk.len() % self.0.n_channels() != 0 {
            return Err(JsError::new("chunk has a partial frame"));
        }
        self.0.process_chunk(chunk);
        Ok(())
    }

    pub fn reset(&mut self) {
        self.0.reset();
    }
}
