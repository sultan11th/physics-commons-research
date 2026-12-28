#!/usr/bin/env python3
"""Checks for the results on displacement concentration (see proof.md).

Exact parts use Fractions and numbers a+b*sqrt(D) with exact comparison.
Floating-point parts are named as such in the output.
Run: python3 -I verify.py
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import random
import sys
import time
from fractions import Fraction as Fr
from math import isqrt

import numpy as np
import sympy as sp
from scipy.optimize import minimize

T0 = time.time()


# ---------------------------------------------------------------- exact numbers
class Q2:
    """a + b*sqrt(D), with rational a, b and rational D >= 0."""
    __slots__ = ("a", "b", "D")

    def __init__(self, a, b=0, D=0):
        self.a, self.b, self.D = Fr(a), Fr(b), Fr(D)

    def _c(self, o):
        return o if isinstance(o, Q2) else Q2(o, 0, self.D)

    def _d(self, o):
        if self.b and o.b and self.D != o.D:
            raise ValueError("different fields")
        return self.D if self.b else o.D

    def __add__(self, o):
        o = self._c(o)
        return Q2(self.a + o.a, self.b + o.b, self._d(o))
    __radd__ = __add__

    def __neg__(self):
        return Q2(-self.a, -self.b, self.D)

    def __sub__(self, o):
        return self + (-self._c(o))

    def __rsub__(self, o):
        return self._c(o) - self

    def __mul__(self, o):
        o = self._c(o)
        D = self._d(o)
        return Q2(self.a * o.a + self.b * o.b * D, self.a * o.b + self.b * o.a, D)
    __rmul__ = __mul__

    def inv(self):
        n = self.a ** 2 - self.b ** 2 * self.D
        return Q2(self.a / n, -self.b / n, self.D)

    def __truediv__(self, o):
        return self * self._c(o).inv()

    def sign(self):
        a, b = self.a, self.b
        d = a * a - b * b * self.D
        if b == 0 or self.D == 0:
            return (a > 0) - (a < 0)
        if a >= 0 and b > 0:
            return 1
        if a <= 0 and b < 0:
            return -1
        sd = (d > 0) - (d < 0)
        return sd if a > 0 else -sd


def sgn(x):
    return x.sign() if isinstance(x, Q2) else (x > 0) - (x < 0)


def mul(A, B):
    return [[sum((A[i][k] * B[k][j] for k in range(len(B))), Fr(0)) for j in range(len(B[0]))] for i in range(len(A))]


def tr(A):
    return sum((A[i][i] for i in range(len(A))), Fr(0))


def T(A):
    return [list(r) for r in zip(*A)]


def lin(x, A, y, B):
    return [[x * a + y * b for a, b in zip(r, s)] for r, s in zip(A, B)]


def eye(n):
    return [[Fr(int(i == j)) for j in range(n)] for i in range(n)]


def det2(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def adj(A):
    return [[A[1][1], -A[0][1]], [-A[1][0], A[0][0]]]


def inv(A):
    n = len(A)
    M = [list(r) + e for r, e in zip(A, eye(n))]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        d = M[c][c]
        M[c] = [x / d for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [r[n:] for r in M]


def iszero(A):
    return all(sgn(x) == 0 for r in A for x in r)


def rq(rng, lo=-3, hi=3, den=7):
    d = rng.randint(1, den)
    return Fr(rng.randint(lo * d, hi * d), d)


def rsym(rng, scale=3):
    a, b, c = (rq(rng, -scale, scale) for _ in range(3))
    return [[a, b], [b, c]]


def random_K(rng, m, nu, special=None):
    """Exact K in the set K_m, in mode order, with its atoms of mode 1.

    O is the Cayley transform of a skew matrix that commutes with Omega.
    Returns K, z-list, O (rows: modes, 2x2 blocks |U| R(phi))."""
    n = 2 * m
    S = [[Fr(0)] * n for _ in range(n)]
    for i in range(m):
        for j in range(i, m):
            x = rq(rng) if i != j else Fr(0)      # antisymmetric real part
            y = rq(rng)                             # symmetric imaginary part
            for (p, q, s) in ((i, j, 1), (j, i, -1)):
                S[2 * p][2 * q] = S[2 * p + 1][2 * q + 1] = s * x
            for (p, q) in ((i, j), (j, i)):
                S[2 * p][2 * q + 1] = y
                S[2 * p + 1][2 * q] = -y
    assert iszero(lin(1, S, 1, T(S)))
    O = mul(lin(1, eye(n), -1, S), inv(lin(1, eye(n), 1, S)))
    z = [special[i] if special else Fr(rng.randint(0, 12), 12) for i in range(m)]
    D = [[Fr(0)] * n for _ in range(n)]
    for l in range(m):
        D[2 * l][2 * l] = 1 / (nu + z[l])
        D[2 * l + 1][2 * l + 1] = z[l] / (1 + nu * z[l])
    return mul(mul(O, D), T(O)), z, O


def in_K1(k, nu):
    """Exact membership test of a 2x2 matrix in K_1 (Lemma 2 for one mode)."""
    c = 1 / (nu * nu - 1)
    w = lin(-1, k, c * nu, eye(2))
    return (sgn(k[0][1] - k[1][0]) == 0 and sgn(w[0][0]) > 0 and sgn(det2(w) - c * c) == 0
            and sgn(tr(k)) > 0 and sgn(det2(k)) >= 0)


def oneJ(L, H, k):
    kH = mul(k, H)
    return tr(mul(L, k)) + Fr(1, 2) * tr(mul(kH, kH))


def add(A, B):
    return lin(1, A, 1, B)


# ---------------------------------------------------------------- claim 1
def certificate_two_modes(K, nu, L1, L2, H1, H2, weights_ok=True):
    """Follow Section 2 exactly. Returns max-average bound minus J(K), or None if a step fails."""
    c = 1 / (nu * nu - 1)
    k = [r[:2] for r in K[:2]]
    Y = [r[2:] for r in K[:2]]
    r_ = [r[2:] for r in K[2:]]
    g = -det2(Y)
    w1 = lin(-1, k, c * nu, eye(2))
    X0 = mul(mul(Y, H2), T(Y))
    X = tr(mul(X0, H1))
    J = oneJ(L1, H1, k) + oneJ(L2, H2, r_) + X
    if g == 0:
        return Fr(0) if iszero(Y) and in_K1(k, nu) and in_K1(r_, nu) else None
    if g < 0:
        return None
    w2 = lin(-1, r_, c * nu, eye(2))
    if det2(w1) != c * c + g or det2(w2) != c * c + g:
        return None
    if not iszero(lin(1, w2, -1 / g, mul(mul(T(Y), adj(w1)), Y))):
        return None
    Sig = lin(1, k, -1, mul(mul(Y, inv(r_)), T(Y)))
    t = c * nu * tr(k) - c
    f = t - tr(mul(adj(Sig), k)) + det2(Sig)
    if t < 0 or f > 0 or f != g * g / det2(r_) - g:
        return None
    U = lin(c * nu, eye(2), 0, eye(2)) if t == 0 else add(lin(t * c * nu, eye(2), -t, adj(Sig)), lin(-f * c * nu, eye(2), 0, eye(2)))
    if not (U[0][0] > 0 and det2(U) > 0):
        return None

    def plane_part(A):          # part of adj(A) in the plane Tr(U n)=0, and alpha^2
        aA, E2 = adj(A), adj(U)
        s = tr(mul(adj(aA), E2)) / (2 * det2(U))     # adj A = s*adj U + A'
        return lin(1, aA, -s, E2), s * s * det2(U)

    Xt = adj(X0)
    total = Fr(0)
    norms = []
    for which, A in ((1, H1), (2, Xt)):
        n0, al2 = plane_part(A)
        if tr(mul(U, n0)) != 0:
            return None
        norms.append(al2 - det2(n0))
        if iszero(n0):                       # any direction of the plane is optimal
            n0 = [[U[1][1], Fr(0)], [Fr(0), -U[0][0]]]
        d = -det2(n0)
        if d <= 0:
            return None
        # det(w1 - s n0) = c^2  <=>  d s^2 + beta s - g = 0
        beta = tr(mul(adj(w1), n0))
        disc = beta * beta + 4 * d * g
        root = [Q2(-beta / (2 * d), e / (2 * d), disc) for e in (1, -1)]
        if not (root[0].sign() > 0 and root[1].sign() < 0):
            return None
        a_, b_ = root[0], -root[1]
        pp, pm = b_ / (a_ + b_), a_ / (a_ + b_)
        if which == 2 and weights_ok:
            pp, pm = pm, pp
        avg = Q2(0, 0, disc)
        for s, p in ((root[0], pp), (root[1], pm)):
            kk = lin(1, k, s, n0)
            rr = lin(1, r_, s.inv(), mul(mul(T(Y), inv(n0)), Y))
            if not (in_K1(kk, nu) and in_K1(rr, nu)):
                return None
            avg = avg + p * (oneJ(L1, H1, kk) if which == 1 else oneJ(L2, H2, rr))
        base = oneJ(L1, H1, k) if which == 1 else oneJ(L2, H2, r_)
        gain = g * norms[0] if which == 1 else norms[1] / g
        if weights_ok and (avg - base - gain).sign() != 0:
            return None
        if weights_ok:
            if avg.b != 0:
                return None
            total += avg.a
        if not weights_ok and which == 2:
            return (avg - base - gain).sign() == 0
    res = total - J
    if res < 0 or norms[0] * norms[1] * 4 < X * X or res != g * norms[0] + norms[1] / g - X:
        return None
    return res


def claim1():
    rng = random.Random(11)
    ok = ng0 = 0
    zmin = None
    N = 1500
    for i in range(N):
        nu = 1 + Fr(rng.randint(1, 60), rng.choice([3, 12, 40]))
        sp_ = None
        if i % 5 == 0:
            sp_ = [Fr(0), rng.choice([Fr(0), Fr(1), Fr(1, 1000)])]
        if i % 50 == 1:
            sp_ = [Fr(1), Fr(1)]                       # heterodyne on both, Y=0
        K, _, _ = random_K(rng, 2, nu, sp_)
        H1 = rsym(rng)
        if i % 7 == 0:
            H1 = [[Fr(1), Fr(1)], [Fr(1), Fr(1)]]      # rank one
        if i % 11 == 0:
            H1 = eye(2)
        same = i % 2 == 0
        H2 = H1 if same else rsym(rng)
        v = [rq(rng), rq(rng)]
        L1 = [[2 * v[a] * v[b] for b in range(2)] for a in range(2)] if same else rsym(rng)
        L2 = [[Fr(0)] * 2 for _ in range(2)] if same else rsym(rng)
        res = certificate_two_modes(K, nu, L1, L2, H1, H2)
        if res is None:
            continue
        ok += 1
        ng0 += det2([r[2:] for r in K[:2]]) == 0
        zmin = res if zmin is None else min(zmin, res)
    # control: the average gain (8) must fail when the weights are not exchanged
    bad = 0
    for _ in range(30):
        nu = 1 + Fr(rng.randint(1, 60), 12)
        K, _, _ = random_K(rng, 2, nu)
        L, H = rsym(rng), rsym(rng)
        bad += certificate_two_modes(K, nu, L, L, H, H, weights_ok=False) is True
    # control: an impure K is rejected
    nu = Fr(3)
    K, _, _ = random_K(rng, 2, nu)
    imp = certificate_two_modes([[x * Fr(9, 10) for x in r] for r in K], nu, eye(2), eye(2), eye(2), eye(2)) is None
    sw, sr, sm, _ = search(12, 50, (2,), lambda rs: 1.01 + rs.exponential(1.5))
    rs = np.random.default_rng(13)
    ex1 = cross_term_example(rs, 2., [.2, .2], [.2, .2], np.diag([1., -1.]), np.diag([1., -1.]))
    ex2 = cross_term_example(rs, 2., [.3, .1], [-.1, .25], np.diag([1., -1.]), np.diag([.5, .3]))
    cross = all(e[1] > e[0] + 5e-4 and e[2] <= e[0] + 1e-9 for e in (ex1, ex2))
    good = ok == N and zmin >= 0 and bad == 0 and imp and cross and sw <= 1e-8 and sr >= sm // 2
    return good, (f"exact certificates of Theorem 1' built for {ok}/{N} rational two-mode measurements "
                  f"({ng0} decoupled), all candidates physical, all differences >= 0. "
                  f"Floating-point search on {sm} models: largest difference to the formula {sw:.1e}. "
                  f"Controls: unexchanged weights fail ({30-bad}/30), impure K rejected ({imp}), and with a cross term in the mean part joint beats separate ({cross}): "
                  f"{ex1[1]:.6f} against {ex1[0]:.6f} for identical copies, {ex2[1]:.6f} against {ex2[0]:.6f} for unequal H. "
                  "The statement for all measurements rests on the proof")


# ---------------------------------------------------------------- claim 2
def atoms(O, z, nu, j):
    out = []
    for l in range(len(z)):
        B = [[O[2 * j + a][2 * l + b] for b in range(2)] for a in range(2)]
        t = det2(B)
        a_, b_ = 1 / (nu + z[l]), z[l] / (1 + nu * z[l])
        k = None
        if t != 0:
            k = lin(1 / t, mul(mul(B, [[a_, Fr(0)], [Fr(0), b_]]), T(B)), 0, eye(2))
        out.append((t, k, a_, b_))
    return out


def exact_J(K, m, w2, H):
    """w2 = omega^2 w w^T, a 2x2 matrix."""
    n = 2 * m
    HH = [[H[i % 2][j % 2] if i // 2 == j // 2 else Fr(0) for j in range(n)] for i in range(n)]
    KH = mul(K, HH)
    return tr(mul(w2, [r[:2] for r in K[:2]])) + Fr(1, 2) * tr(mul(KH, KH))


def claim2():
    s, nu, a, T_ = sp.symbols("s nu a T", positive=True)
    c = 1 / (nu ** 2 - 1)
    sym = []
    # relation (12) on diag(a,b): a^2 = a/nu - 2T(c nu - a), with a = 1/(nu+z)
    z = sp.symbols("z", nonnegative=True)
    A, B = 1 / (nu + z), z / (1 + nu * z)
    TT = (A + B) / 2 - 1 / (2 * nu)
    sym.append(sp.simplify(A ** 2 - A / nu + 2 * TT * (c * nu - A)) == 0)
    # (18) <=> sigma - s - s^2/(1+s) >= 0
    sig = nu ** 2 / (nu ** 2 - 1)
    lhs = (1 / nu ** 2 - A ** 2 - 2 * TT * A)
    S = nu * A
    target = (1 / nu - A) / (c * nu - A) * ((sig - S) * (1 + S) - S ** 2) / nu ** 2
    sym.append(sp.simplify(lhs - target) == 0)
    sym.append(sp.simplify(sp.diff(s + s ** 2 / (1 + s), s) - (1 + (s ** 2 + 2 * s) / (1 + s) ** 2)) == 0)
    sym.append(sp.simplify((sig - sp.Rational(3, 2)) - (3 - nu ** 2) / (2 * (nu ** 2 - 1))) == 0)
    # G(kappa_1) = 2/(nu+1)^2 and sign of G'(kappa_1)
    kap = sp.symbols("kappa")
    G = 4 * kap ** 2 - 4 * c * nu * kap + 2 * c
    sym.append(sp.simplify(G.subs(kap, 1 / (nu + 1)) - 2 / (nu + 1) ** 2) == 0)
    sym.append(sp.simplify(G.subs(kap, 1 / (2 * nu)) - 1 / nu ** 2) == 0)
    sym.append(sp.simplify(sp.diff(G, kap).subs(kap, 1 / (nu + 1)) - 4 * (nu - 2) / (nu ** 2 - 1)) == 0)
    # end-to-end exact inequality J(K) <= (m-1)C + E'J_1, with nu^2 <= 3
    rng = random.Random(22)
    N, ok, mn = 700, 0, None
    for i in range(N):
        m = rng.choice([2, 3, 4])
        nu_ = 1 + Fr(rng.randint(1, 73), 100)             # 1.73^2 < 3
        assert nu_ ** 2 <= 3
        spz = [rng.choice([Fr(0), Fr(1, 50), Fr(1)]) for _ in range(m)] if i % 4 == 0 else None
        K, zz, O = random_K(rng, m, nu_, spz)
        hp, hm = rq(rng), rq(rng)
        if hp ** 2 < hm ** 2:
            hp, hm = hm, hp
        if hp == 0:
            hp = Fr(1)
        H = [[hp, Fr(0)], [Fr(0), hm]]
        v = [rq(rng), rq(rng)]
        w2 = [[2 * v[x] * v[y] for y in range(2)] for x in range(2)]
        C = hp ** 2 / (2 * nu_ ** 2)
        kb = [r[:2] for r in K[:2]]
        cc = 1 / (nu_ ** 2 - 1)
        ka, y = tr(kb) / 2, kb[0][1]
        x2 = (cc * nu_ - ka) ** 2 - cc ** 2 - y * y
        xb = (kb[0][0] - kb[1][1]) / 2
        if x2 < xb * xb or 2 * ka < 1 / nu_:
            continue
        # E' over the two points x = +-sqrt(x2) with mean xb, exact
        ep2 = ka ** 2 + 2 * ka * xb + x2
        em2 = ka ** 2 - 2 * ka * xb + x2
        EJ = tr(mul(w2, kb)) + (hp ** 2 * ep2 + hm ** 2 * em2) / 2 + hp * hm * y * y
        d = (m - 1) * C + EJ - exact_J(K, m, w2, H)
        at = atoms(O, zz, nu_, 0)
        fine = sum(q[0] for q in at) == 1 and all(q[0] >= 0 for q in at)
        fine &= iszero(lin(1, kb, -1, [[sum((q[0] * q[1][x][y_] for q in at if q[1]), Fr(0)) for y_ in range(2)] for x in range(2)]))
        # (15), (17), (18) on the atoms
        Gf = lambda x: 4 * x * x - 4 * cc * nu_ * x + 2 * cc
        kl = [(q[2] + q[3]) / 2 for q in at]
        fine &= Gf(ka) >= sum(q[0] * Gf(x) - (1 - q[0]) * (1 / nu_ ** 2 - Gf(x)) for q, x in zip(at, kl))
        pl = [q[1][0][0] if q[1] else Fr(0) for q in at]
        cov = sum(q[0] * x * p for q, x, p in zip(at, kl, pl)) - ka * kb[0][0]
        fine &= 2 * cov <= sum((1 - q[0]) * (1 / nu_ ** 2 - q[2] ** 2) for q in at)
        fine &= all(2 * (x - 1 / (2 * nu_)) * q[2] <= 1 / nu_ ** 2 - q[2] ** 2 for q, x in zip(at, kl))
        if fine and d >= 0:
            ok += 1
            mn = d if mn is None else min(mn, d)
    # control: (18) is false for nu = 2, z = 1/100
    n2, z2 = Fr(2), Fr(1, 100)
    a2, b2 = 1 / (n2 + z2), z2 / (1 + n2 * z2)
    ctrl = 2 * ((a2 + b2) / 2 - 1 / (2 * n2)) * a2 > 1 / n2 ** 2 - a2 ** 2
    sw, sr, sm, _ = search(23, 50, (3, 4), lambda rs: rs.uniform(1.01, 1.732))
    good = all(sym) and ok == N and ctrl and sw <= 1e-8 and sr >= sm // 2
    return good, (f"{sum(sym)}/{len(sym)} symbolic identities, J(K) <= (m-1)C + E'J_1 exact on {ok}/{N} rational "
                  f"measurements (m=2,3,4, nu<=1.73). Floating-point search on {sm} models with m=3,4: largest difference to the "
                  f"formula {sw:.1e}. Control: inequality (18) is false at nu=2 ({ctrl}). "
                  "The statement for all measurements rests on the proof")


# ---------------------------------------------------------------- floating-point tools
def rand_unitary(rs, m):
    q, r = np.linalg.qr(rs.normal(size=(m, m)) + 1j * rs.normal(size=(m, m)))
    return q * (np.diag(r) / abs(np.diag(r)))


def K_from(U, z, nu):
    O = np.block([[U.real, -U.imag], [U.imag, U.real]])
    return (O * np.concatenate([1 / (nu + z), z / (1 + nu * z)])) @ O.T


def J1_grid(nu, om2, th, h1, h2):
    """max of J_1 by grid and local refinement, written from scalar formulas (a lower bound of F_1)."""
    def val(z, ph):
        a, b = 1 / (nu + z), z / (1 + nu * z)
        C2, S2 = np.cos(ph) ** 2, np.sin(ph) ** 2
        p, q, y = a * C2 + b * S2, a * S2 + b * C2, (a - b) * np.sin(ph) * np.cos(ph)
        ct, st = np.cos(th), np.sin(th)
        return om2 * (ct * ct * p + st * st * q + 2 * ct * st * y) + .5 * h1 * h1 * p * p + .5 * h2 * h2 * q * q + h1 * h2 * y * y
    Z, PH = np.meshgrid(np.linspace(0, 1, 81), np.linspace(0, np.pi, 181))
    V = val(Z, PH)
    best = V.max()
    P = np.pad(V, 1, constant_values=-np.inf)
    P[0, 1:-1], P[-1, 1:-1] = V[-2], V[1]
    pk = np.ones_like(V, bool)
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            pk &= V >= P[1 + dx:P.shape[0] - 1 + dx, 1 + dy:P.shape[1] - 1 + dy]
    idx = np.argwhere(pk)
    idx = idx[np.argsort(-V[pk])][:8]
    for i, j in idx:
        r = minimize(lambda x: -val(x[0], x[1]), [Z[i, j], PH[i, j]], method="L-BFGS-B",
                     bounds=[(0, 1), (None, None)], options=dict(ftol=1e-16, gtol=1e-11))
        best = max(best, -r.fun)
    return best


def Cval(nu, h1, h2):
    P, q = max(h1 * h1, h2 * h2), min(h1 * h1, h2 * h2)
    f = lambda z: .5 * (P / (nu + z) ** 2 + q * z * z / (1 + nu * z) ** 2)
    z = np.linspace(0, 1, 4001)
    i = int(np.argmax(f(z)))
    lo, hi = z[max(i - 1, 0)], z[min(i + 1, 4000)]
    for _ in range(80):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if f(a) < f(b):
            lo = a
        else:
            hi = b
    return max(f(z).max(), f(lo), f(0.), f(1.))


def bright_data(rs, m):
    """Random measurement written in the output basis where A_w is diagonal."""
    nu = 1 + rs.exponential(1.5) + 1e-3
    U, z = rand_unitary(rs, m), rs.uniform(0, 1, m) ** rs.choice([1, 4])
    z[rs.uniform(size=m) < .25] = 0
    th = rs.uniform(0, np.pi)
    c_, s_ = np.cos(th), np.sin(th)
    K = K_from(U, z, nu)
    A, Z, B = K[:m, :m], K[:m, m:], K[m:, m:]
    lam, R = np.linalg.eigh(c_ * c_ * A + s_ * s_ * B + c_ * s_ * (Z + Z.T))
    U = R.T[::-1] @ U
    return nu, U, z, th, K_from(U, z, nu)


def atom_arrays(U, z, nu):
    a, b = 1 / (nu + z), z / (1 + nu * z)
    ph = np.angle(U)
    C2, S2 = np.cos(ph) ** 2, np.sin(ph) ** 2
    return abs(U) ** 2, a * C2 + b * S2, a * S2 + b * C2, (a - b) * np.sin(ph) * np.cos(ph)


def cross_term_example(rs, nu, d1, d2, H1, H2):
    """Separate, joint, and joint-without-cross-term maxima for two modes with mean derivatives d1, d2.

    The full mean term 2 d^T K d has the cross term 4 d1^T K_12 d2, which Theorem 1' does not allow."""
    HH = np.zeros((4, 4))                                       # order q1 q2 p1 p2
    HH[np.ix_([0, 2], [0, 2])], HH[np.ix_([1, 3], [1, 3])] = H1, H2
    a, b = np.array([d1[0], 0, d1[1], 0]), np.array([0, d2[0], 0, d2[1]])

    def value(z, U, L):
        K = K_from(U, z, nu)
        return np.trace(L @ K) + .5 * np.trace(K @ HH @ K @ HH)

    def joint(L):
        def f(x):
            w, V = np.linalg.eigh(np.array([[x[2], x[4] + 1j * x[5]], [x[4] - 1j * x[5], x[3]]]))
            return -value(np.sin(x[:2]) ** 2, (V * np.exp(1j * w)) @ V.conj().T, L)
        return max(-minimize(f, rs.uniform(-2, 2, 6), method="BFGS", options=dict(gtol=1e-9)).fun for _ in range(20))

    def single(d, H):                                           # H is diagonal here, so the grid routine applies
        return J1_grid(nu, 2 * (d[0] ** 2 + d[1] ** 2), np.arctan2(d[1], d[0]), H[0, 0], H[1, 1])
    full = 2 * np.outer(a + b, a + b)
    diag = 2 * (np.outer(a, a) + np.outer(b, b))
    return single(d1, H1) + single(d2, H2), joint(full), joint(diag)


