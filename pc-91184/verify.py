#!/usr/bin/env python3
"""Certificate check for the sharp centre-of-mass tolerance B(1000) of a monostable tetrahedron.

Run as  python3 -I verify.py  from inside this folder. Needs numpy and mpmath. One core, a few minutes.
The statements, the notation and the proofs are in proof.md. Section numbers below refer to that file.
Every number that enters the proof is an interval. Binary64 results are rounded outward with nextafter,
or carry an explicit error term. The high precision part uses the interval type of mpmath.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys, time
from fractions import Fraction as Fr
import numpy as np
import mpmath
from mpmath import mp, iv

np.seterr(all="ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
R1 = 999.0                      # R-1 for the density cap R=1000


# ------------------------------------------------------------------ interval arithmetic (numpy arrays)
def up(x): return np.nextafter(x, np.inf)
def dn(x): return np.nextafter(x, -np.inf)


class I:
    """Arrays of closed intervals [l,h] with outward rounding."""
    __slots__ = ("l", "h")
    __array_ufunc__ = None

    def __init__(s, l, h=None):
        s.l = l; s.h = l if h is None else h
    def const(s, c): return I(np.float64(c))
    def ones(s): return I(np.ones_like(s.l))
    def __add__(a, b):
        if not isinstance(b, I): b = I(b)
        return I(dn(a.l + b.l), up(a.h + b.h))
    __radd__ = __add__
    def __neg__(a): return I(-a.h, -a.l)
    def __sub__(a, b):
        if not isinstance(b, I): b = I(b)
        return I(dn(a.l - b.h), up(a.h - b.l))
    def __rsub__(a, b): return (-a) + b
    def __mul__(a, b):
        if isinstance(b, I):
            if b is a: return a.sq()
            p = a.l * b.l; q = a.l * b.h; r = a.h * b.l; s = a.h * b.h
            return I(dn(np.minimum(np.minimum(p, q), np.minimum(r, s))), up(np.maximum(np.maximum(p, q), np.maximum(r, s))))
        p = a.l * b; q = a.h * b
        return I(dn(np.minimum(p, q)), up(np.maximum(p, q)))
    __rmul__ = __mul__
    def sq(a):
        p = a.l * a.l; q = a.h * a.h
        lo = np.where((a.l <= 0) & (a.h >= 0), 0.0, dn(np.minimum(p, q)))
        return I(np.maximum(lo, 0.0), up(np.maximum(p, q)))
    def inv(a):
        """for quantities whose true value is positive. A zero lower end gives the upper end inf, a negative one stops the program.
        Call sites: 1-X, 1-Z, rho, kappa, the denominator of (3.1), 1-P^2, 1+a^2, 1+c^2, square roots and their arguments (jsqrt),
        pivots of the LDL test (replaced by 1 where not proven positive, and then the box is not accepted)"""
        assert not np.any(a.l < 0), "inv needs an interval without negative numbers"
        return I(dn(1 / a.h), np.where(a.l > 0, up(1 / a.l), np.inf))
    def sqrt(a):                # a negative lower end is cut at 0, the caller knows that the true value is >= 0
        return I(np.maximum(dn(np.sqrt(np.maximum(a.l, 0.0))), 0.0), up(np.sqrt(np.maximum(a.h, 0.0))))
    def clip0(a): return I(np.maximum(a.l, 0.0), np.maximum(a.h, 0.0))
    def __getitem__(a, k): return I(a.l[k], a.h[k])


class V:
    """Scalar intervals of arbitrary precision (mpmath), same interface as I."""
    __slots__ = ("a",)
    def __init__(s, a): s.a = a if isinstance(a, iv.mpf) else iv.mpf(a)
    def const(s, c): return V(c)
    def ones(s): return V(1)
    @staticmethod
    def _c(b): return b.a if isinstance(b, V) else iv.mpf(b)
    def __add__(s, b): return V(s.a + V._c(b))
    __radd__ = __add__
    def __neg__(s): return V(-s.a)
    def __sub__(s, b): return V(s.a - V._c(b))
    def __rsub__(s, b): return V(V._c(b) - s.a)
    def __mul__(s, b): return V(s.a * V._c(b))
    __rmul__ = __mul__
    def __truediv__(s, b): return V(s.a / V._c(b))
    def sq(s): return V(s.a ** 2)
    def inv(s): return V(1 / s.a)
    def sqrt(s): return V(iv.sqrt(s.a))
    def clip0(s): return s
    @property
    def lo(s): return mp.mpf(s.a.a)
    @property
    def hi(s): return mp.mpf(s.a.b)


# ------------------------------------------------------------------ forward derivatives up to order 2
class J:
    """Value, gradient and Hessian entries of a function of the five shape variables. Missing entries are zero."""
    __slots__ = ("v", "g", "h")
    def __init__(s, v, g=None, h=None):
        s.v = v; s.g = g or {}; s.h = h or {}
    def __getitem__(s, k): return J(s.v[k], {a: b[k] for a, b in s.g.items()}, {a: b[k] for a, b in s.h.items()})


def _merge(x, y, neg):
    o = dict(x)
    for k, t in y.items():
        if neg: t = -t
        o[k] = o[k] + t if k in o else t
    return o
def jadd(a, b): 
    if not isinstance(b, J): return J(a.v + b, a.g, a.h)
    return J(a.v + b.v, _merge(a.g, b.g, 0), _merge(a.h, b.h, 0))
def jsub(a, b): return J(a.v - b.v, _merge(a.g, b.g, 1), _merge(a.h, b.h, 1))
def jneg(a): return J(-a.v, {k: -t for k, t in a.g.items()}, {k: -t for k, t in a.h.items()})
def jscale(a, c): return J(a.v * c, {k: t * c for k, t in a.g.items()}, {k: t * c for k, t in a.h.items()})
def _acc(o, k, t): o[k] = o[k] + t if k in o else t
def jmul(a, b, order):
    g = {}; h = {}
    for k, t in a.g.items(): _acc(g, k, t * b.v)
    for k, t in b.g.items(): _acc(g, k, t * a.v)
    if order > 1:
        for k, t in a.h.items(): _acc(h, k, t * b.v)
        for k, t in b.h.items(): _acc(h, k, t * a.v)
        for k, t in a.g.items():
            for l, s in b.g.items():
                x = t * s
                if k == l: x = x * 2.0
                _acc(h, (min(k, l), max(k, l)), x)
    return J(a.v * b.v, g, h)
def jfun(a, f, f1, f2, order):
    """chain rule for a scalar function with value f and derivatives f1, f2 at a"""
    g = {k: t * f1 for k, t in a.g.items()}; h = {}
    if order > 1:
        for k, t in a.h.items(): _acc(h, k, t * f1)
        ks = sorted(a.g)
        for i, k in enumerate(ks):
            for l in ks[i:]: _acc(h, (k, l), (a.g[k].sq() if k == l else a.g[k] * a.g[l]) * f2)
    return J(f, g, h)
def jsq(a, order): return jfun(a, a.v.sq(), a.v * 2.0, a.v.const(2.0), order)
def jinv(a, order):
    f = a.v.inv(); f2 = f.sq(); return jfun(a, f, -f2, f2 * f * 2.0, order)
def jsqrt(a, order):
    """square root of a quantity whose true value is positive. A negative lower end is overestimation and is cut at 0.
    The derivative range is then unbounded, and the box test falls back on the value bound without derivatives"""
    f = a.v.sqrt()
    if order == 0: return J(f)
    p = a.v.clip0(); i = f.inv() * 0.5; return jfun(a, f, i, -(i * (p.inv() * 0.5)), order)


# ------------------------------------------------------------------ the shape chart (Section 3)
def chart(v, order, eps=None):
    """v = [X, Z, rho, kappa, P]. Returns k=(x,t,z) and tau=(tau_1,tau_2,tau_3) with derivatives.
    eps >= 0 replaces 1-P^2 by 1-P^2+eps in the length L. That lowers L, so it lowers every tau_e."""
    X, Z, q, k, P = [J(v[i], {i: v[i].ones()} if order else {}) for i in range(5)]
    M = lambda a, b: jmul(a, b, order)
    inv = lambda a: jinv(a, order); sqr = lambda a: jsq(a, order); rt = lambda a: jsqrt(a, order)
    X1 = jadd(jneg(X), 1.0); Z1 = jadd(jneg(Z), 1.0)
    x = jadd(inv(X1), -1.0); z = jadd(inv(Z1), -1.0)
    iq = inv(q); ik = inv(k); X2 = sqr(X); Z2 = sqr(Z); a2 = M(k, q); c2 = M(k, iq)
    den = jadd(jadd(iq, ik), M(X2, jadd(q, k)))
    num = jsub(jsub(jsub(jsub(M(P, M(X1, Z1)), M(Z, iq)), M(X, q)), M(M(k, X), Z)), ik)
    t = M(num, inv(den))
    Q = jadd(jneg(sqr(P)), 1.0)
    if eps is not None: Q = J(Q.v.clip0() + eps, Q.g, Q.h)
    Q = J(Q.v.clip0(), Q.g, Q.h)     # the true value is positive (or eps is), only rounding can put the lower end below 0
    L2 = jadd(M(M(k, jadd(jadd(q, iq), jscale(P, 2.0))), inv(Q)), 1.0)
    ia = inv(jadd(a2, 1.0)); ic = inv(jadd(c2, 1.0))
    w = jsub(jadd(Z2, M(jadd(jneg(Z2), 1.0), ic)), M(sqr(t), jadd(X2, M(jadd(jneg(X2), 1.0), ia))))
    if order == 0: w = J(w.v.clip0())
    return [x, t, z], [rt(M(L2, ia)), rt(M(L2, w)), rt(M(L2, ic))]


# ------------------------------------------------------------------ Phi, its gradient and its Hessian (Section 4)
# Knots (A,E,-B,-c) with A,E > 0 and B,c >= 0. Numerators and denominators have positive terms only.
def phi_nd(A, E, B, c):
    return (A*A*E*E*(A+E) + A*E*(A*A+A*E+E*E)*(B+c) + (A+E)*(A*A+E*E)*B*c, (A+B)*(A+c)*(E+B)*(E+c))
def grad_nd(A,E,B,c):
    d=(A+B,A+c,B+E,E+c);o=[]
    o.append((A*(A*(A*(A*(B*c + E*(B + E + c)) + B*(2*B*c + 2*c*c) + E*(B*(2*B + 4*c) + E*(2*B + 2*c) + 2*c*c)) + 3*B*B*c*c + E*(B*(4*B*c + 4*c*c) + E*(B*(B + 4*c) + c*c))) + E*(2*B*B*c*c + B*E*(2*B*c + 2*c*c))) + B*B*E*E*c*c,d[0]*d[0]*d[1]*d[1]*d[2]*d[3]))
    o.append((A*(A*(B*B*c*c + E*(B*(2*B*c + 2*c*c) + E*(B*(B + 4*c) + E*(2*B + E + 2*c) + c*c))) + E*(2*B*B*c*c + E*(B*(4*B*c + 4*c*c) + E*(B*(2*B + 4*c) + E*(B + c) + 2*c*c)))) + E*E*(3*B*B*c*c + E*(B*E*c + B*(2*B*c + 2*c*c))),d[0]*d[1]*d[2]*d[2]*d[3]*d[3]))
    o.append((A*(A*(A*(B*B*c + E*(B*(B + 2*c) + E*(2*B + E + c))) + E*(B*B*c + E*(B*(B + 2*c) + E*(2*B + c)))) + E*E*(B*B*c + B*E*(B + 2*c))) + B*B*E*E*E*c,d[0]*d[0]*d[1]*d[2]*d[2]*d[3]))
    o.append((A*(A*(A*(B*c*c + E*(2*B*c + E*(B + E + 2*c) + c*c)) + E*(B*c*c + E*(2*B*c + E*(B + 2*c) + c*c))) + E*E*(B*c*c + E*(2*B*c + c*c))) + B*E*E*E*c*c,d[0]*d[1]*d[1]*d[2]*d[3]*d[3]))
    return o

def hess_nd(A,E,B,c):
    d=(A+B,A+c,B+E,E+c);o=[]
    o.append((A*(A*(A*(B*(B*(2*B*c + 2*c*c) + 2*c*c*c) + E*(B*(B*(2*B + 2*c) + 2*c*c) + 2*c*c*c)) + B*B*(6*B*c*c + 6*c*c*c) + B*E*(B*(6*B*c + 6*c*c) + 6*c*c*c)) + 6*B*B*B*c*c*c + B*B*E*(6*B*c*c + 6*c*c*c)) + 2*B*B*B*E*c*c*c,d[0]*d[0]*d[0]*d[1]*d[1]*d[1]*d[2]*d[3]))
    o.append((A*(A*(B*B*(B*c*c + c*c*c) + E*(B*(B*(2*B*c + 2*c*c) + 2*c*c*c) + E*(B*(B*(B + c) + c*c) + c*c*c))) + 2*B*B*B*c*c*c + E*(B*B*(4*B*c*c + 4*c*c*c) + B*E*(B*(2*B*c + 2*c*c) + 2*c*c*c))) + E*(2*B*B*B*c*c*c + B*B*E*(B*c*c + c*c*c)),d[0]*d[0]*d[1]*d[1]*d[2]*d[2]*d[3]*d[3]))
    o.append((A*(A*(A*(B*B*(2*B*c + c*c) + E*(B*(B*(2*B + 4*c) + 2*c*c) + E*(B*(3*B + 2*c) + c*c))) + 3*B*B*B*c*c + E*(B*B*(4*B*c + 6*c*c) + B*E*(B*(B + 6*c) + 3*c*c))) + E*(2*B*B*B*c*c + B*B*E*(2*B*c + 3*c*c))) + B*B*B*E*E*c*c,d[0]*d[0]*d[0]*d[1]*d[1]*d[2]*d[2]*d[3]))
    o.append((A*(A*(A*(B*(B*c*c + 2*c*c*c) + E*(B*(2*B*c + 4*c*c) + E*(B*(B + 2*c) + 3*c*c) + 2*c*c*c)) + 3*B*B*c*c*c + E*(B*(6*B*c*c + 4*c*c*c) + E*(B*(3*B*c + 6*c*c) + c*c*c))) + E*(2*B*B*c*c*c + B*E*(3*B*c*c + 2*c*c*c))) + B*B*E*E*c*c*c,d[0]*d[0]*d[1]*d[1]*d[1]*d[2]*d[3]*d[3]))
    o.append((A*(2*B*B*B*c*c*c + E*(B*B*(6*B*c*c + 6*c*c*c) + E*(B*(B*(6*B*c + 6*c*c) + 6*c*c*c) + E*(B*(B*(2*B + 2*c) + 2*c*c) + 2*c*c*c)))) + E*(6*B*B*B*c*c*c + E*(B*B*(6*B*c*c + 6*c*c*c) + B*E*(B*(2*B*c + 2*c*c) + 2*c*c*c))),d[0]*d[1]*d[2]*d[2]*d[2]*d[3]*d[3]*d[3]))
    o.append((A*(A*(B*B*B*c*c + E*(B*B*(2*B*c + 3*c*c) + E*(B*(B*(B + 6*c) + 3*c*c) + E*(B*(3*B + 2*c) + c*c)))) + E*(2*B*B*B*c*c + E*(B*B*(4*B*c + 6*c*c) + B*E*(B*(2*B + 4*c) + 2*c*c)))) + E*E*(3*B*B*B*c*c + B*B*E*(2*B*c + c*c)),d[0]*d[0]*d[1]*d[2]*d[2]*d[2]*d[3]*d[3]))
    o.append((A*(A*(B*B*c*c*c + E*(B*(3*B*c*c + 2*c*c*c) + E*(B*(3*B*c + 6*c*c) + E*(B*(B + 2*c) + 3*c*c) + c*c*c))) + E*(2*B*B*c*c*c + E*(B*(6*B*c*c + 4*c*c*c) + E*(B*(2*B*c + 4*c*c) + 2*c*c*c)))) + E*E*(3*B*B*c*c*c + B*E*(B*c*c + 2*c*c*c)),d[0]*d[1]*d[1]*d[2]*d[2]*d[3]*d[3]*d[3]))
    o.append((A*(A*(A*(2*B*B*B*c + E*(B*B*(2*B + 6*c) + E*(B*(6*B + 6*c) + E*(6*B + 2*c)))) + E*(2*B*B*B*c + E*(B*B*(2*B + 6*c) + B*E*(6*B + 6*c)))) + E*E*(2*B*B*B*c + B*B*E*(2*B + 6*c))) + 2*B*B*B*E*E*E*c,d[0]*d[0]*d[0]*d[1]*d[2]*d[2]*d[2]*d[3]))
    o.append((A*(A*(A*(B*B*c*c + E*(B*(2*B*c + 2*c*c) + E*(B*(B + 4*c) + E*(2*B + 2*c) + c*c))) + E*(B*B*c*c + E*(B*(2*B*c + 2*c*c) + E*(B*(B + 4*c) + c*c)))) + E*E*(B*B*c*c + B*E*(2*B*c + 2*c*c))) + B*B*E*E*E*c*c,d[0]*d[0]*d[1]*d[1]*d[2]*d[2]*d[3]*d[3]))
    o.append((A*(A*(A*(2*B*c*c*c + E*(6*B*c*c + E*(6*B*c + E*(2*B + 6*c) + 6*c*c) + 2*c*c*c)) + E*(2*B*c*c*c + E*(6*B*c*c + E*(6*B*c + 6*c*c) + 2*c*c*c))) + E*E*(2*B*c*c*c + E*(6*B*c*c + 2*c*c*c))) + 2*B*E*E*E*c*c*c,d[0]*d[1]*d[1]*d[1]*d[2]*d[3]*d[3]*d[3]))
    return o


HIJ = [(0, 0), (0, 3), (0, 1), (0, 2), (3, 3), (3, 1), (3, 2), (1, 1), (1, 2), (2, 2)]   # index pairs of q for hess_nd
RE = 1e-13                      # relative error allowance, far above the rounding error of the positive formulas
TINY = 1e-280


def _sorted(q):
    """reduce to one or two positive knots with Phi(q)=sum q+Phi(-q), and sort in decreasing order"""
    cnt = (q > 0).sum(0); sg = np.where(cnt == 3, -1.0, 1.0); z = q * sg; o = np.argsort(-z, axis=0, kind="stable")
    return cnt, o, np.take_along_axis(z, o, 0)
def S_up(q):
    """upper bound for S(q) = sum q_i + 999 Phi(q), array of shape (4,n)"""
    cnt, _, z = _sorted(q); A = np.maximum(z[0], TINY); E = z[1]; B = -z[2]; c = -z[3]; s = q.sum(0)
    f1 = A * (A / (A - E)) * (A / (A + B)) * (A / (A + c))
    n, d = phi_nd(A, E, B, c)
    f = np.where(z[1] <= 0, f1, n / d) * (1 + RE) + TINY
    f = np.where(cnt == 0, 0.0, np.where(cnt == 4, s, np.where(cnt == 3, f + s, f)))
    return s + R1 * f + 1e-11 * abs(q).sum(0) + TINY
def moments(q):
    """lower and upper bounds for the moments m_i = 1 + 999 dPhi/dq_i"""
    cnt, o, z = _sorted(q); A = np.maximum(z[0], TINY); E = z[1]; B = -z[2]; c = -z[3]
    p = (A / (A - E)) * (A / (A + B)) * (A / (A + c))
    one = np.stack([p * (1 + (-E) / (A - E) + B / (A + B) + c / (A + c)), p * (A / (A - E)), p * (A / (A + B)), p * (A / (A + c))])
    two = np.stack([n / d for n, d in grad_nd(A, E, B, c)])
    g = np.empty_like(q); np.put_along_axis(g, o, np.where(z[1] <= 0, one, two), 0)
    g = np.where(cnt == 0, 0.0, np.where(cnt == 4, 1.0, np.where(cnt == 3, 1 - g, g)))
    g = np.where(np.isnan(q).any(0), np.nan, g)     # an undefined argument must never give a finite bound
    return (1 + R1 * g) * (1 - 2 * RE) - 1e-10, (1 + R1 * g) * (1 + 2 * RE) + 1e-10


# ------------------------------------------------------------------ box tests (Section 6)
SLOT = (0, 1, 3)                # arrow e tips off face SLOT[e]


def qvec(K, T, la):
    """q = sum la_e (k_e u_i - u_j - r tau_e (1,1,1,1))"""
    t = la[0] * T[0] + la[1] * T[1] + la[2] * T[2]
    return [la[0] * K[0] - t, la[1] * K[1] - la[0] - t, -(la[1] + la[2]) - t, la[2] * K[2] - t]
def mag(x): return np.maximum(abs(x.l), abs(x.h))
def mr(x):
    m = (x.l + x.h) / 2; return m, np.maximum(x.h - m, m - x.l) * (1 + 1e-15) + 1e-300
def vals(y): return [x.v for x in y]
def lo_hi_q(q): return np.stack([x.l for x in q]), np.stack([x.h for x in q])
def bound_crude(Kh, Tl, la):
    """S at the componentwise largest q. Kh are upper bounds for k, Tl lower bounds for r tau"""
    return S_up(lo_hi_q(qvec([I(a) for a in Kh], [I(a) for a in Tl], [I(l) for l in la]))[1])
def halfwidth(lo, hi):
    c = (lo + hi) / 2; return c, np.maximum(up(hi - c), up(c - lo))
def rchart(v, r, order, eps=None):
    K, T = chart(v, order, eps); return K, [jscale(t, r) for t in T]
def boxes(lo, hi): return [I(lo[k], hi[k]) for k in range(5)]
def natural(lo, hi, r):
    """value bounds on the box, natural interval extension. Valid up to P=1"""
    eps = np.where(hi[4] >= 1, 2.0 ** -40, 0.0); K, T = rchart(boxes(lo, hi), r, 0, I(eps))
    Tl = np.stack([x.v.l for x in T]); return np.stack([x.v.h for x in K]), np.where(np.isfinite(Tl), np.maximum(Tl, 0.0), 0.0)
def meanvalue(w, dc, db):
    """value bounds from centre value and gradient range"""
    Kh = []; Tl = []
    for e in range(3):
        a = sum(mag(db[0][e].g[k]) * w[k] for k in db[0][e].g); b = sum(mag(db[1][e].g[k]) * w[k] for k in db[1][e].g)
        Kh.append(up(dc[0][e].v.h + a * (1 + 1e-14))); Tl.append(dn(dc[1][e].v.l - b * (1 + 1e-14)))
    return np.stack(Kh), np.stack(Tl)
def improved(lo, hi, w, r, dc, db):
    Kh, Tl = natural(lo, hi, r); a, b = meanvalue(w, dc, db)
    return np.fmin(Kh, a), np.maximum(np.fmax(Tl, b), 0.0)
def q_range(qc, qn, rad):
    a, b = lo_hi_q(qc); c, d = lo_hi_q(qn); rad = np.stack(rad) * (1 + 1e-14)
    return np.fmax(c, dn(a - rad)), np.fmin(d, up(b + rad))
def m_range(ql, qh):
    a = moments(ql)[0]; b = moments(qh)[1]; return [I(a[i], b[i]) for i in range(4)]


def bound_first(w, la, dc, db):
    """mean value form of S(q(y)) with fixed weights. Any sign pattern of q"""
    Kc, Tc = dc; Kb, Tb = db; n = w.shape[1]; lI = [I(l) for l in la]; z = I(np.zeros(n))
    qc = qvec(vals(Kc), vals(Tc), lI); F0 = S_up(lo_hi_q(qc)[1]); rad = [0.0] * 4; co = []
    for k in range(5):
        dK = [Kb[e].g[k] * la[e] if k in Kb[e].g else z for e in range(3)]
        t = sum([Tb[e].g[k] * la[e] for e in range(3) if k in Tb[e].g], z)
        for i, x in enumerate((dK[0] - t, dK[1] - t, -t, dK[2] - t)): rad[i] = rad[i] + mag(x) * w[k]
        co.append((dK, t))
    ql, qh = q_range(qc, qvec(vals(Kb), vals(Tb), lI), rad); m = m_range(ql, qh); M = m[0] + m[1] + m[2] + m[3]
    tot = F0; sc = np.zeros((5, n))
    for k in range(5):
        dK, t = co[k]; x = dK[0] * m[0] + dK[1] * m[1] + dK[2] * m[3] - t * M
        sc[k] = mag(x) * w[k]; tot = up(tot + sc[k] * (1 + 1e-14))
    return tot, sc


def q_jac(K, T, l, Lam):
    """dq_i/dy_k when the weights have slope Lam[e][k]. Result indexed [k][i]"""
    out = []; z = l[0] * 0.0
    for k in range(5):
        a = []; t = z
        for e in range(3):
            y = K[e].v * Lam[e][k]
            if k in K[e].g: y = y + l[e] * K[e].g[k]
            a.append(y); y = T[e].v * Lam[e][k]
            if k in T[e].g: y = y + l[e] * T[e].g[k]
            t = t + y
        out.append([a[0] - t, a[1] - Lam[0][k] - t, -((z + Lam[1][k]) + Lam[2][k]) - t, a[2] - t])
    return out


def hessian(Kb, Tb, lB, Lam, Jb, be, ql, qh):
    """midpoint and radius of an enclosure of the Hessian of F(y)=S(q(y,la(y))) on the box (Section 6.3).
    ok marks boxes where q has the signs (+,-,-,+) everywhere and the weights stay >= 0"""
    n = ql.shape[1]; z = I(np.zeros(n))
    ok = (ql[0] > 0) & (ql[3] > 0) & (qh[1] < 0) & (qh[2] < 0) & (lB[0].l >= 0) & (lB[1].l >= 0) & (lB[2].l >= 0)
    m = m_range(ql, qh); M = m[0] + m[1] + m[2] + m[3]; mi = [m[0], m[1], m[3]]; ge = []
    for e in range(3):
        row = []
        for k in range(5):
            x = z
            if k in Kb[e].g: x = x + Kb[e].g[k] * mi[e]
            if k in Tb[e].g: x = x - Tb[e].g[k] * M
            row.append(x)
        ge.append(row)
    Hm = np.zeros((n, 5, 5)); Hr = np.zeros((n, 5, 5))
    for k in range(5):
        for l in range(k, 5):
            x = z
            for e in range(3):
                y = z
                if (k, l) in Kb[e].h: y = y + Kb[e].h[(k, l)] * mi[e]
                if (k, l) in Tb[e].h: y = y - Tb[e].h[(k, l)] * M
                x = x + lB[e] * y + ge[e][l] * Lam[e][k] + ge[e][k] * Lam[e][l]
            a, b = mr(x); Hm[:, k, l] = Hm[:, l, k] = a; Hr[:, k, l] = Hr[:, l, k] = b
    ps = lambda x: np.maximum(x, 1e-300)
    LO = hess_nd(ps(ql[0]), ps(ql[3]), ps(-qh[1]), ps(-qh[2])); HI = hess_nd(ps(qh[0]), ps(qh[3]), ps(-ql[1]), ps(-ql[2]))
    Pm = np.zeros((n, 4, 4)); Pr = np.zeros((n, 4, 4)); Jm = np.zeros((n, 4, 5)); Jr = np.zeros((n, 4, 5))
    for (i, j), (n0, d0), (n1, d1) in zip(HIJ, LO, HI):
        a0 = R1 * n0 / d1 * (1 - RE); a1 = R1 * n1 / d0 * (1 + RE); a = (a0 + a1) / 2; b = np.maximum(a1 - a, a - a0) * (1 + 1e-14)
        Pm[:, i, j] = Pm[:, j, i] = a; Pr[:, i, j] = Pr[:, j, i] = b
    for k in range(5):          # Phi''(q) q = 0, so a multiple of q may be added to each column
        for i in range(4): Jm[:, i, k], Jr[:, i, k] = mr(Jb[k][i] + I(ql[i], qh[i]) * be[k])
    aJ = abs(Jm); aP = abs(Pm); T_ = lambda x: x.transpose(0, 2, 1)
    Ym = Pm @ Jm; Yr = (aP @ Jr + Pr @ (aJ + Jr)) + 2e-15 * (aP @ aJ)
    Zm = T_(Jm) @ Ym; Zr = T_(aJ) @ Yr + T_(Jr) @ (abs(Ym) + Yr) + 2e-15 * (T_(aJ) @ abs(Ym))
    Hr = (Hr + np.maximum(Zr, T_(Zr))) * (1 + 1e-13) + 1e-15 * (abs(Hm) + abs(Zm)); Hm = Hm + (Zm + T_(Zm)) / 2
    return Hm, Hr + 1e-15 * abs(Hm), ok


def scaled(Hm, Hr, w):
    """Hessian in the variables x=(y-c)/w. The radii are moved to the diagonal"""
    W = w.T; WW = W[:, :, None] * W[:, None, :]; Hs = Hm * WW; rs = (Hr * WW * (1 + 1e-14) + 1e-15 * abs(Hs)).sum(2) * (1 + 1e-14)
    ix = np.arange(5); H1 = Hs.copy(); H1[:, ix, ix] = up(Hs[:, ix, ix] + rs); return H1, Hs, rs
def ldl_sup(g, A):
    """g is a list of 5 intervals, A symmetric point matrices. Upper bound for sup_x g.x - x'Ax/2 = g'A^{-1}g/2.
    Returns inf unless interval LDL' proves A positive definite"""
    n = A.shape[0]; L = [[None] * 5 for _ in range(5)]; d = []; z = []; good = np.ones(n, bool); val = np.zeros(n)
    for j in range(5):
        x = I(A[:, j, j])
        for k in range(j): x = x - L[j][k].sq() * d[k]
        good &= x.l > 0; d.append(I(np.where(good, x.l, 1.0), np.where(good, x.h, 1.0))); v = d[j].inv()
        for i in range(j + 1, 5):
            y = I(A[:, i, j])
            for k in range(j): y = y - L[i][k] * L[j][k] * d[k]
            L[i][j] = y * v
        y = g[j]
        for k in range(j): y = y - L[j][k] * z[k]
        z.append(y); val = up(val + up(y.sq().h * v.h))
    return np.where(good, up(val * 0.5), np.inf)
