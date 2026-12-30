#!/usr/bin/env python3
"""Checker for 'critical couplings of a gyroscopic chain'. Run: python3 -I verify.py  (inside out/).
Exact arithmetic: Fraction, integers, and outward rounded fixed-point intervals. mpmath only proposes the
preconditioner Y (which needs no trust) and evaluates cosines in interval mode. sympy counts real roots exactly in claim 2,
where a second exact proof without sympy (own rational functions, Bernstein coefficients) is run as well. Tested with
Python 3.12.9, mpmath 1.4.1, sympy 1.14.0."""
import json, sys, os, itertools, random
from fractions import Fraction as Fr
from math import comb
import mpmath as mp
from sympy import QQ, Poly, symbols, cyclotomic_poly
from sympy.polys.fields import field

HERE = os.path.dirname(os.path.abspath(__file__))
results = {}

def claim(k, ok, text):
    results[k] = bool(ok)
    print('CLAIM %d: %s  %s' % (k, 'PASS' if ok else 'FAIL', text), flush=True)

# ---------- exact chain algebra ----------
def chain(a, u, one=Fr(1)):
    """ascending coefficients of p_len(a)"""
    if len(a) == 0: return [one]
    p0 = [one]; p1 = [a[0], one]
    for j in range(1, len(a)):
        r = [0*one]*(j+2)
        for k, x in enumerate(p1): r[k+1] = r[k+1] + x; r[k] = r[k] + a[j]*x
        for k, x in enumerate(p0): r[k+1] = r[k+1] - u[j-1]*x
        p0, p1 = p1, r
    return p1

def mul(p, q):
    r = [0*p[0]]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q): r[i+j] = r[i+j] + x*y
    return r

def target(n): return [comb(n, k)*(-1)**(n-k) for k in range(n+1)]

def jac_cols(a, u, one=Fr(1)):
    """columns dp_n/du_i = -t p_{i-1} r_{i+2}; entry k is the coefficient of t^k, k=1..n-1"""
    n = len(a)
    return [[-x for x in mul(chain(a[:i], u[:max(i-1, 0)], one), chain(a[i+2:], u[i+2:], one))] for i in range(n-1)]

def det(M):
    M = [r[:] for r in M]; d = Fr(1); N = len(M)
    for i in range(N):
        p = next((r for r in range(i, N) if M[r][i] != 0), None)
        if p is None: return Fr(0)
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
        d *= M[i][i]
        for r in range(i+1, N):
            f = M[r][i]/M[i][i]
            if f: M[r] = [x-f*y for x, y in zip(M[r], M[i])]
    return d

def detDF(a, u):
    c = jac_cols(a, u); N = len(c)
    return det([[c[i][k] for i in range(N)] for k in range(N)])

