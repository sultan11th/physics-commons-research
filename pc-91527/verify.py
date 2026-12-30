#!/usr/bin/env python3
"""Checker for: every unit vector psi of spin 3 has delta(psi) >= delta(|3>) + (3/20)(1 - H(psi)).
Usage: python3 -I verify.py            (from inside the folder that holds the two certificate files)
All bounds are rigorous: tables come from mpmath interval arithmetic, array work uses midpoint-radius arithmetic
with the rounding bounds of Section 7 of proof.md. The search program is not used."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
import sys, time
from fractions import Fraction as Fr
from decimal import Decimal, Context, ROUND_FLOOR
from math import factorial, comb
import numpy as np
from mpmath import iv, mp
T0 = time.time()
iv.dps = 40; mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
def ivf(q): q = Fr(q); return iv.mpf(q.numerator) / q.denominator
def ivsqrt(q): return iv.sqrt(ivf(q))
def lo(x): return mp.mpf(x.a)
def hi(x): return mp.mpf(x.b)

# ------------------------------------------------------------------ midpoint-radius arrays
UU = 2.0**-53; INF1 = 1 + 1e-12; TINY = 1e-290
class MR:
    """array of intervals [m-r, m+r]"""
    __slots__ = ("m", "r")
    def __init__(s, m, r=None):
        s.m = np.asarray(m, float); s.r = np.zeros_like(s.m) if r is None else np.asarray(r, float)
    def __getitem__(s, k): return MR(s.m[k], s.r[k])
    def __add__(s, o):
        o = o if isinstance(o, MR) else MR(o); m = s.m + o.m
        return MR(m, (s.r + o.r + 2*UU*np.abs(m))*INF1 + TINY)
    def __neg__(s): return MR(-s.m, s.r)
    def __sub__(s, o): return s + (-(o if isinstance(o, MR) else MR(o)))
    def __mul__(s, o):
        o = o if isinstance(o, MR) else MR(o); m = s.m*o.m
        return MR(m, (2*UU*np.abs(m) + s.r*(np.abs(o.m) + o.r) + np.abs(s.m)*o.r)*INF1 + TINY)
    def lower(s): return s.m - s.r - 4*UU*(np.abs(s.m) + s.r) - TINY
    def upper(s): return s.m + s.r + 4*UU*(np.abs(s.m) + s.r) + TINY
def mm(A, B):
    """matrix product with the dot product bound |fl(x.y)-x.y| <= n u/(1-n u) |x|.|y| (any order of summation)"""
    A = A if isinstance(A, MR) else MR(A); B = B if isinstance(B, MR) else MR(B)
    n = A.m.shape[-1]; a, b = np.abs(A.m), np.abs(B.m)
    r = (a @ b)*((n + 4)*2*UU) + A.r @ (b + B.r) + a @ B.r
    return MR(A.m @ B.m, r*INF1 + TINY)
def msum(A):
    """sum over the last axis"""
    return mm(A, np.ones((A.m.shape[-1], 1)))[..., 0]
def from_iv(L, shape):
    """list of mpmath intervals -> MR"""
    m = np.empty(len(L)); r = np.empty(len(L))
    for i, x in enumerate(L):
        a, b = lo(x), hi(x); c = float((a + b)/2); m[i] = c
        r[i] = float(max(b - mp.mpf(c), mp.mpf(c) - a))*(1 + 1e-10) + 1e-300
    return MR(m.reshape(shape), r.reshape(shape))

# ------------------------------------------------------------------ the kernel, exact up to square roots
def cg(m, l):
    """<3,m;l,0|3,m>, Racah's formula, Condon-Shortley phase"""
    f = factorial; j = 3
    pre = Fr((2*j+1)*f(l)*f(l)*f(2*j-l), f(2*j+l+1))
    s = Fr(0)
    for k in range(0, 2*l+1):
        d = [k, l-k, j-m-k, l-k, j-l+m+k, k]
        if min(d) < 0: continue
        p = 1
        for t in d: p *= f(t)
        s += Fr((-1)**k, p)
    return ivsqrt(pre)*f(j+m)*f(j-m)*f(l)*ivf(s)
MS = [3-a for a in range(7)]
DM = [sum((ivf(Fr(2*l+1, 7))*cg(m, l) for l in range(7)), iv.mpf(0)) for m in MS]
def dterms(m, k):
    """d^3_{mk}(theta) = sqrt((3+m)!(3-m)!(3+k)!(3-k)!) * sum of c * cos(theta/2)^e sin(theta/2)^g"""
    out = []; f = factorial
    for s in range(7):
        a = [3+k-s, s, m-k+s, 3-m-s]
        if min(a) < 0: continue
        out.append((Fr((-1)**(m-k+s), f(a[0])*f(a[1])*f(a[2])*f(a[3])), 6+k-m-2*s, m-k+2*s))
    return out
def pmul(p, q):
    r = [Fr(0)]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q): r[i+j] += x*y
    return r
def halfpow(a, b):
    r = [Fr(1)]
    for _ in range(a): r = pmul(r, [Fr(1, 2), Fr(1, 2)])
    for _ in range(b): r = pmul(r, [Fr(1, 2), Fr(-1, 2)])
    return r
