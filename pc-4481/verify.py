#!/usr/bin/env python3
"""Checks for the five claims. Run: python3 -I verify.py  (numpy only, a few minutes on one core).
Claims 1, 2, 3 and 5 are proved in proof.md. Claim 4 is a one-loop calculation (leading order in eps) built on them.
This program tests them on independent instances: full enumeration of small graphs with loops, a transfer
calculation on long chains, and exact fractions. PASS means that these tests passed, not that a proof was checked.
Every claim has a negative control, and claims 2 to 4 have a random-field Ising (ferromagnetic) control."""
import math
import sys
from fractions import Fraction as Fr
from itertools import product

import numpy as np

RESULTS = {}


def check(n, name, ok, info=""):
    RESULTS.setdefault(n, []).append(bool(ok))
    print(f"   [{'ok' if ok else 'BAD'}] {name} {info}")


def claim(n, text):
    good = all(RESULTS[n])
    print(f"CLAIM {n}: {'PASS' if good else 'FAIL'}  {text}\n")
    return good


# ---------------------------------------------------------------- closed forms
def a_(q):                      # integral of sech^{2q}
    return math.sqrt(math.pi) * math.gamma(q) / math.gamma(q + 0.5)


def H_(n):                      # harmonic number
    return sum(1.0 / k for k in range(1, n + 1))


def F_closed(q, a):
    """F_q(a) from the recursion F_{q+1} = coth(a) F_q - F_q'/q, F_1 = a (q = 1..4)."""
    a = np.asarray(a, float)
    small = a < 0.3
    b = np.where(small, 1.0, a)
    C = 1 / np.tanh(b)
    val = {1: b, 2: b * C - 1, 3: 1.5 * b * C**2 - 1.5 * C - 0.5 * b,
           4: 2.5 * b * C**3 - 2.5 * C**2 - 1.5 * b * C + 2.0 / 3}[q]
    if q == 1:
        return a
    if np.any(small):           # cancellations at small a: direct quadrature, tabulated in a
        out = np.array(val)
        out[small] = F_quad(q, a[small])
        return out
    return val


_z = np.linspace(-45, 45, 1801)
_ch = np.cosh(_z)


def F_quad(q, a):
    a = np.atleast_1d(np.asarray(a, float))
    out = np.empty(a.shape)
    for k in range(0, a.size, 2000):
        s = np.sinh(a[k:k + 2000])[:, None] / (np.cosh(a[k:k + 2000])[:, None] + _ch[None, :])
        out[k:k + 2000] = 0.5 * (s**q).sum(1) * (_z[1] - _z[0])
    return out


# ---------------------------------------------------------------- small graphs with loops
class Graph:
    """Moebius ladder on 8 sites (3-regular, many loops), bimodal couplings, Gaussian fields."""
    n = 8
    edges = [(k, (k + 1) % 8) for k in range(8)] + [(k, k + 4) for k in range(4)]
    S = np.array(list(product([1, -1], repeat=8)))

    def __init__(self, rng, samples, sd, mode="bimodal"):
        """mode: bimodal (+-1 couplings, Gaussian fields), ferro (random-field Ising model),
        uniform (Gaussian couplings, uniform field sd)."""
        shape = (samples, len(self.edges))
        self.K = {"bimodal": lambda: rng.choice([-1.0, 1.0], size=shape), "ferro": lambda: np.ones(shape),
                  "uniform": lambda: rng.normal(size=shape)}[mode]()
        self.h = np.full((samples, self.n), sd) if mode == "uniform" else rng.normal(0, sd, size=(samples, self.n))
        self.bond = np.array([[s[a] * s[b] for a, b in self.edges] for s in self.S], float).T

    def energy(self, drop=()):
        h = self.h.copy()
        h[:, list(drop)] = 0
        return -self.K @ self.bond - h @ self.S.T

    def triplet(self, T, i, j):
        """(v_i, v_j, J) of the two-site marginal without the local fields at i and j (T=0 allowed)."""
        E = self.energy((i, j))
        F = {}
        for a in (1, -1):
            for b in (1, -1):
                e = E[:, (self.S[:, i] == a) & (self.S[:, j] == b)]
                m = e.min(1)
                F[a, b] = m if T == 0 else m - T * np.log(np.exp(-(e - m[:, None]) / T).sum(1))
        pp, pm, mp, mm = F[1, 1], F[1, -1], F[-1, 1], F[-1, -1]
        return -(pp + pm - mp - mm) / 4, -(pp - pm + mp - mm) / 4, -(pp - pm - mp + mm) / 4


