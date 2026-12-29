#!/usr/bin/env python3
"""Checker for the minimum output entropy of a SIC measurement in dimension 4.
Run from this folder: python3 -I verify.py            (one process)
Optional:             python3 -I verify.py --jobs 8   (same work, split over processes)
Needs numpy and mpmath. The lemma numbers refer to proof.md. The certificate is read as data and never trusted."""
import sys, os, time, itertools
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ.setdefault(_v, "1")
import numpy as np
from mpmath import mp, iv, mpf
mp.dps = 50; iv.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- printed constants (decimal strings, used as exact rationals)
QUESTION = "2.3795273174"                                # threshold of the question
HMIN_LO, HMIN_HI = "2.3795273174310818072234514437266795", "2.3795273174310818072234514437266796"
W_LO, W_HI = "0.3930614048086994304454770421060267", "0.3930614048086994304454770421060268"
BITS_LO, BITS_HI = "0.5670677394823600228749348487479335", "0.5670677394823600228749348487479336"
U_CELL = "2.379527317432"      # upper bound of H_min used in the cells. The excess over H_min absorbs the epsilon of Section 6
R_LOC = "0.012"                # local cells: trace distance to a centre
R_BIG = "0.0121"               # radius used in the local lemma
KAPPA = "0.07"                 # quadratic growth in the local ball
EPS_BOX = "1e-30"              # half width of the box around the approximate minimiser
PSI = (602077916226467577238039643368694972129140671, 390066493367891803175419089013130123496584980,
       -650442160269942918072059566898875646169409843, 249550214761360204482899646844631227982586531)  # times 1e-45
# state with ratio (H - H_min)/T^2 below 0.0617 (Gaussian integers), claim 6
WITNESS = ((639616, 0), (-443806, 0), (-443806, 0), (-443806, 0))

# ---------------------------------------------------------------- exact part: entries are (is_x, k) meaning x^is_x * i^k
X, O = 1, 0
VEC = [((X,0),(O,0),(O,0),(O,0)), ((X,0),(O,0),(O,2),(O,2)), ((X,0),(O,2),(O,0),(O,2)), ((X,0),(O,2),(O,2),(O,0)),
       ((O,1),(X,0),(O,0),(O,3)), ((O,1),(X,0),(O,2),(O,1)), ((O,3),(X,0),(O,0),(O,1)), ((O,3),(X,0),(O,2),(O,3)),
       ((O,1),(O,1),(X,0),(O,2)), ((O,1),(O,3),(X,0),(O,0)), ((O,3),(O,1),(X,0),(O,0)), ((O,3),(O,3),(X,0),(O,2)),
       ((O,1),(O,0),(O,3),(X,0)), ((O,1),(O,2),(O,1),(X,0)), ((O,3),(O,0),(O,1),(X,0)), ((O,3),(O,2),(O,3),(X,0))]
I4 = ((1,0),(0,1),(-1,0),(0,-1))
def gmul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def pmul(p, q):
    """product in Z[i][x]/(x^4-4x^2-1), lists of 4 Gaussian integers"""
    r = [[0, 0] for _ in range(7)]
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            t = gmul(a, b); r[i+j][0] += t[0]; r[i+j][1] += t[1]
    for d in (6, 5, 4):
        for c in (0, 1): r[d-2][c] += 4*r[d][c]; r[d-4][c] += r[d][c]
    return [tuple(t) for t in r[:4]]
def inner(v, w):
    """<v|w> as a polynomial in x"""
    r = [[0, 0] for _ in range(4)]
    for (a, k), (b, l) in zip(v, w):
        g = I4[(l-k) % 4]; r[a+b][0] += g[0]; r[a+b][1] += g[1]
    return [tuple(t) for t in r]
conjp = lambda p: [(a, -b) for a, b in p]
def is_sic(vecs):
    """N = x^2+3, N^2/5 = 2x^2+2, sum of v v^* = 4N I"""
    P = lambda *c: [(t, 0) for t in c]
    for j in range(16):
        for k in range(16):
            q = inner(vecs[j], vecs[k]); q2 = pmul(q, conjp(q))
            if j == k and q != P(3, 0, 1, 0): return False
            if j != k and q2 != P(2, 0, 2, 0): return False
    for a in range(4):
        for b in range(4):
            r = [[0, 0] for _ in range(4)]
            for v in vecs:
                g = I4[(v[a][1]-v[b][1]) % 4]; d = v[a][0]+v[b][0]; r[d][0] += g[0]; r[d][1] += g[1]
            if [tuple(t) for t in r] != (P(12, 0, 4, 0) if a == b else P(0, 0, 0, 0)): return False
    return True
def canon(v):
    s = next(k for a, k in v if a); return tuple((a, (k-s) % 4) for a, k in v)
