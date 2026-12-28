#!/usr/bin/env python3
"""Checker for: C(R) = B(R) for every R > 1 (two exit rates on a driven Markov ring).

Run from inside this folder: python3 -I verify.py
Needs numpy and sympy. The certificate certificate.json holds one subdivision tree per polynomial statement.
All polynomial signs are decided with integer Bernstein coefficients. Floats occur only in the tests called "numeric".
"""
import json, os, sys, time
from fractions import Fraction as Fr
from math import comb, lcm, pi
import numpy as np
import sympy as sp

R = sp.Rational
b, q, th, U, H, p, t, r, s, y, z = sp.symbols('b q th U H p t r s y z')
ep = th - 1

# ---------------------------------------------------------------- exact Bernstein tools
def arr(expr, vs):
    P = sp.Poly(sp.expand(expr), *vs)
    a = np.full([P.degree(v) + 1 for v in vs], Fr(0), dtype=object)
    for m, c in P.terms():
        a[m] = Fr(int(c.p), int(c.q))
    return a

def bernstein(a, box):
    """integer Bernstein coefficients (up to one positive factor) of the polynomial with power coefficients a on box"""
    for ax, (lo, hi) in enumerate(box):
        n = a.shape[ax] - 1
        w = hi - lo
        M = np.array([[sum((Fr(comb(i, j), comb(n, j)) * w**j * comb(k, j) * lo**(k - j)
                            for j in range(min(i, k) + 1)), Fr(0)) for k in range(n + 1)]
                      for i in range(n + 1)], dtype=object).reshape(n + 1, n + 1)
        a = np.moveaxis(np.tensordot(M, a, axes=(1, ax)), 0, ax)
    L = 1
    for x in a.flat:
        L = lcm(L, x.denominator)
    return np.array([int(x * L) for x in a.flat], dtype=object).reshape(a.shape)

def halve(a, ax):
    """de Casteljau at the midpoint of axis ax (both halves multiplied by 2^n)"""
    a = np.moveaxis(a, ax, 0)
    n = a.shape[0] - 1
    c, lo, hi = a, [a[0] * 2**n], [a[n] * 2**n]
    for k in range(1, n + 1):
        c = c[:-1] + c[1:]
        lo.append(c[0] * 2**(n - k))
        hi.append(c[-1] * 2**(n - k))
    return (np.moveaxis(np.array(lo, dtype=object), 0, ax), np.moveaxis(np.array(hi[::-1], dtype=object), 0, ax))

def nonneg(T):
    return min(T.flat) >= 0

def replay(stmt, tree):
    """walk the stored tree. Digits split an axis, letters name the alternative that holds on the leaf, '-' is a skipped leaf"""
    box = [(Fr(l), Fr(h)) for l, h in stmt['box']]
    polys = stmt['polys']
    stack = [(box, [bernstein(a, box) for a in polys])]
    leaves = 0
    for ch in tree:
        if not stack:
            return False, leaves
        B, T = stack.pop()
        if ch.isdigit():
            ax = int(ch)
            lo, hi = B[ax]
            S = [halve(x, ax) for x in T]
            B1, B2 = list(B), list(B)
            B1[ax], B2[ax] = (lo, (lo + hi) / 2), ((lo + hi) / 2, hi)
            stack.append((B2, [x[1] for x in S]))
            stack.append((B1, [x[0] for x in S]))
        elif ch == '-':
            if not stmt['skip'](B):
                return False, leaves
        else:
            leaves += 1
            if ord(ch) - 97 >= len(stmt['alts']):
                return False, leaves
            if not all(nonneg(T[i]) for i in stmt['alts'][ord(ch) - 97]):
                return False, leaves
    return not stack, leaves

# ---------------------------------------------------------------- the function F and its pieces
def hpot(case, x):
    """the potential for 0 < x <= 1. For x > 1 the value at 1 is used"""
    if case == 'A':
        return R(3, 2) * q - R(9, 2) * x * (1 - x)
    return R(3, 2) * b * (1 - b) + R(3, 2) * (1 + b) * (x - 1) + R(9, 2) * (x - b) * (x - 1)

def kappa(case):
    return 3 * (1 - q) if case == 'A' else 3 * (1 - b + b * b)

def F(pp, tt, A, kap, hp, ht):
    u, hm = (pp + tt) / 2, 2 * pp * tt / (pp + tt)
    W = (tt * hp + pp * ht) / (pp + tt)
    return 4 * u**3 - (6 * A + kap) * u + 3 * A**2 / hm - u * W + A * W / hm - (hp - ht)**2 / (24 * (pp + tt))

