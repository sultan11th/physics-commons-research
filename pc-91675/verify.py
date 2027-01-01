#!/usr/bin/env python3
"""Checks for: smooth exactly omnigenous equilibria on a solid torus with a magnetic axis
are axisymmetric, given arXiv:2612.38852, Theorem 1.

Run:  python3 -I verify.py      (numpy, scipy, sympy, mpmath, about one minute)

The theorems are proved in proof.md. This program does not prove them. It tests the
identities, signs and formulas on which the proof rests, on explicit data, with code
that does not use the proof. Every CLAIM line says what was tested.
"""
import math
import sys
import time
from fractions import Fraction

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

RNG = np.random.default_rng(20261229)
T0 = time.time()
ok_all = True


def report(n, passed, text):
    global ok_all
    ok_all = ok_all and passed
    print(f"CLAIM {n}: {'PASS' if passed else 'FAIL'} - {text}")


def note(text):
    print("   " + text)


# ----------------------------------------------------------------------------------
# An explicit equilibrium: Landreman, arXiv:2609.26742, Section 3 (sheared family).
# eps = 0 is axisymmetric, eps > 0 is not.
# ----------------------------------------------------------------------------------
class Sheared:
    def __init__(self, eps, S=1.0, lam=1.0):
        self.eps, self.S, self.lam = eps, S, lam

    def all(self, X):
        """B, DB (DB[i,j] = d_j B_i), grad s with s = psi. X has shape (3,)."""
        x, y, z = X
        lam = self.lam
        w = complex(x, y)
        wb = w.conjugate()
        K = wb * np.sqrt(1 + self.eps / wb**2)
        Xi = w * K + math.pi / 2 - self.S
        s, c = np.sin(Xi), np.cos(Xi)
        e = np.exp(-1j * lam * z)
        W = 1j * s / (2 * K)
        W_w = 0.5j * c
        Kb = wb / K                    # d K / d wbar
        Xb = w * Kb                    # d Xi / d wbar  (d Xi / d w = K)
        W_b = 1j * c * Xb / (2 * K) - 1j * s * Kb / (2 * K**2)
        H = e * W
        Hx, Hy, Hz = e * (W_w + W_b), 1j * e * (W_w - W_b), -1j * lam * H
        C = e * c
        Cx, Cy, Cz = -e * s * (K + Xb), -1j * e * s * (K - Xb), -1j * lam * C
        B = np.array([H.real, H.imag, C.real / lam])
        DB = np.array([[Hx.real, Hy.real, Hz.real],
                       [Hx.imag, Hy.imag, Hz.imag],
                       [Cx.real / lam, Cy.real / lam, Cz.real / lam]])
        sl, cl = math.sin(lam * z), math.cos(lam * z)
        gs = C.real * np.array([Cx.real, Cy.real, Cz.real])
        gs[2] += sl * cl * lam
        return B, DB, gs

    def psi(self, X):
        x, y, z = X
        w = complex(x, y)
        wb = w.conjugate()
        K = wb * np.sqrt(1 + self.eps / wb**2)
        C = np.exp(-1j * self.lam * z) * np.cos(w * K + math.pi / 2 - self.S)
        return 0.5 * (math.sin(self.lam * z)**2 + C.real**2)

    def start(self, k, ang):
        """A point of the surface psi = k^2/2 in the half plane y = 0, x > 0."""
        z = -math.asin(k * math.sin(ang)) / self.lam
        tgt = k * math.cos(ang)

        def g(x):
            w = complex(x, 0)
            K = w * np.sqrt(1 + self.eps / w**2)
            return (np.exp(-1j * self.lam * z) * np.cos(w * K + math.pi / 2 - self.S)).real - tgt
        # on y = 0: w K = x sqrt(x^2+eps), equal to S on the axis
        x0 = math.sqrt((math.sqrt(4 * self.S**2 + self.eps**2) - self.eps) / 2)
        return np.array([brentq(g, 0.6 * x0, 1.4 * x0, xtol=1e-15), 0.0, z])


