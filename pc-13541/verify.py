#!/usr/bin/env python3
"""Checker for: the pair of Eq. (79) of arXiv:1906.00448 minimises eta_p over all pairs of orthonormal bases of C^3.

Run from this folder:  python3 -I verify.py        (one core, needs numpy; mpmath is used only in tests)
Certificate: tree.txt (the subdivision tree of the cover). Section numbers refer to proof.md.

Arithmetic.
  * Angles are integers in units 2^-60 (exact dyadic rationals).
  * sin, cos and all products of them are integers in units 2^-100 (Python integers).
  * Parent measurements are G = L L^dagger with L integer in units 2^-26, so positivity is exact
    and all marginal sums are exact in int64 (units 2^-52).
  * Floating point is used to FIND L (nothing is assumed about its quality) and for final sums of
    non-negative terms, which are inflated by the factor UP.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys, time, math, itertools
from fractions import Fraction as Fr
import numpy as np

UP = 1 + 1e-9
PB = 100; ONE = 1 << PB            # fixed point for trigonometric quantities
AU = 60                            # angle unit 2^-60
T0 = time.time()

# ------------------------------------------------------------------ certified elementary functions
def sincos_int(X):
    """X: object array of integers (angle in units 2^-60, |angle| < 3.3). Returns sin, cos in units 2^-100.
    Taylor to order 47. Truncation < 3.3^48/48! < 2^-120. Each floor is off by < 1 unit, errors are
    amplified by at most e^3.3 < 28, so the total error is < 48*3*28 units < 2^-87."""
    X = np.asarray(X, dtype=object) * (1 << (PB - AU))
    X2 = (X * X) >> PB
    c = np.zeros_like(X) + ONE; s = X.copy(); tc = c.copy(); ts = s.copy()
    for k in range(1, 24):
        tc = -((tc * X2) >> PB) // ((2 * k - 1) * (2 * k)); c = c + tc
        ts = -((ts * X2) >> PB) // ((2 * k) * (2 * k + 1)); s = s + ts
    return s, c

def sincos_tab(X):
    X = np.asarray(X); u, inv = np.unique(X.astype(np.int64), return_inverse=True)
    s, c = sincos_int(u.astype(object)); inv = inv.reshape(X.shape)
    return s[inv], c[inv]

def pi_int(bits):
    """pi in units 2^-bits by Machin's formula, error < 2^-(bits-3)"""
    g = 64; one = 1 << (bits + g)
    def atinv(n):
        t = one // n; s = t; k = 1; n2 = n * n
        while t:
            t //= n2; k += 2; s += (-1) ** (k // 2) * (t // k)
        return s
    return (4 * (4 * atinv(5) - atinv(239))) >> g

def mul(a, b): return (a * b) >> PB
class CV:
    """complex arrays with fixed point parts (object integers)"""
    __slots__ = ("r", "i")
    def __init__(s, r, i): s.r = r; s.i = i
    def __mul__(s, o): return CV(mul(s.r, o.r) - mul(s.i, o.i), mul(s.r, o.i) + mul(s.i, o.r))
    def __add__(s, o): return CV(s.r + o.r, s.i + o.i)
    def __sub__(s, o): return CV(s.r - o.r, s.i - o.i)
    def sc(s, x): return CV(mul(s.r, x), mul(s.i, x))
    def conj(s): return CV(s.r, -s.i)
    def neg(s): return CV(-s.r, -s.i)

# ------------------------------------------------------------------ Hermitian basis and solver (floating point, heuristic)
def herm_basis():
    E = []
    for i in range(3):
        m = np.zeros((3, 3), complex); m[i, i] = 1; E.append(m)
    for i in range(3):
        for j in range(i + 1, 3):
            m = np.zeros((3, 3), complex); m[i, j] = m[j, i] = 1 / np.sqrt(2); E.append(m)
            m = np.zeros((3, 3), complex); m[i, j] = 1j / np.sqrt(2); m[j, i] = -1j / np.sqrt(2); E.append(m)
    return np.array(E)
E9 = herm_basis(); TR = np.einsum('kii->k', E9).real
def H(X): return np.conj(np.swapaxes(X, -1, -2))
E9c = E9.conj().reshape(9, 9)
def tovec(M): return (M.reshape(M.shape[:-2] + (9,)) @ E9c.T).real
def tomat(v): return (v @ E9.reshape(9, 9)).reshape(v.shape[:-1] + (3, 3))
def reduced_basis():
    T = np.zeros((14, 54))
    for s in range(6): T[s, 9 * s:9 * s + 9] = TR
    KB = np.linalg.svd(TR[None])[2][1:]
    for k in range(8):
        for s in range(6): T[6 + k, 9 * s:9 * s + 9] = KB[k] * (1 if s < 3 else -1)
    return np.linalg.svd(T)[2][14:].T
QB = reduced_basis()                                   # 54 x 40
QAB = np.array([[QB[9 * a:9 * a + 9] + QB[27 + 9 * b:36 + 9 * b] for b in range(3)] for a in range(3)])  # S_ab = I/3 + QAB z
ST = 0.15
def find_parent(TA, TB, gap):
    """Barrier method for min (sum p + sum q)/2. Returns L (K,3,3,3,3) with sum L L^dag close to feasible."""
    K = len(TA); mus = np.broadcast_to(np.asarray(gap, float) / 27., (K,)).copy(); z = np.zeros((K, 40))
    c = np.concatenate([tovec(TA).reshape(K, 27), tovec(TB).reshape(K, 27)], 1) @ QB
    mu = np.maximum(0.1, mus); act = np.arange(K); out = np.zeros((K, 3, 3, 3, 3), complex); eye = np.eye(3)
    for it in range(200):
        if len(act) == 0: break
        S = tomat(np.einsum('abkl,nl->nabk', QAB, z[act], optimize=True)) + eye / 3
        Li = np.linalg.inv(np.linalg.cholesky(S))       # S^-1 = Li^dag Li
        LE = np.einsum('nabij,kjl->nabkil', Li, E9, optimize=True)
        W = LE @ H(Li)[:, :, :, None]                    # Li E_k Li^dag
        J = tovec(W)                                     # n,3,3,k,9
        V = np.swapaxes(J, -1, -2) @ QAB                 # n,3,3,9,40
        V = V.reshape(len(act), 81, 40)
        g = c[act] / mu[act, None] - np.tile(TR, 9) @ V
        Hs = np.swapaxes(V, 1, 2) @ V
        dz = -np.linalg.solve(Hs, g[..., None])[..., 0]
        dec = np.sqrt(np.maximum(0, -np.einsum('ni,ni->n', g, dz)))
        fin = (mu[act] <= mus[act] * (1 + 1e-12)) & (dec < 0.3)
        if fin.any():
            f = np.where(fin)[0]
            D = tomat((V[f] @ dz[f][..., None]).reshape(len(f), 3, 3, 9))
            C = np.linalg.cholesky(eye - D)
            out[act[f]] = np.sqrt(mu[act[f]])[:, None, None, None, None] * (H(Li[f]) @ C)
        step = np.where(dec < 0.25, 1, 1 / (1 + dec)); z[act] += dz * step[:, None]
        adv = act[(~fin) & (dec < 0.5)]; mu[adv] = np.maximum(mu[adv] * ST, mus[adv])
        act = act[~fin]
    return out