def kernel_coeffs():
    """G[a][b][j]: G_ab(x)=sum_k D_k d_{a k} d_{b k} = sum_j G[a][b][j] x^j, times sqrt(1-x^2) when a-b is odd"""
    f = factorial; G = [[None]*7 for _ in range(7)]
    for a in range(7):
        for b in range(a, 7):
            odd = (b-a) % 2; tot = [iv.mpf(0)]*7
            for i, k in enumerate(MS):
                p = [Fr(0)]*7
                for c1, e1, g1 in dterms(MS[a], k):
                    for c2, e2, g2 in dterms(MS[b], k):
                        q = halfpow((e1+e2-odd)//2, (g1+g2-odd)//2)
                        for n, v in enumerate(q): p[n] += c1*c2*v*(Fr(1, 2) if odd else 1)
                w = DM[i]*(f(3+k)*f(3-k))
                tot = [t + w*ivf(v) for t, v in zip(tot, p)]
            s = ivsqrt(f(3+MS[a])*f(3-MS[a])*f(3+MS[b])*f(3-MS[b]))
            G[a][b] = G[b][a] = [s*t for t in tot]
    return G
G = kernel_coeffs()
def polyval(c, x):
    r = iv.mpf(0)
    for t in reversed(c): r = r*x + t
    return r
def pder(c): return [c[j]*j for j in range(1, len(c))]
W0 = G[0][0]; dW0 = pder(W0)
# ------------------------------------------------------------------ zeros of W_coh and delta0
def zeros(W0):
    """isolates all sign changes of the polynomial W0 on [-1,1] by bisection and proves the sign on the rest"""
    dW0 = pder(W0); zs = []; sg = []
    def sign(c, x):
        v = polyval(c, x); return 1 if lo(v) > 0 else (-1 if hi(v) < 0 else 0)
    def cell(a, b, depth=0):
        X = iv.mpf([lo(ivf(a)), hi(ivf(b))]); s = sign(W0, X)
        if s: sg.append((a, b, s)); return
        if sign(dW0, X) and sign(W0, ivf(a))*sign(W0, ivf(b)) != 0:
            s1, s2 = sign(W0, ivf(a)), sign(W0, ivf(b))
            if s1 == s2: sg.append((a, b, s1)); return      # monotone, same signs
            p, q = a, b
            while q-p > Fr(1, 2**100):
                c = (p+q)/2; s = sign(W0, ivf(c))
                if s == s1: p = c
                elif s == s2: q = c
                else: break
            zs.append((iv.mpf([lo(ivf(p)), hi(ivf(q))]), s2)); sg.append((a, b, 0)); return
        if depth > 40: raise ValueError("zero isolation failed")
        c = (a+b)/2; cell(a, c, depth+1); cell(c, b, depth+1)
    for i in range(64): cell(Fr(i-32, 32), Fr(i-31, 32))
    return zs, sg
ZS, SG = zeros(W0)
def antider(c, x): return x*polyval([t/(j+1) for j, t in enumerate(c)], x)
def intneg(c, Z=None):
    """integral of the polynomial c over the set (x1,x2) u (x3,x4), x_i the four zeros"""
    z = [t[0] for t in (Z or ZS)]
    return antider(c, z[1])-antider(c, z[0])+antider(c, z[3])-antider(c, z[2])
AM = [-ivf(Fr(7, 2))*intneg(G[a][a]) for a in range(7)]     # a_m = -(7/2) int_{W0<0} G_mm dx
DEL0 = AM[0]

# ------------------------------------------------------------------ Claim 2: the local box
B0 = [Fr(1, 1024)]*5 + [Fr(3, 16384)]*2 + [Fr(3, 32768)]*2
def G_der(a, b, X):
    """enclosures of G_ab, G_ab', G_ab'' over the interval X inside (-1,1)"""
    c = G[a][b]; p, p1, p2 = polyval(c, X), polyval(pder(c), X), polyval(pder(pder(c)), X)
    if (a-b) % 2 == 0: return p, p1, p2
    s = iv.sqrt(1-X*X)
    return s*p, s*p1-X*p/s, s*p2-2*X*p1/s-p/(s*s*s)
def ab(x): return iv.mpf([max(mp.mpf(0), lo(x), -hi(x)), max(abs(lo(x)), abs(hi(x)))])
def up(x): return iv.mpf(hi(x))
def psd_rational(M):
    """exact LDL^T test, M symmetric matrix of Fractions, True iff positive definite"""
    n = len(M); A = [r[:] for r in M]
    for k in range(n):
        if A[k][k] <= 0: return False
        for i in range(k+1, n):
            f = A[i][k]/A[k][k]
            for j in range(k, n): A[i][j] -= f*A[k][j]
    return True
def tofr(x): # exact value of an mpf
    s, man, ex, _ = mp.mpf(x)._mpf_; v = Fr(int(man))*(Fr(2)**ex); return -v if s else v
SBAR = ("0.00136", "0.0137", "0.0182", "0.0264")                 # printed upper bounds of the edge shifts
LAM = (("0.15948", "0.15949"), ("0.31564", "0.31565"), ("0.45690", "0.45691"), ("25.938", "25.939"), ("98.714", "98.715"))
IDX = [2, 3, 4, 5, 6]                                        # a = 3-m for m = 1,0,-1,-2,-3, frequency q = a
def local_matrix(c, B=B0):
    """lower bound matrix E with f_c(u) >= r^T E r for r=(|u_1|,|u_0|,|u_-1|,|u_-2|,|u_-3|), u in the box B"""
    B = [ivf(t) for t in B]
    rad = {2: B[0], 3: iv.sqrt(B[1]**2+B[2]**2), 4: iv.sqrt(B[3]**2+B[4]**2), 5: iv.sqrt(B[5]**2+B[6]**2), 6: iv.sqrt(B[7]**2+B[8]**2)}
    diag = {a: AM[a]-DEL0-ivf(c) for a in IDX}
    quart = {(a, b): iv.mpf(0) for a in IDX for b in IDX}
    tri = {}                                                 # cubic coefficients, key = sorted triple
    def addtri(k, v): k = tuple(sorted(k)); tri[k] = tri.get(k, iv.mpf(0)) + v
    ends = []; sbar = []
    for (z, sgn) in ZS:
        w1 = ab(polyval(dW0, z)); w2 = ab(polyval(pder(dW0), z))
        g = {a: ab(G_der(0, a, z)[0]) for a in IDX}; g1 = {a: ab(G_der(0, a, z)[1]) for a in IDX}
        sb = up(sum((2*rad[a]*g[a] for a in IDX), iv.mpf(0))/w1)      # |s| <= sb
        X = iv.mpf([lo(z-sb), hi(z+sb)]); ends.append((lo(X), hi(X))); sbar.append(hi(sb))
        w3 = ab(polyval(pder(pder(dW0)), X)); L2 = {a: ab(G_der(0, a, X)[2]) for a in IDX}
        h = ivf(Fr(7, 2)); sig = {a: g[a]/w1 for a in IDX}            # amplitude of s per |u_a|
        for a in IDX: diag[a] += h*g[a]**2/w1
        # cubic part: mean of  w2 s^3/6 + L' s^2/2 + Q s   (resonances a+b=c)
        for a in IDX:
            for b in IDX:
                e = a+b
                if e > 6: continue
                addtri((a, b, e), h*w2/6*6*sig[a]*sig[b]*sig[e])
                addtri((a, b, e), h/2*(2*sig[a]*sig[b]*g1[e] + 4*sig[a]*sig[e]*g1[b]))
        for a in IDX:
            for b in IDX:
                if b-a in IDX: addtri((b-a, a, b), h*2*sig[b-a]*ab(G_der(a, b, z)[0]))
        # quartic part: mean of  w3 s^4/24 + |L''| |s|^3/6 + |Q'| s^2/2
        L2max = up(sum((2*rad[a]*L2[a] for a in IDX), iv.mpf(0)))
        for a in IDX:
            quart[a, a] += h*(w3*sb**2/24 + L2max*sb/6)*2*sig[a]**2
            for b in IDX: quart[a, b] += h*sb**2/2*ab(G_der(a, b, X)[1])
    # linearise each triple a<=b<=c with one factor replaced by its maximum
    E = {(a, b): -quart[a, b] for a in IDX for b in IDX}
    for a in IDX: E[a, a] += diag[a]
    for k, v in tri.items():
        a, b, e = k; t = v*rad[a]/2; E[b, e] -= t; E[e, b] -= t
    ok = all(ends[i][1] < ends[i+1][0] for i in range(3)) and ends[0][0] > -1 and ends[3][1] < 1
    M = [[tofr(min(lo(E[a, b]), lo(E[b, a]))) for b in IDX] for a in IDX]
    ok = ok and all(v <= mp.mpf(w) for v, w in zip(sbar, SBAR))
    return M, ok, diag

# ------------------------------------------------------------------ tables for the branch and bound certificates
K = 64; NG = 2**14; SC = 2.0**50
def anti_table():
    """integers F[i][j] with |F_j(x)*2^50 - F| <= 1, x=(i-NG)/NG, F_j antiderivative of x^j (j<7), x^(j-7) sqrt(1-x^2) (j>=7)"""
    F = np.zeros((2*NG+1, 13), dtype=np.int64); two50 = 2**50; e60 = mp.mpf(10)**-35
    for i in range(NG+1):
        x = iv.mpf(i)/NG; s2 = 1-x*x; s = iv.sqrt(s2) if i < NG else iv.mpf(0)
        if i == NG: As = iv.pi/2
        elif i == 0: As = iv.mpf(0)
        else:
            y = mp.asin(mp.mpf(i)/NG); As = iv.mpf([y-e60, y+e60])
            if not (hi(iv.sin(iv.mpf(y-e60))) < lo(x) and lo(iv.sin(iv.mpf(y+e60))) > hi(x)): raise ValueError("asin")
        v = []; p = x
        for j in range(7): v.append(p/(j+1)); p = p*x
        v.append((x*s+As)/2); v.append(-s2*s/3); q = x
        for j in range(2, 6): v.append((-q*s2*s+(j-1)*v[7+j-2])/(j+2)); q = q*x
        for j, t in enumerate(v):
            t = t*two50; n = int(mp.nint((lo(t)+hi(t))/2))
            if not (lo(t) >= n-1 and hi(t) <= n+1): raise ValueError("table")
            F[NG+i, j] = n
            power = j if j < 7 else j-7                      # integrand even -> antiderivative odd
            F[NG-i, j] = -n if power % 2 == 0 else n
    return F
RE = [0, None, 1, 2, 4, 6, 8]; IM = [None, None, None, 3, 5, 7, 9]
def form_tensors():
    """W(x,phi) = sum_ij Y_ij sum_{q,j} (KC[ij][q,j] cos q phi + KS[ij][q,j] sin q phi) basis_j(x), Y=yy^T"""
    Z = iv.mpf(0); KC = [Z]*(100*7*13); KS = [Z]*(100*7*13)
    def put(T, i, j, q, n, v): T[((i*10+j)*7+q)*13+n] = v
    for a in range(7):
        if RE[a] is None: continue
        for b in range(7):
            if RE[b] is None: continue
            # term conj(c_a) c_b e^{-i(b-a)phi} G_ab for all ordered pairs, real part
            q = abs(b-a); o = 7 if q % 2 else 0; sg = 1 if b > a else -1
            for n in range(6 if q % 2 else 7):
                v = G[a][b][n]
                put(KC, RE[a], RE[b], q, o+n, v)
                if IM[a] is not None and IM[b] is not None: put(KC, IM[a], IM[b], q, o+n, v)
                if q:
                    if IM[b] is not None: put(KS, RE[a], IM[b], q, o+n, v*sg)
                    if IM[a] is not None: put(KS, IM[a], RE[b], q, o+n, v*(-sg))
    return from_iv(KC, (100, 91)), from_iv(KS, (100, 91))
def trig_tables():
    c, s, w = [], [], []
    for q in range(7):
        w.append(2*iv.pi/K if q == 0 else 2*iv.sin(q*iv.pi/K)/q)
        for k in range(K):
            t = iv.pi*(q*(2*k+1))/K; c.append(iv.cos(t)); s.append(iv.sin(t))
    return from_iv(c, (7, K)), from_iv(s, (7, K)), from_iv(w, (7,))
def husimi_table():
    """rows: coefficients of Re and Im of <3;n|y> in y (10 real coordinates), n = (pi i/16, 2 pi k/24)"""
    R, I = [], []
    for i in range(1, 17):
        for k in range(24):
            if i == 16 and k: continue
            C, S = iv.cos(iv.pi*i/32), iv.sin(iv.pi*i/32); r = [iv.mpf(0)]*10; m = [iv.mpf(0)]*10
            if i == 16: C, S = iv.mpf(0), iv.mpf(1)
            for a in range(7):
                if RE[a] is None: continue
                v = ivsqrt(comb(6, a))*C**(6-a)*S**a if a not in (0, 6) else (C**6 if a == 0 else S**6)
                t = 2*iv.pi*(k*a)/24; ct, st = v*iv.cos(t), v*iv.sin(t)     # factor e^{-i a phi}
                r[RE[a]] = ct; m[RE[a]] = -st
                if IM[a] is not None: r[IM[a]] = st; m[IM[a]] = ct
            R += r; I += m
    return from_iv(R, (-1, 10)), from_iv(I, (-1, 10))
class Tables: pass
def make_tables():
    t = Tables(); t.F = anti_table(); t.KC, t.KS = form_tensors(); t.cos, t.sin, t.om = trig_tables(); t.HR, t.HI = husimi_table()
    N = 64; x = -np.cos(np.pi*np.arange(N)/(N-1)); x[0] = -1; x[-1] = 1; t.x = x
    s = np.sqrt(np.maximum(0, 1-x*x)); t.basis = np.stack([x**j for j in range(7)]+[s*x**j for j in range(6)])
    t.pref = from_iv([-7/(4*iv.pi)], ())
    t.del0 = float(hi(DEL0)); t.del0 += 1e-16                 # upper bound of delta0
    return t
def sector_edges(t, Y):
    """floating point only: a sign region {W_Y<0}, returned as signed edges on the grid 2^-14. Any output is admissible."""
    n = len(Y); y = Y.reshape(n, 100); cc = (y @ t.KC.m).reshape(n, 7, 13); cs = (y @ t.KS.m).reshape(n, 7, 13)
    C = np.einsum('nqj,qk->nkj', cc, t.cos.m) + np.einsum('nqj,qk->nkj', cs, t.sin.m)
    neg = (C @ t.basis) < 0; w = C @ t.basis
    I, k, i = np.nonzero(neg[:, :, :-1] != neg[:, :, 1:])
    a, b, fa, fb = t.x[i].copy(), t.x[i+1].copy(), w[I, k, i], w[I, k, i+1]; c = C[I, k]
    side = np.zeros(len(a), int)
    for _ in range(12):
        x = np.where(fb == fa, a, (a*fb-b*fa)/np.where(fb == fa, 1, fb-fa)); s = np.sqrt(np.maximum(0, 1-x*x)); p = c[:, 6]; q = c[:, 12]
        for j in range(5, -1, -1): p = p*x+c[:, j]
        for j in range(4, -1, -1): q = q*x+c[:, 7+j]
        f = p+s*q; left = (f < 0) == (fa < 0)
        fa, fb = np.where(left, f, np.where(side == 2, fa/2, fa)), np.where(left, np.where(side == 1, fb/2, fb), f)
        a, b = np.where(left, x, a), np.where(left, b, x); side = np.where(left, 1, 2)
    x = np.clip(np.rint(np.where(np.isfinite(x), x, t.x[i])*NG), -NG, NG).astype(np.int64)
    sg = np.where(neg[I, k, i], 1, -1)
    L = np.nonzero(neg[:, :, 0]); Rr = np.nonzero(neg[:, :, -1])
    I = np.concatenate([I, L[0], Rr[0]]); k = np.concatenate([k, L[1], Rr[1]])
    e = np.concatenate([x, np.full(len(L[0]), -NG), np.full(len(Rr[0]), NG)]); sg = np.concatenate([sg, np.full(len(L[0]), -1), np.full(len(Rr[0]), 1)])
    return I, k, e, sg
def check_region(n, I, k, e, sg):
    """in every sector the edges must alternate left end, right end, with increasing positions. Then S is a union of intervals."""
    o = np.lexsort((sg == -1, e, k, I)); I, k, e, sg = I[o], k[o], e[o], sg[o]
    # ties: zero-length pieces are allowed, the running count must stay in {0,1} at every distinct position
    key = I*K+k; cs = np.cumsum(sg); new = np.r_[True, key[1:] != key[:-1]]; start = np.r_[0, cs[:-1]][new]
    run = -(cs - np.repeat(start, np.diff(np.r_[np.nonzero(new)[0], len(key)])))
    last = np.r_[key[1:] != key[:-1], True]; distinct = last | np.r_[e[1:] != e[:-1], True]
    return bool(np.all(run[last] == 0) and np.all((run[distinct] >= 0) & (run[distinct] <= 1)))
def region_form(t, n, edges, c):
    """MR enclosure of the 10x10 matrix A_S - (delta0+c) on u, A_S - delta0 on the first coordinate"""
    I, k, e, sg = edges
    E = np.zeros((n*K, 13), dtype=np.int64); cnt = np.zeros(n*K, dtype=np.int64)
    np.add.at(E, I*K+k, t.F[e+NG]*sg[:, None]); np.add.at(cnt, I*K+k, 1)
    if np.abs(E).max() >= 2**53: raise ValueError("overflow")
    E = MR((E/SC).reshape(n, K, 13).transpose(0, 2, 1), np.broadcast_to((cnt/SC).reshape(n, 1, K), (n, 13, K)))
    Hc = mm(E, MR(t.cos.m.T, t.cos.r.T)); Hs = mm(E, MR(t.sin.m.T, t.sin.r.T))      # n,13,7
    om = MR(t.om.m[None, None], t.om.r[None, None]); Hc = Hc*om; Hs = Hs*om
    v = lambda H: MR(H.m.transpose(0, 2, 1).reshape(n, 91), H.r.transpose(0, 2, 1).reshape(n, 91))
    A = mm(v(Hc), MR(t.KC.m.T, t.KC.r.T)) + mm(v(Hs), MR(t.KS.m.T, t.KS.r.T))
    A = A*t.pref; A = MR(A.m.reshape(n, 10, 10), A.r.reshape(n, 10, 10))
    d = np.diag([t.del0]+[0]*9); dc = np.diag([0]+[t.del0+c]*9) if c else np.diag([0]+[t.del0]*9)
    return A - MR(d+dc, np.diag([1e-16]*10))
def box_bound(A, c, h):
    """rigorous lower bound of y^T A y, y=(1,u), over |u-c|<=h, for every symmetric matrix in the enclosure A"""
    n = len(c); y = np.concatenate([np.ones((n, 1)), c], 1)
    g = mm(A, y[:, :, None])[:, :, 0]; f = msum(g*y)
    hh = MR(h[:, :, None])*h[:, None, :]; M = A[:, 1:, 1:]*hh; q = g[:, 1:]*h
    w, V = np.linalg.eigh((M.m+M.m.transpose(0, 2, 1))/2)
    N = np.einsum('nie,ne,nje->nij', V, np.maximum(0, -w), V)
    dd = np.abs(N).sum(2) + 1e-9*np.abs(M.m).max((1, 2))[:, None]
    P = M + MR(np.einsum('ni,ij->nij', dd, np.eye(9)))
    V = np.linalg.eigh((P.m+P.m.transpose(0, 2, 1))/2)[1]
    B = mm(mm(V.transpose(0, 2, 1), P), V)                    # congruence, then strict diagonal dominance
    dl = np.einsum('nii->ni', B.lower()); off = (np.abs(B.m)+B.r)*(1-np.eye(9))
    psd = np.all(dl > off.sum(2)*(1+1e-12), axis=1)
    t = np.clip(-np.einsum('nij,nj->ni', np.linalg.inv(P.m), q.m), -1, 1); b = q.m+np.einsum('nij,nj->ni', P.m, t)
    pd = np.einsum('nii->ni', P.m)
    for s in range(150):
        for i in range(9):
            nt = np.clip(t[:, i]-b[:, i]/pd[:, i], -1, 1); dt = nt-t[:, i]; t[:, i] = nt; b += P.m[:, :, i]*dt[:, None]
    b = q + mm(P, t[:, :, None])[:, :, 0]                     # half gradient of the convex form at t
    val = f - msum(MR(dd)) + msum((b+q)*t)
    gap = msum(MR(np.abs(b.m), b.r) + b*t)
    L = val - gap*2.0
    return np.where(psd, L.lower(), -np.inf)
def husimi_excluded(t, idx, c, h):
    y = np.concatenate([np.ones((len(c), 1)), c], 1); H = np.concatenate([np.zeros((len(c), 1)), h], 1)
    tot = MR(np.zeros(len(c)))
    for T in (t.HR, t.HI):
        R = T[idx]; v = msum(R*y); e = msum(MR(np.abs(R.m), R.r)*H); l = np.maximum(0, np.maximum(v.lower(), (-v).lower())-e.upper()*(1+1e-15))
        l = l*(1-1e-15); tot = tot + MR(l)*l
    return tot.lower() > 1
def read_certificate(path):
    """returns nested boxes and leaves. The tree is rebuilt here: each split halves the box, so the leaves cover the piece."""
    L = open(path).read().split("\n"); nb, npc = map(int, L[0].split())
    B = [[Fr(float(v)) for v in L[1+i].split()] for i in range(nb)]
    if B[0] != B0: raise ValueError("inner box")
    if any(len(b) != 9 for b in B) or any(B[s][i] > B[s+1][i] for s in range(nb-1) for i in range(9)): raise ValueError("nesting")
    if any((v*2**50).denominator != 1 or not 0 < v <= 2 for b in B for v in b): raise ValueError("box sides not dyadic")
    pieces = []
    for s in range(nb-1):
        for i in range(9):
            for g in ((1,) if i < 3 else (1, -1)):
                lohi = []
                for j in range(9):
                    m = float(B[s][j] if j < i else B[s+1][j]); lohi.append((0.0 if j < 3 else -m, m))
                p, q = float(B[s][i]), float(B[s+1][i]); lohi[i] = (p, q) if g == 1 else (-q, -p)
                pieces.append(lohi)
    if len(pieces) != npc or len(L) < 1+nb+npc: raise ValueError("pieces")
    C, H, act, tq, HC, HH, HI, nodes = [], [], [], [], [], [], [], 0
    for ln, lohi in zip(L[1+nb:1+nb+npc], pieces):
        stack = [([(a+b)/2 for a, b in lohi], [(b-a)/2 for a, b in lohi])]
        for tok in ln.split():
            c, h = stack.pop(); nodes += 1
            if tok[0] == 'C':
                v = tok[1:].split(','); act.append(int(v[0])); tq.append([int(x) for x in v[1:]]); C.append(c); H.append(h)
            elif tok[0] == 'H': HI.append(int(tok[1:])); HC.append(c); HH.append(h)
            else:
                i = int(tok); h1 = h[:]; h1[i] = h[i]/2; c1 = c[:]; c2 = c[:]; c1[i] -= h1[i]; c2[i] += h1[i]
                stack.append((c2, h1)); stack.append((c1, h1))
        if stack: raise ValueError("tree not finished")
    r = [np.array(v, float).reshape(-1, 9) for v in (C, H, tq, HC, HH)]
    for v in (r[0], r[1], r[3], r[4]):                         # all centres and widths are multiples of 2^-50: no rounding above
        if np.any(v*SC != np.floor(v*SC)) or np.any(np.abs(v) > 2): raise ValueError("not dyadic")
    return B, nodes, r[0], r[1], np.array(act), r[2], r[3], r[4], np.array(HI, int)
def y_moment(c, h, act, tq):
    m = c+h*tq/999.0; y = np.concatenate([np.ones((len(c), 1)), m], 1); Y = y[:, :, None]*y[:, None, :]
    v = np.maximum(0, h*h-(m-c)**2)*((act[:, None] >> np.arange(9)) & 1)
    Y[:, np.arange(1, 10), np.arange(1, 10)] += v; return Y
def leaf_bounds(t, c, h, act, tq, cc, chunk=400):
    out = np.empty(len(c))
    for s in range(0, len(c), chunk):
        z = slice(s, s+chunk); n = len(c[z]); ed = sector_edges(t, y_moment(c[z], h[z], act[z], tq[z]))
        if not check_region(n, *ed): raise ValueError("region")
        out[z] = box_bound(region_form(t, n, ed, cc), c[z], h[z])
    return out
def run_certificate(t, name, cc):
    B, nodes, C, H, act, tq, HC, HH, HI = read_certificate(os.path.join(HERE, name))
    # outer box must contain the domain: |u_m|^2 <= 1/(binom(6,a) (1-a/6)^(6-a) (a/6)^a), exact
    ok = True
    for a, j in ((2, 0), (3, 1), (3, 2), (4, 3), (4, 4), (5, 5), (5, 6), (6, 7), (6, 8)):
        v = comb(6, a)*Fr(6-a, 6)**(6-a)*Fr(a, 6)**a; ok &= B[-1][j]**2*v >= 1
    lb = leaf_bounds(t, C, H, act, tq, cc); hx = husimi_excluded(t, HI, HC, HH) if len(HI) else np.array([True])
    return dict(ok=bool(ok and np.all(lb > 0) and np.all(hx)), box=ok, nodes=nodes, cert=len(C), bad=int(np.sum(~(lb > 0))), minlb=float(lb.min()),
                minrel=float((lb/np.sum((np.abs(C)+H)**2, 1)).min()), hus=len(HI), husbad=int(np.sum(~hx)), data=(C, H, act, tq, lb))

# ------------------------------------------------------------------ Claim 5: the constant cannot be 0.1595
def ratio_upper(u, M):
    """upper bound of (delta-delta0)/(1-H) for psi ~ |3> + u|1>. w = G_00 + 2 u tau G_02 + u^2 G_22, tau = cos 2 phi.
    j(tau) = int (w)_- dx is convex in tau, so it lies below its chords between the nodes tau_i = cos(pi i/M)."""
    u = ivf(u); th = [iv.pi*i/M for i in range(M+1)]; ta = [iv.cos(t) for t in th]; js = []
    for t in ta:
        c = [a+2*u*t*b+u*u*d for a, b, d in zip(G[0][0], G[0][2], G[2][2])]
        Z, S = zeros(c)
        if [z[1] for z in Z] != [-1, 1, -1, 1]: raise ValueError("sign pattern")
        js.append(-intneg(c, Z))
    tot = iv.mpf(0)
    for i in range(M):
        sl = (js[i+1]-js[i])/(ta[i+1]-ta[i]); tot += (js[i]-sl*ta[i])*(th[i+1]-th[i]) + sl*(iv.sin(th[i+1])-iv.sin(th[i]))
    J = ivf(Fr(7, 2))*tot/iv.pi
    return (J-DEL0*(1+u*u))/(u*u)

# ------------------------------------------------------------------ Claim 6: definition, arithmetic, random states (tests, not proof)
def spin_ops():
    m = np.array(MS, float); Jz = np.diag(m); Jp = np.zeros((7, 7))
    for i in range(1, 7): Jp[i-1, i] = np.sqrt(12-m[i]*(m[i]+1))
    return (Jp+Jp.T)/2, (Jp-Jp.T)/2j, Jz
def def_test(t, rng):
    """W from the definition (eigenvectors of n.J) against the kernel tables, and the matrix A_S against direct quadrature"""
    Jx, Jy, Jz = spin_ops(); D = np.array([float(lo(x)) for x in DM]); worst = 0.0
    for _ in range(200):
        c = rng.normal(size=7)+1j*rng.normal(size=7); c[1] = 0; c[0] = abs(c[0]); c[2] = abs(c[2]); th, ph = np.arccos(rng.uniform(-1, 1)), rng.uniform(0, 2*np.pi)
        w, V = np.linalg.eigh(np.sin(th)*np.cos(ph)*Jx+np.sin(th)*np.sin(ph)*Jy+np.cos(th)*Jz)
        Wd = (np.abs(V.conj().T @ c)**2) @ D[::-1]
        y = np.array([c[0].real, c[2].real, c[3].real, c[3].imag, c[4].real, c[4].imag, c[5].real, c[5].imag, c[6].real, c[6].imag])
        x = np.cos(th); b = np.array([x**j for j in range(7)]+[np.sin(th)*x**j for j in range(6)]); Y = np.outer(y, y).ravel()
        q = np.arange(7)*ph; W2 = (Y @ t.KC.m).reshape(7, 13) @ b @ np.cos(q) + (Y @ t.KS.m).reshape(7, 13) @ b @ np.sin(q)
        worst = max(worst, abs(Wd-W2))
    return worst
def full(y): return np.array([y[0], 0, y[1], y[2]+1j*y[3], y[4]+1j*y[5], y[6]+1j*y[7], y[8]+1j*y[9]])
def W_def(c, x, ph):
    """W_c(x,phi) on a product grid, from |<m;n|c>|^2 with rotation matrices exp(-i theta J_y)"""
    Jy = spin_ops()[1]; w, V = np.linalg.eigh(Jy); D = np.array([float(lo(v)) for v in DM])
    d = np.einsum('ab,kb,cb->kac', V, np.exp(-1j*np.outer(np.arccos(x), w)), V.conj()).real
    a = np.einsum('pa,kab->pkb', np.exp(1j*np.outer(ph, MS))*c, d); return (np.abs(a)**2) @ D
def region_test(t, data, rng):
    """y^T A_S y against direct Gauss quadrature of -W over the region S, W from the definition"""
    C, H, act, tq, lb = data; gx, wx = np.polynomial.legendre.leggauss(16); gp, wp = np.polynomial.legendre.leggauss(6); worst = 0.0
    for i in rng.integers(0, len(C), 3):
        z = slice(i, i+1); I, k, e, sg = ed = sector_edges(t, y_moment(C[z], H[z], act[z], tq[z])); A = region_form(t, 1, ed, 0.0).m[0]
        y = np.r_[1.0, C[i]+H[i]*rng.uniform(-1, 1, 9)]; tot = 0.0
        for s in range(K):
            p = np.sort(e[k == s])/NG
            for a, b in zip(p[::2], p[1::2]):
                a1, b1 = np.arccos(b), np.arccos(a); th = (a1+b1)/2+(b1-a1)/2*gx; ph = (2*s+1+gp)*np.pi/K
                tot -= wp @ W_def(full(y), np.cos(th), ph) @ (wx*np.sin(th))*(b1-a1)/2*np.pi/K
        worst = max(worst, abs(tot*7/(4*np.pi)-float(hi(DEL0))*(y @ y)-y @ A @ y))
    return worst
def leaf_test(data, rng):
    """smallest value of (excess at a random point of a leaf, by quadrature from the definition) - (certified bound), c = 3/20"""
    C, H, act, tq, lb = data; x, wx = np.polynomial.legendre.leggauss(300); ph = 2*np.pi*np.arange(64)/64; worst = 9.0
    for i in rng.integers(0, len(C), 60):
        u = C[i]+H[i]*rng.uniform(-1, 1, 9); W = W_def(full(np.r_[1.0, u]), x, ph)
        worst = min(worst, 3.5*(np.maximum(0, -W) @ wx).mean()-float(lo(DEL0))*(1+u @ u)-0.15*(u @ u)-lb[i])
    return worst
def arith_test(rng):
    """containment of exact results (rational arithmetic) in midpoint-radius results, including huge and tiny arguments"""
    for sc in (1.0, 1e-9, 1e9, 1e-140, 1e140, 1e-160):
        for _ in range(60):
            a = rng.normal(size=(1, 9))*sc*10.0**rng.integers(-6, 7, (1, 9)); b = rng.normal(size=(9, 1)); ra = np.abs(a)*1e-10; rb = np.abs(b)*1e-7
            P = mm(MR(a, ra), MR(b, rb)); s = rng.choice([-1, 0, 1], 9); e = rng.choice([-1, 0, 1], 9)
            x = [Fr(float(a[0, i]))+int(s[i])*Fr(float(ra[0, i])) for i in range(9)]; y = [Fr(float(b[i, 0]))+int(e[i])*Fr(float(rb[i, 0])) for i in range(9)]
            ex = sum(p*q for p, q in zip(x, y)); L, U = P.lower()[0, 0], P.upper()[0, 0]
            if not (Fr(float(L)) <= ex <= Fr(float(U))): return False
            S = MR(a, ra)+MR(b.T, rb.T); T = MR(a, ra)*MR(b.T, rb.T)
            for i in range(9):
                if not (Fr(float(S.lower()[0, i])) <= x[i]+y[i] <= Fr(float(S.upper()[0, i]))): return False
                if not (Fr(float(T.lower()[0, i])) <= x[i]*y[i] <= Fr(float(T.upper()[0, i]))): return False
    return True
def table_test(t, rng):
    """antiderivative table against mpmath quadrature at random grid points and at both ends"""
    for i in [0, 1, 2*NG-1, 2*NG]+[int(v) for v in rng.integers(0, 2*NG+1, 12)]:
        x = mp.mpf(i-NG)/NG
        for j in range(13):
            f = (lambda s: s**j) if j < 7 else (lambda s: s**(j-7)*mp.sqrt(1-s*s)); sub = mp.quad(lambda a: f(mp.sin(a))*mp.cos(a), [0, mp.asin(x)/2, mp.asin(x)])
            e = (mp.mpf(int(t.F[i, j]))-mp.mpf(int(t.F[NG, j])))/2**50
            if abs(e-sub) > 2.001*mp.mpf(2)**-50: return False
    return True

# ------------------------------------------------------------------ main
def down(x):
    """three significant digits, rounded toward minus infinity (exact decimal value of the double)"""
    return "%.2e" % Decimal(float(x)).normalize(Context(prec=3, rounding=ROUND_FLOOR)) if np.isfinite(x) else str(x)
def main():
    res = []
    def claim(n, ok, txt): res.append(bool(ok)); print("CLAIM %d: %s  %s  [%.0f s]" % (n, "PASS" if ok else "FAIL", txt, time.time()-T0), flush=True)
    D0L, D0U = mp.mpf("0.00311284218044"), mp.mpf("0.00311284218045")
    pat = [z[1] for z in ZS] == [-1, 1, -1, 1]; cover = SG[0][0] == -1 and SG[-1][1] == 1 and all(SG[i][1] == SG[i+1][0] for i in range(len(SG)-1))
    claim(1, pat and cover and D0L < lo(DEL0) and hi(DEL0) < D0U, "W_coh has exactly four zeros, 0.00311284218044 < delta(|3>) < 0.00311284218045")
    c = Fr(3, 20); M, ends, dg = local_matrix(c)
    lam = [local_matrix(Fr(0))[2][a] for a in IDX]; lamok = all(mp.mpf(p) < lo(v) and hi(v) < mp.mpf(q) for v, (p, q) in zip(lam, LAM))
    claim(2, pat and ends and lamok and psd_rational(M), "local box: the matrix of Lemma 4 is positive definite for c = 3/20, printed coefficients lambda_a and shifts confirmed")
    t = make_tables(); r0 = run_certificate(t, "cert_c0.txt", 0.0)
    claim(3, r0["ok"] and ends and pat and psd_rational(local_matrix(Fr(0))[0]), "c = 0, all of the domain outside the local box: %d nodes, %d sign-region leaves (%d fail), %d Husimi leaves (%d fail), smallest certified bound %s > 0"
          % (r0["nodes"], r0["cert"], r0["bad"], r0["hus"], r0["husbad"], down(r0["minlb"])))
    cf = 0.15                                                  # must be an upper bound of 3/20: next double if needed
    if Fr(cf) < c: cf = float(np.nextafter(cf, 1))
    r1 = run_certificate(t, "cert_c015.txt", cf)
    claim(4, r1["ok"] and res[1] and Fr(cf) >= c, "c = 3/20, same domain: %d nodes, %d sign-region leaves (%d fail), %d Husimi leaves (%d fail), smallest certified bound %s > 0"
          % (r1["nodes"], r1["cert"], r1["bad"], r1["hus"], r1["husbad"], down(r1["minlb"])))
    q = ratio_upper(Fr(1, 1000), 96)
    claim(5, hi(q) < mp.mpf("0.1595"), "psi ~ |3> + |1>/1000 has (delta-delta0)/(1-H) < 0.1595, so 3/20 cannot be replaced by 0.1595")
    rng = np.random.default_rng(1); w = def_test(t, rng); w2 = region_test(t, r0['data'], rng); w3 = leaf_test(r1['data'], rng)
    # negative controls
    C, H, act, tq, lb = r0["data"]; n1 = leaf_bounds(t, C[:300], H[:300], act[:300], tq[:300], 0.17)
    keep = t.del0; t.del0 = keep*1.01; n2 = leaf_bounds(t, C[:300], H[:300], act[:300], tq[:300], 0.0); t.del0 = keep
    n3 = psd_rational(local_matrix(Fr(4, 25))[0]); n4 = husimi_excluded(t, np.array([5]), np.zeros((1, 9)), np.full((1, 9), .01))[0]
    I = np.zeros(2, int); n5 = check_region(1, I, I, np.array([5, 9]), np.array([1, -1]))
    try:
        txt = open(os.path.join(HERE, "cert_c0.txt")).read().split("\n"); import tempfile
        i = next(i for i in range(20, len(txt)) if len(txt[i].split()) > 3); txt[i] = " ".join(txt[i].split()[:-1])
        with tempfile.NamedTemporaryFile("w", delete=False) as h: h.write("\n".join(txt))
        read_certificate(h.name); n6 = True
    except ValueError: n6 = False
    finally: os.unlink(h.name)
    ctrl = [bool(np.all(n1 > 0)), bool(np.all(n2 > 0)), n3, bool(n4), n5, n6]
    claim(6, w < 1e-12 and w2 < 1e-11 and w3 > -2e-6 and arith_test(rng) and table_test(t, rng) and not any(ctrl), "tests: kernel against the definition (difference below 1e-12), sign-region matrices against direct quadrature (below 1e-11), 60 leaf bounds against sampled values, arithmetic, tables. "
          "Six wrong inputs rejected (c=0.17, delta0+1%, local c=4/25, false Husimi leaf, reversed region, truncated tree)")
    print("ALL CLAIMS PASS" if all(res) else "SOME CLAIM FAILS"); return 0 if all(res) else 1
if __name__ == "__main__": sys.exit(main())
