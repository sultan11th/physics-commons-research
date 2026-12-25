"""Checks for: a completely isolated Liouville torus of an entire Hamiltonian.

Run:  python3 -I verify.py      (numpy, scipy, mpmath, about 10 to 15 seconds)

The theorem is proved in proof.md.  A program cannot check a limit, so this file checks the building blocks
(exactly, in rational arithmetic, for claims 1 and 2) and finite stages of the induction (claims 3, 4, 5).
Conventions: theta' = dH/dI, I' = -dH/dtheta, angles have period 1.
Block: F = C |pi_k I|^2 sin(2 pi k.theta), pi_k = orthogonal projection onto the complement of k.
Time-1 map: theta -> theta + 2 C sin(2 pi k.theta) pi_k I,  I -> I - 2 pi C |pi_k I|^2 cos(2 pi k.theta) k.
"""
import math
import random
import sys
from fractions import Fraction as Q

import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp

random.seed(20261225)
rng = np.random.default_rng(20261225)
RESULT = {}


def report(n, ok, text):
    RESULT[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)


# ---------------------------------------------------------------- exact linear algebra
def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def proj(k, v):
    f = Q(dot(k, v)) / dot(k, k)
    return [Q(x) - f * y for x, y in zip(v, k)]


def matmul(A, B):
    Bt = list(zip(*B))
    return [[dot(r, c) for c in Bt] for r in A]


def rq(m=9, den=7):
    return Q(random.randint(-m, m), random.randint(1, den))


def rand_resonances(d):
    """rational w and two independent integer vectors orthogonal to it"""
    while True:
        k = [random.randint(-5, 5) for _ in range(d)]
        k2 = [random.randint(-5, 5) for _ in range(d)]
        if dot(k, k) * dot(k2, k2) == dot(k, k2) ** 2:
            continue
        w = [rq() for _ in range(d)]
        # Gram-Schmidt in exact arithmetic
        w = proj(k, w)
        k2p = proj(k, k2)
        f = dot(w, k2p) / dot(k2p, k2p)
        w = [x - f * y for x, y in zip(w, k2p)]
        if any(w):
            assert dot(w, k) == 0 and dot(w, k2) == 0
            return w, k, k2


# ---------------------------------------------------------------- claim 1
def field(k, C, tau, S, Co, I):
    """Hamiltonian field of F. S, Co = sin, cos of 2 pi k.theta, tau stands for 2 pi."""
    u = proj(k, I)
    dth = [2 * C * S * x for x in u]
    dI = [-tau * C * dot(u, u) * Co * x for x in k]
    return dth, dI