def act(g, v):
    pm, ph, cj = g      # (g v)_j = i^ph[j] * v_{pm[j]} (conjugated first if cj)
    return tuple((v[pm[j]][0], ((-v[pm[j]][1] if cj else v[pm[j]][1]) + ph[j]) % 4) for j in range(4))
def compose(g, h):
    """g after h"""
    pm = tuple(h[0][g[0][j]] for j in range(4))
    ph = tuple(((-h[1][g[0][j]] if g[2] else h[1][g[0][j]]) + g[1][j]) % 4 for j in range(4))
    return (pm, ph, g[2] ^ h[2])
def symmetries(vecs):
    rays = {canon(v) for v in vecs}; S = []
    for pm in itertools.permutations(range(4)):
        for ph in itertools.product(range(4), repeat=3):
            for cj in (0, 1):
                g = (pm, (0,)+ph, cj)
                if {canon(act(g, v)) for v in vecs} == rays: S.append(g)
    return S
def claim1():
    ok = is_sic(VEC); S = symmetries(VEC); ok &= len(S) == 96
    ident = (0, 1, 2, 3)
    ok &= all((ident, d, c) in S for d, c in (((0,2,0,2), 0), ((0,0,2,2), 0), ((0,0,0,0), 1)))   # used for the reduced domain
    ok &= all(any(g[0][0] == m and not g[2] for g in S) for m in range(4))                        # every coordinate moves to place 0
    wh = None
    U = [g for g in S if not g[2]]
    for A in U:                                                                                    # AB = i BA
        for B in U:
            ab, ba = compose(A, B), compose(B, A)
            if ab[0] == ba[0] and {(p-q) % 4 for p, q in zip(ab[1], ba[1])} == {1}:
                pw = lambda g, n: (ident, (0,)*4, 0) if n == 0 else compose(g, pw(g, n-1))
                if len({canon(act(compose(pw(A, a), pw(B, b)), VEC[0])) for a in range(4) for b in range(4)}) == 16: wh = (A, B); break
        if wh: break
    return ok and wh is not None, S, wh

# ---------------------------------------------------------------- high precision intervals (mpmath.iv)
def I(s): return iv.mpf(s)
def ivlo(a): return mpf(a.a)
def ivhi(a): return mpf(a.b)
def sic_iv():
    x = iv.sqrt(2+iv.sqrt(I(5))); s = 1/iv.sqrt(4*(5+iv.sqrt(I(5))))
    WR = []; WI = []                       # rows with z_k = (WR+i WI).(Re psi, Im psi), z = <v|psi>/sqrt(4N)
    for v in VEC:
        re = []; im = []
        for a, k in v:
            t = (x if a else I(1))*s; g = I4[(-k) % 4]; re.append(t*g[0]); im.append(t*g[1])
        WR.append(re+[-t for t in im]); WI.append(im+re)
    return WR, WI
def dot(a, b):
    r = I(0)
    for s, t in zip(a, b): r += s*t
    return r
def entropy_iv(psi, WR, WI):
    """psi: 8 intervals, unit vector. All p_k must be positive."""
    H = I(0)
    for r, m in zip(WR, WI):
        p = dot(r, psi)**2+dot(m, psi)**2
        if not ivlo(p) > 0: raise ValueError
        H -= p*iv.log(p)
    return H
def ldl_positive(M):
    """interval elimination, True only if every pivot is certainly positive"""
    n = len(M); M = [r[:] for r in M]
    for k in range(n):
        if not ivlo(M[k][k]) > 0: return False
        for i in range(k+1, n):
            f = M[i][k]/M[k][k]
            for j in range(k+1, i+1): M[i][j] -= f*M[j][k]; M[j][i] = M[i][j]
    return True
def local_matrix(p0, R, WR, WI, K):
    """tangential gradient g' and matrix A' of Lemma 6 for every centre in the box p0"""
    p1 = [-t for t in p0[4:]]+p0[:4]; g = [I(0)]*8; A = [[I(0)]*8 for _ in range(8)]
    for r, m in zip(WR, WI):
        zr, zi = dot(r, p0), dot(m, p0); p = zr**2+zi**2; G = -2*iv.log(p)-2
        big = iv.sqrt(p)+R/6; iso = -4*iv.log(big)-6; t = [2*(zr*m[j]-zi*r[j])/big for j in range(8)]
        for i in range(8):
            g[i] += G*(zr*r[i]+zi*m[i])
            for j in range(8): A[i][j] += iso*(r[i]*r[j]+m[i]*m[j])+t[i]*t[j]
    lam = -dot(g, p0); g = [g[i]+lam*p0[i] for i in range(8)]
    for i in range(8):
        for j in range(8): A[i][j] += 2*K*p0[i]*p0[j]+100*p1[i]*p1[j]
        A[i][i] += lam-K*R*R/2
    return g, A
