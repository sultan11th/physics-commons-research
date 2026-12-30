#!/usr/bin/env python3
"""Checks for the theorem B_* = sqrt(2 log 2) (weak-bond half transmitter).

Run:  python3 -I verify.py        (needs numpy and mpmath, one core, a few minutes)

The theorem is proved in proof.md. This program tests the exact identities used there
with rational arithmetic and tests every asymptotic statement on finite instances.
Each CLAIM line says what was tested here and what rests on the written proof.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys
import time
from fractions import Fraction as Fr
from itertools import product
import numpy as np
import mpmath as mp

T0 = time.time()
LOG2 = float(np.log(2.0))
results = {}


def say(*a):
    print(*a, flush=True)


def claim(n, ok, text):
    results[n] = bool(ok)
    say("CLAIM %d: %s %s" % (n, "PASS" if ok else "FAIL", text))
    say("")


# ----------------------------------------------------------------- scattering
def transmission(neglog, k):
    """T(k) of the contact a_j = exp(-neglog[j]), exact recursion, vector in k."""
    a = np.exp(-np.asarray(neglog, float))
    k = np.asarray(k, float)
    E = 2 * np.cos(k)
    z = np.exp(1j * k)
    x, y = z.copy(), np.ones_like(z)          # state (u_{j+1}, a_j u_j), column (e^{ik}, 1)
    for aj in a:
        x, y = (E * x - y) / aj, aj * x
    alpha = (x - y / z) / (z - 1 / z)         # coefficient of the column (e^{ik}, 1)
    return 1.0 / np.abs(alpha) ** 2


def entropy(T):
    T = np.clip(T, 1e-300, 1.0)
    q = np.clip(1 - T, 1e-300, 1.0)
    return -T * np.log(T) - q * np.log(q)


# ----------------------------------------------------------------- claim 1
def padd(p, q):
    r = [Fr(0)] * max(len(p), len(q))
    for i, c in enumerate(p):
        r[i] += c
    for i, c in enumerate(q):
        r[i] += c
    return r


def pshift(p, s, c):
    return [Fr(0)] * s + [c * t for t in p]


def jost_numerator(a):
    """Q(z) = (1,-z) (z M_n)...(z M_1) (1,z)^t with M_j = [[(z+1/z)/a, -1/a],[a, 0]], exact."""
    x, y = [Fr(1)], [Fr(0), Fr(1)]
    for aj in a:
        # z*(E x - y)/a = ((1+z^2) x - z y)/a ,  z*a*x
        nx = padd(padd([c / aj for c in x], pshift(x, 2, 1 / aj)), pshift(y, 1, -1 / aj))
        ny = pshift(x, 1, aj)
        x, y = nx, ny
    return padd(x, pshift(y, 1, Fr(-1)))


def claim1():
    rng = np.random.default_rng(11)
    ok = True
    # (a) exact Taylor data of F = Q/(1-z^2): F(0) = prod 1/a_j, log-coefficient of z^2 = sum(1-a_j^2)
    for _ in range(40):
        n = int(rng.integers(1, 9))
        a = [Fr(int(rng.integers(3, 25)), int(rng.integers(3, 25))) for _ in range(n)]
        Q = jost_numerator(a) + [Fr(0)] * 3
        F0, F1, F2 = Q[0], Q[1], Q[2] + Q[0]
        pr = Fr(1)
        for t in a:
            pr /= t
        ok &= F0 == pr and F1 == 0 and F2 / F0 == sum(1 - t * t for t in a)
    say("  exact Taylor data of the Jost function on 40 rational contacts:", ok)
    # (b) sum rule: deficit equals sum over zeros of sinh(2s)/2 - s, hence >= 0
    K = 20000
    k = np.pi * (np.arange(K) + 0.5) / K
    worst, nb = 0.0, 0
    for i in range(60):
        n = int(rng.integers(1, 12))
        d = rng.normal(0, 0.35, n) if i % 2 else np.abs(rng.normal(0, 0.4, n))
        lhs = np.mean(np.sin(k) ** 2 * -np.log(transmission(d, k)))
        rhs = np.sum(d + 0.5 * (np.exp(-2 * d) - 1))
        Q = [float(c) for c in jost_numerator([Fr(float(np.exp(-t))) for t in d])]
        while abs(Q[-1]) < 1e-13:
            Q.pop()
        rt = np.roots(Q[::-1])
        rt = rt[np.abs(rt) < 1 - 1e-5]
        s = -np.log(np.abs(rt))
        defect = np.sum(0.5 * np.sinh(2 * s) - s)
        ok &= bool(np.all(np.abs(rt.imag) < 1e-7)) and rhs - lhs > -1e-6
        worst = max(worst, abs(rhs - lhs - defect))
        nb += len(rt) > 0
    ok &= worst < 1e-5 and nb >= 10
    say("  sum rule on 60 contacts (%d with bound states), largest error of the exact defect formula %.1e" % (nb, worst))
    # (c) equality case: two bonds with a^2+b^2=2, T = 1/2 at every energy
    d = -0.5 * np.log(np.array([1 + 2 ** -0.5, 1 - 2 ** -0.5]))
    T = transmission(d, k)
    lhs = np.mean(np.sin(k) ** 2 * -np.log(T))
    ok &= np.max(np.abs(T - 0.5)) < 1e-9 and abs(lhs - LOG2 / 2) < 1e-9 and abs(np.sum(d) - LOG2 / 2) < 1e-12
    # (d) removal of the common weakening: T(k(p)) = T'(p) (1+O(h))
    err = []
    for n in (100, 400, 1600):
        h = n ** -0.5
        q = rng.uniform(0, 1.6, n) * h
        lam = np.exp(-0.8 * h)
        p = np.linspace(0.3, np.pi - 0.3, 101)
        r = transmission(q, np.arccos(lam * np.cos(p))) / transmission(q - 0.8 * h, p) - 1
        err.append(np.max(np.abs(r)) / h)
    ok &= max(err) < 10
    say("  rescaling lemma, max |T(k(p))/T'(p) - 1| / h for n = 100, 400, 1600:", np.round(err, 3))
    # negative control: dropping the term (a^2-1)/2 breaks the sum rule for strengthened bonds
    d = np.full(6, -0.2)
    lhs = np.mean(np.sin(k) ** 2 * -np.log(transmission(d, k)))
    neg = lhs <= np.sum(d)
    ok &= not neg
    say("  negative control (sum rule without the term (a^2-1)/2) rejected:", not neg)
    claim(1, ok, "Sum rule identities (exact) and the sum rule and rescaling lemma on test contacts. "
                 "The bound B_* >= sqrt(2 log 2) itself is proved in proof.md, Section 2.")


# ----------------------------------------------------------------- claim 2
def tmul(P, Q):
    R = {}
    for a, x in P.items():
        for b, y in Q.items():
            c = tuple(i + j for i, j in zip(a, b))
            R[c] = R.get(c, Fr(0)) + x * y
    return {a: x for a, x in R.items() if x}


def recursion(d):
    """Exact Fourier coefficients of p_d on T^d."""
    zero = (0,) * d
    p = {}
    out = []
    for j in range(d):
        e = tuple(int(i == j) for i in range(d))
        me = tuple(-t for t in e)
        q = {a: -x / 2 for a, x in tmul(p, p).items()} if p else {}
        q[zero] = q.get(zero, Fr(0)) + Fr(1, 2)
        new = dict(p)
        for a, x in tmul(q, {e: Fr(1, 2), me: Fr(1, 2)}).items():
            new[a] = new.get(a, Fr(0)) + x
        p = {a: x for a, x in new.items() if x}
        out.append(p)
    return out


def claim2():
    ok = True
    P = recursion(4)
    M = [sum(x * x for x in p.values()) for p in P]
    say("  exact energies M_1..M_4:", ", ".join(str(m) if m.denominator < 10 ** 9 else "%.6f" % float(m) for m in M))
    prev = Fr(0)
    for m in M:
        ok &= m >= prev + (1 - prev) ** 2 / 8 and m < 1
        prev = m
    for p in P:
        for a in p:
            nz = [t for t in a if t]
            ok &= bool(nz) and abs(nz[-1]) == 1 and p[tuple(-t for t in a)] == p[a]
    # lower bound for M_j from the recursion inequality alone, exact, rounded down
    m, j, hit = Fr(0), 0, {}
    while len(hit) < 2:
        m += (1 - m) ** 2 / 8
        m = Fr(int(m * 10 ** 12), 10 ** 12)
        j += 1
        for t in (Fr(9, 10), Fr(99, 100)):
            if m >= t and t not in hit:
                hit[t] = j
    say("  the recursion inequality alone gives M_j >= 0.9 at j = %d and M_j >= 0.99 at j = %d"
        % (hit[Fr(9, 10)], hit[Fr(99, 100)]))
    # tuning of the products Delta_s for p_3 (all sign pairs of its support), exact rationals
    delta = Fr(1, 20)
    p = P[2]
    S = [a for a in p if [t for t in a if t][-1] == 1]
    D = len(S)
    dot = lambda a, b: sum(Fr(i) * j for i, j in zip(a, b))
    gam = (Fr(1), Fr(7, 5), Fr(17, 11))
    rho = {s: abs(dot(s, gam)) for s in S}
    ok &= all(r > 0 for r in rho.values())
    rng = np.random.default_rng(3)
    b0 = []
    for s in S:
        while True:
            u = [Fr(int(t), 7) for t in rng.integers(-9, 10, 3)]
            i = [q for q in range(3) if s[q]][-1]
            u[i] -= dot(s, u) / s[i]
            if dot(s, u) == 0 and all(dot(t, u) != 0 for t in S if t != s):
                b0.append(u)
                break
    b1 = []
    for j, s in enumerate(S):
        val = p[s] ** 2 / rho[s]
        for l in range(D):
            if l != j:
                val /= abs(dot(s, b0[l]))
        c = val / dot(s, s)
        b1.append([c * t for t in s])
    tau = Fr(1)
    while True:
        b = [[x + tau * y for x, y in zip(u, w)] for u, w in zip(b0, b1)]
        Delta = {}
        for s in S:
            q = Fr(1)
            for l in range(D):
                q *= abs(dot(s, b[l]))
            Delta[s] = q
        if all((1 - delta) * tau * p[s] ** 2 / rho[s] <= Delta[s] <= (1 + delta) * tau * p[s] ** 2 / rho[s] for s in S):
            break
        tau /= 10
    beta = {s: [abs(dot(s, b[l])) for l in range(D)] for s in S}
    ok &= all(t > 0 for s in S for t in beta[s])
    # box counts and widths for a large box parameter, exact integers
    X = 1
    while True:
        cnt = {s: 1 for s in S}
        for s in S:
            for t in beta[s]:
                cnt[s] *= 2 * int(X * t / 2) + 1
        if all(cnt[s] <= (1 + delta) * X ** D * Delta[s] for s in S):
            break
        X *= 10
    wid = {s: rho[s] / (tau * X ** D * (1 + delta) ** 3) for s in S}
    tot = 2 * sum(cnt[s] * wid[s] for s in S)
    kap = max((p[s] ** 2 / (X ** D * Delta[s])) / wid[s] for s in S)     # (1+delta)^2/(1+delta)^2 cancels
    K2 = (1 + delta) ** 3 / (1 - delta)
    ok &= tot < 1 and tot <= M[2] / (1 + delta) and kap <= K2
    say("  tuned boxes for p_3: %d sign pairs, total width %.4f <= M_3/(1+delta) = %.4f, max ratio %.4f <= K^2 = %.4f"
        % (D, float(tot), float(M[2] / (1 + delta)), float(kap), float(K2)))
    # quadratic integral bound, sup over u of sqrt(T|beta|) |I(u)| -> sup g = 1
    N = 400000
    x = (np.arange(N) + 0.5) / N - 0.5
    g = np.zeros(N)
    edge = np.clip((0.49 - np.abs(x)) / 0.15, 1e-9, 1)
    f = lambda t: np.exp(-1 / np.clip(t, 1e-9, None))
    g = np.where(np.abs(x) < 0.49, f(edge) / (f(edge) + f(1 - edge + 1e-12)), 0.0)
    sup = []
    for T in (200.0, 800.0, 3200.0):
        spec = np.abs(np.fft.fft(g * np.exp(1j * np.pi * T * x * x))) / N
        sup.append(np.sqrt(T) * spec.max())
        tail = spec[int(T / 2) + 1: N // 2].sum() * 2
    ok &= sup[-1] < 1.02 and tail < 1e-2 and sup[0] >= sup[-1] - 1e-3
    say("  sup_u sqrt(T)|I(u)| for T = 200, 800, 3200:", np.round(sup, 4), " tail mass at T = 3200: %.1e" % tail)
    # negative control: without tuning (Delta_s all equal) the ratio bound fails
    bad = max(p[s] ** 2 / rho[s] for s in S) * sum(rho[s] for s in S) * 2
    neg = bad <= K2
    ok &= not neg
    say("  negative control (equal boxes, best ratio at width one is %.2f) rejected:" % float(bad), not neg)
    claim(2, ok, "Exact energies, support and box tuning for small recursion depth, and the quadratic integral bound "
                 "numerically. The lemma for every delta is proved in proof.md, Section 4.")


# ----------------------------------------------------------------- claim 3
def coverage(cen, length):
    """Sorted breakpoints and counts of the closed arcs with these centres and lengths on R/Z."""
    lo = (cen - length / 2) % 1.0
    hi = lo + length
    wrap = hi > 1
    st = np.concatenate([lo, np.zeros(wrap.sum())])
    en = np.concatenate([np.minimum(hi, 1.0), hi[wrap] - 1])
    pos = np.concatenate([[0.0], st, en])
    val = np.concatenate([[0], np.ones(len(st), int), -np.ones(len(en), int)])
    o = np.argsort(pos, kind="stable")
    pos, val = pos[o], np.cumsum(val[o])
    return pos, val, np.diff(np.concatenate([pos, [1.0]]))


def claim3():
    ok = True
    A = np.array([[1, 0], [0, 1], [2, 1], [-2, 1]])
    r = len(A)
    w = np.abs(A @ np.array([1.0, 0.62]))
    w /= 2 * w.sum()
    rng = np.random.default_rng(5)
    eps, Ns = 0.3, [200, 6000, 200000]
    cen, length = np.zeros(0), np.zeros(0)
    used, u = 0.0, 1.0
    pos, val, gap = np.array([0.0]), np.array([0]), np.array([1.0])
    for k, N in enumerate(Ns, 1):
        inU = lambda t: val[np.searchsorted(pos, t % 1.0, side="right") - 1] == 0
        got, tot, acc = [], 0, 0
        while acc < N:
            th = rng.random((400000, 2))
            good = np.ones(len(th), bool)
            for a in A:
                good &= inU(th @ a)
            got.append(th[good])
            tot += len(th)
            acc += int(good.sum())
        th = np.concatenate(got)[:N]
        ell = eps * u / N
        used += eps * u
        for i in range(r):
            c = th @ A[i]
            cen = np.concatenate([cen, c, -c])
            length = np.concatenate([length, np.full(2 * N, w[i] * ell)])
        ratio = acc / tot / u ** r
        pos, val, gap = coverage(cen, length)
        u = gap[val == 0].sum()
        ok &= abs(u - np.exp(-eps * k)) < 0.02 and abs(ratio - 1) < 0.05
        say("  stage %d: N = %d, uncovered %.4f (limit law exp(-eps k) = %.4f), compatible fraction / u^r = %.3f"
            % (k, N, u, np.exp(-eps * k), ratio))
    once = gap[val == 1].sum()
    waste = used - (1 - u)
    ok &= once >= used - 2 * waste - 1e-9 and waste <= eps / 2 * used + 0.01
    say("  covered exactly once %.4f, total arc length %.4f, waste %.4f <= eps/2 * length + 0.01" % (once, used, waste))
    # negative control: independent uniform centres without nibble at the same total length waste more
    th = rng.random((20000, 2))
    c = np.concatenate([s * (th @ a) for a in A for s in (1, -1)])
    l = np.concatenate([np.full(20000, wi * used / 20000) for wi in w for s in (1, -1)])
    _, v2, g2 = coverage(c, l)
    neg = used - g2[v2 > 0].sum() <= eps / 2 * used + 0.01
    ok &= not neg
    say("  negative control (uniform centres, no stages, waste %.4f) rejected:" % (used - g2[v2 > 0].sum()), not neg)
    claim(3, ok, "Three stages of the packing construction follow the limit law within the printed errors. "
                 "The lemma with waste tending to zero is proved in proof.md, Section 5.")


# ----------------------------------------------------------------- claims 4 and 5
A4 = np.array([[1, 0], [0, 1], [2, 1], [-2, 1]])
C4 = np.array([Fr(1, 4), Fr(7, 32), Fr(-1, 64), Fr(-1, 64)], dtype=object)
# F(y) = p_2(y) = cos(y1)/2 + (1 - cos(y1)^2/4) cos(y2)/2 has exactly these coefficients (y in cycles)


def build(n, b, v, thetas, Fscale=1.0):
    """-log a_j for the contact of proof.md, blocks of equal length."""
    N = n // 2
    H = len(thetas)
    m = np.arange(N)
    blk = np.minimum(m * H // N, H - 1)
    xc = (blk + 0.5) / H
    q = N * (m / N - xc) ** 2 / 2
    y = [np.mod(thetas[blk, i] * m, 1.0) + v[i] * q for i in (0, 1)]
    c1 = np.cos(2 * np.pi * y[0])
    F = Fscale * (0.5 * c1 + 0.5 * (1 - 0.25 * c1 ** 2) * np.cos(2 * np.pi * y[1]))
    h = n ** -0.5
    out = np.full(n, b * h)
    out[0:2 * N:2] += b * h * F
    out[1:2 * N:2] -= b * h * F
    return out


def find_packing(w, H, rng, margin):
    l = np.concatenate([np.full(H, w[i] / H) for i in range(4) for s in (1, -1)])
    for _ in range(100):
        th = rng.random((100000, H, 2))
        c = np.concatenate([(s * (th @ A4[i])) % 1 for i in range(4) for s in (1, -1)], axis=1)
        o = np.argsort(c, axis=1)
        cc, ll = np.take_along_axis(c, o, 1), l[o]
        g = np.roll(cc, -1, axis=1) - cc
        g[:, -1] += 1
        g -= (ll + np.roll(ll, -1, axis=1)) / 2
        j = int(np.argmax(g.min(axis=1)))
        if g[j].min() > margin:
            return th[j]
    raise RuntimeError("no packing")


def claim45():
    ok = True
    # the coefficients of p_2
    p2 = recursion(2)[1]
    ok &= all(p2[tuple(int(t) for t in A4[i])] == C4[i] for i in range(4)) and len(p2) == 8
    rng = np.random.default_rng(8)
    v = np.array([0.045, 0.028])
    w = np.abs(A4 @ v)
    c2 = np.array([float(x) ** 2 for x in C4])
    kappa = c2 / w
    H = 2
    th = find_packing(w, H, rng, 0.003)
    b = np.sqrt(LOG2 / 2)
    KN = 1200
    p = np.pi * (np.arange(KN) + 0.5) / KN
    f = (2 * p / np.pi) % 1.0
    pred = np.zeros(KN)
    inner = np.zeros(KN, bool)
    outside = np.abs(p - np.pi / 2) < np.pi / 2 - 0.2      # away from the band edges
    for l in range(H):
        for i in range(4):
            for s in (1, -1):
                dist = np.abs((f - s * (th[l] @ A4[i]) + 0.5) % 1 - 0.5)
                pred[dist < w[i] / H / 2] = 2 * b * b * kappa[i]
                if i < 2:
                    inner |= dist < 0.7 * w[i] / H / 2
                outside &= dist > 1.3 * w[i] / H / 2
    say("  F = p_2, widths", np.round(w, 4), "ratios kappa", np.round(kappa, 4), "blocks", H)
    S_pred = 0.5 * np.mean(entropy(np.exp(-pred)) * np.sin(p)) * np.pi
    err, errS, errOut, Tlast = [], [], [], None
    for n in (2 ** 13, 2 ** 16, 2 ** 19 + 1):
        d = build(n, b, v, th)
        ok &= d.min() >= 0 and d.max() * np.sqrt(n) <= 2 * b + 1e-12
        lam = np.exp(-b * n ** -0.5)
        T = transmission(d, np.arccos(lam * np.cos(p)))
        L = -np.log(T)
        err.append(np.mean(np.abs(L - pred)[inner]))
        errOut.append(np.mean(L[outside]))
        S = 0.5 * np.mean(entropy(T) * np.sin(p)) * np.pi
        errS.append(S - S_pred)
        Tlast = L
        say("  n = %6d: mean error of log(1/T) on the inner part of the main arcs %.4f, mean log(1/T) off the arcs (0.2 < p < pi - 0.2) %.4f,"
            " S = %.4f (limit %.4f)" % (n, err[-1], errOut[-1], S, S_pred))
    ok &= err[2] < err[0] and err[2] < 0.03 and errOut[2] < 0.01 and abs(errS[2]) < 0.02
    # negative control: the formula with b^2 in place of 2 b^2
    neg = np.mean(np.abs(Tlast - pred / 2)[inner]) < 0.03
    ok &= not neg
    say("  negative control (exponent b^2 kappa) rejected:", not neg)
    # crossing equation against exp(pi G^2/beta), by Kummer functions at large time
    mp.mp.dps = 30
    dev = 0
    for G, be in ((0.6, 1.0), (0.9, 2.5), (0.3, 0.2)):
        r = mp.mpf(G) ** 2 / (2 * mp.mpf(be))
        x = mp.hyp1f1(-1j * r, 0.5, 1j * mp.mpf(be) * 4000 ** 2 / 2)
        dev = max(dev, abs((2 * abs(x) ** 2 - 1) / mp.exp(mp.pi * mp.mpf(G) ** 2 / be) - 1))
    ok &= dev < mp.mpf("5e-3")
    say("  crossing equation, relative deviation from exp(pi G^2/beta) at time 4000: %.1e" % float(dev))
    claim(4, ok, "The transfer law log(1/T) -> 2 b^2 |c_a|^2/w_a on finite contacts with 2 blocks and 8 chirps. "
                 "The limit theorem is proved in proof.md, Section 6.")

    ok5 = True
    iv = mp.iv
    iv.dps = 50
    B = iv.sqrt(2 * iv.log(2))
    ok5 &= B.a > mp.mpf("1.177410022") and B.b < mp.mpf("1.177410023")
    ok5 &= (B * B / 4 - iv.log(2) / 2).a <= 0 <= (B * B / 4 - iv.log(2) / 2).b     # sum-rule budget = (log 2)/2
    say("  sqrt(2 log 2) in [1.177410022, 1.177410023]: interval check", bool(ok5))
    # entropy loss bound of the final step for a sequence delta -> 0 (Section 7 of proof.md)
    last = None
    for delta in (mp.mpf("1e-3"), mp.mpf("1e-5"), mp.mpf("1e-7"), mp.mpf("1e-9")):
        K2 = (1 + delta) ** 3 / (1 - delta)
        en = (1 - 3 * delta) ** 2
        eta = mp.sqrt(K2 - en)
        W = en / K2
        meas = W - 4 * delta - eta           # measure of good frequencies
        Tlo, Thi = mp.mpf(2) ** (-K2), mp.mpf(2) ** (-(1 - eta))
        Hh = lambda t: -t * mp.log(t) - (1 - t) * mp.log(1 - t)
        low = min(Hh(Tlo), Hh(Thi)) * (1 - (mp.pi / 2) * (1 - meas))     # H_min (1 - (pi/2) eps), as in Section 7
        ok5 &= last is None or low > last
        last = low
        say("  delta = %s: proved lower limit of max S at B = sqrt(2 log 2): %s (log 2 = 0.693147...)"
            % (mp.nstr(delta, 2), mp.nstr(mp.floor(low * 10 ** 6) / 10 ** 6, 7)))
    ok5 &= last > mp.log(2) - mp.mpf("1e-3")
    # negative control: a budget 1.17 is below the sum-rule requirement
    neg = 1.17 ** 2 / 4 >= LOG2 / 2
    ok5 &= not neg
    say("  negative control (B = 1.17 meets the sum rule) rejected:", not neg)
    ok5 &= all(results.get(i, False) for i in (1, 2, 3, 4))
    claim(5, ok5, "Enclosure of sqrt(2 log 2), the budget identity and the final error budget. "
                  "The equality B_* = sqrt(2 log 2), attained, rests on proof.md, Section 7.")


if __name__ == "__main__":
    part = sys.argv[1] if len(sys.argv) > 1 else "all"        # development option: 1, 2, 3 or 45
    for name, fn in (("1", claim1), ("2", claim2), ("3", claim3), ("45", claim45)):
        if part in ("all", name):
            fn()
    good = all(results.get(i, False) for i in range(1, 6))
    say("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED", "(%.0f s)" % (time.time() - T0))
    sys.exit(0 if good else 1)