def claim1():
    ok, cases = True, 0
    # The identities are polynomial in (C, tau, S, Co, I) modulo S^2 + Co^2 = 1, so they are tested exactly at
    # random rational points of the circle, with tau a random rational number.
    for d in (3, 4, 5):
        for _ in range(40):
            w, k, _k2 = rand_resonances(d)
            m = rq()
            S, Co = 2 * m / (1 + m * m), (1 - m * m) / (1 + m * m)
            C, tau, t = rq(), rq(), rq()
            I = [rq() for _ in range(d)]
            th = [rq() for _ in range(d)]
            dth, dI = field(k, C, tau, S, Co, I)
            # flow at time t is linear in t: phase and pi_k I must be conserved, the field must be constant
            I_t = [a + t * b for a, b in zip(I, dI)]
            ok &= dot(k, dth) == 0
            ok &= proj(k, I_t) == proj(k, I)
            ok &= field(k, C, tau, S, Co, I_t) == (dth, dI)
            # w.I conserved, field independent of a shift of theta along w since k.w = 0
            ok &= dot(w, dI) == 0 and dot(k, w) == 0
            # Jacobian of the time-1 map
            u = proj(k, I)
            kk = dot(k, k)
            P = [[Q(int(i == j)) - Q(k[i] * k[j], kk) for j in range(d)] for i in range(d)]
            E = [[Q(int(i == j)) for j in range(d)] for i in range(d)]
            A = [[E[i][j] + 2 * C * tau * Co * u[i] * k[j] for j in range(d)] for i in range(d)]
            B = [[2 * C * S * P[i][j] for j in range(d)] for i in range(d)]
            G = [[tau * tau * C * dot(u, u) * S * k[i] * k[j] for j in range(d)] for i in range(d)]
            D = [[E[i][j] - 2 * tau * C * Co * k[i] * u[j] for j in range(d)] for i in range(d)]
            J = [A[i] + B[i] for i in range(d)] + [G[i] + D[i] for i in range(d)]
            Om = [[Q(0)] * d + E[i] for i in range(d)] + [[-x for x in E[i]] + [Q(0)] * d for i in range(d)]
            ok &= matmul(matmul([list(c) for c in zip(*J)], Om), J) == Om
            # T0 is fixed pointwise, inverse is the block with -C
            z = field(k, C, tau, S, Co, [Q(0)] * d)
            ok &= not any(z[0]) and not any(z[1])
            I1 = [a + b for a, b in zip(I, dI)]
            th1 = [a + b for a, b in zip(th, dth)]
            bth, bI = field(k, -C, tau, S, Co, I1)
            ok &= [a + b for a, b in zip(I1, bI)] == I and [a + b for a, b in zip(th1, bth)] == th
            cases += 1
    # the Jacobian used above is the derivative of the map (complex step, floating point)
    k = np.array([2.0, -1, 3])
    C = 0.07
    y0 = np.array([.12, .57, .81, .3, -.4, .2])

    def f(y):
        th, I = y[:3], y[3:]
        u = I - (I @ k) / (k @ k) * k
        s = 2 * np.pi * (th @ k)
        return np.concatenate([th + 2 * C * np.sin(s) * u, I - 2 * np.pi * C * (u @ u) * np.cos(s) * k])
    J = np.array([f(y0 + 1e-30j * e).imag / 1e-30 for e in np.eye(6)]).T
    u = y0[3:] - (y0[3:] @ k) / (k @ k) * k
    s = 2 * np.pi * (y0[:3] @ k)
    P = np.eye(3) - np.outer(k, k) / (k @ k)
    J2 = np.block([[np.eye(3) + 4 * np.pi * C * np.cos(s) * np.outer(u, k), 2 * C * np.sin(s) * P],
                   [4 * np.pi ** 2 * C * (u @ u) * np.sin(s) * np.outer(k, k),
                    np.eye(3) - 4 * np.pi * C * np.cos(s) * np.outer(k, u)]])
    ok &= np.abs(J - J2).max() < 1e-12
    # negative control: a vector w not orthogonal to k is not conserved
    w = [Q(1), Q(0), Q(0)]
    bad = dot(w, field([1, 1, 0], Q(1), Q(6), Q(0), Q(1), [Q(0), Q(0), Q(1)])[1]) != 0
    ok &= bad
    report(1, ok, f"block: flow formula, symplectic, inverse, fixes T0, conserves w.I ({cases} exact cases, d=3,4,5),"
                  f" control (k.w != 0) rejected: {bad}")


# ---------------------------------------------------------------- claim 2
SIN4 = {0: 0, 1: 1, 2: 0, 3: -1}
TWO_PI_LOW = Q(6283185307, 10 ** 9)     # a rational number below 2 pi
# Claim 2 uses TWO_PI_LOW in place of 2 pi inside the map.  This is a valid test of the escape inequality for the true map:
# for each I* the images at the special phases are I* and I* + a j, I* - a j with j = k or k2 and a = tau C |pi_j I*|^2 >= 0.
# So max |I|^2 >= |I*|^2 + a^2 |j|^2 + 2 a |I*.j|, with equality for the pair, and this increases with tau.
# The return point (phases 1/4, 1/4) does not depend on tau.


def block_quarter(k, C, tau, th, I):
    """exact block at a point whose phase k.theta is a multiple of 1/4"""
    p = 4 * dot(k, th)
    assert p.denominator == 1
    p = int(p) % 4
    S, Co = SIN4[p], SIN4[(p + 1) % 4]
    dth, dI = field(k, C, tau, S, Co, I)
    return [a + b for a, b in zip(th, dth)], [a + b for a, b in zip(I, dI)]


