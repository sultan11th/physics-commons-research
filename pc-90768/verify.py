#!/usr/bin/env python3
"""Checker for the counterexample. Run: python3 -I verify.py   (needs numpy, one core, about half a minute)
Constants that enter the proof are enclosed with integer interval arithmetic (class Iv, outward rounding).
Tests on finite systems use floating point and are labelled 'float'."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys, math, random
from fractions import Fraction as Fr
from math import isqrt, comb
import numpy as np

# ---------------------------------------------------------------- intervals
P = 200                      # fixed point: value = integer / 2^P
ONE = 1 << P

def fdiv(a, b): return a // b            # floor, b > 0
def cdiv(a, b): return -((-a) // b)      # ceil,  b > 0

class Iv:
    __slots__ = ("a", "b")
    def __init__(s, a, b):
        assert a <= b
        s.a, s.b = a, b
    @staticmethod
    def of(x, y=None):
        x = Fr(x); y = x if y is None else Fr(y)
        return Iv(fdiv(x.numerator * ONE, x.denominator), cdiv(y.numerator * ONE, y.denominator))
    def __add__(s, o):
        o = iv(o); return Iv(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __neg__(s): return Iv(-s.b, -s.a)
    def __sub__(s, o): return s + (-iv(o))
    def __rsub__(s, o): return iv(o) + (-s)
    def __mul__(s, o):
        o = iv(o); c = (s.a * o.a, s.a * o.b, s.b * o.a, s.b * o.b)
        return Iv(fdiv(min(c), ONE), cdiv(max(c), ONE))
    __rmul__ = __mul__
    def inv(s):
        assert s.a > 0
        return Iv(fdiv(ONE * ONE, s.b), cdiv(ONE * ONE, s.a))
    def __truediv__(s, o): return s * iv(o).inv()
    def __rtruediv__(s, o): return iv(o) * s.inv()
    def sqrt(s):
        lo = isqrt(max(s.a, 0) * ONE); hi = isqrt(max(s.b, 0) * ONE) + 1
        return Iv(lo, hi)
    def lo(s): return Fr(s.a, ONE)
    def hi(s): return Fr(s.b, ONE)
    def __lt__(s, o): return s.b < iv(o).a      # certainly smaller
    def __gt__(s, o): return s.a > iv(o).b      # certainly larger
    def __str__(s): return "[%.12f, %.12f]" % (float(s.lo()), float(s.hi()))

def iv(x): return x if isinstance(x, Iv) else Iv.of(x)

def exp_iv(x):
    """Enclosure of exp on an interval. Each endpoint is reduced by 2^m, summed by Taylor with a
    remainder bound, and squared back with outward rounding."""
    def pt(num):                                   # enclosure of exp(num / 2^P)
        q = Fr(num, ONE); m = 0
        while abs(q) > Fr(1, 2): q /= 2; m += 1
        r = Iv.of(q); s = Iv.of(1); term = Iv.of(1)
        for j in range(1, 60):
            term = term * r * Fr(1, j); s = s + term
        rem = Fr(1, 2 ** 150)                      # |q|<=1/2: tail < 2*(1/2)^60/60! < 2^-150
        s = s + Iv.of(-rem, rem)
        for _ in range(m): s = s * s
        return s
    return Iv(max(pt(x.a).a, 0), pt(x.b).b)

def atan_inv(n):                                   # arctan(1/n), alternating series
    s = Fr(0)
    for j in range(80):
        s += Fr((-1) ** j, (2 * j + 1) * n ** (2 * j + 1))
    e = Fr(1, 161 * n ** 161)
    return Iv.of(s - e, s + e)

PI = 16 * atan_inv(5) - 4 * atan_inv(239)          # Machin

def binom_c(n):
    """c_n in (1-z)^(1/2) = 1 - sum c_n z^n, exact."""
    return Fr(comb(2 * n, n), (2 * n - 1) * 4 ** n)

def cos_table(L):
    """cos(2 pi j / L), j=0..L-1. For L = 3 exact values. For L a power of 2 by half-angle roots and
    the product rule cos(a+b) = cos a cos b - sin a sin b."""
    if L == 3: return [Iv.of(1), Iv.of(Fr(-1, 2)), Iv.of(Fr(-1, 2))]
    assert L >= 4 and L & (L - 1) == 0
    c, s, m = Iv.of(0), Iv.of(1), 4
    while m < L:
        c, s, m = ((1 + c) * Fr(1, 2)).sqrt(), ((1 - c) * Fr(1, 2)).sqrt(), 2 * m
    C, S = [Iv.of(1)], [Iv.of(0)]
    for _ in range(L - 1):
        C.append(C[-1] * c - S[-1] * s); S.append(S[-1] * c + C[-2] * s)
    return C

def eA_grid(L):
    """e_A(L) = -(1/L^2) sum_k sqrt(1 + 2(1-cos k1)(1-cos k2)), interval."""
    u = [1 - x for x in cos_table(L)]; tot = Iv.of(0)
    for x in u:
        for y in u: tot = tot + (1 + 2 * x * y).sqrt()
    return -(tot * Fr(1, L * L))

def delta(L): return 8 * binom_c(L) * Fr(1, 2 ** L) / (1 - Fr(1, 2 ** L))   # Lemma 2

# ---------------------------------------------------------------- bookkeeping
results = {}
def report(n, ok, text):
    results.setdefault(n, []).append(bool(ok))
    print("   [%s] %s" % ("ok" if ok else "NO", text), flush=True)

# ---------------------------------------------------------------- one-body matrices (float)
sz = np.array([[1, 0], [0, -1]], complex); sx = np.array([[0, 1], [1, 0]], complex)
sy = np.array([[0, -1j], [1j, 0]])
T1 = -(sz + 1j * sx) / 2; T2 = -(sz + 1j * sy) / 2
U = 4.0; J = 8.0

def matrices(L1, L2, torus, t, m=1.0):
    n = L1 * L2; hc = np.zeros((2 * n, 2 * n), complex); hd = np.zeros((2 * n, 2 * n)); bonds = []
    ix = lambda a, b: (a % L1) * L2 + (b % L2)
    for a in range(L1):
        for b in range(L2):
            x = ix(a, b); X = slice(2 * x, 2 * x + 2); hc[X, X] += m * sz
            hd[2 * x, 2 * x + 1] -= t; hd[2 * x + 1, 2 * x] -= t
            y = ix(a + 1, b); Y = slice(2 * y, 2 * y + 2)
            hc[X, Y] += T1; hc[Y, X] += T1.conj().T; bonds.append((x, y, 0))
            if torus or b < L2 - 1:
                y = ix(a, b + 1); Y = slice(2 * y, 2 * y + 2)
                hc[X, Y] += T2; hc[Y, X] += T2.conj().T
                hd[2 * x + 1, 2 * y] += t; hd[2 * y, 2 * x + 1] += t; bonds.append((x, y, 1))
    return hc, hd, bonds

def current1(L1, L2):
    """one-body matrix of the bond currents (x, x+e1) with x1 = 0, one matrix per row"""
    n = L1 * L2; out = []
    for b in range(L2):
        j = np.zeros((2 * n, 2 * n), complex); X = slice(2 * b, 2 * b + 2); y = (1 % L1) * L2 + b
        Y = slice(2 * y, 2 * y + 2); j[X, Y] += 1j * T1; j[Y, X] += -1j * T1.conj().T; out.append(j)
    return out

def lse(x, b): return np.logaddexp(0.0, -b * x)

def G_sector(hc, lab, L1, L2, beta, eta, p, a1, a, full=False):
    """Eq. (3.14) in a fixed label sector, by the eigenbasis of h_s = h_c + U 1_B"""
    w, v = np.linalg.eigh(hc + np.diag(np.repeat(U * lab, 2)))
    f = 0.5 * (1 - np.tanh(beta * w / 2))
    j = sum(current1(L1, L2)[:a1 + 1])
    d = np.zeros(2 * L1 * L2, complex)
    for y1 in range(L1):
        for y2 in range(a + 1):
            i = y1 * L2 + y2; d[2 * i:2 * i + 2] = np.exp(-1j * p * y1)
    N = v.conj().T @ (d[:, None] * v); jj = v.conj().T @ j @ v
    dE = w[:, None] - w[None, :]
    g = -1j * np.sum((f[:, None] - f[None, :]) * N * jj.T / (eta + 1j * dE))
    dens = (np.abs(v) ** 2 @ f).reshape(-1, 2).sum(1)
    return (g, dens) if full else g

# ================================================================ constants
print("Constants (interval arithmetic)")
LG = 64
eg = eA_grid(LG)
EA = Iv(Iv.of(eg.lo() - delta(LG)).a, eg.b)         # e_A in [e_A(L) - delta(L), e_A(L)]
absE = -EA; T = PI * absE * Fr(1, 4); V = 2 * T + 1
CC = 2 + 3 * T - 2 * T / PI                         # C = 2 + 2t + t(1 - 2/pi)
print("   e_A =", EA, " t =", T, " C =", CC, " pi t/3 =", PI * T * Fr(1, 3))
t = float(T.lo()); Vf = 2 * t + 1; Cf = float(CC.hi())

# ================================================================ CLAIM 1
print("CLAIM 1: the model is in the stated class, the labels are conserved, sectors are free")
# occupation order per site: tau, c1, c2, d1, d2, f1, f2, f3. All 2^16 occupations of a bond, integers (times 4)
occ = ((np.arange(2 ** 16)[:, None] >> np.arange(16)) & 1).astype(np.int64)
def site(o, s): q = o[:, 8 * s:8 * s + 8]; return q[:, 0], q[:, 1:3].sum(1), q[:, 3:].sum(1)
h2 = 2 * occ - 1                                    # 2(n - 1/2)
ok = True
ta, ca, ra = site(occ, 0); tb, cb, rb = site(occ, 1)
hat = [h2[:, 0], h2[:, 1:3].sum(1), h2[:, 3:8].sum(1), h2[:, 8]]
# U part: 4 tau n_c = hat tau hat c + 4 tau + 2 n_c - 2
ok &= np.array_equal(4 * ta * ca, hat[0] * hat[1] + 4 * ta + 2 * ca - 2)
# V part: 4 (1-tau)(n_d+n_f) = - hat tau hat r + 2 (n_d+n_f) - 10 tau + 5
ok &= np.array_equal(4 * (1 - ta) * ra, -hat[0] * hat[2] + 2 * ra - 10 * ta + 5)
# J part: 4 (tau_a + tau_b - 2 tau_a tau_b) = 2 - 2 hat tau_a hat tau_b, no one-site term
ok &= np.array_equal(4 * (ta + tb - 2 * ta * tb), 2 - 2 * hat[0] * hat[3])
report(1, ok, "exact: couplings equal (n-1/2) w (n-1/2) plus on-site potentials plus a constant, on all 65536 bond states")
wrong = np.array_equal(4 * (1 - ta) * ra, -hat[0] * hat[2] + 2 * ra - 8 * ta + 5)
report(1, not wrong, "negative control: a wrong on-site coefficient is detected")

def jw(nm):                                          # Jordan-Wigner annihilators
    a = np.array([[0, 1], [0, 0]], float); z = np.diag([1., -1.]); out = []
    for i in range(nm):
        M = np.ones((1, 1))
        for k in range(nm): M = np.kron(M, z if k < i else a if k == i else np.eye(2))
        out.append(M)
    return out
A = jw(10); nn = [x.T @ x for x in A]; Id = np.eye(1024)   # two sites, modes tau c1 c2 d1 d2
def many_body(direction):
    H = np.zeros((1024, 1024), complex); m = lambda s, r: 5 * s + r
    def hop(i, k, z):
        nonlocal H
        H = H + z * A[i].T @ A[k] + np.conj(z) * A[k].T @ A[i]
    TT = T1 if direction == 1 else T2
    for s in (0, 1):
        H = H + nn[m(s, 1)] - nn[m(s, 2)]; hop(m(s, 3), m(s, 4), -t)
        tau = nn[m(s, 0)]
        H = H + U * tau @ (nn[m(s, 1)] + nn[m(s, 2)]) + Vf * (Id - tau) @ (nn[m(s, 3)] + nn[m(s, 4)])
    for r in (0, 1):
        for q in (0, 1): hop(m(0, 1 + r), m(1, 1 + q), TT[r, q])
    if direction == 2: hop(m(0, 4), m(1, 3), t)
    H = H + J * (nn[0] + nn[5] - 2 * nn[0] @ nn[5])
    return H
beta0, time0 = 0.7, 0.9; dev = 0.0; comm = 0.0
for direction in (1, 2):
    H = many_body(direction); comm = max(comm, max(np.abs(H @ nn[i] - nn[i] @ H).max() for i in (0, 5)))
    w, v = np.linalg.eigh(H); bw = np.exp(-beta0 * w); Z = bw.sum()
    TT = T1 if direction == 1 else T2
    jm = sum(1j * TT[r, q] * A[1 + r].T @ A[6 + q] for r in (0, 1) for q in (0, 1)); jm = jm + jm.conj().T
    Ntot = sum(nn[i] for i in range(5)); Ut = (v * np.exp(1j * w * time0)) @ v.conj().T
    X = Ut @ Ntot @ Ut.conj().T; val = np.trace((v * bw) @ v.conj().T @ (X @ jm - jm @ X)) / Z
    hc1 = np.kron(np.eye(2), sz); hc1[:2, 2:] = TT; hc1[2:, :2] = TT.conj().T
    hd1 = np.kron(np.eye(2), np.array([[0, -t], [-t, 0]]))
    if direction == 2: hd1[1, 2] = hd1[2, 1] = t
    j1 = np.zeros((4, 4), complex); j1[:2, 2:] = 1j * TT; j1[2:, :2] = -1j * TT.conj().T
    Zs = 0.0; vs = 0.0
    for l0 in (0, 1):
        for l1 in (0, 1):
            B = np.repeat([l0, l1], 2).astype(float); hh = hc1 + np.diag(U * B)
            z = math.exp(-beta0 * J * abs(l0 - l1)) * math.exp(lse(np.linalg.eigvalsh(hh), beta0).sum()
                + lse(np.linalg.eigvalsh(hd1 + np.diag(Vf * (1 - B))), beta0).sum())
            e, q = np.linalg.eigh(hh); gam = (q / (1 + np.exp(beta0 * e))) @ q.conj().T
            u = (q * np.exp(1j * e * time0)) @ q.conj().T; D = u @ np.diag([1., 1, 0, 0]) @ u.conj().T
            Zs += z; vs += z * np.trace(gam @ (D @ j1 - j1 @ D))
    dev = max(dev, abs(Z / Zs - 1), abs(val - vs / Zs))
report(1, comm < 1e-12, "float: [H, tau_x] = 0 on a two-site Fock space (max entry %.1e)" % comm)
report(1, dev < 1e-10, "float: partition function and <[n(t), j]> from the full Fock space equal the sector formula (error %.1e)" % dev)

# ================================================================ CLAIM 2
print("CLAIM 2: for every L >= 3 the torus ground state is unique and the gap is at least 1")
excB = PI * T * Fr(1, 3)
report(2, excB > 1, "interval: Casimir excess of phase B, pi t/3 = %s, exceeds 1" % excB)
d3 = 9 * (eA_grid(3) - EA)
report(2, d3 < excB - 1, "interval: L=3: 9(e_A(3)-e_A) = %s < pi t/3 - 1" % d3)
report(2, iv(16 * delta(4)) < excB - 1, "exact: L=4: 16 delta(4) = %.6f < pi t/3 - 1" % float(16 * delta(4)))
report(2, all((L + 1) ** 2 * delta(L + 1) < L * L * delta(L) for L in range(4, 200)),
       "exact: L^2 delta(L) decreases for 4 <= L < 200 (all L in the proof)")
report(2, 8 - 1 - T - (excB - 1) > 1, "interval: mixed sectors lie at least 1 above, J - 1 - t = %s" % (7 - T))
def torus_sectors(L):
    """lowest energy of every label sector on the L x L torus. Bit i of the sector number is the label of site i (1 = B)"""
    hc, hd, bonds = matrices(L, L, True, t); n = L * L; idx = np.arange(2 * n)
    S = ((np.arange(2 ** n)[:, None] >> np.arange(n)) & 1).astype(float); S2 = np.repeat(S, 2, axis=1)
    E = J * sum(abs(S[:, x] - S[:, y]) for x, y, _ in bonds)
    for h, D in ((hc, U * S2), (hd, Vf * (1 - S2))):
        for i in range(0, 2 ** n, 2048):
            M = np.broadcast_to(h, (len(D[i:i+2048]),) + h.shape).copy(); M[:, idx, idx] += D[i:i+2048]
            E[i:i+2048] += np.minimum(np.linalg.eigvalsh(M), 0).sum(1)
    return E
for L in (3, 4):
    E = torus_sectors(L); exc = E[-1] - E[0]; mix = E[1:-1].min() - E[0]
    report(2, exc >= 1 and mix >= 1, "float: L=%d, all %d sectors: lowest is all-A, all-B is %.4f higher, mixed at least %.4f higher" % (L, len(E), exc, mix))
def torus_diff(L, tt):                               # E(all-B) - E(all-A)
    k = 2 * np.pi * np.arange(L) / L; u = 1 - np.cos(k)
    return -2 * tt * L / math.tan(math.pi / (2 * L)) + np.sqrt(1 + 2 * np.outer(u, u)).sum()
report(2, all(torus_diff(L, t) > 1 for L in range(3, 300)), "float: E(all-B) - E(all-A) > 1 for 3 <= L < 300, value at 299: %.5f" % torus_diff(299, t))
report(2, torus_diff(40, 1.02 * t) < 0, "negative control: with t larger by 2 percent phase B wins at L = 40 (%.2f)" % torus_diff(40, 1.02 * t))

# ================================================================ CLAIM 3
print("CLAIM 3: sigma_12(L) converges to +1/(2 pi)")
def hall(L, m):
    """2 pi sigma_12(L) by the Kubo sum over particle-hole states, from the hopping matrices"""
    tot = 0.0
    for k1 in 2 * np.pi * np.arange(L) / L:
        for k2 in 2 * np.pi * np.arange(L) / L:
            e1, e2 = np.exp(1j * k1), np.exp(1j * k2)
            h = m * sz + T1 * e1 + T1.conj().T / e1 + T2 * e2 + T2.conj().T / e2
            v1 = 1j * T1 * e1 - 1j * T1.conj().T / e1; v2 = 1j * T2 * e2 - 1j * T2.conj().T / e2
            w, q = np.linalg.eigh(h); g, x = q[:, 0], q[:, 1]
            a2, a1_ = g.conj() @ v2 @ x, g.conj() @ v1 @ x
            tot += (1j * (a2 * np.conj(a1_) - a1_ * np.conj(a2))).real / (w[1] - w[0]) ** 2
    return 2 * math.pi * tot / L ** 2
def hall_real_space(L):
    hc, _, _ = matrices(L, L, True, t); X = np.zeros_like(hc); Y = np.zeros_like(hc)
    for a in range(L):
        for b in range(L):
            x = 2 * (a * L + b); y = 2 * (((a + 1) % L) * L + b); X[x:x+2, y:y+2] += 1j * T1; X[y:y+2, x:x+2] -= 1j * T1.conj().T
            y = 2 * (a * L + (b + 1) % L); Y[x:x+2, y:y+2] += 1j * T2; Y[y:y+2, x:x+2] -= 1j * T2.conj().T
    w, v = np.linalg.eigh(hc); o, e = v[:, w < 0], v[:, w > 0]; M1 = o.conj().T @ X @ e; M2 = o.conj().T @ Y @ e
    den = (w[w > 0][None, :] - w[w < 0][:, None]) ** 2
    return 2 * math.pi * (1j * np.sum((M2 * M1.conj() - M1 * M2.conj()) / den)).real / L ** 2
vals = {L: hall(L, 1.0) for L in (4, 8, 16, 32)}
report(3, abs(hall_real_space(8) - vals[8]) < 1e-9, "float: real-space Kubo formula agrees with the momentum formula at L = 8")
report(3, abs(vals[32] - 1) < 1e-7 and abs(vals[32]-1) < abs(vals[16]-1) < abs(vals[8]-1), "float: 2 pi sigma_12(L) = " + ", ".join("%.8f (L=%d)" % (vals[L], L) for L in vals))
# degree of n = E/|E| from the preimages of the south pole: E1 = E2 = 0 forces k in {0,pi}^2, E3 = 1 - cos k1 - cos k2
pre = [(c1, c2) for c1 in (1, -1) for c2 in (1, -1) if 1 - c1 - c2 < 0]
deg = sum(-(c1 * c2) for c1, c2 in pre)              # orientation is minus the Jacobian sign at the south pole
report(3, pre == [(1, 1)] and deg == -1, "exact: one preimage of the south pole, degree -1, hence 2 pi sigma_12 = -deg = +1")
report(3, abs(hall(32, 2.5)) < 1e-3, "negative control: at mass 2.5 the same formula gives %.1e" % hall(32, 2.5))

# ================================================================ CLAIM 4
print("CLAIM 4: on the cylinder P(tau_x = 0) <= 23 exp(-2(J-C) beta) + 7^(-L^2) for beta >= 5, L >= 20 beta")
report(4, CC < 8, "interval: C = %s < J = 8" % CC)
rho = Fr(27, 32) * exp_iv(7 * exp_iv(iv(-5)) + (T - 2 * T / PI) * Fr(1, 20))
report(4, rho < Fr(91, 100), "interval: (27/4) exp(-kappa') <= %s < 0.91 at beta = 5, L = 20 beta" % rho)
report(4, Fr(9, 4) * Fr(91, 100) / Fr(9, 100) < 23, "exact: geometric sum (9/4)(0.91)/(0.09) < 23")
report(4, rho * Fr(4, 27) < Fr(1, 7), "interval: exp(-kappa') < 1/7, the weight of the full cluster")
# fixed animals through the origin, by exhaustive growth
cur = {frozenset([(0, 0)])}; cnt = []
for size in range(1, 10):
    cnt.append(len(cur) * size)                      # animals up to translation, times size
    if size == 9: break
    new = set()
    for s in cur:
        for (x, y) in s:
            for z in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
                if z not in s:
                    q = s | {z}; mx = min(u for u, _ in q); my = min(u for _, u in q)
                    new.add(frozenset((u - mx, w - my) for u, w in q))
    cur = new
report(4, cnt[:5] == [1, 4, 18, 76, 315] and all(c <= Fr(9, 4) * Fr(27, 4) ** (i + 1) for i, c in enumerate(cnt)),
       "exact: connected sets through a site, sizes 1 to 9: %s, all below (9/4)(27/4)^n" % cnt)

def flip_test(L, betas, tt, JJ=J, C=None):
    """exhaustive over all label configurations and all A-clusters: returns max of lhs - rhs of Lemma 6"""
    C = Cf if C is None else C; Vt = 2 * tt + 1
    hc, hd, bonds = matrices(L, L, False, tt); n = L * L
    S = ((np.arange(2 ** n)[:, None] >> np.arange(n)) & 1).astype(float); S2 = np.repeat(S, 2, axis=1); idx = np.arange(2 * n)
    def spec(h, D):
        out = []
        for i in range(0, len(D), 2048):
            M = np.broadcast_to(h, (len(D[i:i+2048]),) + h.shape).copy(); M[:, idx, idx] += D[i:i+2048]; out.append(np.linalg.eigvalsh(M))
        return np.concatenate(out)
    wc, wd = spec(hc, U * S2), spec(hd, Vt * (1 - S2)); W = sum(abs(S[:, x] - S[:, y]) for x, y, _ in bonds); nB = S.sum(1)
    nb = [[] for _ in range(n)]
    for x, y, _ in bonds: nb[x].append(y); nb[y].append(x)
    tr = []
    for s in range(2 ** n):
        rem = ~s & (2 ** n - 1)
        while rem:
            r = (rem & -rem).bit_length() - 1; D = 1 << r; st = [r]; w = 0
            while st:
                x = st.pop()
                for y in nb[x]:
                    if s >> y & 1: w += 1
                    elif not D >> y & 1: D |= 1 << y; st.append(y)
            rem &= ~D
            F = sum(((D >> (a * L)) & (2 ** L - 1)) == 2 ** L - 1 for a in range(L))
            tr.append((s, s | D, w, F, bin(D).count("1")))
    tr = np.array(tr); res = []
    for b in betas:
        lz = lse(wc, b).sum(1) + lse(wd, b).sum(1) + 3 * (nB * math.log(2) + (n - nB) * math.log1p(math.exp(-b * Vt))) - b * JJ * W
        rhs = -b * (JJ - C) * tr[:, 2] + b * tt * (1 - 2 / math.pi) * tr[:, 3] - tr[:, 4] * (3 * math.log(2) - 7 * math.log1p(math.exp(-b)))
        pr = np.exp(lz - lz.max()); pr /= pr.sum(); res.append(((lz[tr[:, 0]] - lz[tr[:, 1]] - rhs).max(), pr[-1]))
    return len(tr), res
for L in (3, 4):
    cntD, res = flip_test(L, (0.5, 2, 5, 20), t)
    report(4, all(r[0] <= 0 for r in res), "float: cluster flip bound, L=%d, all %d pairs, beta 0.5, 2, 5, 20: largest excess %.3f, smallest P(all B) = %.6f" % (L, cntD, max(r[0] for r in res), min(r[1] for r in res)))
bad = flip_test(3, (20,), t, JJ=J, C=-12.0)[1][0][0]
report(4, bad > 0, "negative control: the flip bound with C replaced by -12 is violated (excess %.2f)" % bad)
def allA_minus_allB(L, b, tt):
    hc, hd, _ = matrices(1, L, False, tt); tot = 0.0
    for k in 2 * np.pi * np.arange(L) / L:
        h = np.zeros((2 * L, 2 * L), complex)
        for y in range(L):
            h[2*y:2*y+2, 2*y:2*y+2] = sz + T1 * np.exp(1j*k) + T1.conj().T * np.exp(-1j*k)
            if y < L - 1: h[2*y:2*y+2, 2*y+2:2*y+4] = T2; h[2*y+2:2*y+4, 2*y:2*y+2] = T2.conj().T
        w = np.linalg.eigvalsh(h); tot += lse(w, b).sum() - lse(w + U, b).sum()
    w = np.linalg.eigvalsh(hd); tot += L * (lse(w + 2 * tt + 1, b).sum() - lse(w, b).sum())
    return tot + 3 * L * L * (math.log1p(math.exp(-b * (2 * tt + 1))) - math.log(2))
gd, ctl = allA_minus_allB(40, 20, t), allA_minus_allB(40, 20, 0.9 * t)
bound = 20 * t * (1 - 2 / math.pi) * 40 - 1600 * (3 * math.log(2) - 7 * math.log1p(math.exp(-20)))
report(4, gd <= bound < 0, "float: L=40, beta=20: ln Z(all A) - ln Z(all B) = %.1f <= bound %.1f < 0" % (gd, bound))
report(4, ctl > 0, "negative control: with t smaller by 10 percent phase A wins on the cylinder (%.1f)" % ctl)

# ================================================================ CLAIM 5
print("CLAIM 5: |G| <= 10 (a_1+1) exp(-beta/5) / eta for beta >= 5, L >= 20 beta, all a > a_1 and all p")
report(5, exp_iv(iv(7)) > 512, "interval: e^7 > 8^3, so 1/(1+e^(beta x)) <= (1-x/8)^(2n) on [-3,7] when 2n <= 3 beta")
xs = np.linspace(-3, 7, 4001); okf = True
for b in (5, 5.5, 7.3, 12, 40):
    okf &= bool(np.all(1 / (1 + np.exp(b * xs)) <= (1 - xs / 8) ** (2 * math.floor(1.5 * b)) * (1 + 1e-12)))
report(5, okf, "float: this inequality on a grid for five values of beta")
report(5, exp_iv(iv(Fr(-2, 5))) > Fr(343, 512), "interval: (7/8)^3 < exp(-2/5)")
# remainder: 2(2n^2+2n+1)(23 e^{-2(J-C)b} + 7^{-L^2}) <= (3 - 2 (8/7)^2) e^{-0.4 b}, at b = 5 and decreasing (proof)
b5 = 5; gapc = 2 * (8 - CC); poly = 2 * (Fr(9, 2) * b5 ** 2 + 3 * b5 + 1)
lhs = poly * (23 * exp_iv(-gapc * b5) + Fr(1, 7 ** 60)) * exp_iv(iv(2))
report(5, lhs < 3 - 2 * Fr(64, 49), "interval: remainder at beta = 5 is %.2e, allowed %.4f" % (float(lhs.hi()), float(3 - 2 * Fr(64, 49))))
report(5, gapc > Fr(59, 10), "interval: 2(J - C) = %s > 5.9" % gapc)
report(5, iv(24).sqrt() * 2 < 10, "interval: 2 sqrt(24) < 10")
rng = np.random.default_rng(5738); worst = 0.0; wd_ = 0.0
for trial in range(60):
    L = int(rng.integers(5, 9)); a1 = 1; a = 2 if L < 7 else int(rng.integers(2, 4))
    b = float(rng.uniform(1, 20)); eta = float(10 ** rng.uniform(-3, 0)); p = 2 * math.pi * int(rng.integers(0, L)) / L
    lab = (rng.random(L * L) < rng.choice([0.0, 0.3, 0.7, 0.95, 1.0])).astype(float)
    hc, _, _ = matrices(L, L, False, t); g, dens = G_sector(hc, lab, L, L, b, eta, p, a1, a, True)
    X = [x1 * L + x2 for x1 in (0, 1) for x2 in range(a1 + 1)]
    worst = max(worst, abs(g) / (2 / eta * math.sqrt(4 * (a1 + 1) * dens[X].sum())))
    q = math.floor(1.5 * b)
    for x in range(L * L):
        near = [y for y in range(L * L) if min((x // L - y // L) % L, (y // L - x // L) % L) + abs(x % L - y % L) <= q]
        if lab[near].all(): wd_ = max(wd_, dens[x] / (2 * (7 / 8) ** (2 * q)))
report(5, worst <= 1, "float: sector bound |G_s| <= (2/eta) sqrt(4(a_1+1) N_c(X)), 60 random sectors, largest ratio %.3f" % worst)
report(5, 0 < wd_ <= 1, "float: density bound 2(7/8)^(2n) in B regions, largest ratio %.3f" % wd_)

# ================================================================ CLAIM 6
print("CLAIM 6: the displayed inequality of the Task fails for every epsilon < 1/(2 pi)")
okc = True
for a1, eta, eps, b in ((1, Fr(1, 10), Fr(1, 10), 60), (10, Fr(1, 1000), Fr(1, 10), 100), (100, Fr(1, 10 ** 6), Fr(15, 100), 160), (1000, Fr(1, 10 ** 9), Fr(159, 1000), 260)):
    B = 10 * (a1 + 1) / eta * exp_iv(iv(Fr(-b, 5))); okc &= (1 / (2 * PI) - B) > eps
    print("      a_1=%d eta=%.0e beta=%d: |G| <= %.2e, |G - sigma| >= %.6f > %.3f" % (a1, float(eta), b, float(B.hi()), float((1 / (2 * PI) - B).lo()), float(eps)))
report(6, okc, "interval: explicit parameters with |G - sigma_12| > epsilon for all beta from the listed value on")
report(6, not ((1 / (2 * PI) - 10 * 2 / Fr(1, 10) * exp_iv(iv(-1))) > 0), "negative control: at beta = 5, a_1 = 1, eta = 0.1 the bound alone gives nothing")
L = 3; hc, hd, bonds = matrices(L, L, False, t); eta, p, b = 0.01, 2 * math.pi / 3, 5.0; lw = []; gs = []
for s in range(512):
    lab = np.array([(s >> i) & 1 for i in range(9)], float); gs.append(G_sector(hc, lab, L, L, b, eta, p, 0, 1))
    lw.append(lse(np.linalg.eigvalsh(hc + np.diag(np.repeat(U * lab, 2))), b).sum() + lse(np.linalg.eigvalsh(hd + np.diag(np.repeat(Vf * (1 - lab), 2))), b).sum()
              + 3 * (lab.sum() * math.log(2) + (9 - lab.sum()) * math.log1p(math.exp(-b * Vf))) - b * J * sum(lab[x] != lab[y] for x, y, _ in bonds))
lw = np.array(lw); pr = np.exp(lw - lw.max()); pr /= pr.sum(); gth = abs(np.dot(pr, gs))
report(6, gth < 1e-3 * abs(gs[0]), "float: L=3, beta=5, sum over all 512 sectors: |G| = %.2e, in the all-A sector alone %.2e" % (gth, abs(gs[0])))
L = 24; hc, _, _ = matrices(L, L, False, t); pp = 2 * math.pi / L
gA = 2 * math.pi * G_sector(hc, np.zeros(L * L), L, L, 40.0, 1e-4, pp, 6, 10); gB = 2 * math.pi * G_sector(hc, np.ones(L * L), L, L, 40.0, 1e-4, pp, 6, 10)
report(6, abs(gA - 1) < 0.2 and abs(gB) < 1e-6, "float: L=24, beta=40: 2 pi G = %.4f%+.4fi in phase A, %.1e in phase B" % (gA.real, gA.imag, abs(gB)))

print()
names = {1: "model in the class, labels conserved", 2: "torus gap >= 1 for all L >= 3", 3: "sigma_12 -> 1/(2 pi)",
         4: "phase B fills the cylinder at low temperature", 5: "explicit bound on G", 6: "the Task is false"}
allok = True
for k in range(1, 7):
    good = all(results[k]); allok &= good
    print("CLAIM %d: %s (%s)" % (k, "PASS" if good else "FAIL", names[k]))
sys.exit(0 if allok else 1)
