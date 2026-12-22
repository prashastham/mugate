/// One second-order filter section (transposed direct form II).
#[derive(Clone, Debug)]
#[allow(dead_code)] // remove once `process` uses the fields
pub struct Biquad {
    b: [f64; 3],
    a: [f64; 2], // a1, a2 (a0 is normalized to 1)
    s: [f64; 2], // state carried between samples
}

impl Biquad {
    pub fn new(b: [f64; 3], a: [f64; 2]) -> Self {
        Self { b, a, s: [0.0; 2] }
    }

    /// Filter one sample and update the state.
    pub fn process(&mut self, _x: f64) -> f64 {
        // EXERCISE 1. Rename `_x` to `x`, then:
        //   y  = b0*x + s0
        //   s0 = b1*x - a1*y + s1
        //   s1 = b2*x - a2*y
        todo!("exercise 1: Biquad::process")
    }

    /// Forget all past samples.
    pub fn reset(&mut self) {
        self.s = [0.0; 2];
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn identity_filter_returns_its_input() {
        let mut f = Biquad::new([1.0, 0.0, 0.0], [0.0, 0.0]);
        assert_eq!(f.process(3.0), 3.0);
        assert_eq!(f.process(-2.0), -2.0);
    }

    #[test]
    fn state_carries_over_between_samples() {
        // y[n] = x[n] + 0.5 * y[n-1], so an impulse decays by half each step.
        let mut f = Biquad::new([1.0, 0.0, 0.0], [-0.5, 0.0]);
        assert_eq!(f.process(1.0), 1.0);
        assert_eq!(f.process(0.0), 0.5);
        assert_eq!(f.process(0.0), 0.25);
    }
}
