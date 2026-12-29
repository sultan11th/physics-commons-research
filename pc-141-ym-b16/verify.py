#!/usr/bin/env python3
"""Checker for the covariance-decay theorem (PC-141, block YM-B16).  Standard library only.
Run: python3 -I verify.py      Exit code 0 only if every claim passes.
Upper bounds are integers in units of 10^-60, every operation rounded up."""
import sys, random, math
from fractions import Fraction as Fr
from math import isqrt
S = 10**60
def up(x):                      # Fraction or int (nonnegative) -> scaled integer, rounded up
    x = Fr(x); return -((-x.numerator*S)//x.denominator)
def mu(a, b): return -((-a*b)//S)
def pw(a, e):
    r = S
    while e:
        if e & 1: r = mu(r, a)
        a = mu(a, a); e >>= 1
    return r
def fl(a): return a/S
def show_up(a, d=4):            # decimal string rounded up
    q = -((-a*10**d)//S); return "%d.%0*d" % (q//10**d, d, q % 10**d)
PI = Fr(31415926535897932384626433832795028842, 10**37)   # upper bound of pi (pi=3.14159265358979323846264338327950288419..)

# ---------------------------------------------------------------- geometry of the blocks
def ball(j): return {(a, i) for i in range(-j, j+1) for a in range(-(j-abs(i)), 2+j-abs(i))}
def edges(V):
    E = set()
    for (a, b) in V:
        for w in ((a+1, b), (a, b+1)):
            if w in V: E.add(((a, b), w))
    return E
def Xset(j): return edges(ball(j) - {(-j, 0), (j+1, 0)})
def faces(E):
    F = set()
    for (v, w) in E:
        a, b = v
        if w == (a+1, b) and ((a, b), (a, b+1)) in E and ((a, b+1), (a+1, b+1)) in E and ((a+1, b), (a+1, b+1)) in E: F.add(v)
    return F
def boundary(F):
    c = {}
    for (a, b) in F:
        for e in (((a, b), (a+1, b)), ((a, b+1), (a+1, b+1)), ((a, b), (a, b+1)), ((a+1, b), (a+1, b+1))):
            c[e] = c.get(e, 0)+1
    return {e for e in c if c[e] == 1}
def ring_ok(j):
    X = Xset(j); F = faces(X); R = boundary(F); deg = {}
    for v, w in R: deg[v] = deg.get(v, 0)+1; deg[w] = deg.get(w, 0)+1
    # simple circuit: all degrees 2 and connected
    adj = {}
    for v, w in R: adj.setdefault(v, []).append(w); adj.setdefault(w, []).append(v)
    st = [next(iter(adj))]; seen = set(st)
    while st:
        for w in adj[st.pop()]:
            if w not in seen: seen.add(w); st.append(w)
    covered = {e for (a, b) in F for e in (((a, b), (a+1, b)), ((a, b+1), (a+1, b+1)), ((a, b), (a, b+1)), ((a+1, b), (a+1, b+1)))}
    xs = [v[0] for v in adj]; ys = [v[1] for v in adj]
    removed = edges(ball(j)) - X           # must be two pendant edges
    deg2 = {}
    for v, w in edges(ball(j)): deg2[v] = deg2.get(v, 0)+1; deg2[w] = deg2.get(w, 0)+1
    pend = len(removed) == 2 and all(deg2[v] == 1 or deg2[w] == 1 for v, w in removed)
    nested = j == 1 or edges(ball(j-1)) <= X
    return (all(d == 2 for d in deg.values()) and len(seen) == len(adj) == len(R) == 8*j-2 and covered == X
            and max(xs)-min(xs) == 2*j-1 and max(ys)-min(ys) == 2*j and pend and nested and ((0, 0), (1, 0)) in X)
MW = 40; JW = 12
def walks(j):
    n = {}
    for v, w in Xset(j) - edges(ball(j-1)): n[v] = n.get(v, 0)+1; n[w] = n.get(w, 0)+1
    cur = {(0, 0): 1, (1, 0): 1}; out = []
    for m in range(MW):
        out.append(sum(c*n.get(z, 0) for z, c in cur.items())); nx = {}
        for (a, b), c in cur.items():
            for z in ((a+1, b), (a-1, b), (a, b+1), (a, b-1)): nx[z] = nx.get(z, 0)+c
        cur = nx
    return out
WK = {j: walks(j) for j in range(2, JW+1)}

# ---------------------------------------------------------------- the constant chain
def fracup(x, d=90): return Fr(-((-x.numerator*10**d)//x.denominator), 10**d)
def params(cinv, N):
    """b >= c/sqrt(N) (rational, rounded up).  N=4 stands for all N>=4 (then p is replaced by 2)."""
    c = Fr(1)/cinv; D = 10**40
    b = c*Fr(D, isqrt(N*D*D))              # isqrt rounds down, so b is rounded up
    h = Fr(1, 2)-4*b; r = 4*b/h
    bp = b*Fr(N*N, N*N-1)
    p = Fr(2) if N >= 4 else 2*(1-Fr(1, N))
    if N == 2: h1 = Fr(1); l2 = Fr(3)
    else:
        X = Fr(N*N, 2*(N*N-4)); dG = 1+p
        h1 = 3*X+Fr(1, 2); l2 = (X*(2*(dG+p)+4*(dG+1))+(dG+1))/2
    d3 = 48*p*bp**3+bp*(12*b*bp*h1+4*l2*b*b/h)
    def sigma(j):
        if j <= JW:
            s = sum(w*b**m/h**(m+1) for m, w in enumerate(WK[j]) if w)
            return fracup(s+8*r**MW/(h*(1-r)))
        return fracup(8*r**(j-1)/(h*(1-r)))
    return dict(N=N, b=b, h=h, r=r, bp=bp, d3=fracup(d3), sigma=sigma, c=c)
K = 250; J0 = 3; Z1 = Fr(28, 25)
def mul(a, b, n):
    r = [0]*(n+1); bb = [(k, y) for k, y in enumerate(b[:n+1]) if y]
    for i, x in enumerate(a[:n+1]):
        if x:
            for k, y in bb:
                if i+k > n: break
                r[i+k] += x*y
    return [-((-t)//S) for t in r]
def ppow(g, e, n):
    r = [S]+[0]*n
    while e:
        if e & 1: r = mul(r, g, n)
        e >>= 1
        if e: g = mul(g, g, n)
    return r
def chain(cinv, N, a1=Fr(7, 1000)):
    P = params(cinv, N); b, h, r = P['b'], P['h'], P['r']; N2 = N*N
    def q(j): return fracup(4*PI*N2*b*P['d3']) if j == J0 else fracup(4*PI*N2*b*b*P['sigma'](j))
    def eta(j): return 4*(16*j-4)*4**j*q(j)
    Jm = (K+1)//4
    et = {j: eta(j) for j in range(J0, Jm+1)}
    # (A) supersolution at z = Z1:  sum_j eta_j Z1^(4j-1) (1+a1)^(16j-4) <= a1
    A = 1+a1; s = sum(up(et[j]*Z1**(4*j-1)) * pw(up(A), 16*j-4) // S + 1 for j in range(J0, JW+1))
    R = 4*r*Z1**4*A**16                      # geometric ratio of the tail j>JW, eta_j = 16(4j-1)4^j q_j
    if R >= Fr(1, 2): return None
    q0 = 4*PI*N2*b*b*8/(h*(1-r)*r)           # q_j <= q0 r^j
    j = JW+1                                 # sum_{j>=J}(4j-1)R^j <= (4J-1) R^J/(1-R)^2 for J>=1
    s += up(fracup(16*q0*(4*j-1)*R**j/(1-R)**2))
    if s > up(a1)-1: return None
    # (B) coefficients of f up to K (least solution, all rounding up)
    f = [0]*(K+1)
    for it in range(K//(4*J0-1)+2):
        g = f[:]; g[0] += S; nf = [0]*(K+1); p16 = ppow(g, 16, K); cur = ppow(g, 16*J0-4, K)
        for j in range(J0, Jm+1):
            t = 4*j-1
            if t > K: break
            e = up(et[j])
            for i in range(K+1-t):
                if cur[i]: nf[t+i] += mu(e, cur[i])
            cur = mul(cur, p16, K-t)+[0]*t
        if nf == f: break
        f = nf
    else: raise RuntimeError
    zK = pw(up(1/Z1), K+1)
    def mom(co, fac, fn, deg):               # sum_n co_n fn(n), coefficient tail bounded with total mass fac at z=Z1
        assert (K+1)*(1-1/Z1) > deg+1            # n^deg Z1^-n decreases for n > K
        return sum(mu(x, up(fn(n))) for n, x in enumerate(co) if x)+mu(mu(fac, zK), up(fn(K+1)))
    a1u = up(a1); a = mom(f, a1u, lambda n: 1, 0)
    I = lambda t: Fr((t-2)**2, 2) if t >= 2 else Fr(0)
    M11 = mom(f, a1u, I, 2); M12 = mom(f, a1u, lambda n: 4*n, 1); M21 = mom(f, a1u, lambda n: I(n)**2/(16*J0-4), 4)
    # M11, M12, M21 are upper bounds. From here on they ARE the matrix: M is replaced by the entrywise larger M' built
    # from these integers. If the spectral radius of M' is below one then (1-M)^-1 <= (1-M')^-1 entrywise (Neumann series),
    # so a bound with M' is a bound with M. For M' the number S-M11 is exact, the minus sign loses nothing.
    # det is a lower bound of S*det(1-M') (first term rounded down, product rounded up, 2 units of slack), and it is only
    # a denominator. M11 < S and det > 0 give spectral radius M11'+sqrt(M12'M21') < 1. dv rounds up.
    det = (S-M11)**2//S - mu(M12, M21) - 2
    if M11 >= S or det <= 0: return None
    dv = lambda x: -((-x*S)//det)
    Inv = ((dv(S-M11+1), dv(M12)), (dv(M21), dv(S-M11+1)))
    def sand(u, v): return sum(mu(mu(u[i], Inv[i][k]), v[k]) for i in (0, 1) for k in (0, 1))+4
    g = f[:]; g[0] += S; oa = S+a; oA = up(A)
    G4 = ppow(g, 4, K); m4 = pw(oA, 4)
    uh = (mom(G4, m4, lambda n: Fr(n*n, 2), 2), mom(G4, m4, lambda n: 4+4*n, 1)); vh = (pw(oa, 4), pw(oa, 4)-S)
    hh = 2*(pw(oa, 8)-S+sand(uh, vh))
    # vertical observables
    gam = lambda j: 4*P['bp'] if j == 1 else fracup(b*P['sigma'](j))
    hv = 0; vv = 0; US = [0, 0]; VS = 0; base = 0
    for j in range(1, JW+1):
        V = 16*j-4; t0 = 4*j-1; Gj = ppow(g, V, K); mj = pw(oA, V); w = up(gam(j)*4**j)
        u = (mom(Gj, mj, lambda n: I(n+t0), 2), mom(Gj, mj, lambda n: 4*(n+t0), 1))
        US[0] += mu(w, u[0]); US[1] += mu(w, u[1]); VS += mu(w, pw(oa, V))
    # tail j>JW: gamma_j 4^j Z1^(4j-1)(1+a1)^(16j-4) sup_t max(I,4t,1)Z1^-t
    sup = max(max(I(t), 4*t, 1)*Z1**(-t) for t in range(0, 80))
    tail = up(fracup(b*8/(h*(1-r)*r)*R**(JW+1)/(1-R)*sup))
    US[0] += tail; US[1] += tail; VS += tail
    hv = 2*(mu(VS, pw(oa, 4))+sand(US, vh))
    vv = 2*(mu(VS, VS)+sand(US, (VS, VS)))
    cond = up(2/(h*(1-r)))
    decay = 2*r*r <= 1                        # (sqrt2 r)^d <= 1
    return dict(eta3=up(et[J0]), a=a, M=(M11, M12, M21), hh=hh, hv=hv, vv=vv, cond=cond, d3=P['d3']/b**3, N2b=N2*b, ok=decay)

# ---------------------------------------------------------------- exact algebra over Q(i)
class C:
    __slots__ = ('a', 'b')
    def __init__(s, a, b=0): s.a = Fr(a); s.b = Fr(b)
    def __add__(s, o): return C(s.a+o.a, s.b+o.b)
    def __sub__(s, o): return C(s.a-o.a, s.b-o.b)
    def __mul__(s, o): return C(s.a*o.a-s.b*o.b, s.a*o.b+s.b*o.a)
    def conj(s): return C(s.a, -s.b)
    def inv(s): n = s.a*s.a+s.b*s.b; return C(s.a/n, -s.b/n)
    def zero(s): return s.a == 0 and s.b == 0
def mm(A, B): n = len(A); return [[sum((A[i][k]*B[k][j] for k in range(n)), C(0)) for j in range(n)] for i in range(n)]
def ma(*L): n = len(L[0]); return [[sum((M[i][j] for M in L), C(0)) for j in range(n)] for i in range(n)]
def ms(c, A): c = c if isinstance(c, C) else C(c); return [[c*x for x in r] for r in A]
def dag(A): n = len(A); return [[A[j][i].conj() for j in range(n)] for i in range(n)]
def ident(n): return [[C(int(i == j)) for j in range(n)] for i in range(n)]
def trn(A): n = len(A); return C(Fr(1, n))*sum((A[i][i] for i in range(n)), C(0))
def inverse(A):
    n = len(A); M = [r[:]+e[:] for r, e in zip(A, ident(n))]
    for i in range(n):
        p = next(k for k in range(i, n) if not M[k][i].zero()); M[i], M[p] = M[p], M[i]
        v = M[i][i].inv(); M[i] = [v*x for x in M[i]]
        for k in range(n):
            if k != i and not M[k][i].zero():
                f = M[k][i]; M[k] = [x-f*y for x, y in zip(M[k], M[i])]
    return [r[n:] for r in M]
def su_basis(n):                              # orthogonal, with squared norms -Tr T^2
    B = []
    for i in range(n):
        for j in range(i+1, n):
            for z, zz in ((C(1), C(-1)), (C(0, 1), C(0, 1))):
                T = ms(0, ident(n)); T[i][j] = z; T[j][i] = zz; B.append((T, 2))
    for k in range(1, n):
        T = ms(0, ident(n))
        for i in range(k): T[i][i] = C(0, 1)
        T[k][k] = C(0, -k); B.append((T, k*(k+1)))
    return B
def rand_su(n, rng):                          # exact unitary with determinant 1 (Cayley, product of SU(2) blocks)
    U = ident(n)
    for i in range(n):
        for j in range(i+1, n):
            x = [Fr(rng.randint(-3, 3), rng.randint(1, 3)) for _ in range(3)]; q = 1+sum(t*t for t in x)
            w = (1-sum(t*t for t in x))/q; v = [2*t/q for t in x]   # unit quaternion
            g = ident(n); g[i][i] = C(w, v[0]); g[j][j] = C(w, -v[0]); g[i][j] = C(v[1], v[2]); g[j][i] = C(-v[1], v[2]); U = mm(U, g)
    return U
def jet_mul(A, B): return [mm(A[0], B[0]), ma(mm(A[0], B[1]), mm(A[1], B[0])), ma(mm(A[0], B[2]), mm(A[1], B[1]), mm(A[2], B[0]))]
def jet_tr(A): return [trn(x) for x in A]
def jet_sc(c, A): return [ms(c[0], A[0]), ma(ms(c[0], A[1]), ms(c[1], A[0])), ma(ms(c[0], A[2]), ms(c[1], A[1]), ms(c[2], A[0]))]
def algebra(n, rng, wrong=False):
    """Delta H = G - scalar, Delta U = -(n-1/n)U, and the gradient pairing, exactly."""
    U = rand_su(n, rng); Us = dag(U); I_ = ident(n); W = rand_su(n, rng)
    assert all(x.zero() for r in ma(mm(U, Us), ms(-1, I_)) for x in r)
    P = lambda M: ma(ms(Fr(1, 2), M), ms(Fr(-1, 2), dag(M)), ms((trn(M)-trn(dag(M)))*C(Fr(-1, 2)), I_))
    LH = ms(0, I_); LU = ms(0, I_); GP = ms(0, I_)
    x = Fr(n, 2*(n*n-4)) if n > 2 else None
    if wrong and n > 2: x = Fr(1, 2*n)
    KV = mm(W, U)                            # K_e V with V=U
    for T, nn in su_basis(n):
        T2 = mm(T, T)
        u = [U, mm(U, T), ms(Fr(1, 2), mm(U, T2))]; us = [Us, ms(-1, mm(T, Us)), ms(Fr(1, 2), mm(T2, Us))]
        if n == 2: H2 = ms(Fr(1, 4), jet_sc(jet_tr(u), u)[2])
        else: H2 = ms(Fr(1, 2), ma(ms(x, ma(jet_mul(u, u)[2], ms(-2, jet_sc(jet_tr(u), u)[2]))), ms(Fr(1, 2*n), jet_sc(jet_tr(us), u)[2])))
        LH = ma(LH, ms(Fr(2, nn), H2)); LU = ma(LU, ms(Fr(2, nn), u[2]))
        t = trn(mm(KV, T)).a*n; GP = ma(GP, ms(Fr(1, nn)*t, mm(U, T)))
    G = ms(-1, mm(P(U), U)); D = ma(LH, ms(-1, G)); s = trn(D)
    ok1 = all(z.zero() for r in ma(D, ms(s*C(-1), I_)) for z in r)
    ok2 = all(z.zero() for r in ma(LU, ms(n-Fr(1, n), U)) for z in r)
    ok3 = all(z.zero() for r in ma(GP, mm(U, P(KV))) for z in r)
    return ok1 and ok2 and ok3

# ---------------------------------------------------------------- random tests of the hull lemmas
def random_hull_test(rng, trials):
    """Random ring clusters: enclosed vertices against 2(L-1)^2, and every hull overlap gives an enclosed vertex."""
    rings = {j: boundary(faces(Xset(j))) for j in range(1, 6)}
    rot = lambda E: {tuple(sorted(((v[1], v[0]), (w[1], w[0])))) for v, w in E}
    worst = Fr(0); overlaps = 0
    def enclosed(E):                          # faces not reachable from outside without crossing E, and the strictly enclosed vertices
        xs = [v[0] for e in E for v in e]; ys = [v[1] for e in E for v in e]
        x0, x1, y0, y1 = min(xs)-1, max(xs)+1, min(ys)-1, max(ys)+1; st = [(x0, y0)]; out = {(x0, y0)}
        while st:
            a, b = st.pop()
            for nb, e in (((a+1, b), ((a+1, b), (a+1, b+1))), ((a-1, b), ((a, b), (a, b+1))), ((a, b+1), ((a, b+1), (a+1, b+1))), ((a, b-1), ((a, b), (a+1, b)))):
                if x0 <= nb[0] < x1 and y0 <= nb[1] < y1 and nb not in out and e not in E: out.add(nb); st.append(nb)
        F = {(a, b) for a in range(x0, x1) for b in range(y0, y1)}-out; V = {v for e in E for v in e}
        hullE = set(E) | {e for (a, b) in F for e in (((a, b), (a+1, b)), ((a, b+1), (a+1, b+1)), ((a, b), (a, b+1)), ((a+1, b), (a+1, b+1)))}
        inn = {(a, b) for (a, b) in F if all(f in F for f in ((a-1, b), (a, b-1), (a-1, b-1)))}
        return hullE, inn, V
    for _ in range(trials):
        m = rng.randint(2, 14); span = rng.randint(4, 22); mem = []
        for _ in range(m):
            j = rng.choice((1, 1, 2, 3, 4, 5)); E = rings[j]
            if rng.random() < .5: E = rot(E)
            h = rng.randint(0, 2); dx, dy = rng.randint(0, span), rng.randint(0, span)
            E = {((v[0]+dx, v[1]+dy), (w[0]+dx, w[1]+dy)) for v, w in E}; mem.append((j, h, E, {v for e in E for v in e}))
        comp = list(range(m))
        for i in range(m):
            for k in range(i):
                if abs(mem[i][1]-mem[k][1]) <= 1 and mem[i][3] & mem[k][3]:
                    a, b = comp[i], comp[k]; comp = [b if c == a else c for c in comp]
        data = {}
        for c in set(comp):
            idx = [i for i in range(m) if comp[i] == c]; L = sum(2*mem[i][0]-Fr(1, 2) for i in idx); tot = 0; lay = {}
            for P in range(4):
                E = set().union(*[mem[i][2] for i in idx if mem[i][1] in (P, P-1)])
                if E: lay[P] = enclosed(E); tot += len(lay[P][1])
            data[c] = lay; worst = max(worst, Fr(tot)/(2*(L-1)**2))
        cs = sorted(data)
        for x in range(len(cs)):
            for y in range(x):
                for P in set(data[cs[x]]) & set(data[cs[y]]):
                    A, B = data[cs[x]][P], data[cs[y]][P]
                    if A[0] & B[0]:
                        overlaps += 1
                        if not ((A[1] & B[2]) or (B[1] & A[2])): return False, worst, overlaps
    return worst <= 1, worst, overlaps

# ---------------------------------------------------------------- SU(2) exact comparison (floating point, consistency only)
def bessel_i(n, x):
    t = (x/2)**n/math.factorial(n); s = t; k = 1
    while t > 1e-300 and k < 200: t *= (x/2)**2/(k*(k+n)); s += t; k += 1
    return s
def su2_tests():
    """One vertical cube of SU(2): potential log Z(P,P') against the bound of the proof, and exact covariances in a tower."""
    N = 2; ok = True; mx = 0
    for b in (1e-3, 0.00177, 0.01, 0.03):
        s = N*b; a = [bessel_i(k, 2*s)-bessel_i(k+2, 2*s) for k in range(9)]      # exp(s Tr U)= sum a_k chi_k
        chi = lambda k, t: math.sin((k+1)*t)/math.sin(t) if abs(math.sin(t)) > 1e-12 else (k+1)*(1 if math.cos(t) > 0 or k % 2 == 0 else -1)
        L = lambda t, u: math.log(sum((a[k]/a[0])**4*chi(k, t)*chi(k, u)/(k+1)**4 for k in range(9)))
        v = [L(math.pi*i/12, math.pi*k/12) for i in range(13) for k in range(13)]; osc = max(v)-min(v)
        h = .5-4*b; bp = 4*b/3
        d3 = 48*bp**3+bp*(12*b*bp+12*b*b/h); bound = 2*math.pi*N*N*b*d3*2          # two links moved in the worst case, osc <= 2 sup
        mx = max(mx, osc/bound); ok &= osc <= bound
    mc = 0
    for s12 in (0., 1., 5., 30.):
        for b in (0.00177, 0.02, 0.1):
            s = N*b; Kc = 40
            a = [bessel_i(k, 2*s)-bessel_i(k+2, 2*s) for k in range(Kc)]; t = [(a[k]/a[0])**4/(k+1)**4 for k in range(Kc)]
            n = 400; th = [math.pi*(i+.5)/n for i in range(n)]; lw = [2*s12*math.cos(x) for x in th]; m0 = max(lw)
            w = [2/n*math.sin(x)**2*math.exp(y-m0) for x, y in zip(th, lw)]
            K12 = 12; ch = [[math.sin((k+1)*x)/math.sin(x) for x in th] for k in range(K12)]
            B0 = [[sum(wi*ch[i][q]*ch[k][q] for q, wi in enumerate(w)) for k in range(K12)] for i in range(K12)]
            B1 = [[sum(wi*2*math.cos(th[q])*ch[i][q]*ch[k][q] for q, wi in enumerate(w)) for k in range(K12)] for i in range(K12)]
            H = 6
            def chainv(ins):
                v = [1.0]+[0.0]*(K12-1)
                for lev in range(H+1):
                    B = B1 if lev in ins else B0; v = [sum(B[i][k]*v[k] for k in range(K12)) for i in range(K12)]
                    if lev < H: v = [t[i]*v[i] for i in range(K12)]
                return v[0]
            Z = chainv(())
            for lev in range(1, H+1):
                cov = chainv((0, lev))/Z-chainv((0,))*chainv((lev,))/Z/Z; mc = max(mc, abs(cov)*2**(lev/2)/N**2)
    return ok, mx, mc

def main():
    rng = random.Random(20261229); allok = True
    def claim(n, ok, txt):
        nonlocal allok; allok &= bool(ok); print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", txt), flush=True)
    # printed bounds of README, proof.md and result.json (tested digit by digit)
    HH = {2: Fr(17823, 10000), 3: Fr(32179, 10000), 4: Fr(32249, 10000)}; HV = Fr(4577, 10000); VVA = Fr(677, 10000); VVB = Fr(41166, 10000)
    assert max(HH.values()) <= 4 and HV <= 1 and VVA <= Fr(7, 100) and VVB <= Fr(42, 10) and Fr(7, 100)*4+Fr(42, 10) <= 16
    res = {N: chain(400, N) for N in (2, 3, 4)}
    ok = all(res.values()) and all(r['ok'] and r['hh'] <= up(HH[N]) for N, r in res.items())
    for N, r in res.items():
        print("  N%s%d: delta3/b^3 <= %s, eta_3 <= %s, a <= %s, M11 <= %s, M12 <= %s, M21 <= %s, hh <= %s, hv <= %s, vv <= %s + %s" % (
            ">=" if N == 4 else "=", N, show_up(up(r['d3']), 1), show_up(r['eta3'], 6), show_up(r['a'], 6), *(show_up(x) for x in r['M']), *(show_up(r[k]) for k in ('hh', 'hv', 'vv', 'cond'))))
    claim(1, ok, "constant chain for c=1/400: horizontal pairs, prefactor/N^2 <= 1.7823 (N=2), 3.2179 (N=3), 3.2249 (N>=4), all <= 4")
    ok = all(r['hv'] <= up(HV) and r['vv'] <= up(VVA) and r['cond'] <= up(VVB) for r in res.values())
    claim(2, ok, "constant chain for c=1/400: one vertical plaquette <= 0.4577 N^2, two vertical plaquettes <= 0.0677 N^2 + 4.1166")
    ok = all(algebra(n, rng) for n in (2, 3, 4, 5, 6) for _ in range(2))
    neg = not algebra(4, rng, wrong=True)
    claim(3, ok and neg, "exact test on random examples, N=2..6: Delta U = -(N-1/N)U, gradient pairing, Delta H = G - scalar (all N: written proof), wrong coefficient rejected: %s" % neg)
    ok = all(ring_ok(j) for j in range(1, 31)); okh, worst, ov = random_hull_test(rng, 1500)
    claim(4, ok and okh and ov > 50, "test on examples (general case: written proof): ring geometry j<=30 exact, 1500 random clusters: enclosed/(2(L-1)^2) max %.3f, %d hull overlaps all with an enclosed vertex" % (worst, ov))
    ok, mx, mc = su2_tests()
    claim(5, ok and mc <= 4, "SU(2) consistency (floating point): cube oscillation/bound max %.4f, tower |Cov|2^(d/2)/N^2 max %.1e" % (mx, mc))
    # (N^2/(400 sqrt N))^2 = N^3/160000 is increasing in N, so the value at N=2 is the minimum over N >= 2
    W2 = lambda N: Fr(N**3, 160000)
    earlier = [Fr(1, 500), Fr(2222, 10**6), Fr(1, 375), Fr(3083, 10**6), Fr(1, 260), Fr(1, 315)]   # explicit earlier values, see README
    ok = W2(2) >= Fr(707, 10**5)**2 and Fr(707, 10**5) > Fr(1, 250) and all(x < Fr(1, 250) for x in earlier)
    ok = ok and W2(3) >= Fr(1299, 10**5)**2 and W2(4) == Fr(2, 100)**2 and W2(5) >= Fr(279, 10**4)**2 and W2(100) == Fr(5, 2)**2
    claim(6, ok, "window in the variable N^2|beta|: N^(3/2)/400 >= 0.00707 for all N>=2, above 1/250, which is above every explicit earlier value in the README table")
    bad = chain(300, 3)
    print("NEGATIVE CONTROL: chain with c=1/300 at N=3 is %s" % ("rejected" if bad is None else "ACCEPTED (error)")); allok &= bad is None
    print("ALL PASS" if allok else "SOME CLAIM FAILED"); sys.exit(0 if allok else 1)
if __name__ == '__main__': main()