def claim1():
    print("Claim 1. Exact identity for probe-field integrated connected moments.")
    rng = np.random.default_rng(101)
    g = Graph(rng, 4, 1.0)
    worst = 0.0
    for T in (0.3, 0.8, 2.0):
        for i, j in ((0, 1), (0, 2), (0, 3)):
            _, _, J = g.triplet(T, i, j)
            # direct: full enumeration of all 256 states at every pair of probe fields
            step, lim = 0.12 * T, 6 + 14 * T
            x = np.arange(-lim, lim, step)
            E = g.energy()
            si, sj = g.S[:, i], g.S[:, j]
            for k in range(4):
                w = np.exp(-(E[k] - E[k].min()) / T)
                W = {(a, b): w[(si == a) & (sj == b)].sum() for a in (1, -1) for b in (1, -1)}
                X, Y = np.meshgrid(x, x, indexing="ij")
                p = {ab: W[ab] * np.exp((ab[0] * X + ab[1] * Y - abs(X) - abs(Y)) / T) for ab in W}
                Z = sum(p.values())
                mi = sum(ab[0] * p[ab] for ab in p) / Z
                mj = sum(ab[1] * p[ab] for ab in p) / Z
                c = sum(ab[0] * ab[1] * p[ab] for ab in p) / Z - mi * mj
                for q in (1, 2, 3, 4):
                    lhs = (c**q).sum() * step**2
                    rhs = a_(q) * T * T * np.sign(J[k])**q * F_closed(q, np.array([2 * abs(J[k]) / T]))[0]
                    worst = max(worst, abs(lhs - rhs) / (T * T))
    check(1, "int int c^q = a_q T^2 sgn(J)^q F_q(2|J|/T), q=1..4, T=0.3, 0.8, 2.0", worst < 1e-6, f"worst error/T^2 {worst:.1e}")
    a = np.array([0.5, 1.0, 3.0, 8.0, 20.0])
    dev = max(np.max(abs(F_closed(q, a) - F_quad(q, a))) for q in (1, 2, 3, 4))
    check(1, "closed forms from the recursion agree with quadrature", dev < 1e-9, f"{dev:.1e}")
    lim = max(abs(F_closed(q, np.array([20.0]))[0] - (20 - H_(q - 1))) for q in (1, 2, 3, 4))
    bad = max(abs(F_closed(q, np.array([20.0]))[0] - (20 - H_(q))) for q in (1, 2, 3, 4))
    check(1, "F_q(a) - a -> -H_{q-1}", lim < 1e-9, f"{lim:.1e}")
    check(1, "negative control: -H_q instead of -H_{q-1} fails", bad > 0.1)
    return claim(1, "exact finite-temperature identity (tested by enumeration, proved in Lemmas 1 to 3)")


def claim2():
    print("Claim 2. First order in T on a finite graph with loops (8 sites, 6000 disorder samples).")
    rng = np.random.default_rng(202)
    g = Graph(rng, 6000, 1.0)
    for i, j in ((0, 2), (0, 3)):
        _, _, J0 = g.triplet(0, i, j)
        J0 = np.where(abs(J0) < 1e-12, 0, J0)
        M1, M0 = abs(J0).mean(), (J0 != 0).mean()
        rows, shift = [], []
        for T in (0.04, 0.02, 0.01, 0.005):
            _, _, J = g.triplet(T, i, j)
            shift.append((abs(J).mean() - M1) / T)
            rows.append([(0.5 * T * F_closed(q, 2 * abs(J) / T).mean() - M1) / (-0.5 * T * M0) for q in (2, 3, 4)])
        err = [max(abs(r[k] - H_(k + 1)) for k in range(3)) for r in rows]
        check(2, f"pair {i, j}: slopes/(-M0/2) -> H_1, H_2, H_3 = 1, 1.5, 1.8333",
              err[-1] < 0.03 and err[-1] < err[0], f"got {np.round(rows[-1], 4)} at T=0.005, errors by T {np.round(err, 4)}")
        check(2, f"pair {i, j}: E|J(T)| has no linear term", abs(shift[-1]) < 0.01 and abs(shift[-1]) < abs(shift[0]),
              f"(E|J(T)|-E|J0|)/T = {np.array2string(np.array(shift), precision=5)}")
        check(2, f"pair {i, j}: negative control, H_q in place of H_(q-1) fails",
              max(abs(rows[-1][k] - H_(k + 2)) for k in range(3)) > 0.1)
    for mode, text in (("ferro", "random-field Ising model"), ("uniform", "Gaussian couplings, uniform field")):
        g = Graph(np.random.default_rng(203), 6000, 1.0 if mode == "ferro" else 0.7, mode)
        _, _, J0 = g.triplet(0, 0, 3)
        J0 = np.where(abs(J0) < 1e-12, 0, J0)
        T = 0.005
        _, _, J = g.triplet(T, 0, 3)
        got = [(0.5 * T * F_closed(q, 2 * abs(J) / T).mean() - abs(J0).mean()) / (-0.5 * T * (J0 != 0).mean()) for q in (2, 3, 4)]
        check(2, f"same law for: {text}", max(abs(got[k] - H_(k + 1)) for k in range(3)) < 0.05, f"{np.round(got, 4)}")
    print("   note: the law holds for the random-field Ising model too, so it does not decide relevance by itself")
    return claim(2, "first-order law K_q/(2 a_q T) = M1 - (T/2) H_(q-1) M0 + o(T) (tested, proved in Theorem 1)")


