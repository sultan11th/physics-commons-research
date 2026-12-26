# Entry laws for complex symmetric X with E|X_ab|^2 = 1/N and E X_ab^2 = 0 off the diagonal.
import numpy as np
def offdiag(law, size, rng):
    if law == "gauss":
        return (rng.standard_normal(size) + 1j*rng.standard_normal(size))/np.sqrt(2)
    if law == "bern":
        return (rng.choice([-1., 1.], size) + 1j*rng.choice([-1., 1.], size))/np.sqrt(2)
    if law == "skew":   # three cube roots of unity: E x = E x^2 = 0, E x^3 = 1 (non zero third cumulant)
        return np.exp(2j*np.pi*rng.integers(0, 3, size)/3)
    if law == "skew2":  # real and imaginary parts independent, two-point law with values 2 (prob 1/5), -1/2 (prob 4/5)
        f = lambda: np.where(rng.random(size) < 0.2, 2.0, -0.5)
        return (f() + 1j*f())/np.sqrt(2)
    raise ValueError(law)
def diag(law, n, rng):
    if law == "gauss":
        return rng.standard_normal(n) + 1j*rng.standard_normal(n)      # variance 2/N
    if law == "bern":
        return offdiag("bern", n, rng)
    if law == "skew":
        return 1.5*rng.choice([-1., 1.], n)                            # real signs, E x^2 not 0
    if law == "skew2":
        return np.zeros(n)
def sample(law, N, rng):
    A = np.triu(offdiag(law, (N, N), rng), 1)
    return (A + A.T + np.diag(diag(law, N, rng)))/np.sqrt(N)
