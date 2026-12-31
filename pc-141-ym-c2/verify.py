#!/usr/bin/env python3
"""Checks for: plain Wilson loops of charges with equal centre class have the same string tension at every coupling.
Integers and outward rounded intervals (mpmath.iv) where a claim line says so.  Exit code 0 only if all claims pass."""
import itertools, sys
from collections import defaultdict
from math import factorial
from fractions import Fraction as Fr
import mpmath
import numpy as np
from mpmath import iv
iv.prec = 360
mpmath.mp.prec = 400                 # plain numbers (end points, ceilings) carry more digits than the intervals
RES = {}
def lo(x): return mpmath.mp.make_mpf(iv.convert(x)._mpi_[0])     # exact end points as plain numbers
def hi(x): return mpmath.mp.make_mpf(iv.convert(x)._mpi_[1])

def claim(n, ok, text):
    RES[n] = bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)

PART = {}
def part(n, ok, text):                 # the parts of claim 1 and claim 6
    PART[n] = bool(ok); print("  part %s: %s  %s" % (n, "ok" if ok else "FAILED", text), flush=True)

def inv2(t): return sum(t) % 2 == 0 and 2 * max(t) <= sum(t)       # invariants for SU(2) labels n = 2J

# ---------------------------------------------------------------- Bessel functions
BES = {}
def bessel(n, b):                    # enclosure of I_n(b), b a positive Fraction
    n = abs(n)
    if (n, b) in BES: return BES[n, b]
    h = iv.mpf(b.numerator) / (2 * b.denominator); t = h ** n / factorial(n); s = iv.mpf(0); j = 0
    while True:
        s += t; j += 1; t = t * h * h / (j * (n + j))
        if j > 2 * float(b) + 5 and hi(t) < mpmath.ldexp(lo(s), -300): break
    BES[n, b] = s + iv.mpf([0, 2]) * t       # later ratios are below 1/2
    return BES[n, b]


# ---------------------------------------------------------------- root systems, exact integers
def cartan(t, n):
    A = [[2 if i == j else -1 if abs(i - j) == 1 else 0 for j in range(n)] for i in range(n)]
    if t == "B": A[n - 2][n - 1] = -2
    if t == "C": A[n - 1][n - 2] = -2
    if t == "G": A = [[2, -1], [-3, 2]]
    if t == "F": A[1][2] = -2
    if t in "DE":                                 # D: the last node on n-3.  E: the last node on node 2 (from 0)
        k = n - 3 if t == "D" else 2
        A[n - 1][n - 2] = A[n - 2][n - 1] = 0; A[n - 1][k] = A[k][n - 1] = -1
    return A

class Lie:
    """Weights are tuples of Dynkin labels.  Row i of the Cartan matrix is the simple root i."""
    def __init__(s, t, n):
        s.name = t + str(n); s.n = n; s.A = A = cartan(t, n); R = range(n)
        def closure(M):                           # positive roots of the system with Cartan matrix M, in simple roots
            out = {tuple(int(i == j) for j in R) for i in R}; todo = list(out)
            while todo:
                v = todo.pop()
                for i in R:
                    p = sum(v[j] * M[j][i] for j in R); w = tuple(v[j] - p * (i == j) for j in R)
                    if min(w) >= 0 and any(w) and w not in out: out.add(w); todo.append(w)
            return out
        s.coroots = sorted(closure([[A[j][i] for j in R] for i in R]))     # in simple coroots
        s.top = max(s.coroots, key=sum)
        s.pos = [tuple(sum(c[i] * A[i][j] for i in R) for j in R) for c in closure(A)]
        s.rho = (1,) * n; s.W = {}
        # squared lengths of the simple roots, from A_ij |a_j|^2 = A_ji |a_i|^2
        d = {0: Fr(1)}
        while len(d) < n:
            for i in R:
                for j in R:
                    if i in d and j not in d and A[i][j]: d[j] = d[i] * A[j][i] / A[i][j]
        s.len = [d[i] for i in R]
        M = [[Fr(A[i][j]) for j in R] + [Fr(int(i == j)) for j in R] for i in R]       # inverse Cartan matrix
        for i in R:
            p = next(k for k in range(i, n) if M[k][i]); M[i], M[p] = M[p], M[i]
            M[i] = [x / M[i][i] for x in M[i]]
            for k in R:
                if k != i: M[k] = [x - M[k][i] * y for x, y in zip(M[k], M[i])]
        s.inv = [r[n:] for r in M]
    def lev(s, l): return max(sum(c * x for c, x in zip(h, l)) for h in s.coroots)
    def cls(s, l):                                # class modulo the root lattice
        return tuple(sum(l[i] * s.inv[i][j] for i in range(s.n)) % 1 for j in range(s.n))
    def refl(s, l, i): return tuple(x - l[i] * y for x, y in zip(l, s.A[i]))
    def dom(s, l):                                # dominant conjugate and sign of the Weyl element
        g = 1
        while True:
            i = next((i for i, x in enumerate(l) if x < 0), None)
            if i is None: return l, g
            l = s.refl(l, i); g = -g
    def dual(s, l): return s.dom(tuple(-x for x in l))[0]
    def orbit(s, l):
        o = {l}; todo = [l]
        while todo:
            v = todo.pop()
            for i in range(s.n):
                w = s.refl(v, i)
                if w not in o: o.add(w); todo.append(w)
        return o
    def ip(s, x, y): return sum(x[i] * s.inv[i][j] * y[j] * s.len[j] / 2 for i in range(s.n) for j in range(s.n))
    def dim(s, l):
        p = Fr(1)
        for h in s.coroots: p *= Fr(sum(c * (x + 1) for c, x in zip(h, l)), sum(h))
        return int(p)
    def weights(s, l):                            # Freudenthal
        if l in s.W: return s.W[l]
        add = lambda x, y, k: tuple(a + k * b for a, b in zip(x, y))
        doms = {l}; todo = [l]
        while todo:
            v = todo.pop()
            for a in s.pos:
                w = add(v, a, -1)
                if min(w) >= 0 and w not in doms: doms.add(w); todo.append(w)
        sh = lambda v: s.ip(add(v, s.rho, 1), add(v, s.rho, 1))
        ht = lambda v: sum(v[i] * s.inv[i][j] for i in range(s.n) for j in range(s.n))
        m = {}; top = sh(l)
        for v in sorted(doms, key=ht, reverse=True):
            if v == l: m[v] = 1; continue
            t = 0
            for a in s.pos:
                w = add(v, a, 1)
                while True:
                    c = m.get(s.dom(w)[0])
                    if not c: break
                    t += c * s.ip(w, a); w = add(w, a, 1)
            q = 2 * t / (top - sh(v)); assert q.denominator == 1; m[v] = int(q)
        s.W[l] = {w: c for v, c in m.items() for w in s.orbit(v)}
        assert sum(s.W[l].values()) == s.dim(l)
        return s.W[l]
    def times(s, S, l):                           # decomposition of (sum of irreps S) x V_l, Brauer-Klimyk
        out = defaultdict(int); W = s.weights(l)
        for m, c in S.items():
            for w, k in W.items():
                v = tuple(a + b + 1 for a, b in zip(m, w)); v, g = s.dom(v)
                if min(v) > 0: out[tuple(x - 1 for x in v)] += g * c * k
        return {m: c for m, c in out.items() if c}
    def allowed(s, ls):                           # nonzero invariant in the product, by full decomposition
        ls = sorted(ls, key=lambda x: (s.lev(x), x)); S = {ls[-1]: 1}
        for l in ls[:-2]: S = s.times(S, l)
        return len(ls) != 1 and s.dual(ls[-2]) in S or (len(ls) == 1 and not any(ls[0]))
    def small(s):                                 # the irrep of level <= 1 in each class
        return {s.cls(l): l for l in [(0,) * s.n] + [tuple(int(i == j) for j in range(s.n)) for i in range(s.n)] if s.lev(l) <= 1}