# ---------------------------------------------------------------- claims 3 and 4
def exact_two_mode_identity(seed, N):
    """Exact test of Theorem 4 and of the averaged bound of Theorem 3 for m = 2.

    For a rational K the direction w = (1, T)/sqrt(1+T^2) that makes A_w diagonal solves a rational
    quadratic equation, so every quantity is a number a + b sqrt(D)."""
    rng = random.Random(seed)
    done = ident = bound = 0
    while done < N:
        nu = 1 + Fr(rng.randint(1, 60), rng.choice([5, 12, 40]))
        K, z, O = random_K(rng, 2, nu, [Fr(0), rng.choice([Fr(0), Fr(1, 9)])] if done % 5 == 0 else None)
        a, zz, b = K[0][2], K[0][3] + K[1][2], K[1][3]            # A_12, Z_12 + Z_21, B_12
        disc = zz * zz - 4 * a * b
        if b == 0 or disc < 0:
            continue
        done += 1
        tau = Q2(-zz / (2 * b), rng.choice([1, -1]) / (2 * b), disc)
        n = 1 + tau * tau
        s2 = 2 * tau / n                                         # sin(2 theta)
        hp, hm, om2 = rq(rng), rq(rng), Fr(rng.randint(0, 40), 10)
        h = (hp - hm) ** 2 / 2
        P, q = max(hp * hp, hm * hm), min(hp * hp, hm * hm)
        out = []
        for j in range(2):
            at = [x for x in atoms(O, z, nu, j) if x[0] != 0]
            t = [x[0] for x in at]
            p, y, mu = ([x[1][r][c] for x in at] for r, c in ((0, 0), (0, 1), (1, 1)))
            al = [(p_ + tau * 2 * y_ + tau * tau * m_) / n for p_, y_, m_ in zip(p, y, mu)]
            rho = [(p_ - tau * 2 * y_ + tau * tau * m_) / n for p_, y_, m_ in zip(p, y, mu)]
            E = lambda f: sum((ti * x for ti, x in zip(t, f)), Q2(0))
            cov = E([x * r_ for x, r_ in zip(al, rho)]) - E(al) * E(rho)
            J1 = [om2 * x + (hp * p_) ** 2 / 2 + (hm * m_) ** 2 / 2 + hp * hm * y_ * y_ for x, p_, m_, y_ in zip(al, p, mu, y)]
            vy = E([Q2(y_ * y_) for y_ in y]) - E([Q2(y_) for y_ in y]) * E([Q2(y_) for y_ in y])
            out.append((E(al), E([Q2(y_ * y_) for y_ in y]) + cov, E(J1), vy))
        Z2 = sum(K[2 * i][2 * j + 1] ** 2 for i in range(2) for j in range(2))
        ident += (out[0][1] + out[1][1] - Z2).sign() == 0
        top = 0 if (out[0][0] - out[1][0]).sign() >= 0 else 1
        zero = [[Fr(0)] * 2 for _ in range(2)]
        J = om2 * out[top][0] + exact_J(K, 2, zero, [[hp, Fr(0)], [Fr(0), hm]])
        Cmax = max((P / (nu + x) ** 2 + q * x * x / (1 + nu * x) ** 2) / 2 for x in z)
        gap = Cmax + out[top][2] + h * s2 * s2 * out[top][3] - J
        bound += gap.sign() >= 0
    return ident, bound