def clear(x, den):
    P = sp.cancel(sp.together(x * den))
    if not sp.denom(P).is_number:
        raise ValueError('denominator left')
    return sp.expand(P)

def form(N, v, v0):
    """write N = a u^2 + 2 c u e + d e^2 with u = v - v0, e = th - 1. Return a, d, a d - c^2"""
    u, e = sp.symbols('u_ e_')
    P = sp.Poly(sp.expand(N.subs({v: v0 + u, th: 1 + e}, simultaneous=True)), u, e)
    a = c = d = sp.Integer(0)
    for (i, j), k in P.terms():
        if i + j < 2:
            raise ValueError('no double zero')
        if i >= 2:
            a += k * u**(i - 2) * e**j
        elif i == 1:
            c += k * e**(j - 1) / 2
        else:
            d += k * e**(j - 2)
    a, c, d = [sp.expand(sp.sympify(x).subs({u: v - v0, e: th - 1}, simultaneous=True)) for x in (a, c, d)]
    return [a, d, sp.expand(a * d - c * c)]

def pieces(case, a2):
    kap, A = kappa(case), th * a2
    FI = F(p, t, A, kap, hpot(case, p), hpot(case, t))
    M = F(p, t, A, kap, hpot(case, p), hpot(case, sp.Integer(1)))
    al = hpot(case, sp.Integer(0))
    be = sp.diff(hpot(case, p), p).subs(p, 0)
    Y = sp.expand(-be * U - R(9, 2) * U**2 + (be + 9 * U)**2 / 12)
    X = sp.expand(3 * A**2 + A * al)
    base = 4 * U**3 - (6 * A + kap + al - R(9, 2) * A) * U + A * be - U * (be + 9 * U)**2 / 12
    diff = FI - (base + Y * H + X / H).subs(H, 2 * p * t / (p + t)).subs(U, (p + t) / 2)
    ident = sp.expand(sp.numer(sp.together(diff))) == 0
    h1 = hpot(case, sp.Integer(1))
    E2 = (hpot(case, p) - h1)**2 / (12 * (1 + p)**3)
    ftt = 3 * (p + t) + (3 * A**2 + h1 * A) / t**3 - (hpot(case, p) - h1)**2 / (12 * (p + t)**3)
    ident = ident and sp.expand(sp.numer(sp.together(sp.diff(M, t, 2) - ftt))) == 0
    return dict(m1=3 * p + 3 - E2, m2=3 * p + R(499, 100) - E2, N0=sp.expand(base * U + Y * U * U + X), Y=Y, X=X, F1=sp.cancel(FI.subs(t, 1)), M=M, Mt=sp.diff(M, t),
                kap=kap, h1=sp.expand(hpot(case, sp.Integer(1))), ident=ident, FI=FI)

