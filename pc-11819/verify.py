#!/usr/bin/env python3
"""Checks for the two biased trine families (bipartite Bell locality).  Run: python3 -I verify.py
Exact parts use fractions, the field Q(sqrt3), sympy identities and outward rounded intervals.
Floating point is used only in the tests marked 'numerical test'."""
import itertools, math, random, sys
from fractions import Fraction as Fr
import numpy as np, sympy as sp
from scipy.optimize import linprog

RESULT = {}
def claim(n, ok, text):
    RESULT[n] = RESULT.get(n, True) and bool(ok)
    print(f"  [{'ok' if ok else 'BAD'}] {text}", flush=True)
def done(n, text): print(f"CLAIM {n}: {'PASS' if RESULT[n] else 'FAIL'}  {text}\n", flush=True)

# ---------------------------------------------------------------- Q(sqrt3)
class Q3:
    def __init__(s, a, c=0): s.a, s.c = Fr(a), Fr(c)
    def __add__(s, o): o = q3(o); return Q3(s.a+o.a, s.c+o.c)
    __radd__ = __add__
    def __neg__(s): return Q3(-s.a, -s.c)
    def __sub__(s, o): return s+(-q3(o))
    def __rsub__(s, o): return q3(o)-s
    def __mul__(s, o): o = q3(o); return Q3(s.a*o.a+3*s.c*o.c, s.a*o.c+s.c*o.a)
    __rmul__ = __mul__
    def sign(s):
        sa, sc = (s.a > 0)-(s.a < 0), (s.c > 0)-(s.c < 0)
        if sa*sc >= 0: return sa or sc
        d = s.a**2-3*s.c**2
        return sa if d > 0 else sc
    def __float__(s): return float(s.a)+float(s.c)*math.sqrt(3)
def q3(x): return x if isinstance(x, Q3) else Q3(x)
R3 = Q3(0, 1)
# real symmetric 2x2 matrices as (m00, m01, m11); t + x sigma_x + z sigma_z = (t+z, x, t-z)
def mat(t, x, z): return (q3(t)+z, q3(x), q3(t)-z)
def add(*A): return tuple(sum((m[i] for m in A), q3(0)) for i in range(3))
def scal(c, A): return tuple(q3(c)*x for x in A)
def sub(A, B): return add(A, scal(-1, B))
def psd(A): return A[0].sign() >= 0 and A[2].sign() >= 0 and (A[0]*A[2]-A[1]*A[1]).sign() >= 0
def ev(A, B, psi):
    """<psi| A (x) B |psi> from the full 4x4 Kronecker product, psi[i][j] real, exact."""
    a = ((A[0], A[1]), (A[1], A[2])); b = ((B[0], B[1]), (B[1], B[2]))
    return sum((a[i][k]*b[j][l]*(psi[i][j]*psi[k][l]) for i in (0, 1) for j in (0, 1) for k in (0, 1)
                for l in (0, 1) if psi[i][j] and psi[k][l]), q3(0))