def box_max(gm, gr, H, steps=8):
    """upper bound for max over |x_i|<=1 of g.x+x'Hx/2, g in gm+-gr, through a diagonal multiplier D>=0:
    the maximum is at most sum(D)/2 + sup_x g.x - x'(D-H)x/2. Any D is valid. The loop only looks for a good one"""
    n = gm.shape[0]; ix = np.arange(5); dg = H[:, ix, ix]; off = abs(H).sum(2) - abs(dg)
    D = np.maximum(dg + off + abs(gm), 0) + 1e-3 * (off + abs(gm) + 1e-12); best = np.full(n, np.inf); bD = D.copy()
    def val(D):
        A = -H; A[:, ix, ix] += D
        try: x = np.linalg.solve(A, gm[:, :, None])[:, :, 0]
        except np.linalg.LinAlgError: x = np.linalg.solve(A + 1e-9 * np.eye(5), gm[:, :, None])[:, :, 0]
        pd = np.linalg.eigvalsh(A)[:, 0] > 1e-9 * abs(A).max((1, 2))
        return np.where(pd, 0.5 * D.sum(1) + 0.5 * (gm * x).sum(1), np.inf), x
    v, _ = val(np.zeros_like(D)); b = v < best; best = np.where(b, v, best); bD[b] = 0
    cur, x = val(D); b = cur < best; best = np.where(b, cur, best); bD[b] = D[b]; st = np.ones(n)
    for _ in range(steps):
        D2 = np.maximum(D * np.clip(1 + st[:, None] * (abs(x) - 1), 0.2, 3), 0); v2, x2 = val(D2); k = v2 < cur
        D[k] = D2[k]; x[k] = x2[k]; cur = np.where(k, v2, cur); st = np.where(k, st, st * 0.4)
        b = cur < best; best = np.where(b, cur, best); bD[b] = D[b]
    D = bD * (1 + 1e-12); A = -H; A[:, ix, ix] = dn(dn(D - dg))
    g = [I(dn(gm[:, k] - gr[:, k]), up(gm[:, k] + gr[:, k])) for k in range(5)]
    return up(ldl_sup(g, A) + D.sum(1) * 0.5 * (1 + 1e-14))