def statements(shift_slow=0, shift_fast=0):
    """All polynomial statements. The shifts are used by the negative controls only (they strengthen the claim)."""
    out, ids = [], []
    half, one = Fr(1, 2), Fr(1)
    def add(name, group, vs, box, alts, skip=lambda B: False):
        polys, idx = [], []
        for al in alts:
            idx.append(list(range(len(polys), len(polys) + len(al))))
            polys += [arr(x, vs) for x in al]
        out.append(dict(name=name, group=group, box=box, polys=polys, alts=idx, skip=skip))
    def inside(Z):
        return lambda B: all(l >= zl and h <= zh for (l, h), (zl, zh) in zip(B, Z))
    # ---- case A, slow site
    D = pieces('A', 1)
    ids.append(D['ident'])
    m1, m2 = D['m1'], D['m2']
    tgt = 1 - D['kap'] + D['h1'] * ep + ep**2 / 4 + shift_slow
    L = sp.expand(D['X'] - U**2 * D['Y'])
    N = sp.expand(D['N0'] - U * tgt)
    for q0 in (R(0), R(1, 4)):
        S = lambda x: sp.sympify(x).subs(q, q0)
        n, l = sp.expand(S(N)), sp.expand(S(L))
        g = sp.expand(n * S(U**2 * D['Y'] + 3 * D['X']) - l**2)
        Z = [(Fr(7, 8), one), (Fr(63, 64), Fr(9, 8))]
        if not shift_slow:
            add('A1 corner q=%s' % q0, 'slow', (U, th), Z, [form(n, U, 1) + [l]])
        add('A1 q=%s' % q0, 'slow', (U, th), [(0, 1), (0, Fr(9, 4))], [[n, l], [g]], inside(Z))
        F1, d1 = sp.cancel(S(D['F1']) - S(tgt)), sp.cancel(S(D['Mt']).subs(t, 1))
        nf, nd = clear(F1, p * (1 + p)), clear(d1, (1 + p)**2)
        add('A2 low q=%s' % q0, 'slow', (p, th), [(0, 1), (0, Fr(9, 10))],
            [[nf, nd], [clear(2 * m1 * F1 - d1**2, p * (1 + p)**4)]])
        K = clear(2 * m2 * F1 - d1**2, p * (1 + p)**4)
        Z = [(Fr(15, 16), one), (Fr(39, 40), one)]
        if not shift_slow:
            add('A2 corner q=%s' % q0, 'slow', (p, th), Z, [form(K, p, 1)])
        add('A2 mid q=%s' % q0, 'slow', (p, th), [(0, 1), (Fr(9, 10), 1)], [[nf, nd], [K]], inside(Z))
        T0 = 1 + R(3, 5) * ep
        F1, d1 = sp.together(S(D['M']).subs(t, T0) - S(tgt)), sp.together(S(D['Mt']).subs(t, T0))
        add('A2 high q=%s' % q0, 'slow', (p, th), [(0, 1), (1, Fr(9, 4))],
            [[clear(2 * m2 * F1 - d1**2, p * (p + T0)**4 * T0**4 * (1 + p)**3)]])
        P = sp.expand(S(4 * U**4 - (6 * th + D['kap'] + D['h1']) * U**2 + 3 * th**2 + th * D['h1'] - U * tgt))
        Z = [(one, Fr(5, 4)), (one, Fr(37, 32))]
        if not shift_slow:
            add('A3 corner q=%s' % q0, 'slow', (U, th), Z, [form(P, U, 1)])
        add('A3 q=%s' % q0, 'slow', (U, th), [(1, 2), (1, Fr(9, 4))], [[P]], inside(Z))
    # ---- case A, fast site, p = q r
    D = pieces('A', q)
    ids.append(D['ident'])
    m1, m2 = D['m1'], D['m2']
    tgt = -1 - D['h1'] * ep - q * ep**2 + shift_fast * q
    F1, d1 = sp.cancel((D['F1'] - tgt).subs(p, q * r)), sp.cancel(D['Mt'].subs(t, 1).subs(p, q * r))
    K = clear(sp.cancel(2 * m1.subs(p, q * r) * F1 - d1**2) / q, r * (1 + q * r)**4)
    add('A5', 'fast', (r, q, th), [(0, 2), (0, Fr(1, 4)), (0, Fr(9, 4))], [[clear(d1 / q, (1 + q * r)**2)], [K]])
    # ---- case B, slow site
    cc, Bb = (7 - 6 * b) / 16, (half, one)
    D = pieces('B', 1)
    ids.append(D['ident'])
    m1, m2 = D['m1'], D['m2']
    tgt = 1 - D['kap'] + D['h1'] * ep + cc * ep**2 + shift_slow
    L = sp.expand(D['X'] - U**2 * D['Y'])
    N = sp.expand(D['N0'] - U * tgt)
    Z = [Bb, (Fr(7, 8), one), (Fr(15, 16), one)]
    if not shift_slow:
        add('B1 corner', 'slow', (b, U, th), Z, [form(N, U, 1) + [L]])
    add('B1', 'slow', (b, U, th), [Bb, (0, 1), (0, 1)],
        [[N, L], [sp.expand(N * (U**2 * D['Y'] + 3 * D['X']) - L**2)]], inside(Z))
    F1, d1 = sp.cancel(D['F1'] - tgt), sp.cancel(D['Mt'].subs(t, 1))
    nf, nd = clear(F1, p * (1 + p)), clear(d1, (1 + p)**2)
    add('B2 low', 'slow', (b, p, th), [Bb, (0, 1), (0, Fr(9, 10))],
        [[nf, nd], [clear(2 * m1 * F1 - d1**2, p * (1 + p)**4)]])
    K = clear(2 * m2 * F1 - d1**2, p * (1 + p)**4)
    Z = [Bb, (Fr(15, 16), one), (Fr(39, 40), one)]
    if not shift_slow:
        add('B2 corner', 'slow', (b, p, th), Z, [form(K, p, 1)])
    add('B2 mid', 'slow', (b, p, th), [Bb, (0, 1), (Fr(9, 10), 1)], [[nf, nd], [K]], inside(Z))
    # ---- case B, fast site
    D = pieces('B', b * b)
    ids.append(D['ident'])
    m1, m2 = D['m1'], D['m2']
    tgt = b**3 - D['kap'] * b - D['h1'] * ep - cc * ep**2 + shift_fast
    L = sp.expand(D['X'] - U**2 * D['Y'])
    N = sp.expand(D['N0'] - U * tgt)
    S = U**2 * D['Y'] + 3 * D['X']
    alts = [] if shift_fast else [form(N, U, b) + [L], form(sp.expand(N * S - (L - R(9, 4) * b**2 * (2 * b - 1))**2), U, b)]
    add('B4', 'fast', (b, U, th), [Bb, (0, 1), (0, 1)], alts + [[N, L], [sp.expand(N * S - L**2)]])
    F1, d1 = sp.cancel(D['F1'] - tgt), sp.cancel(D['Mt'].subs(t, 1))
    g = p * (1 + p)**4
    K, K1, nd = clear(2 * m1 * F1 - d1**2, g), clear(2 * m1 * F1 - d1.subs(th, 1)**2, g), clear(d1, (1 + p)**2)
    add('B5 b<=4/5', 'fast', (b, p, th), [(half, Fr(4, 5)), (0, 1), (0, 1)], [[nd], [K]])
    be = z
    d0 = sp.expand(nd.subs(th, 1).subs({p: 1 - 2 * be * s, b: 1 - be}, simultaneous=True))
    add('B5 cone', 'fast', (be, s), [(0, Fr(1, 5)), (0, 1)], [[sp.expand(sp.cancel(d0 / be))]])
    c = lambda x: sp.expand(x.subs({b: 1 - y * s, p: 1 - y}, simultaneous=True))
    K, K1, nd = c(K), c(K1), c(nd)
    alts = [] if shift_fast else [form(K1, y, 0), form(K, y, 0)]
    add('B5 b>=4/5', 'fast', (y, s, th), [(0, 1), (0, half), (0, 1)], [[nd]] + alts + [[K1], [K]],
        lambda B: B[0][0] * B[1][0] >= Fr(1, 5))
    # ---- steps that the proof does by hand, certified as well (labels start with H)
    if not (shift_slow or shift_fast):
        x = z
        nu, hq = U - R(1, 2), Fr(1, 4)
        DA, DB = pieces('A', q), pieces('B', b * b)
        add('H A4 final square', 'fast', (U, q, th), [(0, 1), (0, hq), (0, Fr(9, 4))],
            [form(nu**2 * (4 - R(11, 4) * U) - R(3, 2) * q * ep * nu + (R(1, 4) - R(3, 4) * q) * ep**2, U, R(1, 2))])
        nd = clear(sp.cancel(DA['Mt'].subs(t, 1)), (1 + p)**2)
        add('H A5 p>=2q', 'fast', (x, q, th), [(0, 1), (0, hq), (0, Fr(9, 4))], [[sp.expand(nd.subs(p, 2 * q + (1 - 2 * q) * x))]])
        G1 = lambda case, A, u: u**2 * (12 * u**2 - 6 * A - kappa(case) - hpot(case, sp.Integer(1))) - 3 * A**2 - hpot(case, sp.Integer(1)) * A
        add('H G1 slow A', 'slow', (q, th), [(0, hq), (0, 1)], [[G1('A', th, 1)]])
        add('H G1 slow B', 'slow', (b, th), [Bb, (0, 1)], [[G1('B', th, 1)]])
        add('H G1 fast A', 'fast', (q, th), [(0, hq), (0, Fr(9, 4))], [[G1('A', th * q, 1)]])
        add('H G1 fast B', 'fast', (b, th), [Bb, (0, 1)], [[G1('B', th * b * b, 1)]])
        add('H G2 slow A', 'slow', (q, th), [(0, hq), (1, Fr(9, 4))], [[G1('A', th, 2)]])
        for case, D0, vs, bx in (('A', DA, (p,), [(0, 1)]), ('B', DB, (b, p), [Bb, (0, 1)])):
            add('H curvature %s' % case, 'slow', vs, bx, [[clear(D0['m1'] - 3 * p - 2, 12 * (1 + p)**3)]])
        add('H Y and alpha0 A', 'slow', (U, q), [(0, 1), (0, hq)], [[DA['Y'] - 1, hpot('A', sp.Integer(0))]])
        add('H Y and alpha0 B', 'slow', (b, U), [Bb, (0, 1)], [[DB['Y'] - 1, hpot('B', sp.Integer(0))]])
    return out, ids

