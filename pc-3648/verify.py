#!/usr/bin/env python3
"""Checks for the dihedral commutant theorem and its form factor corollary.  Run: python3 -I verify.py   (numpy only)

Exact integer arithmetic or ranks modulo the prime P.  A rank modulo P never exceeds the rank over Q, so
 * full rank modulo P proves full rank over Q,
 * a nullity modulo P is an upper bound for the true nullity (lower bounds come from explicit elements).
Sites 0..2t-1.  A configuration is a bit mask X of occupied sites (spin up).  Bonds of type c: {j,j+1}, j = c mod 2.
S+-: raise/lower.  H_c: hop to the empty partner.  N_c: number of full bonds.  Q_c: fill the empty partner.
E_c = H_c - 4 N_c stands for the traceless pair sum 2ZZ-XX-YY (up to a function of the particle number)."""
import sys, itertools, time
import numpy as np
P = 1000000009          # prime, = 1 mod 4
rng = np.random.default_rng(20261225)
FAIL = []
def report(k, ok, text):
    print(f"CLAIM {k}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)
    if not ok: FAIL.append(k)

# ---------- basic combinatorics ----------
def part(n, c, i): return (i+1) % n if i % 2 == c else (i-1) % n
def pc(x): return bin(x).count('1')
def perm(n, f, X): return sum(1 << f(i) for i in range(n) if X >> i & 1)
def Nfull(n, c, X): return sum(1 for i in range(c, n, 2) if X >> i & 1 and X >> ((i+1) % n) & 1)
def act(n, op, X):
    """list of (Y, coefficient) for op|X>"""
    k, c = op[0], (int(op[1:]) if op[1:] else 0)
    occ = [i for i in range(n) if X >> i & 1]
    if k == '+': return [(X | 1 << j, 1) for j in range(n) if not X >> j & 1]
    if k == '-': return [(X ^ 1 << j, 1) for j in occ]
    if k == 'N': return [(X, Nfull(n, c, X))]
    free = [(i, part(n, c, i)) for i in occ if not X >> part(n, c, i) & 1]
    if k == 'Q': return [(X | 1 << j, 1) for i, j in free]
    h = [(X ^ 1 << i ^ 1 << j, 1) for i, j in free]
    if k == 'H': return h
    if k == 'E': return h + [(X, -4*Nfull(n, c, X))]
    raise ValueError(op)
def sectors(n):
    S = [[] for _ in range(n+1)]
    for x in range(1 << n): S[pc(x)].append(x)
    return S, [{x: k for k, x in enumerate(s)} for s in S]
def matrix(n, op, m, S, I):
    """matrix of op from sector m, returned as (target sector, integer matrix)"""
    d = {'+': 1, 'Q': 1, '-': -1}.get(op[0], 0)
    if not 0 <= m+d <= n: return m+d, None
    M = np.zeros((len(S[m+d]), len(S[m])), dtype=np.int64)
    for a, X in enumerate(S[m]):
        for Y, c in act(n, op, X): M[I[m+d][Y], a] += c
    return m+d, M

# ---------- linear algebra modulo P ----------
def mulmod(A, B):
    A = A % P; B = B % P; r = np.zeros((A.shape[0], B.shape[1]), dtype=np.int64)
    for s in (20, 10, 0):
        d = (A >> s) & 1023
        r = (r*1024 + np.rint(d.astype(float) @ B.astype(float)).astype(np.int64) % P) % P
    return r                # every float product sum is below 1024*P*size < 2^53 for size < 8000
class Span:
    """row space modulo P in reduced echelon form"""
    def __init__(s, n): s.n = n; s.B = np.zeros((0, n), dtype=np.int64); s.piv = []
    def add(s, V):
        V = V % P; out = []
        if s.piv: V = (V - mulmod(V[:, s.piv], s.B)) % P
        r = 0
        for c in range(s.n):
            if r == len(V): break
            nz = np.nonzero(V[r:, c])[0]
            if not len(nz): continue
            q = r + nz[0]; V[[r, q]] = V[[q, r]]
            V[r] = V[r]*pow(int(V[r, c]), P-2, P) % P
            o = np.nonzero(V[:, c])[0]; o = o[o != r]
            V[o] = (V[o] - V[o, c][:, None]*V[r][None, :]) % P
            out.append(c); r += 1
        V = V[:r]
        if r:
            if s.piv: s.B = (s.B - mulmod(s.B[:, out], V)) % P
            s.B = np.vstack([s.B, V]); s.piv += out
        return V
def rank(M): return len(Span(M.shape[1]).add(M))

def cyclic_defect(t, ops):
    """codimension of span(words in ops applied to one-particle states), per sector"""
    n = 2*t; S, I = sectors(n); sp = [Span(len(s)) for s in S]
    todo = [(1, sp[1].add(np.eye(n, dtype=np.int64)))]; cache = {}
    while todo:
        m, V = todo.pop(0)
        if not len(V): continue
        for op in ops:
            if (op, m) not in cache: cache[op, m] = matrix(n, op, m, S, I)
            k, M = cache[op, m]
            if M is None or len(sp[k].piv) == len(S[k]): continue
            todo.append((k, sp[k].add(mulmod(V, M.T))))
    return [len(S[m]) - len(sp[m].piv) for m in range(n+1)], sp, S

def commutant_nullity(t, ops, extra=None):
    """dim {A : [A, op] = 0 for all ops, A preserves particle number} modulo P.  extra: list of (L,R) sector maps with L A = A R."""
    n = 2*t; S, I = sectors(n); off = [0]
    for s in S: off.append(off[-1] + len(s)**2)
    sp = Span(off[-1])
    def eqs(k, m, L, R, tw=None):       # L A_m - A_k R = 0, L,R : sector m -> k
        a, b = len(S[k]), len(S[m])
        E = np.zeros((a*b, off[-1]), dtype=np.int64)
        for x in range(a):
            for y in range(b):
                E[x*b+y, off[m] + np.arange(b)*b + y] += L[x]
                E[x*b+y, off[k] + x*a + np.arange(a)] -= R[:, y]
        sp.add(E)
    for op in ops:
        for m in range(n+1):
            k, M = matrix(n, op, m, S, I)
            if M is not None: eqs(k, m, M, M)
    for f in (extra or []):
        for m in range(n+1):
            k, M = f(m, S, I)
            if M is not None: eqs(k, m, M, M)
    return off[-1] - len(sp.piv)

def dihedral(t):
    n = 2*t
    return [lambda j, s=s: (j+2*s) % n for s in range(t)] + [lambda j, s=s: (-1-j-2*s) % n for s in range(t)]
def dihedral_ok(t, ops):
    """the 2t permutations are simply transitive on sites and commute with every generator"""
    n = 2*t; G = dihedral(t); ok = sorted(g(0) for g in G) == list(range(n))
    for g in G:
        for op in ops:
            for X in range(1 << n):
                a = sorted((perm(n, g, Y), c) for Y, c in act(n, op, X)); b = sorted(act(n, op, perm(n, g, X)))
                ok &= a == b
    return ok

FULL = ['+', '-', 'H0', 'H1', 'N0', 'N1']          # generators of K  (all symmetrized pair sums)
RED = ['+', '-', 'E0', 'E1']                       # generators of K0 (traceless pair sums only)

# ---------- claim 1 ----------
SIG = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)]    # occupied = up
def raw_sums(t):
    """M_a and G_{ab,c} as matrices with exact Gaussian integer entries.  Basis index: site 0 is the leading tensor factor, up = 0."""
    n = 2*t
    def prod(ops):
        M = np.eye(1, dtype=complex)
        for k in range(n):
            f = np.eye(2, dtype=complex)
            for i, a in ops:
                if i == k: f = f @ SIG[a]
            M = np.kron(M, f)
        return M
    Ma = [sum(prod([(i, a)]) for i in range(n)) for a in range(3)]
    G = {(a, b, c): sum(prod([(i, a), ((i+1) % n, b)]) + prod([(i, b), ((i+1) % n, a)]) for i in range(c, n, 2))
         for a in range(3) for b in range(a, 3) for c in (0, 1)}
    return Ma, G