def curl_of(D):
    return np.array([D[2, 1] - D[1, 2], D[0, 2] - D[2, 0], D[1, 0] - D[0, 1]])


# ----------------------------------------------------------------------------------
# CLAIM 1: identities behind the time analyticity of field lines
# ----------------------------------------------------------------------------------
def claim1():
    fld = Sheared(2.0)
    bal = 0.0
    for _ in range(40):
        X = fld.start(0.3 * RNG.uniform(0.1, 1), RNG.uniform(0, 2 * math.pi))
        B, DB, gs = fld.all(X)
        J = curl_of(DB)
        # p = p_a - psi / lam^2
        bal = max(bal, abs(np.trace(DB)), np.abs(np.cross(J, B) + gs / fld.lam**2).max(), abs(B @ gs))
    note(f"explicit equilibrium: largest residual of div B, force balance, B.grad s: {bal:.1e}")

    def rhs(t, Y):
        B, DB, _ = fld.all(Y[:3])
        return np.concatenate([B, (DB @ Y[3:].reshape(3, 3)).ravel()])
    worst = 0.0
    control = np.inf
    for _ in range(12):
        X = fld.start(0.3 * RNG.uniform(0.2, 1), RNG.uniform(0, 2 * math.pi))
        zeta, gz = RNG.uniform(0.2, 1), RNG.normal(size=3)     # value and gradient of the cutoff at X
        tau = RNG.uniform(0.3, 1.0)
        sol = solve_ivp(rhs, (0, tau * zeta), np.concatenate([X, np.eye(3).ravel()]),
                        method="DOP853", rtol=1e-13, atol=1e-14)
        Y = sol.y[:, -1]
        v, Dv0, _ = fld.all(Y[:3])
        A = Y[3:].reshape(3, 3) + tau * np.outer(v, gz)        # D eta
        Dv = Dv0 @ A                                           # chain rule
        om = curl_of(fld.all(X)[1])
        Ai = np.linalg.inv(A)
        r1 = abs(np.trace(Dv @ Ai))
        r2 = np.abs(curl_of(Dv @ Ai) - (A - tau * np.outer(v, gz)) @ om).max()
        worst = max(worst, r1, r2)
        control = min(control, np.abs(curl_of(Dv @ Ai) - A @ om).max())
    note(f"div and curl system for v = B(eta_tau): largest residual {worst:.1e}, "
         f"control without the cutoff term: at least {control:.1e}")
    # the left inverse of (div, curl): Fourier symbol identity, exact
    k = sp.symbols('k1:4', real=True)
    a = sp.symbols('a1:4')
    kv, av = sp.Matrix(k), sp.Matrix(a)
    lhs = (kv * kv.dot(av) - kv.cross(kv.cross(av))) - kv.dot(kv) * av
    sym = all(sp.expand(t) == 0 for t in lhs)
    note(f"identity grad div - curl curl = Laplacian (exact symbol): {sym}")
    report(1, bal < 1e-11 and worst < 1e-9 and control > 1e-3 and sym,
           "tested the div-curl identities behind Theorem 1 on an explicit 3D equilibrium. "
           "The theorem itself is proved in proof.md, Section 2.")


