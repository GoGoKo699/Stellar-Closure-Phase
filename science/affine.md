# Reading a ring through changing phases

[Science guide](README.md) · [Stable window](result.md) · [Checks](../verification/README.md)

On a square, eight photons can reveal twice the closure phase. Even ten consecutive occupied slots cannot distinguish the phase from its opposite. Ten photons spread across eleven slots can. Individual photon measurements attain the optimal powers of the occupation probability.

## Independent windows at fixed ring size

Take m ≥ 3 fixed, allowing the triangle as a check on the [ring model](result.md). One photon has diagonal 1/m, forward entries ρ[j,j+1] = (v/m) exp(iθⱼ) around the cycle and their conjugates in reverse. All other entries vanish. The unknown closure phase Φ is the sum of the θⱼ modulo 2π. Source phases are fixed across windows.

A window contains L consecutive slots starting at zero. Each independently supplies one photon with known probability 0 < ε ≤ 1, otherwise vacuum, with no coherence between occupation patterns. Independently of those occupations each telescope draws independent uniform angles αⱼ and βⱼ anew every window. At slot t, the photon state is σₜ = DₜρDₜ† with diagonal phase plate Dₜ adding αⱼ + tβⱼ at site j. Conditional on these angles the slots are independent. The receiver knows the slot labels and can interfere spatial modes freely. It gets no record of the draws.

Write x = εv² for known 0 < v ≤ v₀ < 1/2. Put p = 2m, q = 3m−2. Define L★ to be q + 1 if four divides m and q otherwise. Count all independent windows, including empty ones.

| Task with worst-case success at least 2/3 | Minimum L | Order of windows |
| --- | --- | --- |
| Test a given Φ against Φ + π/2 | p | $`x^{-p}`$ |
| Test a given Φ against Φ + π | L★ | $`x^{-q}`$ |
| Estimate Φ on the circle to error δ | L★ | $`x^{-q}+x^{-p}\delta^{-2}`$ |

Here δ is in radians with 0 < δ ≤ 1/8. Constants may depend on m, L and v₀. The [growing-ring law](result.md) counts photons under stable phases. Its pilot cannot pool the fresh atmospheric angles in this experiment.

## Which products survive

