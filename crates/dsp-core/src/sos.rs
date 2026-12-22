use crate::Biquad;

/// A cascade of biquads: each section's output is the next section's input.
#[derive(Clone, Debug)]
pub struct SosFilter {
    sections: Vec<Biquad>,
}

impl SosFilter {
    /// `sos` uses SciPy's row layout: `[b0, b1, b2, a0, a1, a2]`, with `a0 == 1`.
    ///
    /// # Panics
    /// If any `a0` is not 1.
    pub fn new(sos: &[[f64; 6]]) -> Self {
        let sections = sos
            .iter()
            .map(|&[b0, b1, b2, a0, a1, a2]| {
                assert_eq!(a0, 1.0, "expected normalized coefficients (a0 == 1)");
                Biquad::new([b0, b1, b2], [a1, a2])
            })
            .collect();
        Self { sections }
    }

    /// Filter one sample through every section in order.
    pub fn process(&mut self, _x: f64) -> f64 {
        // EXERCISE 2. A `for` loop over `self.sections.iter_mut()` works.
        // Then try rewriting it with `Iterator::fold`.
        todo!("exercise 2: SosFilter::process")
    }

    pub fn reset(&mut self) {
        self.sections.iter_mut().for_each(Biquad::reset);
    }
}
