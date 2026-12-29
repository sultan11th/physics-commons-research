#!/usr/bin/env python3
"""Checker for the comparison of the 3D U(1) Wilson string tension with the 3D Ising interface tension.
Run: python3 -I verify.py   (standard library, numpy, mpmath)

Exact arithmetic: finite tests of the two inequalities behind Theorem 1 use rational numbers only.
Enclosures: Bessel functions by rational partial sums with a rational tail bound, logarithms,
square roots and exponentials by mpmath interval arithmetic (outward rounding).
Tests in floating point are called tests. They illustrate the written proof and are not part of it.
"""
import itertools, math, random, sys
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp
from mpmath import iv
iv.dps = 40
mp.mp.dps = 50
OK = {}
def claim(n, ok, text):
    OK[n] = bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text))
def info(*a): print("   ", *a)

# ---------------------------------------------------------------- enclosures
def bessel(n, b, terms=40):
    """Rational lower and upper bound for I_n(b), b a positive Fraction, b <= 10."""
    x = b / 2
    t = Fr(1)
    for k in range(1, n + 1): t = t * x / k
    s = Fr(0)
    for k in range(terms):
        s += t
        t = t * x * x / ((k + 1) * (k + 1 + n))
    q = x * x / ((terms + 1) * (terms + 1 + n))   # ratio of all later terms is at most q
    assert q < 1
    return s, s + t / (1 - q)
def I(a, b=None):
    """interval from Fractions or decimal strings"""
    b = a if b is None else b
    f = lambda v: iv.mpf(v.numerator) / iv.mpf(v.denominator) if isinstance(v, Fr) else iv.mpf(v)
    return iv.mpf([f(a).a, f(b).b])
def ratio(b):
    l0, u0 = bessel(0, b); l1, u1 = bessel(1, b)
    return I(l1 / u0, u1 / l0)
def kappa(b): return -iv.log(ratio(b)) / 2
def below(x, y): return x.b < y.a          # certain x < y
def s3(k, c): return 2 * (k - c) ** 2 / k  # used only when k > c
def s2(k): return 2 * k - iv.log((1 + iv.exp(-2 * k)) / (1 - iv.exp(-2 * k)))

# K1 = (1/2) Watson integral, theta function form
q = iv.exp(-iv.pi * iv.sqrt(6))
th_lo = 1 + 2 * q + 2 * q ** 4
theta = iv.mpf([th_lo.a, (th_lo + 3 * q ** 9).b])       # tail 2(q^9+q^16+...) < 3 q^9
K1 = (18 + 12 * iv.sqrt(2) - 10 * iv.sqrt(3) - 7 * iv.sqrt(6)) * theta ** 4 / 2
KC = iv.mpf(['0.221654', '0.221655'])                   # contains the Monte Carlo value 0.221654626(5)

def test_enclosures():
    rnd = random.Random(5); ok = True
    for _ in range(300):
        b = Fr(rnd.randint(1, 10 ** 6), 10 ** 5); n = rnd.randint(0, 6)
        lo, hi = bessel(n, b); v = mp.besseli(n, mp.mpf(b.numerator) / b.denominator)
        ok &= mp.mpf(lo.numerator) / lo.denominator <= v * (1 + mp.mpf(10) ** -45)
        ok &= mp.mpf(hi.numerator) / hi.denominator >= v * (1 - mp.mpf(10) ** -45)
        k = kappa(b); w = mp.log(mp.besseli(0, mp.mpf(b.numerator) / b.denominator) / mp.besseli(1, mp.mpf(b.numerator) / b.denominator)) / 2
        ok &= k.a <= w <= k.b
    # direct quadrature without the closed form. The integral over two of the three momenta is
    # 1/agm(a, sqrt(a^2-4)) with a = 3 - cos u = 2 + d
    def inner(u):
        d = 2 * mp.sin(u / 2) ** 2
        return 1 / mp.agm(2 + d, mp.sqrt(d * (4 + d)))
    quad = mp.quad(inner, [0, mp.mpf(1) / 4, 1, 2, mp.pi]) / mp.pi / 2
    ok &= K1.a <= quad <= K1.b                          # the enclosure K1 has width below 3e-30
    gam = mp.sqrt(6) / (192 * mp.pi ** 3) * mp.gamma(mp.mpf(1) / 24) * mp.gamma(mp.mpf(5) / 24) * mp.gamma(mp.mpf(7) / 24) * mp.gamma(mp.mpf(11) / 24)
    ok &= K1.a <= gam <= K1.b and K1.b - K1.a < mp.mpf('3e-30') and abs(quad - gam) < mp.mpf(10) ** -40
    # second published form (arXiv:1004.1435, Section 1.1), for three times the integral
    gam2 = (mp.sqrt(3) - 1) / (32 * mp.pi ** 3) * (mp.gamma(mp.mpf(1) / 24) * mp.gamma(mp.mpf(11) / 24)) ** 2 / 6
    ok &= abs(gam2 - gam) < mp.mpf(10) ** -40
    return bool(ok)

