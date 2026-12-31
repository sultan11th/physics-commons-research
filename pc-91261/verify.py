#!/usr/bin/env python3
"""Checks for the theorem on axial and unrestricted static Casimir-Polder repulsion.

The theorem itself (claim 1) is a written proof in proof.md. This program checks its ingredients:
exact rational and symbolic identities, and every inequality of Sections 3 and 4 on random axial
masks in an independent finite-volume model. Run: python3 -I verify.py  (numpy, scipy, sympy, mpmath).
"""
import sys
from fractions import Fraction as Fr
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sl
import sympy as sy
import mpmath as mp

RES = {}


def say(*a):
    print(*a, flush=True)


# ---------------------------------------------------------------- claim 2: layers (exact) + 2D test
def layer(diag, j, p):
    """One layering step with vacuum, normal e_j, volume fraction p. Input and output: diagonal of B."""
    out = [p * b for b in diag]
    out[j] = 1 / (p / (1 + diag[j]) + (1 - p)) - 1
    return out


def polar_energy(sig_r, sig_p, re, nph):
    """Energy of the potential equal to x on the outer circle. sig arrays: (nr, nphi)."""
    nr = len(re) - 1
    r = .5 * (re[1:] + re[:-1])
    dr = np.diff(re)
    dp = 2 * np.pi / nph
    ph = (np.arange(nph) + .5) * dp
    idx = np.arange(nr * nph).reshape(nr, nph)
    cr = re[1:-1, None] * dp / (dr[:-1, None] / (2 * sig_r[:-1]) + dr[1:, None] / (2 * sig_r[1:]))
    nxt = np.roll(np.arange(nph), -1)
    cp = (dr / (r * dp))[:, None] * 2 / (1 / sig_p + 1 / sig_p[:, nxt])
    I = np.r_[idx[:-1].ravel(), idx.ravel()]
    J = np.r_[idx[1:].ravel(), idx[:, nxt].ravel()]
    c = np.r_[cr.ravel(), cp.ravel()]
    n = nr * nph
    K = sp.coo_matrix((np.r_[c, c, -c, -c], (np.r_[I, J, I, J], np.r_[I, J, J, I])), shape=(n, n)).tocsc()
    cb = re[-1] * dp / (dr[-1] / 2) * sig_r[-1]
    ub = re[-1] * np.cos(ph)
    d = np.zeros(n)
    d[idx[-1]] = cb
    rhs = np.zeros(n)
    rhs[idx[-1]] = cb * ub
    u = sl.spsolve(K + sp.diags(d), rhs)
    return float(u @ (K @ u) + np.sum(cb * (u[idx[-1]] - ub) ** 2))


def claim2():
    ok = True
    for chi in [Fr(1, 7), Fr(1), Fr(5, 2), Fr(40), Fr(10**6)]:
        for up in [Fr(1), Fr(1, 9), Fr(30)]:
            c2 = chi + up
            m = (c2 - chi) / (c2 * (chi + 3))
            p1 = 1 - m
            p2 = (1 - 2 * m) / p1
            p3 = (1 - 3 * m) / (p1 * p2)
            ok &= all(0 < p < 1 for p in (p1, p2, p3))
            B = [c2] * 3
            for j, p in enumerate((p1, p2, p3)):
                B = layer(B, j, p)
            ok &= B == [chi] * 3
        B = layer([chi + 1] * 3, 2, chi / (chi + 1))
        ok &= B == [chi, chi, chi / 2]
    # negative control: a wrong volume fraction must not give (chi, chi, chi/2)
    ok &= layer([Fr(4)] * 3, 2, Fr(1, 2)) != [3, 3, Fr(3, 2)]
    # independent test of the layer limit in two dimensions: ring 1<rho<2 cut into N sectors
    re = np.linspace(0, 4, 321)
    rc = .5 * (re[1:] + re[:-1])
    ring = (rc > 1) & (rc < 2)
    errs = []
    for N in (8, 16, 32, 64):
        nph = 16 * N
        on = (np.arange(nph) % 16) < 12            # p = 3/4 = chi/(chi+1), chi = 3
        s = np.ones((len(rc), nph))
        s[np.ix_(ring, on)] = 5.0                # contrast chi + 1 = 4
        t_r = np.ones((len(rc), nph))
        t_p = np.ones((len(rc), nph))
        t_r[ring] = 4.0
        t_p[ring] = 2.5
        errs.append(abs(polar_energy(s, s, re, nph) / polar_energy(t_r, t_p, re, nph) - 1))
    say("  layer test, relative energy errors for N=8,16,32,64:", " ".join("%.2e" % e for e in errs))
    ok &= all(errs[i + 1] < .6 * errs[i] for i in range(3)) and errs[-1] < 1e-3
    return bool(ok)


