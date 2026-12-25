#!/usr/bin/env python3
"""Exact checker: graph states that are projected fermionic Gaussian states.
Standard library only. Every step that belongs to the proof uses exact arithmetic in Q(i).
Run: python3 -I verify.py [--save DIR]    (DIR is created if it does not exist)
"""
import itertools, sys, time, random, json, os, cmath
from fractions import Fraction as F

# ---------------------------------------------------------------- Gaussian rationals
class G:
    __slots__ = ('r', 'i')
    def __init__(s, r=0, i=0): s.r = F(r); s.i = F(i)
    def __add__(s, o): o = g(o); return G(s.r + o.r, s.i + o.i)
    __radd__ = __add__
    def __neg__(s): return G(-s.r, -s.i)
    def __sub__(s, o): o = g(o); return G(s.r - o.r, s.i - o.i)
    def __rsub__(s, o): return g(o) - s
    def __mul__(s, o): o = g(o); return G(s.r*o.r - s.i*o.i, s.r*o.i + s.i*o.r)
    __rmul__ = __mul__
    def inv(s): n = s.r*s.r + s.i*s.i; return G(s.r/n, -s.i/n)
    def __truediv__(s, o): return s*g(o).inv()
    def __bool__(s): return s.r != 0 or s.i != 0
    def __eq__(s, o): o = g(o); return s.r == o.r and s.i == o.i
    def __hash__(s): return hash((s.r, s.i))
    def __repr__(s): return str(s.r) if s.i == 0 else '(%s%+gi)' % (s.r, float(s.i))
def g(o): return o if isinstance(o, G) else G(o)
ONE, ZERO = G(1), G(0)

# ---------------------------------------------------------------- sparse polynomials: {sorted tuple of variables: G}
def con(c): c = g(c); return {(): c} if c else {}
def var(v): return {(v,): ONE}
def padd(p, q, f=ONE):
    r = dict(p)
    for k, v in q.items():
        w = r.get(k, ZERO) + v*f
        if w: r[k] = w
        else: r.pop(k, None)
    return r
def pmul(p, q):
    r = {}
    for a, u in p.items():
        for b, v in q.items():
            k = tuple(sorted(a + b)); r[k] = r.get(k, ZERO) + u*v
    return {k: v for k, v in r.items() if v}
def scal(c, p): c = g(c); return {k: c*v for k, v in p.items()} if c else {}
def subst(p, v, e):
    r = {}
    for k, c in p.items():
        t = {tuple(x for x in k if x != v): c}
        for _ in range(k.count(v)): t = pmul(t, e)
        r = padd(r, t)
    return r
def mkey(k): return (len(k), k)

# ---------------------------------------------------------------- exact elimination
def rref(rows):
    """Reduced echelon form. rows: dicts column -> G. The pivot of a row is its largest column."""
    piv = {}
    for row in rows:
        row = dict(row)
        for c in [c for c in row if c in piv]: row = padd(row, piv[c], -row[c])
        if not row: continue
        c = max(row); row = scal(row[c].inv(), row)
        for p in piv:
            if c in piv[p]: piv[p] = padd(piv[p], row, -piv[p][c])
        piv[c] = row
    return piv
def reduce_polys(ps):
    return [{k[1]: v for k, v in q.items()}
            for q in rref([{mkey(k): v for k, v in p.items()} for p in ps if p]).values()]

# ---------------------------------------------------------------- univariate polynomials over Q(i) (coefficient lists, low first)
def utrim(p):
    while p and not p[-1]: p = p[:-1]
    return p
def udiv(p, q):
    p = list(p); out = [ZERO]*max(len(p) - len(q) + 1, 0)
    for k in range(len(p) - len(q), -1, -1):
        f = p[k + len(q) - 1]/q[-1]; out[k] = f
        for j, c in enumerate(q): p[k + j] = p[k + j] - f*c
    return out, utrim(p)
def ugcd(p, q):
    while q: p, q = q, udiv(p, q)[1]
    return p
