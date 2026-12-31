#!/usr/bin/env python3
"""Checker for the counterexample to Question 4.6 of arXiv 2609.23544.
Run: python3 -I verify.py   (needs numpy, scipy and sympy, under one minute on one core)

Part A is exact: rational interval arithmetic (fractions) and symbolic identities.
Part B is floating point (a spectral Ritz method). It is an illustration and a test
of the lemmas on concrete domains. No theorem uses it.
Part D is a computer assisted proof: exact rational upper bounds, and lower bounds from
nonconforming elements with a verified Cholesky factorization (Section 8 of proof.md).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import sys
from fractions import Fraction as Q
from math import isqrt, factorial
import numpy as np
import scipy.linalg as sla
import sympy as sp
from numpy.polynomial import legendre as L

OK = {}
def show(name, cond, info=""):
    print(f"   [{'ok' if cond else 'FAILED'}] {name} {info}")
    return bool(cond)

# ---------------------------------------------------------------- intervals
class I:
    """closed interval with rational end points, all operations exact"""
    def __init__(s, lo, hi=None):
        s.lo = Q(lo); s.hi = Q(lo if hi is None else hi)
        assert s.lo <= s.hi
    @staticmethod
    def c(x): return x if isinstance(x, I) else I(x)
    def __add__(s, o): o = I.c(o); return I(s.lo + o.lo, s.hi + o.hi)
    __radd__ = __add__
    def __neg__(s): return I(-s.hi, -s.lo)
    def __sub__(s, o): return s + (-I.c(o))
    def __rsub__(s, o): return I.c(o) - s
    def __mul__(s, o):
        o = I.c(o); v = [s.lo*o.lo, s.lo*o.hi, s.hi*o.lo, s.hi*o.hi]
        return I(min(v), max(v))
    __rmul__ = __mul__
    def inv(s):
        assert s.lo > 0 or s.hi < 0
        return I(1/s.hi, 1/s.lo)
    def __truediv__(s, o): return s * I.c(o).inv()
    def __rtruediv__(s, o): return I.c(o) * s.inv()
    def __pow__(s, n):
        r = I(1)
        for _ in range(n): r = r * s
        return r

def sqrt_iv(n, digits=30):
    k = isqrt(n * 10**(2*digits))
    a = I(Q(k, 10**digits), Q(k + 1, 10**digits))
    assert a.lo**2 <= n <= a.hi**2
    return a

def atan_inv(n, terms=40):
    """enclosure of arctan(1/n) by the alternating series"""
    s = sum(Q((-1)**k, (2*k + 1) * n**(2*k + 1)) for k in range(terms))
    t = Q(1, (2*terms + 1) * n**(2*terms + 1))
    return I(s - t, s + t)

PI = 16 * atan_inv(5) - 4 * atan_inv(239)          # Machin
_s = sum(Q(1, factorial(k)) for k in range(30))
EUL = I(_s, _s + Q(2, factorial(30)))               # Euler number
R2 = sqrt_iv(2)

def bounds(e):
    """Certified constants of Sections 3 and 4 of proof.md at cut depth e.
    s1: lower bound of S_1/e^3, s2: upper bound of S_2/e^5, at this e and at every smaller e."""
    e = I(e)
    shrink = (1 - e/PI)**2
    l1 = 5/shrink                      # lambda_1 <= l1.hi
    l2 = 10/shrink                     # lambda_2 <= l2.hi
    dmax = (l1 - 5).hi                 # lambda_1 - 5 <= dmax
    c2 = 1 - dmax/8                    # c_1^2 >= c2
    G0 = I(32)/(3*PI**2) * (1 - 10*e*e/3)     # int_corner |grad phi_1|^2 >= G0 e^4
    B0 = 64*R2/(30*PI**2)              # int_cut phi_1^2 <= B0 e^5
    s1 = (I(Q(8, 13))**2 * c2**3 * G0**2 / B0).lo
    lam = I(l2.hi)                     # every formula below increases with lambda
    cos2 = (2 - R2)/4                  # cos(3 pi/8)^2
    A2 = Q(25, 4) * EUL*lam/(8*PI) * (lam/Q(48, 5))**3 / cos2
    s2 = (R2 * 8 * Q(729, 64) * A2 / (1 - lam*e*e/48)**2).hi
    return dict(l1=l1.hi, l2=l2.hi, c2=c2, A2=A2.hi, s1=s1, s2=s2)

def f(x, n=6): return f"{float(x):.{n}f}"

def part_A():
    print("Part A. Exact and symbolic checks")
    e0 = Q(1, 100)
    b = bounds(e0)
    # ---- claim 1: spectrum of T, order of the first eigenvalues, crude bounds
    p, q, m, n, r, th, lam, A = sp.symbols('p q m n r theta lambda A', positive=True)
    ok = True
    f1 = sp.sin(p)*sp.sin(2*q) + sp.sin(2*p)*sp.sin(q)
    f2 = sp.sin(p)*sp.sin(3*q) - sp.sin(3*p)*sp.sin(q)
    z = lambda x: sp.simplify(sp.expand(sp.expand_trig(x))) == 0
    ok &= show("phi_1: -Laplace f1 = 5 f1", z(sp.diff(f1, p, 2) + sp.diff(f1, q, 2) + 5*f1))
    ok &= show("phi_2: -Laplace f2 = 10 f2", z(sp.diff(f2, p, 2) + sp.diff(f2, q, 2) + 10*f2))
    ok &= show("both vanish on p=0, q=0, p+q=pi", all(z(g.subs(s)) for g in (f1, f2)
               for s in ({p: 0}, {q: 0}, {q: sp.pi - p})))
    ok &= show("f1 = 2 sin p sin q (cos p + cos q)", z(f1 - 2*sp.sin(p)*sp.sin(q)*(sp.cos(p) + sp.cos(q))))
    nrm = sp.integrate(sp.integrate(sp.expand(f1**2), (q, 0, sp.pi - p)), (p, 0, sp.pi))
    ok &= show("int_T f1^2 = pi^2/4", sp.simplify(nrm - sp.pi**2/4) == 0)
    sym = sorted(a*a + c*c for a in range(1, 9) for c in range(1, a) if (a - c) % 2 == 1)
    ant = sorted(a*a + c*c for a in range(1, 9) for c in range(1, a) if (a - c) % 2 == 0)
    ok &= show("symmetric class starts 5, 13, antisymmetric class starts 10, 20",
               sym[:2] == [5, 13] and ant[:2] == [10, 20])
    ok &= show("lambda_1 <= 5.04, lambda_2 <= 10.07 < 13 for e <= 1/100",
               b['l1'] <= Q(504, 100) and b['l2'] <= Q(1007, 100), f"({f(b['l1'])}, {f(b['l2'])})")
    OK[1] = ok
    # ---- claim 2: flux comparison
    ok = True
    e, x, c, t, k = sp.symbols('e x c t k', positive=True)
    ok &= show("int_{p+q<e} (p^2+q^2) = e^4/6",
               sp.simplify(sp.integrate(sp.integrate(p**2 + q**2, (q, 0, e - p)), (p, 0, e)) - e**4/6) == 0)
    ok &= show("int_0^e p^2 (e-p)^2 dp = e^5/30",
               sp.simplify(sp.integrate(p**2*(e - p)**2, (p, 0, e)) - e**5/30) == 0)
    w = (r**3 - lam/16*r**5)*sp.cos(3*(th - sp.pi/8))
    lap = sp.diff(w, r, 2) + sp.diff(w, r)/r + sp.diff(w, th, 2)/r**2
    ok &= show("barrier: -Laplace w = lambda r^3 cos(3(theta-pi/8))",
               sp.simplify(-lap - lam*r**3*sp.cos(3*(th - sp.pi/8))) == 0)
    ok &= show("cos(3 pi/8)^2 = (2 - sqrt 2)/4", sp.simplify(sp.cos(3*sp.pi/8)**2 - (2 - sp.sqrt(2))/4) == 0)
    ok &= show("barrier radius: sqrt(9.6/lambda) < 1, sqrt(2)*1 < pi and 3e/2 < sqrt(9.6/lambda)",
               Q(48, 50) < 1 and (R2 - PI).hi < 0 and Q(48, 5)/b['l2'] > (Q(3, 2)*e0)**2)
    ok &= show("A <= 7.32", b['A2'] <= Q(732, 100)**2, f"(A^2 <= {f(b['A2'], 4)})")
    ok &= show("S_1 >= 1.42 e^3", b['s1'] >= Q(142, 100), f"(certified {f(b['s1'], 5)})")
    ok &= show("S_2 <= 6900 e^5", b['s2'] <= 6900, f"(certified {f(b['s2'], 2)})")
    ok &= show("6900 e^2 <= 1.42/2 for e = 1/100, so S_2 <= S_1/2 for all 0 < e <= 1/100",
               6900*e0**2 <= Q(142, 200))
    bad = bounds(Q(1, 50))
    ok &= show("negative control: the same test at e = 1/50 must fail",
               not (bad['s2']*Q(1, 50)**2 < bad['s1']))
    # r = pi (1 - 1/sqrt2), sqrt2 (h - r) = r (2 - sqrt2) - e = pi (3 - 2 sqrt2) - e
    g = lambda ee: PI*(3 - 2*R2) - I(ee)
    ok &= show("cut side is farther from the incenter than r (h > r) for e = 1/100", g(e0).lo > 0)
    ok &= show("negative control: h > r must fail for the deeper cut e = 0.54", not g(Q(54, 100)).lo > 0)
    OK[2] = ok
    # ---- claim 4, exact part
    ok = show("3 pi^2/(2r)^2 = 3/(6-4 sqrt2) > 8.74 > 10.07 - 5",
              (3/(6 - 4*R2)).lo > Q(874, 100) > Q(1007, 100) - 5)
    l1, l2, mu, S1, S2, eta, rr = sp.symbols('l1 l2 mu S1 S2 eta rr', positive=True)
    D1, D2 = 2*l1/rr - eta*S1, 2*l2/rr - eta*S2
    ok &= show("limit of alpha^2 R' (l1+mu)^2 equals eta (S1 (l2+mu) - S2 (l1+mu))",
               sp.simplify((D2 + 2*mu/rr)*(l1 + mu) - (D1 + 2*mu/rr)*(l2 + mu)
                           - eta*(S1*(l2 + mu) - S2*(l1 + mu))) == 0)
    OK[4] = ok

# ---------------------------------------------------------------- floating point
def legtab(N, x):
    V = L.legvander(x, N); D = np.zeros_like(V)
    for k in range(1, N + 1):
        D[:, k] = (2*k - 1)*V[:, k-1] + (D[:, k-2] if k > 1 else 0)
    return V, D

class Trap:
    """hp Ritz method on the isosceles trapezoid with half base B at y=0 and half top T at y=H.
    Elements in y graded geometrically to both ends, Legendre polynomials in t = x/(half width).
    parity 0: symmetric class, parity 1: antisymmetric class."""
    def __init__(s, B, T, H, N, parity, dirichlet, levels=5, ratio=0.2):
        s.B, s.c, s.dir, s.N = B, (B - T)/H, dirichlet, N
        gr = ratio**np.arange(levels, 0, -1)/2
        s.y = H*np.concatenate([[0], gr, [0.5], 1 - gr[::-1], [1]]); ne = len(s.y) - 1
        s.js = np.arange(parity, N + 1, 2); nT = len(s.js); g, w = L.leggauss(N + 5)
        s.n = (ne*N + 1)*nT; s.M = np.zeros((s.n, s.n)); s.K = s.M.copy(); s.R = s.M.copy()
        s.side = []; sl = np.sqrt(1 + s.c**2)
        for k in range(ne):
            half = (s.y[k+1] - s.y[k])/2; Y = s.y[k] + (g + 1)*half
            yy, tt = np.meshgrid(Y, g, indexing='ij')
            W = np.outer(w*half*(B - s.c*Y), w).ravel()
            J, V, Vx, Vy = s.basis(k, yy.ravel(), tt.ravel()); ix = np.ix_(J, J)
            s.M[ix] += (V.T*W)@V; s.K[ix] += (Vx.T*W)@Vx + (Vy.T*W)@Vy
            for sg in (1.0, -1.0):
                J, V, Vx, Vy = s.basis(k, Y, np.full_like(Y, sg))
                s.R[ix] += (V.T*(w*half*sl))@V; s.side.append(("leg", w*half*sl, J, (sg*Vx + s.c*Vy)/sl))
        for nm, k, y, wd, sg in (("base", 0, 0.0, B, -1), ("top", ne - 1, H, T, 1)):
            J, V, Vx, Vy = s.basis(k, np.full_like(g, y), g)
            s.R[np.ix_(J, J)] += (V.T*(w*wd))@V; s.side.append((nm, w*wd, J, sg*Vy))
        s.free = np.ones(s.n, bool)
        if dirichlet: s.free[:nT] = False; s.free[-nT:] = False
    def basis(s, k, y, t):
        N = s.N; a, b = s.y[k], s.y[k+1]; z = 2*(y - a)/(b - a) - 1; P, D = legtab(N, z)
        S = np.zeros((len(z), N + 1)); dS = S.copy()
        S[:, 0] = (1 - z)/2; dS[:, 0] = -.5; S[:, N] = (1 + z)/2; dS[:, N] = .5
        for m in range(2, N + 1):
            q = np.sqrt(2*(2*m - 1)); S[:, m-1] = (P[:, m] - P[:, m-2])/q; dS[:, m-1] = (D[:, m] - D[:, m-2])/q
        dS *= 2/(b - a); X, DX = legtab(N, t); X = X[:, s.js]; DX = DX[:, s.js]
        if s.dir: DX = DX*(1 - t*t)[:, None] - 2*t[:, None]*X; X = X*(1 - t*t)[:, None]
        wd = (s.B - s.c*y)[:, None, None]
        V = S[:, :, None]*X[:, None, :]; Vx = S[:, :, None]*DX[:, None, :]/wd
        Vy = dS[:, :, None]*X[:, None, :] + S[:, :, None]*DX[:, None, :]*(t[:, None, None]*s.c)/wd
        f = lambda A: A.reshape(len(y), -1); nT = len(s.js)
        return np.arange(k*N*nT, (k*N + N + 1)*nT), f(V), f(Vx), f(Vy)
    def solve(s, alpha=0.0, k=2):
        ix = np.ix_(s.free, s.free); A = (s.K + alpha*s.R)[ix]
        d = 1/np.sqrt(np.diag(A)); O = np.outer(d, d); C = np.linalg.cholesky(A*O)
        X = np.linalg.solve(C, s.M[ix]*O); X = np.linalg.solve(C, X.T)
        l, Z = np.linalg.eigh((X + X.T)/2); l = l[::-1][:k]; Z = Z[:, ::-1][:, :k]
        U = np.zeros((s.n, k)); U[s.free] = d[:, None]*np.linalg.solve(C.T, Z)/np.sqrt(l)
        return 1/l, U
    def flux(s, u):
        o = {}
        for nm, bw, J, G in s.side: o[nm] = o.get(nm, 0) + float(bw@(G@u[J])**2)
        return o
    def value(s, u, x, y):
        o = np.zeros_like(x); t = x/(s.B - s.c*y)
        for k in range(len(s.y) - 1):
            i = (y >= s.y[k]) & (y < s.y[k+1])
            if i.any():
                J, V, _, _ = s.basis(k, y[i], t[i]); o[i] = V@u[J]
        return o

def Cut(e, N, parity, dirichlet):
    """{p,q>0, e<p+q<pi} with x=(p-q)/sqrt2, y=(pi-p-q)/sqrt2. The side 'top' is the cut side."""
    a = np.sqrt(2)
    return Trap(np.pi/a, e/a, (np.pi - e)/a, N, parity, dirichlet)

def kappa(alpha, r):
    """lowest Robin eigenvalue of an interval of length 2r"""
    lo, hi = 0.0, np.pi/(2*r)
    for _ in range(200):
        k = (lo + hi)/2
        if k*np.sin(k*r) < alpha*np.cos(k*r): lo = k
        else: hi = k
    return lo*lo

def increasing(v): return all(x < y for x, y in zip(v, v[1:]))

def part_B():
    print("Part B. Floating point tests (not certified, not used in the proof)")
    r = np.pi*(1 - 1/np.sqrt(2)); N = 14
    ok2, ok3, ok4 = True, True, True
    for e in (0.5, 0.3):
        lam, S, D, nxt = [], [], [], []
        for par in (0, 1):
            c = Cut(e, N, par, True); l, U = c.solve(); F = c.flux(U[:, 0])
            lam.append(l[0]); nxt.append(l[1]); S.append(F["top"]); D.append(sum(F.values()))
            if par:
                u = U[:, 0]*np.sign(c.value(U[:, 0], np.array([0.7]), np.array([0.8]))[0])
        h = (2*r - e)/np.sqrt(2); eta = (h - r)/r
        rel = [(r*D[k] + (h - r)*S[k])/(2*lam[k]) for k in (0, 1)]
        ok3 &= show(f"e={e}: Rellich identity to 2e-4", max(abs(x - 1) for x in rel) < 2e-4,
                    f"(quotients {rel[0]:.5f}, {rel[1]:.5f})")
        ok3 &= show(f"e={e}: order sym < antisym < second sym, antisym", lam[0] < lam[1] < min(nxt),
                    f"({lam[0]:.6f}, {lam[1]:.6f}, {nxt[0]:.4f}, {nxt[1]:.4f})")
        de = lam[0] - 5
        low = de**2*(1 - de/8)*30*np.pi**2/(64*np.sqrt(2)*e**5)
        G = 32/(3*np.pi**2)*e**4*(1 - 10*e*e/3)
        ok2 &= show(f"e={e}: Lemma 5 bounds", de >= 8/13*G*(1 - de/8) and S[0] >= low,
                    f"(lambda_1-5 = {de:.4e} >= {8/13*G*(1-de/8):.3e}, S_1 = {S[0]:.4f} >= {low:.4f})")
        A = 2.5*np.sqrt(np.e*lam[1]/(8*np.pi))*(lam[1]/9.6)**1.5/np.cos(3*np.pi/8)
        R = np.sqrt(9.6/lam[1]); rng = np.random.default_rng(1)
        ph = rng.uniform(0, np.pi/4, 20000); rr = R*np.sqrt(rng.uniform(0, 1, 20000))
        P, Qq = rr*np.cos(ph), rr*np.sin(ph); inn = P + Qq > e
        val = c.value(u, ((P - Qq)/np.sqrt(2))[inn], ((np.pi - P - Qq)/np.sqrt(2))[inn])
        ok2 &= show(f"e={e}: Lemma 6, 0 <= u_2 <= A r^3 at {inn.sum()} random points",
                    val.min() > -1e-6 and np.all(val <= A*rr[inn]**3), f"(max quotient {np.max(val/(A*rr[inn]**3)):.3f})")
        k = np.sqrt(lam[1]); up = np.sqrt(2)*e*(A*(1.5*e)**3*k/np.sin(k*e/(2*np.sqrt(2))))**2
        ok2 &= show(f"e={e}: Lemma 7, S_2 = {S[1]:.3e} <= {up:.3e}", S[1] <= up)
        ok2 &= show(f"e={e}: S_2 < S_1 also here", S[1] < S[0])
    e = np.pi/10; al = [40.0, 80.0, 160.0, 320.0]
    Ro = [Cut(e, N, par, False) for par in (0, 1)]
    Di = [Cut(e, N, par, True).solve()[0][0] for par in (0, 1)]
    lam = np.array([[c.solve(a)[0][0] for a in al] for c in Ro])
    for m in (0, 1, 2):
        kap = np.array([kappa(a, r) for a in al]); ki = (np.pi/(2*r))**2
        rat = list((lam[1] + m*kap)/(lam[0] + m*kap)) + [(Di[1] + m*ki)/(Di[0] + m*ki)]
        good = show(f"d={m+2}, e=pi/10: ratio increases along alpha = 40, 80, 160, 320, infinity", increasing(rat),
                    "(" + ", ".join(f"{x:.5f}" for x in rat) + ")")
        if m == 0: ok3 &= good
        else: ok4 &= good
    deep = [Cut(1.5, N, par, False) for par in (0, 1)]
    v = [deep[1].solve(a)[0][0]/deep[0].solve(a)[0][0] for a in al]
    ok3 &= show("negative control: a deep cut e=1.5 (h < r) must not show an increase", not increasing(v),
                "(" + ", ".join(f"{x:.6f}" for x in v) + ")")
    bx = [(kappa2(a, 1.0) + kappa(a, 0.6))/(kappa(a, 1.0) + kappa(a, 0.6)) for a in al]
    ok3 &= show("negative control: a rectangle must not show an increase", not increasing(bx),
                "(" + ", ".join(f"{x:.6f}" for x in bx) + ")")
    OK[2] &= ok2; OK[3] = ok3; OK[4] &= ok4

def kappa2(alpha, r):
    """second Robin eigenvalue of an interval of length 2r: k cos(kr) + alpha sin(kr) = 0, pi/2 < kr < pi"""
    lo, hi = np.pi/(2*r), np.pi/r
    for _ in range(200):
        k = (lo + hi)/2
        if k*np.cos(k*r) + alpha*np.sin(k*r) > 0: lo = k
        else: hi = k
    return lo*lo

def part_C():
    """Claim 5: the bodies K_n = {sum_i exp(n(a_i.x-1)) + |x|^2/n^2 < 1} lie between (1-eps)P and P."""
    print("Part C. Smooth convex bodies inside the polygon (floating point sample of the exact inequality)")
    r = np.pi*(1 - 1/np.sqrt(2)); e = 0.01; h = (2*r - e)/np.sqrt(2)
    a = np.array([[-1/r, 0], [0, -1/r], [1/(r*np.sqrt(2)), 1/(r*np.sqrt(2))], [-1/(h*np.sqrt(2)), -1/(h*np.sqrt(2))]])
    n, eps = 400, 0.02; rng = np.random.default_rng(2)
    x = rng.uniform(-3, 3, (200000, 2)); g = (x@a.T).max(axis=1)
    F = lambda y: np.exp(np.minimum(n*(y@a.T - 1), 50)).sum(axis=1) + (y**2).sum(axis=1)/n**2
    fx = F(x)
    ok = show("(1-eps)P inside K_n", np.all(fx[g <= 1 - eps] < 1), f"({(g <= 1-eps).sum()} points)")
    ok &= show("K_n inside P", np.all(g[fx < 1] < 1), f"({(fx < 1).sum()} points)")
    ok &= show("negative control: K_n is not inside (1-eps)P", not np.all(g[fx < 1] < 1 - eps))
    OK[5] = ok

# ---------------------------------------------------------------- claim 6: certified pair of parameters
# Trapezoid Q with vertices (+-25,0), (+-10,36). Legs of length 39. Half width 25-5y/12.
# Certified numbers of Theorem 3, as printed in proof.md:
U1_DIR = Q(16479, 10**6)     # lambda_1(Dirichlet) <= U1_DIR
U2_A = Q(35302, 10**6)       # lambda_2(1) <= U2_A
L1_A = Q(14695, 10**6)       # lambda_1(1) >= L1_A
L2_B = Q(39599, 10**6)       # lambda_2(b) >= L2_B for b >= 1000

def legendre_exact(n):
    P = [[Q(1)], [Q(0), Q(1)]]
    for k in range(2, n + 1):
        a = [Q(0)] + [Q(2*k - 1, k)*c for c in P[k-1]]
        for i, c in enumerate(P[k-2]): a[i] -= Q(k - 1, k)*c
        P.append(a)
    return P

class Poly:
    """polynomials in X = x/25 and Z = y/18-1 with rational coefficients, exact integrals over Q"""
    W = {0: Q(7, 10), 1: Q(-3, 10)}         # half width / 25 = (7-3Z)/10
    Wp = [{0: Q(1)}]
    mom = {}
    @classmethod
    def wpow(c, n):
        while len(c.Wp) <= n:
            o = {}
            for i, a in c.Wp[-1].items():
                for j, b in c.W.items(): o[i+j] = o.get(i+j, 0) + a*b
            c.Wp.append(o)
        return c.Wp[n]
    @staticmethod
    def int1(p):                             # int_{-1}^{1} p(Z) dZ
        return sum((2*a/(k + 1) for k, a in p.items() if k % 2 == 0), Q(0))
    @classmethod
    def moment(c, i, j):                     # int_Q X^i Z^j dx dy
        if i % 2: return Q(0)
        if (i, j) not in c.mom:
            c.mom[i, j] = 25*18*Q(2, i + 1)*c.int1({k + j: a for k, a in c.wpow(i + 1).items()})
        return c.mom[i, j]
    @staticmethod
    def mul(f, g):
        o = {}
        for (i, j), a in f.items():
            for (k, l), b in g.items(): o[i+k, j+l] = o.get((i+k, j+l), 0) + a*b
        return o
    @classmethod
    def sqint(c, f):
        return sum((a*c.moment(*k) for k, a in c.mul(f, f).items()), Q(0))
    @staticmethod
    def dX(f): return {(i-1, j): i*a for (i, j), a in f.items() if i}
    @staticmethod
    def dZ(f): return {(i, j-1): j*a for (i, j), a in f.items() if j}
    @classmethod
    def quotient(c, f, alpha):
        """exact Rayleigh quotient q_alpha[f]/||f||^2"""
        num = c.sqint(c.dX(f))/625 + c.sqint(c.dZ(f))/324
        leg = {}
        for (i, j), a in f.items():
            for k, b in c.wpow(i).items(): leg[k+j] = leg.get(k+j, 0) + a*b
        sq = lambda p: c._sq1(p)
        bd = 2*Q(39, 36)*18*c.int1(sq(leg))
        for z, half in ((-1, Q(1)), (1, Q(2, 5))):       # base y=0, top y=36, |X| <= half
            p = {}
            for (i, j), a in f.items(): p[i] = p.get(i, 0) + a*z**j
            bd += 25*sum((2*a*half**(k + 1)/(k + 1) for k, a in sq(p).items() if k % 2 == 0), Q(0))
        return (num + alpha*bd)/c.sqint(f), bd
    @staticmethod
    def _sq1(p):
        o = {}
        for i, a in p.items():
            for j, b in p.items(): o[i+j] = o.get(i+j, 0) + a*b
        return o

def ritz_certified(deg, parity, dirichlet, alpha):
    """float Ritz step to find a trial polynomial, then its exact quotient. The float step needs no trust."""
    idx = [(i, j) for i in range(parity, deg + 1, 2) for j in range(deg + 1 - i)]
    g, w = L.leggauss(deg + 8); y = 18*(g + 1); wd = 25 - 5*y/12
    def ev(x, y):
        X, DX = legtab(deg, x/25); Z, DZ = legtab(deg, y/18 - 1)
        i = [a for a, _ in idx]; j = [b for _, b in idx]
        V, Vx, Vy = X[:, i]*Z[:, j], DX[:, i]*Z[:, j]/25, X[:, i]*DZ[:, j]/18
        if dirichlet:
            h = 1 - 0.3*(y/18); a, z = x/25, y/18 - 1
            b = (1 - z*z)*(h*h - a*a); bx = -2*a*(1 - z*z)/25
            by = (-2*z*(h*h - a*a) + (1 - z*z)*2*h*(-0.3))/18
            Vx = bx[:, None]*V + b[:, None]*Vx; Vy = by[:, None]*V + b[:, None]*Vy; V = b[:, None]*V
        return V, Vx, Vy
    xx = np.outer(wd, g).ravel(); yy = np.repeat(y, len(g)); W = np.outer(w*18*wd, w).ravel()
    V, Vx, Vy = ev(xx, yy); M = (V.T*W)@V; A = (Vx.T*W)@Vx + (Vy.T*W)@Vy
    if not dirichlet:
        for x_, y_, bw in ((wd, y, 2*w*18*39/36), (25*g, 0*g, 25*w), (10*g, 0*g + 36, 10*w)):
            B = ev(x_, y_)[0]; A += alpha*(B.T*bw)@B
    d = 1/np.sqrt(np.diag(M)); m, U = np.linalg.eigh(M*np.outer(d, d)); k = m > 1e-12*m[-1]
    T = d[:, None]*U[:, k]/np.sqrt(m[k]); c = T@np.linalg.eigh(T.T@A@T)[1][:, 0]; c /= np.abs(c).max()
    P = legendre_exact(deg); f = {}
    for (i, j), ci in zip(idx, c):
        ci = Q(round(ci*2**44), 2**44)
        for r, a in enumerate(P[i]):
            if a:
                for s, b in enumerate(P[j]):
                    if b: f[r, s] = f.get((r, s), 0) + ci*a*b
    if dirichlet:     # factor (1-Z^2)(W(Z)^2-X^2), zero on the whole boundary
        bub = {}
        for (i, j), a in {(0, 0): Q(49, 100), (0, 1): Q(-42, 100), (0, 2): Q(9, 100), (2, 0): Q(-1)}.items():
            bub[i, j] = bub.get((i, j), 0) + a; bub[i, j+2] = bub.get((i, j+2), 0) - a
        f = Poly.mul(f, bub)
    val, bd = Poly.quotient(f, Q(alpha))
    assert not dirichlet or bd == 0
    assert all(i % 2 == parity for i, _ in f)
    return val

def cr_matrix(n, nx, odd, b, mu):
    """K + b*(edge means) - mu*M for Crouzeix-Raviart elements on the half trapezoid x>0, after scaling to
    unit diagonal. Free (Neumann) at x=0 for the symmetric class, zero there for the antisymmetric class.
    Returns rows, columns, values (lower triangle) and the size."""
    hx, ly, lx = 10/nx, 36/n, 15/n
    nc = lambda j: nx + n - j
    H, V, D, m = [], [], [], 0
    for j in range(n + 1):
        k = nc(j) if j < n else nx
        H.append(m + np.arange(k)); m += k
        if j < n: V.append(m + 2*np.arange(k)); D.append(m + 2*np.arange(k) + 1); m += 2*k
    M, K, r, c, x = np.zeros(m), np.zeros(m), [], [], []
    def tri(h, v, d, l):                      # right triangles with legs l (edge h) and ly (edge v), hypotenuse d
        ar = l*ly/2
        for e in (h, v, d): np.add.at(M, e, ar/3)
        np.add.at(K, h, l*l/ar); np.add.at(K, v, ly*ly/ar); np.add.at(K, d, (l*l + ly*ly)/ar)
        r.extend((h, v)); c.extend((d, d)); x.extend((-l*l/ar, -ly*ly/ar))
    for j in range(n):
        k = nc(j); l = np.r_[np.full(nx, hx), np.full(k - nx, lx)]
        tri(H[j], V[j], D[j], l)
        tri(H[j+1][:k-1], V[j][1:], D[j][:k-1], l[:k-1])
        K[D[j][-1]] += b*39/n
    K[H[0]] += b*np.r_[np.full(nx, hx), np.full(n, lx)]; K[H[n]] += b*hx
    keep = np.ones(m, bool)
    if odd: keep[[v[0] for v in V]] = False
    new = np.cumsum(keep) - 1
    r, c, x = np.concatenate(r), np.concatenate(c), np.concatenate(x)
    i = keep[r] & keep[c]; r, c, x = new[r[i]], new[c[i]], x[i]
    dg = (K - mu*M)[keep]
    if dg.min() <= 0: return None
    s = 1/np.sqrt(dg); m = len(dg)
    lo, hi = np.maximum(r, c), np.minimum(r, c)
    return np.r_[lo, np.arange(m)], np.r_[hi, np.arange(m)], np.r_[x*s[r]*s[c], np.ones(m)], m

U_ = 2.0**-53
SHIFT = 1e-9
def certified_positive(chol_norm, m):
    """Cholesky of A-SHIFT finished with factor C. Then A-SHIFT >= -gamma |C|_1 |C|_inf (backward error bound),
    and forming A in floating point changed it by less than 1e-12 in norm."""
    gam = (m + 3)*U_/(1 - (m + 3)*U_)
    return SHIFT - 1.01*gam*chol_norm - 1e-12 > 0

def eig_lower_bound(Lb, n, nx, odd, b, index):
    """True only if the eigenvalue number index (1 or 2) of the class is proved to be >= Lb (Lemma 12)."""
    l2 = max(Q(36, n), Q(15, n), Q(10, nx))
    C2 = (l2**2/PI**2).hi + max(2*(Q(15, n)**2 + Q(36, n)**2), 2*(Q(10, nx)**2 + Q(36, n)**2))/144
    mu = float(Lb/(1 - C2*Lb))*(1 + 1e-14)            # Lb = mu/(1+C2 mu), mu rounded up
    A = cr_matrix(n, nx, odd, b, mu)
    if A is None: return False
    r, c, x, m = A; bw = int((r - c).max())
    try:
        if index == 1:
            ab = np.zeros((bw + 1, m)); np.add.at(ab, (r - c, c), x); ab[0] -= SHIFT
            C = np.abs(sla.cholesky_banded(ab, overwrite_ab=True, lower=True, check_finite=False))
            col = C.sum(axis=0).max(); row = np.zeros(m)
            for k in range(bw + 1): row[k:] += C[k, :m-k]
            return certified_positive(col*row.max(), m)
        F = np.zeros((m, m)); np.add.at(F, (r, c), x); F = F + F.T; F[np.arange(m), np.arange(m)] -= 1
        z = sla.eigh(F, subset_by_index=[0, 0])[1][:, 0]        # any vector z is allowed, |z| = 1
        F += 0.5*np.outer(z, z); F[np.arange(m), np.arange(m)] -= SHIFT
        C = np.abs(np.linalg.cholesky(F))
        return certified_positive(C.sum(axis=0).max()*C.sum(axis=1).max(), m)
    except np.linalg.LinAlgError:
        return False

def part_D():
    print("Part D. Certified pair of parameters on the trapezoid (+-25,0), (+-10,36)")
    u1 = ritz_certified(14, 0, True, 0); u2 = ritz_certified(17, 1, False, 1)
    ok = show(f"lambda_1(Dirichlet) <= {float(U1_DIR)}", u1 <= U1_DIR, f"(exact quotient of a polynomial, about {f(u1, 8)})")
    ok &= show(f"lambda_2(1) <= {float(U2_A)}", u2 <= U2_A, f"(exact quotient of an odd polynomial, about {f(u2, 8)})")
    ok &= show(f"lambda_1(1) >= {float(L1_A)}", eig_lower_bound(L1_A, 144, 40, False, 1.0, 1), "(nonconforming elements, verified Cholesky)")
    ok &= show(f"lambda_1 of the antisymmetric class at b=1000 >= {float(L2_B)}", eig_lower_bound(L2_B, 144, 40, True, 1000.0, 1))
    ok &= show(f"lambda_2 of the symmetric class at b=1000 >= {float(L2_B)}", eig_lower_bound(L2_B, 36, 10, False, 1000.0, 2))
    ok &= show("U2_A/L1_A < 2.4024 < 2.4029 < L2_B/U1_DIR", U2_A/L1_A < Q(24024, 10**4) < Q(24029, 10**4) < L2_B/U1_DIR,
               f"({f(U2_A/L1_A)}, {f(L2_B/U1_DIR)})")
    ok &= show("negative control: a lower bound above the true value (0.0148 for lambda_1(1)) must fail",
               not eig_lower_bound(Q(148, 10**4), 72, 20, False, 1.0, 1))
    ok &= show("negative control: 0.0405 for the second symmetric eigenvalue at b=1000 must fail",
               not eig_lower_bound(Q(405, 10**4), 36, 10, False, 1000.0, 2))
    OK[6] = ok

if __name__ == "__main__":
    part_A(); part_B(); part_C(); part_D()
    T = {1: "spectrum of the uncut triangle, order and upper bounds of the two lowest eigenvalues (exact)",
         2: "S_2 <= S_1/2 for 0 < e <= 1/100: all constants (exact), lemmas sampled at e=0.3, 0.5 (floating point)",
         3: "plane: Rellich identity and increase of the ratio, floating point test only, the claim is proved in proof.md",
         4: "d >= 3: gap condition and limit formula (exact), d=3,4 sampled (floating point), the claim is proved in proof.md",
         5: "smooth domains: only the inclusions of K_n are sampled, the claim is proved in proof.md",
         6: "R(1) < 2.4024 < 2.4029 < R(b) for all b >= 1000 on the trapezoid (+-25,0), (+-10,36): all numbers certified"}
    print()
    for k in sorted(T): print(f"CLAIM {k}: {'PASS' if OK[k] else 'FAIL'}  {T[k]}")
    sys.exit(0 if all(OK[k] for k in T) else 1)