def exact_general_identity(seed, N):
    """||Z||^2 = sum_j E_j(y^2 + alpha rho) - Tr(A_w A_w~), exact, for every output basis and rational w."""
    rng = random.Random(seed)
    good = 0
    for _ in range(N):
        m = rng.choice([2, 3, 4])
        nu = 1 + Fr(rng.randint(1, 60), 12)
        K, z, O = random_K(rng, m, nu)
        r = rq(rng)
        c_, s_ = (1 - r * r) / (1 + r * r), 2 * r / (1 + r * r)
        form = lambda k, s: c_ * c_ * k[0][0] + s_ * s_ * k[1][1] + s * c_ * s_ * (k[0][1] + k[1][0])
        tot = Fr(0)
        for j in range(m):
            for t, k, _a, _b in atoms(O, z, nu, j):
                if t:
                    tot += t * (k[0][1] ** 2 + form(k, 1) * form(k, -1))
        blk = lambda i, j: [[K[2 * i + x][2 * j + y] for y in range(2)] for x in range(2)]
        tot -= sum(form(blk(i, j), 1) * form(blk(j, i), -1) for i in range(m) for j in range(m))
        good += tot == sum(K[2 * i][2 * j + 1] ** 2 for i in range(m) for j in range(m))
    return good


def averaged_slack(nu, th, om2, h1, h2, U, z, C):
    """J - (m-1)C - sum t_l J_1(k_l) - h sin^2(2 theta) Var y, in the output basis that makes A_w diagonal."""
    m = len(z)
    K = K_from(U, z, nu)
    c_, s_ = np.cos(th), np.sin(th)
    A, Z, B = K[:m, :m], K[:m, m:], K[m:, m:]
    lam, R = np.linalg.eigh(c_ * c_ * A + s_ * s_ * B + c_ * s_ * (Z + Z.T))
    t, p, mu, y = atom_arrays(R.T[::-1] @ U, z, nu)
    cov = .5 * h1 ** 2 * np.sum(A * A) + .5 * h2 ** 2 * np.sum(B * B) + h1 * h2 * np.sum(Z * Z)
    J1 = om2 * (c_ * c_ * p + s_ * s_ * mu + np.sin(2 * th) * y) + .5 * h1 ** 2 * p ** 2 + .5 * h2 ** 2 * mu ** 2 + h1 * h2 * y ** 2
    vy = t[0] @ y[0] ** 2 - (t[0] @ y[0]) ** 2
    return om2 * lam[-1] + cov - (m - 1) * C - t[0] @ J1[0] - .5 * (h1 - h2) ** 2 * np.sin(2 * th) ** 2 * vy