def uroots(p):
    """All roots of p, which must split into linear factors over Q(i). Otherwise None. The result is certified by division."""
    p = utrim(list(p)); d = utrim([c*k for k, c in enumerate(p)][1:])
    p = udiv(p, ugcd(p, d))[0] if d else p            # squarefree part
    roots = []
    z = [cmath.rect(1 + max(abs(complex(c.r, c.i)/complex(p[-1].r, p[-1].i)) for c in p)*0.5, 0.4 + 2*cmath.pi*k/(len(p) - 1))
         for k in range(len(p) - 1)]
    cf = [complex(float(c.r), float(c.i)) for c in p]
    for _ in range(300):                               # Durand-Kerner, only used to guess
        for a in range(len(z)):
            v = 0
            for c in reversed(cf): v = v*z[a] + c
            w = cf[-1]
            for b in range(len(z)):
                if b != a: w *= z[a] - z[b]
            z[a] -= v/w if w else 1e-3
    for x in z:
        r = G(F(x.real).limit_denominator(1000), F(x.imag).limit_denominator(1000))
        q, rem = udiv(p, [-r, ONE])
        if rem: return None
        roots.append(r); p = q
    return roots if len(p) == 1 else None

# ---------------------------------------------------------------- complete solver for small zero-dimensional systems
class Unsolved(Exception): pass
def univariate_member(ps, vs, D):
    lead = {mkey(max(p, key=mkey)): {mkey(k): v for k, v in p.items()} for p in ps}
    for v in vs:
        rows = []
        for k in range(D + 1):
            col = mkey((v,)*k)
            nf = {col: ONE}
            if col in lead: nf = padd(nf, lead[col], -ONE)
            rows.append({**{(1, c): x for c, x in nf.items()}, (0, k): ONE})   # (0,k) tracks the power
        for row in rref(rows).values():
            if all(c[0] == 0 for c in row):
                return v, [row.get((0, k), ZERO) for k in range(D + 1)]
    return None
def solve(ps, vs, maxdeg=7):
    """All common zeros in C^vs of the polynomials ps, as dicts. Every zero is returned, because each step only replaces
    the system by members of the same ideal, by a linear substitution, or by the full list of roots of a univariate member."""
    vs = frozenset(vs); ps = reduce_polys(ps); D = max([len(k) for p in ps for k in p] + [1])
    while True:
        if any(set(p) == {()} for p in ps): return []
        if not vs: return [{}]
        if not ps: raise Unsolved('free variables %s' % sorted(vs))
        lin = next((p for p in ps if max(map(len, p)) == 1), None)
        if lin is not None:
            v = max(k for k in lin if k)[0]; c = lin[(v,)]
            e = {k: -x/c for k, x in lin.items() if k != (v,)}
            out = []
            for s in solve([subst(p, v, e) for p in ps if p is not lin], vs - {v}, maxdeg):
                val = ZERO
                for k, x in e.items(): val = val + (x*s[k[0]] if k else x)
                out.append({**s, v: val})
            return out
        u = univariate_member(ps, sorted(vs), D)
        if u is not None:
            v, co = u; roots = uroots(co)
            if roots is None: raise Unsolved('roots outside Q(i)')
            return [{**s, v: r} for r in roots for s in solve([subst(p, v, con(r)) for p in ps], vs - {v}, maxdeg)]
        new = reduce_polys(ps + [pmul(p, var(v)) for p in ps for v in vs if max(map(len, p)) < D])
        if len(new) == len(ps):
            D += 1
            if D > maxdeg: raise Unsolved('degree bound')
        ps = new

# ---------------------------------------------------------------- Pfaffians
def pfaffians(A, add, mul, one, zero):
    """memoised map: bitmask of modes -> Pfaffian of the principal submatrix"""
    memo = {0: one}
    def pf(m):
        if m in memo: return memo[m]
        i = (m & -m).bit_length() - 1; rest = m ^ (1 << i); r = zero; sg = 1; t = rest
        while t:
            k = (t & -t).bit_length() - 1; t &= t - 1
            if A[i][k]:
                x = pf(rest ^ (1 << k))
                if x: r = add(r, mul(A[i][k], x), sg)
            sg = -sg
        memo[m] = r; return r
    return pf