def bound_second(w, la, Lam, dc, db):
    """second order Taylor bound of S(q(y,la(y))) with weights la+Lam(y-c). inf where it does not apply"""
    Kc, Tc = dc; Kb, Tb = db; n = w.shape[1]; lC = [I(l) for l in la]
    lar = [sum(abs(Lam[e, k]) * w[k] for k in range(5)) * (1 + 1e-14) for e in range(3)]
    lB = [I(dn(la[e] - lar[e]), up(la[e] + lar[e])) for e in range(3)]
    qc = qvec(vals(Kc), vals(Tc), lC); a, b = lo_hi_q(qc); F0 = S_up(b)
    Jc = q_jac(Kc, Tc, lC, Lam); Jb = q_jac(Kb, Tb, lB, Lam)
    ql, qh = q_range(qc, qvec(vals(Kb), vals(Tb), lB), [sum(mag(Jb[k][i]) * w[k] for k in range(5)) for i in range(4)])
    p = moments(a)[0]; q = moments(b)[1]; mc = [I(p[i], q[i]) for i in range(4)]
    G = [mc[0] * Jc[k][0] + mc[1] * Jc[k][1] + mc[2] * Jc[k][2] + mc[3] * Jc[k][3] for k in range(5)]
    be = [-sum(Jc[k][i].l / qc[i].l for i in range(4)) / 4 for k in range(5)]; be = [np.where(np.isfinite(x), x, 0.0) for x in be]
    Hm, Hr, ok = hessian(Kb, Tb, lB, Lam, Jb, be, ql, qh); H1, Hs, rs = scaled(Hm, Hr, w)
    gm = np.empty((n, 5)); gr = np.empty((n, 5))
    for k in range(5):
        a, b = mr(G[k]); gm[:, k] = a * w[k]; gr[:, k] = b * w[k] * (1 + 1e-14) + 1e-15 * abs(gm[:, k])
    fin = np.isfinite(H1).all((1, 2)) & np.isfinite(gm).all(1) & np.isfinite(gr).all(1) & ok
    H1[~fin] = -np.eye(5); gm[~fin] = 0; gr[~fin] = 0
    tot = np.where(fin, up(F0 + box_max(gm, gr, H1)), np.inf); ix = np.arange(5)
    score = abs(gm) + gr + rs + 0.5 * (abs(Hs).sum(2) - abs(Hs[:, ix, ix])) + 0.5 * np.maximum(Hs[:, ix, ix], 0)
    return tot, fin, score