# ----------------------------------------------------------------------------------
# CLAIM 2: exact inversion of the bounce integrals
# ----------------------------------------------------------------------------------
def claim2():
    b, c, t, h = sp.symbols('b c t h', positive=True)
    hh = b + (c - b) * sp.sin(t)**2
    # dh / sqrt((h-b)(c-h)) = 2 dt
    val = sp.simplify(sp.integrate(sp.expand(2 * (2 * hh - b)), (t, 0, sp.pi / 2)) - sp.pi * c)
    f = sp.symbols('f', positive=True)
    W = -sp.sqrt(1 - f / h) / f
    der = sp.simplify(sp.diff(W, f) - (2 * h - f) / (2 * f**2 * sp.sqrt(h) * sp.sqrt(h - f)))
    bad = sp.simplify(sp.integrate(sp.expand(2 * (hh - b)), (t, 0, sp.pi / 2)) - sp.pi * c)
    note(f"kernel identity minus pi c: {val}. Primitive of the weight: {der}. Control kernel (h-b): {bad}")
    # a second check with 40 digits: recover the distribution from the bounce integrals
    mp.mp.dps = 40
    worst = mp.mpf(0)
    for _ in range(4):
        pts = sorted(mp.mpf(float(u)) for u in RNG.uniform(0.6, 1.2, 4))
        wts = [mp.mpf(float(u)) for u in RNG.normal(size=4)]
        cc = mp.mpf('1.25')

        def D(hv):
            return sum(q * (2 * hv - p) / mp.sqrt(hv - p) for p, q in zip(pts, wts) if p < hv)
        tot = mp.mpf(0)
        ends = pts + [cc]
        for i in range(4):
            tot += mp.quad(lambda x: D(x) / mp.sqrt(cc - x), [ends[i], (ends[i] + ends[i + 1]) / 2, ends[i + 1]],
                           maxdegree=12)
        worst = max(worst, abs(tot - mp.pi * cc * sum(wts)))
    note(f"recovered total mass of random point measures, largest error {mp.nstr(worst, 3)}")
    report(2, val == 0 and der == 0 and bad != 0 and worst < mp.mpf(10)**-15,
           "exact symbolic check of the inversion kernel (integral = pi c) and of the primitive of the drift weight.")


# ----------------------------------------------------------------------------------
# CLAIM 3: one irrational surface, omnigenous <=> quasisymmetric
# ----------------------------------------------------------------------------------
def series_inverse(coef, k, n):
    """f = M - x^(2k)(1 + coef[0] x + ...). Return c_1..c_n with x = sum c_m s^m, s^(2k) = M - f. Exact."""
    # y(x) = x (1 + ...)^(1/2k)
    e = Fraction(1, 2 * k)
    u = [Fraction(1)] + [Fraction(q) for q in coef][:n - 1]
    u += [Fraction(0)] * (n - len(u))
    r = [Fraction(1)] + [Fraction(0)] * (n - 1)           # r = u^e  by  u r' = e u' r
    for m in range(1, n):
        r[m] = sum((e * i - (m - i)) * u[i] * r[m - i] for i in range(1, m + 1)) / m
    # Lagrange inversion: c_m = (1/m) [x^(m-1)] r^(-m)
    out = []
    for m in range(1, n + 1):
        p = [Fraction(1)] + [Fraction(0)] * (n - 1)
        for q in range(1, n):
            p[q] = sum((-m * i - (q - i)) * r[i] * p[q - i] for i in range(1, q + 1)) / q
        out.append(p[m - 1] / m)
    return out