def part_b():
    import random
    rnd = random.Random(11); ok = True
    # (i) one small irrep per class, and differences of two of them are conjugate to a small one of level <= 1
    order = {"A": lambda n: n + 1, "B": lambda n: 2, "C": lambda n: 2, "D": lambda n: 4, "E": lambda n: 9 - n, "F": lambda n: 1, "G": lambda n: 1}
    pairs = 0; names = []
    for t, n in [("A", k) for k in range(1, 9)] + [("B", k) for k in range(2, 6)] + [("C", k) for k in range(2, 6)] + [("D", k) for k in range(4, 8)] + [("E", 6), ("E", 7), ("E", 8), ("F", 4), ("G", 2)]:
        g = Lie(t, n); m = g.small(); names.append(g.name); ok &= len(m) == order[t](n)
        for x in m.values():
            for y in m.values():
                z = tuple(b - a for a, b in zip(x, y)); pairs += 1; ok &= g.dom(z)[0] == m[g.cls(z)]
    print("  small irreps: %d root systems (%s), %d differences conjugate to a small one" % (len(names), " ".join(names), pairs))
    # (ii) the site lemma, by full tensor decompositions
    tot = less = wrong = wtot = 0; groups = [Lie("A", 1), Lie("A", 2), Lie("A", 3), Lie("B", 2), Lie("G", 2), Lie("C", 3), Lie("B", 3), Lie("A", 4), Lie("D", 4)]
    for g in groups:
        m = list(g.small().values()); cl = g.small()
        cap = {1: 5, 2: 3, 3: 2, 4: 1}[g.n]; P = [l for l in itertools.product(range(cap + 1), repeat=g.n) if g.lev(l) <= cap + (g.n > 1) and g.dim(l) <= 400]
        for _ in range(150 if g.n < 3 else 50 if g.n == 3 else 25):
            la = [rnd.choice(P) for _ in range(rnd.randint(0, 3 if g.n < 3 else 2))]; a = rnd.choice(m)
            need = tuple(-x for x in map(sum, zip(a, *la))); b = cl[g.cls(need)]; t = (sum(map(g.lev, la)) + 1) // 2
            leg = lambda y, t: tuple(x + 2 * t for x in y)
            def has(b, t):
                S = {leg(a, t): 1}
                for l in la: S = g.times(S, l)
                return g.dual(leg(b, t)) in S
            tot += 1; ok &= has(b, t) and has(b, t + 1)
            if t: less += not has(b, 0)
            for c in m:
                if c != b: wtot += 1; wrong += has(c, t)
    print("  site lemma: %d random cases in %s" % (tot, " ".join(g.name for g in groups)))
    print("  negative controls: wrong class allowed %d of %d times, loop flux t = 0 fails %d times" % (wrong, wtot, less))
    ok &= wrong == 0 and wtot > 0 and less > 0
    # (iii) sums of allowed tuples are allowed
    n3 = 0
    for g in groups[:5]:
        P = [l for l in itertools.product(range(3), repeat=g.n) if g.dim(l) <= 130]; al = []
        while len(al) < 40:
            t = [rnd.choice(P) for _ in range(3)]
            if g.allowed(t): al.append(t)
        for _ in range(60 if g.n < 3 else 12):
            x, y = rnd.choice(al), rnd.choice(al); n3 += 1
            ok &= g.allowed([tuple(p + q for p, q in zip(u, v)) for u, v in zip(x, y)])
    print("  sums of allowed triples: %d tests" % n3)
    part("1b", ok, "small irreps, site lemma and sum rule hold in all tested cases (all groups and weights: written proof)")

# ---------------------------------------------------------------- kinetic weights for general (G, V)
def q_iv(b): return iv.mpf(b.numerator) / b.denominator

def lem_const(b, v, lV, kap):
    """Lemma 3: a w - a1 <= u <= A (w + 1) with w = l log(1+l).  Interval enclosures of a, a1, A."""
    q = q_iv(b); z = q * v; a = iv.mpf(1) / (4 * lV)
    a1 = iv.mpf(1) / (2 * lV) + iv.mpf(lV) / (4 * iv.e) + iv.e * z * z / 2 + z
    pos = iv.log(4 * v / q); pos = pos if lo(pos) > 0 else iv.mpf([0, max(0, hi(pos))])
    A = kap * (1 + (iv.log(iv.mpf(kap)) + pos) / iv.log(iv.mpf(2))); A = A if lo(A) > hi(z) else iv.mpf([max(lo(A), lo(z)), max(hi(A), hi(z))])
    return a, a1, A

def w_iv(l): return l * iv.log(iv.mpf(1 + l))

def mult_series(g, tops, nmax):
    """Multiplicities of all irreps in (V+V*)^n, n <= nmax, by one-box steps (exact integers)."""
    W = defaultdict(int)
    for l in tops:
        for x in (l, g.dual(l)):
            for k, c in g.weights(x).items(): W[k] += c
    S = {(0,) * g.n: 1}; out = [S]
    for _ in range(nmax):
        T = defaultdict(int)
        for m, c in S.items():
            for w, k in W.items():
                v, s = g.dom(tuple(a + b + 1 for a, b in zip(m, w)))
                if min(v) > 0: T[tuple(x - 1 for x in v)] += s * c * k
        S = {m: c for m, c in T.items() if c}; out.append(S)
    return out

def part_c():
    ok = True; ctl = 0; cases = 0; rows = []
    # name, group, highest weights of V, nmax, kappa (each generator g of the weight monoid occurs in (V+V*)^s with s <= kappa*level)
    models = [("SU(2)", Lie("A", 1), [(1,)], 70, 1), ("SO(3)", Lie("A", 1), [(2,)], 60, 1), ("SU(3)", Lie("A", 2), [(1, 0)], 60, 1),
              ("SU(4)", Lie("A", 3), [(1, 0, 0)], 34, 2), ("Sp(2)", Lie("C", 2), [(1, 0)], 50, 2), ("G2", Lie("G", 2), None, 40, 2)]
    for name, g, tops, nmax, kap in models:
        if tops is None:                          # the 7-dimensional irrep
            tops = [l for l in ((1, 0), (0, 1)) if g.dim(l) == 7]
        v = sum(g.dim(l) for l in tops); lV = max(map(g.lev, tops)); Sr = mult_series(g, tops, nmax); size = {}
        for n, S in enumerate(Sr):
            for l in S: size.setdefault(l, n)
        ok &= all(size[l] <= kap * g.lev(l) and g.lev(l) <= lV * size[l] for l in size)       # size against level
        ok &= all(g.dim(l) <= (2 * v) ** s for l, s in size.items())
        for b in (Fr(1, 2), Fr(1), Fr(2)):
            q = q_iv(b); a, a1, A = lem_const(b, v, lV, kap); f = [iv.mpf(1)]
            for n in range(1, nmax + 2): f.append(f[-1] * q / (2 * n))
            assert hi(q * v / (nmax + 2)) < 0.5
            tail = f[nmax + 1] * iv.mpf(2 * v) ** (nmax + 1) * 2                               # sum of the rest, ratios below 1/2
            def k(l):
                return (sum((f[n] * Sr[n][l] for n in range(nmax + 1) if l in Sr[n]), iv.mpf(0)) + iv.mpf([0, 1]) * tail) / g.dim(l)
            k0 = k((0,) * g.n); far = 0; one = [hi(iv.log(k0 / k(l))) for l in size if 0 < g.lev(l) <= lV]
            for l in sorted(size, key=size.get):
                if size[l] > nmax // 3: break
                u = iv.log(k0 / k(l)); L = g.lev(l); w = w_iv(L); cases += 1; far = max(far, L)
                ok &= lo(u) >= hi(a * w - a1) and hi(u) <= lo(A * (w + 1)) and (L == 0 or lo(u) > 0)
                ctl += L > 0 and lo(u) > L * max(one)                                          # control: linear growth from the first level
                if g.name == "A1" and tops == [(1,)]:                                          # SU(2) against Bessel functions
                    r = bessel(l[0] + 1, 2 * b) / q; ok &= lo(r) <= hi(k(l)) and lo(k(l)) <= hi(r)
            rows.append("%s b=%s level<=%d" % (name, b, far))
    for b in (Fr(1, 2), Fr(5), Fr(10)):           # Bessel enclosures against mpmath at 400 bits
        for n in (0, 1, 2, 7, 40, 90):
            v = mpmath.besseli(n, mpmath.mpf(b.numerator) / b.denominator); w = bessel(n, b)
            ok &= abs(v - lo(w)) < v * mpmath.mpf(10) ** -45 and abs(v - hi(w)) < v * mpmath.mpf(10) ** -45
    print("  weights tested: " + ", ".join(rows))
    print("  %d irreps in interval arithmetic, negative control (bound linear in the level) fails at %d of them" % (cases, ctl))
    part("1c", ok and ctl > 0, "a w - a' <= u <= A(w+1) with the constants of Lemma 3 at all tested points (all groups: written proof)")

