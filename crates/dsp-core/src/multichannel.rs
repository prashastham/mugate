use crate::SosFilter;

/// One independent filter per EEG channel.
#[derive(Clone, Debug)]
pub struct MultiChannelFilter {
    channels: Vec<SosFilter>,
}

impl MultiChannelFilter {
    pub fn new(sos: &[[f64; 6]], n_channels: usize) -> Self {
        assert!(n_channels > 0, "need at least one channel");
        Self {
            channels: vec![SosFilter::new(sos); n_channels],
        }
    }

    pub fn n_channels(&self) -> usize {
        self.channels.len()
    }

    /// Filter a chunk in place.
    ///
    /// Samples are interleaved: `[t0c0, t0c1, ..., t1c0, t1c1, ...]`. State is kept
    /// between calls, so any chunk size gives the same result.
    ///
    /// # Panics
    /// If the chunk is not a whole number of frames.
    pub fn process_chunk(&mut self, chunk: &mut [f64]) {
        assert_eq!(chunk.len() % self.n_channels(), 0, "chunk has a partial frame");
        // EXERCISE 3. Look up `chunks_exact_mut` and `zip`.
        todo!("exercise 3: MultiChannelFilter::process_chunk")
    }

    pub fn reset(&mut self) {
        self.channels.iter_mut().for_each(SosFilter::reset);
    }
}
