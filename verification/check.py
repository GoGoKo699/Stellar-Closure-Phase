"""Check the interference law from density matrices and limiting information."""
import numpy as np

rng = np.random.default_rng(117)
for v in (0.03, 0.23, 0.47):
    for m in (4, 5, 8, 11, 19, 30, 43):
        theta = rng.uniform(-np.pi, np.pi, m)
        estimate = theta + rng.normal(0, 0.3, m)
        estimate[0] -= 2*np.pi*round(sum(estimate)/(2*np.pi))
        h = np.mean(estimate)
        plate = np.r_[0.0, np.cumsum(estimate[:-1]-h)]
        unitary = np.diag(np.exp(1j*plate))
        i = np.arange(m)
        a = np.zeros((m, m), complex)
        a[i, (i+1) % m] = v*np.exp(1j*theta)
        rho = (np.eye(m)+a+a.conj().T)/m
        assert np.linalg.eigvalsh(rho)[0] > 0
        basis = np.exp(2j*np.pi*np.outer(i,i)/m)/np.sqrt(m)
        p = np.diag(basis.conj().T@unitary@rho@unitary.conj().T@basis)
        mean = np.mean(np.exp(1j*(theta-estimate)))
        q = (1 + 2*v*np.real(np.exp(1j*(h+2*np.pi*i/m))*mean))/m
        assert np.max(abs(p-q)) < 1e-12 and abs(sum(q)-1) < 1e-12
    x = h + 2*np.pi*np.arange(2048)/2048
    score = -2*v*np.sin(x)/(1+2*v*np.cos(x))
    assert abs(np.mean(score*np.cos(x))) < 1e-12
    assert abs(np.mean(score**2*(1+2*v*np.cos(x)))-(1-np.sqrt(1-4*v*v))) < 1e-12
print("21 density-matrix readouts and 3 limiting score identities passed.")