# ------------------------------------------------------------------ the cover (Section 6.4)
ROOT_LO = np.array([1 / 32.7, 1 / 32.7, 1 / 32.7, 1.0, 0.0]); ROOT_HI = np.array([0.71, 0.71, 32.7, 1070.0, 1.0])
CRUDE, MVAL, FIRST, SECOND, CUBE = 5, 6, 7, 8, 9


def split_point(lo, hi, d):
    z = np.arange(len(d)); a = lo[d, z]; b = hi[d, z]; m = (a + b) / 2
    return np.where(((d == 2) | (d == 3)) & (b > 1.5 * a), np.sqrt(a * b), m)
def split(lo, hi, d):
    """children in the order all lower halves, then all upper halves. Both share the same cut, so they cover the parent"""
    z = np.arange(len(d)); m = split_point(lo, hi, d); a = hi.copy(); a[d, z] = m; b = lo.copy(); b[d, z] = m
    assert ((lo[d, z] < m) & (m < hi[d, z])).all()
    return np.concatenate([lo, b], 1), np.concatenate([a, hi], 1)
def weights(q):
    """stored integers to weights: la_1=q0/2^15, la_3=q1/2^15, la_2=1-la_1-la_3, exact in binary64"""
    a = q[0].astype(float) / 32768; b = q[1].astype(float) / 32768; return np.stack([a, 1 - a - b, b])