# ------------------------------------------------------------------ rigorous upper bound from L (Lemma 2)
QS = 1 << 26; Q2 = 1 << 52
def primal_bound(L, TAi, TBi):
    """L float (K,3,3,3,3). TAi=(re,im), TBi=(re,im): int64 arrays (K,3,3,3) in units 2^-52 with sum_a TA = sum_b TB exactly.
    Entries of TA, TB are within 2^-50 of the true tuple. Returns certified upper bounds of R (float)."""
    K = len(L)
    x = np.rint(L.real * QS).astype(np.int64); y = np.rint(L.imag * QS).astype(np.int64)
    assert max(abs(x).max(), abs(y).max()) < (1 << 28)
    xt = np.swapaxes(x, -1, -2); yt = np.swapaxes(y, -1, -2)
    Gr = x @ xt + y @ yt; Gi = y @ xt - x @ yt          # exact, G = L L^dag >= 0
    I = np.eye(3, dtype=np.int64)
    Dr = Gr.sum(2) - TAi[0]; Di = Gi.sum(2) - TAi[1]; Fr_ = Gr.sum(1) - TBi[0]; Fi = Gi.sum(1) - TBi[1]
    p = np.trunc(np.trace(Dr, axis1=-2, axis2=-1) / 3).astype(np.int64)
    q = np.trunc(np.trace(Fr_, axis1=-2, axis2=-1) / 3).astype(np.int64)
    q[:, 2] = p.sum(1) - q[:, 0] - q[:, 1]
    Dr = Dr - p[..., None, None] * I; Fr_ = Fr_ - q[..., None, None] * I
    Sr = Dr.sum(1); Si = Di.sum(1)
    assert (Sr == Fr_.sum(1)).all() and (Si == Fi.sum(1)).all()
    assert max(abs(Dr).max(), abs(Di).max(), abs(Fr_).max(), abs(Fi).max()) < (1 << 58)
    Zr = 3 * (Dr[:, :, None] + Fr_[:, None]) - Sr[:, None, None]; Zi = 3 * (Di[:, :, None] + Fi[:, None]) - Si[:, None, None]
    nz = np.sqrt((Zr.astype(float) ** 2 + Zi.astype(float) ** 2).sum((-1, -2))).sum((1, 2)) / (9. * Q2)
    return p.sum(1) / float(Q2) + nz * UP + 1e-12

def to52(a, err=None):
    """fixed point 2^-100 (object) -> int64 units 2^-52 (rounded down, off by < 1 unit)"""
    return (a >> (PB - 52)).astype(np.int64)

def outer52(v):
    """|v><v| for CV vector (K,n,3) -> int64 (re,im)"""
    a = CV(v.r[..., :, None], v.i[..., :, None]); b = CV(v.r[..., None, :], -v.i[..., None, :]); m = a * b
    return m

# ------------------------------------------------------------------ chart (Section 4)
def rows_to_vec(comps):  # list of 3 CV (K,n)
    return CV(np.stack([c.r for c in comps], -1), np.stack([c.i for c in comps], -1))
def rl(x): return CV(x, x * 0)
def basis_vectors(X):
    """X int64 (K,4) angles (a,b,c,delta) in units 2^-60. Columns u_b of U=R23(c)G(delta)R13(b)R12(a). CV (K,3,3) [k,b,i]"""
    s, c = sincos_tab(X); sa, sb, sc, sd = s.T; ca, cb, cc, cd = c.T
    o = sa * 0; e = CV(cd, sd)
    # R12 e_b: (ca,-sa,0),(sa,ca,0),(0,0,1); R13: x1=cb x1+sb x3, x3=-sb x1+cb x3
    x1 = np.stack([mul(cb, ca), mul(cb, sa), sb], 1); x2 = np.stack([-sa, ca, o], 1)
    x3 = np.stack([-mul(sb, ca), -mul(sb, sa), cb], 1)
    y3 = CV(cd[:, None], sd[:, None]).sc(x3)
    y2 = rl(x2); C = cc[:, None]; S = sc[:, None]
    return rows_to_vec([rl(x1), y2.sc(C) + y3.sc(S), y3.sc(C) - y2.sc(S)])
def projective_target(X):
    u = basis_vectors(X); m = outer52(u); r = to52(m.r); i = to52(m.i)
    r = (r + np.swapaxes(r, -1, -2)) // 2;
    # exact Hermitian symmetry and exact completeness
    iu = np.triu(np.ones((3, 3), dtype=np.int64), 1); i = i * iu; i = i - np.swapaxes(i, -1, -2)
    I = np.eye(3, dtype=np.int64) * Q2
    r[:, 0] = I - r[:, 1] - r[:, 2]; i[:, 0] = -i[:, 1] - i[:, 2]
    return r, i
A_INT = np.array([np.outer(np.eye(3, dtype=np.int64)[a], np.eye(3, dtype=np.int64)[a]) for a in range(3)]) * Q2
def upper_R(X, gap, chunk=400):
    out = []
    for k in range(0, len(X), chunk):
        x = X[k:k + chunk]; r, i = projective_target(x); K = len(x)
        TA = np.broadcast_to(A_INT, (K, 3, 3, 3)); TB = (r + 1j * i) / Q2
        L = find_parent(TA / Q2, TB, gap); out.append(primal_bound(L, (TA, TA * 0), (r, i)))
    return np.concatenate(out)