GRAD = "8e-46"                 # printed bound of the tangential gradient
def gn_ok(g): return ivhi(g) <= ivlo(I(GRAD))
def claim2():
    WR, WI = sic_iv(); n = iv.sqrt(sum((I(t)**2 for t in PSI), I(0))); p0 = [I(t)/n for t in PSI]+[I(0)]*4
    H0 = entropy_iv(p0, WR, WI); r = I(R_BIG); R = iv.sqrt(2*r*r/(1+iv.sqrt(1-r*r))); K = 1/I("0.0121")
    e = ivhi(I(EPS_BOX)); box = [t+iv.mpf([-e, e]) for t in p0]
    _, A = local_matrix(box, R, WR, WI, K); kap = I(KAPPA)
    for i in range(8): A[i][i] -= 2*kap
    pd = ldl_positive(A)
    g, _ = local_matrix(p0, R, WR, WI, K); gn = iv.sqrt(sum((t*t for t in g), I(0)))
    small = ivhi(gn/kap) < ivlo(I(EPS_BOX))
    lo = H0-gn*gn/(4*kap)
    small &= gn_ok(gn); return pd and small, iv.mpf([ivlo(lo), ivhi(H0)]), ivhi(gn), (WR, WI)
def claim6(HM, WR, WI, S):
    n = iv.sqrt(sum((I(t)**2 for c in WITNESS for t in c), I(0)))
    w = [I(c[0])/n for c in WITNESS]+[I(c[1])/n for c in WITNESS]; H = entropy_iv(w, WR, WI)
    m = iv.sqrt(sum((I(t)**2 for t in PSI), I(0))); best = mpf(0); e = I(EPS_BOX)
    for g in S:                            # T to every minimiser: T(w,phi) >= T(w,centre) - eps
        re = im = I(0)
        for j in range(4):
            c = I(PSI[g[0][j]])/m; u = I4[g[1][j]]; a, b = w[j], w[j+4]
            re += c*(u[0]*a+u[1]*b); im += c*(u[0]*b-u[1]*a)
        best = max(best, ivhi(re*re+im*im))
    T = iv.sqrt(1-I(best))-e
    return (H-I(ivlo(HM)))/(T*T), 1-best, H

# ---------------------------------------------------------------- double precision intervals on arrays, every operation rounded outward
E_REL, E_ABS = 2.3e-16, 1e-300           # |r|*E_REL + E_ABS is at least one ulp of r, see Lemma 10
def dn(r): return r-(np.abs(r)*E_REL+E_ABS)
def up(r): return r+(np.abs(r)*E_REL+E_ABS)
class V:
    __slots__ = ("l", "h")
    def __init__(s, l, h=None): s.l = l; s.h = l if h is None else h
    def __add__(s, o): return V(dn(s.l+o.l), up(s.h+o.h))
    def __sub__(s, o): return V(dn(s.l-o.h), up(s.h-o.l))
    def __neg__(s): return V(-s.h, -s.l)
    def __mul__(s, o):
        a, b, c, d = s.l*o.l, s.l*o.h, s.h*o.l, s.h*o.h
        return V(dn(np.minimum(np.minimum(a, b), np.minimum(c, d))), up(np.maximum(np.maximum(a, b), np.maximum(c, d))))
    def scale(s, f):
        """times an exact float array f"""
        a, b = s.l*f, s.h*f; return V(dn(np.minimum(a, b)), up(np.maximum(a, b)))
    def sq(s):
        a, b = s.l*s.l, s.h*s.h; lo = np.where((s.l <= 0) & (s.h >= 0), 0.0, np.minimum(a, b))
        return V(np.maximum(dn(lo), 0.0), up(np.maximum(a, b)))
    def inv_pos(s): return V(dn(1/s.h), up(1/s.l))          # needs s.l > 0
    def __getitem__(s, k): return V(s.l[k], s.h[k])
def iv2f(a):
    """interval of doubles around an mpmath interval"""
    return float(np.nextafter(float(ivlo(a)), -np.inf)), float(np.nextafter(float(ivhi(a)), np.inf))
def tiv(L):
    a = np.array([[iv2f(t) for t in r] for r in L]); return V(a[..., 0], a[..., 1])
