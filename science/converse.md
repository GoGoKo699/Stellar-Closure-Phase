# Why a joint measurement cannot improve the limit

Restrict to θⱼ=u/m for all j, with any real u in a fixed interval [−A,A]. All these states are diagonal in the same Fourier basis. Measuring every photon there loses no information even against entangled readout. The resulting one-photon probabilities are (1+2v cos(2πk/m+u/m))/m.

Under u=0 the log likelihood ratio for n samples admits the uniform expansion

```math
\begin{aligned}\log L_m(u)&=u Z_m-u^2 cJ/2+o_P(1),\\Z_m &= \frac{1}{m}\sum_i g(2\pi k_i/m)\to\mathcal N(0,cJ).\end{aligned}
```

Indeed the log density has uniformly bounded first three angular derivatives. The summed third-order remainder is $`O_v(n A^3/m^3)`$, and the second derivative average concentrates on minus the Fisher information. The central limit theorem applies to the bounded triangular array. Moreover $`\mathbb E_0 L_m(u)^2\le (1+C_v A^2/m^2)^n`$ by bounding the one-sample chi-squared distance.

For a uniform prior on this interval, the best mean cosine is $`\mathbb E_0|\int_{-A}^A e^{iu}L_m(u)\,du/(2A)|`$. The uniform expansion and second-moment bound justify passage to the Gaussian experiment observing u plus independent normal noise of variance 1/(cJ). Its Bayes score tends to exp(−1/(2cJ)) as A→∞. To see this, write f for the noise density and integrate the modulus of $`\int_{-A}^A e^{iu}f(y-u)\,du`$ over y, dividing by 2A. Replacing it inside the modulus by $`\mathbf{1}_{|y|\le A}e^{iy}\int e^{-it}f(t)\,dt`$ costs at most E|noise|/A by the symmetric difference of two intervals. Every prior gives an upper bound on minimax score. Taking the limits in this order avoids assuming that small local mean-square error already controls a wrapped phase.

## Relation to earlier work

The [1.1 km stellar interferometer](https://arxiv.org/abs/2612.16860) provides a physical motivation for long baselines. Its two-endpoint experiment measures a stellar angular diameter. [Quantum-optimized phase closure](https://arxiv.org/abs/2610.06786) addresses multiphoton advantages for triangular closure and full bispectra, including short stability windows. Here every triangle product vanishes. One estimates a single growing cycle throughout one stable window, with an explicit leading minimax law. [Quantum Holonomy Sampling](https://github.com/GoGoKo699/Quantum-Holonomy-Sampling/blob/dce62110af50c8c8f714a4864e1d987dae3db057/science/model.md) supplies separate copies of pure states at the vertices. In this experiment the only resource is copies of one mixed spatial state.

[Pilot calibration and Fourier detection](receiver.md) · [Reading route](README.md) · [Sources](../references/README.md)