# ---------------------------------------------------------------- claim 3: R(1) > 0, exact
def claim3():
    ok = True
    a, x1, x3 = sy.symbols("a x1 x3", real=True)
    x2 = sy.Integer(0)
    X = sy.Matrix([x1, x2, x3 - a])
    y = sy.symbols("y1:4", real=True)
    r = sy.sqrt(sum(t**2 for t in y))
    e = sy.Matrix([1, 0, 1]) / sy.sqrt(2)
    G = sy.Matrix(3, 3, lambda i, j: sy.diff(y[i] / r**3, y[j]))
    dens = sum(G[i, j]**2 for i in range(3) for j in range(3)) - sy.Rational(1, 2) * sum(
        (G[i, :] * e)[0]**2 for i in range(3))
    dens = dens.subs(dict(zip(y, X)))
    d = sy.diff(dens, a)
    val = sy.nsimplify(sy.simplify(d.subs({x1: 40, x3: 0, a: 1})))
    r2 = Fr(1601)
    hand = Fr(-33) + Fr(3, 2) * 39 + Fr(6 * 39**2, 1601)
    ok &= sy.simplify(val - sy.Rational(hand.numerator, hand.denominator) / 1601**4) == 0
    ok &= hand > 31
    say("  derivative at (40,0,0) times r^8 =", hand, "= %.4f" % float(hand))
    # negative control: at (2,0,0) the same layers are attracted
    neg = d.subs({x1: 2, x3: 0, a: 1})
    ok &= bool(sy.N(neg) < 0)
    return bool(ok)


# ---------------------------------------------------------------- claim 4: constants
def claim4():
    ok = True
    p, z, t = sy.symbols("p z t", positive=True)
    zz = sy.symbols("zz", real=True)
    h = sy.symbols("h", real=True)
    f0 = p / (p**2 + (zz - h)**2)**sy.Rational(3, 2)
    f0p = sy.diff(f0, h).subs(h, 1)
    ok &= sy.simplify(f0p - 3 * p * (zz - 1) / (p**2 + (zz - 1)**2)**sy.Rational(5, 2)) == 0
    L = -sy.diff(p * sy.diff(f0p, p), p) - sy.diff(p * sy.diff(f0p, zz), zz) + f0p / p
    ok &= sy.simplify(L) == 0
    s = 2 * p * sy.diff(f0p, zz).subs(zz, 0)
    ok &= sy.simplify(s - 6 * p**2 * (p**2 - 4) / (1 + p**2)**sy.Rational(7, 2)) == 0
    A = -2 * p**3 * (4 + p**2) / (1 + p**2)**sy.Rational(5, 2)
    ok &= sy.simplify(sy.diff(A, p) - s) == 0
    ok &= sy.limit(A, p, sy.oo) == -2 and A.subs(p, 0) == 0
    S = -2 * A.subs(p, 2) - 2
    ok &= sy.simplify(S - (sy.Integer(256) / 5**sy.Rational(5, 2) - 2)) == 0 and bool(S < sy.Rational(26, 10))
    z2 = sy.integrate(9 * t * (4 - t) / (1 + t)**6, (t, 0, sy.oo))
    ok &= z2 == sy.Rational(3, 2)
    mp.mp.dps = 30
    q = mp.quad(lambda x: 6 * x**2 * (x**2 - 4) / (1 + x**2)**3.5 * (-3 * x) / (1 + x**2)**2.5, [0, 1, 2, 5, mp.inf])
    ok &= abs(q - mp.mpf(3) / 2) < mp.mpf(10)**-12
    say("  S =", sy.N(S, 8), " |zeta|^2 =", z2)
    # sphere of radius 1/2: |phi| <= (48+3) rho, f >= (208/27) rho, 51 <= 7*208/27, 51/2 <= 26
    ok &= Fr(3) * 2**4 == 48 and Fr(6) * Fr(3, 2) == 9      # (6/pi)*(3 pi/2) = 9 = 3^2
    ok &= Fr(8) - Fr(8, 27) == Fr(208, 27) and 51 <= 7 * Fr(208, 27) and Fr(51, 2) <= 26
    # hyperbolic circle about (1,0): Euclidean circle, centre cosh(l), radius sinh(l)
    rng = np.random.default_rng(5)
    for _ in range(200):
        l, th = rng.uniform(0, 6), rng.uniform(0, 2 * np.pi)
        x, y = np.cosh(l) + np.sinh(l) * np.cos(th), np.sinh(l) * np.sin(th)
        ok &= abs(np.arccosh(1 + ((x - 1)**2 + y**2) / (2 * x)) - l) < 1e-5
    return bool(ok)


