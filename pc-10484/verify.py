#!/usr/bin/env python3
"""Checks for the four-qutrit counterexample. Run: python3 -I verify.py (inside out/).
Exact parts use integers, fractions, a rank modulo a prime (a lower bound for the rational rank) and sympy.
Floating parts are independent cross-checks of statements that are proved in proof.md."""
import json, os, random, sys, time
from fractions import Fraction as F
from itertools import product
import numpy as np, sympy as sp
os.chdir(os.path.dirname(os.path.abspath(__file__)))
T0 = time.time(); ok_all = True
def claim(n, tests, text):
    global ok_all
    bad = [k for k, v in tests.items() if not v]; ok_all &= not bad
    print(f"CLAIM {n}: {'PASS' if not bad else 'FAIL'}  {text}" + (f"  failed: {bad}" if bad else ""), flush=True)
    for k in tests: print(f"    [{'ok' if tests[k] else 'NO'}] {k}", flush=True)

# ---------- exact Gaussian rationals as pairs ----------
def mul(x, y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def add(x, y): return (x[0]+y[0], x[1]+y[1])
def cj(x): return (x[0], -x[1])
def ab2(x): return x[0]*x[0]+x[1]*x[1]
def scal(k, v): return [mul(k, x) for x in v]
def vadd(u, v): return [add(x, y) for x, y in zip(u, v)]
def vcj(v): return [cj(x) for x in v]
def dot(u, v):                       # bilinear, no conjugation
    r = (F(0), F(0))
    for x, y in zip(u, v): r = add(r, mul(x, y))
    return r
def n2(v): return sum(ab2(x) for x in v)
def XY(a, b, c, d): return mul(dot(a, c), dot(b, d)), mul(dot(a, d), dot(b, c))
def outer4(*v):
    r = [(F(1), F(0))]
    for w in v: r = [mul(x, y) for x in r for y in w]
    return r
P = 2**31-1
def rank_mod(M):
    A = np.array([[int(F(x).numerator) % P * pow(int(F(x).denominator), -1, P) % P for x in r] for r in M], dtype=np.int64); rk = 0
    for c in range(A.shape[1]):
        nz = np.nonzero(A[rk:, c])[0]
        if len(nz) == 0: continue
        q = rk+nz[0]; A[[rk, q]] = A[[q, rk]]; A[rk] = A[rk]*pow(int(A[rk, c]), -1, P) % P
        for i in np.nonzero(A[rk+1:, c])[0]+rk+1: A[i] = (A[i]-A[i, c]*A[rk]) % P
        rk += 1
        if rk == len(A): break
    return rk

# ---------- floating-point largest squared overlap (alternating maximisation from many starts) ----------
def smax(T, rng, N=400, it=250):
    V = [rng.normal(size=(N, m))+1j*rng.normal(size=(N, m)) for m in T.shape]
    S = ['Nb,Nc,Nd,abcd->Na', 'Na,Nc,Nd,abcd->Nb', 'Na,Nb,Nd,abcd->Nc', 'Na,Nb,Nc,abcd->Nd']
    V = [v/np.linalg.norm(v, axis=1, keepdims=True) for v in V]
    for _ in range(it):
        for k in range(4):
            x = np.einsum(S[k], *[V[j] for j in range(4) if j != k], T, optimize=True).conj()
            r = np.linalg.norm(x, axis=1); V[k] = x/r[:, None]
    return float(r.max()**2/np.linalg.norm(T)**2)
def XYf(d): I = np.eye(d); return np.einsum('ac,bd->abcd', I, I), np.einsum('ad,bc->abcd', I, I)
rng = np.random.default_rng(20261225); rnd = random.Random(20261225)
def gi(k=4): return (F(rnd.randint(-k, k)), F(rnd.randint(-k, k)))

# ================= CLAIM 1 =================
R3 = range(3); dl = lambda i, j: int(i == j); eps = lambda i, j, k: (i-j)*(j-k)*(k-i)//2
ent = {tuple(map(int, k)): v for k, v in json.load(open('state.json'))['entries'].items()}
t = {}
t["state.json is d_ac d_bd - d_ad d_bc, 12 entries of size 1, squared norm 12"] = len(ent) == 12 and sum(v*v for v in ent.values()) == 12 and all(
    ent.get(q, 0) == dl(q[0], q[2])*dl(q[1], q[3])-dl(q[0], q[3])*dl(q[1], q[2]) for q in product(R3, repeat=4))
t["epsilon contraction: sum_k e_kab e_kcd equals the tensor (gives Binet-Cauchy and Lagrange)"] = all(
    sum(eps(k, a, b)*eps(k, c, d) for k in R3) == ent.get((a, b, c, d), 0) for a, b, c, d in product(R3, repeat=4))
def cross(u, v): return [add(mul(u[(i+1) % 3], v[(i+2) % 3]), scal((-1, 0), [mul(u[(i+2) % 3], v[(i+1) % 3])])[0]) for i in R3]
good = True
for _ in range(200):
    a, b, c, d = [[gi() for _ in R3] for _ in range(4)]; x, y = XY(a, b, c, d); val = add(x, (-y[0], -y[1]))
    good &= val == dot(cross(a, b), cross(c, d)) and n2(cross(a, b)) == n2(a)*n2(b)-ab2(dot(vcj(a), b)) and ab2(val) <= n2(a)*n2(b)*n2(c)*n2(d)
t["form = (a x b).(c x d), Lagrange identity and bound by the norms (200 exact random instances)"] = good
t["|0,1,0,1> attains 1/12, so G = 11/12 > 8/9"] = F(ent[(0, 1, 0, 1)]**2, 12) == F(1, 12) and 1-F(1, 12) > F(8, 9)
t["1/3 - 1/sqrt(12) > 0.044 (exact: (1/3 - 0.044)^2 > 1/12)"] = (F(1, 3)-F(44, 1000))**2 > F(1, 12)
ame = {(i, j, (i+j) % 3, (2*i+j) % 3): 1 for i in R3 for j in R3}
def flat_ok(E, cut):                  # E/3 has reduced state I/9 on the cut
    o = [k for k in range(4) if k not in cut]; g = {}
    for q, v in E.items(): g.setdefault(tuple(q[k] for k in o), []).append((tuple(q[k] for k in cut), v))
    rho = {}
    for L in g.values():
        for (u, x), (w, y) in product(L, L): rho[u, w] = rho.get((u, w), 0)+x*y
    return all(rho.get((u, w), 0) == dl(u, w) for u in product(R3, repeat=2) for w in product(R3, repeat=2))
t["reference state: all three two-party marginals are I/9, so each squared overlap is at most <ab|I/9|ab> = 1/9, and |0000> attains 1/9. So its G is 8/9"] = all(flat_ok(ame, c) for c in ((0, 1), (0, 2), (0, 3))) and ame[(0, 0, 0, 0)] == 1
t["negative control: the counterexample state itself is not absolutely maximally entangled"] = not flat_ok({k: v for k, v in ent.items()}, (0, 1))
Tf = np.zeros((3,)*4); [Tf.__setitem__(k, v) for k, v in ent.items()]
Af = np.zeros((3,)*4); [Af.__setitem__(k, v) for k, v in ame.items()]
s1, s2 = smax(Tf, rng, 2000, 200), smax(Af, rng, 2000, 200)
t[f"floating maximiser: state {s1:.9f} (1/12), reference {s2:.9f} (1/9)"] = abs(s1-1/12) < 1e-9 and abs(s2-1/9) < 1e-6
claim(1, t, "G(psi) = 11/12 > 8/9, and every unit state within Euclidean distance 0.044 of psi also has G > 8/9")

# ================= CLAIM 2 =================
t = {}; good = True
for _ in range(150):                  # W = x a b^T - y b a^T, exact invariants for arbitrary x, y (also used in claim 3)
    d = rnd.randint(2, 5); a, b = [[gi() for _ in range(d)] for _ in range(2)]; x, y = gi(), gi()
    W = [[add(mul(x, mul(a[i], b[j])), mul((-y[0], -y[1]), mul(b[i], a[j]))) for j in range(d)] for i in range(d)]
    N, pp = n2(a)*n2(b), ab2(dot(vcj(a), b)); fro = sum(ab2(e) for r in W for e in r)
    good &= fro == (ab2(x)+ab2(y))*N-2*mul(x, cj(y))[0]*pp
    minors = sum(ab2(add(mul(W[i][k], W[j][l]), scal((-1, 0), [mul(W[i][l], W[j][k])])[0])) for i in range(d) for j in range(i) for k in range(d) for l in range(k))
    good &= minors == ab2(x)*ab2(y)*(N-pp)**2     # sum of squared 2x2 minors = (s1 s2)^2
t["|W|^2 and (s1 s2)^2 formulas for W = x a b^T - y b a^T (150 exact instances, d = 2..5)"] = good
p, C, m = sp.symbols('p C m', real=True); m0 = 2/(1+C)
t["perfect square: m^2 - 2m(1-pC) + (1-p)^2 = (p-(m-1))^2 at m = 2/(1+C)"] = sp.simplify(m0**2-2*m0*(1-p*C)+(1-p)**2-(p-(m0-1))**2) == 0
M = 2*(1-C); g = sp.expand(M**2-2*M*(1-p*C)+(1-p)**2)
t["C < 0: at M = 2(1-C) the same quadratic factors as (1-p)(1-p-4C(1-C)) >= 0"] = sp.expand(g-(1-p)*(1-p-4*C*(1-C))) == 0
t["norms: |X|^2 = |Y|^2 = d^2 and <X,Y> = d for d = 2..7"] = all((A*A).sum() == d*d == (B*B).sum() and (A*B).sum() == d for d in range(2, 8) for A, B in [XYf(d)])
def lam(d, deg): th = np.radians(deg); return (1/np.cos(th)**2 if deg <= 45 else 4*np.sin(th)**2)/(2*d*d-2*d*np.cos(2*th))
worst = 0
for d in (2, 3, 4):
    A, B = XYf(d)
    for deg in (0, 7, 15, 30, 40, 52, 70, 90):
        th = np.radians(deg); worst = max(worst, abs(smax(np.exp(1j*th)*A-np.exp(-1j*th)*B, rng, 300, 200)-lam(d, deg)))
t[f"floating maximiser agrees with the formula, d = 2,3,4 and 8 angles (largest error {worst:.1e})"] = worst < 1e-6
c = sp.symbols('c', real=True)
t["d = 3: overlap is 1/(12c(2-c)), c = cos^2 t, equal to 1/9 exactly at c = 1/2"] = sp.simplify(1/c/(18-6*(2*c-1))-1/(12*c*(2-c))) == 0 and set(sp.solve(sp.Eq(12*c*(2-c), 9), c)) == {sp.Rational(1, 2), sp.Rational(3, 2)}
t["negative control: t = 50 degrees, d = 3 does not beat 1/9"] = lam(3, 50) > 1/9
w = np.exp(2j*np.pi/3); hs = np.zeros((2,)*4, complex)
for k, v in {'0011': 1, '1100': 1, '1010': w, '0101': w, '1001': w*w, '0110': w*w}.items(): hs[tuple(map(int, k))] = v
A, B = XYf(2); e = np.array([[0, 1], [-1, 0]]); Q = np.einsum('abcd,ce,df->abef', np.exp(1j*np.pi/6)*A-np.exp(-1j*np.pi/6)*B, e, e)
t["d = 2, t = 30 degrees is locally equivalent to the Higuchi-Sudbery state or its conjugate, overlap 2/9"] = max(abs(np.vdot(h, Q)) for h in (hs, hs.conj()))/np.linalg.norm(hs)/np.linalg.norm(Q) > 1-1e-12 and abs(lam(2, 30)-2/9) < 1e-12
claim(2, t, "exact G for e^{it} d_ac d_bd - e^{-it} d_ad d_bc, all d >= 2. For d = 3 it exceeds 8/9 exactly when |t| < 45 degrees")

# ================= CLAIM 3 =================
t = {}; d = sp.symbols('d', positive=True)
h = (1+C)*(d-C)
t["C >= 0: derivative of (1+C)(d-C) is d-1-2C (>= 0 on [0,1] for d >= 3), value 2(d-1) at C = 1"] = sp.expand(sp.diff(h, C)-(d-1-2*C)) == 0 and sp.expand(h.subs(C, 1)-2*(d-1)) == 0
t["d = 2: (1+C)(2-C) = 9/4 - (C-1/2)^2, so the least overlap is 1/(2*9/4) = 2/9"] = sp.expand(h.subs(d, 2)-sp.Rational(9, 4)+(C-sp.Rational(1, 2))**2) == 0
t["C < 0: (1-C)/(d(d-C)) - 1/d^2 = -C(d-1)/(d^2(d-C)) >= 0"] = sp.simplify((1-C)/(d*(d-C))-1/d**2+C*(d-1)/(d**2*(d-C))) == 0
A2, B2 = XYf(2); A3, B3 = XYf(3); lo2 = lo3 = 9
for _ in range(60):
    x, y = rng.normal(size=2)@[1, 1j], rng.normal(size=2)@[1, 1j]
    lo2 = min(lo2, smax(x*A2-y*B2, rng, 60, 150)); lo3 = min(lo3, smax(x*A3-y*B3, rng, 60, 150))
t[f"60 random invariant states: least overlap d=2 {lo2:.5f} (>= 2/9), d=3 {lo3:.5f} (>= 1/12)"] = lo2 > 2/9-1e-6 and lo3 > 1/12-1e-6
t["negative control: for d = 2 the t = 0 state is not optimal (1/4 > 2/9)"] = lam(2, 0) > 2/9+1e-3
claim(3, t, "among all states x d_ac d_bd - y d_ad d_bc the largest G is 1-1/(2d(d-1)) for d >= 3 and 7/9 for d = 2")

# ================= CLAIM 4 =================
t = {}; E = np.array([[[eps(k, a, b) for b in R3] for a in R3] for k in R3])
t["epsilon_k have squared norm 2 and are orthogonal (exact integers)"] = (np.einsum('kab,lab->kl', E, E) == 2*np.eye(3, dtype=int)).all()
worst = 0; low = 9
for _ in range(12):
    M_ = rng.normal(size=(3, 3))+1j*rng.normal(size=(3, 3)); M_ /= np.linalg.norm(M_); val = np.linalg.svd(M_, compute_uv=0)[0]**2/4
    worst = max(worst, abs(smax(np.einsum('kl,kab,lcd->abcd', M_, E, E)/2, rng, 300, 150)-val)); low = min(low, val)
t[f"overlap = s_max(M)^2/4 for 12 random M (error {worst:.1e}), least {low:.5f} >= 1/12"] = worst < 1e-6 and low >= 1/12
claim(4, t, "psi has the largest G among states antisymmetric in parties (1,2) and in (3,4), unique up to local unitaries")

# ================= CLAIM 5 =================
t = {}
def refl():                            # rational unitary 1 - 2 w w^*/|w|^2
    w = [gi(3) for _ in R3]
    while n2(w) == 0: w = [gi(3) for _ in R3]
    k = F(2)/n2(w); return [[add((F(dl(i, j)), F(0)), mul((-k, F(0)), mul(w[i], cj(w[j])))) for j in R3] for i in R3]
def pair():
    U, V = refl(), refl(); cols = [[dot(U[i], [V[k][j] for k in R3]) for i in R3] for j in (0, 1)]; return cols
UN = [(F(3, 5), F(4, 5)), (F(0), F(1)), (F(1), F(0)), (F(-4, 5), F(3, 5)), (F(5, 13), F(12, 13)), (F(-8, 17), F(-15, 17))]
CS = [(F(3, 5), F(4, 5)), (F(5, 13), F(12, 13)), (F(1), F(0)), (F(15, 17), F(-8, 17)), (F(0), F(1))]
def cd(a, b, z, co, si): return vadd(scal((co, F(0)), vcj(a)), scal(mul((si, F(0)), z), vcj(b))), vadd(scal((co, F(0)), vcj(b)), scal(mul((-si, F(0)), cj(z)), vcj(a)))
row = lambda v: [x[0] for x in v]+[-x[1] for x in v]      # real functional zeta -> Re zeta(a,b,c,d)
rows0, rows1, good, gexp = [], [], True, True
for n in range(200):
    a, b = pair(); z = UN[n % 6]
    if n < 90 or True:
        c1, d1 = cd(a, b, z, F(1), F(1)); c2, d2 = cd(a, b, z, F(-1), F(1))        # sqrt2 times (c,d) and its beta-derivative at 45 degrees
        rows0.append(row(outer4(a, b, c1, d1))); rows1.append(row(vadd(outer4(a, b, c2, d1), outer4(a, b, c1, d2))))
    co, si = CS[n % 5]; c_, d_ = cd(a, b, z, co, si); x, y = XY(a, b, c_, d_); tt = 2*co*si; xx = co*co-si*si
    good &= n2(a) == n2(b) == n2(c_) == n2(d_) == 1 and add(x, (-y[0], -y[1])) == (1, 0) and add(x, y) == (xx, 0)
    tau = F(rnd.randint(-9, 9), 10); mu = mul((F(0), tt), z); de = mul((F(0), -tt), cj(z)); T_ = (tau, F(0))
    b_, dd = vadd(b, scal(mul(T_, mu), a)), vadd(d_, scal(mul(T_, de), c_)); x, y = XY(a, b_, c_, dd); S0 = add(x, y)
    r2 = mul(mu, de); s2 = mul(dot(a, c_), dot(a, c_))        # tau^2 term of S: 2 mu delta (a.c)^2
    want = add((xx, F(0)), add((F(0), -2*tau*tt*tt), scal((2*tau*tau, F(0)), [mul(r2, s2)])[0]))
    gexp &= add(x, (-y[0], -y[1])) == (1, 0) and S0 == want and n2(b_) == n2(dd) == 1+tau*tau*tt*tt
t["maximiser family: unit vectors, T = 1, S = cos 2B (200 exact instances)"] = good
t["sheared test vectors: T = 1, S = x - 2i tau t^2 + 2 tau^2 mu delta (a.c)^2, squared norms 1+tau^2 t^2 (200 exact instances)"] = gexp
r0, r1 = rank_mod(rows0), rank_mod(rows0+rows1)
t[f"rank of maximisers at B = 45 degrees with their B-derivatives is at least 136 (found {r1})"] = r1 == 136
t[f"negative control: without the derivatives the rank is only {r0}"] = r0 < 136
A, B = [q.astype(int) for q in XYf(3)]; Ti, S = A-B, A+B; tang = []; H0 = []
ri = lambda R, I: list(map(int, R.ravel()))+list(map(int, I.ravel()))
for k in range(4):
    for i, j in product(R3, R3):
        for kind in (0, 1):
            Hr = np.zeros((3, 3), int); Hi = np.zeros((3, 3), int)
            if kind == 0: Hr[i, j] = Hr[j, i] = 1
            elif i < j: Hi[i, j] = 1; Hi[j, i] = -1
            else: continue
            ap = lambda H: np.moveaxis(np.tensordot(H, Ti, axes=(1, k)), 0, k)
            tang.append(ri(-ap(Hi), ap(Hr)))             # i H_k T
iS = ri(0*S, S); r_t, r_ts = rank_mod(tang), rank_mod(tang+[iS])
t[f"local-unitary tangent space has rank {r_t} (25), with iS {r_ts} (26 = 162 - 136)"] = (r_t, r_ts) == (25, 26)
t["iS is orthogonal to the tangent space (exact integers)"] = all(sum(x*y for x, y in zip(v, iS)) == 0 for v in tang)
t["tangent space and iS vanish on the maximisers (exact, 40 instances)"] = all(sum(x*y for x, y in zip(v, r)) == 0 for v in tang+[iS] for r in rows0[:20]+rows1[:20])
t["|S|^2 = 24, <T,S> = 0"] = (S*S).sum() == 24 and (Ti*S).sum() == 0
low = 9
for k in range(60):
    e_ = rng.normal(size=(3,)*4)+1j*rng.normal(size=(3,)*4); r = 10**rng.uniform(-2.5, -.7)
    if k % 2: th = r; Z = np.exp(1j*th)*XYf(3)[0]-np.exp(-1j*th)*XYf(3)[1]; Z = Z+e_/np.linalg.norm(e_)*th**2
    else: Z = Tf/12**.5+r*e_/np.linalg.norm(e_)
    low = min(low, smax(Z, rng, 150, 120)-1/12)
t[f"60 random nearby states, half of them along the flat direction: overlap - 1/12 >= {low:.2e} > 0"] = low > 0
claim(5, t, "psi is a strict local maximum of G modulo local unitaries (uses exact computer ranks, no radius is computed)")
print(f"time {time.time()-T0:.0f} s"); print("ALL CLAIMS PASS" if ok_all else "SOME CLAIM FAILED"); sys.exit(0 if ok_all else 1)
