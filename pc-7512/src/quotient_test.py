"""Independent floating point test of |D psi|_p >= S_d |psi|_q on random two-channel spinors psi = (f(r) + g(r) c(x)) eta.
|psi|^2 = f^2 + r^2 g^2 and |D psi|^2 = f'^2 + (d g + r g')^2. All functions are divided by the extremal profile
u = (1+r^q)^{-(d-1)/2} and log u is kept apart, so that nothing underflows for large d. No code is shared with verify.py."""
import numpy as np
from math import lgamma, log, pi, exp
rng = np.random.default_rng(1)
s = np.linspace(-12, 12, 6001); r = np.exp(s); ds = s[1] - s[0]
def S(d):
    q = 2 * d / (d - 1); lb = lgamma((d - 1) / 2) + lgamma((d + 1) / 2) - lgamma(d)
    return d * exp((log(2) + d / 2 * log(pi) - lgamma(d / 2) - log(q) + lb) / d)
def quot(d, lu, f, fp, g, gp):
    p, q = 2 * d / (d + 1), 2 * d / (d - 1); L = log(2) + d / 2 * log(pi) - lgamma(d / 2)
    def norm(m2, e):
        with np.errstate(divide="ignore"): v = d * s + e * lu + e / 2 * np.log(m2)
        m = v.max(); return (L + m + log(np.exp(v - m).sum() * ds)) / e
    return exp(norm(fp ** 2 + (d * g + r * gp) ** 2, p) - norm(f ** 2 + (r * g) ** 2, q))
for d in (5, 6, 10, 20, 74, 75, 150, 400):
    q = 2 * d / (d - 1); n = (d - 1) / 2; lu = -n * np.log1p(r ** q); lp = -n * q * r ** (q - 1) / (1 + r ** q); o = 0 * r
    base = quot(d, lu, 1 + o, lp, o, o) / S(d); best = 9.0
    for t in range(2000):
        e = 10 ** rng.uniform(-2, 0.7); w0 = rng.uniform(0.1, 2) if t % 2 else rng.uniform(0.5, 4) / d ** 0.5
        def bump():
            c, w, a = rng.uniform(-2, 2) * min(1, 5 * w0), w0, rng.normal(); x = (s - c) / w; b = a * np.exp(-x * x / 2)
            return e * b, e * b * (-x / w) / r
        b1, b1p = bump(); b2, b2p = bump()
        best = min(best, quot(d, lu, 1 + b1, lp * (1 + b1) + b1p, b2 / r, lp * b2 / r + b2p / r - b2 / r ** 2) / S(d))
    print("d=%d  extremal profile: quotient/S_d - 1 = %.1e   2000 random spinors: smallest quotient/S_d - 1 = %.3e" % (d, base - 1, best - 1))