# ---------------------------------------------------------------- claim 5: finite-volume model
class Model:
    def __init__(self, nr=120, nz=130):
        self.nr, self.nz = nr, nz
        re = np.exp(np.linspace(np.log(4e-3), np.log(250), nr + 1))
        t = np.linspace(-1, 1, nz + 1)
        ze = 0.02 * np.sinh(np.arcsinh(250 / 0.02) * t)
        ze[nz // 2] = 0
        self.r = np.sqrt(re[1:] * re[:-1])
        self.z = .5 * (ze[1:] + ze[:-1])
        self.R, self.Z = np.meshgrid(self.r, self.z, indexing="ij")
        self.DR, self.DZ = np.meshgrid(np.diff(re), np.diff(ze), indexing="ij")
        self.re, self.dz = re, np.diff(ze)
        self.idx = np.arange(nr * nz).reshape(nr, nz)
        i = self.idx
        self.I = np.r_[i[:-1].ravel(), i[:, :-1].ravel()]
        self.J = np.r_[i[1:].ravel(), i[:, 1:].ravel()]
        one = np.ones((nr, nz))
        self.low = (self.Z < 0).ravel()
        self.az = (self.DR * self.DZ / self.R).ravel()
        self.K1, self.c1 = self.form(one, one, False)
        # discrete horizontal dipole near (0,1) and its height derivative
        jz = int(np.argmin(abs(self.z - 1)))
        b, bp = np.zeros(nr * nz), np.zeros(nr * nz)
        b[i[0, jz]] = 1
        bp[i[0, jz + 1]] += 1
        bp[i[0, jz - 1]] -= 1
        lu = sl.splu(self.K1)
        q0, q1 = lu.solve(b), lu.solve(bp) / (self.z[jz + 1] - self.z[jz - 1])
        ex = (self.R / np.sqrt(self.R**2 + (self.Z - 1)**2)**3).ravel()
        w = np.where((self.R.ravel() > .2) & (self.R.ravel() < 5) & self.low)[0]
        c = np.sum(ex[w] * q0[w]) / np.sum(q0[w]**2)
        self.f0, self.f0p = c * q0, c * q1
        zz = self.f0p.reshape(nr, nz).copy()
        zz[:, nz // 2:] = zz[:, :nz // 2][:, ::-1]
        self.zeta = zz.ravel()
        self.s = self.K1 @ self.zeta
        self.S = np.abs(self.s).sum()
        self.ell = np.arccosh(1 + ((self.R - 1)**2 + self.Z**2) / (2 * self.R)).ravel()

    def form(self, al, ga, design):
        r, z = self.r, self.z
        cr = self.re[1:-1, None] * self.dz[None, :] / (r[1:] - r[:-1])[:, None] * .5 * (al[1:] + al[:-1])
        cz = (self.R * self.DR)[:, 1:] / (z[1:] - z[:-1])[None, :] * .5 * (al[:, 1:] + al[:, :-1])
        if design:
            cz[:, self.nz // 2 - 1] = 0          # design forces live below the plane only
        c = np.r_[cr.ravel(), cz.ravel()]
        n = self.nr * self.nz
        K = sp.coo_matrix((np.r_[c, c, -c, -c], (np.r_[self.I, self.J, self.I, self.J],
                                                 np.r_[self.I, self.J, self.J, self.I])), shape=(n, n)).tocsc()
        return (K + sp.diags((ga * self.DR * self.DZ / self.R).ravel())).tocsc(), c


def claim5():
    rng = np.random.default_rng(20261231)
    M = Model()
    say("  model: S = %.3f (exact 2.579...), |zeta|^2 = %.3f (exact 3/2)" % (M.S, M.zeta @ M.s))
    ok = abs(M.S - 2.5795) < .15 and abs(M.zeta @ M.s - 1.5) < .15
    worst = dict(gain=0., wf=1., C0=0., H=0., trunc=0., log=0., flux=0., dec=0., plus=-1.)
    ctrl_sign = ctrl_c0 = 0
    nd = 30
    for k in range(nd):
        A = np.zeros((M.nr, M.nz), bool)
        for _ in range(rng.integers(1, 12)):
            i0, j0 = rng.integers(0, M.nr), rng.integers(0, M.nz // 2)
            w, h = rng.integers(1, 60), rng.integers(1, 25)
            if rng.random() < .5:
                w = rng.integers(1, 4)
            else:
                h = rng.integers(1, 4)
            A[i0:i0 + w, j0:min(j0 + h, M.nz // 2)] = 1
        chi = 10.0**(k % 7)
        B, cB = M.form(chi * A, chi * A, True)
        K = M.K1 + B
        lu = sl.splu(K)
        v, f = lu.solve(-(B @ M.f0p)), lu.solve(-(B @ M.f0)) + M.f0
        phi, Phi = v + M.f0p, v + M.zeta
        a = A.ravel()
        neg = (phi < 0).reshape(A.shape)
        pm, pp = np.maximum(-phi, 0), np.maximum(phi, 0)
        F = 2 * np.pi * M.f0p @ (B @ f) * 2       # two horizontal orientations
        # forward solve of the cut design and the exact gain formula
        B2, _ = M.form(chi * A, chi * A * (1 - .5 * neg), True)
        w = sl.spsolve(M.K1 + B2, -(B2 @ M.f0)) + M.f0
        F2 = 2 * np.pi * M.f0p @ (B2 @ w) * 2
        gain = 2 * np.pi * chi * np.sum(a * w * pm * M.az)
        Gam = chi * np.sum(a * pm**2 * M.az)
        scale = abs(F) + abs(F2) + 1e-9
        worst["gain"] = max(worst["gain"], abs(F2 - F - gain) / scale)
        worst["wf"] = min(worst["wf"], float((w - f)[M.low].min()), float(f[M.low].min()))
        rat = float((np.abs(phi) / f)[M.low].max())
        worst["C0"] = max(worst["C0"], rat)
        ctrl_c0 += rat > 1
        ok &= gain >= 2 * np.pi / 7 * Gam * (1 - 1e-9)
        # negative control: cutting where phi > 0 lowers the force
        if (A & ~neg).any():
            B3, _ = M.form(chi * A, chi * A * (1 - .5 * ~neg), True)
            w3 = sl.spsolve(M.K1 + B3, -(B3 @ M.f0)) + M.f0
            ctrl_sign += 2 * np.pi * M.f0p @ (B3 @ w3) * 2 < F
        H = v @ (M.K1 @ v) + phi @ (B @ phi)
        worst["H"] = max(worst["H"], abs(H + v @ M.s))
        ok &= H <= M.zeta @ M.s * (1 + 1e-9)
        P = np.maximum(-Phi, 0)
        top = 26.0
        for tau in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5):
            T = np.minimum(P, tau)
            worst["trunc"] = max(worst["trunc"], T @ (K @ T) / (tau * M.S))
            X = np.log(np.clip(P, tau, top) / tau)
            worst["log"] = max(worst["log"], P @ (K @ X) / (M.S * np.log(top / tau)))
            # estimate (4.1), edges with both ends in A and both values above tau. The edge sum
            # adds the rho and z differences, so it approximates chi * int (|d_rho phi| + |d_z phi|).
            # This is at least chi * int |grad phi|, the left side of (4.1). The test is the stronger one.
            dP = np.abs(P[M.I] - P[M.J])
            rho_e = .5 * (M.R.ravel()[M.I] + M.R.ravel()[M.J])
            inn = a[M.I] & a[M.J] & (np.minimum(P[M.I], P[M.J]) > tau) & (cB > 0)
            dist = np.hypot(M.R.ravel()[M.I] - M.R.ravel()[M.J], M.Z.ravel()[M.I] - M.Z.ravel()[M.J])
            left = np.sum((cB * dP * dist / rho_e)[inn])
            right = np.sqrt(M.S * np.log(top / tau) * Gam / tau)
            if left > 0:
                worst["flux"] = max(worst["flux"], left / right)
        g = np.exp(.75 * M.ell) * Phi
        worst["dec"] = max(worst["dec"], float(g @ (K @ g)))
        for L in (2., 3., 4.):
            U = np.clip(L + 1 - M.ell, 0, 1)
            tail = np.abs(M.s)[M.ell > L].sum()
            PP = np.maximum(Phi, 0)
            # Lemma 10 before subtracting the vacuum part
            c_all = M.c1 + cB
            val = -np.sum(c_all * (PP[M.I] - PP[M.J]) * (U[M.I] - U[M.J]))
            worst["plus"] = max(worst["plus"], val - tail)
    say("  %d random axial masks, contrasts 1 to 1e6" % nd)
    say("  gain formula, relative error %.1e. min of f_cut-f and f: %.1e. max |phi|/f: %.2f (proved 7)"
        % (worst["gain"], worst["wf"], worst["C0"]))
    say("  |H + <v,zeta>| %.1e. truncation ratio %.3f, log ratio %.3f, (4.1) ratio %.3f (all must be <= 1)"
        % (worst["H"], worst["trunc"], worst["log"], worst["flux"]))
    say("  weighted energy, maximum %.2f. Lemma 10 excess %.1e (must be <= 0 up to rounding)"
        % (worst["dec"], worst["plus"]))
    ok &= worst["gain"] < 1e-7 and worst["wf"] > -1e-9 and worst["C0"] <= 7 and worst["H"] < 1e-6
    ok &= worst["trunc"] <= 1 + 1e-9 and worst["log"] <= 1 + 1e-9 and worst["flux"] <= 1
    ok &= worst["dec"] < 20 and worst["plus"] < 1e-6
    say("  negative controls: cut on phi>0 lowers the force in %d cases, constant 1 instead of 7 fails in %d of %d"
        % (ctrl_sign, ctrl_c0, nd))
    ok &= ctrl_sign > 0 and ctrl_c0 > 0
    return bool(ok)


def claim1(others):
    # arithmetic of the telescoping step: partial sums of 1/(n log n) exceed log log (N+1) - log log 2
    ok = all(others)
    s = 0.0
    for n in range(2, 200001):
        s += 1 / (n * np.log(n))
    ok &= s > np.log(np.log(200001)) - np.log(np.log(2))
    return bool(ok)


if __name__ == "__main__":
    NAMES = {
        1: "ingredients 2 to 5 of the main theorem pass and the comparison sum of 1/(n log n) exceeds its lower bound [the theorem itself, R_ax < R at arbitrarily large contrasts, is NOT tested here, it rests on proof.md]",
        2: "layer formulas exact in rational arithmetic, layer limit seen in a 2D test",
        3: "sign of the first-order force of far tilted layers, exact, so R(1) > 0 by Lemma 4",
        4: "source, S < 2.6, |zeta|^2 = 3/2, comparison constant 7, hyperbolic circles",
        5: "exact gain formula and the inequalities of Lemmas 5 to 10 on random axial masks [numerical test, the proof is written]",
    }
    for n, fn in ((2, claim2), (3, claim3), (4, claim4), (5, claim5)):
        RES[n] = fn()
        say("CLAIM %d: %s  %s" % (n, "PASS" if RES[n] else "FAIL", NAMES[n]))
    RES[1] = claim1(list(RES.values()))
    say("CLAIM 1: %s  %s" % ("PASS" if RES[1] else "FAIL", NAMES[1]))
    sys.exit(0 if all(RES.values()) else 1)