def pf_num(A): return pfaffians(A, lambda r, x, s: r + x if s > 0 else r - x, lambda a, b: a*b, ONE, ZERO)
def pf_pol(A): return pfaffians(A, lambda r, x, s: padd(r, x, g(s)), pmul, con(1), {})
def mask(S): return sum(3 << (2*i) for i in S)
def subsets(n, lo=1): return [S for k in range(lo, n + 1) for S in itertools.combinations(range(n), k)]
def ecount(S, E): return sum(1 for p in itertools.combinations(S, 2) if p in E)
def is_solution(A, E, n):
    pf = pf_num(A)
    return (all(A[i][j] == -A[j][i] for i in range(2*n) for j in range(2*n))
            and all(pf(mask(S)) == (-1)**ecount(S, E) for S in subsets(n)))
def cyc(n): return {(i, i + 1) for i in range(n - 1)} | {(0, n - 1)}
C5 = cyc(5)

# ---------------------------------------------------------------- Lemma 5: all solutions for the 5-cycle (sites 0..4)
def mat(a, b, c, d): return [[a, b], [c, d]]
def tr2(M): return [[M[0][0], M[1][0]], [M[0][1], M[1][1]]]
def left_families(p, q):
    """(name, a, b, x, y, z, extra) with b = 1, parameter p (q = 1/p in B2b). M(a,b) is [[a,b],[0,0]] (A) or [[a,0],[b,0]] (B)."""
    P, Q = var(p), var(q); o, z0 = con(1), {}
    half = F(1, 2)
    return [('A1', con(2), o, z0, P, z0, []),
            ('A2a', z0, o, o, P, z0, []),
            ('A2b', scal(2, padd(o, P, -ONE)), o, P, con(-half), scal(-2, padd(P, pmul(P, P), -ONE)), []),
            ('B1', con(2), o, z0, z0, P, []),
            ('B2a', z0, o, o, z0, P, []),
            ('B2b', padd(o, Q), o, scal(half, padd(o, P, -ONE)), scal(half, padd(P, Q, -ONE)), scal(-half, P),
             [padd(pmul(P, Q), con(-1))])]
def zero_families(p):
    P = var(p); z0 = {}
    return [('Z1', con(2), z0, z0, P, z0, []), ('Z2', con(2), z0, z0, z0, P, [])]
def half_mats(f):
    n, a, b, x, y, z, ex = f
    M = mat(a, b, {}, {}) if n[0] in 'AZ' else mat(a, {}, b, {})
    return M, mat(x, y, z, padd(con(1), x, -ONE)), ex
def c5_matrix(M41, P13, M52, P35):
    """polynomial 10 x 10 matrix, sites 1..5 of the text are 0..4. H = q_51 has entries h0..h3."""
    p, m = con(G(1, 1)), con(G(1, -1)); z0 = {}
    dp, dm = mat(p, z0, z0, m), mat(m, z0, z0, p)
    mul = lambda X, Y: [[padd(pmul(X[i][0], Y[0][j]), pmul(X[i][1], Y[1][j])) for j in (0, 1)] for i in (0, 1)]
    two = lambda X: [[scal(2, e) for e in r] for r in X]
    q = {(0, 1): dp, (1, 2): dm, (2, 3): dp, (3, 4): dm, (4, 0): mat(var('h0'), var('h1'), var('h2'), var('h3')),
         (0, 2): two(P13), (2, 4): two(P35), (1, 3): mat(z0, z0, z0, con(2)), (3, 0): mul(dm, M41), (4, 1): mul(M52, dp)}
    A = [[{} for _ in range(10)] for _ in range(10)]
    for i in range(5): A[2*i][2*i + 1] = con(1); A[2*i + 1][2*i] = con(-1)
    for (i, j), a in q.items():                       # block A_ij = q_ij J, J = [[0,1],[-1,0]]
        for r in (0, 1):
            for c, e in ((0, scal(-1, a[r][1])), (1, a[r][0])):
                A[2*i + r][2*j + c] = e; A[2*j + c][2*i + r] = scal(-1, e)
    return A
def c5_cases():
    L, L0 = left_families('p', 'pp'), zero_families('p')
    R, R0 = left_families('r', 'rr'), zero_families('r')
    d, e = var('d'), var('dd')
    out = []
    for l in L + L0:
        for r in R + R0:
            M, P, ex = half_mats(l); N, Q, ey = half_mats(r); N, Q = tr2(N), tr2(Q)   # right half: transpose
            eq = ex + ey
            if l in L and r in R:                       # torus gauge used on the left, free scale d on the right
                N = mat(N[0][0], pmul(N[0][1], d), pmul(N[1][0], e), N[1][1])
                Q = mat(Q[0][0], pmul(Q[0][1], d), pmul(Q[1][0], e), Q[1][1])
                eq = eq + [padd(pmul(d, e), con(-1))]
            out.append((l[0] + '/' + r[0], M, P, N, Q, eq))
    return out
