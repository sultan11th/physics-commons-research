#!/usr/bin/env python3
"""Checks for: one repeated pulse pair is optimal for all periods (PC-91498).

Run:  python3 -I verify.py      (numpy, scipy, sympy, about 6 seconds on one core)

What a PASS line means is written in the line itself.  The theorem for all
parameters and all periods rests on proof.md.  This program
 (a) proves the algebraic identities of the proof symbolically,
 (b) tests every intermediate statement on random parameters in floating point,
 (c) tests the final inequality on random and optimised longer periods,
 (d) runs negative controls: wrong statements that must be rejected.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import sys
import time
from fractions import Fraction as Fr
import random
import numpy as np
import sympy as sp
from scipy.optimize import minimize

T0 = time.time()
RESULT = {}
SY = np.array([[0, -1j], [1j, 0]])


def report(k, ok, text):
    RESULT[k] = bool(ok)
    print("CLAIM %s: %s  %s" % (k, "PASS" if ok else "FAIL", text), flush=True)


# ------------------------------------------------------------------ model
class Model:
    def __init__(self, eta, v, p, q):
        self.eta, self.v, self.p, self.q = eta, v, p, q
        s = np.sqrt(1 - eta * eta)
        self.s = s
        self.A = np.array([[eta + 1j * v, s], [s, -eta - 1j * v]])
        self.z = np.sqrt(complex(1 - v * v, 2 * eta * v))

    def E(self, t):                      # exp(tA), closed form
        z = self.z
        return np.cosh(z * t) * np.eye(2) + np.sinh(z * t) / z * self.A

    def Es(self, t):                     # adjoint = exp(t conj(A))
        return self.E(t).conj().T

    def value(self, times):              # (log rho(U) - pX - qY)/N
        U = np.eye(2, dtype=complex)
        for a, b in zip(times[::2], times[1::2]):
            U = self.Es(b) @ self.E(a) @ U
        lam = np.abs(np.linalg.eigvals(U)).max()
        N = len(times) // 2
        return (np.log(lam) - self.p * sum(times[::2]) - self.q * sum(times[1::2])) / N

    def pair_grid(self, a, b):           # vectorised two-time objective
        z = self.z
        x, y = z * a, np.conj(z) * b
        h = np.cosh(x) * np.cosh(y) + (1 + self.v ** 2) / abs(z) ** 2 * np.sinh(x) * np.sinh(y)
        return np.abs(np.arccosh(h + 0j).real) - self.p * a - self.q * b

    def best_pair(self, equal=False):
        """Best pair FOUND by a global log grid with refinement (not certified)."""
        if equal:
            t = np.exp(np.linspace(-9, 3.3, 4000))
            g = np.nan_to_num(self.pair_grid(t, t), nan=-9e9)
            i = int(np.argmax(g))
            for _ in range(8):
                t = np.linspace(t[max(i - 1, 0)], t[min(i + 1, len(t) - 1)], 400)
                g = self.pair_grid(t, t)
                i = int(np.argmax(g))
            return float(g[i]), t[i], t[i]
        la = lb = np.linspace(-9, 3.3, 220)
        for _ in range(11):
            a, b = np.meshgrid(np.exp(la), np.exp(lb), indexing="ij")
            g = np.nan_to_num(self.pair_grid(a, b), nan=-9e9)
            i, j = np.unravel_index(int(np.argmax(g)), g.shape)
            da, db = la[1] - la[0], lb[1] - lb[0]
            la, lb = np.linspace(la[i] - 2 * da, la[i] + 2 * da, 41), np.linspace(lb[j] - 2 * db, lb[j] + 2 * db, 41)
        return float(g[i, j]), a[i, j], b[i, j]


def random_model(rng, vmax=1.0):
    eta = rng.uniform(0.01, 0.99)
    v = 10 ** rng.uniform(-1, vmax)
    al = np.sqrt(complex(1 - v * v, 2 * eta * v)).real
    p, q = al + (1 - al) * rng.uniform(0.02, 0.98, 2)
    return Model(eta, v, p, q)


# ------------------------------------------------------------------ claim 2
def identities(wrong=False):
    e, v, c, d = sp.symbols("eta v c d")
    s = sp.sqrt(1 - e ** 2)
    I = sp.I
    A = sp.Matrix([[e + I * v, s], [s, -e - I * v]])
    B = sp.Matrix([[e - I * v, s], [s, -e + I * v]])
    one, sy = sp.eye(2), sp.Matrix([[0, -I], [I, 0]])
    sx, sz = sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[1, 0], [0, -1]])
    z2, w2 = 1 - v ** 2 + 2 * I * e * v, 1 - v ** 2 - 2 * I * e * v
    zero = lambda M: sp.simplify(sp.expand(M)) == sp.zeros(2)
    ok = zero(A * A - z2 * one) and zero(B * B - w2 * one)
    sign = 1 if wrong else -1
    ok &= zero(A * B - ((1 + v ** 2) * one + sign * 2 * v * s * sy))
    ok &= zero(B * A - ((1 + v ** 2) * one - sign * 2 * v * s * sy))
    # Q=(1+n.sigma)/2 with n.n=1, tr(QA)=c, tr(QB)=d
    nx, ny, nz = sp.symbols("nx ny nz")
    Q = (one + nx * sx + ny * sy + nz * sz) / 2
    sol = sp.solve([sp.expand((Q * A).trace() - c), sp.expand((Q * B).trace() - d)], [nx, nz], dict=True)[0]
    ny2 = 1 - sol[nx] ** 2 - sol[nz] ** 2
    ok &= sp.simplify(sp.expand((1 + v ** 2 - c * d) ** 2 - 4 * v ** 2 * (1 - e ** 2) * ny2
                                - (c ** 2 - z2) * (d ** 2 - w2))) == 0
    # tr(Q Q^T) = 1 - ny^2 when n.n = 1
    t = sp.expand((Q * Q.T).trace())
    ok &= sp.expand(t.subs(nx ** 2, 1 - ny ** 2 - nz ** 2) - (1 - ny ** 2)) == 0
    return bool(ok)


def sign_certificate():
    """(|W|^2+|N|^2)^2 - |W^2-N^2|^2 = (2 Re(W conj N))^2 and the final margin."""
    w1, w2, n1, n2 = sp.symbols("w1 w2 n1 n2", real=True)
    W, N = w1 + sp.I * w2, n1 + sp.I * n2
    P2 = sp.expand(W ** 2 - N ** 2)
    re, im = sp.re(P2), sp.im(P2)
    a = sp.expand((w1**2 + w2**2 + n1**2 + n2**2) ** 2 - re**2 - im**2 - 4 * (w1 * n1 + w2 * n2) ** 2)
    b = sp.expand((w1 + n1) ** 2 - sp.Rational(1, 2) * (w1**2 + w2**2 + n1**2 + n2**2 + re)
                  - (n1**2 - n2**2 + 2 * w1 * n1))
    return a == 0 and b == 0


# ------------------------------------------------------------------ claim 3
def sign_test(rng, n, pmax_factor=1.0):
    """Sample (eta,v,p,q,mu,nu) with Re(c^2-z^2)>=0, Re(d^2-zbar^2)>=0.
    Count cases with |1-ny^2|<1 in which the WRONG root satisfies the
    second-order condition.  Returns (eligible, violations)."""
    eta, v = rng.uniform(0.001, 0.999, n), 10 ** rng.uniform(-2, 2, n)
    z2 = 1 - v * v + 2j * eta * v
    al = np.sqrt(z2).real
    def price():
        u = rng.uniform(0, 1, n) ** rng.choice([1, 4, 0.25], n)
        return al + (pmax_factor - al) * u
    def imag(p):
        w = rng.uniform(-1, 1, n)
        w = np.where(rng.random(n) < 0.6, np.sign(w) * (1 - 10 ** rng.uniform(-6, 0, n)), w)
        return w * np.sqrt(p * p + v * v - 1)
    p, q = price(), price()
    c, d = p + 1j * imag(p), q + 1j * imag(q)
    k0 = 2 * v * np.sqrt(1 - eta ** 2)
    G2, H2, W = c * c - z2, d * d - z2.conj(), 1 + v * v - c * d
    ny = np.sqrt(W * W - G2 * H2 + 0j) / k0          # Re ny >= 0
    eligible = (np.abs(1 - ny * ny) < 1) & (ny.real > 1e-9)
    wrong = (W + k0 * ny).real ** 2 <= np.maximum(G2.real, 0) * np.maximum(H2.real, 0)
    return int(eligible.sum()), int((eligible & wrong).sum())


def sign_exact(seed, n):
    """Same final inequality in exact rational arithmetic."""
    r = random.Random(seed)
    for _ in range(n):
        f = lambda lo, hi: Fr(r.randint(lo * 1000, hi * 1000), r.randint(1, 1000))
        w1, w2, n2 = f(0, 9), f(-9, 9), f(-9, 9)
        n1 = abs(n2) + Fr(r.randint(1, 1000), 10 ** r.randint(3, 9))
        re, im = w1**2 - w2**2 - n1**2 + n2**2, 2 * (w1 * w2 - n1 * n2)
        L = (w1 + n1) ** 2                       # want L > (re+|P2|)/2
        t = 2 * L - re
        if not (t > 0 and t * t > re * re + im * im):
            return False
    return True


# ------------------------------------------------------------------ claim 4
def mechanism(m):
    """Conditions of the proof on the periodic chain of the best pair found.
    Returns worst violations (should be <= rounding)."""
    G, a, b = m.best_pair()
    M = m.Es(b) @ m.E(a)
    w, V = np.linalg.eig(M)
    i = int(np.argmax(np.abs(w)))
    x0, u0 = V[:, i], np.linalg.inv(V)[i]
    x1, u1 = m.E(a) @ x0, u0 @ m.E(-a)
    out = []
    ends = []
    zero = []
    for (F, x, u, d, pr) in ((m.E, x0, u0, a, m.p), (m.Es, x1, u1, b, m.q)):
        n = []
        for t in np.linspace(0, d, 41):
            y, om = F(t) @ x, u @ F(-t)
            n.append((om @ SY @ y) / (om @ y))
        n = np.array(n)
        out.append((np.abs(1 - n * n) - 1).max())
        ends += [n[0], n[-1]]
        zero.append(abs(n[20]))
        # Lemma 6(a), formula (4.2), with independent s, s' in [0, 3d]
        w_ = u @ F(-d)
        ss = np.linspace(0, 3 * d, 61)
        f1 = np.array([abs(x @ F(t) @ x) * np.exp(-pr * (t - d)) for t in ss])
        f2 = np.array([abs(w_ @ F(t) @ w_) * np.exp(-pr * (t - d)) for t in ss])
        out.append(f1.max() * f2.max() / abs(w_ @ F(d) @ x) ** 2 - 1)
    merge = max(np.log(abs(1 - ends[0] ** 2)), np.log(abs(1 - ends[1] ** 2))) + G
    signs = ends[0].real > 0 and ends[1].real < 0 and ends[2].real < 0 and ends[3].real > 0
    return max(out), merge, signs, max(zero)


# ------------------------------------------------------------------ claims 1, 5
def longer_periods(m, rng, equal=False):
    """Largest (value of a period) - (two-time maximum found).

    150 random perturbations of repeated best pairs with N=2,3,4,5, then one
    BFGS run each for N=2 and N=3.
    """
    G, a, b = m.best_pair(equal)
    _, a0, b0 = m.best_pair()
    worst = -np.inf
    for _ in range(150):
        N = int(rng.integers(2, 6))
        f = np.exp(rng.normal(0, rng.choice([0.05, 0.3, 1.0]), 2 * N))
        worst = max(worst, m.value(np.tile([a0, b0], N) * f) - G)
    for N in (2, 3):
        st = np.log(np.tile([a0, b0], N)) + rng.normal(0, 0.8, 2 * N)
        r = minimize(lambda t: -m.value(np.exp(np.clip(t, -12, 4))), st, method="BFGS",
                     options=dict(maxiter=60))
        worst = max(worst, -r.fun - G)
    return worst


def main():
    rng = np.random.default_rng(91498)
    # claim 1: numerical consistency of the theorem
    worst = -np.inf
    models = [random_model(rng) for _ in range(40)] + [Model(0.4, 1.5, 0.63, 0.93)]
    for m in models:
        worst = max(worst, longer_periods(m, rng))
    G, a, b = models[-1].best_pair()
    near = abs(a - 0.6039698801008234) < 1e-6 and abs(b - 0.5044544174113662) < 1e-6
    report(1, worst < 1e-8 and near,
           "TEST ONLY (theorem: proof.md): over 41 parameter points no period with N=2..5 beats the best pair found. "
           "Largest excess %.1e < 1e-8. Published optimal times at (0.4,1.5,0.63,0.93) reproduced to 1e-6" % worst)

    # claim 2
    report(2, identities(), "PROVED SYMBOLICALLY: A^2, AA*, A*A, W^2-k0^2 n_y^2=(c^2-z^2)(c'^2-zbar^2), tr QQ^T=1-n_y^2")

    # claim 3
    cert, ex = sign_certificate(), sign_exact(7, 20000)
    el, bad = sign_test(rng, 2000000)
    report(3, cert and ex and bad == 0 and el > 100000,
           "sign lemma: algebraic certificate proved symbolically, 20000 exact rational cases. "
           "TEST: %d eligible random cases, %d with the wrong sign" % (el, bad))

    # claim 4
    w1 = w2 = w3 = -np.inf
    sg = True
    for _ in range(60):
        r = mechanism(random_model(rng))
        w1, w2, w3, sg = max(w1, r[0]), max(w2, r[1]), max(w3, r[3]), sg and r[2]
    report(4, w1 < 1e-6 and w2 < 1e-6 and w3 < 1e-5 and sg,
           "TEST at 60 best pairs: mirror bounds of Lemma 6(a) (excess %.1e), pulse bound of Lemma 6(b) (log excess %.1e), signs %s, "
           "n_y=0 at half dwell (|n_y|<=%.1e)" % (w1, w2, sg, w3))

    # claim 5
    eq = 0.0
    drop = np.inf
    for m in models:
        G, a, b = m.best_pair()
        eq = max(eq, abs(m.value([a, b] * 3) - G))
        for k in range(4):
            t = np.array([a, b] * 2)
            t[k] *= 1.05
            drop = min(drop, (G - m.value(t)) / G)
    report(5, eq < 1e-9 and drop > 0,
           "TEST: three repetitions attain the bound (error %.1e). Lengthening one dwell by 5%% loses value "
           "(smallest relative loss %.1e). The equality statement is proved in proof.md" % (eq, drop))

    # negative controls
    c1 = identities(wrong=True)
    c2 = max(longer_periods(Model(0.4, 1.5, 0.63, 0.93), rng, equal=True), -1)
    el3, bad3 = sign_test(rng, 400000, pmax_factor=3.0)
    print("CONTROL A (wrong sign of sigma_y in AA*): %s" % ("rejected" if not c1 else "NOT REJECTED"))
    print("CONTROL B (bound by the best EQUAL-time pair at p!=q): %s, excess %.2e" % ("rejected" if c2 > 1e-4 else "NOT REJECTED", c2))
    print("CONTROL C (sign lemma with prices allowed above 1): %s, %d counterexamples in %d"
          % ("rejected" if bad3 > 0 else "NOT REJECTED", bad3, el3))
    ok = all(RESULT.values()) and len(RESULT) == 5 and not c1 and c2 > 1e-4 and bad3 > 0
    print("ALL PASS" if ok else "FAILURE")
    print("seconds: %.0f" % (time.time() - T0), file=sys.stderr)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