def raw_check(t):
    """identities of Lemma 1 between the raw Pauli sums and S+-, Q_c, H_c, N_c, entry by entry"""
    n = 2*t; N = 1 << n; Ma, G = raw_sums(t)
    idx = lambda X: sum((0 if X >> i & 1 else 1) << (n-1-i) for i in range(n))
    def mat(op):
        M = np.zeros((N, N), dtype=complex)
        for X in range(N):
            for Y, c in act(n, op, X): M[idx(Y), idx(X)] += c
        return M
    m = np.zeros((N, N), dtype=complex); one = np.eye(N)
    for X in range(N): m[idx(X), idx(X)] = pc(X)
    eq = np.array_equal
    ok = eq(Ma[0] + 1j*Ma[1], 2*mat('+')) and eq(Ma[0] - 1j*Ma[1], 2*mat('-')) and eq(Ma[2], 2*m - 2*t*one)
    for c in (0, 1):
        H, Nc = mat(f'H{c}'), mat(f'N{c}'); g = lambda a, b: G[min(a, b), max(a, b), c]
        ok &= eq(g(0, 0) + g(1, 1), 4*H) and eq(g(2, 2), 2*(4*Nc - 2*m + t*one)) and eq(4*mat(f'Q{c}'), 2*mat('+') + g(2, 0) + 1j*g(2, 1))
        ok &= eq(2*g(2, 2) - g(0, 0) - g(1, 1), 2*(8*Nc - 4*m + 2*t*one - 2*H))
    return ok
