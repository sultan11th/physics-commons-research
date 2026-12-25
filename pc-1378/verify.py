#!/usr/bin/env python3
"""Checker for: fidelity density bound f_T <= (int gamma)^2 on the period-three PXP orbit.
Run: python3 -I verify.py      (numpy, scipy, mpmath; one core, a few minutes)
Tested with Python 3.12.9, numpy 2.3.4, scipy 1.16.3, mpmath 1.4.1. Use scipy 1.16.3: the sparse product calls its
private routine scipy.sparse._sparsetools.csr_matvecs, which another version may change.
All inequalities used in the proof are checked with outward rounded bounds."""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_k] = "1"
import sys, time, math
from fractions import Fraction as Fr
import numpy as np, scipy.sparse as sp, scipy.linalg as sl
import mpmath as mp
from scipy.sparse import _sparsetools
T00 = time.time()
RESULT = {}
def report(n, ok, text):
    RESULT.setdefault(n, []).append(bool(ok))
    print(("  part ok   : " if ok else "  part FAIL : ") + text, flush=True)

# ---------------------------------------------------------------- 1. interval arithmetic
# numbers are integer pairs (lo, hi) in units of 2^-BITS, every operation rounds outward
BITS = 200
ONE = 1 << BITS
mp.mp.prec = BITS + 60
class I:
    __slots__ = ("a", "b")
    def __init__(s, a, b): s.a = a; s.b = b
    def __add__(s, o): return I(s.a + o.a, s.b + o.b)
    def __sub__(s, o): return I(s.a - o.b, s.b - o.a)
    def __neg__(s): return I(-s.b, -s.a)
    def __mul__(s, o):
        p = (s.a * o.a, s.a * o.b, s.b * o.a, s.b * o.b)
        return I(min(p) >> BITS, -((-max(p)) >> BITS))
    def inv(s):
        assert s.a > 0 or s.b < 0, "division by an interval containing zero"
        n = 1 << (2 * BITS)
        return I(n // s.b, -((-n) // s.a))
    def __truediv__(s, o): return s * o.inv()
    def divint(s, k): return I(s.a // k, -((-s.b) // k))
    def timesint(s, k): return I(s.a * k, s.b * k) if k >= 0 else I(s.b * k, s.a * k)
    def hull(s, o): return I(min(s.a, o.a), max(s.b, o.b))
    def inside(s, o): return o.a < s.a and s.b < o.b
    def widen(s, w): return I(s.a - w, s.b + w)
    def lo(s): return Fr(s.a, ONE)
    def hi(s): return Fr(s.b, ONE)
    def mid(s): return (s.a + s.b) >> 1
    def width(s): return float(Fr(s.b - s.a, ONE))
    def sqrtlo(s): return Fr(math.isqrt(max(s.a, 0) << BITS), ONE)     # lower bound of sqrt
ZERO = I(0, 0); UNIT = I(ONE, ONE)
def mpf_to_I(x):                                  # x computed with 60 guard bits
    k = int(mp.floor(x * mp.mpf(2) ** BITS)); return I(k - 4, k + 5)
def I_sincos(x):                                  # sin and cos have Lipschitz constant 1
    m = x.mid(); r = max(x.b - m, m - x.a); z = mp.mpf(m) / mp.mpf(2) ** BITS
    return mpf_to_I(mp.sin(z)).widen(r), mpf_to_I(mp.cos(z)).widen(r)
def I_atan(x):
    m = x.mid(); r = max(x.b - m, m - x.a)
    return mpf_to_I(mp.atan(mp.mpf(m) / mp.mpf(2) ** BITS)).widen(r)
PI = mpf_to_I(+mp.pi)

class J:                                          # value and derivative with respect to c
    __slots__ = ("v", "d")
    def __init__(s, v, d): s.v = v; s.d = d
    def __add__(s, o): return J(s.v + o.v, s.d + o.d)
    def __sub__(s, o): return J(s.v - o.v, s.d - o.d)
    def __neg__(s): return J(-s.v, -s.d)
    def __mul__(s, o): return J(s.v * o.v, s.v * o.d + s.d * o.v)
    def __truediv__(s, o):
        q = s.v / o.v; return J(q, (s.d - q * o.d) / o.v)
    def divint(s, k): return J(s.v.divint(k), s.d.divint(k))
    def timesint(s, k): return J(s.v.timesint(k), s.d.timesint(k))
    def hull(s, o): return J(s.v.hull(o.v), s.d.hull(o.d))
    def inside(s, o): return s.v.inside(o.v) and s.d.inside(o.d)
    def widen(s, w): return J(s.v.widen(w), s.d.widen(w))
    def scale(s, t): return J(s.v * t, s.d * t)
def J_sincos(x):
    s, c = I_sincos(x.v); return J(s, c * x.d), J(c, -(s * x.d))

def conv(x, y, k):
    r = x[0] * y[k]
    for i in range(1, k + 1): r = r + x[i] * y[k - i]
    return r
def taylor(th, N):
    """coefficients 0..N of the flow  th_j' = -[cos th_(j-1) + sin th_j sin th_(j+1) cos th_(j+1) m_(j+1)/m_j],
       m_j = cos^2 th_(j+1) + S_(j+1) S_(j+2),  S = sin^2"""
    a = [[x] for x in th]; s = []; c = []
    for x in th:
        u, v = J_sincos(x); s.append([u]); c.append([v])
    S = [[], [], []]; M = [[], [], []]; R = [[], [], []]; E = [[], [], []]; Q = [[], [], []]
    for k in range(N):
        for j in range(3):
            S[j].append(conv(s[j], s[j], k)); E[j].append(conv(s[j], c[j], k))
        for j in range(3):
            M[j].append(conv(c[(j + 1) % 3], c[(j + 1) % 3], k) + conv(S[(j + 1) % 3], S[(j + 2) % 3], k))
        for j in range(3):
            z = M[(j + 1) % 3][k]
            for i in range(1, k + 1): z = z - M[j][i] * R[j][k - i]
            R[j].append(z / M[j][0]); Q[j].append(conv(s[j], E[(j + 1) % 3], k))
        for j in range(3):
            a[j].append((-(c[(j + 2) % 3][k] + conv(Q[j], R[j], k))).divint(k + 1))
        for j in range(3):
            u = a[j][1] * c[j][k]; w = a[j][1] * s[j][k]
            for i in range(2, k + 2):
                g = a[j][i].timesint(i); u = u + g * c[j][k + 1 - i]; w = w + g * s[j][k + 1 - i]
            s[j].append(u.divint(k + 1)); c[j].append(-(w.divint(k + 1)))
    return a
NT = 42
def horner(co, rem, t):                           # sum co_k t^k + rem t^NT, t an interval in [0,h]
    r = rem
    for x in reversed(co): r = r.scale(t) + x
    return r
def step(x, h):
    """validated step of length h (Fraction): returns end point and the polynomial with remainder"""
    H = I(0, -((-h.numerator * ONE) // h.denominator)); hh = I(h.numerator * ONE // h.denominator, H.b)
    B = [y.widen(ONE >> 6) for y in x]
    for _ in range(40):                           # a-priori enclosure by Picard iteration
        f = taylor(B, 1); P = [x[j] + f[j][1].scale(H) for j in range(3)]
        if all(P[j].inside(B[j]) for j in range(3)): break
        B = [P[j].hull(x[j]).widen(ONE >> 7) for j in range(3)]
    else: raise RuntimeError("no a-priori enclosure")
    co = taylor(x, NT - 1); rem = [y[NT] for y in taylor(B, NT)]
    return [horner(co[j][:NT], rem[j], hh) for j in range(3)], (co, rem, H)
def gamma2(th):                                   # interval enclosure of gamma^2
    S = []; C = []
    for x in th:
        for q, z in zip(I_sincos(x), (S, C)): q = q * q; z.append(I(max(q.a, 0), min(q.b, ONE)))
    m = [C[(j + 1) % 3] + S[(j + 1) % 3] * S[(j + 2) % 3] for j in range(3)]
    p = UNIT + S[0] * S[1] * S[2]; d = [z / p for z in m]; n = [S[(j + 1) % 3] * d[(j + 1) % 3] for j in range(3)]
    t = ZERO
    for z in d: t = t + (z * z).inv()
    return (n[0] * n[1] * n[2] * t).divint(3)
def start(c):                                     # (pi - atan(sin c), 0, c), a J with derivative in c
    s, co = I_sincos(c); th1 = PI - I_atan(s); d1 = -(co / (UNIT + s * s))
    return [J(th1, d1), J(ZERO, ZERO), J(c, UNIT)]
NSTEP = 20
def shoot(c, tau, leak=False):
    """flow start(c) for time tau (Fraction). Optionally a lower bound of int gamma and the checks 0 < theta_2 < 3 for t > 0 and S_1 S_2 S_3 < 1/4"""
    x = start(c); h = tau / NSTEP; low = Fr(0); sub = 12; pos = True
    for number in range(NSTEP):
        x, (co, rem, H) = step(x, h)
        if leak:
            for i in range(sub):
                t = I(H.b * i // sub, -((-H.b * (i + 1)) // sub))
                box = [horner(co[j][:NT], rem[j], t).v for j in range(3)]
                low += gamma2(box).sqrtlo() * h / sub
                if number == 0:                   # theta_2(0) = 0 and theta_2' > 0 on the first step
                    pos &= taylor([J(b, ZERO) for b in box], 1)[1][1].v.a > 0
                else: pos &= box[1].a > 0
                z = [I_sincos(b)[0] for b in box]; z = z[0] * z[1] * z[2]
                pos &= box[1].b < 3 * ONE and abs(z.lo()) < Fr(1, 2) and abs(z.hi()) < Fr(1, 2)   # so S_1 S_2 S_3 < 1/4
    return x, (low, pos)

def orbit():
    c0 = mp.mpf("0.6041504500963657348766210286190496968564"); t0 = mp.mpf("0.8882257791342470165607655665996932407015")
    toFr = lambda z: Fr(int(mp.floor(z * mp.mpf(2) ** 160)), 1 << 160)
    c0, t0 = toFr(c0), toFr(t0); rad = Fr(1, 10 ** 22)
    pt = lambda q: I(q.numerator * ONE // q.denominator, -((-q.numerator * ONE) // q.denominator))
    xc, _ = shoot(pt(c0), t0)
    F = (xc[0].v - PI.divint(2), xc[2].v)
    # Jacobian on the box: d/dc from the variational equation, d/dtau from the vector field.
    cb = pt(c0).widen(int(rad * ONE) + 1); xb, (low, pos) = shoot(cb, t0 - rad, True)   # leakage for every start in the box
    xb, (co, rem, H) = step(xb, 2 * rad)           # all times in [tau-rad, tau+rad]
    full = [horner(co[j][:NT], rem[j], H) for j in range(3)]; f = taylor(full, 1)
    a, b, c, d = full[0].d, f[0][1].v, full[2].d, f[2][1].v
    det = a * d - b * c; n1 = (d * F[0] - b * F[1]) / det; n2 = (a * F[1] - c * F[0]) / det
    ok = max(abs(n1.lo()), abs(n1.hi()), abs(n2.lo()), abs(n2.hi())) < rad
    b0 = full[1].v                                 # the same checks on the last interval [tau-rad, tau+rad]
    z = [I_sincos(y.v)[0] for y in full]; z = z[0] * z[1] * z[2]
    pos = pos and b0.a > 0 and b0.b < 3 * ONE and abs(z.lo()) < Fr(1, 2) and abs(z.hi()) < Fr(1, 2)
    return ok, c0, t0, rad, F, det, b0, low, pos

# ---------------------------------------------------------------- 2. matrix elements with error bounds
EPS = 2.0 ** -53
UP = 1.0 + 1e-9                                    # absorbs rounding in the evaluation of the bounds themselves
class Chain:
    """blockade configurations of L sites (open chain or ring) and all allowed single flips"""
    def __init__(s, L, ring):
        s.L = L; A = [np.zeros(1, np.int64)]
        for i in range(L): A.append(np.concatenate([A[-1], (A[-2] if i else np.zeros(1, np.int64)) | (1 << i)]))
        B = A[-1]
        if ring: B = B[~(((B & 1) == 1) & ((B >> (L - 1)) & 1 == 1))]
        s.B = B; n = s.n = len(B)
        # row pointers: number of flippable sites of each configuration
        cnt = np.zeros(n, np.int32); free = []
        for i in range(L):
            nb = 0
            if ring or i < L - 1: nb |= 1 << ((i + 1) % L)
            if ring or i > 0: nb |= 1 << ((i - 1) % L)
            ok = (B & nb) == 0; free.append(ok); cnt += ok
        s.ptr = np.concatenate([[0], np.cumsum(cnt)]).astype(np.int32); s.ind = np.empty(s.ptr[-1], np.int32); s.code = np.empty(s.ptr[-1], np.int8)
        pos = s.ptr[:-1].copy()
        for i in range(L):
            k = np.nonzero(free[i])[0]; up = (B[k] >> i) & 1
            s.ind[pos[k]] = np.searchsorted(B, B[k] ^ (1 << i)); s.code[pos[k]] = 2 * i + up; pos[k] += 1
        s.maxrow = int(cnt.max())
def initial(ch, word, amp):
    """product over cells of amplitudes (p, -s, s) for (type1,type2) = (0,0),(1,0),(0,1). Type 0 sites are down.
       A site whose partner is missing sees the partner down."""
    p, s = amp; B = ch.B; L = ch.L; x = np.ones(ch.n); rot = 0; i = 0; cells = 0
    for i, w in enumerate(word):
        if w != "F": rot |= 1 << i
        if w in "0F": x[(B >> i) & 1 == 1] = 0.0
    i = 0
    while i < L:
        if word[i] in "0F": i += 1; continue
        pair = i + 1 < L and word[i + 1] in "12"; b = (B >> i) & 1; sg = -s if word[i] == "1" else s; f = np.where(b == 1, sg, p)
        if pair: f = np.where((B >> (i + 1)) & 1 == 1, -sg, f)
        x *= f; cells += 1; i += 2 if pair else 1
    par = np.zeros(ch.n, np.int64); z = B & rot
    for i in range(L): par ^= (z >> i) & 1
    return x, 1.0 - 2.0 * par, cells
def nrm(V): return np.sqrt(np.einsum("ij,ij->j", V, V)) * UP
def elements(ch, word, ends, T, amp, dT, damp):
    """x0^T exp(T G) x0 with error bounds, one value per pair (rate of first site, rate of last site) in ends.
       |T* - T| <= dT, amplitudes of one cell are known up to damp in 2-norm.  Norm bound used:
       || |G| ||_2 <= sqrt(2) ceil(L/2), because two neighbouring flips act as a star graph with two leaves."""
    L = ch.L; lut = np.ones(2 * L); k = len(ends); rl = np.array([e[0] for e in ends] * 2); rr = np.array([e[1] for e in ends] * 2)
    if L == 1: rl = rl * rr; rr = None             # one site is both ends: its rate is the product, applied once
    for i, w in enumerate(word):
        if w != "F": lut[2 * i + 1] = -1.0
    plain = bool(np.all(rl == 1.0) and (rr is None or np.all(rr == 1.0))); parts = []
    if plain: parts.append((ch.ptr, ch.ind, lut[ch.code], None))
    else:
        site = ch.code >> 1; row = np.repeat(np.arange(ch.n, dtype=np.int32), np.diff(ch.ptr))
        for sel, rate in ((site == 0, rl), (site == L - 1, rr), ((site > 0) & (site < L - 1), None))[:1 if L == 1 else 3]:
            parts.append((np.concatenate([[0], np.cumsum(np.bincount(row[sel], minlength=ch.n))]).astype(np.int32), ch.ind[sel], lut[ch.code[sel]], rate))
        del site, row
    def apply(X, Y):
        Y[:] = 0.0
        for ptr, ind, data, rate in parts:
            Z = X if rate is None else X * rate
            _sparsetools.csr_matvecs(ch.n, ch.n, 2 * k, ptr, ind, data, Z.ravel(), Y.ravel())
    x0, D, cells = initial(ch, word, amp)
    X = np.empty((ch.n, 2 * k)); X[:, :k] = x0[:, None]; X[:, k:] = (D * x0)[:, None]
    fold = word.count("F"); R = math.sqrt(2) * ((L + 1) // 2) * UP; half = T / 2; K = max(1, math.ceil(half * R / 9.0)); h = half / K
    gam = (ch.maxrow + 12) * EPS * 1.01; err = np.full(2 * k, (cells * (damp + 8 * EPS)) * 1.01); growth = math.exp(h * fold) * UP; hR = h * R * UP
    t = np.empty_like(X); Y = np.empty_like(X)
    for _ in range(K):
        t[:] = X; tn = nrm(t); te = np.zeros(2 * k); loc = np.zeros(2 * k); q = 0
        while True:
            q += 1; apply(t, Y); Y *= h / q; t, Y = Y, t; X += t
            te = (hR / q) * (te + gam * tn) * UP            # error of the computed term q
            tn = nrm(t); xn = nrm(X); loc = (loc + te + 2 * EPS * xn) * UP; ratio = hR / (q + 1)
            if ratio < 0.7:
                tail = (tn + te) * ratio / (1 - ratio) * UP
                if np.all(tail <= 1e-11 * xn + 2 * te): break
        err = (growth * err + loc + tail) * UP
    val = np.einsum("ij,ij->j", X[:, :k] * D[:, None], X[:, k:]); n2 = nrm(X)
    dt = (dT / 2 + 4 * EPS * half) * 1.01; g = math.expm1(dt * R) * UP       # true half time against K h
    e = err + g * (n2 + err); a, b, ea, eb = n2[:k], n2[k:], e[:k], e[k:]
    return [(float(v), float(z)) for v, z in zip(val, (a * eb + b * ea + ea * eb + (ch.n + 6) * EPS * 1.01 * a * b) * UP)]
def element(ch, word, ends, T, amp, dT, damp): return elements(ch, word, [ends], T, amp, dT, damp)[0]

phi = lambda n: "".join("120"[k % 3] for k in range(n))
chi = lambda n: "".join("210"[k % 3] for k in range(n))
Aw = lambda m: "12" + "012" * (m - 1)
end = lambda s: s[1] if s[0] >= 0 else 1.0
shift = lambda s, j: (s[0] + 3 * j, s[1])
def wG(s, t):                                      # (phi_s | phi_t)
    if t < s: s, t = t, s
    if s[0] < 0: return (0, phi(max(t[0], 0)), 1.0, end(t)) if t[0] > 0 else None
    return (0, phi(s[0])[::-1] + "F" + phi(t[0]), end(s), end(t))
def wO(s, t):                                      # (phi_s | U phi_t)
    if s[0] <= 0 and t[0] <= 0 and min(s[0], t[0]) < 0: return None
    if s[0] < 0: return (0, phi(t[0]), 1.0, end(t))
    if t[0] < 0: return (0, chi(s[0])[::-1], end(s), 1.0)
    return (0, chi(s[0])[::-1] + "0" + phi(t[0]), end(s), end(t))
def wC(s, m, t):                                   # (phi_s | K^m U phi_t)
    if t < s: s, t = t, s
    return (0, (phi(s[0])[::-1] + "F" if s[0] >= 0 else "") + Aw(m) + ("F" + chi(t[0]) if t[0] >= 0 else ""), end(s), end(t))
def wR(m): return (1, "F" + Aw(m) + "F" + Aw(m)[::-1], 1.0, 1.0)   # ||K^m||_HS^2
def evaluate(words, T, amp, dT, damp):
    db = {None: (1.0, 0.0)}; words = [w for w in set(words) if w is not None]
    for key in sorted({(w[0], len(w[1])) for w in words}):
        ch = Chain(key[1], key[0] == 1)
        for string in sorted({w[1] for w in words if (w[0], len(w[1])) == key}):
            grp = sorted(w for w in words if w[:2] == (key[0], string))
            for w, r in zip(grp, elements(ch, string, [w[2:] for w in grp], T, amp, dT, damp)): db[w] = r
        del ch
    return db

# ---------------------------------------------------------------- 3. exact ball arithmetic on small matrices
class Bq:                                          # |x - m| <= r with rational m, r
    __slots__ = ("m", "r")
    def __init__(s, m, r=0): s.m = Fr(m); s.r = Fr(r)
    def __add__(s, o): return Bq(s.m + o.m, s.r + o.r)
    def __sub__(s, o): return Bq(s.m - o.m, s.r + o.r)
    def __mul__(s, o): return Bq(s.m * o.m, abs(s.m) * o.r + abs(o.m) * s.r + s.r * o.r)
    def up(s): return s.m + s.r
    def lo(s): return s.m - s.r
    def mag(s): return abs(s.m) + s.r
def Mat(M): return [[Bq(x) for x in r] for r in np.asarray(M).tolist()]
def mul(A, B): 
    BT = list(zip(*B)); return [[sum((x * y for x, y in zip(r, c)), Bq(0)) for c in BT] for r in A]
def quad(a, M, b): return sum((Bq(x) * sum((m * Bq(y) for m, y in zip(r, b)), Bq(0)) for x, r in zip(a, M)), Bq(0))
def sqrt_up(q):
    q = max(q, Fr(0)); n = 1 << 120; return Fr(math.isqrt(q.numerator * n * n // q.denominator + 1) + 1, n)
def table(db, f, S): return [[Bq(*db[f(a, b)]) for b in S] for a in S]
def mids(M): return np.array([[float(x.m) for x in r] for r in M])
def lin(*pairs):                                   # linear combination of ball matrices with exact coefficients
    d = len(pairs[0][1]); return [[sum((Bq(c) * M[i][j] for c, M in pairs), Bq(0)) for j in range(d)] for i in range(d)]
def tr(M): return list(map(list, zip(*M)))

def certify(name, T, m, S, refined, amp, dT, damp, verbose=True):
    """returns an upper bound for f_T (float) or None when the criterion fails"""
    t0 = time.time(); words = [wR(m)]; js = (0, 2, 3) if refined else (0,)
    for a in S:
        for b in S:
            words += [wC(a, m, b), wO(a, b), wO(a, shift(b, m)), wG(a, b)]
            if refined: words += [wC(a, m - 2, b), wO(a, shift(b, 2))] + [wG(shift(a, i), shift(b, j)) for i, j in ((0, 2), (0, 3), (2, 2), (3, 3))]
    if refined: words.append(wR(m - 2))
    db = evaluate(words, T, amp, dT, damp); worst = max(e for _, e in db.values()); big = max(len(w[1]) for w in db if w)
    G = table(db, wG, S); O = table(db, wO, S); OA = table(db, lambda a, b: wO(a, shift(b, m)), S); C = table(db, lambda a, b: wC(a, m, b), S)
    N2 = Bq(*db[wR(m)]); fG, fC = mids(G), mids(C); kap = None
    # choice of the trial vector (floating point, any choice is allowed)
    if refined:
        g = {j: (table(db, lambda a, b: wG(shift(a, j), shift(b, j)), S), table(db, lambda a, b: wG(a, shift(b, j)), S)) for j in (2, 3)}
        res = lambda j, k: lin((1, g[j][0]), (-k ** j, g[j][1]), (-k ** j, tr(g[j][1])), (k ** (2 * j), G)); fg = {j: (mids(g[j][0]), mids(g[j][1])) for j in g}
        kap = Fr(9915, 10000); k = float(kap); Q = sum(w * (fg[j][0] - k ** j * (fg[j][1] + fg[j][1].T) + k ** (2 * j) * fG) for j, w in ((3, 1.0), (2, 1.5))) - 0.0002 * fC
        a = sl.eigh(Q, fG)[1][:, 0]
    else:
        L = np.linalg.cholesky(fG); X = np.linalg.solve(L, np.linalg.solve(L, fC).T); w, V = np.linalg.eigh((X + X.T) / 2)
        a = np.linalg.solve(L.T, V[:, np.argmax(np.abs(w))])
    a = [Fr(float(x)) for x in a]
    uu = quad(a, G, a); uCu = quad(a, C, a); vu = quad(a, O, a); vAu = quad(a, OA, a)
    c = Fr(float(uCu.m / (uu.m * uu.m))); cb = Bq(c)
    eps = sqrt_up((N2 - Bq(2) * cb * uCu + cb * cb * uu * uu).up())
    mu = cb * vu; e1 = vAu - cb * vu * vu; nu = sqrt_up(uu.up())
    Eu = eps * nu; extra = ""
    if refined:
        C3 = table(db, lambda x, y: wC(x, m - 2, y), S); N3 = Bq(*db[wR(m - 2)]); f3 = mids(C3)
        Mg = Mat(np.linalg.solve(fG, np.linalg.solve(fG, f3).T).T)      # any matrix is allowed here
        GM = mul(G, Mg); MG = mul(Mg, G); d = len(S)
        cross = sum((Mg[i][j] * C3[i][j] for i in range(d) for j in range(d)), Bq(0))
        sq = sum((GM[i][j] * MG[i][j] for i in range(d) for j in range(d)), Bq(0))
        s3 = sqrt_up((N3 - Bq(2) * cross + sq).up())
        W = lin((1, table(db, lambda x, y: wO(x, shift(y, 2)), S)), (-kap ** 2, O))
        z = [sum((W[i][j] * Bq(a[j]) for j in range(d)), Bq(0)) for i in range(d)]
        y = [sum((Mg[i][j] * z[j] for j in range(d)), Bq(0)) for i in range(d)]
        proj = sqrt_up(sum((y[i] * G[i][j] * y[j] for i in range(d) for j in range(d)), Bq(0)).up())
        r2 = sqrt_up(quad(a, res(2, kap), a).up()); r3 = sqrt_up(quad(a, res(3, kap), a).up())
        Eu = min(Eu, s3 * r2 + proj + kap ** 2 * r3 + (Bq(kap ** m) - mu).mag() * nu)
        extra = " |S|<=%.4f r2<=%.5f r3<=%.5f" % (float(s3) + 5e-5, float(r2 / nu) + 5e-6, float(r3 / nu) + 5e-6)   # printed values rounded up
    if eps >= 1: return None
    eta = lambda r: c * (e1.mag() / r + Eu * Eu / (r * (r - eps))) if c > 0 else None
    grid = [Fr(i, 400) for i in range(1, 400) if Fr(i, 400) > eps]
    good = [r for r in grid if r + eta(r) < mu.lo()]
    if verbose: print("  %s: m=%d, %d trial vectors, %d matrix elements, longest chain %d sites, largest error bound %.1e, %.0f s" % (name, m, len(S), len(db) - 1, big, worst, time.time() - t0))
    if not good:
        if verbose: print("  %s: criterion fails, eps^2<=%.4g" % (name, float(eps) ** 2))
        return None
    r0 = max(good); lam = mu.lo() - eta(r0); rb = max(good, key=lambda r: mu.lo() - r - eta(r)); f = mp.mpf(-2) / (3 * m) * mp.log(mp.mpf(lam.numerator) / lam.denominator)
    top = mu.up() + eta(r0); flo = mp.mpf(-2) / (3 * m) * mp.log(mp.mpf(top.numerator) / top.denominator)
    if verbose: print("  %s: N2=%.9f c|u|^2=%.6f eps^2<=%.6f mu=%.8f |Eu|/|u|<=%.5f%s\n  %s: one eigenvalue outside radius %.4f (margin %.4f at radius %.4f), %.6f <= lambda <= %.6f, f in [%.6f, %.6f]"
        % (name, float(N2.m), float(c * uu.m), float(eps) ** 2 + 5e-7, float(mu.m), float(Eu / nu) + 5e-6, extra, name, float(min(good)), float(mu.lo() - rb - eta(rb)), float(rb), float(lam) - 5e-7, float(top) + 5e-7, float(flo) - 5e-7, float(f) + 5e-7), flush=True)
    return float(f) + 1e-9, float(flo) - 1e-9
def seeds(N, rates): return [(-1, 1.0), (0, 1.0)] + [(n, r) for n in range(1, N + 1) for r in rates]

# ---------------------------------------------------------------- 4. independent checks from the definitions
def ring_states(L):
    B = np.array([s for s in range(1 << L) if not (s & (s >> 1)) and not ((s & 1) and (s >> (L - 1)) & 1)], np.int64); return B
def ring_H(B, L):
    r = []; c = []
    for i in range(L):
        nb = (1 << ((i + 1) % L)) | (1 << ((i - 1) % L)); k = np.nonzero((B & nb) == 0)[0]; r.append(k); c.append(np.searchsorted(B, B[k] ^ (1 << i)))
    r = np.concatenate(r); c = np.concatenate(c); return sp.csr_matrix((np.ones(len(r)), (r, c)), (len(B), len(B)))
def mps_ring(B, L, th, ph=(0, 0, 0)):
    """amplitudes tr(A_1 A_2 ... A_L) straight from the tensors of the problem"""
    out = np.zeros((len(B), 2, 2), complex); out[:] = np.eye(2)
    for i in range(L):
        t, f = th[i % 3], ph[i % 3]; Au = np.array([[0, 1j * np.exp(-1j * f)], [0, 0]]); Ad = np.array([[np.cos(t), 0], [np.sin(t), 0]])
        b = (B >> i) & 1; out = np.where(b[:, None, None] == 1, out @ Au, out @ Ad)
    return out[:, 0, 0] + out[:, 1, 1]
def flow_float(th):
    s, c = np.sin(th), np.cos(th); S = s * s; m = [1 - S[(j + 1) % 3] + S[(j + 1) % 3] * S[(j + 2) % 3] for j in range(3)]
    p = 1 + S[0] * S[1] * S[2]; d = [x / p for x in m]; n = [1 - x for x in d]
    v = np.array([-(c[(j + 2) % 3] + s[j] * s[(j + 1) % 3] * c[(j + 1) % 3] * m[(j + 1) % 3] / m[j]) for j in range(3)])
    return v, n[0] * n[1] * n[2] * sum(1 / x ** 2 for x in d) / 3
def tdvp_check():
    """brute force projection on the six tangent vectors of the full angle manifold, ring of 18 sites"""
    L = 18; B = ring_states(L); H = ring_H(B, L); rng = np.random.default_rng(7); worst = [0, 0, 0]
    for _ in range(4):
        th = rng.uniform(-0.9, 0.9, 3) + np.array([0, 0, np.pi]) * rng.integers(0, 2)
        psi = mps_ring(B, L, th); e = 1e-5; V = []
        for k in range(6):
            q = [np.zeros(3), np.zeros(3)]; q[k // 3][k % 3] = e
            V.append((mps_ring(B, L, th + q[0], q[1]) - mps_ring(B, L, th - q[0], -q[1])) / (2 * e))
        nn_ = np.vdot(psi, psi).real; P = lambda x: x - psi * (np.vdot(psi, x) / nn_)
        V = np.array([P(x) for x in V]).T; w = P(-1j * (H @ psi)); R = lambda M: np.vstack([M.real, M.imag]) if M.ndim == 2 else np.concatenate([M.real, M.imag])
        x, *_ = np.linalg.lstsq(R(V), R(w), rcond=1e-12); g2 = np.linalg.norm(w - V @ x) ** 2 / nn_ / L; v, g = flow_float(th)
        worst = [max(worst[0], np.abs(x[:3] - v).max()), max(worst[1], np.abs(x[3:]).max()), max(worst[2], abs(g2 - g))]
    return worst
def ring_fidelity(L, T, th):
    from scipy.sparse.linalg import expm_multiply
    B = ring_states(L); H = ring_H(B, L); psi = mps_ring(B, L, th); return np.vdot(psi, expm_multiply(-1j * T * H, psi)), np.vdot(psi, psi).real

def dense_check(T, amp, dT, damp):
    """elements() against a dense exponential built directly from the definition, short words with end rates"""
    p, s = amp; worst = 0.0; count = 0
    for word in ("1", "2", "12", "21", "F", "1F", "F2", "1F1", "2F2", "10", "120", "102", "1201", "021F1", "12F12"):
        L = len(word); conf = [b for b in range(1 << L) if not b & (b >> 1)]; at = {b: i for i, b in enumerate(conf)}; ch = Chain(L, False)
        for rates in ((1.0, 1.0), (1.0, 0.6), (0.8, 1.0), (0.6, 0.8)):
            G = np.zeros((len(conf),) * 2); x = np.ones(len(conf))
            for b in conf:
                for i in range(L):
                    if b ^ (1 << i) in at:
                        rate = (rates[0] if i == 0 else 1.0) * (rates[1] if i == L - 1 else 1.0)
                        G[at[b], at[b ^ (1 << i)]] = -rate if (b >> i) & 1 and word[i] != "F" else rate
                bit = [(b >> i) & 1 for i in range(L)]; i = 0
                while i < L:
                    if word[i] in "0F": x[at[b]] *= 1 - bit[i]; i += 1; continue
                    pair = i + 1 < L and word[i + 1] in "12"; q = {word[i]: bit[i]}
                    if pair: q[word[i + 1]] = bit[i + 1]
                    x[at[b]] *= -s if q.get("1", 0) else s if q.get("2", 0) else p; i += 2 if pair else 1
            v, e = element(ch, word, rates, T, amp, dT, damp); d = abs(v - x @ sl.expm(T * G) @ x); worst = max(worst, d - e); count += 1
    return worst, count
def main():
    print("numpy", np.__version__, "scipy", sp.__name__ and __import__("scipy").__version__, "mpmath", mp.__version__, "python", sys.version.split()[0])
    print("\n[1] flow and leakage formulas against the definitions")
    w = tdvp_check(); report(1, w[0] < 1e-6 and w[1] < 1e-6 and w[2] < 1e-7, "TDVP on an 18-site ring from the tensors: velocity error %.1e, phi velocity %.1e, gamma^2 error %.1e" % tuple(w))
    print("\n[2] periodic orbit and leakage integral (interval arithmetic)")
    t = time.time(); ok, c0, t0, rad, F, det, b0, low, pos = orbit()
    report(2, ok and det.a * det.b > 0, "interval Newton: unique zero within 1e-22 of theta_3=%.16f, tau=%.16f (%.0f s)" % (float(c0), float(t0), time.time() - t))
    th3 = float(c0); th1 = math.pi - math.atan(math.sin(th3)); P = 4 * float(t0)
    print("  theta_1/pi=%.12f theta_3/pi=%.12f  theta_2(tau)/pi=%.10f  P=4 tau=%.13f" % (th1 / math.pi, th3 / math.pi, float(b0.lo()) / math.pi, P))
    report(2, pos, "0 < theta_2 < pi on (0, tau], checked up to tau + 1e-22, so the least period of the state is 4 tau, and S_1 S_2 S_3 < 1/4")
    IP, I2P = 4 * low, 8 * low; GP, G2P = float(IP * IP) * (1 - 1e-12), float(I2P * I2P) * (1 - 1e-12)
    report(2, abs(th1 / math.pi - .8356) < 1e-4 and abs(th3 / math.pi - .1923) < 1e-4, "the crossing agrees with the stated point (0.8356 pi, 0.1923 pi)")
    from scipy.integrate import solve_ivp
    q = solve_ivp(lambda _, y: flow_float(y)[0], (0, 2 * P), [th1, 0.0, th3], rtol=1e-12, atol=1e-13, t_eval=[P, 2 * P]).y
    e1 = np.abs(q[:, 0] - [th1 - math.pi, -math.pi, -th3]).max(); z = q[:, 1] - [th1, 0.0, th3]; e2 = np.abs(z - 2 * math.pi * np.round(z / (2 * math.pi))).max()
    report(2, e1 < 1e-7 and e2 < 1e-7, "floating-point check: angles at P are (theta_1-pi, -pi, -theta_3), at 2P they return modulo 2 pi, errors %.0e, %.0e" % (e1, e2))
    print("  certified lower bounds: (int_0^P gamma)^2 >= %.6f, (int_0^2P gamma)^2 >= %.6f" % (GP - 5e-7, G2P - 5e-7))
    # amplitudes of one cell: p = cos th3 cos th1, sin th3 cos th1 = -s, sin th1 = s, with tan th1 = -sin th3
    s3 = math.sin(th3); s = s3 / math.hypot(1, s3); p = -math.cos(th3) / math.hypot(1, s3)
    damp = 1e-15 + 4 * float(rad); dP = 4e-15
    ps = (mp.sin(mp.mpf(c0.numerator) / c0.denominator)); chk = max(abs(mp.mpf(s) - ps / mp.sqrt(1 + ps ** 2)), abs(mp.mpf(p) + mp.sqrt(1 - ps ** 2) / mp.sqrt(1 + ps ** 2)))
    report(2, chk < 3e-16 and abs(Fr(P) - 4 * t0) < Fr(1, 10 ** 15), "stored doubles agree with the certified orbit data")
    amp = (p, s)
    print("\n[3] mirror symmetry and trace formula, tested on small instances")
    ang = np.array([th1, 0.0, th3]); worst = 0
    for L in (6, 9, 12):
        z, nn_ = ring_fidelity(L, P, ang); ch = Chain(L, True); v, e = element(ch, "012" * (L // 3), (1.0, 1.0), P, amp, dP, damp); worst = max(worst, abs(z - v) , abs(nn_ - 1))
    report(3, worst < 1e-9, "ring amplitudes from the tensors and complex exp(-iHT) equal Tr K^n, largest difference %.1e" % worst)
    a, b = (4, 0.6), (3, 0.8); chichi = lambda s_, t_: (0, chi(s_[0])[::-1] + "F" + chi(t_[0]), s_[1], t_[1])
    d1 = evaluate([wG(b, a), chichi(b, a), wO(a, b), wO(b, a), wO(a, shift(b, 1)), wO(b, shift(a, 1))], 2 * P, amp, dP, damp)
    cr = lambda s_, t_: (0, phi(s_[0])[::-1] + "F" + Aw(2) + "F" + chi(t_[0]), s_[1], t_[1])
    d2 = evaluate([cr(a, b), cr(b, a)], 2 * P, amp, dP, damp)
    diff = max(abs(d1[wG(b, a)][0] - d1[chichi(b, a)][0]), abs(d1[wO(a, b)][0] - d1[wO(b, a)][0]), abs(d1[wO(a, shift(b, 1))][0] - d1[wO(b, shift(a, 1))][0]), abs(d2[cr(a, b)][0] - d2[cr(b, a)][0]))
    gap, cnt = dense_check(2 * P, amp, dP, damp)
    report(3, gap < 1e-9, "%d matrix elements of short words with end rates agree with dense exponentials within their error bounds + 1e-9 (excess %.1e)" % (cnt, gap))
    report(3, diff < 1e-9, "K^T = U K U on four pairs of matrix elements, largest difference %.1e" % diff)
    print("\n[4] physical period P")
    fP = certify("T=P", P, 3, seeds(4, (1.0,)), False, amp, dP, damp)
    report(4, fP is not None and fP[0] < GP, "f_P <= %s < %.6f <= (int gamma)^2" % ("%.6f" % (fP[0] + 5e-7) if fP else None, GP - 5e-7))
    print("\n[5] angle period 2P")
    S = [x for x in seeds(5, (0.6, 0.8, 1.0)) if x != (1, 1.0)]
    f2 = certify("T=2P", 2 * P, 5, S, True, amp, 2 * dP, damp)
    report(5, f2 is not None and f2[0] < G2P, "f_2P <= %s < %.6f <= (int gamma)^2" % ("%.6f" % (f2[0] + 5e-7) if f2 else None, G2P - 5e-7))
    print("\n[6] controls and consistency")
    for T, fb, nm in ((P, fP, "P"), (2 * P, f2, "2P")):
        vals = []
        for L in (15, 18):
            ch = Chain(L, True); v, _ = element(ch, "012" * (L // 3), (1.0, 1.0), T, amp, dP, damp); vals.append(-2 * math.log(abs(v)) / L)
        est = vals[1]
        report(6, fb is not None and fb[1] <= est <= fb[0], "exact ring of 18 sites at T=%s: -log F_L / L = %.6f, inside the certified range for f_T" % (nm, est))
    bad = certify("control", 2 * P, 3, seeds(2, (1.0,)), False, amp, dP, damp, False); report(6, bad is None, "negative control: a poor trial space at T=2P is rejected")
    bad = certify("control", P / 2, 3, seeds(4, (1.0,)), False, amp, dP, damp, False); tgt = float((2 * low) ** 2)
    report(6, bad is None or bad[0] > tgt, "negative control: at T=P/2, where the state does not return, the inequality is not certified")
    x, _ = shoot(start_c(0.192329424923978), Fr(3.5532216054647208) / 4); miss = x[0].v - PI.divint(2)
    report(6, miss.a > 0 or miss.b < 0, "negative control: the nearby point 0.1923294 pi with period 3.5532216 does not close, miss %.1e" % abs(float(miss.lo())))
    names = {1: "closed forms of the TDVP flow and of gamma", 2: "periodic orbit exists near the stated point, leakage integral bounded below", 3: "trace formula and mirror symmetry of the transfer operator (numerical test on small instances, proof in proof.md, Section 4)",
             4: "limit f_P exists and f_P <= (int_0^P gamma)^2", 5: "limit f_2P exists and f_2P <= (int_0^2P gamma)^2", 6: "consistency with exact rings and negative controls"}
    print(); allok = True
    for k in sorted(names):
        ok = all(RESULT.get(k, [False])); allok &= ok; print("CLAIM %d: %s  %s" % (k, "PASS" if ok else "FAIL", names[k]))
    print("total time %.0f s" % (time.time() - T00)); return 0 if allok else 1
def start_c(x):
    q = mp.mpf(x) * mp.pi; return mpf_to_I(q)
if __name__ == "__main__": sys.exit(main())