def solve_theta(k, k2, a, b):
    """rational theta in span(k,k2) with k.theta = a, k2.theta = b"""
    g11, g12, g22 = dot(k, k), dot(k, k2), dot(k2, k2)
    D = g11 * g22 - g12 * g12
    x, y = (a * g22 - b * g12) / Q(D), (b * g11 - a * g12) / Q(D)
    return [x * p + y * q for p, q in zip(k, k2)]


def c2_lower(k, k2):
    """rational lower bound of (1 - |cos(k,k2)|)/2 = min over unit v of the mean of |pi_k v|^2 and |pi_k2 v|^2"""
    n = 10 ** 12
    r = Q(dot(k, k2) ** 2, dot(k, k) * dot(k2, k2))
    up = Q(math.isqrt(r.numerator * n * n // r.denominator) + 1, n)
    return (1 - up) / 2


def images(k, k2, C, tau, I):
    """images of points of the torus T^d x {I} under phi_k o phi_k2 at the phases of the escape lemma"""
    out = {}
    g = 2 * C * dot(k, proj(k2, I))
    for s4, t4 in ((1, 1), (0, 1), (2, 1), (1, 0), (1, 2)):
        s, t = Q(s4, 4), Q(t4, 4)
        th = solve_theta(k, k2, t - g * SIN4[s4], s)
        th, J = block_quarter(k2, C, tau, th, I)
        _, K = block_quarter(k, C, tau, th, J)
        out[s4, t4] = K
    return out


def claim2():
    ok, cases, slack = True, 0, None
    for d in (3, 4, 5):
        for _ in range(12):
            w, k, k2 = rand_resonances(d)
            c2 = c2_lower(k, k2)
            ok &= c2 > 0
            e, M = Q(1, random.randint(2, 1000)), Q(random.randint(1, 10 ** 6))
            kmin2 = min(dot(k, k), dot(k2, k2))
            root = Q(math.isqrt(kmin2 * 10 ** 12), 10 ** 6)         # lower bound of min(|k|,|k2|)
            C = (M + 1) / (TWO_PI_LOW * c2 * e * e * root)
            dirs = [[rq(50) for _ in range(d)] for _ in range(25)]
            dirs += [[Q(x) for x in k], [Q(x) for x in k2], list(w), [x + Q(y, 10 ** 9) for x, y in zip(k, k2)]]
            for v in dirs:
                if not any(v):
                    continue
                nv = Q(math.isqrt(int(dot(v, v) * 10 ** 24)) + 1, 10 ** 12)    # upper bound of |v|
                lo = Q(math.isqrt(int(dot(v, v) * 10 ** 24)), 10 ** 12)
                for scale in (e / lo, e / lo * random.randint(1, 10 ** 4), e / nv / random.randint(1, 10 ** 4)):
                    I = [scale * x for x in v]
                    nI = dot(I, I)
                    im = images(k, k2, C, TWO_PI_LOW, I)
                    ok &= im[1, 1] == I                                   # a point with unchanged action
                    ok &= all(dot(w, K) == dot(w, I) for K in im.values())
                    ok &= max(dot(proj(k, I), proj(k, I)), dot(proj(k2, I), proj(k2, I))) >= c2 * nI
                    if nI >= e * e:
                        top = max(dot(K, K) for K in im.values())
                        ok &= top > M * M
                        slack = top / M ** 2 if slack is None else min(slack, top / M ** 2)
                    cases += 1
    # negative control: one resonance used twice leaves the torus I* parallel to k where it is
    k = [5, -3, 0]
    I = [Q(5), Q(-3), Q(0)]
    dth, dI = field(k, Q(10 ** 6), TWO_PI_LOW, Q(0), Q(1), I)
    ctrl = not any(dI)
    ok &= ctrl
    report(2, ok, f"escape alternative: {cases} exact tori, min (|I|/M)^2 = {float(slack):.3f} > 1,"
                  f" control (one resonance only) does not escape: {ctrl}")


# ---------------------------------------------------------------- claim 3: a two-stage construction, 80 digits
def mblock(k, C, th, I):
    k = [mp.mpf(x) for x in k]
    kk = mp.fdot(k, k)
    f = mp.fdot(I, k) / kk
    u = [a - f * b for a, b in zip(I, k)]
    s = 2 * mp.pi * mp.fdot(k, th)
    q = mp.fdot(u, u)
    S, Co = mp.sin(s), mp.cos(s)
    return [a + 2 * C * S * b for a, b in zip(th, u)], [a - 2 * mp.pi * C * q * Co * b for a, b in zip(I, k)]


def stage(d_, th, I):
    k, k2, C = d_
    th, I = mblock(k2, C, th, I)
    return mblock(k, C, th, I)


def stage_inv(d_, th, I):
    k, k2, C = d_
    th, I = mblock(k, -C, th, I)
    return mblock(k2, -C, th, I)


def grow(d_, r):
    """bound of |I| after a stage or its inverse when |I| <= r (real points)"""
    k, k2, C = d_
    n = max(mp.sqrt(dot(k, k)), mp.sqrt(dot(k2, k2)))
    for _ in range(2):
        r = r + 2 * mp.pi * C * n * r * r
    return r


def norm(v):
    return mp.sqrt(mp.fsum(abs(x) ** 2 for x in v))


def claim3():
    mp.mp.dps = 80
    ok = True
    k1, k1b = (5, -3, 0), (0, 7, -5)              # orthogonal to w1 = (3,5,7)
    st1 = (k1, k1b, mp.mpf(1) / 50)
    # w2 is a rational vector near w1, with two independent resonances
    w2 = (Q(3001, 1000), Q(5), Q(7))
    k2, k2b = (5000, -3001, 0), (0, 7, -5)
    ok &= dot(w2, k2) == 0 and dot(w2, k2b) == 0
    n = 2
    M = grow(st1, mp.mpf(n)) * mp.mpf("1.01")     # |I(y)| > M  =>  |I(Phi_1(y))| > n
    e = mp.mpf(1)
    while grow(st1, e) >= mp.mpf(1) / n:          # |I(y)| < e  =>  |I(Phi_1(y))| < 1/n
        e /= 2
    c2 = c2_lower(k2, k2b)
    kmin = mp.sqrt(min(dot(k2, k2), dot(k2b, k2b)))
    C2 = 2 * M / (2 * mp.pi * mp.mpf(c2.numerator) / c2.denominator * e * e * kmin)
    st2 = (k2, k2b, C2)
    quarter = mp.mpf(1) / 4
    esc = near = 0
    big = mp.mpf(0)
    fk, fkb = [mp.mpf(x) for x in k2], [mp.mpf(x) for x in k2b]
    for i in range(600):
        v = [mp.mpf(float(x)) for x in rng.normal(size=3)]
        if i % 6 == 0:
            v = fk
        if i % 6 == 1:
            v = fkb
        r = e * mp.mpf(10) ** float(rng.uniform(-3, 7))
        I = [r * x / norm(v) for x in v]
        g = 2 * C2 * (mp.fdot(fk, I) - mp.fdot(fkb, I) / mp.fdot(fkb, fkb) * mp.fdot(fk, fkb))
        hit = False
        for s4, t4 in ((1, 1), (0, 1), (2, 1), (1, 0), (1, 2)):
            a = t4 * quarter - g * SIN4[s4]
            b = s4 * quarter
            g11, g12, g22 = dot(k2, k2), dot(k2, k2b), dot(k2b, k2b)
            D = mp.mpf(g11 * g22 - g12 ** 2)
            x, y = (a * g22 - b * g12) / D, (b * g11 - a * g12) / D
            th = [x * p + y * q for p, q in zip(k2, k2b)]
            th, J = stage(st2, th, I)
            th, J = stage(st1, th, J)
            big = max(big, norm(J))
            z = norm(J)
            if z > n:
                hit = True
                esc += 1
                break
            if z < mp.mpf(1) / n:
                hit = True
                near += 1
                break
        ok &= hit
    # H_2 - H_1 = (omega - w2).(I o Phi_2^{-1} - I o Phi_1^{-1}) at complex points, and both vanish to second order at T0
    mw = [mp.mpf(x.numerator) / x.denominator for x in w2]
    dev = mp.mpf(0)
    quad = []
    for _ in range(60):
        th = [mp.mpc(rng.random(), rng.uniform(-.01, .01)) for _ in range(3)]
        I = [mp.mpc(rng.normal(), rng.normal()) for _ in range(3)]
        t1, J1 = stage_inv(st1, th, I)
        _, J2 = stage_inv(st2, t1, J1)
        size = max(mp.mpf(1), norm(J2), norm(J1))
        dev = max(dev, abs(mp.fdot(mw, J2) - mp.fdot(mw, J1)) / size)
    om = [a + b for a, b in zip(mw, (mp.sqrt(2) / 10 ** 9, mp.sqrt(3) / 10 ** 9, mp.sqrt(5) / 10 ** 9))]
    th = [mp.mpf(rng.random()) for _ in range(3)]
    v = [mp.mpf(1), mp.mpf(2), mp.mpf(-1)]
    for p in (30, 33, 36):
        I = [x * mp.mpf(10) ** (-p) for x in v]
        t1, J1 = stage_inv(st1, th, I)
        _, J2 = stage_inv(st2, t1, J1)
        quad.append(abs(mp.fdot(om, J2) - mp.fdot(om, I)) / norm(I) ** 2)
    ok &= dev < mp.mpf(10) ** -50 and max(quad) < 10 * min(quad) + 1
    # negative control: without the second stage a torus parallel to k2 with e < |I*| small stays in 1/n <= |I| <= n
    I = [mp.mpf("0.9") * x / norm(fk) for x in fk]
    stuck = all(mp.mpf(1) / n <= norm(mblock(k2, C2, [mp.mpf(float(a)) for a in rng.random(3)], I)[1]) <= n
                for _ in range(200))
    ok &= stuck
    report(3, ok, f"two stages, n=2: 600 tori, {esc} reach |I|>2, {near} reach |I|<1/2, none fails,"
                  f" w2.I defect {mp.nstr(dev, 2)}, H-omega.I = O(|I|^2), control stuck: {stuck},"
                  f" sizes: M = {mp.nstr(M, 3)}, e = {mp.nstr(e, 3)}, C_2 = {mp.nstr(C2, 3)}, largest |I| met {mp.nstr(big, 3)}")


# ---------------------------------------------------------------- claim 4: smooth block for d = 2
def smooth_step(x):
    x = np.clip(x, 0, 1)
    a = np.where(x > 0, np.exp(-1 / np.maximum(x, 1e-300)), 0.0)
    b = np.where(x < 1, np.exp(-1 / np.maximum(1 - x, 1e-300)), 0.0)
    return a / (a + b)


def Afun(I, e):
    r = np.hypot(*I)
    return r * smooth_step(2 * r / e - 1)


def gradA(I, e):
    r = np.hypot(*I)
    if r <= e / 2:
        return np.zeros(2)
    x = 2 * r / e - 1
    if x >= 1:
        return I / r
    a, b = math.exp(-1 / x) if x > 1e-3 else 0.0, math.exp(-1 / (1 - x)) if x < 1 - 1e-3 else 0.0
    s = a / (a + b)
    da = a / x ** 2 if a else 0.0
    db = -b / (1 - x) ** 2 if b else 0.0
    ds = (da * b - a * db) / (a + b) ** 2
    return (s + r * ds * 2 / e) * I / r


def smooth_flow(th, I, k, e, tau, tol=1e-11):
    def rhs(t, y):
        s = 2 * np.pi * (y[:2] @ k)
        return np.concatenate([gradA(y[2:], e) * np.sin(s), -2 * np.pi * Afun(y[2:], e) * np.cos(s) * k])
    y = solve_ivp(rhs, (0, tau), np.concatenate([th, I]), rtol=tol, atol=tol * 1e-2, method="DOP853").y[:, -1]
    return y[:2], y[2:]


def claim4():
    ok = True
    k, w = np.array([3.0, -2.0]), np.array([2.0, 3.0])
    e, M = 0.2, 5.0
    tau = 1.05 * (1 + math.log(M / e)) / (2 * np.pi * np.linalg.norm(k))    # time from the proof, times 1.05
    ph = {0: np.zeros(2), 1: 0.5 * k / (k @ k)}             # phases 0 and 1/2
    worst, shift, cons, comm = np.inf, 0.0, 0.0, 0.0
    # gradient of the cut-off function against finite differences
    for r in np.linspace(0.11, 0.3, 12):
        I = r * np.array([.6, .8])
        fd = [(Afun(I + h, e) - Afun(I - h, e)) / 2e-6 for h in (np.array([1e-6, 0]), np.array([0, 1e-6]))]
        ok &= np.abs(np.array(fd) - gradA(I, e)).max() < 1e-6
    for i in range(60):
        a = rng.uniform(0, 2 * np.pi)
        v = np.array([np.cos(a), np.sin(a)])
        if i < 4:
            v = [k, -k, w, -w][i] / np.linalg.norm([k, -k, w, -w][i])
        r = e if i % 3 == 0 else (rng.uniform(e, M) if i % 3 == 1 else rng.uniform(0.02, e))
        I = r * v
        end = [smooth_flow(ph[j], I, k, e, tau) for j in (0, 1)]
        disp = [(x[1] - I) @ k for x in end]
        ok &= disp[0] <= 1e-9 and disp[1] >= -1e-9           # opposite directions, so the image has a point with I = I*
        cons = max(cons, *[abs((x[1] - I) @ w) for x in end])
        shift = max(shift, *[abs((x[0] - ph[j]) @ k) for j, x in enumerate(end)])
        if r >= e:
            worst = min(worst, max(np.linalg.norm(x[1]) for x in end))
    ok &= worst > M and cons < 1e-7 and shift < 1e-7
    for _ in range(6):
        th, I = rng.random(2), rng.normal(size=2) * 0.3
        a, b = smooth_flow(th, I, k, e, 0.1), smooth_flow(th + 0.37 * w, I, k, e, 0.1)
        comm = max(comm, np.abs(b[0] - a[0] - 0.37 * w).max(), np.abs(b[1] - a[1]).max())
    ok &= comm < 1e-7
    th = rng.random(2)
    x = smooth_flow(th, np.array([0.05, 0.05]), k, e, tau)
    ok &= np.array_equal(x[0], th) and np.abs(x[1] - 0.05).max() == 0
    # negative control: the entire d=2 block does not move a torus on the line I parallel to k
    I = 0.7 * k
    u = I - (I @ k) / (k @ k) * k
    ctrl = np.abs(u).max() < 1e-14
    ok &= ctrl
    report(4, ok, f"smooth block, d=2: 60 tori, min of max|I| over |I*|>=e is {worst:.2f} > {M:g}, phases 0 and 1/2 move"
                  f" in opposite directions, commutation defect {comm:.1e}, control (entire block) stuck: {ctrl}")


# ---------------------------------------------------------------- claim 5: real orbits and stability of the alternative
def claim5():
    ok = True
    k, k2 = np.array([1.0, 1, 0]), np.array([0, 1.0, 1])
    w = np.array([1.0, -1, 1])
    om = w + 0.01 * np.array([math.sqrt(2), math.sqrt(3), -math.sqrt(5)])
    C = 0.6
    n = 2

    def blk(k, C, th, I):
        u = I - (I @ k)[..., None] / (k @ k) * k if I.ndim > 1 else I - (I @ k) / (k @ k) * k
        s = 2 * np.pi * (th @ k)
        q = np.sum(u * u, axis=-1)
        if I.ndim > 1:
            return th + 2 * C * np.sin(s)[..., None] * u, I - 2 * np.pi * C * (q * np.cos(s))[..., None] * k
        return th + 2 * C * np.sin(s) * u, I - 2 * np.pi * C * q * np.cos(s) * k

    def fwd(th, I):
        return blk(k, C, *blk(k2, C, th, I))

    def inv(th, I):
        return blk(k2, -C, *blk(k, -C, th, I))

    def H(y, eps=0.0):
        val = om @ inv(y[:3], y[3:])[1]
        if eps:
            val = val + eps * (y[3] ** 2 + y[4] * y[5]) * np.sin(2 * np.pi * (2 * y[0] - y[2]))
        return val

    def rhs(t, y, eps=0.0):
        g = np.array([H(y + 1e-30j * v, eps).imag / 1e-30 for v in np.eye(6)])
        return np.concatenate([g[3:], -g[:3]])
    # (a) Hamilton's equations against the conjugated linear flow
    err = 0.0
    for _ in range(4):
        y0 = np.concatenate([rng.random(3), rng.normal(size=3) * 0.15])
        y1 = solve_ivp(rhs, (0, 1.0), y0, rtol=1e-11, atol=1e-12, method="DOP853").y[:, -1]
        th, I = inv(y0[:3], y0[3:])
        z = np.concatenate(fwd(th + om, I))
        err = max(err, np.abs(y1 - z).max())
    ok &= err < 1e-6
    # (b) every sampled orbit starting in |I| <= 2 reaches {|I| > 2} or {|I| < 1/2}
    ts = np.linspace(0, 200, 40001)
    count, exits = 0, 0
    kn = np.linalg.norm(k)
    b = 0.5
    for _ in range(2):
        b = b + 2 * np.pi * C * kn * b * b
    # w.I is conserved by the blocks, so H = w.I + (om - w).(I o Phi^{-1}), which bounds |H| on |I| <= 1/2
    Emax = np.linalg.norm(w) / n + np.linalg.norm(om - w) * b
    high = 0
    for i in range(400):
        v = rng.normal(size=3)
        if i % 5 == 0:
            v = [k, k2, -k, -k2][(i // 5) % 4] + 1e-6 * v
        I0 = v / np.linalg.norm(v) * (0.5 + 1.5 * rng.random())
        th, I = inv(rng.random(3), I0)
        TH = th + ts[:, None] * om
        r = np.linalg.norm(fwd(TH, np.broadcast_to(I, TH.shape))[1], axis=1)
        out, inn = r.max() > n, r.min() < 1 / n
        ok &= bool(out or inn)
        exits += out
        if abs(om @ I) > Emax:                # energy too large to come close to T0, so the orbit must leave
            high += 1
            ok &= bool(out and not inn)
        count += 1
    ok &= high >= 20
    # (c) openness: the alternative survives a small perturbation of H (direct integration)
    surv = 0
    for _ in range(12):
        v = rng.normal(size=3)
        y0 = np.concatenate([rng.random(3), v / np.linalg.norm(v)])

        def hit(t, y):
            q = np.linalg.norm(y[3:])
            return min(n + 0.01 - q, q - 1 / n + 0.01)
        hit.terminal = True
        s = solve_ivp(lambda t, y: rhs(t, y, 1e-3), (0, 60), y0, rtol=1e-8, atol=1e-9, events=hit)
        surv += s.status == 1
    ok &= surv == 12
    # negative control: the linear Hamiltonian omega.I has orbits that never enter the escape set
    y = solve_ivp(lambda t, y: np.concatenate([om, np.zeros(3)]), (0, 60), np.r_[0, 0, 0, 1.0, 0, 0]).y
    ctrl = bool(np.all(np.linalg.norm(y[3:], axis=0) <= n) and np.all(np.linalg.norm(y[3:], axis=0) >= 1 / n))
    ok &= ctrl
    report(5, ok, f"real orbits at a finite stage: ODE vs conjugacy {err:.1e}, {count} orbits all reach |I|>2 or |I|<1/2"
                  f" ({exits} leave, {high} of high energy all leave), perturbed {surv}/12,"
                  f" control (H=omega.I) never does: {ctrl}")


for fn in (claim1, claim2, claim3, claim4, claim5):
    fn()
print("ALL PASS" if all(RESULT.values()) and len(RESULT) == 5 else "SOME CHECK FAILED")
sys.exit(0 if all(RESULT.values()) and len(RESULT) == 5 else 1)