def c5_solve(case):
    name, M, P, N, Q, eq = case
    A = c5_matrix(M, P, N, Q); pf = pf_pol(A)
    eq = eq + [padd(pf(mask(S)), con(-(-1)**ecount(S, C5))) for S in subsets(5)]
    eq = [e for e in eq if e]
    vs = {v for e in eq for k in e for v in k} | {v for r in A for e in r for k in e for v in k}
    sols = []
    for s in solve(eq, vs):
        B = [[sum((c*prod(s[v] for v in k) for k, c in e.items()), ZERO) for e in r] for r in A]
        sols.append(B)
    return name, sols
def prod(it):
    r = ONE
    for x in it: r = r*x
    return r

# ---------------------------------------------------------------- Lemma 6: adding one site
def linear_system(A, E, n, nb):
    """Rows of the linear equations for W_ab (a<b). Column () is the constant."""
    pf = pf_num(A); rows = []
    for S in subsets(n):
        m = mask(S); ms = [x for i in S for x in (2*i, 2*i + 1)]; row = {}
        for p, q in itertools.combinations(range(len(ms)), 2):
            v = pf(m ^ (1 << ms[p]) ^ (1 << ms[q]))
            if v: row[(ms[p], ms[q])] = v if (q - p) % 2 else -v
        e = (-1)**ecount(S, E); c = e*(-1)**sum(1 for i in S if i in nb) - e
        if c: row[()] = G(c)
        rows.append(row)
    return rows
def extend(args):
    A, E, n, nb = args; N = 2*n
    piv = rref(linear_system(A, E, n, nb))
    if () in piv: return 'linear', []
    free = {}
    pairs = list(itertools.combinations(range(N), 2))
    for c in pairs:
        if c not in piv: free[c] = len(free)
    W = {c: ({(free[c],): ONE} if c in free else {(() if k == () else (free[k],)): -v for k, v in piv[c].items() if k != c}) for c in pairs}
    qs = []
    for a, b, c, d in itertools.combinations(range(N), 4):
        q = padd(padd(pmul(W[a, b], W[c, d]), pmul(W[a, c], W[b, d]), -ONE), pmul(W[a, d], W[b, c]))
        if q: qs.append(q)
    out = []
    for s in solve(qs, range(len(free))):
        w = [[ZERO]*N for _ in range(N)]
        for (a, b), p in W.items():
            v = sum((c*prod(s[x] for x in k) for k, c in p.items()), ZERO); w[a][b] = v; w[b][a] = -v
        a, b = next((a, b) for a in range(N) for b in range(N) if w[a][b])
        x = [w[c][b]/w[a][b] for c in range(N)]; y = [w[a][c] for c in range(N)]
        B = [r[:] + [-x[c], -y[c]] for c, r in enumerate(A)] + [x + [ZERO, ONE], y + [-ONE, ZERO]]
        out.append(B)
    return ('none' if not out else 'extended'), out