# ---------------------------------------------------------------- numeric helpers (floats)
def params(bb):
    if bb <= .5:
        return .75, 3 * (1 - bb**2), 16 * (1 - bb**2) / 9
    return (1 + bb) / 2, 3 * (1 - bb + bb**2), 4 * (1 + bb**3) / (1 + bb)**3

def hnum(bb, x):
    x = np.minimum(x, 1.)
    return 1.5 * bb**2 - 4.5 * x * (1 - x) if bb <= .5 else 1.5 * bb * (1 - bb) + 1.5 * (1 + bb) * (x - 1) + 4.5 * (x - bb) * (x - 1)

def site_gaps(bb, theta, pp, tt):
    """F minus its claimed lower bound for the slow and for the fast site"""
    _, kap, _ = params(bb)
    e, h1 = theta - 1, hnum(bb, 1.)
    cc = .25 if bb <= .5 else (7 - 6 * bb) / 16
    mb = -1. if bb <= .5 else bb**3 - kap * bb
    f = lambda A: F(pp, tt, A, kap, hnum(bb, pp), hnum(bb, tt))
    return f(theta) - (1 - kap + h1 * e + cc * e * e), f(theta * bb**2) - (mb - h1 * e - cc * e * e)

def cell_cost(tw, a2):
    """cost of a cyclic cell with edge widths tw and squared inverse root rates a2 (site i between edges i-1 and i)"""
    tw = tw / tw.mean()
    pr = np.roll(tw, 1)
    u, e = (tw + pr) / 2, a2 * (tw + pr) / (2 * tw * pr)
    D = e / e.mean()
    zz = np.cumsum(u - D)
    zz -= (tw * zz).mean() / tw.mean()
    return (tw**3 + 12 * tw * zz**2).mean(), tw, zz, 1 / e.mean()