def optimised_slack(rs, models):
    """Maximise the slack over joint measurements that stay coupled (Var y >= 0 free)."""
    worst = -np.inf
    for i in range(models):
        m = 2 + i % 2
        nu, th, om2 = 1 + rs.exponential(1.5) + .01, rs.uniform(0, np.pi), rs.exponential(.3)
        h1, h2 = 1., (-1. if i % 4 == 0 else rs.uniform(-1, 1))
        C = Cval(nu, h1, h2)

        def f(x):
            G = x[m:].reshape(2, m, m)
            G = G[0] + 1j * G[1]
            w, V = np.linalg.eigh(G + G.conj().T)
            return -averaged_slack(nu, th, om2, h1, h2, (V * np.exp(1j * w)) @ V.conj().T, np.sin(x[:m]) ** 2, C)
        for _ in range(4):
            x0 = np.concatenate([rs.uniform(0, np.pi / 2, m), rs.normal(size=2 * m * m)])
            worst = max(worst, -minimize(f, x0, method="L-BFGS-B", options=dict(maxiter=200)).fun)
    return worst


def claim3():
    rs = np.random.default_rng(33)
    N, worst, worst2 = 4000, -np.inf, -np.inf
    nF = 0
    for i in range(N):
        m = int(rs.integers(2, 6))
        nu, U, z, th, K = bright_data(rs, m)
        h1, h2 = rs.normal(size=2)
        om2 = rs.exponential(1.)
        Hm = np.kron(np.diag([h1, h2]), np.eye(m))
        w = np.kron([np.cos(th), np.sin(th)], np.eye(m)[0])
        J = om2 * w @ K @ w + .5 * np.trace(K @ Hm @ K @ Hm)
        t, p, mu, y = atom_arrays(U, z, nu)
        al = np.cos(th) ** 2 * p + np.sin(th) ** 2 * mu + np.sin(2 * th) * y
        J1 = om2 * al + .5 * h1 ** 2 * p ** 2 + .5 * h2 ** 2 * mu ** 2 + h1 * h2 * y ** 2
        vy = t[0] @ y[0] ** 2 - (t[0] @ y[0]) ** 2
        h = .5 * (h1 - h2) ** 2
        C = Cval(nu, h1, h2)
        base = (m - 1) * C + t[0] @ J1[0]
        worst = max(worst, J - base - h * np.sin(2 * th) ** 2 * vy)
        assert vy <= 1 / (4 * nu ** 2) + 1e-12
        if i % 8 == 0:
            nF += 1
            gap = J - (m - 1) * C - J1_grid(nu, om2, th, h1, h2)
            worst2 = max(worst2, gap - np.sin(2 * th) ** 2 * (h1 - h2) ** 2 / (8 * nu ** 2))
    # control: an explicit two-mode homodyne measurement for which the variance term is needed and attained
    nu, h1, h2, th, om2, ph = 2., 1., -1., np.pi / 4, .3, np.pi / 4
    U = np.array([[np.exp(1j * ph), 1j * np.exp(1j * ph)], [np.exp(-1j * ph), -1j * np.exp(-1j * ph)]]) / np.sqrt(2)
    z = np.zeros(2)
    K = K_from(U, z, nu)
    Hm = np.kron(np.diag([h1, h2]), np.eye(2))
    w = np.kron([np.cos(th), np.sin(th)], [1., 0.])
    J = om2 * w @ K @ w + .5 * np.trace(K @ Hm @ K @ Hm)
    t, p, mu, y = atom_arrays(U, z, nu)
    J1 = om2 * ((p + mu) / 2 + y) + .5 * h1 ** 2 * p ** 2 + .5 * h2 ** 2 * mu ** 2 + h1 * h2 * y ** 2
    vy = t[0] @ y[0] ** 2 - (t[0] @ y[0]) ** 2
    exc = J - Cval(nu, h1, h2) - t[0] @ J1[0]
    ctrl = exc > .1 and abs(exc - .5 * (h1 - h2) ** 2 * vy) < 1e-12
    opt = optimised_slack(np.random.default_rng(34), 24)
    _, exb = exact_two_mode_identity(35, 200)
    good = exb == 200 and worst <= 1e-10 and worst2 <= 1e-8 and opt <= 1e-9 and ctrl
    return good, (f"the averaged bound behind Theorem 3 holds in exact arithmetic on {exb}/200 two-mode measurements. Floating point: the averaged bound behind Theorem 3 held on {N} random measurements with m=2..5 "
                  f"(largest excess {worst:.1e}), the final bound on {nF} of them (largest excess {worst2:.1e}). "
                  f"Maximising the excess of the averaged bound over measurements (24 models, m=2,3) gave at most {opt:.1e}. "
                  f"Control: an explicit measurement exceeds the averaged bound without its variance term by {exc:.4f} ({ctrl}). "
                  "The theorem rests on the proof")