def trace_identities():
    """Pf of 2, 3 and 4 generic sites as polynomials in the entries of q_ij (formulas (T2), (T3), (T4) of the proof)"""
    n = 4; q = {}
    for i, j in itertools.combinations(range(n), 2):
        q[i, j] = [[var((i, j, r, c)) for c in (0, 1)] for r in (0, 1)]; a = q[i, j]
        q[j, i] = [[a[1][1], scal(-1, a[0][1])], [scal(-1, a[1][0]), a[0][0]]]
    A = [[{} for _ in range(2*n)] for _ in range(2*n)]
    for i in range(n):
        A[2*i][2*i + 1] = con(1); A[2*i + 1][2*i] = con(-1)
        for j in range(n):
            if i != j:
                for r in (0, 1): A[2*i + r][2*j] = scal(-1, q[i, j][r][1]); A[2*i + r][2*j + 1] = q[i, j][r][0]
    def tr(*c):
        M = None
        for i, j in zip(c, c[1:] + c[:1]):
            M = q[i, j] if M is None else [[padd(pmul(M[r][0], q[i, j][0][k]), pmul(M[r][1], q[i, j][1][k])) for k in (0, 1)] for r in (0, 1)]
        return padd(M[0][0], M[1][1])
    det = lambda i, j: padd(pmul(q[i, j][0][0], q[i, j][1][1]), pmul(q[i, j][0][1], q[i, j][1][0]), -ONE)
    pf = pf_pol(A); ok = all(A[i][j] == scal(-1, A[j][i]) for i in range(2*n) for j in range(2*n))
    for S in subsets(n, 2):
        t = con(1)
        for i, j in itertools.combinations(S, 2): t = padd(t, det(i, j), -ONE)
        for T in itertools.combinations(S, 3): t = padd(t, tr(*T))
        if len(S) == 4:
            for (a, b), (c, d) in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))): t = padd(t, pmul(det(a, b), det(c, d)))
            for c in ((0, 1, 2, 3), (0, 1, 3, 2), (0, 2, 1, 3)): t = padd(t, tr(*c), -ONE)
        ok &= t == pf(mask(S))
    return ok

def farkas(rows):
    """lambda with sum lambda_k (linear part of row k) = 0 and sum lambda_k (constant of row k) = 1, checked explicitly"""
    tr = [{**{(1,) + c if c else (0,): v for c, v in r.items()}, (-1, k): ONE} for k, r in enumerate(rows)]
    for c, row in rref(tr).items():
        if c == (0,):
            lam = {k[1]: v for k, v in row.items() if k[0] == -1}
            tot = {}
            for k, v in lam.items(): tot = padd(tot, rows[k], v)
            if tot == {(): ONE}: return lam
    return None

# ---------------------------------------------------------------- graphs
def graph(steps):
    E = set(C5); n = 5
    for nb in steps: E |= {(i, n) for i in nb}; n += 1
    return n, E
def local_complement(E, v, n):
    N = [u for u in range(n) if (min(u, v), max(u, v)) in E]
    return E ^ {p for p in itertools.combinations(N, 2)}
def wheel(k): return {(i, i + 1) for i in range(k - 1)} | {(0, k - 1)} | {(i, k) for i in range(k)}
OBSTRUCTIONS = {
    'W5': ([(0, 1, 2, 3, 4)], (), (0, 1, 2, 3, 4, 5), wheel(5)),
    'BW3': ([(0, 1), (0, 1, 3)], (5,), (0, 4, 3, 2, 1, 5, 6), cyc(6) | {(0, 6), (2, 6), (4, 6)}),
    'W7': ([(0, 1), (0, 1, 2), (0, 1, 3, 4, 5)], (4, 5, 6), (1, 5, 7, 4, 3, 2, 6, 0), wheel(7))}

def gauge_invariants(A):
    """exact traces of q_ij q_jk ... along all 4-cycles and 5-cycles of sites. They do not change under q_ij -> g_i q_ij g_j^(-1)."""
    n = len(A)//2
    q = {(i, j): [[A[2*i + r][2*j + 1], -A[2*i + r][2*j]] for r in (0, 1)] for i in range(n) for j in range(n) if i != j}
    mul = lambda X, Y: [[X[r][0]*Y[0][c] + X[r][1]*Y[1][c] for c in (0, 1)] for r in (0, 1)]
    out = []
    for k in (4, 5):
        for T in itertools.combinations(range(n), k):
            for p in itertools.permutations(T[1:]):
                if p[0] > p[-1]: continue
                c = (T[0],) + p; M = q[c[0], c[1]]
                for a, b in zip(c[1:], c[2:] + c[:1]): M = mul(M, q[a, b])
                out.append(M[0][0] + M[1][1])
    return tuple(out)
def inequivalent(L): return len({gauge_invariants(A) for A in L}) == len(L)