# ---------------------------------------------------------------- Claim 1: the finite list of conditions
def primitive(v):
    g = 0; L = 1
    for x in v: L = L*x.denominator//math.gcd(L, x.denominator)
    w = [int(x*L) for x in v]
    for x in w: g = math.gcd(g, x)
    return tuple(x//g for x in w) if g else tuple(w)
CUBE = list(itertools.product((0, 1), repeat=3))
def solve(M, y):
    n = len(M); A = [list(map(Fr, r))+[Fr(t)] for r, t in zip(M, y)]
    for i in range(n):
        p = next((r for r in range(i, n) if A[r][i] != 0), None)
        if p is None: return None
        A[i], A[p] = A[p], A[i]; A[i] = [x/A[i][i] for x in A[i]]
        for r in range(n):
            if r != i and A[r][i] != 0: A[r] = [x-A[r][i]*z for x, z in zip(A[r], A[i])]
    return [r[n] for r in A]
FREE = [(1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)]   # g is normalised to 0 at 000, 100, 010, 001
def full(g4): d = dict(zip(FREE, g4)); return [Fr(d.get(v, 0)) for v in CUBE]
def reduce4(g):       # subtract the affine function that agrees with g at 000, 100, 010, 001
    d = dict(zip(CUBE, g)); c = d[0, 0, 0]; s = [d[1, 0, 0]-c, d[0, 1, 0]-c, d[0, 0, 1]-c]
    return tuple(Fr(d[v]-c-sum(a*b for a, b in zip(s, v))) for v in FREE)
def rank(rows):
    A = [list(map(Fr, r)) for r in rows]; rk = 0
    for c in range(len(A[0]) if A else 0):
        p = next((r for r in range(rk, len(A)) if A[r][c] != 0), None)
        if p is None: continue
        A[rk], A[p] = A[p], A[rk]
        for r in range(rk+1, len(A)):
            f = A[r][c]/A[rk][c]; A[r] = [x-f*y for x, y in zip(A[r], A[rk])]
        rk += 1
    return rk
TET = {}
for S in itertools.combinations(range(8), 4):
    M = [[1]+list(CUBE[i]) for i in S]
    if solve(M, [0]*4) is None: continue
    # rows of the 8 linear forms g(v) - f_S(g)(v) in the four free coordinates
    forms = [[Fr(0)]*4 for _ in range(8)]
    for j in range(4):
        g = full([int(j == t) for t in range(4)]); f = solve(M, [g[i] for i in S])
        for v in range(8): forms[v][j] = g[v]-f[0]-sum(a*b for a, b in zip(f[1:], CUBE[v]))
    TET[S] = forms
def tri(g4):          # simplices of the regular subdivision, None if g is not generic
    T = []
    for S, F in TET.items():
        val = [sum(a*b for a, b in zip(F[v], g4)) for v in range(8) if v not in S]
        if min(val) > 0: T.append(S)
        elif min(val) == 0: return None
    return tuple(T)
def cone(T):
    I = sorted({primitive(TET[S][v]) for S in T for v in range(8) if v not in S})
    rays = set()
    for tr in itertools.combinations(I, 3):
        a, b, c = tr         # generalised cross product in dimension 4
        n = []
        for k in range(4):
            i = [t for t in range(4) if t != k]
            d = (a[i[0]]*(b[i[1]]*c[i[2]]-b[i[2]]*c[i[1]])-a[i[1]]*(b[i[0]]*c[i[2]]-b[i[2]]*c[i[0]])
                 +a[i[2]]*(b[i[0]]*c[i[1]]-b[i[1]]*c[i[0]]))
            n.append((-1)**k*d)
        if not any(n): continue
        for s in (1, -1):
            r = [s*x for x in n]
            if all(sum(p*q for p, q in zip(h, r)) >= 0 for h in I): rays.add(primitive([Fr(x) for x in r]))
    fac = []
    for h in I:
        t = [r for r in rays if sum(p*q for p, q in zip(h, r)) == 0]
        if t and rank(t) == 3: fac.append((h, t))
    return rays, fac
def claim1():
    AFF = {}     # the 22 functions and their affine pieces (constant, coefficients)
    for i, j in ((0, 1), (0, 2), (1, 2)):
        e = lambda **k: None
        def aff(c, ci, cj, i=i, j=j): v = [0, 0, 0]; v[i], v[j] = ci, cj; return (c, *v)
        AFF['pair', i, j, 1, 1] = [aff(0, 0, 0), aff(-1, 1, 1)]
        AFF['pair', i, j, 1, 0] = [aff(0, 0, 0), aff(0, 1, -1)]
    for v in CUBE:
        lit = [((0,)+tuple(int(t == k) for t in range(3))) if v[k] else ((1,)+tuple(-int(t == k) for t in range(3))) for k in range(3)]
        AFF[('low',)+v] = [(0, 0, 0, 0), tuple(sum(l[t] for l in lit)-(2 if t == 0 else 0) for t in range(4))]
        AFF[('up',)+v] = [tuple(-x for x in l) for l in lit]
    at = lambda f, v: f[0]+sum(a*b for a, b in zip(f[1:], v))
    G = {k: [max(at(f, v) for f in P) for v in CUBE] for k, P in AFF.items()}
    ind = all(G[('low',)+v] == [int(u == v) for u in CUBE] and G[('up',)+v] == [-int(u == v) for u in CUBE] for v in CUBE)
    claim(1, ind and len(AFF) == 22, "22 functions: 6 pair products, 8 vertex indicators, 8 negated vertex indicators, each is the max of its pieces")
    ray = {primitive(reduce4(g)): k for k, g in G.items()}
    claim(1, len(ray) == 22, "they are 22 different rays modulo affine functions")
    start = (Fr(101, 37), Fr(-57, 41), Fr(29, 53), Fr(17, 97)); T0 = tri(start)
    todo = [T0]; seen = {T0}; used = set(); ok = True; cross = 0
    while todo:
        T = todo.pop(); rays, fac = cone(T)
        ok &= rank(list(rays)) == 4 and all(r in ray for r in rays); used |= rays
        for r in rays:       # on each simplex the interpolant of a ray is one of its pieces
            if r not in ray: continue
            k = ray[r]; g = G[k]
            for S in T:
                f = tuple(solve([[1]+list(CUBE[i]) for i in S], [g[i] for i in S])); ok &= f in [tuple(map(Fr, p)) for p in AFF[k]]
        inner = [sum(Fr(r[t]) for r in rays) for t in range(4)]
        for h, tight in fac:
            w = [Fr(1)+Fr(1, 7+3*i) for i in range(len(tight))]
            mid = [sum(c*r[t] for c, r in zip(w, tight)) for t in range(4)]; eps = Fr(1, 16); good = False
            for _ in range(60):
                T2 = tri([m-eps*x for m, x in zip(mid, inner)])
                if T2 is not None and all(sum(a*b for a, b in zip(TET[S][v], r)) >= 0 for S in T2 for v in range(8) for r in tight): good = True; break
                eps /= 2
            ok &= good and T2 != T; cross += 1
            if T2 not in seen: seen.add(T2); todo.append(T2)
    claim(1, ok, f"every cone of the secondary fan of the 3-cube is spanned by these rays ({len(seen)} cones, {cross} wall crossings, closed under crossing)")
    claim(1, len(seen) == 74 and used == set(ray), "74 cones (the known number of triangulations of the 3-cube), all 22 rays occur")
    done(1, "the 22 one-sided conditions suffice for a local model with a given q")

# ---------------------------------------------------------------- Claim 2: family 1
def claim2():
    b, e, y, x1, x2, a1, a2, aw = sp.symbols('b eta y x1 x2 a1 a2 aw', real=True)
    con = e**2+2*e+2*b**2-2                       # zero on the pair boundary
    z0 = lambda ex: sp.rem(sp.expand(ex), con, e) == 0
    # pair POVM: |n_i+n_j|=1, |n_i-n_j|=sqrt3, orthogonal
    claim(2, z0((2-e)**2-4*b**2-3*e**2), "pair POVM: (2-eta)^2 = 4b^2 + 3 eta^2 on the boundary, so all four elements have rank one")
    # tangent lemma, w = third axis, r=(x1,x2,y), a=(a1,a2,aw), C=c+aw
    c = sp.symbols('c', real=True); C = c+aw; E = a1**2+a2**2+aw**2-c**2; P = c+a1*x1+a2*x2+aw*y
    l = E*(1-y)/(2*C); lhs = l*(l+P)-E*(1-x1**2-x2**2-y**2)/4
    rhs = E/4*((x1+(1-y)*a1/C)**2+(x2+(1-y)*a2/C)**2)
    claim(2, sp.simplify(sp.together(lhs-rhs)) == 0, "tangent lemma: the difference is a sum of two squares (identity)")
    h = 2-e; e1 = e**2-((1-b)/2)**2; f1 = e**2-((1+b)/2)**2
    C1 = (1-b)/2+e*(3*e+2*b)/(4-2*e); C2 = (1+b)/2+e*(3*e-2*b)/(4-2*e)
    claim(2, z0(sp.cancel((C1-1)*2*h)-((5-3*b)*h-6+4*b-6*b**2)) and z0(sp.cancel((C2-1)*2*h)-((5+3*b)*h-6-4*b-6*b**2)), "C-1 and C'-1 reduce to linear expressions in eta")
    claim(2, sp.expand((9+5*b-6*b**2)**2-(3-2*b**2)*(5+3*b)**2-6*(1-b**2)*(1-9*b**2)) == 0, "C' >= 1 (and C >= 1 by b -> -b): 6(1-b^2)(1-9b^2) >= 0")
    claim(2, sp.expand(e1+f1-(2*e**2-(1+b**2)/2)) == 0 and (Q3(Fr(15, 2), Fr(-7, 2))-Fr(3, 2)).sign() < 0, "e+f <= (2-eta)/2 from 15/2 - 7 sqrt3/2 < 3/2")
    claim(2, sp.expand((9-2*b)**2-25*(3-2*b**2)-6*(3*b-1)**2) == 0, "5 eta/4 <= 1-|b|/2: 6(3|b|-1)^2 >= 0")
    claim(2, sp.expand(4*(3-2*b**2)-(3+b)**2-3*(1+b)*(1-3*b)) == 0 and sp.expand((2-b)**2-(3-2*b**2)-(1-b)*(1-3*b)) == 0, "eta >= (1+|b|)/2 and eta <= 1-|b|")
    # operator bounds behind the upper conditions, eigenvalues of (p + q n.sigma)/4 are (p +- q)/4
    ok = True
    for i in range(-333, 334):
        B = i/1000; H = math.sqrt(3-2*B*B)-1; ok &= H >= 2/3-1e-12 and H <= 1-abs(B)+1e-12 and .75*H-.5 <= (1-abs(B)-H)/2+1e-12
        ok &= 2-4*B-H >= abs(H-2*B)-1e-12 and 2+4*B-H >= abs(H+2*B)-1e-12
    claim(2, ok, "numerical test: the operator bounds K <= M used for the upper conditions, on a grid of b, tolerance 1e-12")
    # numerical tests
    rng = np.random.default_rng(5); X = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)]
    ds = lambda v: sum(t*s for t, s in zip(v, X)); I2 = np.eye(2)
    n = np.array([[math.cos(2*k*math.pi/3), 0, math.sin(2*k*math.pi/3)] for k in (1, 2, 3)]); L8 = list(itertools.product((1, -1), repeat=3))
    pos = lambda A: np.clip(np.linalg.eigvalsh(A), 0, None).sum()
    def root(A): w, V = np.linalg.eigh(A); return V@np.diag(np.sqrt(np.clip(w, 0, None)))@V.conj().T
    def proj(A): w, V = np.linalg.eigh(A); return V[:, w > 0]@V[:, w > 0].conj().T
    def model(bb, eta, r):
        x = n@r; T = .75*eta-.5; c, d = (1-bb)/2, (1+bb)/2; D = (1-r@r)
        L = [(-(c+eta*t)+math.sqrt(max(0, (c+eta*t)**2+D*(eta**2-c*c))))/2 for t in x]; M = [(-(d-eta*t)+math.sqrt(max(0, (d-eta*t)**2+D*(eta**2-d*d))))/2 for t in x]
        A = [(eta+2*bb)*(1-t)/4-u for t, u in zip(x, L)]; B = [(eta-2*bb)*(1+t)/4-u for t, u in zip(x, M)]
        t = max(0, T-min(B)); q = {}
        for l in L8:
            s = sum(l)
            q[l] = t if s == 3 else T-t if s == -3 else (eta+2*bb)*(1-x[l.index(-1)])/4-t if s == 1 else (eta-2*bb)*(1+x[l.index(1)])/4-(T-t)
        return q, min(A)-t, min(q.values())
    def response(q, MA, S, POV):     # can the distribution q be completed for this measurement of Bob
        m = len(POV); Ae = []; be = []
        for j, l in enumerate(L8): row = np.zeros(8*m); row[[j*m+o for o in range(m)]] = 1; Ae.append(row); be.append(q[l])
        for o in range(m):
            row = np.zeros(8*m); row[[j*m+o for j in range(8)]] = 1; Ae.append(row); be.append(np.trace(S@POV[o]@S).real)
            for k in range(3):
                row = np.zeros(8*m); row[[j*m+o for j, l in enumerate(L8) if l[k] == 1]] = 1; Ae.append(row); be.append(np.trace(S@MA[k]@S@POV[o]).real)
        return linprog(np.zeros(8*m), A_eq=np.array(Ae), b_eq=be, bounds=(0, None), method='highs').status == 0
    TOL = 1e-9; wq = wa = 1; feas = tot = 0
    for t in range(40000):
        bb = rng.uniform(-1/3, 1/3); eta = math.sqrt(3-2*bb*bb)-1; v = rng.normal(size=3); v[1] *= rng.integers(0, 2)
        r = v/np.linalg.norm(v)*rng.uniform(0, 1)**rng.choice([.05, .3, 1]); q, gap, mn = model(bb, eta, r); wa = min(wa, gap); wq = min(wq, mn)
    claim(2, min(wa, wq) > -TOL, f"numerical test: 40000 random (b, r), smallest min_k A_k - t {wa:.2e}, smallest weight q(a) {wq:.2e} (t = 0 is a common choice, so 0 is expected), tolerance {TOL:.0e}")
    wc = 1
    for t in range(4000):        # conditions (P) and (L) directly from eigenvalues, not from the formulas of the proof
        bb = rng.uniform(-1/3, 1/3); eta = math.sqrt(3-2*bb*bb)-1; v = rng.normal(size=3); v[1] *= rng.integers(0, 2)
        r = v/np.linalg.norm(v)*rng.uniform(0, 1)**rng.choice([.05, .3, 1]); q, _, _ = model(bb, eta, r); S = root((I2+ds(r))/2)
        MA = [((1+bb)*I2+eta*ds(u))/2 for u in n]; lit = lambda k, s: MA[k] if s > 0 else I2-MA[k]
        wc = min([wc]+[q[l]-pos(S@(sum(lit(k, l[k]) for k in range(3))-2*I2)@S) for l in L8]
                 +[sum(q[l] for l in L8 if l[i] == s and l[j] == u)-pos(S@(lit(i, s)+lit(j, u)-I2)@S) for i, j in ((0, 1), (0, 2), (1, 2)) for s in (1, -1) for u in (1, -1)])
    claim(2, wc > -TOL, f"numerical test: conditions (P) and (L) from eigenvalues at 4000 random (b, r), smallest margin {wc:.1e} (a value near -1e-16 is rounding), tolerance {TOL:.0e}")
    for t in range(150):
        bb = rng.uniform(-1/3, 1/3)*.999; eta = math.sqrt(3-2*bb*bb)-1; v = rng.normal(size=3); r = v/np.linalg.norm(v)*rng.uniform(0, .98); q, _, _ = model(bb, eta, r)
        S = root((I2+ds(r))/2); MA = [((1+bb)*I2+eta*ds(u))/2 for u in n]; PV = []
        for m in (2, 3, 4, 5):
            g = [root(np.eye(2)*0+(lambda z: z@z.conj().T)(rng.normal(size=(2, 1))+1j*rng.normal(size=(2, 1)))) for _ in range(m)]
            W = np.linalg.inv(root(sum(x@x.conj().T for x in g))); PV.append([W@x@x.conj().T@W for x in g])
        for i, j in ((0, 1), (0, 2), (1, 2)):
            for s in (1, -1): p = proj(S@(MA[i]-I2/2+s*(MA[j]-I2/2))@S); PV.append([p, I2-p])
        for l in L8: p = proj(S@(sum(MA[k] if l[k] > 0 else I2-MA[k] for k in range(3))-2*I2)@S); PV.append([p, I2-p])
        for pv in PV: tot += 1; feas += response({k: v for k, v in q.items()}, MA, S, pv)
    claim(2, feas == tot, f"numerical test: Bob's responses exist in {feas} of {tot} linear programs (random and optimal measurements), solver feasibility tolerance 1e-7 (HiGHS default)")
    bb, eta = 0., .9; r = np.zeros(3); S = root(I2/2); MA = [(I2+eta*ds(u))/2 for u in n]; p = proj(S@(MA[0]+MA[1]-I2)@S)
    q = {l: 1/8 for l in L8}
    claim(2, not response(q, MA, S, [p, I2-p]), "negative control: a product q at b = 0, eta = 0.9 is rejected by the same linear program")
    done(2, "family 1 is local on the whole pairwise compatible range")