# ---------------------------------------------------------------- long chains (tree level)
class Chain:
    """Law of (|J|, v) along a chain with couplings +-1 and Gaussian fields, by a deterministic grid recursion.
    Linear deposition keeps the mean of |J| exactly."""

    def __init__(self, T, sd=1.0, nj=420, nu=121):
        self.T = T
        self.J = np.concatenate([[0.0], np.geomspace(1e-9, 1.0, nj)])
        self.u = np.linspace(-1, 1, nu)
        g = np.linspace(-1 - 5.5 * sd, 1 + 5.5 * sd, 521)
        P = np.exp(-(g[None, :] - self.u[:, None])**2 / (2 * sd * sd))
        self.P = P / P.sum(1, keepdims=True)
        J, G = self.J[:, None], g[None, :]
        # decimate a spin with couplings J (left), 1 (right) and total field G
        def f(x):
            return abs(x) if T == 0 else T * np.logaddexp(x / T, -x / T)
        A, B, C, D = f(J + 1 + G), f(-J - 1 + G), f(J - 1 + G), f(-J + 1 + G)
        Jn = np.clip((A + B - C - D) / 4, 0, 1)
        Jn[Jn < 1e-13] = 0
        un = np.clip((A + D - B - C) / 4, -1, 1)
        k = np.clip(np.searchsorted(self.J, Jn, side="right") - 1, 0, nj - 1)
        self.wj = (Jn - self.J[k]) / (self.J[k + 1] - self.J[k])
        y = (un + 1) / 2 * (nu - 1)
        l = np.clip(y.astype(int), 0, nu - 2)
        self.wu, self.k, self.l, self.nu, self.nj = y - l, k, l, nu, nj
        self.f = np.zeros((nj + 1, nu))
        self.f[-1, (nu - 1) // 2] = 1.0

    def step(self):
        h = self.f @ self.P
        out = np.zeros((self.nj + 1) * self.nu)
        for dk, wk in ((0, 1 - self.wj), (1, self.wj)):
            for dl, wl in ((0, 1 - self.wu), (1, self.wu)):
                out += np.bincount(((self.k + dk) * self.nu + self.l + dl).ravel(), (h * wk * wl).ravel(), out.size)
        self.f = out.reshape(self.nj + 1, self.nu)

    def law(self):
        return self.J, self.f.sum(1)


def F2(a):
    a = np.maximum(a, 1e-300)
    return np.where(a < 1e-2, a * a / 3 - a**4 / 45, a / np.tanh(np.maximum(a, 1e-3)) - 1)


def minus_S(x, y):
    """-S(a,b) = F2(a) + F2(b) - [F2(a+b) + F2(|a-b|)]/2, stable for small arguments."""
    a, b = np.minimum(x, y), np.maximum(x, y)
    d = F2(a) + F2(b) - 0.5 * (F2(a + b) + F2(b - a))
    bb = np.clip(b, 0.1, 300)
    h = 1 / 3 - F2(bb) / np.sinh(bb)**2
    ser = 2 / 15 * a**2 * b**2 - 2 / 63 * (a**4 * b**2 + a**2 * b**4)      # both arguments small
    return np.where(b < 0.1, ser, np.where(a < 0.003, a * a * h, d))


def claim3():
    print("Claim 3. Critical (q=2) sector: two independent parallel connections A and B.")
    x = np.geomspace(1e-3, 600, 1200)
    A, B = np.meshgrid(x, x)
    m = minus_S(A, B)
    ratio = m / (F2(A) * F2(B))
    check(3, "0 <= -S <= (6/5) F2(a) F2(b) on a 1200 x 1200 grid", m.min() >= 0 and ratio.max() <= 1.2 * (1 + 1e-5),
          f"largest ratio {ratio.max():.5f}")
    check(3, "-S <= min(a,b)", (m - np.minimum(A, B)).max() <= 0)
    check(3, "negative control: the constant 1.15 instead of 6/5 fails", ratio.max() > 1.15)
    # series composition at a middle site with a flat field: int dg F_q(j12(g)) = T F_q(j1) F_q(j2)
    T, dev = 0.4, 0.0
    lc = lambda z: T * np.logaddexp(z / T, -z / T)
    for J1, J2 in ((0.3, 0.7), (1.0, 0.15)):
        gg = np.arange(-14, 14, 0.01)
        J12 = (lc(gg + J1 + J2) + lc(gg - J1 - J2) - lc(gg + J1 - J2) - lc(gg - J1 + J2)) / 4
        for q in (1, 2, 3, 4):
            rhs = T * F_quad(q, 2 * J1 / T)[0] * F_quad(q, 2 * J2 / T)[0]
            dev = max(dev, abs(F_quad(q, 2 * abs(J12) / T).sum() * 0.01 / rhs - 1))
    check(3, "series composition factorizes for q=1..4 (used for the legs in the one-loop formula)", dev < 1e-6, f"{dev:.1e}")
    # glue two independent loop graphs at the sites i=0, j=3 by full enumeration
    rng = np.random.default_rng(303)
    ga, gb = Graph(rng, 1500, 1.0), Graph(rng, 1500, 1.0)
    worst, rows = 0.0, []
    for T in (0.0, 0.01, 0.1, 0.5, 2.0):
        JA, JB = ga.triplet(T, 0, 3)[2], gb.triplet(T, 0, 3)[2]
        if T == 0:
            v0 = np.minimum.outer(abs(JA), abs(JB)).mean()
            continue
        X = lambda J: T / 2 * F2(2 * abs(J) / T).mean()
        XAB = T / 4 * (F2(2 * abs(JA[:, None] + JB) / T) + F2(2 * abs(JA[:, None] - JB) / T)).mean()
        V = X(JA) + X(JB) - XAB
        worst = max(worst, V / (12 / (5 * T) * X(JA) * X(JB)), V / np.minimum.outer(abs(JA), abs(JB)).mean())
        rows.append(V)
        if V < 0:
            worst = 9
    check(3, "0 <= V_T <= min(12 X_A X_B/(5T), E min(|J_A|,|J_B|)) for glued graphs", worst <= 1 + 1e-9, f"largest ratio {worst:.4f}")
    check(3, "V_T -> E min(|J_A0|,|J_B0|) as T -> 0", abs(rows[0] / v0 - 1) < 0.03, f"{rows[0]:.5f} against {v0:.5f}")
    # additivity J = J_A + J_B tested with one joint partition function of 2^14 states
    T, k = 0.6, 0
    ea, eb = ga.energy((0, 3))[k], gb.energy((0, 3))[k]
    F = {}
    for s in (1, -1):
        for t in (1, -1):
            sel = (ga.S[:, 0] == s) & (ga.S[:, 3] == t)
            F[s, t] = -T * np.log(np.exp(-(ea[sel][:, None] + eb[sel][None, :]) / T).sum())
    Jtot = -(F[1, 1] - F[1, -1] - F[-1, 1] + F[-1, -1]) / 4
    check(3, "J of the glued graph equals J_A + J_B", abs(Jtot - ga.triplet(T, 0, 3)[2][k] - gb.triplet(T, 0, 3)[2][k]) < 1e-10)
    fa, fb = Graph(rng, 1500, 1.0, "ferro"), Graph(rng, 1500, 1.0, "ferro")
    dev = 0.0
    for T in (0.1, 0.5):
        JA, JB = fa.triplet(T, 0, 3)[2], fb.triplet(T, 0, 3)[2]
        q1 = lambda J: T / 2 * F_closed(1, 2 * abs(J) / T).mean()
        dev = max(dev, abs(q1(JA) + q1(JB) - T / 2 * (2 * abs(JA[:, None] + JB) / T).mean()))
    check(3, "random-field Ising control: in its critical sector (q=1) the same quantity is zero at every T", dev < 1e-12, f"{dev:.1e}")
    return claim(3, "sharp bound on the interaction of parallel connections (tested, proved in Theorem 2)")


def loop_formula(D=7.0):
    """Numerical evaluation of the loop integral in formula (4) of proof.md at small T, in units a = 1, m = 1.
    Arms have the T=0 law L^2 exp(-L|J|) exp(-L), which is enough for the value at T=0 and the term linear in T.
    Returns Pi(0), the k^2 coefficient at T=0, and -(d Pi_q/dT)/(H_(q-1)/2) for q=2 and 4."""
    tab = np.linspace(0, 1, 4001)
    f4 = F_quad(4, tab)
    def F(q, a):
        if q == 2:
            return F2(a)
        return np.where(a < 1, np.interp(a, tab, f4), F_closed(4, np.maximum(a, 1.0)))
    gx, wx = np.polynomial.legendre.leggauss(8)
    gx, wx = (gx + 1) / 2, wx / 2
    gs, ws = np.polynomial.legendre.leggauss(16)
    top = 5.0                                   # s = L_A + L_B = y^2 removes the root singularity at D=7
    gs, ws = (gs + 1) / 2 * top, ws / 2 * top
    gj, wj = np.polynomial.legendre.leggauss(160)
    gj, wj = (gj + 1) / 2, wj / 2
    gn, wn = np.polynomial.legendre.leggauss(12)
    def core(LA, LB, q, T):
        if T == 0:                              # E min(J_A, J_B) as an integral of the product of the two tails
            x = gj * 40 / (LA + LB)
            return (wj * 40 / (LA + LB) * LA * LB * np.exp(-(LA + LB) * x)).sum()
        # J_A, J_B, J_A + J_B and |J_A - J_B| have explicit densities, so each term is a one-dimensional integral.
        # The panels are graded down to J << T: V_0 is of order s and the linear term of order T s^2 at small s,
        # so a relative error e of the J integral would be amplified to e/(T s).
        edge = np.concatenate([[0], np.geomspace(1e-3 * T, 40 / min(LA, LB), 60)])
        h = np.diff(edge)[:, None] / 2
        J = (edge[:-1, None] + h + h * gn).ravel()
        w = (h * wn).ravel()
        eA, eB = np.exp(-LA * J), np.exp(-LB * J)
        total = (LA * LB)**2 * (J * eA if abs(LA - LB) < 1e-9 else (eA - eB) / (LB - LA))
        diff = (LA * LB)**2 * (eA + eB) / (LA + LB)
        return T / 2 * (w * (LA**2 * LB * eA + LA * LB**2 * eB - (total + diff) / 2) * F(q, 2 * J / T)).sum()
    def integral(q, T, k2=False):
        tot = 0.0
        for y, w in zip(gs, ws):
            t = y * y
            for x, v in zip(gx, wx):
                LA, LB = t * x, t * (1 - x)
                tot += w * 2 * y * v * t * core(LA, LB, q, T) * t**(-D / 2) * math.exp(-t) * (LA * LB / t if k2 else 1)
        return tot
    slopes = []
    for q in (2, 4):
        p1, p2, p0 = integral(q, 0.01), integral(q, 0.02), integral(q, 0)
        d1, d2 = (p1 - p0) / 0.01, (p2 - p0) / 0.02
        slopes.append(-(2 * d1 - d2) / (H_(q - 1) / 2))
    return integral(2, 0, True), slopes


def claim4():
    print("Claim 4. Temperature is relevant: y_T = theta, leading order 2 computed in the critical sector, T=0 exponents give 2 - eps/4.")
    beta = lambda a, b: Fr(math.factorial(a - 1) * math.factorial(b - 1), math.factorial(a + b - 1))
    I2, I3, I4 = beta(3, 2), 3 * Fr(1, math.factorial(4)), beta(3, 3)
    check(4, "published I2, I3, I4 = 1/12, 1/8, 1/30 (times Gamma(eps/2))", (I2, I3, I4) == (Fr(1, 12), Fr(1, 8), Fr(1, 30)))
    k2, slopes = loop_formula()
    G = math.gamma(0.5)
    check(4, "formula (4) integrated at D=7, T=0: k^2 term equals the published I4", abs(k2 / (G / 30) - 1) < 2e-3, f"ratio {k2 / (G / 30):.5f}")
    check(4, "formula (4) integrated at D=7, T=0.01 and 0.02: linear term equals 2 I2 for q=2 and q=4",
          all(abs(x / (G / 6) - 1) < 1e-3 for x in slopes), f"ratios {np.round([x / (G / 6) for x in slopes], 5)}")
    check(4, "negative control: 2 I4 in place of 2 I2 fails", abs(slopes[0] / (G / 15) - 1) > 0.5)
    b = (I4 - I2) + 2 * (Fr(3, 2) * I4 - I3) - 4 * I4 / 2
    lam = -1 / (2 * b)
    eta, etabar = -I4 * lam, -2 * (I4 - I2) * lam
    split = -2 * (I4 / 2 - I2) * lam            # xi-exponent of the relative O(T) splitting is 2 - split' eps
    check(4, "arithmetic on the published coefficients: lambda_c=15/8, eta=-1/16, etabar=3/16, splitting exponent 2 - eps/4", (lam, eta, etabar, -split) ==
          (Fr(15, 8), Fr(-1, 16), Fr(3, 16), Fr(-1, 4)), f"theta-2 = {eta - etabar} eps, splitting {-split} eps")
    # chain amplitude a = 2 psi(1)^2 / int psi^2 from the T=0 transfer operator, independent of the grid recursion
    x, w = np.polynomial.legendre.leggauss(60)
    k = np.exp(-(x[:, None] - x[None, :])**2 / 2) / math.sqrt(2 * math.pi)
    val, vec = np.linalg.eigh(np.sqrt(w)[:, None] * k * np.sqrt(w)[None, :])
    lam0, psi = val[-1], vec[:, -1] / np.sqrt(w)
    psi1 = (np.exp(-(1 - x)**2 / 2) / math.sqrt(2 * math.pi) * psi * w).sum() / lam0
    amp = 2 * psi1**2 / (w * psi**2).sum()
    # loop core on long chains
    Ls = (10, 20, 40, 80, 160)
    TR, M, UN = {}, {}, {}
    for T in (0.0, 0.025, 0.05, 0.1, 0.2, 0.4):
        c, laws = Chain(T), {}
        for L in range(2, (80 if T == 0 else 160) + 1):
            c.step()
            if L not in Ls:
                continue
            J, p = c.law()
            laws[L] = p
            if T == 0:
                X = (p * J).sum()
                TR[T, L] = p @ np.minimum.outer(J, J) @ p / X**2
                M[L] = p[1:].sum() / X
            else:
                j = 2 * J / T
                X = T / 2 * (p * F2(j)).sum()
                mS = minus_S(j[:, None], j[None, :])
                TR[T, L] = T * (T / 2 * (p @ mS @ p)) / X**2
                if L // 4 in laws:                                      # unequal arms L/4 and L
                    o = laws[L // 4]
                    UN[T, L] = T * (T / 2 * (o @ mS @ p)) / (X * T / 2 * (o * F2(j)).sum())
    r0 = [TR[0.0, L] / L for L in (20, 40, 80)]
    check(4, "T=0: core/(X_A X_B) grows linearly in L = r^2", max(r0) / min(r0) < 1.1, f"divided by L: {np.round(r0, 4)}")
    inc = (TR[0.0, 80] - TR[0.0, 40]) / 40
    check(4, "its slope is a/2 with a from the transfer operator", abs(inc / (amp / 2) - 1) < 0.05, f"slope {inc:.4f}, a/2 = {amp / 2:.4f}")
    check(4, "T=0: M0/M1 also grows linearly in L", abs(M[80] / M[40] / 2 - 1) < 0.06, f"{np.round([M[L] for L in Ls[:4]], 2)}")
    for prod, pairs in ((4, ((0.4, 10), (0.2, 20), (0.1, 40), (0.05, 80), (0.025, 160))), (8, ((0.4, 20), (0.2, 40), (0.1, 80), (0.05, 160)))):
        v = np.array([TR[q] for q in pairs])
        d = -np.diff(v)
        check(4, f"T core/(X_A X_B) is a function of TL (TL={prod}): differences shrink with T", np.all(d > 0) and np.all(d[1:] < 0.75 * d[:-1]),
              f"{np.round(v, 3)}")
    v = np.array([UN[q] for q in ((0.2, 40), (0.1, 80), (0.05, 160))])
    check(4, "the same for unequal arms L/4 and L (TL=8)", v[0] > v[1] > v[2] and v[1] - v[2] < 0.75 * (v[0] - v[1]), f"{np.round(v, 3)}")
    top = max(x for (T, L), x in list(TR.items()) + list(UN.items()) if T > 0)
    check(4, "it saturates at the bound 12/5 for large TL", top <= 2.4001 and TR[0.4, 160] > 2.399 and TR[0.2, 160] > 2.399,
          f"T=0.2: {np.round([TR[0.2, L] for L in Ls], 4)}")
    check(4, "negative control: the T=0 growth continued to L=160 at T=0.4 violates the bound", 0.4 * r0[-1] * 160 > 2.4,
          f"{0.4 * r0[-1] * 160:.1f} > 2.4")
    # effective exponent at D=7: T=0 term ~ m^(D-8), T>0 bound ~ m^(D-6)/T, coefficients 1/60 and 1/5
    D = 7.0
    s = np.geomspace(1e-7, 400, 400001)
    w = np.gradient(s)
    n0 = 0.5 / 30 * (s**(4 - D / 2) * np.exp(-s) * w).sum()
    n1 = 0.5 * 12 / 5 / 6 * (s**(3 - D / 2) * np.exp(-s) * w).sum()
    check(4, "coefficients Gamma(5-D/2)/60 and Gamma(4-D/2)/5 of the effective exponents at D=7",
          abs(n0 / (math.gamma(1.5) / 60) - 1) < 1e-3 and abs(n1 / (math.gamma(0.5) / 5) - 1) < 1e-3)
    return claim(4, "formula (4) integrated numerically, crossover of the loop core seen on chains (perturbative derivation in Sections 4 and 5, not a proof)")


def claim5():
    print("Claim 5. Finite-temperature functions that recover the connected and the disconnected sector.")
    rng = np.random.default_rng(505)
    sd = 1.0
    g = Graph(rng, 60, sd)
    dens = lambda x: np.exp(-x * x / (2 * sd * sd)) / (sd * math.sqrt(2 * math.pi))
    i, j = 0, 2
    vi0, vj0, J0 = g.triplet(0, i, j)
    J0 = np.where(abs(J0) < 1e-12, 0, J0)
    t = (np.arange(4000) + 0.5) / 4000 * 2 - 1
    P2 = np.mean([0 if J == 0 else abs(J) * np.mean(dens(-np.sign(J) * abs(J) * t - a) * dens(abs(J) * t - b)) * 2
                  for a, b, J in zip(vi0, vj0, J0)])
    N0 = np.mean([0 if J == 0 else dens(-J - a) * dens(abs(J) - b) + dens(J - a) * dens(-abs(J) - b)
                  for a, b, J in zip(vi0, vj0, J0)])
    errs = []
    for T in (0.08, 0.04, 0.02):
        vi, vj, J = g.triplet(T, i, j)
        y = np.arange(-1.6, 1.6, 0.2 * T)
        U, V = np.meshgrid(y, y, indexing="ij")
        e2 = e4 = 0.0
        for a, b, JJ in zip(vi, vj, J):
            # c from the 2x2 weights, Gaussian average over the local fields u = H_i + v_i, u' = H_j + v_j
            E = [(s * U + r * V + JJ * s * r) / T for s, r in ((1, 1), (-1, -1), (1, -1), (-1, 1))]
            top = np.maximum(np.maximum(E[0], E[1]), np.maximum(E[2], E[3]))
            p = [np.exp(x - top) for x in E]
            c = 4 * (p[0] * p[1] - p[2] * p[3]) / (p[0] + p[1] + p[2] + p[3])**2
            w = dens(U - a) * dens(V - b) * (0.2 * T)**2
            e2 += (c**2 * w).sum() / 60
            e4 += (c**4 * w).sum() / 60
        W = e2 / a_(2) - e4 / a_(4)
        errs.append((12 / 5 * W / T**2 / N0 - 1, e2 / a_(2) / T / P2 - 1))
    check(5, "(12/5) W/T^2 -> N0, the disconnected mass", abs(errs[-1][0]) < 0.06 and abs(errs[-1][0]) < abs(errs[0][0]),
          f"N0={N0:.5f}, relative errors at T=0.08, 0.04, 0.02: {np.round([e[0] for e in errs], 4)}")
    check(5, "E c^2/(a_2 T) -> P2(0), the connected function", abs(errs[-1][1]) < 0.06 and abs(errs[-1][1]) < abs(errs[0][1]),
          f"P2={P2:.5f}, relative errors {np.round([e[1] for e in errs], 4)}")
    check(5, "negative control: W/T (wrong power) does not converge to N0", abs(12 / 5 * W / T / N0 - 1) > 0.5)
    # three points: integrate over H_0 alone, full enumeration for everything else
    k = 3
    E = g.energy((0,))
    up, dn = g.S[:, 0] == 1, g.S[:, 0] == -1
    Eu, Ed = E[:, up], E[:, dn]
    v0 = (Ed.min(1) - Eu.min(1)) / 2
    su, sd_ = g.S[up][Eu.argmin(1)], g.S[dn][Ed.argmin(1)]
    both = (su[:, j] != sd_[:, j]) & (su[:, k] != sd_[:, k])
    P3 = np.mean(both * dens(-v0))
    e3 = []
    for T in (0.08, 0.04, 0.02):
        x = np.arange(-5, 5, 0.1 * T)
        tot = 0.0
        pu = np.exp(-(Eu - Eu.min(1)[:, None]) / T)
        pd = np.exp(-(Ed - Ed.min(1)[:, None]) / T)
        for s in range(60):
            zu, zd = pu[s].sum(), pd[s].sum()
            lo = (Ed[s].min() - Eu[s].min() + 2 * x) / T + math.log(zu / zd)
            pr = 1 / (1 + np.exp(-np.clip(lo, -700, 700)))
            def mean(f):
                return pr * (pu[s] @ f[up]) / zu + (1 - pr) * (pd[s] @ f[dn]) / zd
            s0, sj, sk = g.S[:, 0], g.S[:, j], g.S[:, k]
            m0, mj, mk = mean(s0), mean(sj), mean(sk)
            c = (mean(s0 * sj) - m0 * mj) * (mean(sj * sk) - mj * mk) * (mean(sk * s0) - mk * m0)
            tot += (c * dens(x)).sum() * 0.1 * T / 60
        e3.append(tot / (a_(3) * T) / P3 - 1)
    check(5, "E[c_ij c_jk c_ki]/(a_3 T) -> P3(0)", abs(e3[-1]) < 0.06 and abs(e3[-1]) < abs(e3[0]),
          f"P3={P3:.5f}, relative errors {np.round(e3, 4)}")
    # limits of validity: the estimator ratio is bounded at T > 0
    g = Graph(rng, 3000, sd)
    worst = 0.0
    for T in (0.02, 0.1, 0.5, 2.0):
        E = g.energy()
        w = np.exp(-(E - E.min(1)[:, None]) / T)
        w /= w.sum(1)[:, None]
        m = w @ g.S
        for jj in (1, 2, 3, 4):
            c = w @ (g.S[:, 0] * g.S[:, jj]) - m[:, 0] * m[:, jj]
            e2, e4 = (c**2).mean() / a_(2), (c**4).mean() / a_(4)
            worst = max(worst, (e2 - e4) / e2)
    check(5, "estimator ratio M0hat/M1hat <= 12/(5T) (all T)", worst <= 1, f"largest ratio/bound {worst:.3f}")
    # Gaussian couplings in a uniform field, with probe fields
    g = Graph(np.random.default_rng(506), 4000, 0.7, "uniform")
    J0 = g.triplet(0, 0, 3)[2]
    J0 = np.where(abs(J0) < 1e-12, 0, J0)
    T = 0.005
    z = 2 * abs(g.triplet(T, 0, 3)[2]) / T
    d0 = 6 / 5 * (F_closed(2, z) - F_closed(4, z)).mean() / (J0 != 0).mean() - 1
    d1 = T / 2 * F_closed(2, z).mean() / abs(J0).mean() - 1
    check(5, "uniform field, Gaussian couplings, probe fields: both limits", abs(d0) < 0.03 and abs(d1) < 0.03, f"relative errors {d0:.4f}, {d1:.4f}")
    return claim(5, "low-temperature limits of the replica observables (tested, proved in Theorems 1, 3 and 4)")


if __name__ == "__main__":
    ok = [claim1(), claim2()]
    ok += [claim3(), claim4(), claim5()]
    print("ALL PASS" if all(ok) else "SOME CHECK FAILED")
    sys.exit(0 if all(ok) else 1)