LN2 = iv2f(iv.log(I(2)))
LOGC = [iv2f(1/I(2*j+1)) for j in range(14)]
LOGREM = 1.1e-20                          # upper bound of sum_{j>=13} u^j/(2j+1) for 0<=u<=0.0295 (tested in claim 3)
def log_iv(v):
    """enclosure of ln v for float arrays v > 0 (v is a normal number)"""
    m, e = np.frexp(v); s = m < 0.7071; m = np.where(s, 2*m, m); e = (e-s).astype(float)
    num = np.abs(m-1); den = V(dn(m+1), up(m+1))               # m-1 is exact
    fl, fh = np.maximum(dn(num/den.h), 0), up(num/den.l); ul, uh = np.maximum(dn(fl*fl), 0), up(fh*fh)
    sl = np.full_like(v, LOGC[12][0]); sh = np.full_like(v, LOGC[12][1])
    for j in range(11, -1, -1): sl = dn(dn(sl*ul)+LOGC[j][0]); sh = up(up(sh*uh)+LOGC[j][1])
    sh = up(sh+LOGREM); a, b = 2*np.maximum(dn(fl*sl), 0), 2*up(fh*sh)
    lm = np.where(m >= 1, a, -b); hm = np.where(m >= 1, b, -a)
    k = V(np.full_like(v, LN2[0]), np.full_like(v, LN2[1])).scale(e)
    return V(np.where(e == 0, lm, dn(k.l+lm)), np.where(e == 0, hm, up(k.h+hm)))

class Cells:
    """data shared by all cells"""
    def __init__(s, WR, WI, S, U=U_CELL, c="0.05"):
        s.WR, s.WI = tiv(WR), tiv(WI)
        iu = [(i, j) for i in range(8) for j in range(i, 8)]; s.ia = np.array([a for a, _ in iu]); s.ib = np.array([b for _, b in iu])
        s.ISO = tiv([[WR[k][i]*WR[k][j]+WI[k][i]*WI[k][j] for i, j in iu] for k in range(16)])   # (16,36)
        n = iv.sqrt(sum((I(t)**2 for t in PSI), I(0))); f = [iv2f(I(t)/n) for t in PSI]
        # centres: component j is i^ph[j]*PSI[pm[j]], one symmetry per ray
        seen = {}
        for g in S:
            key = tuple((abs(PSI[g[0][j]]), (g[1][j]+(2 if PSI[g[0][j]] < 0 else 0)) % 4) for j in range(4))
            key = tuple((a, (k-key[0][1]) % 4) for a, k in key); seen.setdefault(key, g)
        s.G = list(seen.values())
        re = np.zeros((len(s.G), 4, 2)); im = np.zeros((len(s.G), 4, 2))
        for r, g in enumerate(s.G):
            for j in range(4):
                a, b = f[g[0][j]]; u = I4[g[1][j]]
                for arr, q in ((re, u[0]), (im, u[1])): arr[r, j] = (a, b) if q == 1 else (-b, -a) if q == -1 else (0, 0)
        s.CR, s.CI = V(re[..., 0], re[..., 1]), V(im[..., 0], im[..., 1]); s.cen = (re[..., 0]+1j*im[..., 0])
        s.U = iv2f(I(U))[1]; s.c = iv2f(I(c))[1]; s.rloc = iv2f(I(R_LOC))[0]
    def geometry(s, lo, hi):
        """unit centre, upper bounds of sin(theta) and of the trace distance to a centre phi_j over the cell"""
        n = len(lo); c = (lo+hi)/2; half = (hi-lo)/2                     # exact, few bits
        y = np.zeros((n, 8)); y[:, 0] = 1; y[:, 1:4] = c[:, ::2]; y[:, 5:8] = c[:, 1::2]
        n2 = V(np.ones(n)); r2 = np.zeros(n)
        for j in range(6): n2 = n2+V(c[:, j]).sq(); r2 = up(r2+up(half[:, j]**2))
        s2 = up(r2/n2.l)                                                  # sin^2 <= |c-c'|^2/|y|^2
        nrm = V(dn(np.sqrt(n2.l)), up(np.sqrt(n2.h)))
        j = np.argmax(np.abs((y[:, :4]+1j*y[:, 4:]) @ s.cen.conj().T), 1)   # any choice is valid
        re = V(np.zeros(n)); im = V(np.zeros(n))
        for q in range(4):
            a, b, C, D = y[:, q], y[:, q+4], s.CR[j, q], s.CI[j, q]
            re = re+C.scale(a)+D.scale(b); im = im+C.scale(b)-D.scale(a)
        ov = dn((re.sq()+im.sq()).l/n2.h)
        T = up(up(np.sqrt(np.maximum(up(1-ov), 0)))+up(np.sqrt(s2)))
        return y, nrm, s2, np.minimum(T, 1.0)
    def pivots(s, y, nrm, s2, T, mu):
        """enclosures of the last pivot of the bordered matrix of Lemma 6, and a flag that all earlier pivots are positive"""
        n = len(y); inv = nrm.inv_pos(); p0 = V(y).__mul__(V(inv.l[:, None], inv.h[:, None]))
        R = up(np.sqrt(up(2*s2/dn(1+dn(np.sqrt(dn(1-s2)))))))
        zr = V(np.zeros((n, 16))); zi = V(np.zeros((n, 16)))
        for j in range(8): zr = zr+s.WR[None, :, j].scale(y[:, j:j+1]); zi = zi+s.WI[None, :, j].scale(y[:, j:j+1])
        iv_ = V(inv.l[:, None], inv.h[:, None]); zr = zr*iv_; zi = zi*iv_
        p = zr.sq()+zi.sq(); pl, ph = np.maximum(p.l, 0), p.h
        tiny = pl < 1e-20; sl = np.where(tiny, 1.0, pl); Ll = log_iv(sl); Lh = log_iv(ph)
        # entropy, lower bound: -p ln p is concave, so its minimum over [pl,ph] is at an end
        fl = np.where(tiny, 0.0, dn(-(sl*Ll.h))); fh = dn(-(ph*Lh.h)); f = np.minimum(fl, fh); H0 = f[:, 0]
        for k in range(1, 16): H0 = dn(H0+f[:, k])
        # gradient factor -(2 ln p + 2), direction z
        fac = V(dn(-2*Lh.h-2), up(-2*Ll.l-2)); Gr, Gi = zr*fac, zi*fac
        B = up(up(np.sqrt(ph))*(-2*Lh.l)); bad = tiny & (ph > 1e-6)
        Gr = V(np.where(tiny, -B, Gr.l), np.where(tiny, B, Gr.h)); Gi = V(np.where(tiny, -B, Gi.l), np.where(tiny, B, Gi.h))
        g = V(np.zeros((n, 8)))
        for k in range(16):
            g = g+s.WR[None, k].__mul__(Gr[:, k:k+1])+s.WI[None, k].__mul__(Gi[:, k:k+1])
        m = up(up(np.sqrt(ph))+up(R/6)[:, None]); iso = dn(-4*log_iv(m).h-6); t2 = dn(2/m)     # lower bounds, both multiply PSD terms
        ia, ib = s.ia, s.ib; A = V(np.zeros((n, 36)))
        for k in range(16):
            A = A+s.ISO[None, k].scale(iso[:, k:k+1])
            t = (s.WI[None, k]*zr[:, k:k+1]-s.WR[None, k]*zi[:, k:k+1]).scale(t2[:, k:k+1]); A = A+t[:, ia]*t[:, ib]
        lam = -((g.l+g.h)/2*y).sum(1)*inv.l; g = g+p0.scale(lam[:, None])                        # any real multiplier is valid
        K = 1/R; P1 = V(np.concatenate([-p0.h[:, 4:], p0.l[:, :4]], 1), np.concatenate([-p0.l[:, 4:], p0.h[:, :4]], 1))
        A = A+(p0[:, ia]*p0[:, ib]).scale((2*K)[:, None])+(P1[:, ia]*P1[:, ib]).scale(np.full((n, 1), 100.0))
        d = dn(dn(lam-up(up(K*up(R*R))/2))+mu); dia = ia == ib
        A = V(np.where(dia, dn(A.l+d[:, None]), A.l), np.where(dia, up(A.h+d[:, None]), A.h))
        tau = up(s.U+up(s.c*up(T*T))); last = dn(2*dn(H0-tau)-up(mu*up(R*R)))
        # elimination on the 9x9 matrix ((A, g), (g^T, last))
        M = {}
        for q, (i, j) in enumerate(zip(ia, ib)): M[i, j] = A[:, q]
        for i in range(8): M[i, 8] = g[:, i]
        M[8, 8] = V(last); good = ~bad.any(1) & (mu >= 0) & np.isfinite(mu) & (s2 < 0.99)
        for k in range(8):
            piv = M[k, k]; good &= piv.l > 0; r = V(np.where(piv.l > 0, piv.l, 1.0), np.where(piv.l > 0, piv.h, 1.0)).inv_pos()
            for i in range(k+1, 9):
                f = M[k, i]*r
                for j in range(i, 9): M[i, j] = M[i, j]-(M[k, i].sq()*r if i == j else f*M[k, j])
        return M[8, 8], good, R, lam
    def accept(s, lo, hi, mu):
        y, nrm, s2, T = s.geometry(lo, hi)
        with np.errstate(all="ignore"): d, good, _, _ = s.pivots(y, nrm, s2, T, mu)
        return good & (d.l > 0)