# ---------------------------------------------------------------- family 2: common tools
# axes u1, u2, u3 at -60, 0, 60 degrees from e_z, n1 = u1, n2 = -u2, n3 = u3
UX = [Q3(0, Fr(-1, 2)), q3(0), Q3(0, Fr(1, 2))]; UZ = [q3(Fr(1, 2)), q3(1), q3(Fr(1, 2))]
ID = mat(1, 0, 0)
def effects(b, eta, flip=True):        # positive effects of family 2, from the definition b_k = (-1)^k b
    E = []
    for k in (1, 2, 3):
        s = 1 if k != 2 else -1; bk = (-1)**k*q3(b); nx, nz = s*UX[k-1], s*UZ[k-1]
        E.append(mat(Fr(1, 2)*(1+bk), Fr(1, 2)*q3(eta)*nx, Fr(1, 2)*q3(eta)*nz))
    return E
def bell(c, n1, n2, n3, p): return n1*(c[1]-c[0])+n2*(c[2]-c[0])+n3*(1-c[0]-c[1]-c[2])-p*c[1]-(1-p)*c[2]-1+c[0]
def local_max(bias=0): return max(bell(c, *d)+bias for c in itertools.product((0, 1), repeat=3) for d in itertools.product((0, 1), repeat=4))
def pairs_ok(b, eta):
    """explicit joint POVMs of the pairs, exact. Returns True when all elements are positive and marginals agree."""
    b, eta = q3(b), q3(eta); E = effects(b, eta); F = [E[0], sub(ID, E[1]), E[2]]; ok = True
    for i, j in ((0, 1), (1, 2), (0, 2)):
        zero = mat(0, 0, 0); cand = [zero]
        if (i, j) != (0, 2):        # G(click, click) = (sqrt3 eta - 2b)(1 + m.sigma)/4, m along u_i + u_j
            g = Fr(1, 4)*(R3*eta-2*b); th = Fr(1, 3)*R3; cand.append(mat(g, g*th*(UX[i]+UX[j]), g*th*(UZ[i]+UZ[j])))
        ok &= any(psd(G) and psd(sub(F[i], G)) and psd(sub(F[j], G)) and psd(add(ID, scal(-1, F[i]), scal(-1, F[j]), G)) for G in cand)
    return ok