def claim4():
    p, mu, y, cn, c, C, S = sp.symbols("p mu y cn c C S", real=True)
    ar = (C ** 2 * p + S ** 2 * mu) ** 2 - 4 * C ** 2 * S ** 2 * y ** 2
    rhs = C ** 4 * p ** 2 + S ** 4 * mu ** 2 - 2 * C ** 2 * S ** 2 * y ** 2 + 2 * C ** 2 * S ** 2 * (cn * (p + mu) - c)
    s1 = sp.expand(ar - rhs - 2 * C ** 2 * S ** 2 * (p * mu - y ** 2 - cn * (p + mu) + c)) == 0
    # exact trace identity Tr AB = Tr Z^2 + c nu Tr K - m c
    rng = random.Random(44)
    ex = 0
    for _ in range(60):
        m = rng.choice([2, 3, 4])
        nu = 1 + Fr(rng.randint(1, 60), 12)
        K, _, _ = random_K(rng, m, nu)
        cc = 1 / (nu ** 2 - 1)
        A = [[K[2 * i][2 * j] for j in range(m)] for i in range(m)]
        Z = [[K[2 * i][2 * j + 1] for j in range(m)] for i in range(m)]
        B = [[K[2 * i + 1][2 * j + 1] for j in range(m)] for i in range(m)]
        ex += tr(mul(A, B)) == tr(mul(Z, Z)) + cc * nu * tr(K) - m * cc
    rs = np.random.default_rng(45)
    N, err, off = 4000, 0., 0.
    for i in range(N):
        m = int(rs.integers(2, 7))
        nu, U, z, th, K = bright_data(rs, m)
        if i % 10 == 0:                                   # control: basis not diagonalising A_w
            Rr = np.linalg.qr(rs.normal(size=(m, m)))[0]
            U = Rr @ U
        t, p_, m_, y_ = atom_arrays(U, z, nu)
        u = np.cos(th) ** 2 * p_ + np.sin(th) ** 2 * m_
        al, rho = u + np.sin(2 * th) * y_, u - np.sin(2 * th) * y_
        cov = (t * al * rho).sum(1) - (t * al).sum(1) * (t * rho).sum(1)
        Zf = K_from(U, z, nu)[:m, m:]
        d = abs((Zf ** 2).sum() - (t * y_ ** 2).sum() - cov.sum())
        if i % 10 == 0:
            off = max(off, d)
        else:
            err = max(err, d)
    exi, _ = exact_two_mode_identity(46, 200)
    exg = exact_general_identity(47, 200)
    good = s1 and ex == 60 and exi == 200 and exg == 200 and err < 1e-11 and off > 1e-3
    return good, (f"symbolic atom identity {s1}, exact trace identity {ex}/60, Theorem 4 holds exactly on {exi}/200 two-mode measurements, "
                  f"its form for any output basis holds exactly on {exg}/200 measurements with m=2,3,4, floating-point error of the identity "
                  f"at most {err:.1e} on {N - N // 10} measurements with m=2..6. Control: in a basis where A_w is not diagonal "
                  f"the error reaches {off:.2g}. The theorem rests on the proof")