# ---------------------------------------------------------------- operator identity, traces, solvable chain
def finite_group_test():
    """Section 2 on an exact gauge model with the group S3 (all Fourier sums finite).  Sites 0,z,w,t, two links
    between neighbours, three plaquettes.  Charge q' at 0 is changed to q, W = {0,z}, B = the first four links.
    The last plaquette and the last two links are untouched, so the identity below tests the locality of D."""
    c, s_ = -0.5, np.sqrt(3) / 2; R = np.array([[c, -s_], [s_, c]]); F = np.diag([1.0, -1.0])
    G = [np.linalg.matrix_power(R, i) @ np.linalg.matrix_power(F, j) for j in (0, 1) for i in range(3)]
    idx = lambda M: next(i for i in range(6) if np.allclose(G[i], M))
    mul = np.array([[idx(x @ y) for y in G] for x in G]); inv = [idx(x.T) for x in G]
    rep = [[np.eye(1)] * 6, [np.linalg.det(x) * np.eye(1) for x in G], G]; dim = (1, 1, 2)
    lab = [(r, a, d) for r in range(3) for a in range(dim[r]) for d in range(dim[r])]
    four = np.array([[np.sqrt(dim[r] / 6) * rep[r][g][a, d] for r, a, d in lab] for g in range(6)])
    b = 0.6; chi = np.array([np.trace(x) for x in G])
    k = [sum(np.exp(b * chi[g]) * np.trace(rep[r][g]) for g in range(6)) / 6 / dim[r] for r in range(3)]
    kin = four @ np.diag([k[r] for r, _, _ in lab]) @ four.T
    pl = np.array([[chi[mul[x, inv[y]]] for y in range(6)] for x in range(6)])     # Re Tr of a two-link plaquette
    pos = [np.exp(t * b * pl) for t in (0.5, -0.5)]
    def mv(A, X, i): return np.moveaxis(np.tensordot(A, X, (1, i)), 0, i)
    def pot(X, sign, which):                                   # exp(sign * b/2 * sum of the chosen plaquettes)
        for m in which: X = X * pos[0 if sign > 0 else 1].reshape([6 if i in (2 * m, 2 * m + 1) else 1 for i in range(8)])
        return X
    def T(X):
        X = pot(X, 1, (0, 1, 2))
        for i in range(6): X = mv(kin, X, i)
        return pot(X, 1, (0, 1, 2))
    left = [np.array([[float(mul[g, y] == x) for y in range(6)] for x in range(6)]) for g in range(6)]
    right = [np.array([[float(mul[y, inv[g]] == x) for y in range(6)] for x in range(6)]) for g in range(6)]
    def project(X, q0, qt):                                    # gauge average at the four sites
        for src, tgt, ch in (((0, 1), (), (6, q0)), ((2, 3), (0, 1), None), ((4, 5), (2, 3), None), ((), (4, 5), (7, qt))):
            Y = 0
            for g in range(6):
                Z = X
                for i in src: Z = mv(left[g], Z, i)
                for i in tgt: Z = mv(right[g], Z, i)
                if ch: Z = mv(rep[ch[1]][g], Z, ch[0])
                Y = Y + Z / 6
            X = Y
        return X
    def invs(rs):                                              # orthonormal invariants of a product of irreps
        P = 0
        for g in range(6):
            M = np.eye(1)
            for r in rs: M = np.kron(M, rep[r][g])
            P = P + M / 6
        w, v = np.linalg.eigh((P + P.T) / 2); return v[:, w > 0.5].T
    at = {r: [i for i, l in enumerate(lab) if l[0] == r] for r in range(3)}
    def moves(q1, q0):                                         # (r, r', m', basis) for every block with charge q1
        for r in itertools.product(range(3), repeat=4):
            m0, mz = invs((r[0], r[1], q1)), invs(r)
            if not len(m0) or not len(mz): continue
            o = [(k[u] * k[v], u, v) for u in range(3) for v in range(3) if len(invs((u, v, q0))) and len(invs((u, v) + r[2:]))]
            kk_, u, v = max(o); new = (u, v) + r[2:]
            yield r, new, k[r[0]] * k[r[1]] / kk_, m0, mz, invs((u, v, q0))[0], invs(new)[0]
    def Dop(X, mv_, j0, jz, dag=False):                        # X in Fourier form on links 1-4, D or its transpose
        r, new, _, m0, mz, n0, nz = mv_; a, z = (m0[j0], mz[jz]), (n0, nz); ra, rz, qa, qz = r, new, Q[0], Q[1]
        if dag: a, z, ra, rz, qa, qz = z, a, rz, ra, qz, qa
        sh = lambda R, q: [dim[x] for x in (R[0], R[1])] + [dim[q]]
        A0 = a[0].reshape(sh(ra, qa)); A1 = a[1].reshape([dim[x] for x in ra])
        Z0 = z[0].reshape(sh(rz, qz)); Z1 = z[1].reshape([dim[x] for x in rz])
        d = [dim[x] for x in ra]; blk = X[np.ix_(*[at[x] for x in ra])]
        blk = blk.reshape(d[0], d[0], d[1], d[1], d[2], d[2], d[3], d[3], 6, 6, dim[qa], -1)
        core = np.einsum("abcdefghijkl,ack,bdeg->fhijl", blk, A0, A1, optimize=True)
        out = np.einsum("fhijl,ack,bdeg->abcdefghijkl", core, Z0, Z1, optimize=True)
        e = [dim[x] for x in rz]; Y = np.zeros((6,) * 6 + (dim[qz], X.shape[7]))
        Y[np.ix_(*[at[x] for x in rz])] = out.reshape(e[0] ** 2, e[1] ** 2, e[2] ** 2, e[3] ** 2, 6, 6, dim[qz], -1)
        return Y
    def ft(X, inverse=False):
        for i in range(4): X = mv(four if inverse else four.T, X, i)
        return X
    rng = np.random.default_rng(7); worst = 0; control = 1e9; rows = []
    def top(q0, qt):
        X = project(rng.normal(size=(6,) * 6 + (dim[q0], dim[qt])), q0, qt); X /= np.linalg.norm(X)
        for _ in range(30): Y = project(T(X), q0, qt); X = Y / np.linalg.norm(Y)   # project: rounding would leak the vacuum in
        Y = T(X); v = float((X * Y).sum()); return v, float(np.linalg.norm(Y - v * X)) / v
    lam = {q: top(q, 2) for q in (0, 1, 2)}; vac = top(0, 0)
    good = max(x[1] for x in list(lam.values()) + [vac]) < 1e-4 and all(x[0] < vac[0] for x in lam.values())   # converged, not the vacuum
    lam = {q: x[0] for q, x in lam.items()}
    for q1, q0 in ((2, 1), (1, 2), (2, 0), (0, 1)):
        Q = (q1, q0); X = project(rng.normal(size=(6,) * 6 + (dim[q1], 2)), q1, 2); X /= np.linalg.norm(X); M = list(moves(q1, q0))
        for V, tag in (((0, 1), "true"), ((0,), "control")):   # control: forget one plaquette that touches B
            acc = 0; start = ft(pot(X, 1, V))                  # O = exp(V/2) D exp(-V/2), V = -b * plaquettes
            for m in M:
                for j0 in range(len(m[3])):
                    for jz in range(len(m[4])):
                        Y = pot(ft(Dop(start, m, j0, jz), True), -1, V)
                        Y = ft(pot(T(Y), -1, V)); acc = acc + m[2] * Dop(Y, m, j0, jz, True)
            err = np.linalg.norm(pot(ft(acc, True), 1, V) - T(X)) / np.linalg.norm(T(X))
            if tag == "true": worst = max(worst, err)
            else: control = min(control, err)
        bound = max(m[2] for m in M) * np.exp(6 * b); good &= lam[q1] <= bound * lam[q0]
        rows.append("%.3f<=%.3f" % (lam[q1] / lam[q0], bound))
    # traces of T^M on the sectors, from the 36 x 36 matrices of one plaquette with a gauge twist at its two ends
    half = pos[0].reshape(36); tr = {}
    one = half[:, None] * np.kron(kin, kin) * half[None, :]
    tw = [[np.kron(left[g] @ right[h], left[g] @ right[h]) for h in range(6)] for g in range(6)]
    ch = [[np.trace(rep[r][g]) for g in range(6)] for r in range(3)]
    for M in (1, 2, 3, 5, 9):
        P = np.linalg.matrix_power(one, M); f = np.array([[(P * tw[g][h].T).sum() for h in range(6)] for g in range(6)])
        for q in range(3): tr[M, q] = float(np.array(ch[q]) @ f @ f @ f @ np.array(ch[2])) / 6 ** 4
    tests = 0; tight = 0
    for q1, q0 in itertools.permutations(range(3), 2):
        Q = (q1, q0); C = sum(m[2] * len(m[3]) * len(m[4]) for m in moves(q1, q0)) * np.exp(6 * b)
        for M in (1, 2, 3, 5, 9):
            x = (tr[M, q1] / tr[M, q0]) ** (1 / M); tests += 1; good &= tr[M, q1] > 0 and x <= C; tight = max(tight, x / C)
    good &= all(abs(tr[9, q] ** (1 / 9) / lam[q] - 1) < 0.35 and tr[9, q] ** (1 / 9) >= lam[q] * (1 - 1e-9) for q in range(3))
    return good and worst < 1e-10 and control > 1e-4, worst, control, rows, tests, tight