def claim3():
    # (a) both branches at a maximum come from one analytic function, with the stated signs
    mp.mp.dps = 60
    worst = mp.mpf(0)
    ctrl = mp.inf
    for k in (1, 2, 3):
        for _ in range(3):
            coef = [Fraction(int(q), 7) for q in RNG.integers(-5, 6, 4)]
            if coef[0] == 0:
                coef[0] = Fraction(1, 7)
            n = 26
            cs = [mp.mpf(q.numerator) / q.denominator for q in series_inverse(coef, k, n)]
            s = mp.mpf('0.002')

            def drop(x):
                return x**(2 * k) * (1 + sum((mp.mpf(q.numerator) / q.denominator) * x**(i + 1)
                                             for i, q in enumerate(coef)))
            right = mp.findroot(lambda x: drop(x) - s**(2 * k), (s, 1.01 * s), tol=1e-110, maxsteps=200)
            left = -mp.findroot(lambda x: drop(x) - s**(2 * k), (-s, -1.01 * s), tol=1e-110, maxsteps=200)
            rs = sum(c * s**(m + 1) for m, c in enumerate(cs))
            ls = sum((-1)**m * c * s**(m + 1) for m, c in enumerate(cs))   # (-1)^(m+1), m counted from 1
            worst = max(worst, abs(right - rs) / s, abs(left - ls) / s)
            ctrl = min(ctrl, abs(left - rs) / s)
    note(f"distances to the level on both sides of a maximum (orders 2, 4, 6): error {mp.nstr(worst, 3)}, "
         f"control with the wrong sign rule {mp.nstr(ctrl, 3)}")
    good_a = worst < mp.mpf(10)**-40 and ctrl > mp.mpf(10)**-6

    # (b) linearised condition: only quasisymmetric modes survive
    golden = (math.sqrt(5) - 1) / 2
    profiles = {
        "one nondegenerate maximum": (lambda u: 1 + 0.2 * np.cos(u), 1.2),
        "one maximum of order 4": (lambda u: 1.2 - 0.1 * (1 - np.cos(u))**2, 1.2),
        "two equal maxima of orders 4 and 2": (lambda u: 1.2 - 0.15 * np.sin(u)**2 * (1 - np.cos(u)), 1.2),
    }

    def wells(b, h):
        g = np.linspace(0, 2 * np.pi, 4001)
        v = b(g) - h
        rts = [brentq(lambda u: b(u) - h, g[i], g[i + 1], xtol=1e-15)
               for i in range(4000) if v[i] * v[i + 1] < 0]
        return [(p, q) for p, q in zip(rts[:-1], rts[1:]) if b(0.5 * (p + q)) < h]
    nq = 400
    th = (np.arange(nq) + 0.5) * np.pi / nq
    good_b = True

    def svals(b, lo, top, M, N, m, n, iota):
        """Relative singular values of the linear condition on the class of the mode (m, n) modulo (M, N).
        A perturbation cos/sin(m theta - n phi) of b(M theta - N phi) has, on the line a, the phase
        kappa a + r u with r = (m iota - n)/nu, kappa = (M n - m N)/nu. The factor kappa is left out."""
        nu = M * iota - N
        r0 = (m * iota - n) / nu
        rows = []
        for h in lo + (top - lo) * np.linspace(0.08, 0.97, 16):
            for (p, q) in wells(b, h):
                u = 0.5 * (p + q) + 0.5 * (q - p) * np.cos(th)
                fu = b(u)
                wt = (2 * h - fu) / (fu**2 * np.sqrt(np.maximum(h - fu, 1e-300)))
                wt = wt * np.sin(th) * 0.5 * (q - p) * np.pi / nq
                rows.append([np.sum(wt * np.exp(1j * (r0 + j - round(r0)) * u)) for j in range(-2, 3)])
        sv = np.linalg.svd(np.array(rows), compute_uv=False)
        return sv[-1] / sv[0]
    for name, (b, top) in profiles.items():
        lo = b(np.linspace(0, 2 * np.pi, 4001)).min()
        smin = np.inf
        for (M, N) in ((1, 0), (1, 1), (0, 1), (2, 1), (1, -2)):
            # one representative (m, n) per class modulo (M, N), the class number is M n - m N
            for cls in (-2, -1, 1, 2):
                m, n = next((m, n) for m in range(-4, 5) for n in range(-4, 5) if M * n - m * N == cls)
                smin = min(smin, svals(b, lo, top, M, N, m, n, golden))
        note(f"linear test, {name}: smallest relative singular value on non-quasisymmetric classes {smin:.1e}")
        good_b = good_b and smin > 1e-5
    b, top = profiles["one nondegenerate maximum"]
    ctrl_b = svals(b, 0.8, top, 1, 0, 2, 1, 0.5)          # closed field lines, iota = 1/2
    note(f"control with closed field lines (iota = 1/2), where rigidity must fail: {ctrl_b:.1e}")
    good_b = good_b and ctrl_b < 1e-12
    report(3, good_a and good_b,
           "tested the branch series at maxima of orders 2, 4, 6 and the linearised rigidity for three profiles "
           "and five helicities. The equivalence is proved in proof.md, Section 4.")