# ---------------------------------------------------------------- claim 5
def search(seed, nmod, ms, nu_of):
    """Local search over joint measurements. Returns largest excess over the formula and counts."""
    rs = np.random.default_rng(seed)
    worst, runs, models = -np.inf, 0, 0
    reach = 0
    for i in range(nmod):
        m = ms[i % len(ms)]
        nu = nu_of(rs)
        h1, h2, th = 1., rs.uniform(-1, 1), rs.uniform(.05, np.pi / 2 - .05)
        C = Cval(nu, h1, h2)
        om2 = C * nu * rs.uniform(.02, 3)
        F = J1_grid(nu, om2, th, h1, h2)
        rhs = (m - 1) * C + F
        Hd = np.concatenate([np.full(m, h1), np.full(m, h2)])
        w = np.kron([np.cos(th), np.sin(th)], np.eye(m)[0])
        U0 = [None]

        def fg(x):
            # U = U0 * cayley(iG): value and gradient by forward formulas through eigen-coordinates
            z = np.sin(x[:m]) ** 2
            G = np.zeros((m, m), complex)
            G[iu] = x[m:m + nr] + 1j * x[m + nr:m + 2 * nr]
            G = G + G.conj().T + np.diag(x[m + 2 * nr:])
            inv_ = np.linalg.inv(np.eye(m) + 1j * G)
            U = U0[0] @ (np.eye(m) - 1j * G) @ inv_
            O = np.block([[U.real, -U.imag], [U.imag, U.real]])
            d = np.concatenate([1 / (nu + z), z / (1 + nu * z)])
            K = (O * d) @ O.T
            KH = K * Hd
            val = om2 * w @ K @ w + .5 * np.sum(KH * KH.T)
            M = om2 * np.outer(w, w) + (Hd[:, None] * K) * Hd      # dJ = Tr(M dK)
            OM = M @ O
            gd = np.sum(O * OM, 0)
            dz = np.concatenate([-1 / (nu + z) ** 2, 1 / (1 + nu * z) ** 2]) * gd
            gz = (dz[:m] + dz[m:]) * np.sin(2 * x[:m])
            GO = 2 * OM * d                                        # dJ = <GO, dO>
            Gu = (GO[:m, :m] + GO[m:, m:]) + 1j * (GO[m:, :m] - GO[:m, m:])   # dJ = Re Tr(Gu^H dU)
            # dU = -2i U0 inv dG inv
            Q = -2j * inv_ @ Gu.conj().T @ U0[0] @ inv_            # dJ = Re Tr(Q dG)
            gx = np.real(Q.T[iu] + Q[iu])
            gy = np.real(1j * Q.T[iu] - 1j * Q[iu])
            return -val, -np.concatenate([gz, gx, gy, np.real(np.diag(Q))])
        iu = np.triu_indices(m, 1)
        nr = len(iu[0])
        models += 1
        top = -np.inf
        for _ in range(10):
            U0[0] = rand_unitary(rs, m)
            x = np.concatenate([rs.uniform(0, np.pi / 2, m), np.zeros(m * m)])
            if i == 0 and runs == 0:                                # gradient self-test
                x1 = x + rs.normal(size=x.size) * .1
                g = fg(x1)[1]
                num = np.array([(fg(x1 + 1e-6 * e)[0] - fg(x1 - 1e-6 * e)[0]) / 2e-6 for e in np.eye(x.size)])
                assert abs(g - num).max() < 1e-6
            r = minimize(fg, x, jac=True, method="L-BFGS-B", options=dict(maxiter=400, ftol=1e-15, gtol=1e-9))
            runs += 1
            top = max(top, -r.fun)
        worst = max(worst, top - rhs)
        reach += top > rhs - 1e-7
    return worst, reach, models, runs