def run_cell(bb, k):
    """k slow sites then k fast sites (k even), the widths of the upper bound"""
    v = max(bb, .5)
    P = v + np.sqrt(max(v * v - bb * bb, 0))
    T = bb * bb / P
    c0 = (P - T + np.sqrt((P - T)**2 + 8 * (1 + bb * bb))) / 4
    w = [1.] * (k - 1) + [c0] + [T if i % 2 == 0 else P for i in range(k - 1)] + [c0]
    return np.array(w), np.array([1.] * k + [bb * bb] * k)

def lift(tw, a2, ell):
    """solve for exact angles by Newton, return the rates of one cell and d, Q"""
    _, tw, zz, C0 = cell_cost(tw, a2)
    m = len(tw)
    sv = 2 * pi / (m * ell)
    def rates(x):
        zv, C, Q = x[:m], x[m], x[m + 1]
        Lo, Up = sv * (zv - tw / 2), sv * (zv + tw / 2)
        Lm, Um = np.roll(Lo, 1), np.roll(Up, 1)
        d = C * sv * sv / 2
        kp = d * np.cos(Up) * (np.cos(Um) + Q * np.sin(Um)) / (np.sin(sv * tw) * np.sin(Um - Lo))
        km = d * np.cos(Lm) * (np.cos(Lo) + Q * np.sin(Lo)) / (np.sin(sv * np.roll(tw, 1)) * np.sin(Um - Lo))
        return kp, km, Lo, Up, d, Q
    def eqs(x):
        kp, km, Lo, Up, d, Q = rates(x)
        return np.r_[(kp + km) * a2 - 1, np.log(np.cos(Lo) / np.cos(Up)).sum() / sv**2,
                     np.log((1 + Q * np.tan(Up)) / (1 + Q * np.tan(Lo))).sum() / (m * sv) - 1]
    x = np.r_[zz, C0, 1.]
    for _ in range(30):
        f0 = eqs(x)
        J = np.array([(eqs(x + 1e-6 * v) - eqs(x - 1e-6 * v)) / 2e-6 for v in np.eye(m + 2)]).T
        dx = np.linalg.solve(J, f0)
        x = x - dx
        if abs(dx).max() < 1e-13:
            break
    kp, km, _, _, d, Q = rates(x)
    return kp, km, d, Q, sv

def generator_quality(kp, km):
    n = len(kp)
    G = np.zeros((n, n))
    i = np.arange(n)
    G[i, (i + 1) % n] += kp
    G[i, (i - 1) % n] += km
    G[i, i] -= kp + km
    ev = np.linalg.eigvals(G)
    ev = ev[np.abs(ev.imag) > 1e-9]
    return (np.abs(ev.imag) / -ev.real).max()

