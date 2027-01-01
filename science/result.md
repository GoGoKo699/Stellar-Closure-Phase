# A long closure phase from individual photons

A telescope array can have strong coherence on neighboring baselines but negligible coherence across longer spacings. In the limiting model where the only measured coherences form a cycle, no triangle carries a phase. How many detected photons determine the phase around the whole loop, and do they have to be stored together?

## Model and result

Take m ≥ 4 spatial modes, indexed modulo m. Each registered photon has the same density matrix ρ, with diagonal 1/m and entries ρ[j,j+1] = v exp(iθⱼ)/m, their conjugates and zeros elsewhere. Fix a known visibility 0 < v < 1/2. Diagonal dominance gives strict positivity for every phase vector. Arbitrary unknown static phases at the telescopes change individual θⱼ by differences and leave Φ = Σ θⱼ modulo 2π unchanged. This is a model for the supplied single-photon coherence matrix, with no assumption that every matrix in it comes from a specified sky brightness distribution. The n photons are independent in one common phase-stability window. Interference across all modes is allowed.

Maximize over all receivers the minimum over θ of E cos(Φ̂−Φ). If n/m² → c with 0 < c < ∞ as m grows, the optimal score tends to

```math
\exp[-1/(2cJ)],\qquad J=1-\sqrt{1-4v^2}.
```

A receiver with classical feedback and no quantum storage between photons achieves this limit. The limits are zero for n=o(m²) and one for n/m²→∞ by monotonicity and random guessing. This is a global circular-error result. It counts detected photons and assumes ideal calibrated interference. It does not count transmission loss, memory to bridge atmospheric windows, or the cost of linking separated sites.

[Reading route](README.md) · [Pilot calibration and Fourier detection](receiver.md)