def raw_nullity(t):
    """dim of the commutant of the raw Pauli sums in all 4^(2t) matrix entries, i mapped to a square root of -1 modulo P"""
    Ma, G = raw_sums(t); N = 4**t; im = root_minus_one(); sp = Span(N*N); one = np.eye(N, dtype=np.int64)
    for g in Ma + list(G.values()):
        g = (g.real.astype(np.int64) + g.imag.astype(np.int64)*im) % P
        sp.add(np.kron(g, one) - np.kron(one, g.T))
    return N*N - len(sp.piv)
def root_minus_one():
    im = next(pow(g, (P-1)//4, P) for g in range(2, 50) if pow(g, (P-1)//2, P) == P-1); assert im*im % P == P-1
    return im
def claim1():
    t0 = time.time(); ok = True; info = []
    for t in range(1, 7):
        d, _, _ = cyclic_defect(t, FULL); ok &= sum(d) == 0
        if t <= 4: ok &= dihedral_ok(t, FULL)
    nul = [commutant_nullity(t, FULL) for t in (1, 2, 3)]; ok &= nul == [2, 4, 6]
    raw = all(raw_check(t) for t in (1, 2, 3)); rn = [raw_nullity(t) for t in (1, 2)]; ok &= raw and rn == [2, 4]
    ctrl = commutant_nullity(2, ['+', '-', 'H0', 'N0'])          # one bond type removed: larger commutant
    ok &= ctrl > 4
    report(1, ok, f"commutant of the symmetrized pair sums = span D_t, dimension 2t. K V1 is everything for t=1..6, direct nullity t=1..3: {nul}. "
           f"Raw Pauli sums: identities of Lemma 1 hold for t=1..3: {raw}, nullity t=1,2: {rn}. "
           f"Control: without type-1 bonds the nullity at t=2 is {ctrl} > 4. [{time.time()-t0:.0f}s]")

# ---------- claim 2: replay of the arc induction with the operators the proof allows ----------
def replay(t, M):
    """returns True if the listed deductions reach every configuration with 1 <= particles <= M"""
    n = 2*t; known = {1 << i for i in range(n)}
    string = lambda i, s: sum(1 << ((i+k) % n) for k, b in enumerate(s) if b)
    def app(op, v):
        o = {}
        for X, c in v.items():
            for Y, d in act(n, op, X): o[Y] = o.get(Y, 0) + c*d
        return {X: c for X, c in o.items() if c}
    red = lambda v: {X: c for X, c in v.items() if X not in known}
    def split(v, c): 
        o = {}
        for X, a in v.items(): o.setdefault(Nfull(n, c, X), {})[X] = a
        return o
    def one(v, T):
        v = red(v)
        if T in known: return
        assert set(v) == {T}, (t, bin(T), v); known.add(T)
    for l in range(2, n+1):
        Z = [z for z in itertools.product((0, 1), repeat=l-2) if sum(z)+2 <= M]
        if l % 2 == 0:
            for i in range(n):
                for z in Z:                                              # step 1
                    s = (1,)+z+(1,); c = (i+l-2) % 2
                    src = string(i, s[:-1]) if s[-2] else string(i, s[:-2]+(1,))
                    assert src in known; one(app(('Q' if s[-2] else 'H')+str(c), {src: 1}), string(i, s))
            continue
        r = l-2; rel = {}
        for i in range(n):                                               # step 2
            for z in Z:
                y, c = z[:-1], z[-1]; A, B = string(i, (1,)+z+(1,)), string(i-1, (1, c)+y+(1,)); b = (i-1) % 2
                src = string(i, (1,)+y+(1,)); assert src in known and A != B
                assert red(app(('Q' if c else 'H')+str(b), {src: 1})) == red({A: 1, B: 1}); rel[i, z] = (A, B, b)
        def spread():
            go = True
            while go:
                go = False
                for A, B, _ in rel.values():
                    if (A in known) != (B in known): known.update((A, B)); go = True
        if r == 1:                                                       # step 7
            if t <= 3:
                v = {}
                for i in range(n):
                    for Y, _ in act(n, '+', 1 << i): v[Y] = v.get(Y, 0) + (-1)**i
                v = {X: c for X, c in v.items() if c}; E = {string(i, (1, 0, 1)): (-1)**i for i in range(n)}
                assert set(v) == set(E) and all(v[X] == 2*E[X] for X in E); known.update(E)
            if M >= 3:
                v = {}
                for i in range(n):
                    for Y, _ in act(n, '+', 1 << i): v[Y] = v.get(Y, 0) + (-1)**i
                w = split(app('Q0', {X: c for X, c in v.items() if c}), 1)[1]
                T = {string(i, (1, 1, 1)): (-1)**i for i in range(n)}; q = w[string(0, (1, 1, 1))]
                assert len(T) == n and w == {X: q*c for X, c in T.items()}; known.update(T)
                for i in range(n): one(app('-', {string(i, (1, 1, 1)): 1}), string(i, (1, 0, 1)))
            continue
        for (i, z), (A, B, b) in rel.items():                            # step 3
            if z[-1] == 0 and z[0] != z[-2]:
                assert Nfull(n, 1-b, A) != Nfull(n, 1-b, B); known.update((A, B))
        spread()
        for (i, z), (A, B, b) in rel.items():                            # step 4
            if not (z[-1] == 1 and z[0] == 0 and z[1] == 1 and z[-2] == 1): continue
            y = z[:-1]; w = app('H'+str(1-b), {A: 1, B: 1})
            for k in range(1, r-2, 2):
                if y[k] != y[k+1]:
                    A2, B2, _ = rel[i, y[:k]+(y[k+1], y[k])+y[k+2:]+(1,)]
                    for X in (A2, B2): w[X] = w.get(X, 0) - 1
            if l == n-1:
                for X in (A, B): w[X] = w.get(X, 0) - 1
            w = red({X: c for X, c in w.items() if c}); T = string(i-1, (1, 0, 1)+y[1:]+(1,))
            if T in known: continue
            comp = split(w, b)[Nfull(n, b, T)]; assert set(comp) == {T}; known.add(T)
        spread()
        for i in range(n):                                               # steps 5, 6
            if M >= 3: one(app('-', {string(i, (1, 1)+(0,)*(r-1)+(1,)): 1}), string(i, (1,)+(0,)*r+(1,)))
            if l <= M:
                X, T = string(i, (1, 0)+(1,)*r), string(i, (1,)*l); assert X in known
                w = split(app('Q'+str(i % 2), {X: 1}), 1-i % 2); assert w[Nfull(n, 1-i % 2, T)] == {T: 1}; known.add(T)
    return all(X in known for X in range(1, 1 << n) if pc(X) <= M)
def claim2():
    t0 = time.time(); ok = all(replay(t, t) for t in range(1, 7)) and all(replay(t, t-1) for t in (3, 5, 7))
    report(2, ok, f"every deduction of the arc induction replays on explicit vectors: sectors up to t for t=1..6, sectors up to t-1 for t=3,5,7. [{time.time()-t0:.0f}s]")

# ---------- claim 3: reduced algebra K0 and the exceptional state ----------
def psi3():
    """two sites of one parity and one of the other, or three of one parity"""
    v = {}
    for X in itertools.combinations(range(6), 3):
        odd = sum(i % 2 for i in X); block = any(set(X) == {c, (c+1) % 6, (c+2) % 6} for c in range(6))
        a = 1 if odd == 0 else (1 if block else -1) if odd == 1 else (-1 if block else 1) if odd == 2 else -1
        v[sum(1 << i for i in X)] = a
    return v
def kills(v, n, op, shift):
    o = {}
    for X, a in v.items():
        for Y, c in act(n, op, X): o[Y] = o.get(Y, 0) + a*c
        o[X] = o.get(X, 0) + shift*a
    return not any(o.values())
def is_exceptional(v, t):   # S+- v = 0 and (H_c - 4N_c + t) v = 0
    return all(kills(v, 2*t, op, s) for op, s in (('+', 0), ('-', 0), ('E0', t), ('E1', t)))
def claim3():
    t0 = time.time(); ok = True; D = {}
    for t in range(1, 7):
        D[t] = cyclic_defect(t, RED)[0]
    ok &= all(sum(D[t]) == 0 for t in (1, 2, 4, 5, 6)) and D[3] == [0, 0, 0, 1, 0, 0, 0]
    v = psi3(); ok &= len(v) == 20 and is_exceptional(v, 3)
    nul = [commutant_nullity(t, RED) for t in (1, 2, 3)]; ok &= nul == [2, 4, 7]
    zd = {}
    for t in (3, 5):          # dim Z_t directly: singlets with E_c = -t
        S, I = sectors(2*t); sp = Span(len(S[t]))
        for op in RED:
            _, M = matrix(2*t, op, t, S, I); sp.add(M + (t*np.eye(len(S[t]), dtype=np.int64) if op[0] == 'E' else 0))
        zd[t] = len(S[t]) - len(sp.piv)
    ok &= zd == {3: 1, 5: 0}
    w = dict(v); w[0b000111] *= -1; bad = is_exceptional(w, 3); ok &= not bad
    report(3, ok, f"traceless pair sums alone: commutant is span D_t for t=1,2,4,5,6, and has dimension 7 at t=3 (direct nullity {nul}) with one extra singlet "
           f"(amplitudes +-1 on 20 configurations). Control: one flipped sign is rejected: {not bad}. [{time.time()-t0:.0f}s]")

# ---------- claim 4: conjugation lemma, fermion identity, exclusion of odd t >= 5 ----------
def claim4():
    t0 = time.time(); ok = True
    for t in range(1, 6):
        n = 2*t
        for X in range(1, 1 << n):
            m = pc(X)
            if t == 5 and m != t: continue
            for c in (0, 1):
                for k in range(t):
                    Y, s = X, 1; letters = [(1-c) if q % 2 == 0 else c for q in range(k)]
                    for b in reversed(letters): s *= (-1)**Nfull(n, b, Y); Y = perm(n, lambda i: part(n, b, i), Y)
                    out = {}
                    for Z, a in act(n, 'E'+str(c), Y):
                        a *= s
                        for b in letters: a *= (-1)**Nfull(n, b, Z); Z = perm(n, lambda i: part(n, b, i), Z)
                        out[Z] = out.get(Z, 0) + a
                    pred = {}
                    for i in range(c, n, 2):
                        a, b = (i-k) % n, (i+1+k) % n; ins = sum(X >> ((i-k+q) % n) & 1 for q in range(1, 2*k+1)); x, y = X >> a & 1, X >> b & 1
                        if x and y: pred[X] = pred.get(X, 0) - 4
                        if x != y: Z = X ^ 1 << a ^ 1 << b; pred[Z] = pred.get(Z, 0) + (-1)**ins
                    ok &= {Z: a for Z, a in out.items() if a} == {Z: a for Z, a in pred.items() if a}
    for t in (1, 3, 5, 7, 9, 11): ok &= sorted(((-1)**k*(2*k+1)) % (2*t) for k in range(t)) == list(range(1, 2*t, 2))
    for t in (3, 5):          # sum over all pairings = fermion hopping between the two sublattice zero modes, in the sector m = t
        n = 2*t; EV = [i for i in range(n) if i % 2 == 0]
        def cdc(b, a, X):     # c_b^+ c_a with Jordan-Wigner signs from site 0
            if not X >> a & 1: return None
            s = (-1)**pc(X & ((1 << a)-1)); X ^= 1 << a
            if X >> b & 1: return None
            return X | 1 << b, s*(-1)**pc(X & ((1 << b)-1))
        for X in range(1 << n):
            if pc(X) != t: continue
            L, R = {}, {}
            for k in range(t):
                for i in range(0, n, 2):
                    a, b = (i-k) % n, (i+1+k) % n
                    if (X >> a & 1) != (X >> b & 1):
                        ins = sum(X >> ((i-k+q) % n) & 1 for q in range(1, 2*k+1)); Z = X ^ 1 << a ^ 1 << b; L[Z] = L.get(Z, 0) + (-1)**ins
            for e in EV:
                for o in range(1, n, 2):
                    for z in (cdc(e, o, X), cdc(o, e, X)):
                        if z: R[z[0]] = R.get(z[0], 0) + z[1]
            ok &= L == R
    # singlet weight argument: no nonzero singlet vanishes on all configurations with N_e - N_o = +-1  (full column rank)
    wt = {}
    for t in (3, 5, 7):
        n = 2*t; even = sum(1 << i for i in range(0, n, 2))
        cols = [X for X in range(1 << n) if pc(X) == t and abs(2*pc(X & even) - t) != 1]; rows = {}; ent = []
        for a, X in enumerate(cols):
            for Y, _ in act(n, '+', X): ent.append((a, rows.setdefault(Y, len(rows))))
        M = np.zeros((len(cols), len(rows)), dtype=np.int64)
        for a, b in ent: M[a, b] += 1
        wt[t] = (rank(M), len(cols)); ok &= wt[t][0] == wt[t][1]
    # arithmetic of the exclusion: (d^2-1)^2 = t^2 with d even, and the value 1 in {|d-1|, |d+1|}
    sol = [t for t in range(3, 100000, 2) if any((d*d-1)**2 == t*t and 1 in (abs(d-1), abs(d+1)) for d in range(0, 400, 2))]
    ok &= sol == [3]
    report(4, ok, f"signed conjugation lemma (all configurations t<=4, sector m=t at t=5), fermion identity (t=3,5), singlet weight argument (t=3,5,7, rank of columns {wt}), and t=3 is the only odd t>=3 passing the exclusion. [{time.time()-t0:.0f}s]")

# ---------- claim 5: the conditions for unimodular eigenvalues, exactly modulo P ----------
def gate(c, w):
    """V_c|X> = w^(2N_c - m)|pi_c X>, w = exp(iJ/2), overall phase dropped"""
    def f(m, S, I, inv=False):
        n = len(S)-1; M = np.zeros((len(S[m]),)*2, dtype=np.int64)
        for a, X in enumerate(S[m]):
            M[I[m][perm(n, lambda i: part(n, c, i), X)], a] = pow(w, ((2*Nfull(n, c, X)-m)*(-1 if inv else 1)) % (P-1), P)
        return M
    return f
def solutions(t, w, wp):
    """dimension of {A: [S+-,A]=0, [V'^-1 S+- V',A]=0, [V V',A]=0} modulo P"""
    V, Vp = gate(0, w), gate(1, wp)
    def conj(op):
        def f(m, S, I):
            k, M = matrix(2*t, op, m, S, I)
            return (k, None) if M is None else (k, mulmod(Vp(k, S, I, True), mulmod(M, Vp(m, S, I))))
        return f
    return commutant_nullity(t, ['+', '-'], [conj('+'), conj('-'), lambda m, S, I: (m, mulmod(V(m, S, I), Vp(m, S, I)))])
def transfer_identity(L, t, wrong=False):
    """Lemma 10 for one random choice of all matrices modulo P: tr F^t = tr of the product of the column operators"""
    rnd = lambda: rng.integers(1, P, (2, 2)); inv = lambda z: pow(int(z), P-2, P)
    def bond(n, g, i, j):                        # g[(k,l),(a,b)] on sites i (left), j (right)
        M = np.zeros((1 << n, 1 << n), dtype=np.int64)
        for X in range(1 << n):
            a, b = X >> i & 1, X >> j & 1
            for k in (0, 1):
                for l in (0, 1): M[(X & ~(1 << i) & ~(1 << j)) | k << i | l << j, X] = g[2*k+l, 2*a+b]
        return M
    def loc(n, us):                              # tensor product, site i carries us[i]
        M = np.eye(1, dtype=np.int64)
        for u in us: M = np.kron(u, M) % P
        return M
    def mul(*A):
        M = A[0]
        for B in A[1:]: M = mulmod(M, B)
        return M
    def sgate(z): return np.array([[z, 0, 0, 0], [0, 0, inv(z), 0], [0, inv(z), 0, 0], [0, 0, 0, z]], dtype=np.int64)
    n, T = 2*L, 2*t; g = [sgate(int(rng.integers(2, P))) for _ in range(2)]; a = [(rnd(), rnd()) for _ in range(2)]
    G = [mul(np.kron(x, y) % P, h, np.kron(x.T, y.T) % P) for (x, y), h in zip(a, g)]; u = [rnd() for _ in range(n)]
    layer = [mul(*[bond(n, G[c], j, (j+1) % n) for j in range(c, n, 2)]) for c in (0, 1)]
    D = loc(n, u); F = mul(layer[0], D, layer[1], D.T); Ft = mul(*[F]*t)
    col = [mul(loc(T, [x]*T), *[bond(T, h, j, (j+1) % T) for j in range(c, T, 2)], loc(T, [y.T]*T)) for c, ((x, y), h) in enumerate(zip(a, g))]
    R = np.eye(1 << T, dtype=np.int64)
    for x in range(L):
        v = u[(2*x+2) % n]
        R = mul(R, col[0], loc(T, [u[2*x+1]]*T), col[1], loc(T, [v if wrong else v.T]*T))
    return int(np.trace(Ft) % P) == int(np.trace(R) % P)
def claim5():
    t0 = time.time(); ok = True
    im = root_minus_one(); r = [int(x) for x in rng.integers(10**6, P-10**6, 4)]; res = {}
    for t in (1, 2, 3): res[t] = [solutions(t, a, b) for a, b in ((r[0], r[1]), (im, r[2]), (r[3], im), (im, im))]
    ok &= res == {1: [2]*4, 2: [4]*4, 3: [6, 6, 6, 7]}
    # exact reason: phases exp(i(J-pi)N_1), exp(i(J'-pi)N_0) on the support of psi
    v = psi3(); a, b = 0b001011, 0b010110
    ok &= v[a] != 0 and v[b] != 0 and (Nfull(6, 0, a), Nfull(6, 1, a)) == (1, 0) and (Nfull(6, 0, b), Nfull(6, 1, b)) == (0, 1) and Nfull(6, 0, 21) == Nfull(6, 1, 21) == 0
    for c in (0, 1): ok &= len({(-1)**Nfull(6, c, X)*v[perm(6, lambda i: part(6, c, i), X)]*s for X, s in v.items()}) == 1    # psi is an eigenvector of both gate layers at J=pi
    tid = all(transfer_identity(L, t) for L in (1, 2, 3) for t in (1, 2, 3)); bad = transfer_identity(2, 2, True); ok &= tid and not bad
    ctrl = solutions(2, 1, r[0]); ok &= ctrl > 4          # J = 0
    report(5, ok, f"space-transfer identity holds exactly for L,t=1..3: {tid} (control without the transpose rejected: {not bad}). Solution dimensions for (J,J') = (random,random), (pi,random), (random,pi), (pi,pi): {res}. Random means one random residue for exp(iJ/2), so this is evidence for generic J, and all J are covered by the proof. Limit 2t except 7 at (t,J,J')=(3,pi,pi). Control: J=0 at t=2 gives {ctrl} > 4. [{time.time()-t0:.0f}s]")

# ---------- claim 6: the printed identity (145) of arXiv:2012.12254v3 for odd t ----------
def claim6():
    t0 = time.time(); X = np.array([[0, 1], [1, 0]]); Zm = np.diag([1, -1]); iY = np.array([[0, 1], [-1, 0]])
    res = {}
    for t in (1, 3, 5):
        n = 2*t; N = 1 << n
        def two(A, i, j):
            M = np.eye(1, dtype=np.int64)
            for k in range(n): M = np.kron(M, A if k in (i, j) else np.eye(2, dtype=np.int64))
            return M
        XX = [sum(two(X, i, (i+1) % n) for i in range(c, n, 2)) for c in (0, 1)]; ZZ = [sum(two(Zm, i, (i+1) % n) for i in range(c, n, 2)) for c in (0, 1)]
        YY = [-sum(two(iY, i, (i+1) % n) for i in range(c, n, 2)) for c in (0, 1)]
        def Pg(c):                 # exp(i pi/4 (XX-YY)): i times flip on equal pairs, identity on unequal pairs
            M = np.zeros((N, N), dtype=complex)
            for x in range(N):
                y, ph = x, 1
                for i in range(c, n, 2):
                    a, b = 1 << (n-1-i), 1 << (n-1-(i+1) % n)
                    if bool(x & a) == bool(x & b): y ^= a | b; ph *= 1j
                M[y, x] = ph
            return M
        S3 = np.diag([(-1)**pc(x) for x in range(N)]); W = np.eye(N)
        for _ in range((t-1)//2): W = W @ Pg(0) @ Pg(1)
        cj = lambda A: W @ A @ W.conj().T
        printed = np.array_equal(cj(XX[0]-ZZ[0]), -S3 @ XX[1] + ZZ[1])
        right = np.array_equal(cj(2*ZZ[0]-XX[0]-YY[0]), 2*ZZ[1] + S3 @ (XX[1]+YY[1]))
        res[t] = (printed, right)
    ok = all(v == (False, True) for v in res.values())
    report(6, ok, f"Eq. (145) of arXiv:2012.12254v3 fails as printed at t=1,3,5, and the corrected identity used here holds (printed, corrected): {res}. [{time.time()-t0:.0f}s]")

if __name__ == '__main__':
    for f in (claim1, claim2, claim3, claim4, claim5, claim6):
        try: f()
        except AssertionError as e: report(int(f.__name__[-1]), False, 'assertion ' + repr(e)[:200])
    print('ALL CLAIMS PASS' if not FAIL else f'FAILED: {FAIL}'); sys.exit(1 if FAIL else 0)