def section_one_error(rng, n=8):
    """random generator with affinity 2 pi: recover the angles from an eigenvector and test (3) and (4) of the proof"""
    r0 = rng.choice([1., 5.], n)
    x = rng.normal(0, .3, n)
    x += 2 * pi / n - x.mean()
    kp = r0 / (1 + np.exp(-x))
    km = r0 - kp
    G = np.zeros((n, n))
    i = np.arange(n)
    G[i, (i + 1) % n], G[i, i - 1], G[i, i] = kp, km, -r0
    w, V = np.linalg.eig(G)
    m = np.argmax(w.imag / np.maximum(-w.real, 1e-12))
    lam, u = w[m], V[:, m]
    d, Q = -lam.real, lam.imag / -lam.real
    rat = np.roll(u, -1) / u
    l, a = np.log(abs(rat)), np.angle(rat)
    if Q < 1e-6 or a.min() <= 0:
        return 9.
    L = np.arctan((np.cos(a) - np.exp(-l)) / np.sin(a))
    Up = L + a
    Lm, Um, am = np.roll(L, 1), np.roll(Up, 1), np.roll(a, 1)
    e1 = d * np.cos(Up) * (np.cos(Um) + Q * np.sin(Um)) / (np.sin(a) * np.sin(Um - L)) - kp
    e2 = d * np.cos(Lm) * (np.cos(L) + Q * np.sin(L)) / (np.sin(am) * np.sin(Um - L)) - km
    e3 = np.log((1 + Q * np.tan(Up)) / (1 + Q * np.tan(L))).sum() - 2 * pi
    return max(abs(e1).max(), abs(e2).max(), abs(e3), abs(l.sum()))

def upper_exact():
    """exact identities for the cell of section 9 of the proof"""
    PP, TT, w, k, v = sp.symbols('P T w k v', positive=True)
    inc = lambda a2, x1, x2: (x1 + x2 - a2 / x1 - a2 / x2) / 2          # U* - D at a site
    quad = 2 * w**2 - (PP - TT) * w - (1 + PP * TT)
    w0 = (PP - TT + sp.sqrt((PP - TT)**2 + 8 * (1 + PP * TT))) / 4
    ok = [sp.expand(quad.subs(w, w0)) == 0,
          sp.cancel(inc(1, 1, w) + inc(PP * TT, w, TT) - quad / (2 * w)) == 0,
          inc(1, 1, 1) == 0, sp.cancel(inc(PP * TT, PP, TT)) == 0]
    # total width and raw cost of the cell, then the limit of the normalised cost from the leading coefficients in k
    zeta = inc(1, 1, w)
    wid = (k - 1) + k / 2 * TT + (k / 2 - 1) * PP + 2 * w
    raw = (k - 1) + k / 2 * TT**3 + (k / 2 - 1) * PP**3 + 2 * w**3 + 24 * w * zeta**2
    lead = lambda x: sp.Poly(sp.expand(x), k).coeff_monomial(k)
    lim = 4 * lead(raw) / lead(wid)**3
    root = sp.sqrt(v**2 - b**2)
    lim = lim.subs({PP: v + root, TT: v - root})                        # T = b^2/P = v - root
    ok += [sp.simplify(lim - 4 * (1 + 4 * v**3 - 3 * b**2 * v) / (1 + v)**3) == 0,
           sp.simplify(lim.subs(v, b) - 4 * (1 + b**3) / (1 + b)**3) == 0,
           sp.simplify(lim.subs(v, R(1, 2)) - 16 * (1 - b**2) / 9) == 0]
    # Taylor coefficients used for the analytic extension at sigma = 0 (proof of Lemma 6)
    ok += [sp.series(sp.log(sp.cos(y)), y, 0, 3).removeO() == -y**2 / 2,
           sp.expand(sp.series(sp.log(1 + v * sp.tan(y)), y, 0, 2).removeO() - v * y) == 0]
    return ok

