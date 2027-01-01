# A learning route through stellar closure phase

## From the textbook to the model

John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018.

Use [§§2.1–2.3 on states, channels and measurements](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf). The book's register becomes a single photon's m possible spatial modes. Its state is ρ and its measurement operators are projectors onto interferometer output modes. Unitary conjugation describes a known phase plate. The proof adds a statistical step beyond the book. Calibration errors enter the final score through two specific trigonometric averages, and a broad-prior comparison controls wrapped errors.

## From an unknown reference to a drifting ring

Stephen D. Bartlett, Terry Rudolph and Robert W. Spekkens, [Reference frames, superselection rules, and quantum information](https://arxiv.org/pdf/quant-ph/0610030), arXiv version 3, §§II.B–C, Eq. (2.14). Their group average describes an unknown reference. Here the group has one offset and one slope circle per telescope, and its unitary acts on the whole window by a product of slot phase plates.

For a square, assign the four consecutive forward edges to times 0, 1, 2 and 3. The offsets cancel. The slope at site zero has coefficient 0−3, so averaging it kills the product. Instead give each edge two forward times from the pairs (0,7), (1,6), (2,5) and (3,4). Now every time sum is seven. This preserves twice the angle, which gives the same answer for opposite phases. The [receiver and proof](../science/affine.md) explain how to combine single-photon outcomes before averaging and when a first harmonic becomes available.

## The 30 milestones

The first ten steps identify the invariant phase and the physical budget. The remaining twenty explain how a receiver cancels its own calibration error and why a more general measurement cannot beat it. The final comparison asks which parts still work with fresh drift.

Each step lists the preceding step it builds on. The linked section identifies where the connection enters the argument.

### Background and preliminaries

| Step and prerequisite | Question | Understanding target and connection |
|---|---|---|
| M01 · start | How can one photon probe several telescopes? | The mode index labels alternatives within one state. It does not count separate photons. [Model and minimax law](../science/result.md) |
| M02 · M01 | What do diagonal entries measure? | Equal entries 1/m give equal site probabilities and sum to one. [Model and minimax law](../science/result.md) |
| M03 · M02 | How does a pair of modes encode a phase? | An off-diagonal matrix entry has both a magnitude and an argument. [Model and minimax law](../science/result.md) |
| M04 · M03 | Which baselines carry coherence? | Only adjacent sites have nonzero off-diagonal entries, so every triangle loses an edge. [Model and minimax law](../science/result.md) |
| M05 · M04 | Why is this a valid density matrix? | The diagonal exceeds the sum of the two off-diagonal magnitudes in every row. [Model and minimax law](../science/result.md) |
| M06 · M05 | What does a local piston change? | A local phase shift adds opposite signs to the two incident edge phases. [Model and minimax law](../science/result.md) |
| M07 · M06 | Why is a whole loop observable? | Site offsets telescope to zero around the cycle, leaving the summed phase modulo a turn. [Model and minimax law](../science/result.md) |
| M08 · M07 | Why score a cosine? | The real part of the circular error moment treats equivalent angles identically. [Model and minimax law](../science/result.md) |
| M09 · M08 | What does worst case mean? | A single measurement rule must work for all fixed phase vectors in the model. [Model and minimax law](../science/result.md) |
| M10 · M09 | What is the experimental budget? | The stable model counts n detected photons. With [fresh drift](../science/affine.md) the budget counts windows, including empty ones. [Model and minimax law](../science/result.md) |

### Narrative and innovation

| Step and prerequisite | Question | Understanding target and connection |
|---|---|---|
| M11 · M10 | What does a balanced two-port readout reveal? | Two settings read the quadratures of one coherence. Randomizing them gives a [complex score](../science/affine.md). [Pilot calibration and Fourier detection](../science/receiver.md) |
| M12 · M11 | How are all edges calibrated? | Two or three disjoint matchings let one photon test a random edge of a chosen color. [Pilot calibration and Fourier detection](../science/receiver.md) |
| M13 · M12 | Why does a subquadratic pilot suffice? | Each selected edge receives order $`m^{5/6}`$ counts, enough for simultaneous angle concentration. [Pilot calibration and Fourier detection](../science/receiver.md) |
| M14 · M13 | Why can the pilot phases be nearly aligned? | The required neighboring plate differences sum to zero, so integrating them closes the loop. [Pilot calibration and Fourier detection](../science/receiver.md) |
| M15 · M14 | What does changing one lift by a turn buy? | It keeps the common offset small without changing any optical phase. [Pilot calibration and Fourier detection](../science/receiver.md) |
| M16 · M15 | How does Fourier interference collect the residual? | Every edge enters a Fourier click probability with the same phase factor. [Pilot calibration and Fourier detection](../science/receiver.md) |
| M17 · M16 | Which two statistics survive the readout? | Only the empirical mean cosine and sine of the residual phases enter the law. [Pilot calibration and Fourier detection](../science/receiver.md) |
| M18 · M17 | What is the score for a common phase? | Differentiating the log click probability gives a bounded odd function. [Pilot calibration and Fourier detection](../science/receiver.md) |
| M19 · M18 | Where does the constant J come from? | A periodic Riemann sum of the squared score converges to the single-shift information. [Pilot calibration and Fourier detection](../science/receiver.md) |
| M20 · M19 | Can cosine errors bias the total estimate? | Oddness makes their coefficient vanish in the integral and shrink as 1/m on the grid. [Pilot calibration and Fourier detection](../science/receiver.md) |
| M21 · M20 | Why is the remaining nonlinear bias small? | The sine remainder is cubic, so its sum vanishes even when the sum of squares grows. [Pilot calibration and Fourier detection](../science/receiver.md) |
| M22 · M21 | How does noise scale after aggregation? | Multiplication by m turns a sample mean at n of order m² into constant angular uncertainty. [Pilot calibration and Fourier detection](../science/receiver.md) |
| M23 · M22 | Why is a normal approximation useful on a circle? | Taking the first characteristic function handles every possible winding number. [Pilot calibration and Fourier detection](../science/receiver.md) |
| M24 · M23 | How can a smaller model upper-bound the score? | Equal edge angles form an allowed subfamily against which any receiver can be tested. [A commuting upper bound](../science/converse.md) |
| M25 · M24 | Why does a collective receiver lose its advantage there? | Common eigenvectors turn any joint measurement into processing of classical Fourier outcomes. [A commuting upper bound](../science/converse.md) |
| M26 · M25 | Which likelihood terms survive? | Bounded derivatives leave a random linear score and deterministic quadratic curvature. [A commuting upper bound](../science/converse.md) |
| M27 · M26 | How does a prior control worst-case performance? | The best posterior angle points along the complex posterior mean. [A commuting upper bound](../science/converse.md) |
| M28 · M27 | Why may expectations pass to the limit? | The second likelihood moment is uniformly bounded for each fixed finite prior interval. [A commuting upper bound](../science/converse.md) |
| M29 · M28 | What happens when the prior becomes broad? | The interval boundary cost vanishes, leaving the Fourier transform of Gaussian noise. [A commuting upper bound](../science/converse.md) |
| M30 · M29 | What changes when the angles reset? | With [independent affine windows](../science/affine.md), balanced products replace a common pilot. For fixed m, the first odd winding determines the cost of resolving opposite phases. |

[Scientific reading route](../science/README.md) · [Sources](../references/README.md) · [Overview](../README.md)
