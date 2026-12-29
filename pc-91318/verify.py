#!/usr/bin/env python3
"""Checker. Run: python3 -I verify.py  (inside this folder; needs numpy only for claim 4)
Claims 1 to 3 use exact fractions or integer ball arithmetic. Claim 4 is a floating-point test."""
import json, sys, os, copy
from fractions import Fraction as Fr
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
P = 170                      # fixed point: the integer n stands for n/2^P
ONE = 1 << P
DEG = 34                     # polynomials are cut at this degree, the cut part goes to the error

def up(a, b): return -((-a) // b)          # ceiling division, b > 0

class Ball:
    """f on [-1,1] with |f(t) - sum c[k] t^k / 2^P| <= e / 2^P (sup norm, e an integer upper bound)."""
    __slots__ = ('c', 'e')
    def __init__(s, c, e=0): s.c, s.e = c, e
    def __add__(s, o):
        a, b = (s.c, o.c) if len(s.c) >= len(o.c) else (o.c, s.c)
        return Ball([v + (b[i] if i < len(b) else 0) for i, v in enumerate(a)], s.e + o.e)
    def __neg__(s): return Ball([-v for v in s.c], s.e)
    def __sub__(s, o): return s + (-o)
    def norm(s): return sum(map(abs, s.c))           # sup of the polynomial part is <= norm
    def sup(s): return s.norm() + s.e
    def low(s): return s.c[0] - sum(map(abs, s.c[1:])) - s.e
    def high(s): return s.c[0] + sum(map(abs, s.c[1:])) + s.e
    def __mul__(s, o):
        n = len(s.c) + len(o.c) - 1
        r = [0] * n
        for i, a in enumerate(s.c):
            if a:
                for j, b in enumerate(o.c): r[i + j] += a * b
        e = up(s.norm() * o.e + o.norm() * s.e + s.e * o.e, ONE)
        if n > DEG + 1:
            e += up(sum(map(abs, r[DEG + 1:])), ONE); r = r[:DEG + 1]
        return Ball([v >> P for v in r], e + len(r))   # each shift loses less than 1
def const(q):
    q = Fr(q) * ONE; n = q.numerator // q.denominator
    return Ball([n], 0 if n == q else 1)
def horner(c, s):
    r = Ball([0])
    for a in reversed(c): r = r * s + a
    return r

# ---------- exact logarithm and exponential enclosures ----------
def ln2():
    s = sum(Fr(1, k * 2 ** k) for k in range(1, 201))
    return s, s + Fr(1, 201 * 2 ** 200)
def exp_bounds(lo, hi):
    def part(y): 
        t = s = Fr(1)
        for k in range(1, 61): t = t * y / k; s += t
        return s, t
    a, _ = part(lo); b, t = part(hi)               # 0 < y < 3: the tail is below t * sum (y/61)^k < t
    assert 0 < lo <= hi < 3
    return a, b + t

# ---------- claim 1: polynomial identities, exactly ----------
def vanishes(f, degs):
    """f is a polynomial with degree <= degs[i] in variable i. Zero on a grid with degs[i]+1 values means f = 0."""
    grids = [[Fr(2 * k + 1, 7) - 1 for k in range(d + 1)] for d in degs]
    return all(f(*p) == 0 for p in product(*grids))
def claim1():
    lam = lambda x, u: 1 + u * u - 2 * u * x
    X = lambda x, u: x * (1 + u * u) - 2 * u       # lam * x_plus
    q = lambda x: 1 - x * x
    ids = {
     'loss formula': (lambda x, u, k: (lam(x,u) + q(x)*k*(1-u*u))**2 - (1 - q(x)*k)*(lam(x,u)**2 - q(x)*k*(1-u*u)**2)
                      - 4*q(x)*k*(1 - u*x)**2, (6, 6, 3)),
     'loss numerator': (lambda x, u, k: lam(x,u)*(1 - q(x)*k) + 2*q(x)*k*(1 - u*x) - lam(x,u) - q(x)*k*(1 - u*u), (4, 4, 2)),
     'variance update': (lambda x, u: lam(x,u)**2 - X(x,u)**2 - q(x)*(1 - u*u)**2, (4, 6)),
     'landing against -x': (lambda x, u: X(x,u) + x*lam(x,u) + 2*(u - x)*(1 - u*x), (3, 4)),
     'landing against x-2/u': (lambda x, u: u*X(x,u) - (u*x - 2)*lam(x,u) - 2*(1 - u*x)**2, (3, 4)),
     'drift of x^2': (lambda x, u: 4*u*x*q(x)*lam(x,u) + X(x,u)**2 - x*x*lam(x,u)**2 - 4*q(x)*(lam(x,u) - (1 - u*x)**2), (6, 6)),
     'squared jump': (lambda x, u: (X(x,u)**2 - x*x*lam(x,u)**2)**2 - 16*q(x)**2*u*u*(u - x)**2*(1 - u*x)**2, (12, 10)),
     'limit cost at landing z=2v-x': (lambda x, v: ((2*v - x)**2 - x*x)**2 - 16*v*v*(x - v)**2, (6, 6)),
    }
    ok = True
    for n, (f, d) in ids.items():
        r = vanishes(f, d); ok &= r
        print('  identity', n, 'holds' if r else 'FAILS')
    bad = vanishes(lambda x, u: u*X(x,u) - (u*x - 2)*lam(x,u) - (1 - u*x)**2, (3, 4))
    print('  negative control (wrong factor in one identity) rejected:', not bad)
    return ok and not bad

# ---------- claim 2: tail barriers, exactly ----------
def pmul(a, b):
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r
def upper_tail(c):
    """(1+r-r^2)(1-r+16 c r^2) - (1+3r^2) >= 0 on 0<=r<=1, by the sign of min coefficients after pulling out r^2."""
    d = pmul([Fr(1), Fr(1), Fr(-1)], [Fr(1), Fr(-1), 16 * Fr(c)])
    d = [v - w for v, w in zip(d, [1, 0, 3, 0, 0])]
    if d[0] or d[1]: return False
    # d = r^2 (d2 + d3 r + d4 r^2), concave when d4 <= 0, so its minimum on [0,1] is at an end
    return d[4] <= 0 and d[2] >= 0 and d[2] + d[3] + d[4] >= 0
def claim2():
    # lower barrier with 8c' = 1: X^4 w^2 - 2 w + 1/X^4 = (X^2 w - 1/X^2)^2, checked as a polynomial after times X^4
    low = vanishes(lambda x, w: x**8 * w * w - 2 * w * x**4 + 1 - (x**4 * w - 1)**2, (8, 2))
    # sqrt(1+4r) >= 1+2r-2r^2 on [0,1]: 1+4r-(1+2r-2r^2)^2 = 8r^3-4r^4
    sq = pmul([Fr(1), Fr(2), Fr(-2)], [Fr(1), Fr(2), Fr(-2)])
    root = [a - b for a, b in zip([1, 4, 0, 0, 0], sq)] == [0, 0, 0, 8, -4]
    upb = upper_tail(Fr(5, 16)); neg = upper_tail(Fr(4, 16))
    print('  lower barrier -ln(x)/2-1/(8x^4):', low, ' root bound:', root, ' upper barrier +5/(16x^8):', upb)
    print('  negative control (coefficient 4/16 in place of 5/16) rejected:', not neg)
    return low and root and upb and not neg

# ---------- claim 3: certified sub- and supersolution ----------
def tail_derivs(X):
    x = Fr(X)
    d1 = -1/(2*x) + 1/(2*x**5) - Fr(5, 2)/x**9
    d2 = 1/(2*x**2) - Fr(5, 2)/x**6 + Fr(45, 2)/x**10
    d3 = -1/x**3 + 15/x**7 - 225/x**11
    return d1, d2, d3, 4/x**4                     # |fourth derivative| <= 3/z^4+105/z^8+2475/z^12 <= 4/X^4 for z>=X>=8
def check_certificate(C, quiet=False, maxdepth=14):
    """Returns (W0_low, W0_high) as fractions, or None when some test fails."""
    X, m, S = C['X'], C['per_unit'], C['scale_bits']
    n = X * m; half = Fr(1, 2 * m)
    if X < 8 or X & (X - 1): return None                   # ln X = k ln 2 is used below
    if m < 1 or m & (m - 1): return None                   # every box centre and radius is then dyadic, so x and s below are exact
    if not (0 <= S <= P and 0 <= C['z_bits'] <= P): return None   # the shifts to 2^-P are exact
    Wi = [[int(v) for v in c] for c in C['W']]; Zi = [[int(v) for v in c] for c in C['z']]
    if len(Wi) != n or len(Zi) != n: return None
    # C^1 matching at every inner breakpoint, exact integers
    val = lambda c, s: sum(v * s**k for k, v in enumerate(c))
    dif = lambda c, s: sum(k * v * s**(k-1) for k, v in enumerate(c) if k)
    for j in range(n - 1):
        if val(Wi[j], 1) != val(Wi[j+1], -1) or dif(Wi[j], 1) != dif(Wi[j+1], -1): return None
    sh, zs = P - S, P - C['z_bits']
    W = [[Ball([v << sh]) for v in c] for c in Wi]
    dW = [[Ball([(k * v << sh) * 2 * m]) for k, v in enumerate(c) if k] for c in Wi]
    ddW = [[Ball([(k*(k-1) * v << sh) * 4 * m * m]) for k, v in enumerate(c) if k > 1] for c in Wi]
    Z = [[Ball([v << zs]) for v in c] for c in Zi]
    d1, d2, d3, d4 = tail_derivs(X)
    WX = Fr(val(Wi[-1], 1), 2**S); dWX = Fr(dif(Wi[-1], 1) * 2 * m, 2**S)
    jump = abs(d1 - dWX)
    res = grad = 0; conv = None; zmin = None; boxes = 0
    stack = [(Fr(2*j+1, 2*m) + s * half / 2, half / 2, j, 0) for j in range(n) for s in (-1, 1)]
    TOL = Fr(1, 10**15) * ONE
    while stack:
        xm, xh, j, depth = stack.pop()
        x = Ball([int(xm * ONE), int(xh * ONE)])          # dyadic, exact
        s = Ball([int((xm - Fr(2*j+1, 2*m)) / half * ONE), int(xh / half * ONE)])
        w, dw, ddw, z = horner(W[j], s), horner(dW[j], s), horner(ddW[j], s), horner(Z[j], s)
        if (z - x).low() <= 0: return None                # landing point is above x
        lo, hi = z.low(), z.high()
        if lo < ONE or hi >= (X + 1) * ONE: return None    # 1 <= zhat, and zhat close to X at most
        p = z * z - x * x
        base = (x + z) * dw - w + p * p * const(Fr(1, 16)) + const(1)
        gbase = dw + z * p * const(Fr(1, 4))
        j0, j1 = lo * m >> P, hi * m >> P
        r = g = 0
        for i in range(j0, min(j1, n - 1) + 1):
            t = (z - const(Fr(2*i+1, 2*m))) * const(2 * m)
            r = max(r, (base + horner(W[i], t)).sup()); g = max(g, (gbase + horner(dW[i], t)).sup())
        if j1 >= n:                                        # beyond X: Taylor formula of the tail at X
            t = z - const(X); D = max(hi - X * ONE, 0); D = Fr(D, ONE)
            if lo < X * ONE: D = max(D, Fr(X * ONE - lo, ONE))
            a = horner([const(WX), const(d1), const(d2/2), const(d3/6)], t)
            b = horner([const(d1), const(d2), const(d3/2)], t)
            r = max(r, (base + a).sup() + int(D**4 * d4 / 24 * ONE) + 1)
            g = max(g, (gbase + b).sup() + int(D**3 * d4 / 6 * ONE) + 1)
        if (j1 > j0 or r > TOL or g > TOL) and max(r, g) > TOL and depth < maxdepth:
            stack += [(xm - xh/2, xh/2, j, depth + 1), (xm + xh/2, xh/2, j, depth + 1)]; continue
        boxes += 1
        res, grad = max(res, r), max(grad, g)
        c = ddw.low(); conv = c if conv is None else min(conv, c)
        zmin = lo if zmin is None else min(zmin, lo)
    res, grad, conv = Fr(res, ONE), Fr(grad, ONE), Fr(conv, ONE)
    e2 = max(Fr(0), -conv); G = grad + jump; c = 2 * res + G
    # proof.md, Lemma 9 needs: zhat >= 1 and 1/64 - res - G zhat - e2 zhat^2/2 > 0 while x < zhat/2, there zhat <= 4
    if e2 > Fr(1, 10**6) or Fr(1, 64) - res - 4 * G - 8 * e2 <= 0: return None
    # zhat <= x + 2 is checked here on every piece, so x < zhat/2 gives zhat < 4
    for j in range(n):
        q = horner(Z[j], Ball([0, ONE])) - Ball([int(Fr(2*j+1, 2*m) * ONE), int(half * ONE)])
        if q.high() > 2 * ONE: return None
    l2 = ln2(); k = X.bit_length() - 1                     # ln X = k ln 2
    TX = [-Fr(k, 2) * l - Fr(1, 8 * X**4) + Fr(5, 16 * X**8) for l in (l2[1], l2[0])]
    tau = max(abs(WX - TX[0]), abs(WX - TX[1])); gap = Fr(5, 16 * X**8)
    W0 = Fr(val(Wi[0], -1), 2**S)
    if not quiet:
        f = lambda q: '%.3e' % float(q)
        print('  boxes', boxes, ' residual <=', f(res), ' slope <=', f(grad), ' jump at X', f(jump), ' min second derivative >=', f(conv),
              '\n  slack rate c <=', f(c), ' offset at X <=', f(tau), ' tail gap', f(gap), ' min zhat >=', round(zmin/ONE, 6))
    return W0 - gap - tau - c * X, W0 + tau + c * X

PRINT_W = (Fr('0.3794259881068'), Fr('0.3794259881073'))
PRINT_R = (Fr('0.95692176912'), Fr('0.95692176913'))
def claim3():
    C = json.load(open(os.path.join(HERE, 'certificate.json')))
    b = check_certificate(C)
    if b is None: print('  certificate rejected'); return False
    R = exp_bounds(8 * b[0] - 1, 8 * b[1] - 1); R = R[0] / 8, R[1] / 8
    print('  W(0) in [%.16f, %.16f] (floats, for display)' % (b[0], b[1]))
    print('  R    in [%.16f, %.16f] (floats, for display)' % R)
    print('  printed: W(0) in [%s, %s], R in [%s, %s]' % ('0.3794259881068', '0.3794259881073', '0.95692176912', '0.95692176913'))
    ok = PRINT_W[0] <= b[0] and b[1] <= PRINT_W[1] and PRINT_R[0] <= R[0] and R[1] <= PRINT_R[1]
    # negative controls: shift one piece, and disturb one coefficient by 1e-7
    D = copy.deepcopy(C); D['W'][5][0] = str(int(D['W'][5][0]) + 1)
    n1 = check_certificate(D, True) is None
    D = copy.deepcopy(C); D['per_unit'] = 3; D['W'] = D['W'][:3*C['X']]; D['z'] = D['z'][:3*C['X']]
    n3 = check_certificate(D, True) is None
    D = copy.deepcopy(C); d = 2**C['scale_bits'] // 10**4      # add 1e-4 (1-t^2)^2 on one piece, still C^1
    for k, s in ((0, 1), (2, -2), (4, 1)): D['W'][9][k] = str(int(D['W'][9][k]) + s * d)
    b2 = check_certificate(D, True, 1)
    b2 = b2 is None or b2[1] - b2[0] > 1000 * (PRINT_W[1] - PRINT_W[0])
    print('  negative controls rejected: broken matching', n1, ', disturbed piece', b2, ', piece length not dyadic', n3)
    return ok and n1 and b2 and n3
def ball_selftest():
    """Enclosure test: products and compositions against exact fractions at random points."""
    import random
    rnd = random.Random(7)
    for _ in range(300):
        a = [Fr(rnd.randint(-10**6, 10**6), 10**rnd.randint(3, 9)) for _ in range(rnd.randint(1, 25))]
        b = [Fr(rnd.randint(-10**6, 10**6), 10**rnd.randint(3, 9)) for _ in range(rnd.randint(1, 25))]
        mk = lambda c: Ball([int(v * ONE) for v in c], len(c))
        A = mk(a); pr = A * mk(b); t = Fr(rnd.randint(-1000, 1000), 1000)
        ev = lambda c: sum(v * t**k for k, v in enumerate(c))
        if abs(ev(a) * ev(b) - Fr(1, ONE) * ev(pr.c)) > Fr(pr.e, ONE): return False
        if not pr.low() <= ev(a) * ev(b) * ONE <= pr.high(): return False
    lo, hi = ln2(); e = exp_bounds(lo, hi)
    return e[0] <= 2 <= e[1] and hi - lo < Fr(1, 10**50) and e[1] - e[0] < Fr(1, 10**40)

# ---------- claim 4: floating-point test of the explicit policy in the original model ----------
def policy_values(C, eps, M, scale=1.0, n=6000, T=1.0):
    """Policy: u = 1/(eps zhat-law) until |x| >= M eps, then u = 1/x. Uses the exact jump map, intensity and loss.
    |x| solves a one-dimensional problem. The loss and tail energy also depend on time. Here time is replaced by the value with
    1-exp(-4t) = x^2, which holds in the mean up to the loss, an approximation that is good for small eps. Returns J and b."""
    import numpy as np
    m = C['per_unit']; h = M / n; y = np.arange(n + 1) * h
    j = np.minimum((y * m).astype(int), C['X'] * m - 1); t = (y - (2*j + 1) / (2*m)) * 2 * m
    Zc = np.array([[int(v) / 2**C['z_bits'] for v in c] for c in C['z']]); z = np.zeros(n + 1)
    for k in range(Zc.shape[1] - 1, -1, -1): z = z * t + Zc[j, k]
    v = eps * (y + (z - y) / 2 * scale); x = eps * y; u = 1 / v; q = 1 - x*x
    lam = 1 + u*u - 2*u*x; land = np.abs((x * (1 + u*u) - 2*u) / lam) / eps
    A2 = 1 - np.exp(-4*T); A = A2**.5; mu = A**3 * np.exp(4*T) / eps**4
    tau = np.exp(-4*T) / q; a = q * tau; c = 1 - u*u; V = np.sqrt(1 - a)
    loss = 2*a*(1 - u*x)**2 / (V * (lam + a*c + V*np.sqrt(lam**2 - a*c*c)))
    tail = lambda s: .25 * np.log((np.exp(4*T) * (1 - s*s) - 1 + s*s) / (s*s))
    out = []; k = eps / (2*u*q)                                # dt per unit of |x|/eps
    for cost, end in ((mu * loss, lambda s: 0.0), (u*u, tail)):
        F = np.empty(n + 1); F[n] = end(M * eps); D = np.empty(n + 1)
        def rate(i, f):
            l = land[i]
            if l >= M: g = end(l * eps)
            else:
                p = min(int(l / h), n - 1); s = l / h - p
                g = (f if p == i else F[p]) * (1 - s) + F[p + 1] * s
            return -(lam[i] * (g - f) + cost[i]) * k[i]
        D[n] = rate(n, F[n])
        for i in range(n - 1, -1, -1):
            f = F[i+1] - h * D[i+1]
            for _ in range(4): f = F[i+1] - h * (D[i+1] + rate(i, f)) / 2
            F[i] = f; D[i] = rate(i, f)
        out.append(F[0])

    base = .25 * np.log(np.exp(4*T) - 1) - .5 * np.log(eps)
    return out[0], out[1] - base
def likelihood_run(C, eps, M, N, seed):
    """Monte Carlo from the two likelihoods: the sign H is drawn, clicks have intensity (H-u)^2, and the posterior mean is
    recomputed from the two log likelihoods. The loss of Lemma 1 is integrated at the true time of each path (16 Gauss nodes per
    segment), with no time proxy. Returns mean and standard error of energy, posterior check and J."""
    import numpy as np
    rng = np.random.default_rng(seed); m = C['per_unit']; n = 20000; h = M / n; y = np.arange(n + 1) * h
    j = np.minimum((y * m).astype(int), C['X'] * m - 1); t = (y - (2*j + 1) / (2*m)) * 2 * m
    Zc = np.array([[int(v) / 2**C['z_bits'] for v in c] for c in C['z']]); z = np.zeros(n + 1)
    for k in range(Zc.shape[1] - 1, -1, -1): z = z * t + Zc[j, k]
    x = eps * y; u = 2 / (eps * (y + z)); dt = eps / (2*u*(1 - x*x))
    cum = lambda f: np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * h)])
    Tm, En, same, opp = cum(dt), cum(u*u*dt), cum((1-u)**2*dt), cum((1+u)**2*dt)
    Lr = cum(4*u*dt)                                              # growth of the log likelihood ratio without clicks
    H = rng.choice([-1, 1], N); sgn = np.ones(N, int); r = np.zeros(N); llr = np.zeros(N); T = np.zeros(N); E = np.zeros(N)
    act = np.arange(N); Js = np.zeros(N); gx, gw = np.polynomial.legendre.leggauss(16); mu = (1 - np.exp(-4))**1.5 * np.exp(4) / eps**4
    while act.size:
        s = sgn[act]; ag = s == H[act]; r0 = r[act]
        L0 = np.where(ag, np.interp(r0, y, same), np.interp(r0, y, opp)) + rng.exponential(size=act.size)
        r1 = np.where(ag, np.interp(L0, same, y, right=M), np.interp(L0, opp, y, right=M))
        for g0, w0 in zip(gx, gw):
            yy = r0 + (r1 - r0) * (1 + g0) / 2; xx = eps * yy; uu = np.interp(yy, y, u); q = 1 - xx*xx
            tau = np.exp(-4 * (1 - T[act] - np.interp(yy, y, Tm) + np.interp(r0, y, Tm))); a = q * tau; c = 1 - uu*uu
            la = 1 + uu*uu - 2*uu*xx; V = np.sqrt(1 - a)
            Js[act] += mu * w0 * (r1 - r0) / 2 * eps / (2*uu*q) * 2*a*(1 - uu*xx)**2 / (V * (la + a*c + V*np.sqrt(la**2 - a*c*c)))
        T[act] += np.interp(r1, y, Tm) - np.interp(r0, y, Tm); E[act] += np.interp(r1, y, En) - np.interp(r0, y, En)
        llr[act] += s * (np.interp(r1, y, Lr) - np.interp(r0, y, Lr))
        click = L0 < np.where(ag, same[-1], opp[-1])
        ur = s * np.interp(r1, y, u)
        llr[act] += np.where(click, 2 * np.log(np.abs((1 - ur) / (1 + ur))), 0)
        xx = np.tanh(llr[act] / 2); sgn[act] = np.where(xx >= 0, 1, -1); r[act] = np.abs(xx) / eps
        act = act[click & (r[act] < M)]
    xx = np.tanh(llr / 2); E += .25 * np.log((np.exp(4 * (1 - T)) - 1 + xx*xx) / xx**2)
    cal = (H - xx) * xx / eps                                     # calibration: E[(H-x) x] = 0
    return E.mean(), E.std() / N**.5, cal.mean(), cal.std() / N**.5, Js.mean(), Js.std() / N**.5
