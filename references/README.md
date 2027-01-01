# Research context and sources

- Cheng Wu et al., [A 1.1 km Baseline Quantum-Enhanced Optical Stellar Interferometer with Nanoradian Angular Resolution](https://arxiv.org/abs/2612.16860), 2026. The two-endpoint experiment motivates long-baseline readout. The ring model is a theoretical extension.
- Zhenning Liu et al., [Quantum-optimized phase closure for robust interferometric imaging](https://arxiv.org/abs/2610.06786), 2026. Their triangle and full-bispectrum tasks can exhibit collective advantages. A nearest-neighbor ring with at least four sites has zero triangle products. Our target is one long cycle with fixed visibility and one stable window.
- [Stellar Visibility Entanglement Cost](https://github.com/GoGoKo699/Stellar-Visibility-Entanglement-Cost/blob/7dd10d7efd4b5ca509f6512657f790d693da19fd/science/model.md) charges entanglement for a calibrated two-site thermal source. Here all spatial modes can interfere freely.
- [Quantum Holonomy Sampling](https://github.com/GoGoKo699/Quantum-Holonomy-Sampling/blob/dce62110af50c8c8f714a4864e1d987dae3db057/science/model.md) provides separate vertex states. The ring receiver gets copies of one mixed density matrix.

## Affine phase drift

- Stephen D. Bartlett, Terry Rudolph and Robert W. Spekkens, [Reference frames, superselection rules, and quantum information](https://arxiv.org/pdf/quant-ph/0610030), version 3, §§II.B–C, Eq. (2.14). The [learning guide](../learning/README.md) applies their group average to a square.
- Ruge Lin, [Closure phase under fringe drift](https://github.com/GoGoKo699/Stellar-Fringe-Drift/blob/f15def63a8bf36a4578fa01207d8bdb40e2e79b4/science/README.md). The triangle supplies the two balance conditions and the purification argument. The [ring extension](https://github.com/GoGoKo699/Stellar-Fringe-Drift/blob/main/science/ring.md) proves the exact schedule thresholds. Our [affine analysis](../science/affine.md) derives the individual photon receiver and matching window bounds.
- Nabil Shalaby and Daniela Silvesan, [The Intersection Spectrum of Skolem Sequences and its Applications to λ-Fold Cyclic Triple Systems](https://arxiv.org/pdf/1303.3421#page=3), version 2, Theorems 2.1–2.2 and the difference triples after Theorem 2.11. These give the combinatorial ingredients for the ring schedules.

## Background reading

John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018. The [learning guide](../learning/README.md) connects selected sections to this project.

[Scientific reading route](../science/README.md) · [Overview](../README.md)

The linked companion proof `Stellar-Fringe-Drift/science/ring.md` has SHA-256
`9f4367960456399aef56dcd1ed7937834f2ee63d4cbf7fcdea18fb49c86f5afb`.