def slopes(s):
    """stored half precision slopes for la_1 and la_3. The slope of la_2 is minus their sum"""
    s = s.astype(float); return np.stack([s[0], -(s[0] + s[1]), s[1]])
def leaf_bound(kind, lo, hi, la, Lam, r):
    """upper bound for max over the box of min over weights of S(q). The box is excluded when it is negative"""
    if (la < 0).any(): return np.full(lo.shape[1], np.inf)
    if kind == CRUDE:
        Kh, Tl = natural(lo, hi, r); return bound_crude(Kh, Tl, la)
    c, w = halfwidth(lo, hi); rI = I(np.float64(r)); dc = rchart(boxes(c, c), rI, 1)
    if kind == MVAL:
        Kh, Tl = improved(lo, hi, w, r, dc, rchart(boxes(lo, hi), rI, 1)); return bound_crude(Kh, Tl, la)
    if kind == FIRST: return bound_first(w, la, dc, rchart(boxes(lo, hi), rI, 1))[0]
    return bound_second(w, la, Lam, dc, rchart(boxes(lo, hi), rI, 2))[0]


# ------------------------------------------------------------------ the optimality system (Section 5), arbitrary precision
START = ["0.14756923", "0.06561359", "1.42829728", "8.81273392", "0.95097339", "0.2720", "0.6070", "0.49336070"]


def kkt(u, jac):
    """u=(X,Z,rho,kappa,P,la_1,la_2,1000 r). Values of the 8 equations and, if jac, their interval Jacobian"""
    y = u[:5]; la = [u[5], u[6], V(1) - u[5] - u[6]]; r = u[7] * V(Fr2(1, 1000)); K, T = chart(y, 2 if jac else 1); zero = V(0)
    q = qvec(vals(K), [t.v * r for t in T], la); m = [None] * 4
    nd = grad_nd(q[0], q[3], -q[1], -q[2])
    for i, (n, d) in zip((0, 3, 1, 2), nd): m[i] = n / d * 999 + 1
    M = m[0] + m[1] + m[2] + m[3]; mi = [m[0], m[1], m[3]]; mj = [m[1], m[2], m[2]]
    g = [K[e].v * mi[e] - mj[e] - T[e].v * r * M for e in range(3)]
    kg = lambda e, k: K[e].g.get(k, zero); tg = lambda e, k: T[e].g.get(k, zero)
    E = [sum((la[e] * (kg(e, k) * mi[e] - tg(e, k) * r * M) for e in range(3)), zero) for k in range(5)]
    if not jac: return g + E, q, m, la
    P2 = [[None] * 4 for _ in range(4)]
    for (i, j), (n, d) in zip(HIJ, hess_nd(q[0], q[3], -q[1], -q[2])): P2[i][j] = P2[j][i] = n / d * 999
    cons = [[K[0].v, V(-1), zero, zero], [zero, K[1].v, V(-1), zero], [zero, zero, V(-1), K[2].v]]
    cv = [[cons[e][i] - T[e].v * r for i in range(4)] for e in range(3)]; DQ = []
    for k in range(5):
        t = sum((la[e] * tg(e, k) for e in range(3)), zero) * r; b = [la[0] * kg(0, k), la[1] * kg(1, k), zero, la[2] * kg(2, k)]; DQ.append([x - t for x in b])
    for f in (0, 1): DQ.append([cv[f][i] - cv[2][i] for i in range(4)])
    tb = sum((la[e] * T[e].v for e in range(3)), zero); DQ.append([-tb] * 4); A = [[None] * 8 for _ in range(8)]
    for c in range(8):
        dm = [sum((P2[i][j] * DQ[c][j] for j in range(4)), zero) for i in range(4)]; dM = dm[0] + dm[1] + dm[2] + dm[3]
        di = [dm[0], dm[1], dm[3]]; dj = [dm[1], dm[2], dm[2]]
        for e in range(3):
            x = K[e].v * di[e] - dj[e] - T[e].v * r * dM
            if c < 5: x = x + kg(e, c) * mi[e] - tg(e, c) * r * M
            if c == 7: x = x - T[e].v * M
            A[e][c] = x
        for k in range(5):
            x = sum((la[e] * (kg(e, k) * di[e] - tg(e, k) * r * dM) for e in range(3)), zero); s = lambda e: kg(e, k) * mi[e] - tg(e, k) * r * M
            if c < 5:
                kl = (min(k, c), max(k, c)); x = x + sum((la[e] * (K[e].h.get(kl, zero) * mi[e] - T[e].h.get(kl, zero) * r * M) for e in range(3)), zero)
            elif c < 7: x = x + s(c - 5) - s(2)
            else: x = x - sum((la[e] * tg(e, k) for e in range(3)), zero) * M
            A[3 + k][c] = x
    for c in (7,):              # the last unknown is 1000 r
        for i in range(8): A[i][c] = A[i][c] * V(Fr2(1, 1000))
    return g + E, A