Use the [affine phase average](https://github.com/GoGoKo699/Stellar-Fringe-Drift/blob/f15def63a8bf36a4578fa01207d8bdb40e2e79b4/science/circulation.md). In a product matrix entry a differing row and column label gives one directed edge step. Forward steps have sign +1 and reverse steps −1. Each site's offset and slope multiply differences of the adjacent edges' signed counts and signed time sums respectively. Integrating over each angle retains exactly the entries with a common count k and common signed time h on all edges. With d steps among ℓ occupied slots the entry then equals

```math
m^{-\ell} v^d e^{ik\Phi}.
```

The [schedule theorem in Stellar Fringe Drift](https://github.com/GoGoKo699/Stellar-Fringe-Drift/blob/main/science/ring.md) gives the sharp lengths. For two turns, pair times j and p−1−j on edge j, using p forward steps. For one turn at most one edge can use a single step, at time h. Each other edge needs at least three because its count is odd. Higher odd windings require at least 3m. Thus q steps are necessary for any odd signal. At L = q the sum of all times must equal mh modulo two, impossible when four divides m. Below the stated lengths the corresponding states agree exactly, even for joint measurements across windows.

For sufficiency take n = m−1 and a singleton zero. [Skolem pairs](https://arxiv.org/pdf/1303.3421#page=3) of order s with differences i yield zero-sum triples i + (s + aᵢ) − (s + bᵢ). For n congruent to 0 or 1 modulo four use ordinary pairs of order n covering 1,…,2n. For residue 3 use hooked pairs covering 1,…,2n+1 except 2n. For residue 2 take ordinary pairs of order n−1, add the triple −1 + (3n−1) − (3n−2) and translate every time up by one, including the singleton. Each edge then has sum one. These constructions use q distinct times within L★. On the square, take the following four edges in order, skipping slot nine.

> 0 &nbsp; | &nbsp; 3 + 4 − 7 &nbsp; | &nbsp; 1 + 5 − 6 &nbsp; | &nbsp; 2 + 8 − 10.

## A complex score from a single photon

Use the two-port measurements of the [stable receiver](receiver.md) without estimating the atmosphere. For each scheduled directed step a → b, let B send path a to b and vanish on all other paths. Choose independently and uniformly between the following measurements. Record zero for vacuum or a photon outside the pair.

| Observable | Recorded score Z for eigenvalue s |
| --- | --- |
| X = B + B† | s |
| Y = −iB + iB† | i s |

For an occupied slot the means of the eigenvalues are twice the real and imaginary parts of σₜ[a,b], respectively. Both observables square to the pair projector. Including vacuum and averaging the random setting gives

```math
\mathbb E[Z\mid D_t]=\varepsilon\,\sigma_t[a,b],
\qquad \mathbb E[|Z|^2\mid D_t]=2\varepsilon/m.
```

For a d-step schedule multiply the d scores to form U. **Multiply within each window before averaging.** Conditional independence factors the means and the schedule cancels every atmospheric angle. Thus

```math
\mathbb E U=(\varepsilon v/m)^d e^{ik\Phi},
\qquad \mathbb E|U|^2=(2\varepsilon/m)^d.
```

For W windows divide the sample mean by the known amplitude. Its mean squared complex error is at most (2m/x) to the power d divided by W. The two tests use k = 2 and k = 1 respectively. Choose the nearer of two opposite unit values. Error requires a deviation of at least one, so the second moment bound proves sufficiency.

For estimation split the sample between the two schedules. Project estimates onto the circle, breaking ties arbitrarily. This at most doubles chord error, and arc error is at most π/2 times chord error. Choose the square root of the second harmonic nearest the first. First-harmonic error at most π/8 and second-harmonic error at most 2δ suffice for error δ. Apply Markov's inequality to both squared errors and add the failure probabilities.

## Why collective measurements cannot lower the powers

Adapt the [triangle precision bound](https://github.com/GoGoKo699/Stellar-Fringe-Drift/blob/f15def63a8bf36a4578fa01207d8bdb40e2e79b4/science/precision.md). Condition on the occupied set. For phases separated by Δ, the averaged states P and Q in this block have eigenvalues at least b = ((1−2v₀)/m) to the power L by diagonal dominance, tensor products and averaging. For arbitrary Δ each differing entry needs at least p steps and has absolute difference at most $`Cv^p|\Delta|`$, since the winding is bounded by L. At Δ = π only odd windings contribute, with bound $`Cv^q`$. C can change between bounds.

Vectorized square roots purify these states. For D = √P−√Q the identity P−Q = √P D + D √Q multiplies each entry of D in the left P and right Q eigenbases by at least 2√b. Hence its squared Frobenius norm is bounded by that of P−Q divided by 4b. The block dimensions are bounded for fixed m and L.

Attach an orthogonal copy of the occupied set to the purification with the square root of its probability as amplitude. The overlap A is the average of Tr(√P √Q), real and nonnegative. A block needing d steps requires at least d occupied slots, an event of probability at most C times ε to the power d. Half the averaged squared distance gives

```math
1-A\le C x^p\Delta^2,\qquad
1-A\le C x^q\quad (\Delta=\pi).
```

Even with the purifying registers, the total variation distance of any readout on W windows is at most the pure-state trace distance $`\sqrt{1-A^{2W}}`$, bounded by √(2W(1−A)). Both testing errors at most 1/3 require distance at least 1/3. For estimation, phases separated by 3δ and also opposite phases force these tests by disjoint error arcs. The maximum of the two lower bounds matches their sum up to a factor of two. This proves the rates without requiring any quantum memory between photons for the upper bounds.