def ratproj(M):      # rational projector close to the positive eigenprojector of a float matrix
    w, V = np.linalg.eigh(M); v = V[:, 1]
    if abs(v[0]) < 1e-9: return mat(Fr(1, 2), 0, Fr(-1, 2))
    t = Fr(float(v[1]/v[0])).limit_denominator(10**4); d = 1+t*t; return (q3(1/d), q3(t/d), q3(t*t/d))
def violation(b, eta, psi):
    E = effects(b, eta); F = [E[0], sub(ID, E[1]), E[2]]; p = np.diag([float(psi[0][0]), float(psi[1][1])])
    X = [sub(F[1], F[0]), sub(F[2], F[0]), sub(sub(sub(ID, F[0]), F[1]), F[2]), sub(F[2], F[1])]
    N = [ratproj(p@np.array([[float(x[0]), float(x[1])], [float(x[1]), float(x[2])]])@p) for x in X]
    assert all(psd(m) and psd(sub(ID, m)) for m in N)
    # Bell value from the joint probabilities p(click_k, outcome 1 | k, y)
    J = lambda k, y: ev(F[k], N[y], psi); m = lambda y: ev(ID, N[y], psi); a = lambda k: ev(F[k], ID, psi); nn = ev(ID, ID, psi)
    B = J(1, 0)-J(0, 0)+J(2, 1)-J(0, 1)+m(2)-J(0, 2)-J(1, 2)-J(2, 2)-J(1, 3)-a(2)+J(2, 3)-nn+a(0)
    return B, B*(1/nn.a), N