def Fr2(a, b): return iv.mpf(a) / b
def solve_kkt(dps=60, radius="1e-7"):
    """Newton for an approximate solution, then the Krawczyk test on a box of the given radius, then contraction.
    Returns the enclosure of the solution and the certified uniqueness radius"""
    mp.dps = iv.dps = dps; x = [mp.mpf(s) for s in START]
    def J_(u, j): return kkt([V(iv.mpf([a, b])) for a, b in u], j)
    mid = lambda v: (v.lo + v.hi) / 2
    for _ in range(40):
        g, A = J_([(a, a) for a in x], True); d = mp.lu_solve(mp.matrix([[mid(b) for b in row] for row in A]), mp.matrix([-mid(v) for v in g]))
        s = min([mp.mpf(1)] + [abs(a) / (10 * abs(b)) for a, b in zip(x, d) if b != 0]); x = [a + s * b for a, b in zip(x, d)]
        if max(abs(v) for v in d) < mp.mpf(10) ** (8 - dps): break
    rad = mp.mpf(radius); box = [(a - rad, a + rad) for a in x]; first = None
    for it in range(8):
        c = [(a + b) / 2 for a, b in box]; g = J_([(a, a) for a in c], False)[0]; A = J_(box, True)[1]
        Y = mp.matrix([[mid(b) for b in row] for row in A]) ** -1; new = []
        for i in range(8):
            s = V(c[i]) - sum((V(Y[i, j]) * g[j] for j in range(8)), V(0))
            for k in range(8):
                e = V(1 if i == k else 0) - sum((V(Y[i, j]) * A[j][k] for j in range(8)), V(0)); s = s + e * (V(iv.mpf(list(box[k]))) - c[k])
            new.append((s.lo, s.hi))
        inside = all(b[0] < n[0] and n[1] < b[1] for n, b in zip(new, box))
        if first is None:
            first = inside
            if not inside: return None, rad, x
        elif not inside: break
        box = [(max(a, n[0]), min(b, n[1])) for n, (a, b) in zip(new, box)]
    return box, rad, x


def f_out(a, b):
    """binary64 interval that contains [a,b]"""
    l = float(a); h = float(b)
    while mp.mpf(l) > a: l = float(np.nextafter(l, -np.inf))
    while mp.mpf(h) < b: h = float(np.nextafter(h, np.inf))
    return l, h


# ------------------------------------------------------------------ claim 3: strict concavity near the optimum (Section 6.5)
def local_check(box, cube, Lam, parts, r=None):
    """F(y)=S(q(y,la*+Lam(y-y*),r*)) has a negative definite Hessian on the whole cube"""
    lo, hi = cube; e = [lo[k] + (hi[k] - lo[k]) * np.arange(parts + 1) / parts for k in range(5)]
    for k in range(5): e[k][0] = lo[k]; e[k][-1] = hi[k]
    G = np.stack(np.meshgrid(*[np.arange(parts)] * 5, indexing="ij")).reshape(5, -1); good = 0
    ys = [I(*map(np.float64, f_out(*box[k]))) for k in range(5)]; ls = [V(iv.mpf(list(box[5]))), V(iv.mpf(list(box[6])))]; ls.append(V(1) - ls[0] - ls[1])
    ls = [I(*map(np.float64, f_out(v.lo, v.hi))) for v in ls]; b7 = V(iv.mpf(list(box[7]))) * V(Fr2(1, 1000)); rI = I(*map(np.float64, f_out(b7.lo, b7.hi))) if r is None else r
    for s in range(0, G.shape[1], 4096):
        g = G[:, s:s + 4096]; L = np.stack([e[k][g[k]] for k in range(5)]); H = np.stack([e[k][g[k] + 1] for k in range(5)]); c, w = halfwidth(L, H)
        Kc, Tc = rchart(boxes(c, c), rI, 1); Kb, Tb = rchart(boxes(L, H), rI, 2)
        def wt(a, b): 
            out = []
            for f in range(3):
                x = ls[f]
                for k in range(5): x = x + (I(a[k], b[k]) - ys[k]) * Lam[f, k]
                out.append(x)
            return out
        lC = wt(c, c); lB = wt(L, H); qc = qvec(vals(Kc), vals(Tc), lC); Jb = q_jac(Kb, Tb, lB, Lam); Jc = q_jac(Kc, Tc, lC, Lam)
        ql, qh = q_range(qc, qvec(vals(Kb), vals(Tb), lB), [sum(mag(Jb[k][i]) * w[k] for k in range(5)) for i in range(4)])
        be = [-sum(Jc[k][i].l / qc[i].l for i in range(4)) / 4 for k in range(5)]
        Hm, Hr, ok = hessian(Kb, Tb, lB, Lam, Jb, be, ql, qh); H1 = scaled(Hm, Hr, w)[0]; fin = ok & np.isfinite(H1).all((1, 2)); H1[~fin] = np.eye(5)
        zero = I(np.zeros(len(fin))); good += int((fin & np.isfinite(ldl_sup([zero] * 5, -H1))).sum())
    return good, G.shape[1]


