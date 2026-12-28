"""Floating point attack on Lemmas 4 and 5 with the actual densities W of random words, without a grid on the circle.

W = Re H on the circle, H = (1-h)/(1+h) analytic on the closed disk with real Taylor coefficients, H(0) = 1. Hence
    E_nu log|1-wz|^2 = -Re int_0^1 (H(tw)-1)/t dt   for |w| < 1.
The integrand is analytic in the disk. Panels that halve towards t = 1 resolve it for every word, so no word is skipped,
also for large ratios, where a grid on the circle fails on very sharp peaks. Exit status 0 only if all tests pass."""
import sys
import numpy as np
TOL = 1e-10
rng = np.random.default_rng(11)
x, wt = np.polynomial.legendre.leggauss(24)
edge = np.concatenate([1 - .5 ** np.arange(0, 48), [1.]])
T = np.concatenate([(b - a) / 2 * x + (a + b) / 2 for a, b in zip(edge, edge[1:])])
Q = np.concatenate([(b - a) / 2 * wt for a, b in zip(edge, edge[1:])])


def grow(gaps, s, r, z):
    a, c = np.ones_like(z), np.full_like(z, s * r)
    for g in gaps:
        s = -s
        c = c * z ** int(g)
        a, c = a + s * r * c, c + s * r * a
    return a, c


def poly(gaps, r):
    a, c, s = np.array([1.]), np.array([r]), 1
    for g in gaps:
        s = -s
        c = np.concatenate([np.zeros(int(g)), c])
        a = np.pad(a, (0, len(c) - len(a)))
        a, c = a + s * r * c, c + s * r * a
    return np.trim_zeros(a, 'b')


w4, w5, cross, n, compared = -np.inf, -np.inf, 0, 0, 0
M = 1 << 14
circle = np.exp(2j * np.pi * (np.arange(M) + .5) / M)
for t in range(250):
    rho = [2, 2, 3, 1.5, 10][t % 5]
    r, g2 = (rho - 1) / (rho + 1), (1 + rho) ** 2 / 4 / rho
    top = int(rng.choice([2, 4, 9]))
    u, v = (rng.integers(1, top, rng.integers(0, 7)) for _ in range(2))
    L = int(rng.choice([1, 2, 5, 12, 40]))

    def h(z):
        a, c = grow(u, 1, r, z)
        al, be = grow(v[::-1], (-1) ** (len(u) + 1 + len(v)), r, z)
        return z ** L * be * c / al / a

    def mean_log(w):
        """E_nu log|1-wz|^2, with (H-1)/t = -2h/((1+h)t)"""
        k = h(T * w)
        return np.sum(Q * (2 * k / (1 + k) / T).real)

    A = poly(u, r)
    zeros = 1 / np.roots(A[::-1]) if len(A) > 1 else np.array([])
    assert np.all(abs(zeros) < 1)
    left = np.log(g2) * (len(u) + 1) + sum(mean_log(w) for w in zeros)
    if len(zeros):                              # without zeros both sides are equal
        w5 = max(w5, left - np.log(g2) * (len(u) + 1) - 2 * np.log(2) * sum(u) / L)
    for q in (.3, .9, .99, .999, .999999):
        w = q * np.exp(2j * np.pi * rng.random())
        w4 = max(w4, mean_log(w) - 2 / L * np.log1p(q ** L))
    k = h(circle)
    W = (1 - abs(k) ** 2) / abs(1 + k) ** 2
    if abs(W.mean() - 1) < 1e-12:               # cross-check with a grid where the grid resolves the density
        a, _ = grow(u, 1, r, circle)
        cross = max(cross, abs(np.mean(W * np.log(g2 ** (len(u) + 1) * abs(a) ** 2)) - left))
        compared += 1
    n += 1
eq = max(abs(np.mean(np.log(abs(1 - q * np.exp(1j * np.pi * (2 * np.arange(L) + 1) / L)) ** 2)) - 2 / L * np.log1p(q ** L))
         for L in (1, 2, 7, 30) for q in (.2, .9, .999))
ok = w4 <= TOL and w5 <= TOL and cross <= 1e-8 and eq <= TOL and compared > 50
print("words", n, "skipped 0")
print("largest (left - right), Lemma 4: %.2e, Lemma 5 (words with zeros): %.2e, allowed rounding %.0e" % (w4, w5, TOL))
print("cross-check with a grid on %d words, largest difference %.1e" % (compared, cross))
print("equality case of Lemma 4, largest error %.1e" % eq)
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
