# Closure phase on a ring of telescopes

**Can individual photons reveal a phase around a long loop when every triangle is dark?** Yes. If m telescopes share coherence only with their neighbors, the required number of detected photons scales as m². A calibration sample that uses a vanishing fraction of the photons lets an adaptive single-photon receiver match the best collective measurement.

Let v be the fixed visibility between neighbors, strictly between zero and one half. At n/m² tending to c>0, the best worst-case mean cosine of the phase error tends to

```math
\exp\!\left[-\frac{1}{2c(1-\sqrt{1-4v^2})}\right].
```

For v=0.3 the information factor is 0.2. At n≈5m² the score approaches exp(−1/2), about 0.607. The receiver first interferes disjoint pairs and then applies phase corrections and a Fourier transform to each remaining photon.

This large-ring limit assumes one stable window with independent photons. Both models here allow ideal interference across the array and omit transfer losses and hardware costs.

## What if the phases drift?

At fixed ring size, each telescope can instead draw a new random offset and slope every window. [Stellar Fringe Drift](https://github.com/GoGoKo699/Stellar-Fringe-Drift) gives the shortest schedules that cancel both. A square needs **ten occupied slots in an eleven-slot window** to distinguish opposite phases. Ten consecutive slots leave them identical.

Our [individual photon receiver](science/affine.md) multiplies two-port scores within a window. It matches the best collective power of the inverse occupation probability, 3m−2 for opposite phases and 2m for a quarter-turn test, at fixed visibility and sufficient fixed window length.

## Read and reproduce

- [Model and minimax law](science/result.md)
- [Pilot calibration and Fourier detection](science/receiver.md)
- [A commuting upper bound](science/converse.md)
- [30 milestones](learning/README.md) · [Related work](references/README.md) · [Reading guide](llms.txt)

Run `python3 verification/check.py` and `python3 verification/check_affine.py` from the repository root using Python 3.10 or later with NumPy. The [verification guide](verification/README.md) gives the expected output and the limits of the checks.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