def leaves(codes, mu):
    """rebuild the bisection tree. Returns boxes by code, or None if the data have a wrong type or range or are not a complete tree"""
    if codes.dtype != np.uint8 or codes.ndim != 1 or mu.dtype != np.float32 or mu.ndim != 1: return None
    if not (np.isfinite(mu).all() and (mu >= 0).all()): return None
    lo = np.array([[0, 0, 0, -1, -1, -1.]]); hi = np.ones((1, 6)); pos = q = 0; out = {1: [], 2: [], 3: []}; ms = []
    while len(lo):
        c = codes[pos:pos+len(lo)]
        if len(c) != len(lo) or c.min() < 0 or c.max() > 3: return None    # every node is split or has type 1, 2 or 3
        pos += len(lo)
        for k in (1, 2, 3): out[k].append((lo[c == k], hi[c == k]))
        w = int((c == 1).sum()); ms.append(mu[q:q+w]); q += w
        l, h = lo[c == 0], hi[c == 0]; k = np.argmax(h-l, 1); j = np.arange(len(l)); mid = (l[j, k]+h[j, k])/2
        if len(l) and (h-l).min() < 2.0**-20: return None                # keeps all box data exact
        h1 = h.copy(); h1[j, k] = mid; l2 = l.copy(); l2[j, k] = mid; lo = np.concatenate([l, l2]); hi = np.concatenate([h1, h])
    if pos != len(codes) or q != len(mu): return None
    cat = lambda k: (np.concatenate([a for a, _ in out[k]]), np.concatenate([b for _, b in out[k]]))
    return cat(1), np.concatenate(ms).astype(float), cat(2), cat(3)