# ----------------------------------------------------------------------------------
# CLAIM 4: the drift of trapped orbits in explicit equilibria
# ----------------------------------------------------------------------------------
def drift_ratio(fld, X0, T, frac):
    """Bounce integral of v_d . grad s over trapped orbits on the line through X0.
    Returns a list of (integral of drift) / (integral of |drift|)."""
    sol = solve_ivp(lambda t, X: fld.all(X)[0], (0, T), X0, method="DOP853", rtol=1e-13, atol=1e-14,
                    dense_output=True)
    tt = np.linspace(0, T, 6000)
    mod = np.array([np.linalg.norm(fld.all(X)[0]) for X in sol.sol(tt).T])

    def f(t):
        return np.linalg.norm(fld.all(sol.sol(t))[0])
    res = []
    lo, hi = mod.min(), mod.max()
    for fr in frac:
        h = lo + fr * (hi - lo)
        sg = np.sign(mod - h)
        rts = [brentq(lambda t: f(t) - h, tt[i], tt[i + 1], xtol=1e-14, rtol=1e-14)
               for i in range(len(tt) - 1) if sg[i] * sg[i + 1] < 0]
        for p, q in zip(rts[:-1], rts[1:]):
            if f(0.5 * (p + q)) >= h:
                continue
            n = 120
            th = (np.arange(n) + 0.5) * np.pi / n
            ts = 0.5 * (p + q) + 0.5 * (q - p) * np.cos(th)
            val = []
            for t, sth in zip(ts, np.sin(th)):
                B, DB, gs = fld.all(sol.sol(t))
                m = np.linalg.norm(B)
                gB = DB.T @ B / m
                bb = B / m
                kappa = DB @ B / m**2 - bb * (bb @ gB) / m
                # energy per mass E = mu h with mu = 1. v_par^2 = 2 (h - B)
                vp2 = 2 * (h - m)
                vd = np.cross(bb, vp2 * kappa + gB) / m         # unit charge and mass
                val.append((vd @ gs) * m / math.sqrt(max(vp2, 1e-300)) * sth)   # dl = |B| dt
            val = np.array(val)
            res.append(val.sum() / np.abs(val).sum())
    return res


def claim4():
    # pointwise: the drift formula used in the proof
    fld = Sheared(2.0)
    worst = 0.0
    for _ in range(30):
        X = fld.start(0.3 * RNG.uniform(0.2, 1), RNG.uniform(0, 2 * math.pi))
        B, DB, gs = fld.all(X)
        m = np.linalg.norm(B)
        gB = DB.T @ B / m
        bb = B / m
        kappa = DB @ B / m**2 - bb * (bb @ gB) / m
        h = m * RNG.uniform(1.0, 1.5)
        lhs = np.cross(bb, 2 * (h - m) * kappa + gB) @ gs / m
        rhs = (2 * h - m) / m**3 * (np.cross(B, gB) @ gs)
        worst = max(worst, abs(lhs - rhs))
    note(f"drift formula v_d.grad s = (2h-B)/B^3 (B x grad B).grad s: largest residual {worst:.1e}")
    frac = (0.3, 0.6, 0.85)
    axi = drift_ratio(Sheared(0.0), Sheared(0.0).start(0.3, 0.4), 40.0, frac)
    a = max(abs(r) for r in axi)
    note(f"axisymmetric member (eps = 0): {len(axi)} trapped orbits, largest |mean drift| / mean |drift| = {a:.1e}")
    non = drift_ratio(Sheared(0.5), Sheared(0.5).start(0.3, 0.4), 40.0, frac)
    b = max(abs(r) for r in non)
    note(f"non-axisymmetric member (eps = 0.5): {len(non)} trapped orbits, largest ratio = {b:.3f}")
    report(4, worst < 1e-11 and a < 1e-7 and b > 1e-2 and len(axi) > 3 and len(non) > 3,
           "tested the drift formula and the mean drift on explicit equilibria (zero for the axisymmetric member, "
           "not zero for the other). Quasisymmetry on every surface is proved in proof.md, Section 5. Axisymmetry is given arXiv:2612.38852, Theorem 1.")


