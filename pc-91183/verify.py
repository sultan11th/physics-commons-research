#!/usr/bin/env python3
"""Independent check of the proof that T_6 = T_*.  Run: python3 -I verify.py   (numpy and mpmath needed)
The tree of cells is read from tree.txt.xz.  For each leaf this program computes its own multipliers with its own
solver and then checks a weak-duality inequality with explicit rounding margins.  Nothing from the search is trusted."""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_k] = "1"
import sys, time, lzma, json
from math import isqrt
from fractions import Fraction as Fr
import numpy as np
from mpmath import mp, mpf, iv, matrix

HERE = os.path.dirname(os.path.abspath(__file__))
SIGNS = [[1] + [1 if m >> k & 1 else -1 for k in range(5)] for m in range(31)]      # P_c = (1/2) sum s_ci p_i
L_LO = 3.7289322                                                                     # target of the tree, below L_*
R_LOC = Fr(2, 100)                                                                   # radius of the local theorem
ok = {}
T0 = time.time()

# ---------------------------------------------------------------- Claims 1 and 2: the event and the local theorem
GAUGE = [(0, 2), (1, 0), (1, 2)] + [(i, k) for i in (2, 3, 4) for k in range(3)]     # 12 free coordinates

class Iv:
    """interval [lo, hi] * 2^-B with integer end points, every operation rounded outward; written for this proof"""
    B = 400
    __slots__ = ("lo", "hi")
    def __init__(self, lo, hi):
        self.lo, self.hi = lo, hi
    @staticmethod
    def of(v):
        if isinstance(v, Iv):
            return v
        f = Fr(v)
        n = f.numerator << Iv.B
        return Iv(n // f.denominator, -(-n // f.denominator))
    def __neg__(s):
        return Iv(-s.hi, -s.lo)
    def __add__(s, o):
        o = Iv.of(o)
        return Iv(s.lo + o.lo, s.hi + o.hi)
    __radd__ = __add__
    def __sub__(s, o):
        return s + (-Iv.of(o))
    def __rsub__(s, o):
        return Iv.of(o) + (-s)
    def __mul__(s, o):
        o = Iv.of(o)
        q = (s.lo * o.lo, s.lo * o.hi, s.hi * o.lo, s.hi * o.hi)
        return Iv(min(q) >> Iv.B, -((-max(q)) >> Iv.B))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = Iv.of(o)
        if o.lo <= 0 <= o.hi:
            raise ZeroDivisionError("interval contains zero")
        up = 1 << 2 * Iv.B
        return s * Iv(up // o.hi, -(-up // o.lo))
    def __rtruediv__(s, o):
        return Iv.of(o) / s
    def __pow__(s, n):
        r = Iv.of(1)
        for _ in range(n):
            r = r * s
        return r
    def sqrt(s):
        if s.lo < 0:
            raise ValueError("sqrt of a negative number")
        h = s.hi << Iv.B
        r = isqrt(h)
        return Iv(isqrt(s.lo << Iv.B), r if r * r == h else r + 1)
    a = property(lambda s: Fr(s.lo, 1 << Iv.B))
    b = property(lambda s: Fr(s.hi, 1 << Iv.B))
    mid = property(lambda s: (s.a + s.b) / 2)

def cos_iv(r):
    """cosine of a rational 0 < r < 1: alternating series between two partial sums"""
    t = [r**0, -r**2 / 2, r**4 / 24, -r**6 / 720, r**8 / 40320, -r**10 / 3628800]
    return Iv(Iv.of(sum(t)).lo, Iv.of(sum(t[:-1])).hi)

class Own:                                                                           # the arithmetic used by the proof
    name = "own integer intervals"
    of, sqrt, cos = staticmethod(Iv.of), staticmethod(Iv.sqrt), staticmethod(cos_iv)
    ball = staticmethod(lambda f, r: Iv(Iv.of(f - r).lo, Iv.of(f + r).hi))

class Mp:                                                                            # second run with mpmath intervals
    name = "mpmath intervals"
    of = staticmethod(lambda v: v if isinstance(v, iv.mpf) else iv.mpf(Fr(v).numerator) / Fr(v).denominator)
    sqrt = staticmethod(iv.sqrt)
    cos = staticmethod(lambda r: iv.cos(iv.mpf(r.numerator) / r.denominator))
    ball = staticmethod(lambda f, r: Mp.of(f) + iv.mpf([-1, 1]) * Mp.of(r))

def rows(x, zero):
    """six momenta from the 12 coordinates"""
    p = [[zero] * 3 for _ in range(6)]
    for n, (i, k) in enumerate(GAUGE):
        p[i][k] = x[n]
    p[5] = [-(p[0][k] + p[1][k] + p[2][k] + p[3][k] + p[4][k]) for k in range(3)]
    return p

def dotp(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]

def cutvec(p, c):
    return [sum((SIGNS[c][i] * p[i][k] for i in range(1, 6)), p[0][k]) / 2 for k in range(3)]

def coef(c, n):
    """derivative of P_c in coordinate n is coef * unit vector (coordinate n moves p_i and p_6)"""
    return Fr(SIGNS[c][GAUGE[n][0]] - SIGNS[c][5], 2)

def system(y, act, sqrt, zero, conv):
    """F(x,lam): gradient of L minus sum lam_c |P_c|^2/2, and (|P_c|^2-1)/2; with its Jacobian (symmetric up to sign)"""
    x, lam = y[:12], y[12:]
    p = rows(x, zero)
    ln = [sqrt(dotp(q, q)) for q in p]
    u = [[q[k] / l for k in range(3)] for q, l in zip(p, ln)]
    P = [cutvec(p, c) for c in act]
    n = 12 + len(act)
    F = [zero] * n
    J = [[zero] * n for _ in range(n)]
    for a, (i, k) in enumerate(GAUGE):
        F[a] = u[i][k] - u[5][k]
        for j, c in enumerate(act):
            cf = conv(coef(c, a))
            F[a] = F[a] - lam[j] * cf * P[j][k]
            J[a][12 + j] = -cf * P[j][k]
            J[12 + j][a] = cf * P[j][k]
        for b, (i2, k2) in enumerate(GAUGE):
            h = ((1 if k == k2 else 0) - u[5][k] * u[5][k2]) / ln[5]
            if i == i2:
                h = h + ((1 if k == k2 else 0) - u[i][k] * u[i][k2]) / ln[i]
            if k == k2:
                for j, c in enumerate(act):
                    h = h - lam[j] * conv(coef(c, a) * coef(c, b))
            J[a][b] = h
    for j in range(len(act)):
        F[12 + j] = (dotp(P[j], P[j]) - 1) / 2
    return F, J

def ivpd(A):
    """interval LDL^T: True proves that every symmetric matrix in A is positive definite"""
    n = len(A)
    A = [r[:] for r in A]
    for j in range(n):
        if not A[j][j].a > 0:
            return False
        for i in range(j + 1, n):
            f = A[i][j] / A[j][j]
            for k in range(j + 1, i + 1):
                A[i][k] = A[i][k] - f * A[k][j]
                A[k][i] = A[i][k]
    return True

def explicit(a, c, sqrt):
    """length L = f(a, c) of the event with ten ties that is determined by a = |p_1| and c = z(p_2) (proof.md, Section 3.1)"""
    b2 = 1 - (a + c) ** 2
    be = (1 - a * a - 3 * a * c) / 2
    R = 1 - a * a / 4
    M = b2 * R - be * be
    bd = (be * (1 - a * a) - sqrt(3 * M * (1 - a * a))) / (2 * R)
    return a + sqrt(1 - a * a) + sqrt(1 + 2 * a * c) + sqrt(1 - a * a - 2 * a * c) - c * sqrt((1 - 4 * a * c) / b2) \
        + sqrt(1 + 2 * a * c + 2 * bd)

class Jet:
    """value and the two partial derivatives, for the gradient of explicit()"""
    def __init__(s, v, d):
        s.v, s.d = v, d
    @staticmethod
    def of(o):
        return o if isinstance(o, Jet) else Jet(o, (0, 0))
    def __add__(s, o):
        o = Jet.of(o)
        return Jet(s.v + o.v, tuple(x + y for x, y in zip(s.d, o.d)))
    __radd__ = __add__
    def __neg__(s):
        return s * (-1)
    def __sub__(s, o):
        return s + Jet.of(o) * (-1)
    def __rsub__(s, o):
        return Jet.of(o) + s * (-1)
    def __mul__(s, o):
        o = Jet.of(o)
        return Jet(s.v * o.v, tuple(s.v * y + x * o.v for x, y in zip(s.d, o.d)))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = Jet.of(o)
        q = s.v / o.v
        return Jet(q, tuple((x - q * y) / o.v for x, y in zip(s.d, o.d)))
    def __pow__(s, n):
        return s * s if n == 2 else NotImplemented

def jsqrt(sqrt):
    def g(o):
        r = sqrt(o.v)
        return Jet(r, tuple(x / (2 * r) for x in o.d))
    return g

def local_part():
    mp.dps = iv.dps = 120
    d = json.load(open(os.path.join(HERE, "event.json")))
    act = d["active_cuts"]
    y0 = [Fr(s) for s in d["x"] + d["lambda"]]
    F, J = system([mpf(v.numerator) / v.denominator for v in y0], act, mp.sqrt, mpf(0), lambda f: mpf(f.numerator) / f.denominator)
    inv = matrix(J) ** -1                                                            # approximate inverse, any matrix is allowed
    C = [[Fr(int(mp.nint(inv[i, k] * mpf(2) ** 330)), 2**330) for k in range(22)] for i in range(22)]
    res = [local_with(X, d, act, y0, C) for X in (Own, Mp)]
    ok[1] = all(r[0] for r in res)
    ok[2] = all(r[0] and r[1] for r in res)
    print("CLAIM 1: %s  the event with ten tied cuts exists, is feasible and has thrust T_*" % ("PASS" if ok[1] else "FAIL"))
    print("CLAIM 2: %s  no other event with all directions within 0.02 rad of the optimum reaches T_*" % ("PASS" if ok[2] else "FAIL"))
    return res[0][2]

def local_with(X, d, act, y0, C):
    of, n, rad = X.of, 22, Fr(1, 10**80)
    zero = of(0)
    CI = [[of(v) for v in r] for r in C]
    box = [X.ball(v, rad) for v in y0]
    Fm, _ = system([of(v) for v in y0], act, X.sqrt, zero, of)
    _, Jb = system(box, act, X.sqrt, zero, of)
    # Krawczyk: K - mid = - C F(mid) + (I - C J(box)) (box - mid) must lie inside [-rad, rad]
    dev = X.ball(Fr(0), rad)
    inside = True
    for i in range(n):
        s = zero
        for k in range(n):
            s = s - CI[i][k] * Fm[k]
            e = of(1 if i == k else 0)
            for l in range(n):
                e = e - CI[i][l] * Jb[l][k]
            s = s + e * dev
        inside &= bool(s.a > -of(rad).a and s.b < of(rad).a)
    p = rows(box[:12], zero)
    lam = box[12:]
    ln = [X.sqrt(dotp(q, q)) for q in p]
    L = sum(ln, zero)
    T = 2 / L
    lt = lambda s, t: bool((of(t) - of(s)).a > 0)                                        # proves s < t
    others = all(lt(dotp(cutvec(p, c), cutvec(p, c)), Fr(95, 100)) for c in range(31) if c not in act)
    frame = lt(zero, p[0][2]) and lt(zero, p[1][0])
    pos = all(lt(Fr(8, 100), v) for v in lam)
    lo = Fr("0.53634655741811263267353775942910512174757717564675")
    val = lt(lo, T) and lt(T, lo + Fr(1, 10**50)) and lt(Fr("3.7289322"), L) and Fr(L_LO) < Fr("3.7289322") + Fr(1, 10**15)
    val = val and lt(Fr(L_LO), L)
    # explicit form: value, critical point, and the sign conditions used in its derivation
    f = explicit(Jet(box[0], (of(1), of(0))), Jet(box[2], (of(0), of(1))), jsqrt(X.sqrt))
    tiny = Fr(1, 10**60)
    expl = all(lt(-tiny, q) and lt(q, tiny) for q in (f.v - L, f.d[0], f.d[1]))
    uy = p[4][1] + p[5][1] / 2
    bd = p[1][0] * p[2][0]
    cen = p[0][2]
    be = (1 - cen * cen - 3 * cen * p[1][2]) / 2
    expl = expl and lt(uy, 0) and lt(p[1][2], 0) and lt(p[4][1], 0) and lt(bd * 2 * (1 - cen * cen / 4), be * (1 - cen * cen)) and lt(0, 1 - cen)
    first = bool(inside and others and frame and pos and val and expl and len(act) == 10)
    print("  [%s] zero isolated within 1e-80: %s, other cuts |P|^2<0.95: %s, multipliers>0.08: %s, 50 digits of T_*: %s, explicit form: %s"
          % (X.name, inside, others, pos, val, expl))

    def local(theta):
        cr = X.cos(R_LOC)
        sig = (1 - cr) * L / cr
        u = [[q[k] / l for k in range(3)] for q, l in zip(p, ln)]
        E = [[[of((1 if GAUGE[a] == (i, k) else 0) - (1 if i == 5 and GAUGE[a][1] == k else 0)) for a in range(12)]
              for k in range(3)] for i in range(6)]                                  # d_i = E_i * (gauge vector)
        D = [[[of(coef(c, a)) if GAUGE[a][1] == k else zero for a in range(12)] for k in range(3)] for c in act]
        gram = lambda M: [[sum((M[k][a] * M[k][b] for k in range(3)), zero) for b in range(12)] for a in range(12)]
        GD, GE = [gram(M) for M in D], [gram(M) for M in E]
        rho = [of(Fr(s)) for s in d["rho"]]
        good = all(lt(q, l) for l, q in zip(ln, rho))
        F = [[sum((lam[j] * GD[j][a][b] for j in range(10)), zero) for b in range(12)] for a in range(12)]
        for i in range(6):
            good = good and ivpd([[rho[i] * rho[i] * F[a][b] - 2 * sig * GE[i][a][b] for b in range(12)] for a in range(12)])
        Q = [[zero] * 12 for _ in range(12)]
        for j, c in enumerate(act):
            P = cutvec(p, c)
            pd = [sum((P[k] * D[j][k][a] for k in range(3)), zero) for a in range(12)]
            th = of(Fr(theta[j]))
            for a in range(12):
                for b in range(12):
                    Q[a][b] = Q[a][b] + lam[j] * (1 - th) / 2 * GD[j][a][b] + th * lam[j] * lam[j] / sig * pd[a] * pd[b]
        for i in range(6):
            ud = [sum((u[i][k] * E[i][k][a] for k in range(3)), zero) for a in range(12)]
            for a in range(12):
                for b in range(12):
                    Q[a][b] = Q[a][b] - (GE[i][a][b] - ud[a] * ud[b]) / (2 * (ln[i] - rho[i]))
        return good and ivpd(Q)
    th = d["theta"]
    good = local(th) and all(0 <= Fr(t) <= 1 for t in th)
    neg = not local(["0"] * 10)
    print("  [%s] local quadratic form positive definite at radius 0.02: %s, control (weights zero) fails as it must: %s" % (X.name, good, neg))
    pf = np.array([[float(Fr(str(d["x"][GAUGE.index((i, k))]))) if (i, k) in GAUGE else 0.0 for k in range(3)] for i in range(5)])
    pf = np.vstack([pf, -pf.sum(0)])
    return first, bool(good and neg), pf / np.linalg.norm(pf, axis=1)[:, None]

# ---------------------------------------------------------------- Claims 3 and 4: the tree of cells
OWN = np.array([0, 1, 1] + [2] * 3 + [3] * 3 + [4] * 3 + [5] * 3)
S = np.array(SIGNS, float)
S15 = S[:, OWN]
OUT = (OWN[:, None] == np.arange(6)[None, :]).astype(float)                          # 15 x 6 incidence
OFF = [0, 1, 3, 6, 9, 12]

def read_tree(path):
    with lzma.open(path, "rt") as f:
        lines = f.read().split("\n")[:4096]
    assert len(lines) == 4096
    return lines

def root_cells():
    """15 generators for each of the 4096 root cells; they cover the canonical domain"""
    e = np.eye(3)
    G = np.zeros((4096, 15, 3))
    octs = np.array([[(-1.0 if s >> k & 1 else 1.0) * e[k] for k in range(3)] for s in range(8)])
    r = np.arange(4096)
    G[:, 0] = e[2]
    G[:, 1] = e[0]
    G[:, 2] = np.where((r & 1)[:, None] == 1, -e[2], e[2])
    b = (r >> 1) & 3
    G[:, 3:6] = octs[(b & 1) | ((b & 2) << 1)]                                       # y >= 0 for particle 3
    for q in range(3):
        G[:, 6 + 3 * q:9 + 3 * q] = octs[(r >> (3 + 3 * q)) & 7]
    return G

def expand(lines):
    """walk the preorder strings, return generators, error bounds and kind of every leaf"""
    side, code, par, level = [], [], [], []
    leaf = []
    for r, s in enumerate(lines):
        stack = [(-1 - r, 0, 0)]                                                     # parent, side, depth
        for ch in s:
            pa, sd, dp = stack.pop()
            idx = len(par)
            par.append(pa); side.append(sd); level.append(dp)
            if ch == "." or ch == "+":
                code.append(-1 if ch == "." else -2)
            else:
                c = ord(ch) - 48 - 26
                if not 0 <= c < 13:
                    raise ValueError("bad symbol")
                code.append(c)
                stack.append((idx, 1, dp + 1))
                stack.append((idx, 0, dp + 1))
        if stack:
            raise ValueError("tree of root %d is not closed" % r)
    par, side, code, level = map(np.array, (par, side, code, level))
    ia = np.array([1] + [OFF[i] + e for i in range(2, 6) for e in range(3)])
    ib = np.array([2] + [OFF[i] + (e + 1) % 3 for i in range(2, 6) for e in range(3)])
    R = root_cells()
    pos = np.zeros(len(par), int)
    Gl, El, Kl = [], [], []
    G = E = None
    order = np.argsort(level, kind="stable")
    bounds = np.searchsorted(level[order], np.arange(level.max() + 2))
    for dp in range(level.max() + 1):
        ids = order[bounds[dp]:bounds[dp + 1]]
        if dp == 0:
            g = R[-1 - par[ids]]
            er = np.zeros((len(ids), 15))
        else:
            q = pos[par[ids]]
            g, er, c, sd = G[q], E[q], code[par[ids]], side[ids]
            k = np.arange(len(ids))
            a, b = ia[c], ib[c]
            w = g[k, a] + g[k, b]
            n = np.sqrt((w * w).sum(1))
            assert n.min() > 1.4
            e2 = (er[k, a] + er[k, b]) / n * (1 + 1e-9) + 2e-15                      # error of the new unit vector
            t = np.where(sd == 0, a, b)                                              # side 0 replaces A, side 1 replaces B
            g[k, t] = w / n[:, None]
            er[k, t] = e2
        cd = code[ids]
        lf = cd < 0
        Gl.append(g[lf]); El.append(er[lf].max(1)); Kl.append(cd[lf])
        pos[ids[~lf]] = np.arange((~lf).sum())
        G, E = g[~lf], er[~lf]
    return np.concatenate(Gl), np.concatenate(El), np.concatenate(Kl), len(par), int(level.max())

def certificate(G, err, y, c, w1, w2, o):
    """Rigorous test.  y (n,31,3), c (n,3), w1 (n,5,3), w2 (n,4,3), o (n,3)>=0 are arbitrary numbers.
    Weak duality: kappa*L <= sum|y_c| for every canonical event in the cell.  Returns True where L < L_LO is proved."""
    nn = lambda a: np.sqrt((a * a).sum(-1))
    By = nn(y).sum(1)
    n1, n2 = nn(w1).sum(1), nn(w2).sum(1)
    Y = np.matmul(0.5 * S.T, y) + c[:, None, :]
    Y[:, 1:] += w1
    Y[:, 2:] += w2
    Y[:, 2:5, 2] -= o
    Y[:, 3:6, 2] += o
    m = (Y[:, OWN] * G).sum(2)
    m[:, 0] -= n1
    m[:, 1:3] -= n2[:, None]
    A = By + nn(c) + n1 + n2 + 2 * o.sum(1)                                          # size of all terms
    kap = m.min(1) - 1e-11 * A                                                       # covers rounding and vertex errors
    good = (o >= 0).all(1) & (err < 1e-12) & np.isfinite(A)
    return good & (kap > 0) & (By * (1 + 1e-11) < kap * L_LO * (1 - 1e-12))

TC = np.zeros((10, 16)); TC[0, 15] = 1; TC[1:6, 0] = 1; TC[6:10, 1:3] = 1
CP = np.zeros((10, 6)); CP[0] = 1; CP[1:6, 1:] = np.eye(5); CP[6:10, 2:] = np.eye(4)
CP15 = CP[:, OWN]
TT = np.einsum("ij,ik->ijk", TC, TC).reshape(10, 256)
SS = np.einsum("ci,cj->cij", S15, S15).reshape(31, 225)
CC = np.einsum("ci,cj->cij", CP15, CP15).reshape(10, 225)
WW = np.concatenate([0.5 * SS, 2 * CC])

def solve_batch(G, err, itmax=90, fac=0.2):
    """barrier method for  max sum a - 3 s  over the relaxed cell problem; returns a flag per cell (True = proved)"""
    N = len(G)
    done = np.zeros(N, bool)
    idx = np.arange(N)
    x = np.full((N, 16), 0.04); x[:, 0] = 0.4; x[:, 1:3] = 0.15; x[:, 15] = 2
    mu = np.full(N, 0.02)
    Gt = G.transpose(0, 2, 1)
    gram = np.matmul(G, Gt)
    Z = np.zeros((N, 3, 16)); Z[:, :, 15] = 1
    for j in range(3):
        Z[:, j, OFF[j + 2]:OFF[j + 2] + 3] = G[:, OFF[j + 2]:OFF[j + 2] + 3, 2]
        Z[:, j, OFF[j + 3]:OFF[j + 3] + 3] = -G[:, OFF[j + 3]:OFF[j + 3] + 3, 2]
    obj = np.ones(16); obj[15] = -3
    di = np.arange(16)

    def state(x, G):
        p = np.matmul(OUT.T, x[:, :15, None] * G)
        v = np.matmul(0.5 * S, p)
        q = 1 - (v * v).sum(2)
        w = np.matmul(CP, p)
        t = x @ TC.T
        qc = t * t - (w * w).sum(2)
        return p, v, q, w, t, qc

    p, v, q, w, t, qc = state(x, G)
    for it in range(itmax):
        n = len(idx)
        ro = np.matmul(Z, x[:, :, None])[:, :, 0]
        A = np.zeros((n, 44, 16))
        A[:, :31, :15] = np.matmul(v, Gt) * S15 / q[:, :, None]
        A[:, 31:41, :15] = -2 * np.matmul(w, Gt) * CP15
        A[:, 31:41] += (2 * t)[:, :, None] * TC
        A[:, 31:41] /= -qc[:, :, None]
        A[:, 41:] = -Z / ro[:, :, None]
        g = A.sum(1) - obj / mu[:, None] - 1 / x
        H = np.matmul(A.transpose(0, 2, 1), A)
        W = np.concatenate([1 / q, 1 / qc], 1) @ WW
        H[:, :15, :15] += W.reshape(n, 15, 15) * gram
        H -= ((2 / qc) @ TT).reshape(n, 16, 16)
        H[:, di, di] = (H[:, di, di] + 1 / (x * x)) * (1 + 1e-13)
        d = np.linalg.solve(H, -g[:, :, None])[:, :, 0]
        dec = np.sqrt(np.maximum(-(g * d).sum(1), 0))
        st = np.where(dec < 0.9, 1.0, np.minimum(1.0, 1.8 / (1 + dec)))
        for tr in range(30):
            xn = x + st[:, None] * d
            new = state(xn, G)
            bad = (xn <= 0).any(1) | (new[2] <= 0).any(1) | (new[5] <= 0).any(1) | (new[4] <= 0).any(1) | \
                  (np.matmul(Z, xn[:, :, None])[:, :, 0] <= 0).any(1)
            if not bad.any():
                break
            st = np.where(bad, st * 0.5, st)
        x = xn
        p, v, q, w, t, qc = new
        near = dec < 0.9
        if near.any():
            k = np.nonzero(near)[0]
            m = mu[k][:, None, None]
            y = 2 * m * v[k] / q[k][:, :, None]
            cw = 2 * m * w[k] / qc[k][:, :, None]
            o = mu[k][:, None] / np.matmul(Z[k], x[k][:, :, None])[:, :, 0]
            good = certificate(G[k], err[k], y, cw[:, 0], cw[:, 1:6], cw[:, 6:10], o)
            mu[k] = np.where(mu[k] > 1e-9, mu[k] * fac, mu[k])
            if good.any():
                done[idx[k[good]]] = True
                keep = np.ones(n, bool); keep[k[good]] = False
                idx, x, mu, G, Gt, gram, Z, err = idx[keep], x[keep], mu[keep], G[keep], Gt[keep], gram[keep], Z[keep], err[keep]
                p, v, q, w, t, qc = p[keep], v[keep], q[keep], w[keep], t[keep], qc[keep]
                if len(idx) == 0:
                    break
    return done, it + 1

def near_optimum(G, u):
    """all generators within R_LOC of the optimal directions, for one of the two labelled images"""
    c = np.cos(float(R_LOC)) + 1e-10
    res = np.zeros(len(G), bool)
    for perm in ([0, 1, 2, 3, 4, 5], [0, 1, 2, 4, 3, 5]):
        res |= ((G * u[perm][OWN]).sum(2) >= c).all(1)
    return res

def canonical(p):
    """canonical frame of an event: p1 longest on +z, p2 second longest in y=0, x>=0, then sorted by z, y3>=0"""
    p = p[np.argsort(-np.linalg.norm(p, axis=1), kind="stable")]
    e3 = p[0] / np.linalg.norm(p[0])
    e1 = p[1] - (p[1] @ e3) * e3
    e1 /= np.linalg.norm(e1)
    p = p @ np.array([e1, np.cross(e3, e1), e3]).T
    p[2:] = p[2:][np.argsort(-p[2:, 2], kind="stable")]
    if p[2, 1] < 0:
        p[:, 1] *= -1
    return p / np.linalg.norm(0.5 * S @ p, axis=1).max()

def inside(G, p, tol=1e-9):
    """which cells contain the canonical event p"""
    hit = np.ones(len(G), bool)
    for i, o in enumerate(OFF[2:], 2):
        a, b, c = G[:, o], G[:, o + 1], G[:, o + 2]
        dt = (np.cross(a, b) * c).sum(1)
        for u, v in ((a, b), (b, c), (c, a)):
            hit &= (np.cross(u, v) @ p[i]) * np.sign(dt) >= -tol
    a, b = G[:, 1], G[:, 2]                                       # arc in the plane y = 0
    dt = np.sign(a[:, 2] * b[:, 0] - a[:, 0] * b[:, 2])
    hit &= (a[:, 2] * p[1, 0] - a[:, 0] * p[1, 2]) * dt >= -tol
    hit &= (p[1, 2] * b[:, 0] - p[1, 0] * b[:, 2]) * dt >= -tol
    return hit

def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else None       # optional: only the first LIMIT leaves (quick look)
    ustar = local_part()
    print("  [%.0f s]" % (time.time() - T0), flush=True)
    # Claim 3: structure
    lines = read_tree(os.path.join(HERE, "tree.txt.xz"))
    G, err, kind, nodes, depth = expand(lines)
    loc = kind == -2
    near = bool(near_optimum(G[loc], ustar).all())
    try:                                                          # control: a tree with one leaf removed must be refused
        k = max(range(4096), key=lambda r: len(lines[r]))
        expand([lines[k][:-1]])
        ctrl = False
    except ValueError:
        ctrl = True
    rng = np.random.default_rng(2026)
    cover = True
    for t in range(60):                                           # random events must be found in some leaf
        q = rng.normal(size=(6, 3)) * rng.uniform(0.05, 1, size=(6, 1))
        q -= q.mean(0)
        cover &= bool(inside(G, canonical(q)).any())
    ok[3] = bool(near and ctrl and cover and err.max() < 1e-12 and len(lines) == 4096)
    print("  roots 4096, nodes %d, leaves %d, of them %d near the optimum, depth %d, vertex error < %.1e" % (nodes, len(G), loc.sum(), depth, err.max()))
    print("  marked leaves lie in the ball:", near, "  control (truncated tree) refused:", ctrl, "  60 random events located:", cover)
    print("CLAIM 3: %s  the leaves cover every canonical event, marked leaves lie in the ball of Claim 2" % ("PASS" if ok[3] else "FAIL"))
    print("  [%.0f s]" % (time.time() - T0), flush=True)
    # Claim 4: every other leaf
    ids = np.nonzero(~loc)[0]
    if limit:
        ids = np.random.default_rng(1).permutation(ids)[:limit]
    failed = 0
    for s in range(0, len(ids), 1000):
        q = ids[s:s + 1000]
        r, _ = solve_batch(G[q], err[q])
        if not r.all():                                           # slower schedule for cells that were not settled
            q = q[~r]
            r, _ = solve_batch(G[q], err[q], itmax=200, fac=0.6)
        failed += int((~r).sum())
        if s % 100000 == 0:
            print("  leaves done %d, failed %d  [%.0f s]" % (s + len(q), failed, time.time() - T0), flush=True)
    r, _ = solve_batch(G[loc], err[loc])
    star = near_optimum(G, ustar) & inside(G, ustar)
    r2 = r[(star[loc])]
    ctrl = bool(len(r2) and not r2.any())                         # cells that contain the optimum can never be excluded
    ok[4] = failed == 0 and ctrl and limit is None
    print("  leaves checked %d, not proved %d" % (len(ids), failed))
    print("  control: %d cells containing the optimum, excluded by the same test: %d (must be 0)" % (len(r2), int(r2.sum())))
    print("CLAIM 4: %s  every other leaf satisfies L < %.7f < L_*" % ("PASS" if ok[4] else "FAIL", L_LO))
    # Claim 5: follows from Claims 1 to 4 (proof.md, Section 7)
    ok[5] = all(ok[k] for k in (1, 2, 3, 4))
    print("CLAIM 5: %s  T_6 = T_* = 0.536346557418112632673..., tau_max = 0.463653442581887367326..., unique minimiser" % ("PASS" if ok[5] else "FAIL"))
    print("time %.0f s" % (time.time() - T0))
    sys.exit(0 if all(ok.values()) else 1)

if __name__ == "__main__":
    main()