# ---------------------------------------------------------------- the dictionary, exactly in Fock space
def fock_check(n, rng):
    N = 2*n
    def cre(k, s): return {m | 1 << k: v*(-1)**bin(m & ((1 << k) - 1)).count('1') for m, v in s.items() if not m >> k & 1}
    def ann(k, s): return {m ^ 1 << k: v*(-1)**bin(m & ((1 << k) - 1)).count('1') for m, v in s.items() if m >> k & 1}
    I_ = G(0, 1)
    def c(j, a, s):                                     # a = 1..4, a-mode 2j, b-mode 2j+1
        k = 2*j + (a > 2); p, q = cre(k, s), ann(k, s)
        return padd(q, p) if a in (1, 3) else padd(scal(-I_, q), scal(I_, p))
    ok = True
    # Majorana relations on every basis state
    ops = [(j, a) for j in range(n) for a in (1, 2, 3, 4)]
    for m in range(1 << N):
        e = {m: ONE}
        for u, v in itertools.combinations_with_replacement(ops, 2):
            ok &= padd(c(*u, c(*v, e)), c(*v, c(*u, e))) == ({m: G(2)} if u == v else {})
    A = [[ZERO]*N for _ in range(N)]
    for i, j in itertools.combinations(range(N), 2):
        A[i][j] = G(rng.randint(-3, 3), rng.randint(-3, 3)); A[j][i] = -A[i][j]
    def B(s):
        r = {}
        for i, j in itertools.combinations(range(N), 2): r = padd(r, cre(i, cre(j, s)), A[i][j])
        return r
    psi = {0: ONE}; t = {0: ONE}
    for k in range(1, n + 1): t = scal(F(1, k), B(t)); psi = padd(psi, t)
    for j in range(n):                                  # project on D_j = -c1 c2 c3 c4 = +1
        D = scal(-1, c(j, 1, c(j, 2, c(j, 3, c(j, 4, psi))))); psi = scal(F(1, 2), padd(psi, D))
    pf = pf_num(A)
    def basis(S):
        s = {0: ONE}
        for j in reversed(S): s = cre(2*j, cre(2*j + 1, s))
        return s
    tot = {}
    for S in subsets(n, 0):
        s = basis(S); tot = padd(tot, s, pf(mask(S)))
        for j in range(n):
            T = tuple(sorted(set(S) ^ {j})); z = -1 if j in S else 1
            ok &= scal(-I_, c(j, 1, c(j, 4, s))) == basis(T)                       # X
            ok &= scal(-I_, c(j, 2, c(j, 4, s))) == scal(I_*z, basis(T))           # Y
            ok &= scal(-I_, c(j, 3, c(j, 4, s))) == scal(z, s)                     # Z
    return ok and tot == psi

# ---------------------------------------------------------------- one-qubit operators on a projected Gaussian state
def upper(A, v, beta):
    """matrix A' = (1 - A K)^(-1) A of (1 + beta |0><1|)_v applied to the state, and the scalar 1 + beta A_vv"""
    N = len(A); a, b = 2*v, 2*v + 1
    rows = [{**{(0, j): A[i][j] for j in range(N) if A[i][j]}} for i in range(N)]
    for i in range(N):
        left = {(1, i): ONE}
        left = padd(left, {(1, b): A[i][a]*beta} if A[i][a] else {}, -ONE)
        left = padd(left, {(1, a): -A[i][b]*beta} if A[i][b] else {}, -ONE)
        rows[i].update(left)
    piv = rref(rows)
    return [[piv[(1, i)].get((0, j), ZERO) for j in range(N)] for i in range(N)], 1 + beta*A[a][b]
def kraus_check(n, rng):
    N = 2*n; r = lambda: G(rng.randint(-3, 3), rng.randint(-3, 3))
    A = [[ZERO]*N for _ in range(N)]
    for i, j in itertools.combinations(range(N), 2): A[i][j] = r(); A[j][i] = -A[i][j]
    v = rng.randrange(n); beta = r()
    if not 1 + beta*A[2*v][2*v + 1]: return True
    A2, c = upper(A, v, beta); p, p2 = pf_num(A), pf_num(A2)
    return all(c*p2(mask(S)) == p(mask(S)) + (beta*p(mask(tuple(sorted(S + (v,))))) if v not in S else 0) for S in subsets(n, 0))

