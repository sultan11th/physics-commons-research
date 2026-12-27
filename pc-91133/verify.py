#!/usr/bin/env python3
"""Checks for proof.md. Run: python3 -I verify.py  (needs numpy, one core, a few minutes).

Exact or interval arithmetic: scalar inequality, constants, explicit upper-bound family, part of Lemma 4.
Floating point: finite identities used in the proof, and consistency tests of the asymptotic bound.
The asymptotic lower bound itself is proved in proof.md. No finite computation can replace that proof.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys, math, itertools
from fractions import Fraction as Fr
from math import isqrt
import numpy as np

FAIL = []
def check(name, ok, info=""):
    print(("  ok    " if ok else "  WRONG ") + name + (("  [" + info + "]") if info else ""), flush=True)
    if not ok: FAIL.append(name)
    return bool(ok)

# ---------------------------------------------------------------- outward rounded dyadic intervals
BITS = 220
def dn(x): return Fr((x.numerator << BITS) // x.denominator, 1 << BITS)
def up(x): return -dn(-x)
class I:
    __slots__ = ("a", "b")
    def __init__(s, a, b=None):
        a = Fr(a); b = a if b is None else Fr(b)
        assert a <= b
        s.a, s.b = dn(a), up(b)
    @staticmethod
    def of(x): return x if isinstance(x, I) else I(x)
    def __add__(s, o): o = I.of(o); return I(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __neg__(s): return I(-s.b, -s.a)
    def __sub__(s, o): return s + (-I.of(o))
    def __rsub__(s, o): return I.of(o) - s
    def __mul__(s, o):
        o = I.of(o); p = [s.a*o.a, s.a*o.b, s.b*o.a, s.b*o.b]; return I(min(p), max(p))
    __rmul__ = __mul__
    def inv(s):
        assert s.a > 0 or s.b < 0
        return I(1/s.b, 1/s.a)
    def __truediv__(s, o): return s * I.of(o).inv()
    def __rtruediv__(s, o): return I.of(o) * s.inv()
    def pw(s, n):
        r, b = I(1), s
        while n:
            if n & 1: r = r * b
            b = b * b; n >>= 1
        return r
    def sqrt(s):
        assert s.a >= 0
        lo = Fr(isqrt((s.a.numerator << (2*BITS)) // s.a.denominator), 1 << BITS)
        hi = Fr(isqrt((s.b.numerator << (2*BITS)) // s.b.denominator) + 1, 1 << BITS)
        return I(lo, hi)
def iexp(x):
    """Enclosure of exp on an interval inside [-3, 3]: Taylor polynomial of degree 79 plus remainder."""
    x = I.of(x); assert -3 <= x.a and x.b <= 3
    def one(v):
        s, t = I(1), I(1)
        for k in range(1, 80):
            t = t * I(v) / k; s = s + t
        rem = 21 * Fr(3**80, math.factorial(80))      # e^3 < 21
        return I(s.a - rem, s.b + rem)
    return I(one(x.a).a, one(x.b).b)
def F(r, u):
    e = iexp(u); u = I.of(u)
    return e * (e - u + Fr(r, 6) * u * u * u) / u
def dF(r, u):                                           # u^2 e^{-u} F_r'(u), increasing in u
    e = iexp(u); u = I.of(u)
    return e * (2*u - 1) - u*u + Fr(r, 6) * (u.pw(4) + 2*u.pw(3))
def minimum(r):
    lo, hi = Fr(2, 5), Fr(1)
    assert dF(r, lo).b < 0 < dF(r, hi).a
    for _ in range(60):
        mid = (lo + hi) / 2
        g = dF(r, mid)
        if g.b < 0: lo = mid
        elif g.a > 0: hi = mid
        else: break
    enc = F(r, I(lo, hi))
    return I(lo, hi), I(enc.a, min(enc.b, F(r, lo).b))
def show(x, n=14):
    """Decimal ends rounded outward, and the width of the enclosure itself."""
    def dec(k): return f"{k // 10**n}.{k % 10**n:0{n}d}"
    lo = math.floor(x.a * 10**n); hi = math.ceil(x.b * 10**n)
    return f"[{dec(lo)}, {dec(hi)}] (width {float(x.b - x.a):.0e})"

# ---------------------------------------------------------------- floating point tools
rng = np.random.default_rng(20261227)
def quantities(T):
    N = T.shape[0]; p = np.prod(1/np.sqrt(1+T*T), axis=1)
    return N, p, p.mean(), (p*p).mean(), (p @ T).sum()/N
def split(T, eps):
    small = np.abs(T) <= eps
    L = np.where(small, T, 0.0); G = T - L
    kap = np.prod(np.where(small, 1.0, 1/np.sqrt(1+T*T)), axis=1)
    return L, G, kap

# ================================================================ Claim 2: exact noise decomposition
def claim2():
    print("Claim 2 checks: exact noise decomposition against state vectors")
    worst = 0.0; worst_old = 0.0
    for trial in range(24):
        n = [4, 5, 6, 7][trial % 4]
        th = np.triu(rng.uniform(-1, 1, (n, n)) * [0.4, 1.0, 1.55][trial % 3], 1)
        th *= np.triu(rng.random((n, n)) < 0.8, 1); th = th + th.T
        T = np.tan(th); _, p, M, q, c = quantities(T)
        # state vector in the Z basis
        z = np.array(list(itertools.product([1, -1], repeat=n)), float)
        psi = np.exp(-0.25j*np.einsum('si,ij,sj->s', z, th, z)) / 2**(n/2)
        idx = np.arange(2**n)
        def flip(i): return idx ^ (1 << (n-1-i))
        X = sum(psi[flip(i)] for i in range(n)); Z = z.sum(1)*psi
        Y = sum(-1j*z[:, i]*psi[flip(i)] for i in range(n))    # Y = -i Z X on column vectors
        mx = (psi.conj() @ X).real
        my, mz = (psi.conj() @ Y).real, (psi.conj() @ Z).real
        cov = np.array([[(Y.conj()@Y).real - my*my, (Y.conj()@Z).real - my*mz],
                        [(Y.conj()@Z).real - my*mz, (Z.conj()@Z).real - mz*mz]])
        xi_state = n*np.linalg.eigvalsh(cov)[0]/mx**2
        # formula: sum over orders
        V = {}
        for i in range(n):
            nb = [j for j in range(n) if j != i]
            for k in range(n):
                for S in itertools.combinations(nb, k):
                    amp = p[i]*np.prod([T[i, j] for j in S]) if S else p[i]
                    lab = (k, tuple(sorted(S + (i,))) if k % 2 == 0 else S)
                    V[lab] = V.get(lab, 0.0) + amp
        Vk = [sum(a*a for (kk, _), a in V.items() if kk == k)/n for k in range(n)]
        v = Vk[0] + (Vk[1]-c*c) + sum(Vk[2:])
        lam = np.linalg.eigvalsh(np.array([[v+c*c, c], [c, 1]]))[0]
        worst = max(worst, abs(lam/M**2 - xi_state)/xi_state, abs(Vk[0]-q), abs(my), abs(mz))
        # negative control: drop the coherent sum in order three (diagonal terms only)
        diag3 = sum((p[i]*np.prod([T[i, j] for j in S]))**2 for i in range(n)
                    for S in itertools.combinations([j for j in range(n) if j != i], 3))/n
        w = v - Vk[3] + diag3
        lam2 = np.linalg.eigvalsh(np.array([[w+c*c, c], [c, 1]]))[0]
        worst_old = max(worst_old, abs(lam2/M**2 - xi_state)/xi_state)
    a = check("24 random signed states, angles up to 1.55 rad", worst < 1e-8, f"max deviation {worst:.1e}")
    b = check("negative control: incoherent order three is detected", worst_old > 1e-3, f"deviation {worst_old:.1e}")
    return a and b

# ================================================================ Claim 3: Lemma 4 and the expansions
def lemma4_exact(trials=400):
    """rational z and rational rank-one projections (and complements): omega^2 <= 2 kappa^2 e_2 exactly."""
    import random
    R = random.Random(5); ok = True
    for _ in range(trials):
        n = R.randint(2, 7)
        z = [Fr(R.randint(-60, 60), R.choice([1, 3, 10, 40, 200])) for _ in range(n)]
        w = [Fr(R.randint(-9, 9)) for _ in range(n)]
        nn = sum(x*x for x in w)
        if nn == 0: continue
        off = sum(z[i]*z[j]*w[i]*w[j]/nn for i in range(n) for j in range(n) if i != j)  # same size for 1-Pi
        k2 = Fr(1)
        for x in z: k2 /= (1+x*x)
        e2 = sum(z[i]**2*z[j]**2 for i in range(n) for j in range(i))
        om2 = k2*off*off
        ok &= om2 <= 2*k2*e2 <= 2
        kap = I(k2).sqrt()
        rhs = 3*(1-kap)                                   # omega <= 3(1-kappa) through an outward square root
        ok &= I(om2).sqrt().a <= rhs.b
    return ok
def claim3():
    print("Claim 3 checks: Lemma 4, the slice expansion (5.3), the rank bound and the expansion (4.4)")
    r = check("Lemma 4 on 400 rational instances (exact arithmetic)", lemma4_exact())
    worst3, best = 0.0, 0.0
    for _ in range(20000):
        n = rng.integers(2, 9); z = rng.normal(size=n)*10**rng.uniform(-2, 1.5)*10**(rng.uniform(-1, 1, n)*rng.integers(0, 2))
        kap = np.prod(1/np.sqrt(1+z*z)); O = kap*(np.outer(z, z)-np.diag(z*z))
        ev, U = np.linalg.eigh(O); lam = max(ev[-1], 0)        # the worst Pi projects on the positive part
        if kap < 1-1e-9: worst3 = max(worst3, lam/(1-kap))
        best = max(best, lam)
    r &= check("Lemma 4 for the worst projection, 20000 vectors", worst3 <= 3 and best <= math.sqrt(2),
               f"max omega/(1-kappa) = {worst3:.3f} <= 3, max omega = {best:.3f}")
    r &= check("negative control: constant 1 instead of 3 fails", worst3 > 1)
    dev = devW = 0.0; rank_ok = True; loss_ok = True; rank_bad = False
    for trial in range(30):
        N, d = 18, 6
        T = np.zeros((N, N)); deg = np.zeros(N, int)
        for i, j in rng.permutation([(i, j) for i in range(N) for j in range(i)]):
            if deg[i] < d and deg[j] < d:
                deg[i] += 1; deg[j] += 1
                T[i, j] = T[j, i] = rng.normal()*rng.choice([0.2, 0.2, 0.2, 1.0, 20.0])
        eps = 0.3; _, p, M, q, c = quantities(T); L, G, kap = split(T, eps); a = p/kap
        A = np.einsum('i,ij,ik,in->jkn', p, T, T, T)
        ix = np.arange(N); dist = np.ones((N, N, N), bool)
        dist[ix, ix, :] = False; dist[ix, :, ix] = False; dist[:, ix, ix] = False
        A = np.where(dist, A, 0)
        Pi = np.zeros((N, N, N))
        for j in range(N):
            rows = L[L[:, j] != 0]
            if len(rows):
                U, s, Vt = np.linalg.svd(rows, full_matrices=False); Vt = Vt[s > 1e-10*s[0]]
                Pi[j] = Vt.T @ Vt; rank_ok &= len(Vt) <= d
        P2 = np.einsum('jkn,j,jkn->', A, p, Pi)
        # right side: large j directly, small j through (5.3)
        tot = 0.0
        for i in range(N):
            for j in range(N):
                if T[i, j] == 0: continue
                P = Pi[j]; dg = np.diag(P)
                if L[i, j] == 0:
                    t = T[i].copy(); t[j] = 0
                    Om = t@P@t - (t*t)@dg
                    pj = p[i]*math.sqrt(1+T[i, j]**2)
                    loss_ok &= pj*abs(Om) <= math.sqrt(2)+1e-9
                else:
                    br = G[i]@P@G[i] - (G[i]**2)@dg
                    loss_ok &= kap[i]*abs(br) <= 3*(1-kap[i])+1e-9
                    Om = (L[i]@L[i] - (L[i]**2)@dg + br - 2*L[i, j]*(L[i, j] + (P@G[i])[j] - L[i, j]*dg[j]))
                tot += p[i]*p[j]*T[i, j]*Om
        dev = max(dev, abs(tot-P2)/(1+abs(P2)))
        # expansion (4.4) with the matrix W
        tau = np.where(np.abs(T) <= 1, T, 0.0); W = (tau.T*p)@tau
        Q = (W**2).sum(); left = np.einsum('jkn,jk,n->', A, W, p); right = 0.0
        for i in range(N):
            t = T[i]; O = t@W@t - (t*t)@np.diag(W)
            right += p[i]*((t@p)*O - 2*sum(t[j]**2*p[j]*((W@t)[j]-W[j, j]*t[j]) for j in range(N)))
        q2 = sum(p[i]*tau[i]@W@tau[i] for i in range(N))
        devW = max(devW, abs(left-right)/(1+abs(left)), abs(q2-Q)/(1+Q))
        # negative control: a matrix that is not symmetric can have slices of rank larger than d
        B = np.zeros((N, N)); B[:, 0] = 0.1; B[ix, (ix+3) % N] = 0.1
        rank_bad |= np.linalg.matrix_rank(B[B[:, 0] != 0]) > d
    r &= check("slice expansion (5.3) against the full tensor, 30 signed matrices with giant entries", dev < 1e-9, f"{dev:.1e}")
    r &= check("losses in every slice obey Lemma 4", loss_ok)
    r &= check("rank of every slice is at most d", rank_ok)
    r &= check("negative control: without symmetry the rank bound fails", rank_bad)
    r &= check("expansion (4.4) and Q = tr W^2", devW < 1e-9, f"{devW:.1e}")
    return r

# ================================================================ Claim 4: order-three bound, consistency
def order3(T, d):
    N, p, M, q, c = quantities(T)
    P1 = T@T.T; T2 = T*T; P2 = T2@T2.T; T3 = T2*T; P3 = T3@T3.T
    V3 = p@((P1**3-3*P1*P2+2*P3)/6)@p/N                       # e_3 from power sums
    L, G, kap = split(T, d**(-5/12)); R = (L*L).sum(1)
    y = abs(c)/(M*math.sqrt(d)); rho = (p*R).mean()/M; mu = (1-kap).mean()
    main = M**8*y**6/q**3; tr = max(M*M*y*rho - 3*math.exp(-.5)*mu, 0)**2/q
    D = ((L.T*p)@(L*L)); V1 = ((p@T)**2).mean()
    return 6*V3, main, tr, (D**2).sum()/N, V1-c*c
def family(name, m):
    N, d = m**3, m*m; t = math.sqrt(0.57/d)
    A = np.triu(rng.random((N, N)) < 0.97*d/N, 1); A = (A | A.T).astype(float); T = t*A
    if name[0] == 'f':
        S = np.triu(np.where(rng.random((N, N)) < float(name[1:]), -1., 1.), 1); T = T*(S+S.T)
    if name == 'pairs':
        for i in range(0, N-1, 2): T[i, i+1] = T[i+1, i] = (-1)**(i//2)*0.7
    if name == 'squares':
        for i in range(0, N-3, 4):
            for x, y, s in ((0, 1, 1), (1, 2, 1), (2, 3, 1), (0, 3, -1)): T[i+x, i+y] = T[i+y, i+x] = 0.5*s
    if name == 'giant':
        for i in range(0, N//10, 2): T[i, i+1] = T[i+1, i] = 1e4
    if name == 'gauss':
        S = np.triu(1+0.5*rng.normal(size=(N, N)), 1); T = T*(S+S.T)
    return T, d
def claim4():
    print("Claim 4 checks: 6 V_3 against the bound of Proposition 7 (consistency test, the proof is in proof.md)")
    r = True; ctrl = False; print("    family    m    6V_3     bound    repeated-leaf |D|^2/N")
    for name in ('f0', 'f0.02', 'f0.1', 'f0.3', 'f0.5', 'pairs', 'squares', 'giant', 'gauss'):
        Ds = []
        for m in (6, 9, 12):
            T, d = family(name, m); s, a, b, D, dv = order3(T, d); Ds.append(D)
            print(f"    {name:8s} {m:3d}  {s:.4f}   {a+b:.4f}   {D:.4f}")
            r &= s >= a+b
            if name == 'f0' and m == 12: ctrl = s < 1.1*(a+b)
        r &= Ds[2] < Ds[0]
    check("bound holds and the repeated-leaf term decreases in every family", r)
    c = check("negative control: a bound larger by 10 percent fails for uniform signs", ctrl)
    return r and c

# ================================================================ Claim 5: scalar inequality (rigorous)
def claim5():
    print("Claim 5 checks: scalar inequality (interval arithmetic) and constants")
    u0, C0 = minimum(0); u1, C1 = minimum(1)
    print(f"    C_0 in {show(C0)}\n    C_1 in {show(C1)}\n    u_1 in {show(u1)}")
    r = check("C_1 = 3.8130396854..., C_0 = 3.7113917307...",
              Fr(38130396854, 10**10) <= C1.a and C1.b < Fr(38130396855, 10**10)
              and Fr(37113917307, 10**10) <= C0.a and C0.b < Fr(37113917308, 10**10))
    beta = 3/iexp(Fr(1, 2)); s32 = I(Fr(3, 2)).sqrt()
    r &= check("(25/16)(beta/6)sqrt(3/2) < 0.581 < 0.632 < 1-1/e",
               (Fr(25, 16)*beta/6*s32).b < Fr(581, 1000) and (1-1/iexp(1)).a > Fr(632, 1000))
    lo, hi = Fr(1), Fr(2)
    for _ in range(80):
        mid = (lo+hi)/2
        if mid**3 <= Fr(3, 2): lo = mid
        else: hi = mid
    r &= check("F_0((3/2)^(1/3)) > 5.4 > C_1, and F_0 increases from 0.6 on",
               F(0, I(lo, hi)).a > Fr(54, 10) > C1.b and dF(0, Fr(3, 5)).a > 0, f"F_0 = {float(F(0, I(lo, hi)).a):.4f}")
    # independent random test of Lemma 8 (float), and exp enclosure test
    k = 400000; u = rng.uniform(0.001, 1.5**(1/3), k); u[:k//2] = rng.normal(0.569, 0.05, k//2)
    s = rng.exponential(1, k)*10**rng.uniform(-6, 1, k); mu = 1-10**(-rng.exponential(0.3, k)*rng.integers(0, 2, k))
    mu = np.clip(mu*10**rng.uniform(-6, 0, k), 0, 1-1e-9)
    z = np.exp(u)/(1-mu)**2*(1+rng.exponential(1, k)*10**rng.uniform(-8, 1, k)*rng.integers(0, 2, k))
    b = 3*math.exp(-.5)
    def low(bb, C):
        eta = np.minimum(1, bb*mu*z/u**1.5)
        br = 1+s+np.exp(u)-1-u-u**3/6+u**3/6*((1+s)**-3.+(1-eta)**2/(1+s))
        return (br*z/u - np.exp(u)*(np.exp(u)-u+u**3/6)/u).min()
    r &= check("Lemma 8 on 400000 random points", low(b, 0) > -1e-9, f"min gap {low(b, 0):.1e}")
    r &= check("negative control: a loss constant 40 times larger breaks Lemma 8", low(40*b, 0) < -1e-3)
    # exp enclosure sanity: exp(x)exp(-x) contains 1 and widths are tiny
    ok = True
    for x in (Fr(0), Fr(1, 10**9), Fr(1, 3), Fr(57, 100), Fr(3)):
        e = iexp(x)*iexp(-x); ok &= e.a <= 1 <= e.b and iexp(x).b-iexp(x).a < Fr(1, 10**40)
        ok &= abs(float(iexp(x).a)-math.exp(x)) < 1e-13*math.exp(x)
    r &= check("exp enclosure", ok)
    return r, C0, C1, u1

# ================================================================ Claim 6: explicit upper-bound family
def gf_mul(s):
    poly = {1: 0b11, 2: 0b111, 3: 0b1011, 4: 0b10011}[s]
    def mul(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            a <<= 1; b >>= 1
            if a >> s: a ^= poly
        return r
    return mul
def family_value(m, u, sign_cost=0):
    """Enclosure of d xi^2 for the explicit graph, tan^2 = u/d with rational u. See (8.1)."""
    N, d = m**3, m*m; w = I(u)/d
    P = (1/(1+w)).pw(d); R = ((1+w).pw(m)-(1-w).pw(m))/2
    Vy = 1 + P*(N-m+(d-1)*w)*R; c2 = P*d*d*w
    v = Vy - c2; tr = Vy + 1
    lam = 2*v/(tr + (tr*tr-4*v).sqrt())
    return d*lam/P
def claim6(C1, u1):
    print("Claim 6 checks: explicit family for m a power of two (codegrees by enumeration, values by intervals)")
    r = True
    for s in (1, 2, 3):
        m = 2**s; mul = gf_mul(s); V = list(itertools.product(range(m), repeat=3))
        A = np.array([[int((z ^ z2) == (1 ^ mul(a, b2) ^ mul(b, a2))) for (a2, b2, z2) in V] for (a, b, z) in V])
        H = A@A; ab = np.array([a*m+b for a, b, _ in V]); same = ab[:, None] == ab[None, :]
        off = ~np.eye(m**3, dtype=bool)
        ok = (A == A.T).all() and A.trace() == 0 and (A.sum(0) == m*m).all() and (H[~same] == m).all() and (H[same & off] == 0).all()
        ok = ok and (A*same).sum(0).max() == 1 and (A*same).sum(0).min() == 1
        # compare the closed form with the two-cosine product formula for this graph
        T = A*math.sqrt(0.57/(m*m)); N, p, M, q, c = quantities(T); th = np.arctan(T); S = 0.0
        if m <= 4:
            for i in range(N):
                for j in range(N):
                    if i == j: S += 1; continue
                    k = [x for x in range(N) if x not in (i, j)]
                    S += .5*(np.prod(np.cos(th[i, k]-th[j, k]))-np.prod(np.cos(th[i, k]+th[j, k])))
            lam = np.linalg.eigvalsh([[S/N, c], [c, 1]])[0]
            ok = ok and abs(m*m*lam/M**2-float(family_value(m, Fr(57, 100)).a)) < 1e-9
        r &= check(f"m = {m}: regular of degree m^2, codegrees m and 0", ok)
    u = Fr(int(u1.a*10**12), 10**12); vals = []
    for s in range(3, 21):
        x = family_value(2**s, u); vals.append(x)
        if s in (3, 6, 10, 15, 20): print(f"    m = 2^{s:<2d}  d xi^2 in {show(x)}")
    dist = [max(abs(x.a-C1.a), abs(x.b-C1.b)) for x in vals]
    r &= check("distance to C_1 is below 6/m for m = 2^3 ... 2^20", all(e < Fr(6, 2**s) for s, e in zip(range(3, 21), dist)),
               f"at 2^20: {float(dist[-1]):.1e}")
    r &= check("finite sizes lie on both sides of C_1: below at m = 8, above at m = 64",
               vals[0].b < Fr(35882, 10000) < C1.a and vals[3].a > Fr(3819, 1000) > C1.b)
    r &= check("negative control: the value C_1 + 0.001 is not a lower bound", vals[-1].b < C1.a + Fr(1, 1000))
    # a circulant sample for sizes that are not powers of two
    for m in (30, 60, 90):
        N, d = m**3, m*m; g = np.random.default_rng(3)
        half = np.arange(1, (N-1)//2+1); D = d-d % 2
        pick = g.choice(half, D//2, replace=False); a = np.zeros(N); a[pick] = 1; a[N-pick] = 1
        h = np.rint(np.fft.ifft(np.abs(np.fft.fft(a))**2).real); w = 0.569359/d
        P = (1+w)**-D; Rh = ((1+w)**h-(1-w)**h)/2
        Vy = 1+P*((1+w)**a*Rh)[1:].sum(); c2 = P*D*D*w; v = Vy-c2
        x = d*2*v/(Vy+1+math.sqrt((Vy+1)**2-4*v))/P
        print(f"    circulant sample m = {m}: d xi^2 = {x:.5f}")
        r &= abs(x-float(C1.a)) < 12/m
    return r

def main():
    res = {}
    res[2] = claim2(); res[3] = claim3(); res[4] = claim4()
    res[5], C0, C1, u1 = claim5(); res[6] = claim6(C1, u1)
    text = {1: "lim m^2 S_m = C_1 for arbitrary signs (proved in proof.md, not by this program, whose checks of the ingredients pass)",
            2: "exact noise decomposition (1.1), (1.2)",
            3: "Lemma 4, slice expansion with rank at most d, expansion for repeated leaves",
            4: "order-three bound of Proposition 7 (proved in proof.md, here only a consistency test on signed families)",
            5: "scalar inequality of Section 7 with C_1 as the minimum",
            6: "explicit graphs reach C_1 in the limit"}
    res[1] = all(res.values()) and not FAIL
    print()
    for k in range(1, 7): print(f"CLAIM {k}: {'PASS' if res[k] else 'FAIL'}  {text[k]}")
    return 0 if all(res.values()) and not FAIL else 1
if __name__ == "__main__":
    sys.exit(main())