def claim4():
    import numpy as np
    C = json.load(open(os.path.join(HERE, 'certificate.json')))
    Rinf = float(sum(PRINT_R) / 2); W0 = float(sum(PRINT_W) / 2); ok = True
    print('  one-dimensional values with the time proxy 1-exp(-4t) = x^2:')
    print('  eps     J          b          R = J exp(8b)')
    for eps in (0.05, 0.03, 0.01, 0.003):
        J, b = policy_values(C, eps, 12.0); R = J * np.exp(8 * b)
        print('  %-6g %.7f  %.7f  %.6f' % (eps, J, b, R))
    ok &= abs(J - .125) < 1e-4 and abs(R - Rinf) < 1e-4 and abs(J + b - W0) < 1e-4
    for T in (0.25, 2.0):
        J2, b2 = policy_values(C, .003, 12.0, T=T); R2 = J2 * np.exp(8 * b2); ok &= abs(R2 - Rinf) < 3e-4
        print('  0.003  %.7f  %.7f  %.6f  (horizon T = %g in place of 1)' % (J2, b2, R2, T))
    J, b = policy_values(C, .003, 12.0, scale=.5); bad = J * np.exp(8 * b)
    print('  negative control (half of the offset v-x): R = %.4f, clearly larger: %s' % (bad, bad > Rinf + .05))
    ok &= bad > Rinf + .05
    eps = .03; J, b = policy_values(C, eps, 12.0)
    e, se, c, sc, jm, sj = likelihood_run(C, eps, 12.0, 1000000, 5)
    ref = b + .25 * np.log(np.exp(4) - 1) - .5 * np.log(eps)
    print('  both likelihoods, eps=0.03: energy %.5f +- %.5f against %.5f, calibration %.5f +- %.5f' % (e, se, ref, c, sc))
    print('  same paths, loss at the true time: J %.5f +- %.5f against %.5f from the table above (time proxy)' % (jm, sj, J))
    return bool(ok and abs(e - ref) < 5 * se + 1e-3 and abs(c) < 5 * sc and abs(jm - J) < 5 * sj + 1e-3)

def main():
    done = []
    st = ball_selftest(); print('ball arithmetic self-test:', st)
    for k, (f, what) in enumerate((
        (claim1, 'the algebraic identities behind the limit theorem hold exactly (the limit itself is proved in proof.md, Theorem 1)'),
        (claim2, 'the polynomial inequalities behind the tail bounds of W for x>=1 hold exactly (the rest of the proof is in proof.md, Lemmas 4 and 5)'),
        (claim3, 'the certificate is a sub- and supersolution up to the stated slack, 0.3794259881068<=W(0)<=0.3794259881073, 0.95692176912<=R<=0.95692176913'),
        (claim4, 'floating-point test: for the explicit policy J is near 1/8 and R near 0.956922 (table with a time proxy), and a likelihood simulation at eps=0.03 without the proxy agrees in energy and J (the limit is proved in proof.md)')), 1):
        ok = bool(f()) and st; done.append(ok)
        print('CLAIM %d: %s  %s' % (k, 'PASS' if ok else 'FAIL', what), flush=True)
    sys.exit(0 if all(done) else 1)
if __name__ == '__main__': main()
