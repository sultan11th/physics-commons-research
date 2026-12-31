#!/usr/bin/env python3
"""Checks for: the n-centre Ricci-flat metrics are the flat-seed solitons with n-2 positive phantom solitons.

The program evaluates both metrics from their published formulas and compares them.
It uses no lemma of proof.md. Claims 1, 2, 4 and 5 use exact arithmetic (fractions, or integers modulo a prime).
Claim 3, two limits in Claim 4 and the curvature in Claim 6 use mpmath with 80 digits.
Run: python3 -I verify.py
"""
import random
import sys
from fractions import Fraction as F

import mpmath as mp

mp.mp.dps = 80
PRIME = 2**61 - 1


class Fp:
    """Integers modulo the prime 2^61-1."""
    __slots__ = ("v",)

    def __init__(self, v):
        self.v = v % PRIME

    @staticmethod
    def _c(o):
        return o.v if isinstance(o, Fp) else o

    def __add__(self, o): return Fp(self.v + self._c(o))
    __radd__ = __add__
    def __sub__(self, o): return Fp(self.v - self._c(o))
    def __rsub__(self, o): return Fp(self._c(o) - self.v)
    def __mul__(self, o): return Fp(self.v * self._c(o))
    __rmul__ = __mul__
    def __neg__(self): return Fp(-self.v)
    def inv(self):
        if self.v == 0:
            raise ZeroDivisionError
        return Fp(pow(self.v, PRIME - 2, PRIME))
    def __truediv__(self, o): return self * Fp(self._c(o)).inv()
    def __rtruediv__(self, o): return Fp(self._c(o)) * self.inv()
    def __pow__(self, e):
        return Fp(pow(self.v, e, PRIME)) if e >= 0 else self.inv() ** (-e)
    def __eq__(self, o): return self.v == self._c(o) % PRIME
    def __hash__(self): return hash(self.v)


def prod(it, one=1):
    p = one
    for x in it:
        p = p * x
    return p


def inverse_and_det(M, one):
    """Gauss-Jordan elimination. Returns (inverse, determinant)."""
    n = len(M)
    A = [list(row) + [one if i == j else one * 0 for j in range(n)] for i, row in enumerate(M)]
    det = one
    for c in range(n):
        piv = [r for r in range(c, n) if A[r][c] != 0]
        if not piv:
            raise ZeroDivisionError("singular Gamma")
        q = max(piv, key=lambda r: abs(A[r][c])) if isinstance(one, mp.mpf) else piv[0]
        if q != c:
            A[q], A[c] = A[c], A[q]
            det = -det
        x = A[c][c]
        det = det * x
        A[c] = [t / x for t in A[c]]
        for r in range(n):
            if r != c:
                x = A[r][c]
                if x != 0:
                    A[r] = [s - x * t for s, t in zip(A[r], A[c])]
    return [row[n:] for row in A], det