# ---------------------------------------------------------------- the claims
def main():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    cert = json.load(open(os.path.join(here, 'certificate.json')))
    st, ids = statements()
    good = {'slow': True, 'fast': True}
    for S in st:
        ok, n = replay(S, cert.get(S['name'], ''))
        good[S['group']] &= ok
        print('  %-22s %-4s leaves %4d %s' % (S['name'], S['group'], n, 'ok' if ok else 'FAIL'))
    res = {}
    rng = np.random.default_rng(1)

    # claim 2 and 3: the two site inequalities. Numeric test of the final statement from the definition of F
    worst = [9., 9.]
    for _ in range(400):
        bb = rng.uniform(.005, .999)
        tm = min((1.5 / (1 + bb))**2, 2.25) if bb <= .5 else 1.
        theta = tm * rng.uniform(1e-4, 1) if rng.random() < .7 else min(tm, 1 + rng.normal(0, .02))
        cen = np.array([1., bb, .5 + np.sqrt(max(.25 - bb * bb, 0)), .5 - np.sqrt(max(.25 - bb * bb, 0))])
        pp, tt = np.exp(rng.uniform(-9, 4, (2, 4000)))
        i, j = rng.integers(0, 4, (2, 4000))
        pp = np.r_[pp, cen[i] * np.exp(rng.normal(0, .05, 4000))]
        tt = np.r_[tt, cen[j] * np.exp(rng.normal(0, .05, 4000))]
        g = site_gaps(bb, theta, pp, tt)
        worst = [min(a, x.min()) for a, x in zip(worst, g)]
    print('  numeric: least slack over 3.2 million random points: slow %.2e, fast %.2e' % tuple(worst))
    res[2] = good['slow'] and all(ids) and worst[0] > -1e-9
    res[3] = good['fast'] and all(ids) and worst[1] > -1e-9

    # the two steps of the fast case A done by hand, and formula (13) of the proof
    D, nu = pieces('A', q), U - R(1, 2)
    base = D['N0'] / U - D['Y'] * U - D['X'] / U
    hand = [sp.expand(sp.cancel(base + 1 - nu**2 * (4 - R(11, 4) * U) - q * (-R(3, 2) * ep * U - R(9, 2) * th))),
            sp.expand(R(27, 2) * th**2 + R(27, 4) * th - (R(21, 4) * th - R(3, 4) * th**2)**2
                      - R(9, 16) * th * (1 - th)**2 * (12 - th)),
            sp.expand(D['Y'] - R(9, 8) - R(9, 4) * nu**2), sp.expand(D['X'] - q**2 * th * (3 * th + R(3, 2)))]
    for case, a2 in (('A', 1), ('A', q), ('B', 1), ('B', b * b)):
        E1, A1, hp, h1, kp = pieces(case, a2), th * a2, hpot(case, p), hpot(case, sp.Integer(1)), kappa(case)
        f1 = (R(3, 2) * (1 + p)**2 - (6 * A1 + kp + hp) / 2 - (3 * A1**2 + h1 * A1) / 2 + (hp - h1)**2 / (24 * (1 + p)**2))
        hand.append(sp.expand(sp.numer(sp.together(E1['Mt'].subs(t, 1) - f1))))
    res[3] = res[3] and all(x == 0 for x in hand)
    print('  identities used in the hand steps: %s' % all(x == 0 for x in hand))

    # claim 4: exact identities of the reduction and of the final sum
    yy, De, g1, g2, A, k = sp.symbols('yy De g1 g2 A k')
    Hh, Uu = 2 * p * t / (p + t), (p + t) / 2
    De = Uu - A / Hh
    site = (p**3 + t**3) / 2 + 6 * (p * yy**2 + t * (yy + De)**2) - k * Uu - (yy + De) * g2 + yy * g1
    sq = 6 * (p + t) * (yy + (12 * t * De + g1 - g2) / (12 * (p + t)))**2
    id1 = sp.simplify(site - sq - F(p, t, A, k, g1, g2)) == 0
    mu, B1, B2 = (1 + b) / 2, 4 * (1 + b**3) / (1 + b)**3, 16 * (1 - q) / 9
    kB = kappa('B')
    id2 = sp.simplify((1 - kB + b**3 - kB * b) / 2 - (B1 * mu**3 - kB * mu)) == 0
    id3 = sp.simplify((1 - 3 * (1 - q) - 1) / 2 - (B2 * R(27, 64) - 3 * (1 - q) * R(3, 4))) == 0
    T = sp.symbols('T')
    Q = sp.symbols('Q')
    id4 = sp.simplify(Q * (1 + T**2) / (1 + Q * T) - (Q - Q**2 * T + Q * (1 + Q**2) * T**2 / (1 + Q * T))) == 0
    tele, low = 0., 9.
    for _ in range(3000):
        bb = rng.uniform(.03, .99)
        m = 2 * rng.integers(1, 9)
        a2 = rng.permutation(np.r_[np.ones(m // 2), np.full(m // 2, bb * bb)])
        J, tw, zz, C0 = cell_cost(np.exp(rng.normal(0, rng.uniform(.01, 1.2), m)), a2)
        mu0, kap, B = params(bb)
        low = min(low, J - B)
        w, x, theta = tw * mu0, zz * mu0, C0 * mu0**2
        pr, xp = np.roll(w, 1), np.roll(x, 1)
        fs = F(pr, w, theta * a2, kap, hnum(bb, pr), hnum(bb, w)).mean()
        tele = min(tele, (J * mu0**3 - kap * mu0 - fs) / (1 + J))
    print('  numeric: 3000 random cells, least J - B = %.4f, least (cost - mean F) = %.1e' % (low, tele))
    sec1 = max(section_one_error(rng) for _ in range(200))
    print('  numeric: section 1 on 200 random generators, largest error in (3) and (4) %.1e' % sec1)
    res[4] = sec1 < 1e-7 and id1 and id2 and id3 and id4 and low > 0 and tele > -1e-9

    # claim 5: the upper bound. Exact identities of the cell first, then float tests of cells and lifted generators
    ex = upper_exact()
    print('  exact identities of the upper-bound cell: %s' % all(ex))
    ok5 = all(ex)
    for Rr in (2., 4., 9., 100.):
        bb = Rr**-.5
        c = [cell_cost(*run_cell(bb, kk))[0] - params(bb)[2] for kk in (10, 100, 1000, 10000)]
        ok5 &= all(x > 0 for x in c) and c[-1] < 2e-3 and c[0] > c[1] > c[2] > c[3]
        w, a2 = run_cell(bb, 4)
        J = cell_cost(w, a2)[0]
        errs = []
        for ell in (6, 24):
            kp, km, d, Qv, sv = lift(w, a2, ell)
            Kp, Km = np.tile(kp, ell), np.tile(km, ell)
            aff = np.log(Kp / Km).sum()
            Qn = generator_quality(Kp, Km)
            ok5 &= min(kp.min(), km.min()) > 0 and abs(aff - 2 * pi) < 1e-7 and abs((kp + km) * a2 - 1).max() < 1e-9
            ok5 &= abs(Qn - Qv) < 1e-7
            errs.append(6 * (1 - Qn) / sv**2 - J)
        ok5 &= abs(errs[1]) < abs(errs[0]) / 4 + 1e-4 and abs(errs[1]) < .02
        print('  numeric: R=%g B=%.6f cell excess for k=10..10^4: %s, generator minus cell cost at n=48,192: %.4f %.5f'
              % (Rr, params(bb)[2], ' '.join('%.5f' % x for x in c), *errs))
    J9 = cell_cost(np.array([133., 126., 16., 126.]), np.array([1., 1., 1 / 9, 1 / 9]))[0]
    print('  numeric: the test cell of the proposers at R=9 (widths 133, 126, 16, 126, not the best four-state cell): %.8f' % min(J9, *[cell_cost(np.array([133., 126., 16., 126.]), np.roll([1., 1., 1 / 9, 1 / 9], i))[0] for i in range(4)]))
    res[5] = bool(ok5)

    # negative controls: the site inequalities raised by 1/20 are false, so the replay must reject them
    s2, _ = statements(shift_slow=R(1, 20))
    s3, _ = statements(shift_fast=R(1, 20))
    bad = {'slow': 0, 'fast': 0}
    for group, lst in (('slow', s2), ('fast', s3)):
        for S in lst:
            if S['group'] == group and S['name'] in cert:
                bad[group] += not replay(S, cert[S['name']])[0]
    # the true minimum is attained, so every positive shift is false at these points
    e1 = F(R(1), R(1), R(1), kappa('A'), hpot('A', 1), hpot('A', 1)) - (1 - kappa('A'))
    e2 = F(R(4, 5), R(1, 5), R(4, 25), kappa('A'), hpot('A', R(4, 5)), hpot('A', R(1, 5))).subs(q, R(4, 25)) + 1
    e3 = F(R(3, 4), R(3, 4), R(9, 16), kappa('B'), hpot('B', R(3, 4)), hpot('B', R(3, 4))).subs(b, R(3, 4)) - (b**3 - kappa('B') * b).subs(b, R(3, 4))
    neg = bad['slow'] > 0 and bad['fast'] > 0 and sp.expand(e1) == 0 and e2 == 0 and e3 == 0
    print('  negative control: with the bounds raised by 1/20, %d slow and %d fast statements fail. Equality points exact: %s'
          % (bad['slow'], bad['fast'], neg))
    for i in (2, 3):
        res[i] = bool(res[i] and neg)
    res[1] = all(res[i] for i in (2, 3, 4, 5))
    text = {1: 'C(R) = B(R) for every R > 1. Follows from claims 2 to 5 and the written proof (the limits in sections 1, 2, 7, 8, 9 are not machine checked)',
            2: 'slow-site inequality. Exact certificate, plus a float test',
            3: 'fast-site inequality. Exact certificate, plus a float test',
            4: 'reduction and final average. Exact identities, plus float tests. The limits are in the written proof',
            5: 'upper bound. Exact identities of the cell, plus float tests of cells and generators. The lift is proved in section 9'}
    for i in range(1, 6):
        print('CLAIM %d: %s  %s' % (i, 'PASS' if res[i] else 'FAIL', text[i]))
    print('time %.0f s' % (time.time() - t0))
    return 0 if all(res.values()) else 1

if __name__ == '__main__':
    sys.exit(main())