def outside(lo, hi):
    near = np.where((lo <= 0) & (hi >= 0), 0, np.minimum(np.abs(lo), np.abs(hi)))**2       # exact
    return (near[:, ::2]+near[:, 1::2] > 1).any(1)
_J = None
def _job(r):
    C, lo, hi, mu = _J; return sum(int((~C.accept(lo[a:a+1024], hi[a:a+1024], mu[a:a+1024])).sum()) for a in range(r[0], r[1], 1024))
def count_failures(C, lo, hi, mu, jobs=1):
    global _J; _J = (C, lo, hi, mu); n = len(lo); st = 1024*max(1, n//(1024*jobs*4)+1); parts = [(a, min(a+st, n)) for a in range(0, n, st)]
    if jobs == 1: return sum(map(_job, parts))
    import multiprocessing as mpc
    with mpc.get_context("fork").Pool(jobs) as P: return sum(P.map(_job, parts))

# ---------------------------------------------------------------- tests of the enclosures against 50 digits
def test_log(rng):
    v = np.concatenate([10**rng.uniform(-300, 300, 1500), rng.uniform(.5, 2, 1500), 10**rng.uniform(-22, 0, 1500), 1+np.arange(-40, 41)*2.0**-52,
                        2.0**np.arange(-1020, 1021, 60), [0.7071, np.nextafter(.7071, 0), 1.4142, 1e-300, 1.7e308, np.nextafter(1, 0)]])
    L = log_iv(v); u = mpf("0.0295"); rem = u**13/27/(1-u)
    fmax = max((1-mpf(0.7071))/(1+mpf(0.7071)), (2*mpf(0.7071)-1)/(2*mpf(0.7071)+1))
    return all(mpf(float(a)) <= mp.log(mpf(float(x))) <= mpf(float(b)) for x, a, b in zip(v, L.l, L.h)) and rem < mpf(LOGREM) and fmax**2 < u, float((L.h-L.l)[(v > 1e-22) & (v < 1)].max())
def test_ops(rng):
    from fractions import Fraction as F
    a = rng.normal(size=(4000, 4))*10**rng.uniform(-12, 12, (4000, 4)); a[:500, 1] = -a[:500, 0]*(1+1e-16); A = V(np.minimum(a[:, 0], a[:, 1]), np.maximum(a[:, 0], a[:, 1]))
    B = V(np.minimum(a[:, 2], a[:, 3]), np.maximum(a[:, 2], a[:, 3])); t = rng.integers(0, 5, (4000, 2)); ok = True
    P, S, D, Q = A*B, A+B, A-B, A.sq(); pos = V(np.abs(A.l)+1e-9, np.abs(A.l)+np.abs(A.h)+1e-9).inv_pos()
    for i in range(4000):
        x = F(A.l[i])+(F(A.h[i])-F(A.l[i]))*int(t[i, 0])/4; y = F(B.l[i])+(F(B.h[i])-F(B.l[i]))*int(t[i, 1])/4
        for J, w in ((P, x*y), (S, x+y), (D, x-y), (Q, x*x)): ok &= F(J.l[i]) <= w <= F(J.h[i])
        ok &= F(pos.l[i])*(F(np.abs(A.l[i])+np.abs(A.h[i])+1e-9)) <= 1 <= F(pos.h[i])*F(np.abs(A.l[i])+1e-9)
    return ok
def mp_pivot(y, R, mu, tau, lam):
    """same last pivot from the formulas of the text, complex arithmetic with 50 digits, no intervals"""
    x = mp.sqrt(2+mp.sqrt(5)); s = 1/mp.sqrt(4*(5+mp.sqrt(5))); n = mp.sqrt(sum(mpf(t)**2 for t in y)); ps = [mp.mpc(y[j], y[j+4])/n for j in range(4)]
    basis = [[mp.mpc(j == q) for j in range(4)] for q in range(4)]+[[mp.mpc(0, j == q) for j in range(4)] for q in range(4)]
    Q = mp.zeros(8); g = mp.zeros(8, 1); H = mpf(0); R = mpf(R)
    re = lambda b: mp.re(sum(mp.conj(p)*c for p, c in zip(ps, b))); im = lambda b: mp.im(sum(mp.conj(p)*c for p, c in zip(ps, b)))
    for v in VEC:
        w = [mp.conj((x if a else 1)*mp.mpc(*I4[k]))*s for a, k in v]; z = sum(a*b for a, b in zip(w, ps)); a = abs(z); L = [sum(p*q for p, q in zip(w, b)) for b in basis]
        if a > 0: H -= a**2*mp.log(a**2)
        for i in range(8):
            if a > 0: g[i] += (-4*mp.log(a)-2)*mp.re(mp.conj(z)*L[i])
            for j in range(8): Q[i, j] += (-4*mp.log(a+R/6)-6)*mp.re(mp.conj(L[i])*L[j])+4*mp.im(mp.conj(z)*L[i])*mp.im(mp.conj(z)*L[j])/(a+R/6)**2
    K = mpf(float(1/R)); lam = mpf(lam)
    for i in range(8):
        g[i] += lam*re(basis[i])
        for j in range(8): Q[i, j] += 2*K*re(basis[i])*re(basis[j])+100*im(basis[i])*im(basis[j])
        Q[i, i] += lam-K*R*R/2+mpf(mu)
    return 2*(H-mpf(tau))-mpf(mu)*R*R-(g.T*mp.lu_solve(Q, g))[0]

def upr(v): return mp.nstr(mpf(v)*mpf("1.01"), 3)      # printed upper bound, the factor covers the rounding of the print
def main():
    jobs = int(sys.argv[sys.argv.index("--jobs")+1]) if "--jobs" in sys.argv else 1
    t0 = time.time(); clock = lambda: "[%.0f s]" % (time.time()-t0); res = {}
    say = lambda n, ok, txt: (res.__setitem__(n, bool(ok)), print("CLAIM %d: %s  %s %s" % (n, "PASS" if ok else "FAIL", txt, clock()), flush=True))
    ok1, S, wh = claim1()
    say(1, ok1, "exact arithmetic: SIC, sum v v^* = 4N I, %d monomial symmetries, domain reduction, pair AB = iBA acting transitively" % len(S))
    ok2, HM, gn, (WR, WI) = claim2()
    say(2, ok2, "local lemma: growth constant %s for trace distance <= %s, tangential gradient <= %s" % (KAPPA, R_BIG, GRAD))
    rng = np.random.default_rng(12129); lg, wd = test_log(rng); op = test_ops(rng)
    C = Cells(WR, WI, S); z = np.load(os.path.join(HERE, "certificate.npz"), allow_pickle=False); codes, mu = z["codes"], z["mu"]
    T = leaves(codes, mu); ok3 = lg and op and T is not None and len(C.G) == 48 and ivhi(HM)+mpf("1e-13") < mpf(U_CELL)
    if T is not None:
        (lo, hi), m, (l2, h2), (l3, h3) = T
        bad = count_failures(C, lo, hi, m, jobs); bl = int((~(C.geometry(l2, h2)[3] <= C.rloc)).sum()); bo = int((~outside(l3, h3)).sum())
        ok3 &= bad == 0 and bl == 0 and bo == 0
        # midpoint comparison with 50 digits on random cells
        pick = rng.choice(len(lo), 60, replace=False); y, nr, s2, Tm = C.geometry(lo[pick], hi[pick]); d, _, R, lam = C.pivots(y, nr, s2, Tm, m[pick]); cmpok = True; gap = 0
        for i in range(60):
            tau = mpf(float(C.U))+mpf(float(C.c))*mpf(float(Tm[i]))**2
            # the 50 digit pivot must lie above the certified lower bound, and close to it
            q = mp_pivot(y[i], R[i], m[pick][i], tau, lam[i])-mpf(float(d.l[i])); gap = max(gap, q); cmpok &= 0 <= q < mpf("1e-9")
        ok3 &= cmpok
    say(3, ok3, "cover: %d cells by the bound (%d fail), %d local (%d fail), %d outside (%d fail), 60 random cells: 50 digit pivot above the certified one by at most %s, width of ln on [1e-22,1] <= %s"
        % (len(lo), bad, len(l2), bl, len(l3), bo, upr(gap), upr(wd)))
    base = ok1 and ok2 and ok3; W = iv.log(I(16))-HM; b = W/iv.log(I(2)); inside = lambda q, a, c: ivhi(I(a)) <= ivlo(q) and ivhi(q) <= ivlo(I(c))
    d4 = inside(HM, HMIN_LO, HMIN_HI) and inside(W, W_LO, W_HI) and inside(b, BITS_LO, BITS_HI) and ivlo(HM) > ivhi(I(QUESTION))
    say(4, base and d4, "H_min in [%s, %s] > %s, W in [%s, %s] nats, [%s, %s] bits (with Theorem 1 of proof.md)" % (HMIN_LO, HMIN_HI, QUESTION, W_LO, W_HI, BITS_LO, BITS_HI))
    if "--digits" in sys.argv:
        for q in (HM, W, b): print(mp.nstr(ivlo(q), 45), mp.nstr(ivhi(q), 45))
    n = iv.sqrt(sum((I(t)**2 for t in PSI), I(0))); f = [I(t)/n for t in PSI]; mo = mpf(0)
    for g in C.G:
        if g == ((0, 1, 2, 3), (0, 0, 0, 0), 0) or g == ((0, 1, 2, 3), (0, 0, 0, 0), 1): continue
        re = im = I(0)
        for j in range(4): u = I4[g[1][j]]; re += f[j]*f[g[0][j]]*u[0]; im += f[j]*f[g[0][j]]*u[1]
        mo = max(mo, ivhi(re*re+im*im))
    say(5, base and mo < 1-mpf("0.23") and len(C.G) == 48, "48 minimising rays, squared trace distance between two of them >= 0.23, H >= H_min + T^2/20 (with Theorem 1 of proof.md)")
    q, t, HW = claim6(HM, WR, WI, S)
    say(6, base and ivhi(q) <= ivlo(I("0.0616506")), "state with (H - H_min)/T^2 <= 0.0616506 < 0.0617, so 1/20 cannot be replaced by 0.0617")
    # ------------------------------------------------------------ negative controls: each wrong input must be rejected
    nc = []
    bv = list(VEC); bv[5] = (bv[5][0], bv[5][1], bv[5][2], (O, 3)); nc.append(("one changed sign in the SIC", not is_sic(bv)))
    sub = rng.choice(len(lo), 20000, replace=False)
    nc.append(("cells with H_min raised to 2.3796", count_failures(Cells(WR, WI, S, U="2.3796"), lo[sub], hi[sub], m[sub]) > 0))
    nc.append(("multipliers set to zero", count_failures(C, lo[sub], hi[sub], 0*m[sub]) > 0))
    k = int(np.flatnonzero(codes == 0)[2000]); cb = codes.copy(); cb[k] = 1; nc.append(("tree with a split removed", leaves(cb, mu) is None))
    cs = codes.astype(np.int8); cs[np.flatnonzero(codes == 2)[0]] = -1; nc.append(("signed codes with a cell marked -1", leaves(cs, mu) is None))
    cu = codes.copy(); cu[np.flatnonzero(codes == 2)[0]] = 4; nc.append(("a cell with the unknown code 4", leaves(cu, mu) is None))
    mn = mu.copy(); mn[0] = np.nan; nc.append(("a multiplier that is not a number", leaves(codes, mn) is None))
    big = np.array([[.5, .25, .5, -.5, 0, 0]]), np.array([[.75, .5, .75, -.25, .25, .25]]); nc.append(("a cell that is too large", not C.accept(*big, np.array([5.0]))[0]))
    nc.append(("the claim H_min >= 2.37952731744", not ivlo(HM) >= mpf("2.37952731744")))
    nc.append(("a local growth constant of 0.2", not local_control(WR, WI)))
    for a, b_ in nc: print("CONTROL: %s  rejected: %s" % ("PASS" if b_ else "FAIL", a))
    # ------------------------------------------------------------ random states inside random cells, 50 digits not needed
    bad = 0; sm = rng.choice(len(lo), 20000, replace=False); c = lo[sm]+(hi-lo)[sm]*rng.random((20000, 6)); y = np.concatenate([np.ones((20000, 1)), c[:, ::2]+1j*c[:, 1::2]], 1); y /= np.linalg.norm(y, axis=1)[:, None]
    wm = (C.WR.l[:, :4]+1j*C.WI.l[:, :4]); p = np.abs(y @ wm.T)**2; H = -(p*np.log(np.maximum(p, 1e-300))).sum(1); T2 = 1-(np.abs(y @ C.cen.conj().T)**2).max(1); mg = (H-float(ivlo(HM))-0.05*T2).min()
    print("SAMPLE: %s  20000 random states in cells, smallest H - H_min - T^2/20 = %.2e" % ("PASS" if mg > 0 else "FAIL", mg))
    allok = all(res.values()) and len(res) == 6 and all(b_ for _, b_ in nc) and mg > 0
    print("RESULT:", "ALL CLAIMS PASS" if allok else "FAILURE", clock()); return 0 if allok else 1
def local_control(WR, WI):
    n = iv.sqrt(sum((I(t)**2 for t in PSI), I(0))); p0 = [I(t)/n for t in PSI]+[I(0)]*4; _, A = local_matrix(p0, I("0.0121"), WR, WI, 1/I("0.0121"))
    for i in range(8): A[i][i] -= I("0.4")
    return ldl_positive(A)
if __name__ == "__main__": sys.exit(main())