def sixj(a, b, c, d, e, f):                                        # arguments are twice the spins, Racah's formula
    def tri(x, y, z):
        if (x + y + z) % 2 or z > x + y or x > y + z or y > x + z: return None
        F = factorial; return Fr(F((x + y - z) // 2) * F((x - y + z) // 2) * F((y + z - x) // 2), F((x + y + z) // 2 + 1))
    t = [tri(a, b, c), tri(a, e, f), tri(d, b, f), tri(d, e, c)]
    if None in t: return 0.0
    lo_ = max(a + b + c, a + e + f, d + b + f, d + e + c) // 2; up = min(a + b + d + e, b + c + e + f, a + c + d + f) // 2; s = Fr(0)
    for z in range(lo_, up + 1):
        den = 1
        for p in (a + b + c, a + e + f, d + b + f, d + e + c): den *= factorial(z - p // 2)
        for p in (a + b + d + e, b + c + e + f, a + c + d + f): den *= factorial(p // 2 - z)
        s += Fr((-1) ** z * factorial(z + 1), den)
    r = s * s * t[0] * t[1] * t[2] * t[3]
    return float(mpmath.sqrt(mpmath.mpf(r.numerator) / r.denominator)) * (1 if s >= 0 else -1)

def chain_test(b, N=22, Jm=9):
    """SU(2) on a chain of sites 0..R, two links between neighbours and one plaquette Re Tr U1 U2^-1 on them (floats).
    This graph is not a slice of Theorem 1.  It is covered by Proposition 2 of proof.md.  Everything factorizes over the
    plaquettes, so the energies and the traces are computed at every distance R."""
    X = {}; T = {}; ok = True
    k = [float(mpmath.besseli(n + 1, 2 * b)) / b for n in range(N + 1)]
    for l in range(Jm + 1):
        for r in range(l % 2, l + 1, 2):
            B = [(m, n) for m in range(N + 1) for n in range(N + 1) if inv2((m, n, l)) and inv2((m, n, r))]; at = {x: i for i, x in enumerate(B)}
            A = np.zeros((len(B), len(B)))
            for (m, n), i in at.items():
                for x in ((m + 1, n + 1), (m + 1, n - 1), (m - 1, n + 1), (m - 1, n - 1)):
                    if x in at:
                        A[i, at[x]] = np.sqrt((m + 1) * (n + 1) * (x[0] + 1) * (x[1] + 1)) * sixj(m, n, l, x[1], x[0], 1) * sixj(m, n, r, x[1], x[0], 1)
            ok &= abs(A - A.T).max() < 1e-12 and abs(np.linalg.eigvalsh(A)).max() < 2 + 1e-9
            w, v = np.linalg.eigh(A); e = v @ np.diag(np.exp(b * w / 2)) @ v.T
            X[l, r] = X[r, l] = (A, at); T[l, r] = T[r, l] = np.linalg.eigvalsh(e @ np.diag([k[m] * k[n] for m, n in B]) @ e)
    # independent check of the matrices: moments of the plaquette averaged over a whole block are Haar moments 1, 2, 5
    for (m, n) in ((0, 0), (1, 0), (2, 1), (3, 2)):
        for p, cat in ((2, 1), (4, 2), (6, 5)):
            t = sum((l + 1) * (r + 1) * np.linalg.matrix_power(A, p)[at[m, n], at[m, n]] for (l, r), (A, at) in X.items() if (m, n) in at)
            ok &= abs(t / ((m + 1) * (n + 1)) ** 2 - cat) < 1e-9
    out = {}; plain = np.log(T[0, 0].max() / T[3, 3].max())        # rate per step of the plain spin 3/2 line
    for M in (1, 2, 4, 16, None):                                  # None: ground state energies
        S = np.array([[0.0 if (i + j) % 2 else (T[i, j].max() if M is None else (T[i, j].clip(0) ** M).sum()) for j in range(Jm + 1)] for i in range(Jm + 1)])
        P = np.eye(Jm + 1); G = []; lg = [0.0, 0.0]                      # logarithm of the scale for even and odd labels
        for R in range(1, 61):
            P = np.max(P[:, :, None] * S[None], axis=1) if M is None else P @ S
            for c in (0, 1): z = P[c, c]; P[c::2] /= z; lg[c] += np.log(z)
            G.append([(lg[0] - lg[q % 2] - np.log(P[q, q])) / (M or 1) for q in (1, 3, 5, 2, 4)])      # vacuum: P[0,0] = 1
        out[M] = np.array(G)
    return ok, out, plain

def part_a():
    ok = True
    good, worst, control, rows, tests, tight = finite_group_test(); ok &= good
    print("  exact S3 gauge model: error of sum w O*TO = T is %.1e, with one plaquette dropped (control) %.1e" % (worst, control))
    print("  S3 trace inequalities Tr T^M (charge q') <= C^M Tr T^M (charge q): %d tests with M = 1..9, largest ratio of the two sides (power 1/M) %.3f" % (tests, tight))
    for b in (0.7, 1.5):
        flat = 0.0
        good, out, _ = chain_test(b); ok &= good
        for M, G in out.items():
            d1, d2 = G[:, 1] - G[:, 0], G[:, 2] - G[:, 0]; slope = G[-1, 0] - G[-2, 0]
            ok &= slope > 0.05 and max(abs(d1[29:] - d1[29]).max(), abs(d2[29:] - d2[29]).max()) < 1e-3      # flat differences, linear potential
            ok &= abs(G[29:, 3] - G[29, 3]).max() < 1e-3 and abs(G[29:, 4] - G[29, 4]).max() < 1e-3          # zero class: bounded
            flat = max(flat, abs(d1[29:] - d1[29]).max())
            print("  SU(2) chain b=%s, M=%s: V(1/2) grows by %.4f per step, V(3/2)-V(1/2) -> %.4f, V(5/2)-V(1/2) -> %.4f, V(1) -> %.4f, V(2) -> %.4f"
                  % (b, M or "infinity", slope, d1[-1], d2[-1], G[-1, 3], G[-1, 4]))
        k = [float(mpmath.besseli(n + 1, 2 * b)) for n in (1, 3)]; bare = 30 * np.log(k[0] / k[1]); ok &= bare > 10   # control: one link between neighbours, no loop
        print("  between distance 30 and 60 V(3/2)-V(1/2) moves by at most %.1e, on a chain without loops (control) by %.1f" % (flat, bare))
    part("1a", ok, "operator identity and trace inequality in an exact finite model, bounded differences up to distance 60 in the solvable SU(2) chain of Proposition 2 (floating point, the theorem and the proposition: written proof)")

# ---------------------------------------------------------------- filling a cube, stopping radius
class Slice:
    """Product of paths (side >= 2) and cycles (side >= 3).  Links are (site, direction), from the site to its successor."""
    def __init__(s, sides, per):
        s.sides, s.per, s.D = sides, per, len(sides)
        s.V = list(itertools.product(*map(range, sides))); s.E = []; s.end = {}; s.at = {x: [] for x in s.V}
        for x in s.V:
            for i in range(s.D):
                y = s.step(x, i, 1)
                if y is not None: e = (x, i); s.E.append(e); s.end[e] = (x, y); s.at[x].append((e, 1)); s.at[y].append((e, -1))
    def step(s, x, i, h):
        z = x[i] + h
        if s.per[i]: z %= s.sides[i]
        elif not 0 <= z < s.sides[i]: return None
        return x[:i] + (z,) + x[i + 1:]
    def cube(s, o, n):
        def d(a, b, i): t = abs(a - b); return min(t, s.sides[i] - t) if s.per[i] else t
        return {x for x in s.V if all(d(x[i], o[i], i) <= n for i in range(s.D))}
    def link(s, x, y): return next(e for e, _ in s.at[x] if set(s.end[e]) == {x, y})
    def loop(s, x, W):                            # a plaquette through x with all sites in W
        for i, j in itertools.combinations(range(s.D), 2):
            for h, k in itertools.product((1, -1), repeat=2):
                y, z = s.step(x, i, h), s.step(x, j, k)
                if y in W and z in W:
                    t = s.step(y, j, k)
                    if t in W: return [s.link(x, y), s.link(y, t), s.link(t, z), s.link(z, x)]

def split(X, W):
    inn = [e for e in X.E if X.end[e][0] in W and X.end[e][1] in W]
    cut = [e for e in X.E if (X.end[e][0] in W) != (X.end[e][1] in W)]
    return inn, cut

def stop(X, g, r, o, eps, w):                     # first radius n >= 1 with w(cut) <= eps (w(inside) + number of sites)
    n = 1; Z = []
    while True:
        W = X.cube(o, n); inn, cut = split(X, W); Z.append(sum(w(g.lev(r[e])) for e in inn) + len(W))
        if sum(w(g.lev(r[e])) for e in cut) <= eps * Z[-1]: return n, W, inn, cut, Z
        n += 1

def fill(X, g, r, W, inn, cut, lR, flow, loops=True):
    """The new labels of the filling lemma: small irrep of the new class plus loop fluxes 2 t rho."""
    sm = g.small(); N = defaultdict(int); load = defaultdict(int)
    for e in cut:
        for x in X.end[e]: load[x] += g.lev(r[e])
    if loops:
        for x in W:
            for e in X.loop(x, W): N[e] += (load[x] + lR + 2 * X.D + 1) // 2
    new = dict(r)
    for e in inn:
        c = tuple((p + q) % 1 for p, q in zip(g.cls(r[e]), flow.get(e, (0,) * g.n)))
        new[e] = tuple(p + 2 * N[e] for p in sm[c])
    return new

def inv3np(x, c, d):                              # closed criterion for SU(3) triples, x = arrays of labels (Begin, Mathieu, Walton)
    A = 2 * x[0] + x[1] + 2 * c[0] + c[1] + 2 * d[0] + d[1]; B = x[0] + 2 * x[1] + c[0] + 2 * c[1] + d[0] + 2 * d[1]
    ok = (A % 3 == 0) & (B % 3 == 0); A = A // 3; B = B // 3
    for a, b in (x, c, d): ok = ok & (A >= a + b) & (B >= a + b) & (B - A + a >= 0) & (A - B + b >= 0)
    return ok

def allowed_at(g, legs):
    if g.name == "A1": return inv2([l[0] for l in legs])
    legs = sorted([l for l in legs if any(l)], key=sum)
    if len(legs) < 2: return not legs
    S = [legs[0]]
    for l in legs[1:-2]:                          # couple the small legs first, S = the set of coupled irreps
        T = set()
        for s in S:
            m = sum(s) + sum(l) + 1; a, b = np.meshgrid(np.arange(m), np.arange(m), indexing="ij"); h = inv3np((b, a), s, l)
            T |= set(zip(*(z.tolist() for z in np.nonzero(h))))
        S = list(T)
    if len(legs) == 2: return legs[0] == legs[1][::-1]
    x = np.array(S).T; return bool(inv3np((x[0], x[1]), legs[-2], legs[-1]).any())

def legs_at(X, g, r, q, x):
    return [r[e] if s > 0 else g.dual(r[e]) for e, s in X.at[x]] + ([g.dual(q[x])] if x in q else [])

def random_labels(X, g, o, rnd):
    """Labels whose classes balance a charge at o and one elsewhere, heavy near o."""
    sm = g.small(); cl = list(sm); add = lambda a, b, k=1: tuple((x + k * y) % 1 for x, y in zip(a, b)); zero = (Fr(0),) * g.n
    c = {e: zero for e in X.E}; y = rnd.choice(X.V); k = rnd.choice(cl); x = o
    while x != y:                                 # class k flows from o to y
        i = next(i for i in range(X.D) if x[i] != y[i]); h = 1 if y[i] > x[i] else -1; z = x[:i] + (x[i] + h,) + x[i + 1:]
        e = X.link(x, z); c[e] = add(c[e], k, 1 if X.end[e][0] == x else -1); x = z
    for _ in range(len(X.V)):                     # random closed flows
        x = rnd.choice(X.V); p = X.loop(x, set(X.V)); k2 = rnd.choice(cl)
        for e in p:
            a, b = X.end[e]; c[e] = add(c[e], k2, 1 if a == x else -1); x = b if a == x else a
    P = defaultdict(list); big = rnd.choice((0, 2, 12)); far = rnd.uniform(0.2, 0.9)
    for l in itertools.product(range(big + 2), repeat=g.n): P[g.cls(l)].append(l)
    r = {}
    for e in X.E:
        d = max(min(abs(a - b), s - abs(a - b)) for a, b, s in zip(X.end[e][0], o, X.sides)); f = rnd.random()
        r[e] = rnd.choice(P[c[e]]) if f < far ** d else sm[c[e]]
    q = {}
    for x in (o, y):
        t = zero
        for e, s in X.at[x]: t = add(t, c[e], s)
        q[x] = sm[t]
    return r, q

def chain_fill_test(rnd, tests=300):
    """Proposition 2: filling and cost on the chain with two links (i,0), (i,1) from site i to i+1, SU(2), b = 1, constants for D = 2."""
    w = lambda n: n * np.log1p(n); ok = True; ctl = 0; rad = defaultdict(int)
    u = lambda n: iv.log(bessel(1, Fr(2)) / bessel(n + 1, Fr(2)))
    a, a1, A = lem_const(Fr(1), 2, 1, 1); D = 2; P = 4 * D - 2; J = 2 * D * P
    for _ in range(tests):
        L = rnd.randint(1, 12); o = rnd.randint(0, L); q = {x: rnd.randint(0, 3) for x in range(L + 1)}
        if sum(q.values()) % 2: q[o] += 1
        r = {}; c = 0; f = rnd.uniform(0.2, 0.95)
        for i in range(L):                        # class balance: the two labels carry the parity of the charges to the left
            c += q[i]; big = lambda: 2 * rnd.randint(0, 15) if rnd.random() < f ** abs(i - o) else 0
            z = rnd.randint(0, 1); r[i, 0] = z + big(); r[i, 1] = (c + z) % 2 + big()
        eps = rnd.choice((0.05, 0.3, 1.0)); n = 1
        while True:
            W = range(max(0, o - n), min(L, o + n) + 1); inn = [e for e in r if e[0] in W and e[0] + 1 in W]; cut = [e for e in r if (e[0] in W) != (e[0] + 1 in W)]
            if sum(w(r[e]) for e in cut) <= eps * (sum(w(r[e]) for e in inn) + len(W)): break
            n += 1
        rad[n] += 1; new_q = dict(q); new_q[o] += 2; lR = max(new_q.values()); N = defaultdict(int); use = defaultdict(int)
        for x in W:
            i = x if x + 1 in W else x - 1; t = (sum(r[e] for e in cut if x in (e[0], e[0] + 1)) + lR + 2 * D + 1) // 2
            for e in ((i, 0), (i, 1)): N[e] += t; use[e] += 1
        ok &= max(use.values()) <= 2 and len(inn) == 2 * (len(W) - 1) and len(inn) + len(cut) <= 2 * D * len(W) and len(W) <= 2 * n + 1
        def good(loop):
            lab = {e: (r[e] % 2 + 2 * N[e] * loop if e in set(inn) else r[e]) for e in r}
            return lab, all(inv2([lab[e] for e in r if x in (e[0], e[0] + 1)] + [new_q[x]]) for x in W)
        lab, g = good(1); ok &= g; ctl += not good(0)[1]
        c1 = 1 + 2 * P * (lR + 2 * D); j = 2 * (J + 1); beta = j * (1 + iv.log(iv.mpf(j)) / iv.log(iv.mpf(2))); tot = lambda S: sum((w_iv(r[e]) for e in S), iv.mpf(0))
        ok &= hi(sum((u(lab[e]) - u(r[e]) for e in inn), iv.mpf(0))) <= lo(-a * tot(inn) + 4 * A * beta * tot(cut) + D * (A * (1 + w_iv((J + 1) * c1)) + a1) * len(W))
    return ok and ctl > 0, dict(sorted(rad.items())), ctl

def part_d():
    import random
    rnd = random.Random(23); ok = True; n_lab = sites = ctl = grow = 0; rad = defaultdict(int); gap = None
    w = lambda l: l * np.log1p(l)
    shapes = [((7, 7), (1, 1)), ((8, 6), (1, 0)), ((7, 5), (0, 0)), ((3, 9), (1, 0)), ((2, 9), (0, 0)), ((4, 4, 4), (1, 1, 1)), ((3, 4, 2), (0, 1, 0))]
    for sides, per in shapes:
        X = Slice(sides, per)
        for n in range(1, max(sides) + 1):        # every site of a cube of radius n >= 1 lies on a plaquette of the cube
            for o in X.V[:: max(1, len(X.V) // 9)]: W = X.cube(o, n); ok &= len(W) <= (2 * n + 1) ** X.D and all(X.loop(x, W) for x in W)
        for g in (Lie("A", 1), Lie("A", 2)):
            sm = g.small(); adj = (2,) if g.n == 1 else (1, 1)
            for _ in range(40 if X.D == 2 else 12):
                o = rnd.choice(X.V); r, q1 = random_labels(X, g, o, rnd); eps = rnd.choice((0.03, 0.2, 0.6)); n, W, inn, cut, Z = stop(X, g, r, o, eps, w)
                rad[n] += 1; n_lab += 1; grow += n > 1; ok &= all(b > (1 + eps) * a for a, b in zip(Z, Z[1:]))
                far = dict(r)                     # the stopping radius depends only on the links that touch W
                for e in X.E:
                    if e not in set(inn) | set(cut): far[e] = tuple(rnd.randint(0, 9) for _ in range(g.n))
                ok &= stop(X, g, far, o, eps, w)[0] == n
                # new charge at o in the same class, or a class moved along one link at o
                q = dict(q1); flow = {}
                if rnd.random() < 0.5: q[o] = tuple(a + b for a, b in zip(q.get(o, (0,) * g.n), adj))
                else:
                    e, s = rnd.choice(X.at[o]); k = rnd.choice(list(sm)); flow[e] = k
                    for x, h in zip(X.end[e], (1, -1)):
                        q[x] = sm[tuple((a + h * b) % 1 for a, b in zip(g.cls(q.get(x, (0,) * g.n)), k))]
                lR = max(g.lev(l) for l in q.values()); new = fill(X, g, r, W, inn, cut, lR, flow)
                ok &= all(new[e] == r[e] for e in X.E if e not in set(inn))
                for x in W: sites += 1; ok &= allowed_at(g, legs_at(X, g, new, q, x))
                bare = fill(X, g, r, W, inn, cut, lR, flow, loops=False)
                ctl += not all(allowed_at(g, legs_at(X, g, bare, q, x)) for x in W)
                if g.n == 1:                      # the cost inequality of Section 5 with its constants, b = 1, V = C^2
                    a, a1, A = lem_const(Fr(1), 2, 1, 1); u = lambda l: iv.log(bessel(1, Fr(2)) / bessel(l[0] + 1, Fr(2)))
                    J = (4 * X.D - 2) * 2 * X.D; c1 = 1 + 2 * (4 * X.D - 2) * (lR + 2 * X.D); j = 2 * (J + 1); beta = j * (1 + iv.log(iv.mpf(j)) / iv.log(iv.mpf(2)))
                    C1 = 4 * A * beta; C2 = X.D * (A * (1 + w_iv((J + 1) * c1)) + a1)
                    left = sum((u(new[e]) - u(r[e]) for e in inn), iv.mpf(0)); tot = lambda S: sum((w_iv(g.lev(r[e])) for e in S), iv.mpf(0))
                    right = -a * tot(inn) + C1 * tot(cut) + C2 * len(W); ok &= hi(left) <= lo(right)
    print("  %d random labellings on %d slices (SU(2), SU(3)), stopping radii %s" % (n_lab, len(shapes), dict(sorted(rad.items()))))
    print("  new labels allowed at all %d sites of the cubes, negative control (no loop flux) fails in %d labellings" % (sites, ctl))
    good, rad2, ctl2 = chain_fill_test(rnd); ok &= good
    print("  chain of Proposition 2: 300 random labellings filled, stopping radii %s, negative control (no loop flux) fails in %d" % (rad2, ctl2))
    part("1d", ok and ctl > 0 and grow > 0 and max(rad) > 2, "filled cubes are allowed, the stopping radius is local, growth and cost inequality hold on all tested labellings (general case: written proof)")

# ---------------------------------------------------------------- explicit constant for SU(2)
def phi2(n, K):
    while n > K: n -= 2
    return n

def su2_constant(b, D, lab):         # upper bound for |E(n) - E(n+2)|, torus slice of dimension D
    q = iv.mpf(b.numerator) / b.denominator; E = 4 * 2 * q * D * (D - 1)
    G = 2 * (2 * D) ** 2 * iv.exp(E); K = max(lab, 2, int(mpmath.ceil(hi(q * iv.sqrt(G)))))
    assert lo(iv.mpf(K)) >= hi(q * iv.sqrt(G))
    gain = 1 + iv.mpf((K + 1) * (K + 2)) / q ** 2
    ratio = (2 * D) ** 2 * iv.exp(E) / gain
    C1 = (1 + (K + 3) / q) ** 8
    total = 2 ** 8 * iv.mpf(2 * D) ** 16 * C1 * iv.exp(7 * E) / (1 - ratio)
    closed = iv.log(iv.mpf(2) ** 9 * iv.mpf(2 * D) ** 16 * C1) + 56 * q * D * (D - 1)
    return lo(gain) >= hi(G) and hi(ratio) <= 0.5 and hi(iv.log(total)) <= hi(closed), closed

def clusters(mmax):                  # connected link sets attached to two squares at 0 in Z^2
    link = lambda v, i: (v, i); step = ((1, 0), (0, 1))
    ends = lambda e: (e[0], (e[0][0] + step[e[1]][0], e[0][1] + step[e[1]][1]))
    at = lambda v: [(v, 0), (v, 1), ((v[0] - 1, v[1]), 0), ((v[0], v[1] - 1), 1)]
    V0 = {(0, 0), (1, 0), (0, 1), (1, 1), (-1, 0), (0, -1), (-1, -1)}
    level = {frozenset()}; out = [1]; sites = [7]; plaq = []
    for m in range(mmax + 1):
        mp_ = 0
        for g in level:
            V = V0 | {v for e in g for v in ends(e)}
            mp_ = max(mp_, len({(v[0] - i, v[1] - j) for v in V for i in (0, 1) for j in (0, 1)}))
        plaq.append(mp_)
        if m == mmax: break
        nxt = set()
        for g in level:
            for v in V0 | {v for e in g for v in ends(e)}:
                for e in at(v):
                    if e not in g: nxt.add(g | {e})
        level = nxt; out.append(len(level))
    return out, plaq

def cover_test():                    # Section 13: the class of a labelling is fixed by the labels on B
    import random
    rnd = random.Random(3); L = 6; ok = True; seen = 0
    nb = lambda e: (e[0], ((e[0][0] + (e[1] == 0)) % L, (e[0][1] + (e[1] == 1)) % L))
    E = [((i, j), k) for i in range(L) for j in range(L) for k in (0, 1)]
    W0 = {(0, 0), (1, 0), (0, 1), (1, 1), (L - 1, 0), (0, L - 1), (L - 1, L - 1)}
    def cls(big):
        W = set(W0); g = set()
        while True:
            new = {e for e in big - g if W & set(nb(e))}
            if not new: return g, W
            g |= new; W |= {v for e in new for v in nb(e)}
    for _ in range(3000):
        big = {e for e in E if rnd.random() < rnd.choice((0.05, 0.15, 0.3))}
        g, W = cls(big); B = {e for e in E if W & set(nb(e))}
        ok &= g <= B and big & B == g and len(W) <= 7 + len(g)
        ok &= cls((big & B) | {e for e in E if e not in B and rnd.random() < 0.4})[0] == g   # change labels off B
        seen += len(g) > 0
    return ok, seen


def claim5():
    ok = True; n2 = bad = 0
    for K in range(1, 8):                                       # lowering the labels above K keeps invariants
        for t in itertools.combinations_with_replacement(range(2 * K + 5), 3):
            if inv2(t): n2 += 1; bad += not inv2([phi2(x, K) for x in t])
        for t in itertools.combinations_with_replacement(range(K + 5), 4):
            if inv2(t): n2 += 1; bad += not inv2([phi2(x, K) for x in t])
    for b in (Fr(1, 2), Fr(1), Fr(2), Fr(5)):                   # gain and cost of one step
        q = q_iv(b)
        for n in range(2, 60):
            r = bessel(n - 1, 2 * b) / bessel(n + 1, 2 * b); ok &= lo(r) > hi(1 + n * (n + 1) / q ** 2)
            r = bessel(n + 3, 2 * b) / bessel(n + 1, 2 * b); ok &= lo(r) > hi(1 / (1 + (n + 3) / q) ** 2)
    n = ctl = 0
    for legs in itertools.product(range(7), repeat=4):          # the move at the charge, links +x,+y,-x,-y
        for c in range(7):
            if not inv2(legs + (c,)): continue
            top = max(range(4), key=lambda i: legs[i])
            for new in (c + 2, c - 2):
                if new < 0: continue
                p = (0, 1) if new > c or top not in (0, 1) else (2, 3)
                n += 1; bad += not inv2([legs[i] + 2 * (i in p) for i in range(4)] + [new])
                if new < c:
                    p = (0, 1) if top in (0, 1) else (2, 3)
                    ctl += not inv2([legs[i] + 2 * (i in p) for i in range(4)] + [new])
    for t in itertools.product(range(9), repeat=3):             # other corners: two legs raised, rest fused
        if inv2(t): n += 1; bad += not inv2((t[0] + 2, t[1] + 2, t[2]))
    good, seen = cover_test(); ok &= good
    print("  invariants kept in %d tuples and %d moves (failures %d), control (raise the largest link) fails in %d cases" % (n2, n, bad, ctl))
    print("  clusters of 3000 random labellings (%d nonempty): fixed by the labels on B" % seen)
    _, C = su2_constant(Fr(1), 2, 3); ok &= not hi(C) <= lo(iv.mpf('218.2'))   # control: a smaller printed bound fails
    for b, D, up in ((Fr(1), 2, "218.3"), (Fr(5), 2, "922.3")):
        good, C = su2_constant(b, D, 3); ok &= good and hi(C) <= lo(iv.mpf(up))
        print("  SU(2), d=%d, b=%s: |E(1/2)-E(3/2)| per charge <= %s (computed upper end %s)" % (D + 1, b, up, mpmath.nstr(hi(C), 7)))
    cnt, pl = clusters(4)
    ok &= all(cnt[m] <= 2 ** 8 * 4 ** (2 * m + 16) and pl[m] <= 4 * (m + 7) for m in range(5))
    print("  attached clusters of 0..4 links: %s, plaquettes touched at most %s" % (cnt, pl))
    claim(5, ok and bad == 0 and ctl > 0, "the printed SU(2) constants in interval arithmetic, and all steps of their derivation on finite ranges (all labels: written proof)")

# ---------------------------------------------------------------- d = 2, no plaquette in the slice
def part_6():
    ok = True
    for b in (Fr(1, 2), Fr(1), Fr(3)):
        u = [iv.log(bessel(1, 2 * b) / bessel(n + 1, 2 * b)) for n in range(12)]
        ok &= all(lo(u[n + 1]) > hi(u[n]) for n in range(11))
        for R in (1, 4, 9):
            L = R + 1 + int(mpmath.ceil(hi(R * u[3] / u[1])))
            V = {}
            for n in (1, 3):
                c = [(R * u[r] + (L - R) * u[s], r, s) for r in range(12) for s in range(8) if inv2((r, s, n))]
                best = min(c, key=lambda t: hi(t[0])); ok &= best[1:] == (n, 0) and all(x[1:] == best[1:] or lo(x[0]) > hi(best[0]) for x in c); V[n] = best[0]
            ok &= lo(V[3] - V[1]) > 0
        print("  SU(2), b=%s: V(3/2)-V(1/2) = R*%s on a long ring" % (b, mpmath.nstr(lo(u[3] - u[1]), 6)))
    for name, g, top, rho in (("SU(3)", Lie("A", 2), (1, 0), (1, 1)), ("G2", Lie("G", 2), next(l for l in ((1, 0), (0, 1)) if Lie("G", 2).dim(l) == 7), None)):
        rho = rho or top; v = g.dim(top); b = Fr(1); N = 40; Sr = mult_series(g, [top], N); f = [iv.mpf(1)]
        for n in range(1, N + 2): f.append(f[-1] * q_iv(b) / (2 * n))
        tail = f[N + 1] * iv.mpf(2 * v) ** (N + 1) * 2; assert v * b < (N + 2) / 2
        P = [l for l in itertools.product(range(7), repeat=2) if g.lev(l) <= 6]
        k = {l: (sum((f[n] * Sr[n][l] for n in range(N + 1) if l in Sr[n]), iv.mpf(0)) + iv.mpf([0, 1]) * tail) / g.dim(l) for l in P}
        u = {l: iv.log(k[(0, 0)] / k[l]) for l in P}; um = min(lo(u[l]) for l in P if any(l))
        for R in (1, 4):
            L = R + 1 + int(mpmath.ceil(R * hi(u[rho]) / um)); c = []
            for s in P:
                for r in g.times({s: 1}, rho):
                    if r in u: c.append((R * u[r] + (L - R) * u[s], r, s))
            best = min(c, key=lambda t: hi(t[0])); ok &= um > 0 and best[1:] == (rho, (0, 0)) and all(x[1:] == best[1:] or lo(x[0]) > hi(best[0]) for x in c)
        print("  %s, b=1: the charge of dimension %d has class zero and V = R*%s on a long ring" % (name, g.dim(rho), mpmath.nstr(lo(u[rho]), 6)))
    part("6", ok, "in d=2 the comparison fails linearly in the distance at the tested couplings and labels (every group and b: written proof)")

# ================================================================ plain loops (Theorems 2 to 4)
def finite_group(gens):                    # list of matrices, product table, inverses
    key = lambda m: tuple(np.round(np.asarray(m, float).ravel(), 6) + 0.0)
    els = [np.eye(len(gens[0]))]; idx = {key(els[0]): 0}; i = 0
    while i < len(els):
        for g in gens:
            m = els[i] @ g
            if key(m) not in idx: idx[key(m)] = len(els); els.append(m)
        i += 1
    mul = np.array([[idx[key(a @ b)] for b in els] for a in els])
    return np.array(els), mul, np.argmin(mul, axis=1)
G_S3 = finite_group([np.array([[0., -1], [1, -1]]), np.array([[0., 1], [1, 0]])])     # integer matrices, a 2-dimensional irrep
c3, s3 = np.cos(2 * np.pi / 3), np.sin(2 * np.pi / 3)
U_S3 = finite_group([np.array([[c3, -s3], [s3, c3]]), np.diag([1., -1])])
U_D4 = finite_group([np.array([[0., -1], [1, 0]]), np.diag([1., -1])])

PR = 1048573                               # a prime below 2^20
def rank_mod(A):                           # rank over the field with PR elements, a lower bound for the rank over Q
    A = np.array(A, dtype=np.int64) % PR; n, m = A.shape; r = 0; B = 48
    for c0 in range(0, m, B):
        c1 = min(m, c0 + B); r0 = r; mult = np.zeros((n, 0), dtype=np.int64); piv = []
        for c in range(c0, c1):
            nz = np.nonzero(A[r:, c])[0]
            if not len(nz): continue
            k = r + nz[0]
            if k != r: A[[r, k]] = A[[k, r]]; mult[[r, k]] = mult[[k, r]]
            f = np.zeros(n, dtype=np.int64); f[r + 1:] = A[r + 1:, c] * pow(int(A[r, c]), PR - 2, PR) % PR
            A[r + 1:, c0:c1] = (A[r + 1:, c0:c1] - f[r + 1:, None] * A[r, c0:c1]) % PR
            mult = np.hstack([mult, f[:, None]]); piv.append(c); r += 1
        if r > r0 and c1 < m:              # apply the same row operations to the columns on the right
            for i in range(r0, r):
                for j in range(r0, i): A[i, c1:] = (A[i, c1:] - mult[i, j - r0] * A[j, c1:]) % PR
            A[r:, c1:] = (A[r:, c1:] - (mult[r:].astype(float) @ A[r0:r, c1:].astype(float) % PR).astype(np.int64)) % PR
        if r == n: break
    return r

def word_span(G, m, depth, y0, coupled, seed, start):
    """left part of a slice: depths 1..depth, transverse path of m sites, charge at depth 1, transverse position y0.
    Dressed variables w[z][y] (link y -> y+1 at depth z). Rank of the span of words in the transfer matrix with
    prescribed right links, applied to a start vector. Exact arithmetic modulo PR with rational weights."""
    V, mul, inv = G; g = len(V); rng = np.random.default_rng(seed); nv = (m - 1) * depth; d = V.shape[1]
    ch = np.rint(np.trace(V, axis1=1, axis2=2)).astype(np.int64)
    f = 7 + 2 * ch + ch ** 2; P = (5 + ch) if coupled else np.ones(g, dtype=np.int64)     # f > 0 with positive coefficients, P = e^{phi/2}
    rot = np.rint(V).astype(np.int64)
    def half(x, R):                        # x has shape (g,)*nv + (d, columns), R = right links of the plane
        for y in range(m - 1):
            s = [1] * x.ndim; s[y] = g; x = x * (5 + ch)[mul[:, inv[R[y]]]].reshape(s) % PR          # plane to depth 1
            for z in range(depth - 1):
                s = [1] * x.ndim; s[z * (m - 1) + y] = g; s[(z + 1) * (m - 1) + y] = g
                x = x * P[mul[:, inv]].reshape(s) % PR
        return x
    def T(x, R1, R2):
        x = half(x, R2)
        for i in range(nv): x = np.moveaxis(np.tensordot(f[mul[:, inv]], x, axes=(1, i)) % PR, 0, i)
        for z in range(depth):
            for y in range(m):
                out = np.zeros_like(x)
                for t in range(g):
                    u = x
                    for zz in range(z, depth):
                        if y < m - 1: u = np.take(u, mul[t], axis=zz * (m - 1) + y)
                        if y > 0: u = np.take(u, mul[:, inv[t]], axis=zz * (m - 1) + y - 1)
                    if y == y0 and z == 0: u = np.moveaxis(np.tensordot(rot[inv[t]], u, axes=(1, nv)), 0, nv)
                    out = (out + f[t] * u) % PR
                x = out
        return half(x, R1)
    N = g ** nv * d; sh = (g,) * nv
    x = np.ones(sh + (d, d), dtype=np.int64) * np.eye(d, dtype=np.int64) if start == "line" else rng.integers(0, PR, sh + (d, 1))
    B = x.reshape(N, -1); r = B.shape[1]; new = B
    while True:
        Rs = [(rng.integers(0, g, m - 1), rng.integers(0, g, m - 1)) for _ in range(6)]
        cols = np.hstack([T(new.reshape(sh + (d, -1)), a, b).reshape(N, -1) for a, b in Rs])
        if cols.shape[1] > N + 8:          # random combinations keep the size small
            C = rng.integers(0, PR, (cols.shape[1], N + 8)); cols = np.hstack([(sum((cols[:, i:i + 64].astype(float) @ C[i:i + 64, j:j + 256].astype(float)) % PR for i in range(0, cols.shape[1], 64)) % PR).astype(np.int64) for j in range(0, N + 8, 256)])
        B2 = np.hstack([B, cols]); r2 = rank_mod(B2.T)
        if r2 == r or r2 == N: return r2, N
        r = r2; B = B2; new = cols

class Ladder:
    """slice {-n..n} x {0,1} for a finite group, dressed rungs w_{-n..n}, charge indices of rho at (-a,0) and rho* at (c,0)"""
    def __init__(s, G, n, b, rep=None, a=None, c=None):
        s.V, s.mul, s.inv = G; s.g = len(s.V); s.n = n; s.N = 2 * n + 1; s.rep, s.a, s.c = rep, a, c
        ch = np.trace(s.V, axis1=1, axis2=2); f = np.exp(b * ch); s.f = f / f.sum()
        s.K = s.f[s.mul[:, s.inv]]; s.P = np.exp(b * ch / 2)[s.mul[:, s.inv]]
    def half(s, x):
        for i in range(s.N - 1):
            sh = [1] * x.ndim; sh[i] = sh[i + 1] = s.g; x = x * s.P.reshape(sh)
        return x
    def T(s, x):
        x = s.half(x)
        for i in range(s.N): x = np.moveaxis(np.tensordot(s.K, x, axes=(1, i)), 0, i)
        for z in range(-s.n, s.n + 1):
            for y in (0, 1) if z else ():
                out = 0
                for t in range(s.g):
                    u = x
                    for ax in range(0, z + s.n + 1) if z < 0 else range(z + s.n, s.N): u = np.take(u, s.mul[t] if y == 0 else s.mul[:, s.inv[t]], axis=ax)
                    if s.rep is not None and y == 0 and -s.a <= z < 0: u = np.moveaxis(np.tensordot(s.rep[t].T, u, axes=(1, s.N)), 0, s.N)
                    if s.rep is not None and y == 0 and 0 < z <= s.c: u = np.moveaxis(np.tensordot(s.rep[t].T, u, axes=(1, s.N + 1)), 0, s.N + 1)
                    out = out + s.f[t] * u
                x = out
        return s.half(x)

def lanczos_top(T, x, m):                  # largest eigenvalue met by the start vector x
    sh = x.shape; Q = [x.ravel() / np.linalg.norm(x)]; al, be = [], []
    for _ in range(m):
        w = T(Q[-1].reshape(sh)).ravel(); al.append(Q[-1] @ w)
        for _ in range(2):
            M = np.array(Q); w = w - M.T @ (M @ w)
        n = np.linalg.norm(w)
        if n < 1e-11: break
        be.append(n); Q.append(w / n)
    k = len(al); return np.linalg.eigvalsh(np.diag(al) + np.diag(be[:k - 1], 1) + np.diag(be[:k - 1], -1))[-1]

def plain_static(G, n, a, b):
    rng = np.random.default_rng(5); d = G[0].shape[1]
    L = Ladder(G, n, b); Om = np.ones((L.g,) * L.N)
    for _ in range(25): Om = L.T(Om); Om /= np.linalg.norm(Om)
    l0 = lanczos_top(L.T, Om, 8); E = lambda x: -np.log(x / l0)
    P = Ladder(G, n, b, G[0], a, a); H = Ladder(G, n, b, G[0], a, 0); x = Om[..., None, None] * np.eye(d)
    return E(lanczos_top(P.T, x, 14)), E(lanczos_top(P.T, rng.normal(size=x.shape), 45)), E(lanczos_top(H.T, rng.normal(size=x.shape), 45))

def claim2():
    ok = True
    for args, full in ((("S3", 2, 2, 0, True, 1, "line"), True), (("S3", 2, 2, 0, True, 2, "random"), True), (("S3", 3, 1, 1, True, 3, "random"), True), (("D4", 2, 2, 0, True, 1, "line"), True),
                       (("S3", 3, 2, 1, True, 1, "line"), True), (("S3", 2, 2, 0, False, 1, "line"), False), (("S3", 3, 2, 1, False, 1, "line"), False)):
        r, N = word_span(*((G_S3 if args[0] == "S3" else U_D4,) + args[1:])); ok &= (r == N) == full
        print("  %s, %d transverse sites, left depth %d, %s start vector%s: the words span %d of %d dimensions (exact, modulo a prime)" % (args[0], args[1], args[2], args[6], "" if full else ", plaquettes between depth 1 and 2 removed (control)", r, N))
    for name, G, n, a, b in (("S3", U_S3, 1, 1, 0.4), ("S3", U_S3, 1, 1, 1.5), ("D4", U_D4, 1, 1, 0.8), ("S3", U_S3, 2, 1, 0.8), ("S3", U_S3, 2, 2, 0.8), ("S3", U_S3, 2, 2, 1.5)):
        vp, e2, e1 = plain_static(G, n, a, b); ok &= e2 - 1e-7 <= vp <= 2 * e1 + 1e-7
        print("  %s ladder slice {-%d..%d}, b=%s, half width a=%d: E(2a)=%.6f <= Vplain(2a)=%.6f <= 2E(a)=%.6f" % (name, n, n, b, a, e2, vp, 2 * e1))
    for b in (0.7, 1.5):                   # control: Proposition 2, no plaquette joins two sides of a site
        _, out, pl = chain_test(b); G = out[None]; V32 = G[:, 1] ; bad = [a for a in range(1, 31) if 2 * a * pl > 2 * V32[a - 1] + 1e-9]
        ok &= len(bad) > 0 and pl > G[-1, 0] - G[-2, 0] + 0.1
        print("  control, SU(2) chain of Proposition 2, b=%s: the plain loop of spin 3/2 has %.4f per step, the static energy grows by %.4f per step, and Vplain(2a) <= 2E(a) fails from a=%d on" % (b, pl, V32[-1] - V32[-2], bad[0]))
    claim(2, ok, "words fill the whole sector in exact finite models, and E(2a) <= Vplain(2a) <= 2E(a) in finite-group slices (floating point), with failing controls (all groups and infinite volume: written proof)")

def derivative_identity(b, q):             # Lemma 15: int f^q (d/ds f(e^{sX} t)) D(t) dt = -(1/(q+1)) dD(X) int f^{q+1} D dt for SU(2), D = spin 1/2 and spin 1
    sg = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex); X = 1j * (0.3 * sg[0] - 0.7 * sg[1] + 0.5 * sg[2])
    x, wx = np.polynomial.legendre.leggauss(60); psi = (x + 1) * np.pi / 2; c, wc = np.polynomial.legendre.leggauss(12); ph = np.arange(24) * 2 * np.pi / 24
    L1 = R1 = 0; L2 = R2 = 0
    adj = lambda t: np.array([[0.5 * np.trace(sg[i] @ t @ sg[j] @ t.conj().T).real for j in range(3)] for i in range(3)])
    dad = np.array([[0.5 * np.trace(sg[i] @ (X @ sg[j] - sg[j] @ X)).real for j in range(3)] for i in range(3)])
    for p, wp in zip(psi, wx):
        for cc, w2 in zip(c, wc):
            for f1 in ph:
                s = np.sqrt(1 - cc * cc); n = np.array([s * np.cos(f1), s * np.sin(f1), cc]); t = np.cos(p) * np.eye(2) + 1j * np.sin(p) * np.tensordot(n, sg, axes=(0, 0))
                w = wp * w2 * np.sin(p) ** 2 / 48; f = np.exp(b * np.trace(t).real); g = w * f ** q * b * np.trace(X @ t).real * f; h = w * f ** (q + 1); A = adj(t)
                L1 = L1 + g * t; R1 = R1 + h * t; L2 = L2 + g * A; R2 = R2 + h * A
    n1, n2 = abs(R1).max(), abs(R2).max()
    return max(abs(L1 + X @ R1 / (q + 1)).max() / n1, abs(L2 + dad @ R2 / (q + 1)).max() / n2), abs(L1 + X @ R1 / q).max() / n1

def claim3():
    ok = True
    for b, q in ((0.6, 2), (1.3, 2), (0.6, 4)):
        e, c = derivative_identity(b, q); ok &= e < 1e-9 and c > 1e-3
        print("  derivative identity of Lemma 15 for SU(2), b=%s, q=%d: relative error %.1e, with the factor 1/q instead of 1/(q+1) (control) %.1e" % (b, q, e, c))
    for name, G, b in (("S3", U_S3, 0.8), ("S3", U_S3, 1.5), ("D4", U_D4, 0.8)):      # site reflection in a slice {-2..2} x {0,1}
        n = 2 if name == "S3" else 1; d = 2; L = Ladder(G, n, b); Om = np.ones((L.g,) * L.N)
        for _ in range(40): Om = L.T(Om); Om /= np.linalg.norm(Om)
        l0 = np.vdot(Om, L.T(Om)); F = {}
        for p in range(n + 1):
            for p2 in range(p, n + 1):
                S = Ladder(G, n, b, G[0], p, p2); x0 = Om[..., None, None] * np.eye(d) / np.sqrt(d); x = x0; F[p, p2] = [0.0]
                for t in range(6): x = S.T(x) / l0; F[p, p2].append(-np.log(np.vdot(x0, x)))
        bad = 0; cnt = 0
        for (p, p2), f in F.items():
            for t in range(1, 7):
                cnt += 2; bad += f[t] < (F[p, p][t] + F[p2, p2][t]) / 2 - 1e-9; bad += t < 6 and 2 * f[t] < f[t - 1] + f[t + 1] - 1e-9
        ok &= bad == 0
        print("  %s slice {-%d..%d}, b=%s: -log W is concave in the time extent and satisfies the site reflection inequality, %d tests, %d failures" % (name, n, n, b, cnt, bad))
    claim(3, ok, "the derivative identity and the two concavity inequalities behind Theorem 3 hold in the tested cases (Theorem 3 itself: written proof)")

class Z2Torus:                             # slice Z/N x {0,1}, links h(z,y) and v(z), all as signs, weight e^{b U_p}
    def __init__(s, N, b):
        s.N, s.b = N, b; n = 3 * N; s.n = n; I = np.arange(1 << n, dtype=np.int64); s.sg = lambda i: 1 - 2 * ((I >> i) & 1).astype(np.int8)
        V = np.zeros(1 << n)
        for z in range(N): V += b * (s.sg(2 * z) * s.sg(2 * z + 1) * s.sg(2 * N + z) * s.sg(2 * N + (z + 1) % N))
        s.e = np.exp(V / 2); s.th = np.tanh(b)
        s.Om = np.ones(1 << n)
        for _ in range(60): s.Om = s.T(s.Om); s.Om /= np.linalg.norm(s.Om)
        s.l0 = s.Om @ s.T(s.Om)
    def T(s, x):                           # K normalized to 1 on constants
        x = x * s.e
        for i in range(s.n):
            y = x.reshape(-1, 2, 1 << i); a, c = y[:, 0].copy(), y[:, 1].copy(); y[:, 0] = ((1 + s.th) * a + (1 - s.th) * c) / 2; y[:, 1] = ((1 - s.th) * a + (1 + s.th) * c) / 2
        return x * s.e
    def line(s, R):
        x = s.Om.copy()
        for z in range(R): x *= s.sg(2 * z)
        return x

def claim4():
    ok = True; ctl = 0
    for b in (0.3, 0.6, 1.0):
        fl, st = {}, {}
        for N in (3, 4, 5, 6):
            m = Z2Torus(N, b); fl[N] = -np.log(lanczos_top(m.T, m.line(N), 20) / m.l0); f = {}
            for R in range(1, N + 1):
                x0 = m.line(R); x = x0; f[R] = [0.0]
                for t in range(6): x = m.T(x) / m.l0; f[R].append(-np.log(x0 @ x))
                if N == 6 and R < N: st[R] = -np.log(lanczos_top(m.T, x0, 20) / m.l0)
            for R in f:
                for t in range(1, 7):
                    ok &= f[R][t] >= R * t * fl[N] / N - 1e-9; ctl += f[R][t] < 1.3 * R * t * fl[N] / N
                    if N % 2 == 0 and 1 < R < N: ok &= 2 * f[R][t] >= f[R - 1][t] + f[R + 1][t] - 1e-9
        dif = [st[R] - fl[R] for R in (3, 4, 5)]; ok &= max(map(abs, dif)) < 1
        print("  Z2, slices Z/N x {0,1}, b=%s: flux energies for N=3..6: %s, static energy minus flux energy at R=3,4,5: %s" % (b, " ".join("%.5f" % fl[N] for N in sorted(fl)), " ".join("%.5f" % x for x in dif)))
    ok &= ctl > 0
    print("  W(R,T) <= exp(-R T e_N/N) at all R <= N, T <= 6, and concavity in R for even N. Control: with 1.3 e_N the bound fails in %d cases" % ctl)
    claim(4, ok, "the flux bound of Theorem 4 (constant 0 for Z2) and the bounded difference of flux and static energies in an exactly solvable small model (floating point, all groups: written proof)")

def claim1():
    for f in (part_a, part_b, part_c, part_d): f()
    claim(1, all(PART["1" + x] for x in "abcd"), "the comparison identity, the site lemma, the weight bounds and the filling hold in all tested cases (Theorem 1 for all groups and slices: written proof)")

def claim6():
    part_6()
    claim(6, PART["6"], "in d=2 the comparison fails linearly in the distance at the tested couplings and labels (every semisimple group and b: written proof)")

for f in (claim1, claim2, claim3, claim4, claim5, claim6): f()
GOOD = all(RES.values()) and sorted(RES) == [1, 2, 3, 4, 5, 6]
print("ALL PASS" if GOOD else "FAILED")
sys.exit(0 if GOOD else 1)