# ------------------------------------------------------------------ claim 4: the cover
def cover_check(path, r, limit=None, batch=8192):
    """walk through the tree, rebuild every box from the root, and test every leaf. Returns counts and the number of failures"""
    d = np.load(path, allow_pickle=False); code = d["code"]; sizes = d["sizes"]; W = d["weights"]; Sl = d["slopes"]; cube = d["cube"]
    lo = ROOT_LO[:, None].copy(); hi = ROOT_HI[:, None].copy(); a = iw = isl = 0; fail = 0; cnt = {k: 0 for k in range(5, 10)}; nodes = 0
    for n in sizes:
        assert n == lo.shape[1]; c = code[a:a + n]; assert len(c) == n and (c <= CUBE).all(); a += n; nodes += int(n)
        lv = (c >= CRUDE) & (c <= SECOND); q = np.zeros((2, n), np.uint16); q[:, lv] = W[:, iw:iw + lv.sum()]; iw += int(lv.sum())
        sc = c == SECOND; s = np.zeros((2, 5, n), np.float16); s[:, :, sc] = Sl[:, :, isl:isl + sc.sum()]; isl += int(sc.sum())
        k = c == CUBE; cnt[CUBE] += int(k.sum()); fail += int((~((lo[:, k] >= cube[0][:, None]) & (hi[:, k] <= cube[1][:, None])).all(0)).sum())
        for kind in (CRUDE, MVAL, FIRST, SECOND):
            ix = np.nonzero(c == kind)[0]; cnt[kind] += len(ix)
            if limit is not None: ix = ix[::max(1, len(ix) // limit)] if len(ix) else ix
            for i in range(0, len(ix), batch):
                j = ix[i:i + batch]; b = leaf_bound(kind, lo[:, j], hi[:, j], weights(q[:, j]), slopes(s[:, :, j]) if kind == SECOND else None, r); fail += int((~(b < 0)).sum())
        p = c < 5; lo, hi = split(lo[:, p], hi[:, p], c[p].astype(int)) if p.any() else (lo[:, :0], hi[:, :0])
    assert lo.shape[1] == 0 and a == len(code) and iw == W.shape[1] and isl == Sl.shape[2]
    return cnt, nodes, fail


# ------------------------------------------------------------------ claims 2 and 3: exact rational geometry from vertices
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def cross(a, b): return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
def minus(a, b): return [x - y for x, y in zip(a, b)]
def gradients(v):
    """gradients of the barycentric coordinates from the four vertices"""
    g = []
    for i in range(4):
        a, b, c = [v[j] for j in range(4) if j != i]; n = cross(minus(b, a), minus(c, a)); s = dot(n, minus(v[i], a)); g.append([x / s for x in n])
    return g
def cut_moments(q, R):
    """moments 4E[rho lambda] for density R on q.lambda>0 and 1 elsewhere, q of signs (+,-,-,+).
    The heavy part is a wedge with vertices e0, e3 and the four crossing points. It is cut into three tetrahedra"""
    def cr(i, j):
        p = [Fr(0)] * 4; p[i] = -q[j] / (q[i] - q[j]); p[j] = q[i] / (q[i] - q[j]); return p
    e0 = [Fr(1), Fr(0), Fr(0), Fr(0)]; e3 = [Fr(0), Fr(0), Fr(0), Fr(1)]; a1, a2, b1, b2 = cr(0, 1), cr(0, 2), cr(3, 1), cr(3, 2); m = [Fr(1)] * 4
    def det(M):
        if len(M) == 1: return M[0][0]
        return sum((-1) ** j * M[0][j] * det([r[:j] + r[j+1:] for r in M[1:]]) for j in range(len(M)))
    for T in ([e0, a1, a2, e3], [a1, a2, e3, b1], [a2, e3, b1, b2]):
        vol = abs(det(T)); m = [m[i] + (R - 1) * vol * sum(p[i] for p in T) for i in range(4)]
    return m
def certify_design(v, q, r, R=1000):
    """exact test that the design works for radius r with stable face 2 and arrows 0->1, 1->2, 3->2. All comparisons are rational"""
    if not (q[0] > 0 and q[3] > 0 and q[1] < 0 and q[2] < 0): return False      # cut_moments is written for this sign pattern
    g = gradients(v); m = cut_moments(q, R); M = sum(m); p = [x / M for x in m]; D2 = max(dot(minus(a, b), minus(a, b)) for i, a in enumerate(v) for b in v[:i])
    if not all(x > 0 and x * x > r * r * D2 * dot(h, h) for x, h in zip(p, g)): return False
    for i, j in ((0, 1), (1, 2), (3, 2)):
        k = dot(g[i], g[j]) / dot(g[i], g[i]); s = k * p[i] - p[j]; w = [k * a - b for a, b in zip(g[i], g[j])]
        if not (s > 0 and s * s > r * r * D2 * dot(w, w)): return False
    return True
def shape_vertices(y):
    """vertices from chart values, in the arithmetic of the entries (mpf or V). Returns bx,by,cx,cy,cz as well"""
    X, Z, q, k, P = y; s = lambda x: mp.sqrt(x); a = s(k * q); c = s(k / q)
    b = [(1+X*a*a)/(1+a*a), (1-X)*a/(1+a*a), mp.mpf(0)]; cc = [-(1+Z*c*c)/(1+c*c), (1-Z)*c*P/(1+c*c), (1-Z)*c*s(1-P*P)/(1+c*c)]
    return b, cc
def dual_vertices(B, C):
    """v3=0 and v0,v1,v2 dual to g0=e-B, g1=B, g2=C. Exact for rational input"""
    g = [[1 - B[0], -B[1], -B[2]], B, C]; d = dot(g[0], cross(g[1], g[2])); z = 0 * B[0]
    return [[x / d for x in cross(g[1], g[2])], [x / d for x in cross(g[2], g[0])], [x / d for x in cross(g[0], g[1])], [z, z, z]]


def lower_check(box):
    """interval check at the solution of the system: the longest edge is v1v2, q has signs (+,-,-,+), weights positive, ball inside"""
    u = [V(iv.mpf(list(b))) for b in box]; r = u[7] * V(Fr2(1, 1000)); X, Z, rho, k, P = u[:5]; one = V(1)
    a = (k * rho).sqrt(); c = (k / rho).sqrt(); da = one / (a.sq() + 1); dc = one / (c.sq() + 1)
    B = [(X * a.sq() + 1) * da, (one - X) * a * da, V(0)]; C = [-((Z * c.sq() + 1) * dc), (one - Z) * c * P * dc, (one - Z) * c * (one - P.sq()).sqrt() * dc]
    g = [[one - B[0], -B[1], V(0)], B, C]; g.append([-(one + C[0]), -C[1], -C[2]]); D = V(0) + dot_(g[0], cross_(g[1], g[2])); w = [[x / D for x in cross_(g[1], g[2])], [x / D for x in cross_(g[2], g[0])], [x / D for x in cross_(g[0], g[1])], [V(0)] * 3]
    e2 = {(i, j): dot_([p - q for p, q in zip(w[i], w[j])], [p - q for p, q in zip(w[i], w[j])]) for i in range(4) for j in range(i)}
    ok = all((e2[(2, 1)] - v).lo > 0 for key, v in e2.items() if key != (2, 1)) and D.lo > 0
    _, q, m, la = kkt(u, False); M = m[0] + m[1] + m[2] + m[3]
    ok &= q[0].lo > 0 and q[3].lo > 0 and q[1].hi < 0 and q[2].hi < 0 and all(x.lo > 0 for x in la) and all(0 < b[0] for b in box) and box[4][1] < 1
    Lh = e2[(2, 1)].sqrt(); return ok and all((m[i] / M - r * Lh * dot_(g[i], g[i]).sqrt()).lo > 0 for i in range(4))
def dot_(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def cross_(a, b): return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]


# ------------------------------------------------------------------ tests of the enclosures and of the statement
def phi_exact(q, der=()):
    """divided differences with 60 digits. der lists up to two indices, handled by duplicated knots shifted by 1e-20"""
    if not der: return sum((q[i] ** 4 / mp.fprod(q[i] - q[j] for j in range(4) if j != i) for i in range(4) if q[i] > 0), mp.mpf(0))
    h = mp.mpf(10) ** -15; k = der[0]; a = list(q); b = list(q); a[k] += h; b[k] -= h; return (phi_exact(a, der[1:]) - phi_exact(b, der[1:])) / (2 * h)
def test_enclosures(rng, n=60):
    """random and extreme arguments against 60 digit values. Returns the number of violations"""
    mp.dps = 60; bad = 0; Q = []
    for t in range(4 * n):
        s = 10.0 ** rng.uniform(-6 if t % 4 else -14, 1, 4); sg = rng.choice([-1.0, 1.0], 4); Q.append(s * sg)
    Q = np.array(Q).T; Q[3, :20] = Q[0, :20] * (1 + 1e-13); Su = S_up(Q); ml, mh = moments(Q)
    for t in range(Q.shape[1]):
        q = [mp.mpf(x) for x in Q[:, t]]; S = sum(q) + 999 * phi_exact(q); bad += not (S <= Su[t] <= S + mp.mpf(1e-9) * sum(abs(x) for x in q))
        if t < 20: continue     # nearly equal knots: the difference quotient is not usable there
        h = min(abs(x) for x in q) * mp.mpf(10) ** -12
        for i in range(4):
            a = list(q); b = list(q); a[i] += h; b[i] -= h; m = 1 + 999 * (phi_exact(a) - phi_exact(b)) / (2 * h); bad += not (ml[i, t] - 1e-9 <= m <= mh[i, t] + 1e-9 and mh[i, t] - ml[i, t] < 1e-8)
    for t in range(n):          # Hessian of Phi, signs (+,-,-,+)
        q = [mp.mpf(x) for x in 10.0 ** rng.uniform(-2, 0, 4) * np.array([1, -1, -1, 1])]; hs = hess_nd(q[0], q[3], -q[1], -q[2])
        for (i, j), (a, b) in zip(HIJ, hs): e = phi_exact(q, (i, j)); bad += not abs(a / b - e) < mp.mpf(10) ** -15 * (1 + abs(e))
    lo = np.array([rng.uniform(.05, .3, n), rng.uniform(.04, .2, n), rng.uniform(.8, 2.5, n), rng.uniform(4, 20, n), rng.uniform(.5, .95, n)]); hi = lo * (1 + 10.0 ** rng.uniform(-9, -2, n))
    K, T = chart(boxes(lo, hi), 2); X = lo + (hi - lo) * rng.uniform(0, 1, lo.shape)
    def f(y):
        B, C = shape_vertices(y); g = [[1 - B[0], -B[1], 0], B, C, [-1 - C[0], -C[1], -C[2]]]; w = dual_vertices(B, C); d = minus(w[1], w[2]); L = mp.sqrt(dot(d, d)); out = []
        for i, j in ((0, 1), (1, 2), (3, 2)): c = cross(g[i], g[j]); out.append(dot(g[i], g[j]) / dot(g[i], g[i])); out.append(L * mp.sqrt(dot(c, c) / dot(g[i], g[i])))
        return out[0::2] + out[1::2]
    for t in range(n):
        y = [mp.mpf(x) for x in X[:, t]]; f0 = f(y); h = [x * mp.mpf(10) ** -15 for x in y]
        def sh(*a):
            z = list(y)
            for k, s in a: z[k] += s * h[k]
            return f(z)
        for o, j in enumerate(K + T):
            tol = mp.mpf(10) ** -12 * (1 + abs(f0[o])); bad += not (j.v.l[t] - tol <= f0[o] <= j.v.h[t] + tol)
        for k in range(5):
            fp, fm = sh((k, 1)), sh((k, -1)); l = int(rng.integers(0, 5)); a, b = min(k, l), max(k, l)
            if a == b: d2 = [(p - 2 * c + m) / h[a] ** 2 for p, c, m in zip(fp, f0, fm)]
            else: d2 = [(p - q - r + s) / (4 * h[a] * h[b]) for p, q, r, s in zip(sh((a, 1), (b, 1)), sh((a, 1), (b, -1)), sh((a, -1), (b, 1)), sh((a, -1), (b, -1)))]
            for o, j in enumerate(K + T):
                d1 = (fp[o] - fm[o]) / (2 * h[k]); z = I(np.zeros(n)); e = j.g.get(k, z); tol = mp.mpf(10) ** -10 * (1 + abs(d1)); bad += not (e.l[t] - tol <= d1 <= e.h[t] + tol)
                e = j.h.get((a, b), z); tol = mp.mpf(10) ** -10 * (1 + abs(d2[o])); bad += not (e.l[t] - tol <= d2[o] <= e.h[t] + tol)
    A = rng.normal(size=(n, 5, 5)); H = (A + A.transpose(0, 2, 1)) / 2; g = rng.normal(size=(n, 5)); b = box_max(g, np.zeros((n, 5)), H)
    x = rng.uniform(-1, 1, (4000, 5)); x[:2000] = np.sign(x[:2000]); val = x @ g.T + 0.5 * np.einsum("ti,nij,tj->tn", x, H, x); bad += int((val.max(0) > b).sum())
    return bad


def random_designs(rng, y, q, n=200000):
    """largest tolerated radius of random designs near and far from the optimum, straight from vertices, every root face and arrow choice"""
    s = 10.0 ** rng.uniform(-5, 0, n); Y = np.array(y)[:, None] * np.exp(s * rng.normal(size=(5, n)) * .3); Y[4] = 1 - (1 - y[4]) * np.exp(s * rng.normal(size=n) * .3)
    qq = np.array(q)[:, None] * np.exp(s * rng.normal(size=(4, n)) * .3); X, Z, rho, k, P = Y; ok = (X < 1) & (Z < 1) & (abs(P) < 1); a = np.sqrt(k*rho); c = np.sqrt(k/rho); z = 0 * a
    P = np.where(ok, P, 0.5); B = np.stack([(1+X*a*a)/(1+a*a), (1-X)*a/(1+a*a), z]); C = np.stack([-(1+Z*c*c)/(1+c*c), (1-Z)*c*P/(1+c*c), (1-Z)*c*np.sqrt(1-P*P)/(1+c*c)])
    G = np.stack([np.stack([1-B[0], -B[1], z]), B, C]); W = np.linalg.inv(G.transpose(2, 0, 1)); v = np.concatenate([W, np.zeros((n, 3, 1))], 2)
    e = v[:, :, :, None] - v[:, :, None, :]; D = np.sqrt((e ** 2).sum(1).max((1, 2))); g = np.concatenate([G, -G.sum(0)[None]]).transpose(2, 0, 1)
    ml, mh = moments(qq); m = (ml + mh) / 2; p = (m / m.sum(0)).T; gg = g @ g.transpose(0, 2, 1); nn = np.einsum("nii->ni", gg); kij = gg / nn[:, :, None]
    sl = kij * p[:, :, None] - p[:, None, :]; de = np.sqrt(np.maximum(nn[:, None, :] - gg ** 2 / nn[:, :, None], 1e-300)); rad = sl / de / D[:, None, None]
    rad[:, np.arange(4), np.arange(4)] = -1; arrow = rad.max(2); inner = (p / np.sqrt(nn) / D[:, None]).min(1)
    best = np.stack([np.minimum(np.delete(arrow, f, 1).min(1), inner) for f in range(4)]).max(0); return np.where(ok, best, -1)


RLO = 0.00049336069996607       # the cover is checked at this radius, which is below r*
def main():
    t0 = time.time(); res = {}; rng = np.random.default_rng(20261227); note = lambda s: print("   " + s + "  [%.0f s]" % (time.time() - t0), flush=True)
    path = os.path.join(HERE, "cert", "cover.npz"); print("python", sys.version.split()[0], "numpy", np.__version__, "mpmath", mpmath.__version__)
    bad = test_enclosures(rng); note("enclosure functions against 60 digit arithmetic: %d violations" % bad)
    box, rad, x = solve_kkt()
    ok = box is not None; res[1] = ok and bad == 0
    if not ok: print("CLAIM 1: FAIL"); return 1
    a, b = box[7][0] / 1000, box[7][1] / 1000; note("Krawczyk test holds with radius " + mp.nstr(rad, 3)); note("r* in [%s," % mp.nstr(a, 45)); note("      %s]" % mp.nstr(b, 45))
    names = ("X", "Z", "rho", "kappa", "P", "la_1", "la_2")
    for nme, bb in zip(names, box): print("      %-6s %s" % (nme, mp.nstr((bb[0] + bb[1]) / 2, 30)))
    res[1] &= mp.mpf("0.000493360699966073657959794058794716") < a and b < mp.mpf("0.000493360699966073657959794058794717")
    print("CLAIM 1: %s  the optimality system has exactly one solution in the box, r* = 0.000493360699966073657959794058794716..." % ("PASS" if res[1] else "FAIL"), flush=True)

    ok = lower_check(box); B, C = shape_vertices(x[:5]); f = lambda t: Fr(int(mp.nint(t * mp.mpf(10) ** 40)), 10 ** 40); v = dual_vertices([f(t) for t in B], [f(t) for t in C])
    q = [t.lo for t in kkt([V(t) for t in x], False)[1]]; q = [f(t / q[0]) for t in q]; rs = f(x[7] / 1000); step = Fr(1, 10 ** 30)
    w1 = certify_design(v, q, rs - step); w2 = certify_design(v, q, rs + step); note("limit shape: edges, signs, interior margin %s. Exact rational design: radius r*-1e-30 %s, radius r*+1e-30 %s" % (ok, w1, w2))
    res[2] = ok and w1 and not w2; print("CLAIM 2: %s  every r < r* is feasible" % ("PASS" if res[2] else "FAIL"), flush=True)

    s = Fr(1 - 16) + 999 * Fr(1, 81); n = 400000; g = rng.normal(size=(3, 3, n)) * 10.0 ** rng.uniform(-1, 1, (3, 1, n)); g3 = -g.sum(0); d = lambda a, b: (a * b).sum(0)
    ba = d(g[0], g[1]) / d(g[0], g[0]); cb = d(g[1], g[2]) / d(g[1], g[1]); dc = d(g[2], g3) / d(g[2], g[2]); k = (ba > 0) & (cb > 0) & (dc > 0); val = (ba * cb * (1 + dc))[k]
    res[3] = s < 0 and val.max() < 0.125 and k.sum() > 1000; note("chain pattern, proved by hand in Lemma 5. Checked here: the number S(1,0,-8,-8) = %s, and by sampling only: largest (c+d)/a in %d random shapes %.4f < 1/8" % (s, k.sum(), val.max()))
    print("CLAIM 3: %s  the number in Lemma 5 is negative and samples agree with its inequality (proof by hand): no chain pattern 0->1->2->3 at density cap 1000" % ("PASS" if res[3] else "FAIL"), flush=True)

    cnt, nodes, fail = cover_check(path, RLO); note("cover: %d boxes, leaves %s, failures %d" % (nodes, cnt, fail))
    c1 = cover_check(path, 0.99 * RLO, limit=400)[2]; note("negative control: same certificate at 0.99 r*, %d sampled leaves fail" % c1)
    res[4] = fail == 0 and mp.mpf(RLO) < a and c1 > 0; print("CLAIM 4: %s  no shape outside the small cube tolerates radius %.17g < r*" % ("PASS" if res[4] else "FAIL", RLO), flush=True)

    cube = np.load(path, allow_pickle=False)["cube"]; ins = all(cube[0][k] < box[k][0] and box[k][1] < cube[1][k] for k in range(5))
    Lam = np.array(LAM_LOCAL); good, tot = local_check(box, cube, Lam, 3); bad2 = local_check(box, cube, -4 * Lam, 3)[0]
    res[5] = ins and good == tot and bad2 < tot; note("concavity on %d of %d sub-boxes, optimum inside the cube %s. Negative control with wrong slopes: %d" % (good, tot, ins, bad2))
    print("CLAIM 5: %s  inside the cube the bound is strictly concave with maximum 0 at the optimum, so r* fails there too" % ("PASS" if res[5] else "FAIL"), flush=True)

    rr = random_designs(rng, [float(t) for t in x[:5]], [float(t) for t in q]); m = rr.max(); note("sampling only, not part of the proof: %d of %d random designs have a positive radius, the largest is %.12f" % ((rr > 0).sum(), len(rr), m))
    res[6] = all(res[k] for k in range(1, 6)) and b < mp.mpf(1) / 2000 and (rr > 0).sum() > 1000 and m <= float(b) * (1 + 1e-9)
    print("CLAIM 6: %s  claims 1 to 5 hold and r* < 1/2000, so B(1000) = r*, not attained, and r = 1/2000 is not feasible" % ("PASS" if res[6] else "FAIL"))
    print("total time %.0f s" % (time.time() - t0)); return 0 if all(res.values()) else 1


# slopes of the weights used in claim 5, rows la_1, la_2, la_3. Any numbers are allowed, a good choice makes the Hessian definite
LAM_LOCAL = [[-1.52, 1.261, -0.001, 0.0, 0.034], [3.849, 12.328, -0.036, -0.001, -1.332], [-2.329, -13.589, 0.037, 0.001, 1.298]]


if __name__ == "__main__":
    sys.exit(main())
