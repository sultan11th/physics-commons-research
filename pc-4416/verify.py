#!/usr/bin/env python3
"""Checks for: boost solutions of spin-3/2 SU(2)_k anyonic chains. Run: python3 -I verify.py  (add --long for L = 8 chains).

Notation. g = pi/(k+2), n = k+2, t = 2cos(g). Spins are stored doubled. h = al P1 + be P2 + ga P3, x = al-be, y = be-ga.
Local condition: C = [h1+h2,[h1,h2]] = A1 - A2 in End(V^3), A = a0 P0 + a1 P1 + a2 P2 + a3 P3.
Block J of End(V^3): h1 = D (diagonal), h2 = F D F, with F the quantum 6j matrix.
Claims 1 to 4 use exact arithmetic (sympy domains). Claims 5 and 6 are numerical tests of the reduction, independent of the 6j symbols."""
import sys, itertools, time
import numpy as np, scipy.sparse as sp
import sympy as sy
from sympy import QQ, Poly, Rational
from sympy.polys.rings import ring
t = sy.symbols('t'); T0 = time.time(); OK = {}; NOTE = {}
def check(n, cond, what):
    OK[n] = OK.get(n, True) and bool(cond); NOTE.setdefault(n, []).append(what)
    print('   [%s] claim %d: %s  (%.0fs)' % ('ok' if cond else 'FAILED', n, what, time.time() - T0), flush=True)