def claim5():
    worst, reach, models, runs = search(55, 150, (3, 3, 4), lambda rs: 1.74 + rs.exponential(1.2))
    good = worst <= 1e-8 and reach >= models // 2
    return good, (f"numerical evidence only: {runs} local searches on {models} models (m=3,4, nu>=1.74) found no value above "
                  f"the formula (largest difference {worst:.1e}). Sensitivity: the search reached the formula to 1e-7 in {reach} models")


def extra():
    """Example for the remark at the end of Section 2: f(k) > 0 can occur for m = 3."""
    rng = random.Random(3)
    tries = 0
    while True:
        tries += 1
        nu = Fr(rng.randint(2, 8))
        spz = [Fr(0) if rng.random() < .7 else Fr(1, rng.randint(1, 60)) for _ in range(3)]
        K, z, _ = random_K(rng, 3, nu, spz)
        k = [r[:2] for r in K[:2]]
        Y = [r[2:] for r in K[:2]]
        r_ = [r[2:] for r in K[2:]]
        try:
            S = mul(mul(Y, inv(r_)), T(Y))
        except StopIteration:
            continue
        c = 1 / (nu ** 2 - 1)
        g = det2(lin(-1, k, c * nu, eye(2))) - c * c
        if det2(S) - g > 0:
            return tries, float(det2(S) - g), float(g), nu, [str(x) for x in z]
        if tries > 60000:
            return None