def claim3():
    b0, e0 = Q3(-3, 2), Q3(4, -2)
    # comparison with the published table of I^2_3422 (Collins and Gisin, quant-ph/0306129, Appendix A), local maximum 1
    al, tab = (0, 1, -1), ((-1, -1, 1, 1), (0, 0, -1, 1), (-1, 1, 0, 1), (1, -1, -1, 0))
    pub = lambda A, N: sum(x*y for x, y in zip(al, A))+sum(n*(t[0]+sum(x*y for x, y in zip(t[1:], A))) for n, t in zip(N, tab))-1
    A8 = list(itertools.product((0, 1), repeat=3)); N16 = list(itertools.product((0, 1), repeat=4)); hit = None
    mine = [bell(c, *d) for c in A8 for d in N16]
    for pa in itertools.permutations(range(3)):
        for fa in A8:
            for pb in itertools.permutations(range(4)):
                for fb in N16:
                    if hit is None and all(pub([c[i] ^ f for i, f in zip(pa, fa)], [d[i] ^ f for i, f in zip(pb, fb)]) == mine[16*x+y] for x, c in enumerate(A8) for y, d in enumerate(N16)): hit = (pa, fa, pb, fb)
    claim(3, hit is not None, f"the functional equals I^2_3422 - 1 after a relabelling: {hit}")
    claim(3, local_max() == 0, "the Bell functional has local maximum 0 (128 deterministic strategies)")
    claim(3, (b0+e0-1).sign() == 0, "b = 2 sqrt3 - 3 and eta = 4 - 2 sqrt3 satisfy b + eta = 1")
    claim(3, pairs_ok(b0, e0), "all three pairs have explicit joint POVMs (exact)")
    claim(3, not pairs_ok(b0-Fr(1, 100), e0+Fr(1, 100)), "negative control: the same joint POVMs fail at eta + 1/100")
    B, v, N = violation(b0, e0, [[Fr(72), Fr(0)], [Fr(0), Fr(161)]])
    claim(3, B.sign() > 0 and (v-Fr(178, 100000)).sign() > 0, f"state proportional to 72|00> + 161|11>, rational projectors, exact value > 0.00178 (about {float(v):.7f})")
    B2, v2, _ = violation(b0+Fr(1, 100), e0-Fr(1, 100), [[Fr(72), Fr(0)], [Fr(0), Fr(161)]])
    claim(3, B2.sign() < 0, "negative control: at eta - 1/100 on the edge the same recipe gives a negative value")
    # closed form
    s = lambda x: sp.sqrt(x); V = ((2-s(3))*(2*s(6)+s(15))+5*s(3)-11)/6; rho = sp.Rational(-2, 3); eta = 4-2*s(3); tau = (3*(2*s(3)-3)-1)/2
    claim(3, sp.simplify(sp.expand((tau-eta*rho)**2+(1-rho**2)*(eta**2-tau**2))-sp.Rational(4, 9)) == 0, "the square root in the closed form equals 2/3")
    W = eta*(s(4-3*rho**2)+s(3*(1-rho**2)))/4+((tau-eta*rho)+sp.Rational(2, 3))/2-1
    claim(3, sp.simplify(sp.expand(W-V)) == 0 and 1859**2 > 30*336**2, f"closed form [(2-sqrt3)(2 sqrt6+sqrt15)+5 sqrt3-11]/6 = {float(V):.7f} > 0, from 1859^2 > 30*336^2")
    done(3, "family 2 contains an exact violating member at b = 2 sqrt3 - 3, eta = 4 - 2 sqrt3")