# ---------------------------------------------------------------- exact part
class Blocks:
    """Blocks of End(V^3) over a field K with an element T = 2cos(pi/n). n = None: the uniform family n >= 10."""
    def __init__(s, K, T, n=None):
        s.K, s.T, s.n = K, T, n; s.q = [K(0), K(1)]
        for _ in range(9): s.q.append(T * s.q[-1] - s.q[-2])
        s.R, s.al, s.x, s.y = ring('al,x,y', K)
        s.coup = {0: s.R(0), 2: s.al, 4: s.al - s.x, 6: s.al - s.x - s.y}
    def adm(s, a, b, c): return (a+b+c) % 2 == 0 and abs(a-b) <= c <= a+b and (s.n is None or a+b+c <= 2*(s.n-2))
    def fac(s, m):
        r = s.K(1)
        for i in range(1, m+1): r *= s.q[i]
        return r
    def D2(s, a, b, c): return s.fac((a+b-c)//2)*s.fac((a-b+c)//2)*s.fac((-a+b+c)//2)/s.fac((a+b+c)//2+1)
    def six(s, a, b, e, c, d, f):
        r = s.K(0); w = s.fac
        for z in range(max(a+b+e, a+d+f, c+b+f, c+d+e)//2, min(a+b+c+d, a+e+c+f, b+e+d+f)//2+1):
            r += s.K((-1)**z)*w(z+1)/(w(z-(a+b+e)//2)*w(z-(a+d+f)//2)*w(z-(c+b+f)//2)*w(z-(c+d+e)//2)
                 * w((a+b+c+d)//2-z)*w((a+e+c+f)//2-z)*w((b+e+d+f)//2-z))
        return r
    def block(s, J):
        """channels, C, and E[j] = P_j - F P_j F, with F in a rational gauge (diagonal conjugation of the symmetric F)"""
        K, R = s.K, s.R; ch = [j for j in (0, 2, 4, 6) if s.adm(3, 3, j) and s.adm(j, 3, J)]; N = range(len(ch))
        F = [[K((-1)**((9+J)//2))*s.six(3, 3, e, 3, J, f)*s.q[f+1]*s.D2(3, 3, f)*s.D2(f, 3, J) for f in ch] for e in ch]
        assert all(sum((F[i][m]*F[m][l] for m in N), K(0)) == K(int(i == l)) for i in N for l in N), 'F^2 = 1 fails'
        mul = lambda A, B: [[sum((A[i][m]*B[m][l] for m in N), R(0)) for l in N] for i in N]
        com = lambda A, B: [[u-v for u, v in zip(r, w)] for r, w in zip(mul(A, B), mul(B, A))]
        f = [[R(v) for v in r] for r in F]; D = [[s.coup[ch[i]] if i == l else R(0) for l in N] for i in N]
        G = mul(f, mul(D, f)); C = com([[u+v for u, v in zip(r, w)] for r, w in zip(D, G)], com(D, G))
        E = {ch[m]//2: [[K(int(i == l == m)) - F[i][m]*F[m][l] for l in N] for i in N] for m in N}
        return N, C, E

def exact_generic():
    K = QQ.frac_field(t); T = K(t); B = Blocks(K, T); R, al, x, y = B.R, B.al, B.x, B.y
    T2 = T*T; bad = set()
    def note(c):      # collect every irreducible factor of a field element that must not vanish
        for p in (c.numer, c.denom):
            for f, _ in sy.factor_list(p.as_expr(), t)[1]: bad.add(f)
    for m in range(1, 10): note(B.q[m])
    # blocks 1/2 and 7/2 are 2x2 and fix a1-a2 and a2-a3
    N, C, E = B.block(1); note(E[1][0][0]); A12 = C[0][0]*R(1/E[1][0][0])
    check(1, all(C[i][l] == A12*R(E[1][i][l]) for i in N for l in N) and A12 == x**3*R(-2/(T2-2)**2), 'block 1/2: a1-a2 = -2x^3/(t^2-2)^2')
    N, C, E = B.block(7); note(E[2][0][0]); A23 = C[0][0]*R(1/E[2][0][0])
    check(1, all(C[i][l] == A23*R(E[2][i][l]) for i in N for l in N) and A23 == y**3*R(-2/(T2*(T2-3)**2)), 'block 7/2: a2-a3 = -2y^3/(t^2(t^2-3)^2)')
    note(T2-2); note(T2*(T2-3))
    # block 5/2: every entry = lin * quadratic
    N, C, E = B.block(5); e5 = [C[i][l] - A12*R(E[1][i][l]) + A23*R(E[3][i][l]) for i in N for l in N]
    w = T2*(T2-3); lin = R(w)*(x-y) - 2*y
    qA = x**2*R(w*(T2-3)) + x*y*R(w*(T2-2)*(T2**2-5*T2+5)) + y**2*R((T2-2)**2)
    qB = x**2*R(w*(T2-3)*(T2**3-5*T2**2+8*T2-3)) + x*y*R(w*(T2-1)*(T2-2)*(T2**2-5*T2+5)) - y**2*R((T2-2)**2*(T2**3-5*T2**2+6*T2-1))
    check(1, all(divmod(e, lin)[1] == 0 for e in e5), 'block 5/2: all 9 entries are divisible by l = t^2(t^2-3)(x-y) - 2y')
    def multiple(e, p):          # e = c * p with c in K, c != 0 ?
        qu, re = divmod(e, p); return qu.coeff(1) if re == 0 and qu.is_ground and qu != 0 else None
    for nm, p in (('qA', qA), ('qB', qB)):
        c = [c for c in (multiple(e, lin*p) for e in e5 if e != 0) if c is not None]
        check(1, c, 'block 5/2: some entry equals c(t) * l * %s' % nm); note(c[0])
    cA = [qA.coeff(m) for m in (x**2, x*y, y**2)]; cB = [qB.coeff(m) for m in (x**2, x*y, y**2)]
    res = (cA[0]*cB[2]-cA[2]*cB[0])**2 - (cA[0]*cB[1]-cA[1]*cB[0])*(cA[1]*cB[2]-cA[2]*cB[1])
    target = -T2**2*(T2-4)*(T2-3)**4*(T2-2)**6*(T2**2-3*T2+1)**4
    check(1, res == target, 'resultant(qA,qB) = -t^4 (t^2-4)(t^2-3)^4 (t^2-2)^6 (t^4-3t^2+1)^4'); note(res)
    # block 3/2: unknown a0-a1. gauge a1 = 0, a2 = -A12, a3 = -A12-A23
    N, C, E = B.block(3)
    rows = [(E[0][i][l], C[i][l] + A12*R(E[2][i][l]) + (A12+A23)*R(E[3][i][l])) for i in N for l in N]
    p = next(r for r in rows if r[0] != 0); note(p[0]); u = p[1]*R(1/p[0]); e3 = [r[1]-u*R(r[0]) for r in rows]
    tl = lambda e: all(m[1] or m[2] for m in e)      # no pure al^3 term: vanishes at x = y = 0
    check(2, all(tl(e) for e in e3+e5) and tl(A12) and tl(A23), 'x = y = 0 (Temperley-Lieb) solves all blocks')
    al0 = -T2*(T2-1); X0, Y0 = w+2, w
    at = lambda e: e.compose([(x, R(X0)), (y, R(Y0))])
    s3 = [at(e) for e in e3]; fz = al - R(al0)
    check(2, all(divmod(e, fz)[1] == 0 for e in s3) and lin.compose([(x, R(X0)), (y, R(Y0))]) == 0,
          'FZ = [t^2(t^2-1) : 2(t^2-1)^2 : (t^2-2)(3t^2-1)] solves all blocks')
    cot2 = (T2-2)/T2; cot3 = (T2-3)/(T2-1)     # cot(2g)/cot(g), cot(3g)/cot(g)
    v = (T2*(T2-1), 2*(T2-1)**2, (T2-2)*(3*T2-1)); h = (K(1), 1+cot2, 1+cot2+cot3)
    check(2, v[0]*h[1] == v[1]*h[0] and v[0]*h[2] == v[2]*h[0] and v[0]-v[1] == -X0 and v[1]-v[2] == -Y0,
          'FZ = [cot g : cot g+cot 2g : cot g+cot 2g+cot 3g]')
    U1 = al*R(T2**4-8*T2**3+19*T2**2-9*T2-9) + R(T2**5-8*T2**4+19*T2**3-5*T2**2-23*T2+12)
    U2 = al*R(-T2**2+T2+6) + R(T2**3-7*T2**2+18*T2-8)
    for nm, U in (('U1', U1), ('U2', U2)):
        c = [c for c in (multiple(e, fz*U) for e in s3 if e != 0) if c is not None]
        check(1, c, 'block 3/2 on the line l = 0: some entry equals c(t) * (al + t^4 - t^2) * %s' % nm); note(c[0])
    det = U1.coeff(al)*U2.coeff(1) - U1.coeff(1)*U2.coeff(al)
    check(1, det == 2*T2*(T2-1)*(T2-3)**2*(T2-2)*(T2**2-3*T2+1), 'det(U1,U2) = 2t^2(t^2-1)(t^2-3)^2(t^2-2)(t^4-3t^2+1)'); note(det); note(w)
    worst = max(max([0.0]+[float(r) for r in map(sy.re, Poly(f, t).nroots(n=20)) if r < Rational(199, 100)]) for f in bad)
    print('   %d irreducible factors must not vanish, largest root below 2 is about %.4f, 2cos(pi/10) = 1.9021' % (len(bad), worst))
    ok = all(Poly(f, t).count_roots(Rational(19, 10), 2) == (1 if sy.expand(f-(t-2)) == 0 or sy.expand(f+t-2) == 0 else 0) for f in bad)
    check(1, ok and 2*Rational(19, 10)**2 - 5 == Rational(222, 100) and Rational(222, 100)**2 < 5,
          'Sturm counts: no factor vanishes for 19/10 <= t < 2, and 2cos(pi/10)^2 = (5+sqrt 5)/2 > (19/10)^2')
    # negative controls: a wrong direction and the undeformed value t = 2
    bad3 = [e.compose([(al, R(al0+1))]) for e in s3]
    check(2, any(e != 0 for e in bad3), 'negative control: FZ with a shifted al fails')
    ev = lambda c, a: Rational(str(c.numer.as_expr().subs(t, a)))/Rational(str(c.denom.as_expr().subs(t, a)))
    check(1, ev(res, 2) == 0 and [ev(c, 2) for c in cA] == [4, 8, 4], 'negative control: at t = 2 (SU(2)) the exclusion fails, qA = 4(x+y)^2')

def exact_seven():
    K = QQ.alg_field_from_poly(Poly(t**3-3*t-1, t), alias='t'); T = K([QQ(1), QQ(0)]); B = Blocks(K, T, 9)
    R, al, x, y = B.R, B.al, B.x, B.y; T2 = T*T
    check(3, B.q[9] == K(0) and all(B.q[m] != K(0) for m in range(1, 9)), 'k = 7: t^3 = 3t+1 gives [9] = 0 and [m] != 0 for m < 9')
    check(3, len(B.block(7)[0]) == 1, 'k = 7: block 7/2 is 1x1 and gives no condition')
    N, C, E = B.block(1); A12 = C[0][0]*R(K(1)/E[1][0][0])
    N, C, E = B.block(5); rows = [([K(0), E[3][i][l]], C[i][l]+A12*R(E[2][i][l])) for i in N for l in N]
    def elim(rows):
        rows = list(rows)
        for c in range(2):
            p = next((i for i, r in enumerate(rows) if r[0][c] != K(0)), None)
            if p is None: continue
            a, b = rows.pop(p)
            rows = [([u-r[0][c]/a[c]*v for u, v in zip(r[0], a)], r[1]-b*R(r[0][c]/a[c])) for r in rows]
        return [b for _, b in rows if b != 0]
    e5 = elim(rows)
    N, C, E = B.block(3); rows += [([E[0][i][l], E[3][i][l]], C[i][l]+A12*R(E[2][i][l])) for i in N for l in N]
    eq = elim(rows)
    lF = R(T2*(T2-3))*(x-y) - 2*y; g2 = (2*T2+2*T, 2*T+5, K(1)); X2, Y2 = g2[0]-g2[1], g2[1]-g2[2]; lG = x*R(Y2)-y*R(X2)
    q, r = divmod(e5[0], x*lF*lG)
    check(3, r == 0 and q.is_ground and q != 0, 'k = 7, block 5/2: one cubic, a multiple of x * l_FZ * l_G2')
    # linear span of the cubics, and an element of it that is linear in al
    M = sorted({m for e in eq for m in e}, reverse=True); v = [[e.get(m, K(0)) for m in M] for e in eq]; rk = 0
    for c in range(len(M)):
        p = next((i for i in range(rk, len(v)) if v[i][c] != K(0)), None)
        if p is None: continue
        v[rk], v[p] = v[p], v[rk]; iv = K(1)/v[rk][c]; v[rk] = [u*iv for u in v[rk]]
        for i in range(len(v)):
            if i != rk and v[i][c] != K(0): f = v[i][c]; v[i] = [a-f*b for a, b in zip(v[i], v[rk])]
        rk += 1
    cub = [sum((R({m: c}) for m, c in zip(M, r) if c != K(0)), R(0)) for r in v[:rk]]
    linal = [e for e in cub if max(m[0] for m in e) == 1]
    check(3, rk == 4 and len(linal) == 1, 'k = 7: four independent cubics, exactly one of them has degree 1 in al')
    third = QQ(1, 3); shown = (al*(x**2 + x*y*R((K(4)-2*T-2*T2)*K(third)) + y**2*R((T2-2*T-5)*K(third))) + x**2*y*R(1+T-2*T2)
             + x*y**2*R(2+2*T-T2) + y**3*R(1+T))
    check(3, linal[0] == shown, 'k = 7: the cubic of degree 1 in al is the one displayed in the proof')
    sub = lambda e, X, Y: e.compose([(x, R(X)), (y, R(Y))]); L = linal[0]
    pts = {'FZ': (T2*(T2-1), 2*(T2-1)**2, (T2-2)*(3*T2-1)), 'G2': g2, 'TL': (K(1), K(1), K(1))}
    for nm, (a, b, c) in pts.items():
        check(3, all(e.compose([(al, R(a)), (x, R(a-b)), (y, R(b-c))]) == 0 for e in cub), 'k = 7: %s solves all cubics' % nm)
        if nm != 'TL': check(3, sub(L, a-b, b-c).coeff(al) != K(0) and b != c, 'k = 7: al is unique on the line of %s' % nm)
    s = sub(L, K(0), K(1)); check(3, s.coeff(al) != K(0), 'k = 7: al is unique on the line x = 0')
    a0 = -s.coeff(1)/s.coeff(al)
    check(3, any(e.compose([(al, R(a0)), (x, R(0)), (y, R(1))]) != 0 for e in cub), 'k = 7: the line x = 0 carries no solution')
    d = lambda p, q: any(p[i]*q[j] != p[j]*q[i] for i in range(3) for j in range(3))
    check(3, d(pts['FZ'], g2) and d(pts['TL'], g2) and d(pts['TL'], pts['FZ']), 'k = 7: the three points are distinct')
    # G2 form, in Q(w), w = exp(i pi/9): cot(m pi/18) = i (w^m+1)/(w^m-1), t = w + 1/w
    w = sy.symbols('w'); phi = Poly(w**6-w**3+1, w); num = lambda e: Poly(sy.numer(sy.together(e)), w).rem(phi).is_zero
    c = lambda m: (w**m+1)/(w**m-1); tt = w+1/w; a, b, d6 = c(1)+c(6), c(1)+c(6)-c(4), c(6)
    check(3, num(a-(2*tt**2+2*tt)*d6) and num(b-(2*tt+5)*d6) and not num(a-(2*tt**2+2*tt+1)*d6),
          'k = 7: third point = [cot a+cot 6a : cot a+cot 6a-cot 4a : cot 6a], a = pi/18 (control: a wrong value fails)')

def exact_g2_at_nine():
    # k = 9, n = 11: cot(m pi/11) = i (w^m+1)/(w^m-1) with w = exp(2 pi i/11). G2 point at a = 2 pi/11, so cot(m a) = c(2m)
    w = sy.symbols('w'); phi = Poly(sum(w**i for i in range(11)), w); c = lambda m: (w**m+1)/(w**m-1)
    zero = lambda e: Poly(sy.numer(sy.together(e)), w).rem(phi).is_zero
    fz = (c(1), c(1)+c(2), c(1)+c(2)+c(3)); s27, s7, s14 = c(2)+c(12), c(2)+c(12)-c(8), c(12)
    check(2, all(zero(u-v) for u, v in zip((s14, s27, s7), fz)) and not zero(s27*fz[1]-s7*fz[0]),
          'k = 9: the G2 point at a = 2pi/11 with spins 1, 2, 3 <-> 14, 27, 7 equals FZ (control: the matching 27, 7, 14 differs)')

# ---------------------------------------------------------------- numerical part, no 6j symbols
def projectors(k):
    """P_j on two-step paths, from Jones-Wenzl projectors on spin-1/2 paths. Returns nb and P[j][(a,c)] = (middles, matrix)."""
    g = np.pi/(k+2); S = [np.sin((a+1)*g)/np.sin(g) for a in range(k+1)]; n = lambda m: np.sin(m*g)/np.sin(g)
    def paths(a, L):
        ps = [(a,)]
        for _ in range(L): ps = [p+(b,) for p in ps for b in (p[-1]-1, p[-1]+1) if 0 <= b <= k]
        return ps
    def tl(ps, i):        # Temperley-Lieb generator that changes height number i of a path
        ix = {p: m for m, p in enumerate(ps)}; M = np.zeros((len(ps),)*2)
        for p, m in ix.items():
            if p[i-1] == p[i+1]:
                for b in (p[i-1]-1, p[i-1]+1):
                    if 0 <= b <= k: M[ix[p[:i]+(b,)+p[i+1:]], m] = np.sqrt(S[p[i]]*S[b])/S[p[i-1]]
        return M
    vec = {}
    for a in range(k+1):
        ps = paths(a, 3); e1, e2 = tl(ps, 1), tl(ps, 2); p3 = np.eye(len(ps))-n(2)/n(3)*(e1+e2)+(e1@e2+e2@e1)/n(3)
        for b in {p[-1] for p in ps}:
            I = [m for m, p in enumerate(ps) if p[-1] == b]; w, V = np.linalg.eigh(p3[np.ix_(I, I)])
            assert np.all((abs(w) < 1e-9) | (abs(w-1) < 1e-9)) and (w > .5).sum() <= 1
            if w[-1] > .5: vec[a, b] = {ps[m]: V[r, -1] for r, m in enumerate(I)}
    nb = {a: [b for b in range(k+1) if (a, b) in vec] for a in range(k+1)}; X = {}
    for a in range(k+1):
        ps = paths(a, 6); ix = {p: m for m, p in enumerate(ps)}; e3 = tl(ps, 3)
        for c in range(k+1):
            mid = [b for b in nb[a] if c in nb[b]]
            if not mid: continue
            V = np.zeros((len(ps), len(mid)))
            for r, b in enumerate(mid):
                for p, u in vec[a, b].items():
                    for q, v in vec[b, c].items(): V[ix[p+q[1:]], r] = u*v
            X[a, c] = (mid, V.T@e3@V)
    lam = [X[0, 2*j][1][0, 0] for j in range(4)]       # eigenvalue of X in channel j
    assert min(abs(lam[i]-lam[j]) for i in range(4) for j in range(i)) > 1e-3
    P = []
    for j in range(4):
        P.append({})
        for ac, (mid, M) in X.items():
            Y = np.eye(len(mid))
            for i in range(4):
                if i != j: Y = Y@(M-lam[i]*np.eye(len(mid)))/(lam[j]-lam[i])
            P[j][ac] = (mid, Y)
    return nb, P, S

M3 = [(i, j, 3-i-j) for i in range(3, -1, -1) for j in range(3-i, -1, -1)]
M4 = [(i, j, 4-i-j) for i in range(4, -1, -1) for j in range(4-i, -1, -1)]
def fzpt(k): c = np.cumsum([1/np.tan(l*np.pi/(k+2)) for l in (1, 2, 3)]); return c/c[-1]
C9 = np.cos(np.pi/9); G2PT = np.array([4*(1+C9+np.cos(2*np.pi/9)), 5+4*C9, 1])/(4*(1+C9+np.cos(2*np.pi/9)))

def chain(k, L, nv=16):
    nb, P, _ = projectors(k); ps = [(a,) for a in range(k+1)]
    for _ in range(L-1): ps = [p+(b,) for p in ps for b in nb[p[-1]]]
    ps = [p for p in ps if p[0] in nb[p[-1]]]; ix = {p: m for m, p in enumerate(ps)}; N = len(ps); h = []
    for j in (1, 2, 3):
        row = []
        for i in range(L):
            r, c, v = [], [], []
            for p, m in ix.items():
                mid, Y = P[j][p[i-1], p[(i+1) % L]]; s = mid.index(p[i])
                for l, b in enumerate(mid): r.append(ix[p[:i]+(b,)+p[i+1:]]); c.append(m); v.append(Y[l, s])
            row.append(sp.csr_matrix((v, (r, c)), shape=(N, N)))
        h.append(row)
    H = [sum(r) for r in h]; sym = max(abs(X-X.T).max() for X in H); anti = 0.0; W = np.random.default_rng(k*100+L).standard_normal((N, nv)); com = lambda A, B: A@B-B@A; Tm = dict.fromkeys(M3, 0)
    for b, c in itertools.product(range(3), repeat=2):
        Q = sum(com(h[b][i], h[c][(i+1) % L]+h[c][(i+2) % L]) for i in range(L))
        QW = Q@W; Z = Q if b == c else Q + sum(com(h[c][i], h[b][(i+1) % L]+h[b][(i+2) % L]) for i in range(L))
        anti = max(anti, abs(Z+Z.T).max())
        for a in range(3):
            m = tuple((a, b, c).count(z) for z in range(3)); Tm[m] = Tm[m] + H[a]@QW - Q@(H[a]@W)
    A = np.array([Tm[m].ravel() for m in M3]).T; s = np.linalg.svd(A, compute_uv=False); rk = int((s > 1e-9*s[0]).sum())
    V = np.linalg.svd(A, full_matrices=False)[2][:rk]
    rows = []
    for v in V:
        for z in range(3):
            r = np.zeros(15)
            for m, c in zip(M3, v): e = list(m); e[z] += 1; r[M4.index(tuple(e))] = c
            rows.append(r)
    s4 = np.linalg.svd(np.array(rows), compute_uv=False); rk4 = int((s4 > 1e-9).sum())
    ev = lambda p: np.linalg.norm(A@np.array([p[0]**m[0]*p[1]**m[1]*p[2]**m[2] for m in M3]))/np.linalg.norm(A)
    R = dict(TL=ev((1, 1, 1)), FZ=ev(fzpt(k)), G2=ev(G2PT))
    print('   chain k=%d L=%d dim=%d: cubic conditions %d, quartic rank %d of 15 (smallest kept %.1e, next %.1e), residuals TL %.0e FZ %.0e G2 %.0e'
          % (k, L, N, rk, rk4, s4[rk4-1], s4[rk4] if rk4 < len(s4) else 0, R['TL'], R['FZ'], R['G2']), flush=True)
    R.update(ev=lambda p: ev(np.array(p)/max(map(abs, p))), parity=max(sym, anti))
    return rk, rk4, R

def averaging(k):
    """Projection lemma: E3(M x 1 - 1 x M') = E2(M) x 1 - 1 x E2(M') for arbitrary height operators M, M'."""
    nb, P, S = projectors(k); rng = np.random.default_rng(k)
    p3 = [(a, b, c, d) for a in range(k+1) for b in nb[a] for c in nb[b] for d in nb[c]]; ix = {p: m for m, p in enumerate(p3)}; N = len(p3)
    keys = list(P[0]); wt = np.array([np.sqrt(S[p[0]]*S[p[3]]) for p in p3])
    def lift(M, side):
        X = np.zeros((N, N))
        for (a, b, c, d), m in ix.items():
            mid, Y = M[(a, c) if side == 1 else (b, d)]; s = mid.index(b if side == 1 else c)
            for l, z in enumerate(mid): X[ix[(a, z, c, d) if side == 1 else (a, b, z, d)], m] = Y[l, s]
        return X
    G = [lift(P[j], s) for j in range(4) for s in (1, 2)]; bas = []
    vecs = lambda X: (X*wt[None, :]).ravel()       # tau(X^T Y) = <vecs X, vecs Y>, since X keeps the outer heights
    words = [np.eye(N)]
    for w in words:
        v = vecs(w).copy(); n0 = np.linalg.norm(v)
        if n0 < 1e-9: continue                      # a zero product such as P_1 P_2
        v /= n0; w = w/n0
        for _ in range(2):
            for b in bas: v -= (b@v)*b
        nr = np.linalg.norm(v)
        if nr > 1e-7: bas.append(v/nr); words.extend(w@g for g in G)
        assert len(bas) <= 34
    E3 = lambda X: sum((b@vecs(X))*b for b in bas)
    def E2(M):
        co = [sum(S[a]*S[c]*np.sum(P[j][a, c][1]*M[a, c][1]) for a, c in keys)/sum(S[a]*S[c]*np.trace(P[j][a, c][1]) for a, c in keys) for j in range(4)]
        return {ac: (P[0][ac][0], sum(co[j]*P[j][ac][1] for j in range(4))) for ac in keys}
    rnd = lambda: {ac: (P[0][ac][0], rng.standard_normal(P[0][ac][1].shape)) for ac in keys}
    A, B = rnd(), rnd(); X = lift(A, 1)-lift(B, 2)
    d = np.linalg.norm(E3(X)-vecs(lift(E2(A), 1)-lift(E2(B), 2)))/np.linalg.norm(vecs(X))
    d0 = np.linalg.norm(vecs(X)-vecs(lift(E2(A), 1)-lift(E2(B), 2)))/np.linalg.norm(vecs(X))
    return len(bas), d, d0

if __name__ == '__main__':
    exact_generic(); exact_seven(); exact_g2_at_nine()
    check(4, OK[1] and OK[2] and OK[3], 'claims 1 to 3 give 2 points for every k >= 8 and 3 points for k = 7')
    for k in (7, 8, 9):
        r = averaging(k); check(5, r[0] == {7: 30, 8: 33}.get(k, 34) and r[1] < 1e-8 and r[2] > 1e-2, 'projection lemma k=%d: algebra dim %d, error %.0e (without projection %.2f)' % (k, *r))
    for k, L in ((7, 4), (8, 4), (9, 4), (10, 4), (12, 4), (20, 4), (7, 6), (8, 6), (9, 6), (10, 6)) + (((7, 8), (8, 8)) if '--long' in sys.argv else ()):
        rk, rk4, R = chain(k, L); w = (4, 12) if k == 7 else (5, 13)
        check(6, (rk, rk4) == w and max(R['TL'], R['FZ']) < 1e-11, 'k=%d L=%d: at most %d common zeros, TL and FZ are zeros' % (k, L, 15-rk4))
        check(6, R['parity'] < 1e-11, 'k=%d L=%d: Q2 is symmetric and Q3 is antisymmetric' % (k, L))
        if k == 7 and L == 6:
            c, d = np.cos(np.pi/9), np.cos(2*np.pi/9); q = [(3+3*c+2*d, 3+2*c+2*d, 2+c+2*d), (1, 5+4*c, 4*(1+c+d))]
            check(6, all(R['ev'](p[::-1]) < 1e-11 and R['ev'](p) > 1e-3 for p in q), 'labels in arXiv:2605.28946: (107), (108) hold after al <-> ga, not as printed')
        check(6, (R['G2'] < 1e-11) == (k == 7), 'k=%d L=%d: the third k = 7 point %s' % (k, L, 'is a zero' if k == 7 else 'fails (negative control)'))
    R = chain(6, 6)[2]['ev']; r = 2**.5; p = [((4-r)/7, (5-3*r)/7, 1), ((2+3*r)/7, (3+r)/7, 1)]
    check(6, all(R((b, a, c)) < 1e-11 and R((a, b, c)) > 1e-3 for a, b, c in p) and R((0, 0, 1)) < 1e-11,
          'labels in arXiv:2605.28946, k = 6: (102) holds after al <-> be, not as printed, (103) holds as printed')
    check(6, all(R((1+b, b, 1)) < 1e-11 and R((1-b, b, 1)) > 1e-3 for b in (.7, -.4, 2.3)), 'labels, k = 6: the line is al = be + ga, the printed (104) fails')
    T = {1: 'for every k >= 8 there are at most two solutions: TL, and one point on the line l = 0', 2: 'TL and FZ solve the local condition for every k >= 8',
         3: 'for k = 7 the solutions are exactly TL, FZ and the G2 point', 4: 'the count "three for each k >= 7" is false, it holds only at k = 7',
         5: 'projection lemma of the reduction, numerical test', 6: 'periodic chains at k = 7, 8, 9, 10, 12, 20 give the same counts, numerical test'}
    for n in range(1, 7): print('CLAIM %d: %s  %s' % (n, 'PASS' if OK.get(n) else 'FAIL', T[n]))
    print('time %.0fs' % (time.time()-T0)); sys.exit(0 if all(OK.get(n) for n in range(1, 7)) else 1)