# ---------------------------------------------------------------- exact finite tests
def det(M):
    M = [r[:] for r in M]; d = Fr(1); n = len(M)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None: return Fr(0)
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
        d *= M[i][i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            for c in range(i, n): M[r][c] -= f * M[i][c]
    return d
def rat_w(b, nmax):
    return [bessel(n, b)[0].limit_denominator(10 ** 9) for n in range(nmax + 1)]
def seam_Z(L1, L2, N, vals, w, S, j, bottom=0, top=0):
    """sum over heights in vals on T_L1 x T_L2 x {1..N}, exact, seam -1 on the bonds S between layers j and j+1"""
    n = L1 * L2; idx = lambda i, k: (i % L1) * L2 + k % L2
    lay = list(itertools.product(vals, repeat=n)); W = lambda d: w[abs(d)]
    bonds = [(idx(i, k), idx(i + 1, k)) for i in range(L1) for k in range(L2) if L1 > 1] + \
            [(idx(i, k), idx(i, k + 1)) for i in range(L1) for k in range(L2) if L2 > 1]
    g = []
    for h in lay:
        x = Fr(1)
        for a, c in bonds: x *= W(h[a] - h[c])
        g.append(x)
    def end(v, sm):
        r = []
        for h in lay:
            x = Fr(1)
            for a in range(n): x *= W(h[a] - v - (1 if a in sm else 0))
            r.append(x)
        return r
    v = [a * b for a, b in zip(end(bottom, S if j == 0 else ()), g)]
    pos = {h: i for i, h in enumerate(lay)}
    for z in range(1, N):                       # vertical bonds between layer z and z+1, one site at a time
        sm = S if z == j else ()
        cur = v
        for a in range(n):
            new = [Fr(0)] * len(lay)
            for i, h in enumerate(lay):
                if cur[i] == 0: continue
                for u in vals:
                    t = pos[h[:a] + (u,) + h[a + 1:]]
                    new[t] += cur[i] * W(u - h[a] - (1 if a in sm else 0))
            cur = new
        v = [a * b for a, b in zip(cur, g)]
    e = [Fr(1)] * len(lay)
    for i, h in enumerate(lay):
        for a in range(n): e[i] *= W(top - h[a] - (1 if (j == N and a in S) else 0))
    return sum(a * b for a, b in zip(v, e))
def chess_exact(L1, L2, N, vals, b, j):
    """(Z_S)^n <= (Z_full)^{|S|} Z^{n-|S|}, exact, all S.  Truncated heights keep the kernel positive definite."""
    w = rat_w(b, max(vals) - min(vals) + 2)
    m = len(vals)
    for r in range(1, m + 1):
        assert det([[w[abs(x - y)] for y in vals[:r]] for x in vals[:r]]) > 0
    n = L1 * L2; Z = seam_Z(L1, L2, N, vals, w, (), j); F = seam_Z(L1, L2, N, vals, w, tuple(range(n)), j)
    bad = cnt = 0
    for r in range(1, n):
        for S in itertools.combinations(range(n), r):
            if r > 1 and 0 not in S: continue   # translations
            cnt += 1; bad += seam_Z(L1, L2, N, vals, w, S, j) ** n > F ** r * Z ** (n - r)
    return cnt, bad
def ising_Z(L1, L2, N, r, top):
    """Ising sum with weight r per unequal bond (r = e^{-2K}), bottom +1, top given, exact"""
    return seam_Z(L1, L2, N, (0, 1), [Fr(1), r], (), 0, bottom=0, top=0 if top == 1 else 1)
def compare_exact(L1, L2, N, vals, b, fac=Fr(1)):
    """Z^{0,1}/Z^{0,0} <= Ising ratio at e^{-2K} = fac*w(1)/w(0), exact. vals symmetric about 1/2."""
    w = rat_w(b, max(vals) - min(vals) + 2)
    assert all(w[i] ** 2 >= w[i - 1] * w[i + 1] for i in range(1, len(w) - 1))
    a = seam_Z(L1, L2, N, vals, w, (), 0, 0, 1); z = seam_Z(L1, L2, N, vals, w, (), 0, 0, 0)
    r = fac * w[1] / w[0]
    return a * ising_Z(L1, L2, N, r, 1) <= z * ising_Z(L1, L2, N, r, -1)

# ---------------------------------------------------------------- floating point tests
def box_loops(A, B, C, b, H=6):
    """U(1) free box of A x B x C cubes: -log W for all rectangles in horizontal planes, by heights |h| <= H"""
    n = A * B; vals = np.arange(-H, H + 1); m = len(vals)
    w = lambda d: np.array([float(mp.besseli(int(abs(x)), b)) for x in np.ravel(d)]).reshape(np.shape(d))
    tab = {d: w(vals[:, None] - vals[None, :] - d) for d in (0, 1)}; e = {d: w(vals - d) for d in (0, 1)}
    em = w(vals + 1)
    lat = np.ones((m,) * n)
    def mul(v, vec, a):
        sh = [1] * n; sh[a] = m; return v * vec.reshape(sh)
    for i in range(A):
        for k in range(B):
            a = i * B + k
            for (di, dk) in ((1, 0), (0, 1)):
                if i + di < A and k + dk < B:
                    c = (i + di) * B + k + dk; sh = [1] * n; sh[a] = m; sh[c] = m
                    lat = lat * tab[0].reshape(sh)
            for _ in range((i == 0) + (i == A - 1) + (k == 0) + (k == B - 1)):   # side faces, outside height 0
                lat = mul(lat, e[0], a)
    def Z(S, j):
        v = np.ones((m,) * n)
        for a in range(n): v = mul(v, e[1] if (j == 0 and a in S) else e[0], a)
        for z in range(1, C + 1):
            v = v * lat
            for a in range(n):
                sm = z == j and a in S
                if z < C: v = np.moveaxis(np.tensordot(tab[1 if sm else 0], v, axes=(1, a)), 0, a)
                else: v = mul(v, em if sm else e[0], a)
        return float(v.sum())
    Z0 = Z((), 0); out = []
    for j in range(C + 1):
        for i0 in range(A):
            for i1 in range(i0, A):
                for k0 in range(B):
                    for k1 in range(k0, B):
                        S = [i * B + k for i in range(i0, i1 + 1) for k in range(k0, k1 + 1)]
                        out.append((len(S), -math.log(Z(S, j) / Z0)))
    return out
def ising_ratio(L1, L2, N, K):
    n = L1 * L2; S = np.array(list(itertools.product((1, -1), repeat=n))); E = np.zeros(len(S))
    for i in range(L1):
        for k in range(L2):
            E += S[:, i * L2 + k] * (S[:, ((i + 1) % L1) * L2 + k] + S[:, i * L2 + (k + 1) % L2])
    T = np.exp(K * (S @ S.T - n)); lat = np.exp(K * (E - 2 * n)); u = np.exp(K * (S.sum(1) - n)); d = np.exp(K * (-S.sum(1) - n))
    v = u * lat
    for z in range(1, N): v = (T @ v) * lat
    return float(v @ d) / float(v @ u)
def infrared_test():
    """4x4 torus, all k: c_hat(k) * 2K sum(1-cos k_i) <= 1, and the constant cannot be halved"""
    n = 16; S = np.array(list(itertools.product((1, -1), repeat=n)), dtype=np.int8).reshape(-1, 4, 4)
    E = (S * np.roll(S, 1, 1)).sum((1, 2)).astype(float) + (S * np.roll(S, 1, 2)).sum((1, 2)); worst = 0
    F = np.abs(np.fft.fft2(S)) ** 2 / n
    for K in (0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.7, 1.0):
        p = np.exp(K * (E - E.max())); p /= p.sum(); c = np.tensordot(p, F, axes=(0, 0))
        for a in range(4):
            for d in range(4):
                if a or d: worst = max(worst, c[a, d] * 2 * K * (2 - math.cos(math.pi * a / 2) - math.cos(math.pi * d / 2)))
    return worst
def strip_test():
    """2D strips of width N, infinite length: tension from leading eigenvalues, decreasing in N, above 2K - log coth K"""
    bad = 0; last = 0
    for K in (0.5, 0.7, 1.0):
        lim = 2 * K - math.log(1 / math.tanh(K)); prev = 9
        for N in range(1, 9):
            S = np.array(list(itertools.product((1, -1), repeat=N))); lam = []
            for top in (1, -1):
                g = np.exp(K / 2 * (S[:, 0] + top * S[:, -1] + (S[:, 1:] * S[:, :-1]).sum(1)))
                lam.append(np.linalg.eigvalsh(g[:, None] * np.exp(K * (S @ S.T)) * g[None, :])[-1])
            t = math.log(lam[0] / lam[1]); bad += not (lim < t < prev); prev = t
        last = max(last, prev - lim)
    return bad, last
def dual_test():
    """Lemma 8: strip tension = gap of the dual free strip with N+1 sites, and mu(K') = 2K - log coth K. Largest error."""
    w = 0
    for K in (0.45, 0.5, 0.7, 1.0):
        Kd = math.atanh(math.exp(-2 * K)); x = math.sinh(2 * Kd)
        w = max(w, abs(math.acosh(x + 1 / x - 1) - 2 * K + math.log(1 / math.tanh(K))))
        for N in range(1, 7):
            S = np.array(list(itertools.product((1, -1), repeat=N))); lam = []
            for top in (1, -1):
                g = np.exp(K / 2 * (S[:, 0] + top * S[:, -1] + (S[:, 1:] * S[:, :-1]).sum(1)))
                lam.append(np.linalg.eigvalsh(g[:, None] * np.exp(K * (S @ S.T)) * g[None, :])[-1])
            S = np.array([s for s in itertools.product((1, -1), repeat=N + 1) if s[0] == 1])
            g = np.exp(Kd / 2 * (S[:, 1:] * S[:, :-1]).sum(1)); A = Kd * (S @ S.T)
            e, o = (np.linalg.eigvalsh(g[:, None] * (np.exp(A) + q * np.exp(-A)) * g[None, :])[-1] for q in (1, -1))
            w = max(w, abs(math.log(lam[0] / lam[1]) - math.log(e / o)))
    return w
def step_side_test():
    """Lemma 7 (b) and (d) in two dimensions, by transfer over the layers"""
    def r(l, N, K, per):
        S = np.array(list(itertools.product((1, -1), repeat=l))); out = []
        for sg in (1, -1):
            v = np.exp(K * S.sum(1))
            for z in range(1, N + 1):
                side = 1 if z <= N // 2 else sg
                v = v * np.exp(K * ((S[:, 1:] * S[:, :-1]).sum(1) + (S[:, 0] * S[:, -1] if per else side * (S[:, 0] + S[:, -1]))))
                if z < N: v = np.exp(K * (S @ S.T)) @ v
            out.append(float((v * np.exp(sg * K * S.sum(1))).sum()))
        return out[1] / out[0]
    bad = 0
    for K in (0.2, 0.4, 0.6):
        for l in (2, 3, 4):
            q = [r(l, N, K, False) for N in (2, 4, 6, 8)]; bad += any(q[i] > q[i + 1] * (1 + 1e-12) for i in range(3))
            for M in (1, 2): bad += r(M * (l + 1), 4, K, True) < r(l, 4, K, False) ** M * math.exp(-2 * K * M) * (1 - 1e-12)
    return bad
def pair_test(cases=300):
    """derivative lemma on random graphs of 5 spins: <xy>_A-<xy>_B >= |<x>_B<y>_A-<x>_A<y>_B|"""
    rng = np.random.default_rng(3); S = np.array(list(itertools.product((1, -1), repeat=5))); bad = 0
    for _ in range(cases):
        J = rng.uniform(0, 1.2, (5, 5)); J = np.triu(J, 1); h = rng.uniform(0, 1, 5)
        J2 = J * rng.uniform(-1, 1, (5, 5)); h2 = h * rng.uniform(-1, 1, 5)
        ex = []
        for JJ, hh in ((J, h), (J2, h2)):
            p = np.exp(np.einsum('ni,ij,nj->n', S, JJ, S) + S @ hh); p /= p.sum()
            ex.append((p @ S, np.einsum('n,ni,nj->ij', p, S, S)))
        (m, c), (m2, c2) = ex
        bad += np.any(c - c2 < np.abs(np.outer(m2, m) - np.outer(m, m2)) - 1e-12)
    return int(bad)

# ================================================================= run
BT = [Fr(x) for x in ('0.1', '0.3', '0.5', '0.7', '0.88', '1', '1.2', '1.3', '1.4', '1.5')]
# printed lower bounds for the tension (rounded down): with K1 (all constants proved) and with K_c <= 0.221655
P1 = dict(zip(BT, ('2.0713', '1.0312', '0.5861', '0.3277', '0.1802', '0.1124', '0.0395', '0.0183', '0.0055', '0.00027')))
PC = dict(zip(BT, ('2.1759', '1.1246', '0.6688', '0.3988', '0.2398', '0.1635', '0.0755', '0.0461', '0.0248', '0.0105')))

def claim1():
    enc = 0; bad = 0
    for b in (Fr(3, 10), Fr(1), Fr(17, 10), Fr(4)):
        for a in ((3, 1, 2, (-1, 0, 1), b, 1), (3, 1, 1, (-2, -1, 0, 1, 2), b, 0), (4, 1, 2, (0, 1), b, 1), (3, 3, 1, (0, 1), b, 0), (3, 2, 1, (-1, 0, 1), b, 1)):
            c, x = chess_exact(*a); enc += c; bad += x
    comp = [compare_exact(*a, b) for b in (Fr(1, 10), Fr(3, 10), Fr(1), Fr(17, 10), Fr(3), Fr(6)) for a in
            ((3, 1, 2, (-1, 0, 1, 2)), (3, 1, 1, (-2, -1, 0, 1, 2, 3)), (3, 2, 1, (-1, 0, 1, 2)), (2, 2, 2, (0, 1)), (2, 1, 3, (-2, -1, 0, 1, 2, 3)))]
    neg = [compare_exact(3, 1, 2, (-1, 0, 1, 2), b, Fr(4, 5)) for b in (Fr(1, 10), Fr(3, 10))]
    info("exact seam inequality: %d cases, %d violations" % (enc, bad))
    info("exact comparison with Ising: %d cases, %d violations" % (len(comp), comp.count(False)))
    info("negative control, e^{-2K} lowered by 20 percent: comparison fails in %d of %d cases" % (neg.count(False), len(neg)))
    fb = 0; fc = 0; worst = 9
    for b in (0.3, 0.7, 1.0, 1.3, 1.5, 1.7, 2.5):
        k = float(mp.log(mp.besseli(0, b) / mp.besseli(1, b)) / 2); lr = -math.log(ising_ratio(3, 3, 2, k)) / 9
        for ar, f in box_loops(2, 2, 2, b, 4 if b < 2 else 5):
            fc += 1; fb += f < ar * lr - 1e-9; worst = min(worst, f / (ar * lr))
    info("floating point test, U(1) loops in a free 2x2x2 box against the 3x3x2 Ising slab: %d loops, %d violations, smallest ratio of exponents %.4f" % (fc, fb, worst))
    claim(1, bad == 0 and all(comp) and not any(neg) and fb == 0,
          "finite tests of W <= (Z+-/Z++)^(|S|/L1L2) at kappa(b) (the inequality itself rests on the written proof)")
def claim2():
    ok = test_enclosures(); info("enclosures against 50-digit values, two closed forms of K1 and a direct quadrature agree to 40 digits:", ok)
    gap = kappa(Fr('1.5290')) - K1; gok = 5.0e-6 < gap.a and gap.b < 5.1e-6
    info("margin kappa(1.5290) - K1 in (5.0e-6, 5.1e-6):", bool(gok))
    k1ok = K1.a > mp.mpf('0.25273100') and K1.b < mp.mpf('0.25273101')
    b1 = below(K1, kappa(Fr('1.5290'))) and below(kappa(Fr('1.5291')), K1)
    info("K1 in (0.25273100, 0.25273101):", bool(k1ok), "  zero of kappa(b)-K1 in (1.5290, 1.5291):", bool(b1))
    tab = True
    for b in BT:
        v = s3(kappa(b), K1); good = below(K1, kappa(b)) and v.a >= I(P1[b]).b; tab &= bool(good)
        info("b=%-5s kappa=%.5f  tension >= %s" % (float(b), float(kappa(b).a), P1[b]), "ok" if good else "WRONG")
    neg = below(K1, kappa(Fr('1.6')))
    info("negative control, kappa(1.6) > K1:", bool(neg))
    w = infrared_test(); p = pair_test()
    info("floating point tests: infrared bound on the 4x4 torus, largest ratio %.4f (above 0.5, at most 1). Pair lemma violations: %d" % (w, p))
    claim(2, ok and gok and k1ok and b1 and tab and not neg and 0.5 < w <= 1 + 1e-9 and p == 0,
          "certified constants of the area law with rate 2(kappa-K1)^2/kappa for b <= 1.5290, K1 < 0.25273101 (K1 by Watson's closed form, a quoted identity)")
def claim3():
    top = I('0.221655'); bot = I('0.221654')
    z = below(top, kappa(Fr('1.7003'))) and below(kappa(Fr('1.7004')), bot)
    info("if 0.221654 <= K_c <= 0.221655 the zero of kappa(b)-K_c is in (1.7003, 1.7004):", bool(z))
    tab = True
    for b in BT:
        v = s3(kappa(b), top); tab &= bool(v.a >= I(PC[b]).b)
    info("table with K_c <= 0.221655:", "  ".join("%s: %s" % (float(b), PC[b]) for b in BT), "ok" if tab else "WRONG")
    claim(3, z and tab, "range b < 1.7003 and rates with the critical coupling, for K_c in [0.221654, 0.221655] (Monte Carlo value, not proved)")
def claim4():
    ok = True
    for i in range(1, 401):
        b = Fr(i, 50)                                   # 0.02 ... 8
        t = (1 - iv.exp(-I(b))) / (1 + iv.exp(-I(b))); ok &= bool(below(ratio(b), t))
    kz = -iv.log((1 - iv.exp(-I(Fr(1)))) / (1 + iv.exp(-I(Fr(1))))) / 2
    a, c = s3(kappa(Fr(1)), I('0.221655')), s3(kz, I('0.221654'))
    g = a.a > mp.mpf('0.1635') and c.b < mp.mpf('0.1400')
    zz = -iv.log((1 - iv.exp(-I(Fr('1.5229')))) / (1 + iv.exp(-I(Fr('1.5229'))))) / 2
    g &= bool(below(zz, I('0.221654')))
    kf = lambda b: -iv.log((1 - iv.exp(-I(b))) / (1 + iv.exp(-I(b)))) / 2
    p = s3(kf(Fr(1)), K1)
    g &= bool(below(K1, kf(Fr('1.3964'))) and below(kf(Fr('1.3965')), K1) and p.a > mp.mpf('0.0919') and p.b < mp.mpf('0.0920'))
    info("Z4 route with K1: range ends in (1.3964, 1.3965), rate at b=1 in (0.0919, 0.0920). Here 1.5290 and 0.1124")
    info("I1/I0 < tanh(b/2) at 400 points b in [0.02, 8]:", ok, "  b=1: 0.1635 against at most 0.1400. Z4 range ends below 1.5229:", bool(g))
    claim(4, ok and g, "kappa(b) exceeds the coupling artanh(e^-b) of the Z4 comparison (400 points here, all b > 0 in the proof)")
def claim5():
    z = s2(kappa(Fr('0.9116'))).a > 0 and s2(kappa(Fr('0.9117'))).b < 0
    c1, c2 = kappa(Fr('0.77')), kappa(Fr('0.79'))
    x = below(s3(c1, K1), s2(c1)) and below(s2(c2), s3(c2, K1)); z = z and x
    info("the 2D rate is larger than the rate of claim 2 at b=0.77 and smaller at b=0.79:", bool(x))
    small = True
    for b in (Fr(1, 10), Fr(3, 10), Fr(1, 2)):
        k = kappa(b); lo, hi = s2(k), 2 * k; small &= bool(lo.a > 0 and hi.a > lo.b)
        info("b=%s: %.4f <= tension <= %.4f" % (float(b), math.floor(float(lo.a) * 1e4) / 1e4, math.ceil(float(hi.b) * 1e4) / 1e4))
    bad = 0; c = 0
    for b in (0.1, 0.3, 0.5, 0.9, 1.5):
        k = kappa(Fr(str(b))); lo = max(float(s2(k).a), float(s3(k, K1).a) if below(K1, k) else 0, 0)
        for ar, f in box_loops(2, 2, 2, b, 4):
            c += 1; bad += not (ar * lo - 1e-9 <= f <= ar * 2 * float(k.b) + 1e-9)
    info("floating point test of both sides in a free 2x2x2 box: %d loops, %d violations" % (c, bad))
    sb, gap = strip_test()
    info("floating point test of the bound of Lemma 8 on strips of width 1 to 8: %d violations, largest gap at width 8 %.4f" % (sb, gap))
    dt = dual_test(); st = step_side_test()
    info("floating point tests of Lemma 8 (duality and value, largest error %.1e) and of Lemma 7 (%d violations)" % (dt, st))
    claim(5, z and small and bad == 0 and sb == 0 and dt < 1e-9 and st == 0, "rate 2 kappa - log coth kappa of Theorem 3, positive up to b in (0.9116, 0.9117) (the other side 2 kappa is known, issue #7343)")
def phase_test():
    """Lemma 9 on tori with 2 angles by a grid sum (spectrally accurate), and a control with J' > J."""
    N = 48; x = 2 * np.pi * np.arange(N) / N; X, Y = np.meshgrid(x, x, indexing='ij'); rs = np.random.RandomState(9)
    def mean(J, V, psi, B, al):
        w = np.exp(sum(j * np.cos(a * X + c * Y - p) for j, (a, c), p in zip(J, V, psi)))
        return float((w * np.cos(B[0] * X + B[1] * Y - al)).sum() / w.sum())
    bad = ctl = 0
    for _ in range(3000):
        m = rs.randint(1, 5); V = rs.randint(-2, 3, (m, 2)); B = rs.randint(-2, 3, 2); J = rs.rand(m) * 2
        W = mean(J, V, 0 * J, B, 0); psi = rs.rand(m) * 7; t = rs.rand(m) ** rs.choice([0.1, 1])
        best = max(mean(J * t, V, psi, B, al) for al in np.arange(8) * np.pi / 4)
        bad += best > W + 1e-9
        ctl += mean(J * 1.5, V, 0 * J, B, 0) > W + 1e-9
    return bad, ctl
def u2_test():
    """One plaquette with G = U(2): <Tr U> by the Weyl formula against 2 I_1(2 beta)/I_0(2 beta)."""
    N = 64; x = 2 * np.pi * np.arange(N) / N; X, Y = np.meshgrid(x, x, indexing='ij'); bad = 0; worst = 9
    for be in (0.1, 0.3, 0.5, 0.7645, 1.5, 3.0):
        w = np.exp(be * (np.cos(X) + np.cos(Y))) * (1 - np.cos(X - Y))
        t = float((w * (np.cos(X) + np.cos(Y))).sum() / w.sum()); r = 2 * float(mp.besseli(1, 2 * be) / mp.besseli(0, 2 * be))
        bad += t > r + 1e-9; worst = min(worst, r / t)
    return bad, worst
def claim6():
    pb, pc = phase_test(); ub, uw = u2_test()
    info("floating point test of Lemma 9 on 3000 random cases with two angles: %d violations. Control with larger couplings on the other side: %d violations" % (pb, pc))
    info("floating point test, one U(2) plaquette against 2 W at 2 beta: %d violations, smallest ratio %.4f" % (ub, uw))
    ok = below(K1, kappa(2 * Fr('0.7645')))
    t = s3(kappa(Fr('1')), K1)
    info("U(2): kappa(2 beta) > K1 at beta = 0.7645, and at beta = 0.5 the rate is at least 0.1124:", bool(ok and t.a > mp.mpf('0.1124')))
    claim(6, ok and t.a > mp.mpf('0.1124') and pb == 0 and pc > 0 and ub == 0,
          "numbers of the U(n) corollary at b = n beta and tests of Lemma 9 (the reduction to U(1) rests on the written proof)")
for f in (claim1, claim2, claim3, claim4, claim5, claim6): f()
good = len(OK) == 6 and all(OK.values())
print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED")
sys.exit(0 if good else 1)
