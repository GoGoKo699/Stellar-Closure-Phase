# A receiver that cancels calibration noise

## Calibrate disjoint pairs

Spend $`\lfloor m^{11/6}\rfloor`$ photons on a pilot. Color the edges of the cycle with at most three colors and split the pilot equally among color and quadrature settings. For each matching, interfere its disjoint pairs in the two balanced bases, with relative phases 0 and π/2. Each edge receives a click with probability 2/m when selected. Conditional on this event, a signed port gives mean v cos θⱼ or v sin θⱼ up to a known sign. Use the argument of these two estimates as θ̂ⱼ. Assign zero in case of an empty sample or vanishing estimated vector. Binomial concentration for the counts, bounded-variable concentration for the means and a union bound give, uniformly with probability tending to one, wrapped residuals rⱼ = θⱼ−θ̂ⱼ of maximum size $`O_v(m^{-5/12}\sqrt{\log m})`$.

## Align the edges

Put h = Σ θ̂ⱼ/m, choosing real lifts so |h| ≤ π/m. This can always be done by shifting one estimate by an integer number of turns. A diagonal phase plate whose j-th phase minus its next phase equals h−θ̂ⱼ exists because those differences sum to zero. It sets all new edge phases to h+rⱼ. For each remaining photon apply the discrete Fourier measurement in the basis with j-th entry exp(2πikj/m)/√m. With C and S the empirical means of cosine and sine of the residual angles, the resulting probabilities are

```math
\begin{aligned}m q_k &= 1+2v(C\cos x_k-S\sin x_k),\\x_k &= h+2\pi k/m,\\C+iS &= \frac1m\sum_j e^{ir_j}.\end{aligned}
```

## Score the clicks

Score a click k with g(xₖ) = −2v sin xₖ/(1+2v cos xₖ). Put $`J_m`$ = (1/m)Σ 4v² sin² xₖ/(1+2v cos xₖ). Report Σ θ̂ⱼ + m times the sample mean score divided by $`J_m`$, modulo 2π.

For the law at zero residuals the mean score is zero. Its derivative for a common residual is $`J_m`$, converging uniformly to J by a circular Riemann sum. For the integral use 4v² sin² x/(1+2v cos x) = 1−2v cos x − (1−4v²)/(1+2v cos x) and the elementary integral of 1/(1+2v cos x). The coefficient of C−1 in the mean score is the equal-grid average of 2v g(x) cos x, an odd smooth periodic function with integral zero, hence $`O_v(1/m)`$ uniformly in h. This term matters because m times the squared pilot error need not vanish. But m times the cube of the maximum error tends to zero, so mS = Σ rⱼ + o(1). Thus the unwrapped conditional mean agrees with the sum of the chosen pilot lifts plus the sum of residuals up to o(1). This target equals Φ modulo full turns. The conditional score variance tends uniformly to J. The scores are uniformly bounded, so the centered sum after scaling has limiting normal variance 1/(cJ), also along every sequence of good pilot outcomes. Taking its first circular moment and discarding the negligible bad event yields the claimed score.

[Model and minimax law](result.md) · [Reading route](README.md) · [A commuting upper bound](converse.md)
