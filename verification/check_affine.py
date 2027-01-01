"""Test conditional complex scores from explicit normalized output modes."""
import numpy as np


def moments(sigma, a, b, epsilon):
    mean = 0j
    second = 0.0
    # Output modes for X and Y. The unlisted modes and vacuum score zero.
    for phase, factor in [(1, 1), (-1j, 1j)]:
        for sign in (-1, 1):
            mode = np.zeros(len(sigma), complex)
            mode[a], mode[b] = 1, sign * phase
            mode /= np.sqrt(2)
            weight = 0.5 * epsilon * np.vdot(mode, sigma @ mode).real
            assert weight >= 0
            mean += weight * factor * sign
            second += weight
    np.testing.assert_allclose(mean, epsilon * sigma[a, b], rtol=1e-12)
    np.testing.assert_allclose(second, 2 * epsilon / len(sigma), rtol=1e-12)
    return mean, second


def measure(theta, alpha, beta, edges, v, epsilon):
    m = len(theta)
    rho = np.eye(m, dtype=complex) / m
    for j, angle in enumerate(theta):
        b = (j + 1) % m
        rho[j, b] = v * np.exp(1j * angle) / m
        rho[b, j] = rho[j, b].conjugate()
    assert np.linalg.eigvalsh(rho)[0] > 0
    used = set()
    mean, second = 1.0 + 0j, 1.0
    for j, (forward, reverse) in enumerate(edges):
        for direction, times in [(1, forward), (-1, reverse)]:
            a, b = j, (j + 1) % m
            if direction < 0:
                a, b = b, a
            for t in times:
                assert t not in used
                used.add(t)
                plate = np.diag(np.exp(1j * (alpha + t * beta)))
                sigma = plate @ rho @ plate.conj().T
                z, s = moments(sigma, a, b, epsilon)
                mean *= z
                second *= s
    return mean, second, len(used)


rng = np.random.default_rng(1701)
triangle = [([1], []), ([0, 6], [5]), ([2, 3], [4])]
square = [([0], []), ([3, 4], [7]), ([1, 5], [6]), ([2, 8], [10])]
for single in (triangle, square):
    m = len(single)
    double = [([j, 2 * m - 1 - j], []) for j in range(m)]
    for v, epsilon in ((0.03, 0.01), (0.41, 1.0)):
        for _ in range(4):
            theta, alpha, beta = rng.uniform(-np.pi, np.pi, (3, m))
            for k, edges in [(1, single), (2, double)]:
                for shift in (0.0, np.pi):
                    angles = theta.copy()
                    angles[0] += shift
                    mean, second, d = measure(angles, alpha, beta, edges, v, epsilon)
                    target = np.exp(1j * k * (sum(theta) + shift))
                    # Normalize first so tiny probabilities cannot pass as zero.
                    assert abs(mean / (epsilon * v / m) ** d - target) < 1e-11
                    assert abs(second / (2 * epsilon / m) ** d - 1) < 1e-11
print("64 products passed for both harmonics, including opposite phases.")