def claim4():
    for b, eta, a, c in ((Fr(9, 20), Fr(1093, 2000), 72, 157), (Fr(23, 50), Fr(539, 1000), 72, 160), (Fr(58, 125), Fr(5359, 10000), 72, 160)):
        B, v, N = violation(b, eta, [[Fr(a), Fr(0)], [Fr(0), Fr(c)]])
        claim(4, b+eta < 1 and pairs_ok(b, eta), f"b = {b}, eta = {eta}: interior point, all pairs jointly measurable (exact)")
        claim(4, B.sign() > 0, f"b = {b}, eta = {eta}: exact Bell value positive (about {float(v):.6f})")
    claim(4, not pairs_ok(Fr(9, 20), Fr(547, 1000)), "negative control: the pair construction fails above the pair boundary")
    done(4, "rational violating members with |b| + eta < 1")

# ---------------------------------------------------------------- Claim 5: a whole curve, outward rounded intervals
SC = 10**24
class Iv:             # [lo, hi]/SC with integers
    def __init__(s, lo, hi): s.lo, s.hi = lo, hi
    @staticmethod
    def of(x, y=None): y = x if y is None else y; return Iv(math.floor(Fr(x)*SC), math.ceil(Fr(y)*SC))
    def __add__(s, o): o = iv(o); return Iv(s.lo+o.lo, s.hi+o.hi)
    __radd__ = __add__
    def __neg__(s): return Iv(-s.hi, -s.lo)
    def __sub__(s, o): return s+(-iv(o))
    def __rsub__(s, o): return iv(o)-s
    def __mul__(s, o):
        o = iv(o); p = [s.lo*o.lo, s.lo*o.hi, s.hi*o.lo, s.hi*o.hi]; return Iv(min(p)//SC, -((-max(p))//SC))
    __rmul__ = __mul__
    def sqrt(s):
        assert s.lo >= 0; r = math.isqrt(s.hi*SC); return Iv(math.isqrt(s.lo*SC), r+(r*r < s.hi*SC))
def iv(x): return x if isinstance(x, Iv) else Iv.of(x)
S3 = iv(3).sqrt(); HALF = Fr(1, 2)
def etaP(b): return S3-(1+2*b*b).sqrt()
def Vfun(b, eta, rho):
    tau = HALF*(3*b-1); T = tau-eta*rho; d = 1-rho*rho
    return Fr(1, 4)*eta*((4-3*rho*rho).sqrt()+S3*d.sqrt())+HALF*(T+(T*T+d*(eta*eta-tau*tau)).sqrt())-1
def claim5():
    import mpmath as mp
    mp.mp.dps = 50; random.seed(3); ok = True
    for _ in range(3000):
        b = Fr(random.randint(0, 10**6), 2*10**6); r = Fr(random.randint(-10**6, 10**6), 10**6); e = Fr(random.randint(0, 10**6), 10**6)
        m = lambda x: mp.mpf(x.numerator)/x.denominator
        B, R, E = m(b), m(r), m(e); tau = (3*B-1)/2; T = tau-E*R; rad = T*T+(1-R*R)*(E*E-tau*tau)
        p = etaP(iv(b)); ok &= p.lo <= (mp.sqrt(3)-mp.sqrt(1+2*B*B))*SC <= p.hi
        if rad > 1e-9:
            v = Vfun(iv(b), iv(e), iv(r)); w = E*(mp.sqrt(4-3*R*R)+mp.sqrt(3*(1-R*R)))/4+(T+mp.sqrt(rad))/2-1; ok &= v.lo <= w*SC <= v.hi
    for z in (Fr(0), Fr(1, 10**24), Fr(10**12)): u = iv(z).sqrt(); ok &= u.lo <= mp.sqrt(mp.mpf(z.numerator)/z.denominator)*SC <= u.hi
    claim(5, ok, "enclosures contain the 50 digit values at 3000 random points and at extreme arguments")
    lo, hi, n = Fr(43, 100), Fr(469, 1000), 12000; mn = None; good = True; pos = True
    for i in range(n):
        x, y = lo+(hi-lo)*i/n, lo+(hi-lo)*(i+1)/n; b = Iv.of(x, y); rho = Fr(-1, 100)*(21+97*b)
        # eta* = min(sqrt3 - sqrt(1+2b^2), 1-b), both branches where the cell meets the corner b0 = 2 sqrt3 - 3
        br = ([etaP(b)] if (Q3(-3, 2)-x).sign() >= 0 else [])+([1-b] if (Q3(-3, 2)-y).sign() <= 0 else [])
        for eta in br:
            v = Vfun(b, eta, rho); good &= v.lo > 0; mn = v.lo if mn is None else min(mn, v.lo)
            pos &= (eta-b).lo > 0 and (2*b-eta).lo > 0
    claim(5, good, f"V(b, eta*(b), -(21+97b)/100) > 0 on [0.43, 0.469], {n} cells, smallest lower bound {mn/SC:.2e}")
    claim(5, pos, "b < eta* < 2b on the interval (used for the pair 1, 3)")
    b, e = sp.symbols('b eta'); r3 = sp.sqrt(3)
    claim(5, sp.expand(((2-r3*e)**2-4*b**2-e**2)-2*((e-r3)**2-1-2*b**2)) == 0, "pair 1, 2: the POVM is tight exactly at eta = sqrt3 - sqrt(1+2b^2)")
    claim(5, Vfun(iv(Fr(42, 100)), etaP(iv(Fr(42, 100))), iv(Fr(-617, 1000))).hi < 0, "negative control: the value is negative at b = 0.42")
    # the closed form agrees with the operator expression (numerical test)
    rng = np.random.default_rng(1); err = 0
    for _ in range(300):
        bb, ee, rr = rng.uniform(.3, .5), rng.uniform(.5, .55), rng.uniform(-.95, .95)
        S = np.diag(np.sqrt([(1+rr)/2, (1-rr)/2])); f = lambda M: np.array([[float(M[0]), float(M[1])], [float(M[1]), float(M[2])]])
        E = effects(Fr(bb), Fr(ee)); F = [f(E[0]), np.eye(2)-f(E[1]), f(E[2])]; L = lambda M: np.clip(np.linalg.eigvalsh(S@M@S), 0, None).sum()
        w = L(F[1]-F[0])+L(F[2]-F[0])+L(np.eye(2)-sum(F))+L(F[2]-F[1])-np.trace(S@F[2]@S)-1+np.trace(S@F[0]@S)
        t = (3*bb-1)/2; T = t-ee*rr; V = ee*(math.sqrt(4-3*rr*rr)+math.sqrt(3-3*rr*rr))/4+(T+math.sqrt(T*T+(1-rr*rr)*(ee*ee-t*t)))/2-1; err = max(err, abs(w-V))
    claim(5, err < 1e-10, f"numerical test: closed form against eigenvalues, largest difference {err:.1e}, tolerance 1e-10")
    done(5, "for every b in [0.43, 0.469] family 2 has violating members in the regime")

if __name__ == '__main__':
    for f in (claim1, claim2, claim3, claim4, claim5): f()
    ok = all(RESULT.values()) and len(RESULT) == 5
    print('ALL CLAIMS PASS' if ok else 'SOME CLAIM FAILED'); sys.exit(0 if ok else 1)