def soliton(rho, mu, C, k0, one):
    """N-soliton metric on flat space, arXiv:1512.00032 (even N: section 3.1, odd N: section 3.2)."""
    N = len(mu)
    P = prod(mu, one)
    R = [[rho**2 + a * b for b in mu] for a in mu]
    rng = range(N)
    if N % 2 == 0:
        Gam = [[(rho**2 + C[i] * C[j] * mu[i] * mu[j]) / (mu[i] * mu[j] * R[i][j]) for j in rng] for i in rng]
        v = [(C[i], rho**2 / mu[i]) for i in rng]
        seed = ((one, one * 0), (one * 0, rho**2))
        h1 = (-1)**(N // 2) * rho**(-N) * P                          # (i rho)^(-N) P
        h2 = k0 * rho**(-(N * N) // 2) * P**(3 - N)
    else:
        Gam = [[(1 - C[i] * C[j]) / R[i][j] for j in rng] for i in rng]
        v = [(C[i], one) for i in rng]
        seed = ((-one, one * 0), (one * 0, one))
        h1 = -((-1)**((N - 1) // 2)) * rho**(1 - N) * P              # -(i rho)^(1-N) P
        h2 = k0 * rho**(-((N - 1)**2) // 2) * P**(2 - N)
    I, d = inverse_and_det(Gam, one)
    G = [[h1 * (seed[a][b] - sum(I[i][j] * v[i][a] * v[j][b] / (mu[i] * mu[j]) for i in rng for j in rng))
          for b in (0, 1)] for a in (0, 1)]
    return G, h2 * d * prod((R[i][j]**2 for i in rng for j in range(i)), one)


def centres(rho, z, zi, r, al, be, k1, k2sq):
    """Functions W, a, f of the n-centre metric, as in the question. r holds the distances r_i."""
    w = -be - sum(a * x for a, x in zip(al, r))
    B = 2 * be * z + sum(a * (z - q) * x for a, q, x in zip(al, zi, r))
    wr = -sum(a * rho / x for a, x in zip(al, r))
    wz = -sum(a * (z - q) / x for a, q, x in zip(al, zi, r))
    L = wr**2 + wz**2
    W = w / k1 * (1 - w * wr / (rho * L))
    a = (B + w**2 * wz / L) / k1
    return W, a, k2sq * W * L


def gram(W, a, rho, M):
    """Gram matrix of W^-1 (dtau+a dphi)^2 + W rho^2 dphi^2 in the coordinates y, (tau,phi)^T = M y."""
    g = ((1 / W, a / W), (a / W, a * a / W + W * rho**2))
    return [[sum(M[i][p] * g[i][j] * M[j][q] for i in (0, 1) for j in (0, 1)) for q in (0, 1)] for p in (0, 1)]


def h_D(zi, ph, one):
    h = [prod((q - x for x in ph), one) for q in zi]
    D = [prod((q - x for j, x in enumerate(zi) if j != k), one) for k, q in enumerate(zi)]
    return h, D


def vand2(p, one):
    return prod(((p[i] - p[j])**2 for i in range(len(p)) for j in range(i)), one)


def constant_alf(n, C, zi, ph, one):
    e = 2 * (n * n - 3 * n + 1)
    return (one * 2)**e * prod(((1 - c)**2 for c in C), one) * vand2(zi, one) * vand2(ph, one)


def rat(rg, hi=30):
    return F(rg.randint(1, hi), rg.randint(1, 12))


def rational_point(rg, N):
    """rho, z and distinct mu_i rational. Then the positions p_i and the distances r_i are rational."""
    rho, z, mu = rat(rg), rat(rg) - 2, []
    while len(mu) < N:
        x = rat(rg)
        if x not in mu:
            mu.append(x)
    return rho, z, mu, [z + (x - rho**2 / x) / 2 for x in mu], [(x + rho**2 / x) / 2 for x in mu]


def rand_C(rg, n, minus=0):
    C = []
    while len(C) < n - minus:
        c = rat(rg) * rg.choice([-1, 1])
        if abs(c) != 1:
            C.append(c)
    return C + [F(-1)] * minus


def alf_case(rho, z, mu, p, r, n, C, be, k, k0, one, phantom_C=1, factor=1, shift=True):
    """Compare the 2n-2 soliton metric with the n-centre metric given by the map of the theorem."""
    zi, ph = p[:n], p[n:]
    h, D = h_D(zi, ph, one)
    al = [-be * h[i] * (1 + C[i]) / ((1 - C[i]) * D[i]) for i in range(n)]
    k1 = be / k**2                                                    # beta/k1 = k^2 > 0
    k2sq = factor * k0 * k1 * constant_alf(n, C, zi, ph, one) / be**3
    Gs, fs = soliton(rho, mu, list(C) + [one * phantom_C] * (n - 2), k0, one)
    W, a, fc = centres(rho, z, zi, r[:n], al, be, k1, k2sq)
    s0 = (sum(ph) - sum(zi)) if shift else one * 0
    M = ((k, -k * s0), (one * 0, -1 / k))                             # tau4=k(tau-s0 phi), phi4=-phi/k
    Gc = gram(W, a, rho, M)
    okG = all(Gs[i][j] == Gc[i][j] for i in (0, 1) for j in (0, 1))
    okd = Gs[0][0] * Gs[1][1] - Gs[0][1] * Gs[1][0] == rho**2
    return okG and okd, fs == fc, al, W, Gs, fs


def claim_1_2(rg):
    ok1 = ok2 = True
    cnt = 0
    for n in range(2, 8):
        for t in range(6):
            minus = 1 if t == 5 and n > 2 else 0                       # C=-1 is a centre of charge zero
            rho, z, mu, p, r = rational_point(rg, 2 * n - 2)
            a, b, al, *_ = alf_case(rho, z, mu, p, r, n, rand_C(rg, n, minus), rat(rg) * rg.choice([-1, 1]),
                                    rat(rg), rat(rg) * rg.choice([-1, 1]), F(1))
            ok1 &= a and (al[-1] == 0) == bool(minus)
            ok2 &= b
            cnt += 1
    # n=1: one free soliton and one negative phantom, as two centres with alpha_2=0
    for t in range(5):
        rho, z, mu, p, r = rational_point(rg, 2)
        a, b, al, *_ = alf_case(rho, z, mu, p, r, 2, rand_C(rg, 1) + [F(-1)], rat(rg), rat(rg), rat(rg), F(1))
        ok1 &= a and al[1] == 0
        ok2 &= b
        cnt += 1
    # n=4: the same rational identities at random points modulo a prime
    pts = 0
    while pts < 60:
        x = [Fp(rg.randrange(2, PRIME)) for _ in range(16)]
        rho, z, mu = x[0], x[1], x[2:8]
        p = [z + (m - rho**2 / m) / 2 for m in mu]
        r = [(m + rho**2 / m) / 2 for m in mu]
        a, b, *_ = alf_case(rho, z, mu, p, r, 4, x[8:12], x[12], x[13], x[14], Fp(1))
        ok1 &= a
        ok2 &= b
        pts += 1
    # value quoted in the statement of the problem
    mu = [F(i) for i in range(1, 7)]
    G, _ = soliton(F(1), mu, [F(c) for c in (1, 1, 2, 3, 4, 5)], F(1), F(1))
    ok1 &= G[0][0] == F(64067796, 15363824681) and G[0][0] * G[1][1] - G[0][1]**2 == 1
    # negative controls
    rho, z, mu, p, r = rational_point(rg, 6)
    args = (rho, z, mu, p, r, 4, rand_C(rg, 4), rat(rg), rat(rg), rat(rg), F(1))
    good = alf_case(*args)
    neg = [good[0] and good[1],
           not alf_case(*args, phantom_C=-1)[0],                       # wrong sign of the phantoms
           not alf_case(*args, shift=False)[0],                        # shift of tau left out
           not alf_case(*args, factor=2)[1]]                           # wrong constant in f
    return ok1, ok2, all(neg), cnt, pts


def mp_soliton_from_centres(zi, al, be, ph):
    one = mp.mpf(1)
    h, D = h_D(zi, ph, one)
    sig = [-a * d / (be * x) for a, d, x in zip(al, D, h)]
    return [(s - 1) / (s + 1) for s in sig]


def claim_3(rg):
    """Every four-centre metric with beta/k1>0 is reached, from any admissible pair of phantom positions."""
    one, worst, bad = mp.mpf(1), mp.mpf(0), mp.mpf('inf')
    q = lambda lo, hi: mp.mpf(rg.randint(lo * 10**6, hi * 10**6)) / 10**6
    for case in range(8):
        zi = sorted(q(-9, 9) for _ in range(4))
        al = [q(1, 5) * (1 if case < 2 else rg.choice([-1, 1])) for _ in range(4)]
        be = q(1, 9) * rg.choice([-1, 1])
        k = q(1, 3)
        k1, k2sq = be / k**2, q(1, 3)
        for choice in range(2):
            ph = [q(-9, 9), q(10, 20)]
            C = mp_soliton_from_centres(zi, al, be, ph)
            k0 = k2sq * be**3 / (k1 * constant_alf(4, C, zi, ph, one))
            s0 = sum(ph) - sum(zi)
            for pt in range(3):
                rho, z = q(1, 9), q(-9, 9)
                p = zi + ph
                r = [mp.sqrt(rho**2 + (z - x)**2) for x in p]
                mu = [a - (z - x) for a, x in zip(r, p)]
                Gs, fs = soliton(rho, mu, C + [one, one], k0, one)
                W, a, fc = centres(rho, z, zi, r[:4], al, be, k1, k2sq)
                Gc = gram(W, a, rho, ((k, -k * s0), (0 * one, -1 / k)))
                size = max(abs(x) for row in Gc for x in row)
                worst = max([worst, abs(fs / fc - 1)] + [abs(Gs[i][j] - Gc[i][j]) / size for i in (0, 1) for j in (0, 1)])
                if pt == 0:                                            # negative control: C_1 changed by 1 percent
                    Gx, _ = soliton(rho, mu, [C[0] * mp.mpf('1.01')] + C[1:] + [one, one], k0, one)
                    bad = min(bad, abs(Gx[0][0] / Gc[0][0] - 1))
    return worst < mp.mpf(10)**-30 and bad > mp.mpf(10)**-15, worst, bad


def claim_4(rg):
    ok = True
    # (a) k1 W L = (beta+R)(beta sum alpha/r + sum_{i<j} alpha_i alpha_j (z_i-z_j)^2/(r_i r_j)), exact
    # (b) k0>0 exactly when a patch with G>0 has f>0, exact.
    # (c) beta/k1<0 gives minus a soliton metric with phi reversed, exact
    seen = set()
    for t in range(60):
        rho, z, mu, p, r = rational_point(rg, 6)
        C, be, k, k0 = rand_C(rg, 4), rat(rg) * rg.choice([-1, 1]), rat(rg), rat(rg) * rg.choice([-1, 1])
        a, b, al, W, Gs, fs = alf_case(rho, z, mu, p, r, 4, C, be, k, k0, F(1))
        zi, k1 = p[:4], be / k**2
        L = (rho * sum(x / y for x, y in zip(al, r)))**2 + sum(x * (z - q) / y for x, q, y in zip(al, zi, r))**2
        rhs = (be + sum(x * y for x, y in zip(al, r))) * (be * sum(x / y for x, y in zip(al, r)) + sum(
            al[i] * al[j] * (zi[i] - zi[j])**2 / (r[i] * r[j]) for i in range(4) for j in range(i)))
        ok &= a and b and k1 * W * L == rhs and (Gs[0][0] > 0) == (W > 0)
        if W > 0:
            ok &= (fs > 0) == (k0 > 0)
        seen.add((W > 0, k0 > 0))
        W2, a2, f2 = centres(rho, z, zi, r[:4], al, be, -k1, F(1))
        W1, a1, f1 = centres(rho, z, zi, r[:4], al, be, k1, F(1))
        I2, J2 = ((F(1), F(0)), (F(0), F(1))), ((F(1), F(0)), (F(0), F(-1)))
        minus = [[-x for x in row] for row in gram(W1, a1, rho, I2)]
        ok &= gram(W2, a2, rho, J2) == minus and f2 == -f1             # phi -> -phi is needed
        ok &= a1 == 0 or gram(W2, a2, rho, I2) != minus
    ok &= len(seen) == 4
    # (d) range of C for global positivity, tested on random points. (e) limits of W at a centre and at infinity
    one = mp.mpf(1)
    q = lambda lo, hi: mp.mpf(rg.randint(lo * 10**6, hi * 10**6)) / 10**6
    worst = mp.mpf(0)
    for t in range(12):
        zi, ph = sorted(q(-9, 9) for _ in range(4)), [q(-9, 9), q(-9, 9)]
        h, D = h_D(zi, ph, one)
        inside = [abs(x) for x in (q(0, 1) * mp.mpf('0.99') for _ in range(4))]
        # (1+C)/(1-C) > 0 exactly for |C|<1, so condition (P) is |C_k|<1 if h_k D'_k<0 and |C_k|>1 if h_k D'_k>0
        C = [c if x * d < 0 else 1 / (c + mp.mpf('0.001')) for c, x, d in zip(inside, h, D)]
        for flip in (None, rg.randrange(4)):
            if flip is not None:
                C[flip] = 1 / C[flip]
            al = [-h[i] * (1 + C[i]) / ((1 - C[i]) * D[i]) for i in range(4)]
            def Wat(rho, z):
                r = [mp.sqrt(rho**2 + (z - x)**2) for x in zi]
                return centres(rho, z, zi, r, al, one, one, one)[0]
            if flip is None:
                ok &= all(a > 0 for a in al) and all(Wat(q(1, 9) / 3, q(-9, 9)) > 0 for _ in range(20))
            else:
                ok &= al[flip] < 0 and Wat(mp.mpf(10)**-20, zi[flip]) < 0
                Fk = 1 + sum(al[j] * abs(zi[flip] - zi[j]) for j in range(4))
                # near the centre k1 W L rho -> alpha_k F_k^2
                r = [mp.sqrt(mp.mpf(10)**-40 + (zi[flip] - x)**2) for x in zi]
                WL = centres(mp.mpf(10)**-20, zi[flip], zi, r, al, one, one, one)[2]
                worst = max(worst, abs(WL * mp.mpf(10)**-20 / (al[flip] * Fk**2) - 1))
            far = Wat(mp.mpf(10)**15, mp.mpf(0))
            worst = max(worst, abs(far - 1))
    return ok and worst < mp.mpf(10)**-6, worst


def ale_case(rho, z, mu, p, r, n, C, k0, one, factor=1, extra=0):
    """2n-3 solitons with n-3 positive phantoms against the n-centre metric with beta=0, k1=1."""
    zi, ph = p[:n], p[n:]
    h, D = h_D(zi, ph, one)
    al = [h[i] * (1 + C[i]) / ((1 - C[i]) * D[i]) for i in range(n)]
    al[0] = al[0] + extra
    k2sq = factor * k0 * (one * 2)**(2 * (n - 2)**2 - 3) * prod(((1 - c)**2 for c in C), one) * vand2(zi, one) * vand2(ph, one)
    Gs, fs = soliton(rho, mu, list(C) + [one] * (n - 3), k0, one)
    W, a, fc = centres(rho, z, zi, r[:n], al, one * 0, one, k2sq)
    # sqrt(2) tau4 = tau - phi, sqrt(2) phi4 = -(tau + phi)
    Gc = [[x / 2 for x in row] for row in gram(W, a, rho, ((one, -one), (-one, -one)))]
    okd = Gs[0][0] * Gs[1][1] - Gs[0][1] * Gs[1][0] == rho**2
    return okd and all(Gs[i][j] == Gc[i][j] for i in (0, 1) for j in (0, 1)), fs == fc, al


def claim_5(rg):
    ok, cnt = True, 0
    for n in range(3, 8):
        for t in range(6):
            rho, z, mu, p, r = rational_point(rg, 2 * n - 3)
            minus = 1 if t == 5 or (n == 3 and t > 2) else 0           # n=3 with C_3=-1 is the case of two centres
            a, b, al = ale_case(rho, z, mu, p, r, n, rand_C(rg, n, minus), rat(rg) * rg.choice([-1, 1]), F(1))
            ok &= a and b and (al[-1] == 0) == bool(minus)
            cnt += 1
    rho, z, mu, p, r = rational_point(rg, 5)
    args = (rho, z, mu, p, r, 4, rand_C(rg, 4), rat(rg), F(1))
    neg = ale_case(*args)[0] and not ale_case(*args, extra=F(1, 100))[0] and not ale_case(*args, factor=2)[1]
    return ok and neg, cnt


def riemann(point, metric, h):
    """Riemann tensor R_abcd of a 4-metric that depends on the last two coordinates, by central differences (4th order)."""
    from itertools import product as cart
    x0, y0 = point
    cache = {}
    def g(i, j):
        if (i, j) not in cache:
            cache[(i, j)] = metric(x0 + i * h, y0 + j * h)
        return cache[(i, j)]
    c1 = {-2: mp.mpf(1) / 12, -1: mp.mpf(-2) / 3, 1: mp.mpf(2) / 3, 2: mp.mpf(-1) / 12}
    c2 = {-2: mp.mpf(-1) / 12, -1: mp.mpf(4) / 3, 0: mp.mpf(-5) / 2, 1: mp.mpf(4) / 3, 2: mp.mpf(-1) / 12}
    I4 = range(4)
    comb = lambda terms: [[sum(c * m[a][b] for c, m in terms) for b in I4] for a in I4]
    zero = [[mp.mpf(0)] * 4 for _ in I4]
    d1 = [zero, zero, comb([(c / h, g(i, 0)) for i, c in c1.items()]), comb([(c / h, g(0, i)) for i, c in c1.items()])]
    d2 = [[zero] * 4 for _ in I4]
    d2[2][2] = comb([(c / h**2, g(i, 0)) for i, c in c2.items()])
    d2[3][3] = comb([(c / h**2, g(0, i)) for i, c in c2.items()])
    d2[2][3] = d2[3][2] = comb([(c * e / h**2, g(i, j)) for i, c in c1.items() for j, e in c1.items()])
    g0 = g(0, 0)
    gi, _ = inverse_and_det(g0, mp.mpf(1))
    low = [[[(d1[b][e][a] + d1[a][e][b] - d1[e][a][b]) / 2 for b in I4] for a in I4] for e in I4]
    up = [[[sum(gi[e][k] * low[k][a][b] for k in I4) for b in I4] for a in I4] for e in I4]
    R = {}
    for a, b, c, d in cart(I4, repeat=4):
        R[a, b, c, d] = (d2[b][c][a][d] + d2[a][d][b][c] - d2[b][d][a][c] - d2[a][c][b][d]) / 2 + sum(
            low[e][b][c] * up[e][a][d] - low[e][b][d] * up[e][a][c] for e in I4)
    return g0, gi, R


def weyl_halves(point, metric, h=mp.mpf(10)**-14):
    """Ricci residual and the eigenvalues of the two halves of the Riemann tensor of a Ricci-flat metric.
    The first half belongs to the orientation -dtau^dphi^drho^dz, the second to +dtau^dphi^drho^dz."""
    g0, gi, R = riemann(point, metric, h)
    I4 = range(4)
    size = max(abs(x) for x in R.values())
    ric = max(abs(sum(gi[a][c] * R[a, b, c, d] for a in I4 for c in I4)) for b in I4 for d in I4)
    # orthonormal frame from the Cholesky factor g=l l^T: the coframe has positive orientation, e = l^-T
    l = mp.cholesky(mp.matrix(g0))
    e = (l**-1).T
    pairs = [((0, 1), (2, 3)), ((0, 2), (3, 1)), ((0, 3), (1, 2))]
    def comp(p, q):
        return sum(R[a, b, c, d] * e[a, p[0]] * e[b, p[1]] * e[c, q[0]] * e[d, q[1]]
                   for a in I4 for b in I4 for c in I4 for d in I4)
    six = [p[0] for p in pairs] + [p[1] for p in pairs]
    T = [[comp(p, q) for q in six] for p in six]
    out = []
    for s in (-1, 1):
        M = mp.matrix(3, 3)
        for i in range(3):
            for j in range(3):
                M[i, j] = (T[i][j] + s * T[i][j + 3] + s * T[i + 3][j] + T[i + 3][j + 3]) / 2
        out.append(sorted(mp.eigsy(M, eigvals_only=True)))
    scale = max(abs(x) for half in out for x in half)
    return ric / size, [[x / scale for x in half] for half in out]


def petrov(ev, tol=mp.mpf(10)**-20):
    if max(abs(x) for x in ev) < tol:
        return "O"
    return "D" if min(ev[1] - ev[0], ev[2] - ev[1]) < tol else "I"


def claim_6(rg):
    """Orientation. (a) columns 0 and 1 of the soliton table, exact. (b) Petrov types of both halves from the curvature."""
    ok = True
    for n in range(1, 6):                                              # (a)
        for col in (0, 1):
            m = n - col
            rho, z, mu, p, r = rational_point(rg, n + m)
            C, k0 = rand_C(rg, n), rat(rg)
            zi, ph = p[:n], p[n:]
            h, D = h_D(zi, ph, F(1))
            c = [(1 + C[i]) / (1 - C[i]) * h[i] / D[i] for i in range(n)]
            v = sum(a / b for a, b in zip(c, r))
            t = sum(a * (z - q) / b for a, q, b in zip(c, zi, r))
            G, f = soliton(rho, mu, C + [F(1)] * m, k0, F(1))
            const = k0 * prod(((1 - x)**2 for x in C), F(1)) * vand2(zi, F(1)) * vand2(ph, F(1))
            ok &= f == (const * 2**(2 * n * (n - 1)) * (1 - v) if col == 0 else const * F(2)**(2 * (n - 1)**2 - 1) * v)
            if col == 0:
                ok &= G[0][0] == 1 / (1 - v) and G[0][1] / G[0][0] == t - sum(ph) + sum(zi)
            else:
                ok &= G == [[x / 2 for x in row] for row in gram(v, t, rho, ((F(1), F(-1)), (F(-1), F(-1))))]
    one, worst, found = mp.mpf(1), mp.mpf(0), {}
    q = lambda lo, hi: mp.mpf(rg.randint(lo * 1000, hi * 1000)) / 1000
    # (b) one patch with G>0 for each class, and for class (4,2) also one with G<0, where the metric is multiplied by -1.
    want = {(2, 0, 1): "OI", (2, 1, 1): "OD", (3, 2, 1): "DI", (4, 2, 1): "DI", (4, 2, -1): "ID", (3, 3, 1): "DD",
            (4, 3, 1): "DI", (4, 4, 1): "II"}
    for s, col, sign in want:
        m = s - col
        while True:
            pos = [mp.mpf(x) / 10 for x in rg.sample(range(-40, 41), s + m)]
            C = [q(-4, 4) + mp.mpf('0.0005') for _ in range(s)] + [one] * m
            point = (q(1, 3), q(-3, 3) + mp.mpf('0.0003'))
            def metric(rho, z):
                mu = [mp.sqrt(rho**2 + (z - x)**2) - (z - x) for x in pos]
                G, f = soliton(rho, mu, C, one, one)
                G = [[sign * x for x in row] for row in G]
                f, o = abs(f), mp.mpf(0)                               # the sign of k0 is chosen so that f>0
                return [G[0] + [o, o], G[1] + [o, o], [o, o, f, o], [o, o, o, f]]
            if metric(*point)[0][0] > 0:
                break
        ric, (first, second) = weyl_halves(point, metric)
        worst = max(worst, ric)
        found[(s, col, sign)] = petrov(first) + petrov(second)
    return ok and worst < mp.mpf(10)**-20 and found == want, worst, found


def main():
    rg = random.Random(91568)
    res = []

    def line(k, ok, text):
        res.append(ok)
        print(f"CLAIM {k}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)

    ok1, ok2, neg, cnt, pts = claim_1_2(rg)
    line(1, ok1, f"G agrees exactly, with the stated map and shift, in {cnt} random rational cases (n=1..7) and at {pts} "
                 "random points modulo 2^61-1 (n=4). The value of G_11 quoted in the problem is reproduced")
    line(2, ok2, "f agrees exactly, with the stated constant, in the same cases")
    ok3, worst, bad = claim_3(rg)
    line(3, ok3, "8 random real four-centre metrics (two sign classes), each from 2 choices of phantom positions: "
                 f"largest relative error {mp.nstr(worst, 3)} (limit 1e-30)")
    ok4, w4 = claim_4(rg)
    line(4, ok4, "sign of k0, minus sign for beta/k1<0 and factorised W L exact in 60 cases. Range of C for W>0 tested on random "
                 f"points, limits of W to {mp.nstr(w4, 3)} (limit 1e-6)")
    ok5, c5 = claim_5(rg)
    line(5, ok5, f"beta=0: G and f agree exactly in {c5} random rational cases (n=3..7, some with a centre of charge zero)")
    ok6, w6, types = claim_6(rg)
    line(6, ok6, "orientation. Petrov types, first letter for -dtau^dphi^drho^dz, for (s,s-s_z), sign of G: "
                 + ", ".join(f"({k[0]},{k[1]}){'+' if k[2] > 0 else '-'} {v}" for k, v in types.items()) + f". Ricci residual {mp.nstr(w6, 2)} (limit 1e-20)")
    print(f"NEGATIVE CONTROLS: {'PASS' if neg else 'FAIL'}  wrong phantom sign, missing shift and wrong constant are all detected")
    res.append(neg)
    print("The proofs for all parameters are in proof.md. This program tests instances.")
    return 0 if all(res) else 1


if __name__ == "__main__":
    sys.exit(main())