def descent_set(a):
    """S from the even prefix products, None if the order is not admissible"""
    P = Fr(1); S = []
    for j, x in enumerate(a, 1):
        P *= x
        if j % 2 == 0 and j < len(a):
            if P == 1: return None
            if P > 1: S.append(j//2)
    return S if P == 1 else None

def A(m, S):
    return sum(1 for s in itertools.permutations(range(m)) if [i+1 for i in range(m-1) if s[i] > s[i+1]] == S)

# ---------- outward rounded fixed point intervals ----------
SC = 10**420
class I:
    __slots__ = ('l', 'h')
    def __init__(s, l, h): s.l = l; s.h = h
    @staticmethod
    def fr(x):
        x = Fr(x); return I(x.numerator*SC//x.denominator, -((-x.numerator*SC)//x.denominator))
    def __add__(s, o): return I(s.l+o.l, s.h+o.h)
    def __sub__(s, o): return I(s.l-o.h, s.h-o.l)
    def __neg__(s): return I(-s.h, -s.l)
    def __mul__(s, o):
        if isinstance(o, int): return I(min(s.l*o, s.h*o), max(s.l*o, s.h*o))
        v = (s.l*o.l, s.l*o.h, s.h*o.l, s.h*o.h); return I(min(v)//SC, -((-max(v))//SC))
    __rmul__ = __mul__
    def mag(s): return max(abs(s.l), abs(s.h))

def certify(a, c, R=Fr(1, 10**60)):
    """Unique zero of F_a - y* in the box u_j = c_j(1+x_j), |x_j|<=R, with nonsingular DF_a on the whole box.
    T(x) = x - Y (F_a(u(x)) - y*). Checks q = sup||I - Y DF diag(c)|| < 1 and |Y(F(c)-y*)| + q R < R (sup norm)."""
    n = len(a); N = n-1; one = I.fr(1)
    if min(c) <= 0: return False, None
    cols = jac_cols(a, c)
    mp.mp.dps = 320
    Jm = mp.matrix(N, N)
    for i in range(N):
        for k in range(N): v = cols[i][k]*c[i]; Jm[k, i] = mp.mpf(v.numerator)/v.denominator
    try: Ym = mp.inverse(Jm)
    except ZeroDivisionError: return False, None
    Y = [[I.fr(Fr(int(mp.nint(Ym[i, k]*mp.mpf(10)**200)), 10**200)) for k in range(N)] for i in range(N)]
    ai = [I.fr(x) for x in a]; ci = [I.fr(x) for x in c]
    box = [I.fr(x)*I(I.fr(1-R).l, I.fr(1+R).h) for x in c]
    F0 = chain(ai, ci, one); t = target(n)
    F0 = [F0[k] - one*t[k] for k in range(1, n)]
    Jb = jac_cols(ai, box, one); zero = I(0, 0)
    q = 0; b = 0
    for i in range(N):
        s = zero
        for k in range(N): s = s + Y[i][k]*F0[k]
        b = max(b, s.mag()); row = 0
        for j in range(N):
            s = one if i == j else zero
            for k in range(N): s = s - Y[i][k]*(Jb[j][k]*ci[j])
            row += s.mag()
        q = max(q, row)
    q = Fr(q, SC); b = Fr(b, SC)
    return (q < 1 and b + q*R < R), (q, b)

def disjoint(c, d, R=Fr(1, 10**60)):
    return any(abs(x-y) > 2*R*(x+y) for x, y in zip(c, d))

cert = json.load(open(os.path.join(HERE, 'certificate.json')))
data = {}
for e in cert: data[e['name']] = ([Fr(x) for x in e['a']], [[Fr(x) for x in p] for p in e['u']])

print('--- self tests')
rng = random.Random(5); ok = True
rf = lambda: Fr(rng.randint(1, 30), rng.randint(1, 12))
for n in (2, 4, 6, 8):
    for _ in range(3):
        a = [rf() for _ in range(n)]; u = [rf() for _ in range(n-1)]; p = chain(a, u)
        for lam in (Fr(1, 2), Fr(-3), Fr(7, 5)):   # p_n(t) = det(lambda^2 + lambda G - A) at t=-lambda^2 (G scaled by a diagonal similarity)
            M = [[Fr(0)]*n for _ in range(n)]
            for i in range(n): M[i][i] = lam**2 - a[i]
            for i in range(n-1): M[i][i+1] = lam; M[i+1][i] = -lam*u[i]
            ok &= det(M) == sum(x*(-lam**2)**k for k, x in enumerate(p))
        cols = jac_cols(a, u)
        for i in range(n-1):   # p_n is affine in each u_i
            v = u[:]; v[i] += 1; w = chain(a, v); ok &= [w[k]-p[k] for k in range(1, n)] == cols[i]
        for k in range(1, n):  # splitting identity p_n = p_L p_R - t u_k L' R'
            x = mul(chain(a[:k], u[:k-1]), chain(a[k:], u[k:])); y = mul(chain(a[:k-1], u[:max(k-2, 0)]), chain(a[k+1:], u[k+1:]))
            ok &= p == [x[j] - (u[k-1]*y[j-1] if 1 <= j <= n-1 else 0) for j in range(n+1)]
for _ in range(400):           # interval operations against exact rationals
    x, y = Fr(rng.randint(-10**9, 10**9), rng.randint(1, 10**9)), Fr(rng.randint(-10**9, 10**9), 10**rng.randint(0, 40))
    for z, e in ((I.fr(x)*I.fr(y), x*y), (I.fr(x)-I.fr(y), x-y), (I.fr(x)+I.fr(y), x+y), (-I.fr(x), -x)):
        ok &= Fr(z.l, SC) <= e <= Fr(z.h, SC)
selftest = ok
print('pencil determinant, Jacobian columns, splitting identity, interval operations:', 'ok' if ok else 'BROKEN')

print('--- claim 1: counterexample with n=8')
a, prof = data['main n=8']; S = descent_set(a); am = A(4, S)
print('a =', ', '.join(map(str, a)), ' S =', S, ' A_4(S) =', am)
ok1 = selftest and a == [Fr(x) for x in '2 4 1/4 1 2 2 1/4 1/2'.split()] and S == [1, 2, 3] and am == 1; sg = []
for c in prof:
    good, qb = certify(a, c); d = detDF(a, c); sg.append(1 if d > 0 else -1); ok1 &= good
    print('  certified' if good else '  NOT certified', 'det sign %+d' % sg[-1], 'det ~ %.6g' % float(d), 'u ~', ' '.join('%.7g' % float(x) for x in c))
ok1 &= len(prof) == 3 and sg == [1, 1, -1] and all(disjoint(p, q) for p, q in itertools.combinations(prof, 2))
claim(1, ok1, 'a=(2,4,1/4,1,2,2,1/4,1/2) has at least 3 critical profiles u>0 (Jacobian signs +,+,-), but A_4({1,2,3})=1')

print('--- claim 2: an admissible order with n=8 and a singular critical profile')
y = symbols('y'); K, yy = field('y', QQ)
Q0 = '2 -81/100 -6581/500 17553/500 -38999/1000 2878/125 -7301/1000'.split()
Q1 = '2 -147/1000 -316/25 273/8 -4768/125 4537/200 -7259/1000'.split()
def peel(q, n, one):
    """from p_{n-1} (ascending, monic) and p_n=(t-1)^n recover a and u"""
    P = [one*x for x in target(n)]; a = []; u = []
    while len(P) > 1:
        if len(q) == 1: a.append(P[0]); break
        an = P[0]/q[0]; j = len(P)-1
        r = [P[k] - (q[k-1] if k > 0 else 0*one) - (an*q[k] if k < len(q) else 0*one) for k in range(j+1)]
        un = -r[j-1]; a.append(an); u.append(un); P, q = q, [-x/un for x in r[1:j]]
    return a[::-1], u[::-1]
def segment(Q0, Q1, n=8):
    """exact check that the segment stays among positive critical chains with constant S. returns (ok, S, det signs at the ends)"""
    q = [K(QQ(Fr(x).numerator, Fr(x).denominator)) + K(QQ((Fr(z)-Fr(x)).numerator, (Fr(z)-Fr(x)).denominator))*yy for x, z in zip(Q0, Q1)] + [K(1)]
    a, u = peel(q, n, K(1))
    if chain(a, u, K(1)) != [K(x) for x in target(n)]: return False, None, None
    def noroot(f):
        for g in (f.numer, f.denom):
            g = Poly(g.as_expr(), y, domain=QQ)
            if g.is_zero or (g.degree() > 0 and g.count_roots(0, 1) != 0): return False
        return True
    ok = all(noroot(f) for f in a+u); P = K(1)
    for j, x in enumerate(a[:-1], 1):
        P = P*x
        if j % 2 == 0: ok = ok and P != K(1) and noroot(P-K(1))
    if not ok: return False, None, None
    ends = []
    for Q in (Q0, Q1):
        aa, uu = peel([Fr(x) for x in Q]+[Fr(1)], n, Fr(1)); ends.append((aa, uu))
        if min(aa) <= 0 or min(uu) <= 0: return False, None, None
    S = [descent_set(e[0]) for e in ends]
    return S[0] is not None and S[0] == S[1], S[0], [1 if detDF(*e) > 0 else -1 for e in ends]
# second exact proof of the same statement, without sympy: own rational functions in y and Bernstein sign certificates
def ptrim(p):
    while p and p[-1] == 0: p.pop()
    return p
def padd(p, q, s=1): return ptrim([(p[i] if i < len(p) else 0)+s*(q[i] if i < len(q) else 0) for i in range(max(len(p), len(q)))])
def pmul(p, q): return ptrim(mul(p, q)) if p and q else []
def pdivmod(p, q):
    p = p[:]; o = [Fr(0)]*max(len(p)-len(q)+1, 0)
    for i in range(len(o)-1, -1, -1):
        c = p[i+len(q)-1]/q[-1]; o[i] = c
        for j, x in enumerate(q): p[i+j] -= c*x
    return ptrim(o), ptrim(p)
class RF:
    """reduced quotient of two polynomials in y with Fraction coefficients (ascending)"""
    def __init__(s, n, d=None):
        n = ptrim([Fr(x) for x in n]); d = [Fr(x) for x in d] if d else [Fr(1)]; g, h = d, n
        while h: g, h = h, pdivmod(g, h)[1]
        s.n = pdivmod(n, g)[0]; s.d = pdivmod(d, g)[0]; c = s.d[-1]; s.n = [x/c for x in s.n]; s.d = [x/c for x in s.d]
    @staticmethod
    def of(x): return x if isinstance(x, RF) else RF([x])
    def __add__(s, o): o = RF.of(o); return RF(padd(pmul(s.n, o.d), pmul(o.n, s.d)), pmul(s.d, o.d))
    __radd__ = __add__
    def __neg__(s): return RF([-x for x in s.n], s.d)
    def __sub__(s, o): return s + (-RF.of(o))
    def __mul__(s, o): o = RF.of(o); return RF(pmul(s.n, o.n), pmul(s.d, o.d))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = RF.of(o)
        if not o.n: raise ZeroDivisionError
        return RF(pmul(s.n, o.d), pmul(s.d, o.n))
    def __eq__(s, o): o = RF.of(o); return s.n == o.n and s.d == o.d
def bernstein_sign(p, depth=30):
    """+1 or -1 if p has this strict sign on all of [0,1], proved by Bernstein coefficients of one sign on each piece. 0 if not proved"""
    d = len(p)-1
    if d < 0: return 0
    b = [sum(p[j]*Fr(comb(i, j), comb(d, j)) for j in range(i+1)) for i in range(d+1)]
    def go(b, dep):
        if all(x > 0 for x in b): return 1
        if all(x < 0 for x in b): return -1
        if dep == 0 or b[0]*b[-1] <= 0: return 0
        L = [b[0]]; R = [b[-1]]; c = b
        while len(c) > 1: c = [(x+z)/2 for x, z in zip(c, c[1:])]; L.append(c[0]); R.append(c[-1])
        x = go(L, dep-1); return x if x and x == go(R[::-1], dep-1) else 0
    return go(b, depth)
def segment2(Q0, Q1, n=8):
    """all a_j, u_j > 0 and constant S on the whole segment. returns (ok, S)"""
    q = [RF([Fr(x), Fr(z)-Fr(x)]) for x, z in zip(Q0, Q1)]+[RF([1])]
    a, u = peel(q, n, RF([1]))
    if not all(x == z for x, z in zip(chain(a, u, RF([1])), target(n))): return False, None
    sign = lambda f: bernstein_sign(f.n)*bernstein_sign(f.d)
    if any(sign(f) != 1 for f in a+u): return False, None
    P = RF([1]); S = []
    for j, x in enumerate(a[:-1], 1):
        P = P*x
        if j % 2 == 0:
            s = sign(P-1)
            if s == 0: return False, None
            if s > 0: S.append(j//2)
    return True, S
okS, S2, sg2 = segment(Q0, Q1); okB, SB = segment2(Q0, Q1); ok2 = selftest and okS and okB and S2 == SB and sg2 == [1, -1]
print('second exact proof without sympy (Bernstein coefficients):', okB, ' S =', SB)
print('segment stays positive and admissible:', okS, ' S =', S2, ' det signs at the ends:', sg2)
if ok2:
    f = lambda s: peel([(1-s)*Fr(x)+s*Fr(z) for x, z in zip(Q0, Q1)]+[Fr(1)], 8, Fr(1)); lo, hi = Fr(0), Fr(1)
    for _ in range(40):
        md = (lo+hi)/2
        if detDF(*f(md)) > 0: lo = md
        else: hi = md
    aa, uu = f(lo); print('  sign change between y=%.10f and that value plus 2^-40' % float(lo)); print('  near it a ~', ' '.join('%.6g' % float(x) for x in aa), '| u ~', ' '.join('%.6g' % float(x) for x in uu))
claim(2, ok2, 'some admissible order with n=8 and S={1,2,3} has a critical profile u>0 with det DF=0 (sign change on an exact rational segment)')

print('--- claim 3: blocks and splitting (theorem proved in proof.md, ingredients tested here)')
def block(k, b):
    """the critical profile of (b,...,b,b^(1-k)) from the closed formulas, exact"""
    rho = 1/Fr(b); de = 1-rho**k
    # polynomials in x from sin(j th)/sin(th) = U_{j-1}: U_0=1, U_1=x, U_{j}=xU_{j-1}-U_{j-2}
    U = [[Fr(1)], [Fr(0), Fr(1)]]
    while len(U) < k+2: p = [Fr(0)]+U[-1]; q = U[-2]; U.append([p[i]-(q[i] if i < len(q) else 0) for i in range(len(p))])
    def comb_sin(freqs):
        r = [Fr(0)]*(k+1)
        for j, c in freqs:
            if j:
                for i, x in enumerate(U[abs(j)-1]): r[i] += (c if j > 0 else -c)*x
        while r[-1] == 0: r.pop()
        return r
    R = [x/de for x in comb_sin([(k-2*r, comb(k, r)*(-rho)**r) for r in range(k+1)])]
    P = comb_sin([(k-2*r+1, comb(k, r)*(-rho)**r) for r in range(k+1)])
    v = []
    while len(P) > 2:
        T = [Fr(0)]+R; T = [T[i]-P[i] for i in range(len(P))]; w = T[len(P)-3]; v.append(w); P, R = R, [x/w for x in T[:len(P)-2]]
    return [Fr(b)]*(k-1)+[Fr(b)**(1-k)], [x*b for x in v[::-1]]
ok3 = selftest
for k in (2, 4, 6, 8, 10):
    for b in (Fr(2), Fr(3, 2), Fr(5)):
        a, u = block(k, b); ok3 &= chain(a, u) == target(k) and len(u) == k-1 and min(u) > 0 and detDF(a, u) != 0 and sum(chain(a[:-1], u[:-1])) > 0
        ai = [1/x for x in a]; ui = [u[j]/(a[j]*a[j+1]) for j in range(k-1)]; ok3 &= chain(ai, ui) == target(k) and chain(a[::-1], u[::-1]) == target(k)
print('closed-form blocks k=2..10, b=2, 3/2, 5: critical, positive, regular, p_{k-1}(1)>0, inversion and reversal:', ok3)

def cyc_reduce(m):
    """integer vectors of zeta^(2j-1)+zeta^-(2j-1) modulo the cyclotomic polynomial of order 4m"""
    N = 4*m; phi = [int(c) for c in Poly(cyclotomic_poly(N, y), y).all_coeffs()[::-1]]; dg = len(phi)-1
    pw = []; v = [1]+[0]*(dg-1)
    for _ in range(N):
        pw.append(v); w = [0]+v; c = w.pop(); v = [w[i]-c*phi[i] for i in range(dg)]
    return [[x+z for x, z in zip(pw[2*j-1], pw[N-2*j+1])] for j in range(1, m+1)]
def negative_subsets(m, i):
    """i-subsets B of {1..m} with sum of cos((2j-1)pi/(2m)) < 0. zero sums are detected exactly, other signs by intervals"""
    red = cyc_reduce(m); mp.iv.dps = 50; cs = [mp.iv.cos((2*j-1)*mp.iv.pi/(2*m)) for j in range(1, m+1)]; neg = []; pos = zero = 0
    for B in itertools.combinations(range(m), i):
        if all(sum(red[j][r] for j in B) == 0 for r in range(len(red[0]))): zero += 1; continue
        s = sum((cs[j] for j in B), mp.iv.mpf(0))
        if s.b < 0: neg.append(B)
        elif s.a > 0: pos += 1
        else: raise SystemExit('undecided sign')
    return neg, pos, zero

def match(a, us, i):
    """scaled left factor p_L(1+delta w)/delta^k against the limit factor of its subset B. returns list of subsets, or None"""
    n = len(a); m = n//2; k = 2*i; mp.mp.dps = 120; mf = lambda x: mp.mpf(x.numerator)/x.denominator
    neg = negative_subsets(m, i)[0]; P = Fr(1); out = []
    for x in a[:k]: P *= x
    aL = a[:k-1]+[a[k-1]/P]; aR = [a[k]*P]+a[k+1:]
    # kappa from the exact blocks at P=1
    bl, ul = block(k, 1/a[0]); ul = [ul[j]/(bl[j]*bl[j+1]) for j in range(k-1)]; bl = [1/x for x in bl]
    br, ur = block(n-k, a[-1]); br, ur = br[::-1], ur[::-1]
    if bl != aL or br != aR: return None
    kap = mf(sum(chain(bl[:-1], ul[:-1]))*sum(chain(br[1:], ur[1:]))); rho = kap**(mp.mpf(1)/n)
    for u in us:
        de = mf(u[k-1])**(mp.mpf(1)/n); pL = chain(a[:k], u[:k-1])
        sh = [sum(pL[q]*comb(q, r) for q in range(r, k+1)) for r in range(k+1)]; g = [mf(sh[r])/de**(k-r) for r in range(k+1)]; best = None
        for B in neg:
            p = [mp.mpf(1)]
            for j in B:
                c = 2*rho*mp.cos((2*j+1)*mp.pi/n); f = [rho**2, -c, mp.mpf(1)]; z = [mp.mpf(0)]*(len(p)+2)
                for q, x in enumerate(p):
                    for r, w in enumerate(f): z[q+r] += x*w
                p = z
            e = max(abs(x-w)/max(1, rho**(k-r)) for r, (x, w) in enumerate(zip(g, p)))
            if best is None or e < best[0]: best = (e, B)
        out.append((float(best[0]), tuple(j+1 for j in best[1])))
    return out, len(neg)

near = {}
for name, i, n in (('near wall n=10 i=2', 2, 10), ('near wall n=12 i=3', 3, 12)):
    a, us = data[name]; r = match(a, us, i); near[name] = r
    if r is None: ok3 = False; print(name, 'blocks do not match'); continue
    good = r is not None and len({B for _, B in r[0]}) == len(us) == r[1] and max(e for e, _ in r[0]) < 0.1; ok3 &= good
    print('%s: %d profiles, matched one to one with the %d subsets of negative sum: %s, largest scaled deviation %.4f' % (name, len(us), r[1], good, max(e for e, _ in r[0])))
claim(3, ok3, 'tested: closed-form blocks exactly for k<=10, and the predicted branch labels on 4+9 certified profiles. The splitting theorem itself rests on proof.md, Theorem 1')

print('--- claim 4: number of branches (theorem proved in proof.md, combinatorics tested for m<=12)')
ok4 = selftest
for m in range(2, 13):
    row = []
    for i in range(1, m):
        neg, pos, z = negative_subsets(m, i); row.append(len(neg)); ok4 &= len(neg) == pos and 2*len(neg) >= comb(m-2, i-1) and len(neg)+pos+z == comb(m, i)
    ok4 &= row[0] == m//2 and (m < 4 or max(row) >= 2) and 2*row[m//2-1] >= comb(m-2, m//2-1); print('  m=%d  N(m,i), i=1..m-1:' % m, row)
for m in (4, 5, 6, 7, 8): ok4 &= A(m, []) == 1
claim(4, ok4, 'tested: N(m,1)=floor(m/2), symmetry and N(m,i)>=C(m-2,i-1)/2 for m<=12. That orders with S empty and at least N(m,i) regular profiles exist for every m>=4 rests on proof.md, Theorem 2')

print('--- claim 5: singular profiles for every m>=4 (theorem proved in proof.md, end points tested)')
ok5 = selftest and ok4
for m in range(4, 9):
    n = 2*m; b = Fr(2); one_end = [b**(1-n)]+[b]*(n-1); ok5 &= descent_set(one_end) == []
    for i in range(1, m):
        k = 2*i; l = n-k
        for P in (Fr(99, 100), Fr(9999, 10000)): ok5 &= descent_set([1/b]*(k-1)+[b**(k-1)*P]+[b**(1-l)/P]+[b]*(l-1)) == []
for m in (4, 5): a, u = block(2*m, Fr(2)); a, u = a[::-1], u[::-1]; ok5 &= descent_set(a) == [] and chain(a, u) == target(2*m) and min(u) > 0 and detDF(a, u) != 0
claim(5, ok5, 'tested: the two orders joined in the proof both have S empty for m<=8. That a singular critical profile exists for every m>=4 rests on proof.md, Theorem 3')

print('--- claim 6: certified near-wall orders with S empty')
ok6 = selftest
for name, m, cnt in (('near wall n=10 i=2', 5, 4), ('near wall n=12 i=3', 6, 9)):
    a, us = data[name]; S = descent_set(a); am = A(m, S) if S is not None else None; good = [certify(a, c) for c in us]
    sg = [1 if detDF(a, c) > 0 else -1 for c in us]; ok = all(g for g, _ in good) and len(us) == cnt and S == [] and am == 1 and len(a) == 2*m and all(disjoint(p, q) for p, q in itertools.combinations(us, 2)); ok6 &= ok
    print('%s: a = %s' % (name, ', '.join(map(str, a)))); print('  S = %s, A = %s, certified %d of %d, det signs %s' % (S, am, sum(g for g, _ in good), len(us), sg))
claim(6, ok6, 'n=10: at least 4 regular critical profiles, n=12: at least 9, in explicit orders with S empty and A_m(S)=1')

print('--- negative controls (each must be rejected)')
a, prof = data['main n=8']; bad = prof[1][:]; bad[2] *= Fr(1001, 1000)
c1 = not certify(a, bad)[0]
c2 = not certify([a[1], a[0]]+a[2:], prof[1])[0]
c3 = not segment(Q0, ['2', '3']+Q1[2:])[0] and not segment2(Q0, ['2', '3']+Q1[2:])[0]
c4 = descent_set([Fr(2), Fr(1, 2), Fr(3), Fr(1, 3)]) is None
print('moved centre:', c1, ' wrong order of a:', c2, ' segment leaving the positive chains:', c3, ' order on a wall:', c4)
controls = c1 and c2 and c3 and c4
print('CONTROLS:', 'PASS' if controls else 'FAIL')
good = controls and selftest and all(results.get(k) for k in range(1, 7))
print('ALL CLAIMS PASS' if good else 'SOME CHECK FAILED')
sys.exit(0 if good else 1)