# ---------------------------------------------------------------- main
def dump(A): return [[str(x.r) + ',' + str(x.i) for x in r] for r in A]
def main():
    t0 = time.time(); ok = {}; notes = {}; rng = random.Random(20261225)
    save = sys.argv[sys.argv.index('--save') + 1] if '--save' in sys.argv else None
    # 1 dictionary, one-site operators, graph identifications
    a = all(fock_check(n, rng) for n in (1, 2, 3)); b = all(kraus_check(n, rng) for n in (2, 3, 4) for _ in range(5))
    c = True
    for name, (steps, lcs, iso, T) in OBSTRUCTIONS.items():
        n, E = graph(steps)
        for v in lcs: E = local_complement(E, v, n)
        c &= E == {tuple(sorted((iso[i], iso[j]))) for i, j in T} and sorted(iso) == list(range(n))
    ok[1] = a and b and c
    notes[1] = 'Fock space dictionary %s, one-qubit operators %s, local equivalence to W5, BW3, W7 %s' % (a, b, c)
    # 2 five-cycle
    cases = c5_cases(); L = []
    for k in cases:
        _, s = c5_solve(k); L += s                       # raises Unsolved if a case is not completely solved
    L = [list(map(list, A)) for A in {tuple(map(tuple, A)) for A in L}]; L.sort(key=repr)
    tid = trace_identities()
    ineq = inequivalent(L)
    ok[2] = tid and ineq and len(cases) == 64 and len(L) == 97 and all(is_solution(A, C5, 5) for A in L)
    notes[2] = 'C5: trace identities %s, %d cases solved completely, %d solutions, all over Q(i), all verified, pairwise gauge-inequivalent %s' % (tid, len(cases), len(L), ineq)
    # 3-5 obstructions
    cache = {(): L}; data = {'C5': [dump(A) for A in L]}
    for num, name in ((3, 'W5'), (4, 'BW3'), (5, 'W7')):
        steps = OBSTRUCTIONS[name][0]; good = True; msg = []
        for k in range(len(steps) - 1):
            key = tuple(steps[:k + 1])
            if key not in cache:
                n, E = graph(steps[:k]); n2, E2 = graph(key); out = []
                for A in cache[tuple(steps[:k])]:
                    st, B = extend((A, E, n, set(steps[k]))); out += B
                good &= all(is_solution(B, E2, n2) for B in out) and inequivalent(out)
                cache[key] = out; data['C5+' + '+'.join(map(str, key))] = [dump(B) for B in out]
            msg.append('%d pairwise gauge-inequivalent solutions on %d sites' % (len(cache[key]), 5 + k + 1))
        n, E = graph(steps[:-1]); cert = []
        for A in cache[tuple(steps[:-1])]:
            lam = farkas(linear_system(A, E, n, set(steps[-1]))); good &= lam is not None
            cert.append(None if lam is None else {str(k): str(v.r) + ',' + str(v.i) for k, v in lam.items()})
        good &= len(cert) > 0
        msg.append('last site: linear system inconsistent in %d of %d cases' % (sum(x is not None for x in cert), len(cert)))
        data['certificate ' + name] = cert; ok[num] = good; notes[num] = name + ' excluded. ' + ', '.join(msg)
    # controls
    A = [r[:] for r in L[0]]; A[0][3] = A[0][3] + 1; A[3][0] = A[3][0] - 1
    neg1 = not is_solution(A, C5, 5)
    neg2 = not is_solution(L[0], C5 ^ {(0, 2)}, 5)
    pos = all(farkas(linear_system(A, C5, 5, {0, 1, 2})) is None for A in L[:20])
    for k in sorted(ok): print('CLAIM %d: %s  %s' % (k, 'PASS' if ok[k] else 'FAIL', notes[k]))
    print('CONTROL negative (changed entry, changed edge must fail): %s' % ('PASS' if neg1 and neg2 else 'FAIL'))
    print('CONTROL positive (C5 plus a site joined to 0,1,2 is a circle graph, linear system must be consistent): %s' % ('PASS' if pos else 'FAIL'))
    if save:
        os.makedirs(save, exist_ok=True)
        with open(os.path.join(save, 'certificates.json'), 'w') as f: json.dump(data, f, separators=(',', ':'))
    print('time %.0f s' % (time.time() - t0), file=sys.stderr)
    sys.exit(0 if all(ok.values()) and neg1 and neg2 and pos else 1)
if __name__ == '__main__': main()