# ------------------------------------------------------------------ remainder tuples (Section 5)
ETA_DEN = 64
def curvature(X, etak):
    """C_i = -d^2F/dx_i^2 at the points X (units 2^-60) for the split frame with theta=1/2, eta=etak/64.
    returns (CA, CB): lists over i=a,b,c,delta of CV matrices (K,3,3,3) or None if zero"""
    a, b, c, d = X.T; half = lambda t: t // 2
    assert (b % 2 == 0).all() and (d % ETA_DEN == 0).all()
    s, co = sincos_tab(np.stack([a, b // 2, c, d // ETA_DEN * etak, d // ETA_DEN * (ETA_DEN - etak)], 1))
    sa, sb, sc, s1, s2 = s.T; ca, cb, cc, c1, c2 = co.T; o = sa * 0; one = o + ONE
    n = lambda *t: np.stack(t, 1)
    eta = etak.astype(object) * (ONE // ETA_DEN)
    def side(vecs, phase_comp, ph, e, sgn):
        """vecs: list (order 0,1,2) of real vectors (x1,x2,x3) each (K,3) for the block angle.
        then a phase on component phase_comp, then the rotation in the plane (1,3) by sgn*b/2."""
        S = (sb * sgn)[:, None]; C = cb[:, None]; P = CV(ph.r[:, None], ph.i[:, None]); ez = e[:, None]
        def phase(v, k):
            v = [rl(t) for t in v]; w = v[phase_comp] * P
            if k == 1: w = CV(-w.i, w.r).sc(ez * (1 if phase_comp == 0 else -1))   # +i e or -i e
            if k == 2: w = w.sc(ez).sc(ez).neg()
            z = [CV(t.r * 0, t.i * 0) for t in v] if k else v
            z[phase_comp] = w; return z
        def rot(v, k):
            # R(t) x = (C x1 + S x3, x2, C x3 - S x1), t = sgn*b/2, derivative with respect to b brings sgn/2
            x1, x2, x3 = v
            if k == 0: return rows_to_vec([x1.sc(C) + x3.sc(S), x2, x3.sc(C) - x1.sc(S)])
            h = lambda t: CV(t.r >> 1, t.i >> 1)
            if k == 1:
                u = rows_to_vec([h(x3.sc(C) - x1.sc(S)), CV(x2.r * 0, x2.i * 0), h((x1.sc(C) + x3.sc(S)).neg())])
                return u if sgn == 1 else u.neg()
            u = [x1.sc(C) + x3.sc(S), CV(x2.r * 0, x2.i * 0), x3.sc(C) - x1.sc(S)]
            return rows_to_vec([h(h(t)).neg() for t in u])
        v0 = rot(phase(vecs[0], 0), 0)
        def neg2(v1, v2):
            m = outer_(v2, v0); m1 = outer_(v1, v1); mt = CV(np.swapaxes(m.r, -1, -2), -np.swapaxes(m.i, -1, -2))
            return CV(-(m.r + mt.r + 2 * m1.r), -(m.i + mt.i + 2 * m1.i))
        blk = neg2(rot(phase(vecs[1], 0), 0), rot(phase(vecs[2], 0), 0))
        bb = neg2(rot(phase(vecs[0], 0), 1), rot(phase(vecs[0], 0), 2))
        dd = neg2(rot(phase(vecs[0], 1), 0), rot(phase(vecs[0], 2), 0))
        return blk, bb, dd
    # A side: v_a = R13(b/2)^T G(eta d)^dag R23(c)^T e_a ; rows of R23: e1, (0,cc,sc), (0,-sc,cc)
    VA = [[n(one, o, o), n(o, cc, -sc), n(o, sc, cc)], [n(o, o, o), n(o, -sc, -cc), n(o, cc, -sc)], [n(o, o, o), n(o, -cc, sc), n(o, -sc, -cc)]]
    cA, bA, dA = side(VA, 2, CV(c1, -s1), eta, -1)
    # B side: w_b = R13(b/2) D1((1-eta)d) R12(a) e_b ; columns (ca,-sa,0),(sa,ca,0),e3
    VB = [[n(ca, sa, o), n(-sa, ca, o), n(o, o, one)], [n(-sa, ca, o), n(-ca, -sa, o), n(o, o, o)], [n(-ca, -sa, o), n(sa, -ca, o), n(o, o, o)]]
    aB, bB, dB = side(VB, 0, CV(c2, s2), ONE - eta, 1)
    return [None, bA, cA, dA], [aB, bB, None, dB]
def outer_(u, v):
    return CV(u.r[..., :, None], u.i[..., :, None]) * CV(v.r[..., None, :], -v.i[..., None, :])

def sin2_upper(hi):
    """upper bound of sup sin(2t), 0<=t<=hi (hi in units 2^-60)"""
    s, _ = sincos_tab(np.minimum(2 * hi, int(1.57 * 2 ** AU))); return np.where(2 * hi < int(1.57 * 2 ** AU), s.astype(float) / ONE + 1e-12, 1.0)
def eta_choice(hi):
    sa = np.sqrt(np.maximum(np.sin(2 * hi[:, 0] / 2. ** AU), 1e-12)); sc = np.sqrt(np.maximum(np.sin(2 * hi[:, 2] / 2. ** AU), 0))
    return np.clip(np.rint(ETA_DEN * sa / (sa + sc)), 0, ETA_DEN).astype(np.int64)
def deviation(w, s2a, s2c, eta):
    """bound of R of sum m_i (C_i(y_i) - C_i(centre)), y_i in the box (Lemma 6)"""
    m = w ** 2 / 2; tot = 0
    for i, e, s2 in ((2, eta, s2c), (0, 1 - eta, s2a)):
        wi, wb, wd = w[:, i], w[:, 1], w[:, 3]
        ci = m[:, i] * (4 * wi + 2 * wb + 2 * e * s2 * wd)
        cb = m[:, 1] * (0.5 * wb + wi + e * s2 / 2 * wd)
        cd = m[:, 3] * (e ** 2 * wi + e ** 2 * s2 / 2 * wb + e ** 3 * s2 / 2 * wd)
        tot = tot + 2 * (ci + cb + cd) + m[:, 1] * 0.5 * wb
    return tot * UP
CORN = [np.array(t) for t in itertools.product([0, 1], repeat=4) if any(t)]
WS = 1 << 20
def remainder(X, W, allowed, gap, chunk=300):
    """certified bound of the interpolation remainder on boxes with centre X, half widths W (units 2^-60).
    Any value <= allowed is good enough, so corners whose additive bound is <= allowed are not solved."""
    out = []; ns = 0
    for k in range(0, len(X), chunk):
        x = X[k:k + chunk]; wi = W[k:k + chunk]; al = allowed[k:k + chunk]; K = len(x)
        w = wi / 2. ** AU * UP; hi = x + wi; ek = eta_choice(hi); eta = ek / ETA_DEN
        s2a = sin2_upper(hi[:, 0]); s2c = sin2_upper(hi[:, 2])
        dev = deviation(w, s2a, s2c, eta); m = w ** 2 / 2 * UP
        cn = np.stack([4 + 0 * eta, 3 + 0 * eta, 4 + 0 * eta, eta ** 2 * s2c + (1 - eta) ** 2 * s2a], 1) * UP       # Lemma 5
        best = np.zeros(K); todo = []
        sc = (cn * m).sum(1); mi = np.ceil(m * UP / sc[:, None] * WS).astype(np.int64)         # m_i <= M_i := mi*sc/2^20
        rc = cn * mi * sc[:, None] / WS * UP                                         # additive bound at the corner values M_i
        for bits in CORN:
            add = (rc * bits).sum(1) * UP; easy = add + dev <= al
            best = np.where(easy, np.maximum(best, add), best)
            j = np.where(~easy)[0]
            if len(j): todo.append(np.stack([j] + [np.full(len(j), t) for t in bits], 1))
        if todo:
            todo = np.concatenate(todo); ns += len(todo)
            uj, inv = np.unique(todo[:, 0], return_inverse=True); CA, CB = curvature(x[uj], ek[uj])
            def comb(Cs):
                r = 0; im = 0
                for i in range(4):
                    if Cs[i] is None: continue
                    f = (mi[todo[:, 0], i] * todo[:, 1 + i]).astype(object)[:, None, None, None]
                    r = r + Cs[i].r[inv] * f; im = im + Cs[i].i[inv] * f
                r = (r >> (PB - 52 + 20)).astype(np.int64); im = (im >> (PB - 52 + 20)).astype(np.int64)
                iu = np.triu(np.ones((3, 3), dtype=np.int64)); r = r * iu; r = r + np.swapaxes(r * (1 - np.eye(3, dtype=np.int64)), -1, -2)
                im = im * (iu - np.eye(3, dtype=np.int64)); im = im - np.swapaxes(im, -1, -2)
                r[:, 0] = -r[:, 1] - r[:, 2]; im[:, 0] = -im[:, 1] - im[:, 2]
                return r, im
            TA = comb(CA); TB = comb(CB)
            L = find_parent((TA[0] + 1j * TA[1]) / Q2, (TB[0] + 1j * TB[1]) / Q2, gap)
            v = primal_bound(L, TA, TB) * sc[todo[:, 0]] * UP
            np.maximum.at(best, todo[:, 0], v)
        out.append(best + dev)
    return np.concatenate(out), ns

# ------------------------------------------------------------------ the exact optimum (Section 3)
def isq(x): return math.isqrt(x << PB)
class Opt: pass
def optimum():
    o = Opt(); f = lambda y: 2 * y ** 4 + 4 * y ** 3 + 10 * y * y - y - 1
    lo, hi = 0, ONE                               # f(0)<0<f(1), f has one positive root (one sign change)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if 2 * mid ** 4 + 4 * mid ** 3 * ONE + 10 * mid * mid * ONE ** 2 - mid * ONE ** 3 - ONE ** 4 < 0: lo = mid
        else: hi = mid
    y = lo; o.y = y; o.x = mul(y, y)
    q = isq(mul(ONE + y, ONE + y) + 4 * ONE); o.p1 = mul(ONE - y, q - ONE - y) // 4
    o.R = 2 * o.p1 + o.x
    r2 = isq(2 * ONE); o.r2 = r2; o.m = isq(ONE // 2); o.n = (y << PB) // r2
    o.s = isq(o.p1 // 2); o.t = isq((ONE // 2 + o.p1 - o.x // 2) // 2)
    st = mul(o.s, o.t); ss = mul(o.s, o.s); tt = mul(o.t, o.t)
    o.c2 = -((st << PB) // (2 * (ss + tt))); o.c1 = -((o.c2 * o.n) // o.m); o.c3 = -((o.c2 * o.s) // o.t); o.c4 = -((o.c2 * o.t) // o.s) - o.c1
    return o
def imat(M): return np.array(M, dtype=object)
def claim1(o):
    """primal and dual solutions at the pair. All matrices in the basis (b1,f,e3)."""
    z = 0; tol = 1 << 14                           # 2^-86
    m, n, s, t, y = o.m, o.n, o.s, o.t, o.y; HF = ONE // 2
    g = {(0, 0): (m, n, 0), (1, 0): (m, -n, 0), (2, 2): (0, n, m), (2, 1): (0, n, -m), (0, 1): (s, t, -s), (0, 2): (s, t, s), (1, 1): (s, -t, s), (1, 2): (s, -t, -s)}
    op = lambda v: imat([[mul(a, b) for b in v] for a in v]); I = imat([[ONE if i == j else 0 for j in range(3)] for i in range(3)])
    G = {k: op(v) for k, v in g.items()}; G[2, 0] = imat([[o.x, 0, 0], [0, 0, 0], [0, 0, o.x]])
    A = [imat([[HF, HF, 0], [HF, HF, 0], [0, 0, 0]]), imat([[HF, -HF, 0], [-HF, HF, 0], [0, 0, 0]]), op((0, 0, ONE))]
    B = [op((ONE, 0, 0)), imat([[0, 0, 0], [0, HF, -HF], [0, -HF, HF]]), imat([[0, 0, 0], [0, HF, HF], [0, HF, HF]])]
    p = [o.p1, o.p1, o.x]; q = [o.x, o.p1, o.p1]; ok = True; mx = 0
    for a in range(3): mx = max(mx, abs(sum(G[a, b] for b in range(3)) - A[a] - mul(p[a], I)).max(), abs(sum(G[b, a] for b in range(3)) - B[a] - mul(q[a], I)).max())
    ok &= mx < tol
    c1, c2, c3, c4 = o.c1, o.c2, o.c3, o.c4
    X = [imat([[c1, c2, 0], [c2, c3, 0], [0, 0, c4]]), imat([[c1, -c2, 0], [-c2, c3, 0], [0, 0, c4]]), imat([[0, 0, 0], [0, HF, 0], [0, 0, 0]])]
    Y = [X[2], imat([[c4, 0, 0], [0, c3, -c2], [0, -c2, c1]]), imat([[c4, 0, 0], [0, c3, c2], [0, c2, c1]])]
    for M in X + Y: ok &= abs(M[0, 0] + M[1, 1] + M[2, 2] - HF) < tol
    dual = 0
    for a in range(3): dual -= mul(X[a], A[a]).sum() + mul(Y[a], B[a]).sum()
    ok &= abs(dual - o.R) < tol
    lam = ONE
    for a in range(3):
        for b in range(3):
            S = X[a] + Y[b]
            if (a, b) == (2, 0): ok &= (S == op((0, ONE, 0))).all(); continue
            r = [sum(mul(S[i, j], g[a, b][j]) for j in range(3)) for i in range(3)]; ok &= max(map(abs, r)) < tol
            tr = S[0, 0] + S[1, 1] + S[2, 2]
            e2 = sum(mul(S[i, i], S[j, j]) - mul(S[i, j], S[i, j]) for i, j in ((0, 1), (0, 2), (1, 2)))
            ok &= tr > ONE // 10 and e2 > ONE // 10     # kernel vector + two positive eigenvalues
    R = o.R; quart = (R ** 4 + 11 * R ** 3 * ONE + 68 * R ** 2 * ONE ** 2 + 64 * R * ONE ** 3 - 46 * ONE ** 4) / ONE ** 4
    eta = Fr(ONE, ONE + R); qe = float(52 * eta ** 4 + 43 * eta ** 3 - 41 * eta ** 2 - 7 * eta - 1)
    ok &= abs(quart) < 1e-24 and abs(qe) < 1e-24
    o.G, o.X, o.Y, o.g = G, X, Y, g
    return bool(ok), float(eta), R / ONE

# ------------------------------------------------------------------ the tree (Section 4)
LEVU = 24
def up_dy(x): return int(math.ceil(x * 2 ** 16)) + 1
ROOT_LO = np.array([0, int(0.6154 * 2 ** 16), 0, 0], dtype=np.int64) << (AU - 16)
ROOT_SZ = np.array([up_dy(math.pi / 4), up_dy(math.pi / 2) - int(0.6154 * 2 ** 16), up_dy(math.pi / 4), up_dy(math.pi)], dtype=np.int64) << (AU - 16)
RHO = Fr(6, 100)
def check_root():
    P = pi_int(AU); hi = ROOT_LO + ROOT_SZ
    s, _ = sincos_int(np.array([int(ROOT_LO[1])], dtype=object))
    return bool(4 * int(hi[0]) > P + 8 and 2 * int(hi[1]) > P + 8 and 4 * int(hi[2]) > P + 8 and int(hi[3]) > P + 8 and 3 * mul(s[0], s[0]) < ONE - 1000)
def geometry(lev, pos):
    sz = ROOT_SZ >> lev; lo = ROOT_LO + pos * sz; return lo, sz, lo + sz // 2, sz // 2     # exact, lev <= 24
def in_ball(X, W):
    P4 = pi_int(AU) // 4; r = int(RHO * 2 ** AU) - 1024
    return (abs(X[:, 0] - P4) + W[:, 0] <= r) & (abs(X[:, 1] - P4) + W[:, 1] <= r) & (X[:, 2] + W[:, 2] <= r)
def skippable(X, W):
    """box contains no point of the reduced domain"""
    lo = X - W; hi = X + W; r = hi[:, 0] <= lo[:, 2]; M = 1 << 40
    s, c = sincos_tab(hi); sb = np.where(hi[:, 1] < int(1.57 * 2 ** AU), s[:, 1] + M, ONE); below = hi[:, 1] < int(1.57 * 2 ** AU)
    for i in (0, 2): r = r | (below & np.array(sb < mul(c[:, 1], c[:, i]) - M, dtype=bool))
    u = basis_vectors(X); n2 = mul(u.r, u.r) + mul(u.i, u.i); top = n2.reshape(len(X), 9).max(1)
    rad = sb + W.astype(object).sum(1) * (1 << (PB - AU))
    return r | np.array(top > mul(rad, rad) + M, dtype=bool)
SG = np.array(list(itertools.product([0, 1], repeat=4)))
def vertex_keys(lev, pos): return ((pos[:, None] + SG) << (LEVU - lev)[:, None])
def key_angle(k): return ROOT_LO + k * (ROOT_SZ >> LEVU)
def read_tree(lines):
    """decode the level strings. returns leaves, skipped, ball boxes. Raises if the tree is malformed."""
    lev = np.zeros((1, 4), np.int64); pos = np.zeros((1, 4), np.int64); res = {4: [], 5: [], 6: []}
    for ln in lines:
        code = np.frombuffer(ln.encode(), dtype=np.uint8).astype(np.int64) - 48
        if len(code) != len(lev) or code.min() < 0 or code.max() > 6: raise ValueError("malformed tree")
        for t in (4, 5, 6): res[t].append((lev[code == t], pos[code == t]))
        k = code < 4; lev, pos, d = lev[k], pos[k], code[k]; n = np.arange(len(d))
        lev = lev.copy(); lev[n, d] += 1; pos = pos.copy(); pos[n, d] *= 2; p2 = pos.copy(); p2[n, d] += 1
        lev = np.stack([lev, lev], 1).reshape(-1, 4); pos = np.stack([pos, p2], 1).reshape(-1, 4)
        if len(lev) and lev.max() > LEVU - 1: raise ValueError("too deep")
    if len(lev): raise ValueError("tree not complete")
    return {t: (np.concatenate([a for a, _ in v]), np.concatenate([b for _, b in v])) for t, v in res.items()}

def check_leaves(lev, pos, Rstar, gaps=((3e-4, .05), (3e-5, .02), (3e-6, .003)), sub=None):
    """certified: max over the 16 vertices + remainder < Rstar. Returns array of booleans"""
    _, _, X, W = geometry(lev, pos); keys = vertex_keys(lev, pos); uq, inv = np.unique(keys.reshape(-1, 4), axis=0, return_inverse=True)
    inv = inv.reshape(len(X), 16); V = np.full(len(uq), np.inf); ok = np.zeros(len(X), bool); stat = [len(uq)]; margin = np.full(len(X), -np.inf)
    for gv, gr in gaps:
        j = np.where(~ok)[0]
        if len(j) == 0: break
        need = np.unique(inv[j]); V[need] = np.minimum(V[need], upper_R(key_angle(uq[need]), gv))
        vm = V[inv[j]].max(1); al = (Rstar - vm); rem, ns = remainder(X[j], W[j], al, gr)
        margin[j] = Rstar - vm * UP - rem; ok[j] = margin[j] > 1e-7; stat.append((len(need), ns, len(j)))
    return ok, margin, stat

# ------------------------------------------------------------------ the neighbourhood of the optimum (Section 6)
NL, NT = 4, 8                      # degree of L(h), degree of the Taylor polynomial of B(h)
def monomials(N): return sorted([m for m in itertools.product(range(N + 1), repeat=4) if sum(m) <= N], key=lambda m: (sum(m), m))
def gens():
    """generators in the basis (b1,f,e3) for h=(alpha,beta,z1,z2), floating point"""
    r = 1 / math.sqrt(2); K = np.zeros((4, 3, 3), complex)
    K[0, 1, 2] = 1; K[0, 2, 1] = -1; K[1, 1, 0] = 1; K[1, 0, 1] = -1
    K[2, 2, 0] = r; K[2, 0, 2] = -r; K[2, 2, 1] = -r; K[2, 1, 2] = r
    K[3, 2, 0] = K[3, 0, 2] = 1j * r; K[3, 2, 1] = K[3, 1, 2] = -1j * r
    return K
class M_:
    """complex matrices in fixed point 2^-100 with exact accumulation inside a product"""
    def __init__(s, r, i): s.r = r; s.i = i
    def __matmul__(s, o): return M_((s.r @ o.r - s.i @ o.i) >> PB, (s.r @ o.i + s.i @ o.r) >> PB)
    def __add__(s, o): return M_(s.r + o.r, s.i + o.i)
    def __sub__(s, o): return M_(s.r - o.r, s.i - o.i)
    def div(s, k): return M_(s.r // k, s.i // k)
    def f(s): return s.r.astype(float) / ONE + 1j * (s.i.astype(float) / ONE)
def gens_fx(r2inv):
    out = []
    for K in gens():
        def cv(x):
            v = np.zeros((3, 3), dtype=object)
            for i in range(3):
                for j in range(3): v[i, j] = 0 if x[i, j] == 0 else int(np.sign(x[i, j])) * (ONE if abs(x[i, j]) == 1 else r2inv)
            return v
        out.append(M_(cv(K.real), cv(K.imag)))
    return out
def B_taylor(o, ms, idx):
    K = gens_fx(o.m); ad = lambda k, X: (k @ X) - (X @ k); z = lambda M: M_(np.array(M, dtype=object), np.zeros((3, 3), dtype=object))
    HF = ONE // 2; B0 = [z([[ONE, 0, 0], [0, 0, 0], [0, 0, 0]]), z([[0, 0, 0], [0, HF, -HF], [0, -HF, HF]]), z([[0, 0, 0], [0, HF, HF], [0, HF, HF]])]
    R = np.zeros((3, len(ms), 3, 3), dtype=object); I = R.copy()
    for b in range(3):
        Ta = B0[b]
        for i in range(NT + 1):
            Tb = Ta
            for j in range(NT + 1 - i):
                cur = {(0, 0): Tb}
                for k in range(NT + 1 - i - j):
                    nx = {}
                    for (u, v), M in cur.items():
                        t = idx[(i, j, u, v)]; R[b, t] = M.r; I[b, t] = M.i
                        if k == NT - i - j: continue
                        for key, g in (((u + 1, v), K[2]), ((u, v + 1), K[3])):
                            w = ad(g, M).div(k + 1); nx[key] = nx[key] + w if key in nx else w
                    cur = nx
                Tb = ad(K[1], Tb).div(j + 1)
            Ta = ad(K[0], Ta).div(i + 1)
    return M_(R, I)
def local_L0(o):
    L = np.zeros((3, 3, 3, 3), dtype=object)
    for k, v in o.g.items(): L[k][:, 0] = v
    L[2, 0][0, 0] = o.y; L[2, 0][2, 1] = o.y
    return L
def find_family(o, Bf, ms, idx, nl, kap=.05):
    """floating point: coefficients of L(h), order by order, weighted least squares"""
    L0 = local_L0(o).astype(float) / ONE; S = np.array([[(o.X[a] + o.Y[b]).astype(float) / ONE for b in range(3)] for a in range(3)])
    Si = np.linalg.inv(S + kap * np.eye(3)); G0 = L0 @ H(L0)
    PE = np.einsum('abij,kjl,ablm->abkim', Si, E9, G0); PE = PE + H(PE); C = tovec(PE)               # a,b,k,l
    N = sum(QAB[a, b].T @ C[a, b].T @ QAB[a, b] for a in range(3) for b in range(3))
    L = np.zeros((3, 3, nl, 3, 3), complex); L[:, :, 0] = L0
    for i in range(1, nl):
        W = np.zeros((3, 3, 3, 3), complex)
        for j in range(1, nl):
            k = tuple(np.subtract(ms[i], ms[j]))
            if min(k) >= 0 and sum(k) > 0: W += L[:, :, j] @ H(L[:, :, idx[k]])
        wv = tovec(W); rhs = -np.concatenate([wv.sum(1), wv.sum(0)]).ravel(); rhs[27:] += tovec(Bf[:, i]).ravel()
        XX = tomat((QB @ np.linalg.solve(N, rhs @ QB)).reshape(6, 9)); L[:, :, i] = Si @ (XX[:3, None] + XX[None, 3:]) @ L0
    return L
def lam_min_at_least(A, lam):
    """certifies A >= lam' with lam' = lam - |residual|: returns lam' (or -inf)"""
    try: C = np.linalg.cholesky(A - lam * np.eye(len(A)))
    except np.linalg.LinAlgError: return -np.inf
    return lam - np.linalg.norm(A - lam * np.eye(len(A)) - C @ C.T) * UP - 1e-12
class Local:
    """exact coefficients of the family. The bound is evaluated by .test(rho)"""
    def __init__(s, o):
        ms = s.ms = monomials(NT); idx = {m: i for i, m in enumerate(ms)}; deg = s.deg = np.array([sum(m) for m in ms]); nl = int((deg <= NL).sum())
        B = B_taylor(o, ms, idx); L = find_family(o, B.f(), ms, idx, nl); sh = 1 << (PB - 50)
        Lr = np.rint(L.real * 2. ** 50).astype(np.int64).astype(object) * sh; Li = np.rint(L.imag * 2. ** 50).astype(np.int64).astype(object) * sh
        Lr[:, :, 0] = local_L0(o); Li[:, :, 0] = 0; s.Lmax = max(np.linalg.norm(L[a, b, i]) for a in range(3) for b in range(3) for i in range(nl))
        x = Lr.reshape(9, nl * 3, 3); y = Li.reshape(9, nl * 3, 3); xt = np.swapaxes(x, 1, 2); yt = np.swapaxes(y, 1, 2)
        gr = (x @ xt + y @ yt) >> PB; gi = (y @ xt - x @ yt) >> PB
        gr = gr.reshape(3, 3, nl, 3, nl, 3); gi = gi.reshape(3, 3, nl, 3, nl, 3)
        G = np.zeros((2, 3, 3, len(ms), 3, 3), dtype=object)
        for i in range(nl):
            for j in range(nl):
                t = idx[tuple(np.add(ms[i], ms[j]))]; G[0, :, :, t] += gr[:, :, i, :, j]; G[1, :, :, t] += gi[:, :, i, :, j]
        D = G.sum(2); F = G.sum(1) - np.stack([B.r, B.i]); HF = ONE // 2
        D[0, 0, 0] -= imat([[HF, HF, 0], [HF, HF, 0], [0, 0, 0]]); D[0, 1, 0] -= imat([[HF, -HF, 0], [-HF, HF, 0], [0, 0, 0]]); D[0, 2, 0] -= imat([[0, 0, 0], [0, 0, 0], [0, 0, ONE]])
        tr = lambda M: M[..., 0, 0] + M[..., 1, 1] + M[..., 2, 2]
        I = np.eye(3, dtype=np.int64).astype(object); p = tr(D[0]); q = tr(F[0])                    # 3 p, 3 q
        D = 3 * D; F = 3 * F; D[0] -= p[..., None, None] * I; F[0] -= q[..., None, None] * I
        Z = (3 * (D[:, :, None] + F[:, None]) - D.sum(1)[:, None, None]).astype(float) / (27. * ONE)
        s.Z = np.sqrt((Z ** 2).sum((0, -1, -2))).sum((0, 1)); s.P = p.sum(0).astype(float) / (3. * ONE)
        # surjectivity constant for the first order equation (unweighted), used for the exact correction of L_1
        G0 = np.array([[o.G[a, b].astype(float) / ONE for b in range(3)] for a in range(3)])
        PE = np.einsum('kij,abjl->abkil', E9, G0); C = tovec(PE + H(PE)); N = sum(QAB[a, b].T @ C[a, b].T @ QAB[a, b] for a in range(3) for b in range(3))
        s.lam = lam_min_at_least((N + N.T) / 2, .015); s.B = B; s.L = L; s.o = o; s.N = N; s.Lr = Lr; s.Li = Li
    def first_order_correction(s, steps=2):
        """solves the first order equation of Lemma 8 in fixed point by iterative refinement (a test of the lemma).
        returns (largest residual norm at the start, at the end, largest ||E_ab||_F)"""
        L0 = s.Lr[:, :, 0]; start = end = size = 0.; I = np.eye(3, dtype=np.int64).astype(object)
        L0t = np.swapaxes(L0, -1, -2); QF = np.rint(QB * 2. ** 50).astype(np.int64).astype(object); EB = np.rint(E9.real * 2. ** 50).astype(np.int64).astype(object), np.rint(E9.imag * 2. ** 50).astype(np.int64).astype(object)
        for k in np.where(s.deg == 1)[0]:
            er = np.zeros((3, 3, 3, 3), dtype=object); ei = er.copy()
            for it in range(steps + 1):
                x = ((s.Lr[:, :, k] + er) @ L0t) >> PB; y = ((s.Li[:, :, k] + ei) @ L0t) >> PB
                gr = x + np.swapaxes(x, -1, -2); gi = y - np.swapaxes(y, -1, -2)
                r = np.concatenate([gr.sum(1), gr.sum(0) - s.B.r[:, k]]); i = np.concatenate([gi.sum(1), gi.sum(0) - s.B.i[:, k]])
                r = r - ((r[:, 0, 0] + r[:, 1, 1] + r[:, 2, 2]) // 3)[:, None, None] * I
                f = (r / ONE).astype(float) + 1j * (i / ONE).astype(float); n = np.linalg.norm(f)
                if it == 0: start = max(start, n)
                if it == steps: end = max(end, n); break
                z = np.linalg.solve(s.N, -(tovec(f).ravel() / n) @ QB) * n; m = np.rint(z * 2. ** 130).astype(object)
                m = np.array([int(t) for t in m], dtype=object); v = ((QF @ m) >> 50).reshape(6, 9)               # units 2^-130
                Mr = np.tensordot(v, EB[0], 1) >> 50; Mi = np.tensordot(v, EB[1], 1) >> 50
                for a in range(3):
                    for b in range(3):
                        er[a, b] = er[a, b] + (((Mr[a] + Mr[3 + b]) @ L0[a, b]) >> 130); ei[a, b] = ei[a, b] + (((Mi[a] + Mi[3 + b]) @ L0[a, b]) >> 130)
            size = max(size, np.sqrt(((er / ONE).astype(float) ** 2 + (ei / ONE).astype(float) ** 2).sum((-1, -2))).max())
        return start, end, size
    def test(s, rho):
        lin = s.deg == 1; ok = s.Z[0] < 1e-24 and abs(s.P[0] - s.o.R / ONE) < 1e-14 and s.Z[lin].max() < 1e-13 and abs(s.P[lin]).max() < 1e-13
        ok &= s.lam > .01 and s.Lmax < 10
        c = s.Z + np.where(s.deg >= 3, abs(s.P), 0) + 1e-8; P2 = np.zeros((4, 4)); M = np.zeros((4, 4))
        for m, cm, pm in zip(s.ms, c, s.P):
            d = sum(m)
            if d < 2: continue
            if d == 2:
                i = [k for k in range(4) for _ in range(m[k])]; P2[i[0], i[1]] += pm / 2; P2[i[1], i[0]] += pm / 2
            for i in range(4):
                for j in range(4):
                    k = m[i] * (m[j] - (i == j))
                    if k: M[i, j] += cm * k / (d * (d - 1)) * rho ** (d - 2)
        M += 1.5 * 4 * (8 * rho) ** (NT - 1) / math.factorial(NT + 1)
        A = -P2; off = ~np.eye(4, dtype=bool); A[off] = -abs(A[off]); s.P2 = P2
        lam = lam_min_at_least(A - M * UP, .004); return bool(ok and lam > .003), lam

# ------------------------------------------------------------------ tests on random data (not part of the proof)
def chart_float(x):
    a, b, c, d = x; s, k = np.sin, np.cos
    R23 = np.array([[1, 0, 0], [0, k(c), s(c)], [0, -s(c), k(c)]]); R13 = np.array([[k(b), 0, s(b)], [0, 1, 0], [-s(b), 0, k(b)]]); R12 = np.array([[k(a), s(a), 0], [-s(a), k(a), 0], [0, 0, 1]])
    return R23 @ np.diag([1, 1, np.exp(1j * d)]) @ R13 @ R12
def dual_lower(U):
    """lower bound of R from an explicitly corrected feasible dual point"""
    B = np.einsum('ib,jb->bij', U, U.conj()); L = find_parent((A_INT / Q2)[None].astype(complex), B[None], 1e-6)[0]
    G = L @ H(L); S = (1e-6 / 27) * np.linalg.inv(G); v = tovec(S)                                    # S_ab = X_a + Y_b
    X = v.mean(1) - v.mean((0, 1)) / 2; Y = v.mean(0) - v.mean((0, 1)) / 2; X = tomat(X); Y = tomat(Y)
    e = max(0, -min(np.linalg.eigvalsh(X[a] + Y[b]).min() for a in range(3) for b in range(3))); X = X + e * np.eye(3)
    t = max(np.trace(X, axis1=1, axis2=2).real.max(), np.trace(Y, axis1=1, axis2=2).real.max())
    # shift traces to a common value, then scale
    X = X + ((t - np.trace(X, axis1=1, axis2=2).real) / 3)[:, None, None] * np.eye(3); Y = Y + ((t - np.trace(Y, axis1=1, axis2=2).real) / 3)[:, None, None] * np.eye(3)
    X = X / (2 * t); Y = Y / (2 * t)
    return -(np.einsum('aij,aji->', X, A_INT / Q2) + np.einsum('aij,aji->', Y, B)).real
def random_unitary(rng):
    q, r = np.linalg.qr(rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))); return q * (np.diag(r) / abs(np.diag(r)))
def expm(K):
    w, V = np.linalg.eigh(-1j * K); return (V * np.exp(1j * w)) @ V.conj().T
def tie_points(tr, n=4000):
    """points of the reduced domain that lie on cuts of the tree, many of them with a = c.
    Lemma 7: each one must lie in a (closed) box that is a leaf or inside the neighbourhood."""
    rng = np.random.default_rng(11); lo = np.concatenate([geometry(*tr[t])[0] for t in (4, 6)]); sz = np.concatenate([geometry(*tr[t])[1] for t in (4, 6)])
    P4 = pi_int(AU) // 4; done = 0; bad = 0; ties = 0
    while done < n:
        dep = rng.integers(3, 9, (n, 4)); k = np.floor(rng.random((n, 4)) * 2. ** dep).astype(np.int64); x = ROOT_LO + k * (ROOT_SZ >> dep)
        x[::2, 2] = x[::2, 0]
        for p in x:
            if done == n: break
            if p[2] > p[0] or p[0] > P4: continue
            U = abs(chart_float(p / 2. ** AU))
            if U.max() > U[0, 2] - 1e-9 and (np.delete(U.ravel(), 2) > U[0, 2] - 1e-9).any(): continue
            done += 1; ties += int(p[0] == p[2]); bad += not ((lo <= p) & (p <= lo + sz)).all(1).any()
    return bad == 0, ties
def tests(o, loc, tr):
    leaves = tr[4]
    rng = np.random.default_rng(7); Rs = o.R / ONE; res = {}
    try:
        import mpmath as mp
        mp.mp.dps = 50; X = [int(t) for t in rng.integers(0, int(3.2 * 2 ** AU), 200)] + [0, 1, int(3.2 * 2 ** AU)]
        s, c = sincos_int(np.array(X, dtype=object)); e = max(max(abs(mp.sin(mp.mpf(x) / 2 ** AU) - mp.mpf(int(a)) / ONE), abs(mp.cos(mp.mpf(x) / 2 ** AU) - mp.mpf(int(b)) / ONE)) for x, a, b in zip(X, s, c))
        res['sin, cos against mpmath'] = e < mp.mpf(2) ** -87 and abs(mp.pi - mp.mpf(pi_int(AU)) / 2 ** AU) < mp.mpf(2) ** -57
    except ImportError: print("  (mpmath not available, enclosure test skipped)")
    good, ties = tie_points(tr); res[f'Lemma 7: 4000 points on cuts of the tree, {ties} with a = c, are covered'] = good
    r0, r1, es = loc.first_order_correction(); res[f'Lemma 8: first order residual {r0:.0e} -> {r1:.0e} by a correction of size {es:.0e}'] = r1 < 1e-26 and es < 1.5e-12
    U = random_unitary(rng); f = lambda U: dual_lower(U); v = f(U)
    res['symmetries of R'] = max(abs(f(W) - v) for W in (U.T, U.conj(), U[[1, 2, 0]], U[:, [1, 0, 2]] * np.exp(1j * rng.random(3)))) < 2e-5
    x = np.array([.3, .8, .2, 1.1]); a, b, c, d = x; V = abs(chart_float(x)); J = [2, 1, 0]
    res['chart symmetries'] = max(abs(V[:, [1, 0, 2]] - abs(chart_float((np.pi / 2 - a, b, c, d + np.pi)))).max(), abs(V[[0, 2, 1]] - abs(chart_float((a, b, np.pi / 2 - c, d + np.pi)))).max(), abs(V.T[J][:, J] - abs(chart_float((c, b, a, d)))).max()) < 1e-12
    K = gens(); h = np.array([.03, -.05, .02, .04]); fr = np.array([[1, 1, 0], [1, -1, 0], [0, 0, math.sqrt(2)]]).T / math.sqrt(2)
    E = expm(h[2] * K[2] + h[3] * K[3]) @ expm(h[1] * K[1]) @ expm(h[0] * K[0]); cb = np.array([[1, 0, 0], [0, 1 / math.sqrt(2), -1 / math.sqrt(2)], [0, 1 / math.sqrt(2), 1 / math.sqrt(2)]])
    W = abs(chart_float((np.pi / 4 + h[0], np.pi / 4 + h[1], abs(h[2] + 1j * h[3]), np.angle(h[2] + 1j * h[3]))))
    M = abs((fr @ E @ cb.T)[[0, 2, 1]][:, [1, 2, 0]]); hm = np.array([np.prod(h ** np.array(m)) for m in loc.ms]); Bh = np.einsum('m,bmij->bij', hm, loc.B.f())
    res['local coordinates match the chart'] = abs(W - M).max() < 1e-12 and abs(Bh - np.einsum('bi,bj->bij', cb @ E.T, (cb @ E.T).conj())).max() < 1e-9
    # certified leaf bound against a dual lower bound at random points of random leaves, and local family bound
    lev, pos = leaves; j = rng.permutation(len(lev))[:60]; lo, sz, X, Wd = geometry(lev[j], pos[j]); ok, mar, _ = check_leaves(lev[j], pos[j], Rs)
    w = [Rs - mar[i] - dual_lower(chart_float((lo[i] + rng.random(4) * sz[i]) / 2. ** AU)) for i in range(len(j))]; res['leaf bounds dominate the dual value inside the leaf'] = min(w) > 0
    w = [Rs - dual_lower(random_unitary(rng)) for _ in range(300)]; res['R <= R* for 300 random pairs'] = min(w) > 0
    w = []
    for _ in range(40):
        h = rng.uniform(-.06, .06, 4); E = expm(h[2] * K[2] + h[3] * K[3]) @ expm(h[1] * K[1]) @ expm(h[0] * K[0]); hm = np.array([np.prod(h ** np.array(m)) for m in loc.ms])
        ub = loc.P @ hm + loc.Z[1:] @ abs(hm[1:]); w.append((ub - dual_lower(fr @ E @ cb.T), Rs - ub))
    res['local family bound between dual value and R*'] = min(a for a, _ in w) > -1e-9 and min(b for _, b in w) > 0
    return res

def main():
    here = os.path.dirname(os.path.abspath(__file__)); allok = True
    def claim(n, ok, txt):
        nonlocal allok; allok &= bool(ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {txt}  [{time.time() - T0:.0f} s]", flush=True)
    o = optimum(); ok, eta, R = claim1(o); dig = lambda num, den: f"0.{num * 10 ** 15 // den:015d}"   # truncated digits
    Rup = o.R * 10 ** 11 // ONE + 1
    claim(1, ok, f"exact primal and dual solutions at the pair, eta* = {dig(ONE, ONE + o.R)}... and R* = {dig(o.R, ONE)}... (truncated), R* < 0.{Rup:011d}, 52e^4+43e^3-41e^2-7e-1 = 0")
    loc = Local(o); ok, lam = loc.test(float(RHO))
    claim(2, ok, f"R < R* on the punctured box |alpha|,|beta|,|z1|,|z2| <= {float(RHO)} around the pair (quadratic margin {lam:.4f} >= 0.003)")
    lines = open(os.path.join(here, "tree.txt")).read().split(); tr = read_tree(lines); good = check_root()
    _, _, X5, W5 = geometry(*tr[5]); _, _, X6, W6 = geometry(*tr[6]); good &= bool(skippable(X5, W5).all()) and bool(in_ball(X6, W6).all())
    claim(3, good, f"complete subdivision tree of the reduced domain: {len(tr[4][0])} leaves, {len(X5)} boxes outside the domain, {len(X6)} boxes inside the neighbourhood")
    Rlow = (o.R / ONE) * (1 - 1e-14) - 1e-13
    ok, mar, stat = check_leaves(*tr[4], Rlow)
    claim(4, ok.all(), f"R < R* on all {len(ok)} leaves ({stat[0]} vertices, all margins > 1e-7, which is the stopping rule and not the true margin, solves per round {stat[1:]})")
    res = tests(o, loc, tr)
    for k, v in res.items(): print(f"   test: {k}: {'ok' if v else 'FAILED'}")
    claim(5, all(res.values()), "consistency tests of the lemmas and bounds on random data")
    neg = {}
    neg['neighbourhood of radius 0.12 is not certified'] = not loc.test(.12)[0]
    bad = lines[:-1] + [lines[-1][:-1]]
    try: read_tree(bad); neg['truncated tree is rejected'] = False
    except ValueError: neg['truncated tree is rejected'] = True
    j = np.argsort(mar)[:40]; neg['leaves fail for the threshold 0.99 R*'] = not check_leaves(tr[4][0][j], tr[4][1][j], .99 * Rlow)[0].all()
    lv = tr[6][0][:20]; neg['boxes at the optimum fail as leaves'] = not check_leaves(lv, tr[6][1][:20], Rlow)[0].all()
    oo = optimum(); oo.y += ONE // 1000; oo.t += ONE // 1000; neg['perturbed optimum fails claim 1'] = not claim1(oo)[0]
    L = find_parent((A_INT / Q2)[None].astype(complex), (A_INT / Q2)[None].astype(complex), 1e-3); Lb = L.copy(); Lb[0, 0, 0] *= 2
    z = np.zeros((1, 3, 3, 3), dtype=np.int64); T = (A_INT[None], z); neg['a wrong parent measurement gives a worse bound'] = primal_bound(Lb, T, T)[0] > primal_bound(L, T, T)[0] + 1e-3
    for k, v in neg.items(): print(f"   negative control: {k}: {'ok' if v else 'FAILED'}")
    claim(6, all(neg.values()), "negative controls")
    print("ALL CLAIMS PASS" if allok else "SOME CLAIM FAILED"); return 0 if allok else 1
if __name__ == "__main__": sys.exit(main())