# ----------------------------------------------------------------------------------
# CLAIM 5: without force balance the implication fails on one surface
# ----------------------------------------------------------------------------------
def claim5():
    iota = (math.sqrt(5) - 1) / 2
    top = 1.2

    def B0(X):
        return 1 + 0.2 * np.cos(X)

    def w(b):
        d = np.maximum(top - b, 1e-12)
        return 0.8 * np.exp(-0.2 / d)

    def dw(b):
        d = np.maximum(top - b, 1e-12)
        return -w(b) * 0.2 / d**2
    X = np.linspace(0, 2 * np.pi, 200001)
    slope = np.abs(dw(B0(X)) * -0.2 * np.sin(X)).max()
    note(f"largest |d/dX w(B0(X))| on a grid = {slope:.3f} (the bound below 1 is proved in proof.md)")

    def solveX(phi, th0, odd):
        lo, hi = np.zeros_like(phi), np.full_like(phi, 2 * np.pi)
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            sgn = np.where(mid < np.pi, 1.0, -1.0) if odd else 1.0
            g = mid + sgn * w(B0(mid)) * np.sin(th0) - phi
            lo, hi = np.where(g < 0, mid, lo), np.where(g < 0, hi, mid)
        return 0.5 * (lo + hi)

    def drift(h, th0, odd):
        Xh = math.acos((h - 1) / 0.2)
        s = float(w(np.array(h))) * math.sin(th0)
        p, q = Xh + s, 2 * np.pi - Xh + (-s if odd else s)
        n = 2000
        t = (np.arange(n) + 0.5) * np.pi / n
        phi = 0.5 * (p + q) + 0.5 * (q - p) * np.cos(t)
        f = B0(solveX(phi, th0, odd))
        d = 1e-5
        P = (B0(solveX(phi, th0 + d, odd)) - B0(solveX(phi, th0 - d, odd))) / (2 * d)
        g = (2 * h - f) / (f**2 * np.sqrt(np.maximum(h - f, 1e-300))) * P * np.sin(t)
        return g.sum() / np.abs(g).sum()
    good = max(abs(drift(h, t0, False)) for h in (0.85, 0.95, 1.05, 1.12) for t0 in (0.3, 1.0, 2.5, 4.0))
    ctrl = min(abs(drift(h, t0, True)) for h in (0.95, 1.05) for t0 in (0.3, 1.0))
    # Fourier amplitude outside f = f(phi): modes with nonzero theta number
    n = 256
    ph = 2 * np.pi * np.arange(n) / n
    TH, PH = np.meshgrid(ph, ph, indexing="ij")
    F = B0(solveX(PH, TH - iota * PH, False))
    A = np.abs(np.fft.fft2(F)) / n**2
    amp = A[1:, :].max()
    note(f"mean drift / mean |drift| = {good:.1e}, control (ends moved in opposite directions) at least {ctrl:.2f}")
    note(f"largest Fourier amplitude with nonzero theta number = {amp:.6f}")
    report(5, slope < 1 and good < 1e-5 and ctrl > 0.1 and amp > 0.0124,
           "tested numerically that the smooth example on one surface has zero mean drift and is not quasisymmetric. "
           "The exact statement is proved in proof.md, Section 6.")


def main():
    print("numpy", np.__version__, " sympy", sp.__version__, " mpmath", mp.__version__)
    for fn in (claim1, claim2, claim3, claim4, claim5):
        fn()
    print("ALL PASS" if ok_all else "SOME CLAIM FAILED")
    note(f"time {time.time() - T0:.0f} s") if "--time" in sys.argv else None
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    main()