def comparison_with_11452():
    """Symbolic term-by-term comparison of (10) with inequality (3) of public issue #11452."""
    t, u, a, b, psi, phi, r = sp.symbols("t tau a b psi phi r", real=True)
    R = sp.Matrix([[sp.cos(psi / 2), -sp.sin(psi / 2)], [sp.sin(psi / 2), sp.cos(psi / 2)]])
    k = R * sp.diag(a + b, a - b) * R.T
    H = sp.diag(t + u, t - u)
    w = sp.Matrix([sp.cos(phi), sp.sin(phi)])
    d = (t ** 2 + u ** 2) * (a ** 2 + b ** 2) + 4 * t * u * a * b
    Cl = ((t + u) ** 2 * (a + b) ** 2 + (t - u) ** 2 * (a - b) ** 2) / 2
    zero = [Cl - d,
            (H * H * k * k).trace() / 2 - Cl + 4 * t * u * a * b * (1 - sp.cos(psi)),
            2 * r ** 2 * ((w.T * k * w)[0] - a - b * sp.cos(psi - 2 * phi)),
            (2 * u) ** 2 / 2 * k[0, 1] ** 2 - 2 * u ** 2 * (b * sp.sin(psi)) ** 2]
    return all(sp.simplify(sp.expand(sp.expand_trig(sp.expand(x.rewrite(sp.exp))))) == 0 for x in zero)


def main():
    allok = True
    for i, f in enumerate((claim1, claim2, claim3, claim4, claim5), 1):
        t = time.time()
        try:
            ok, msg = f()
        except Exception as e:                      # a crash is a failure
            ok, msg = False, "error " + repr(e)
        allok &= bool(ok)
        print(f"CLAIM {i}: {'PASS' if ok else 'FAIL'} [{time.time()-t:.0f} s] {msg}", flush=True)
    e = extra()
    if e:
        print(f"REMARK (not a claim): for m=3, nu={e[3]}, z={e[4]} the quantity f(k)={e[1]:.2e} is positive "
              f"(g={e[2]:.2e}), found after {e[0]} random rational measurements")
    else:
        print("REMARK (not a claim): no m=3 example with f(k)>0 in this sample")
    print(f"REMARK (not a claim): inequality (10) and inequality (3) of #11452 agree term by term: {comparison_with_11452()}")
    print(f"total time {time.time()-T0:.0f} s, all claims {'PASS' if allok else 'FAIL'}")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
