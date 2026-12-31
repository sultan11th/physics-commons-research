#!/usr/bin/env python3
"""Checks for: two-sided bounds on the connective constant mu(1,r) of weighted square-lattice SAWs.

  python3 -I verify.py               all claims, one line per claim, exit code 0 only if all pass
  python3 -I verify.py --part NAME   one part: algebra, matrix, memory, lower:J, upper:J  (J = 0..3)
  python3 -I verify.py --r 2/5       certified rational bracket for another rational ratio

Floating point is used only to propose vectors.  Every accepted inequality is tested in integers."""
import sys, time
from fractions import Fraction as Fr
from array import array
from functools import lru_cache
from itertools import product
import numpy as np
from scipy.sparse import csr_matrix

RS = [Fr(1, 10), Fr(1, 4), Fr(1, 2), Fr(3, 4)]
SPAN, MEM = 12, 20
# printed brackets, in units of 10^-6 (these are the digits of the README)
LOW = [1235314, 1521979, 1926339, 2286368]
UPP = [1258417, 1553221, 1968626, 2338521]
MASS = [('1.000006', '1.000025'), ('1.000001', '1.000014'), ('1.000003', '1.000014'), ('1.0000001', '1.00001')]
HE = [(1284577, 1284578), (1594024, 1594025), (2023183, 2023184), (2403980, 2403981)]
M6 = 10**6
# independent enumeration (src/bridge_enum.cpp, all coefficients in runs/bridges23.txt), bridges of span 1..12 with at
# most 23 steps: their number, and the sum of 3^horizontal 5^vertical modulo 2^61 - 1
B23 = [(45, 470715894125),
       (185351, 388015041867500575),
       (4922609, 617905489949107311),
       (23994223, 438247162662838402),
       (56593705, 139883219482426362),
       (95670631, 409177259931858682),
       (136341297, 1407735210275800324),
       (172406917, 1697112754767644617),
       (196164461, 645087025784512704),
       (200531105, 972377051291399302),
       (182228407, 2254187459951877545),
       (144635793, 2195942796687052822)]
# independent enumeration (src/enum.cpp, all coefficients in runs/enum21.txt), SAWs with n = 1..21 steps: their number,
# and the sum of 5^vertical modulo 2^31 - 1
C21 = [(4, 12),
       (12, 92),
       (36, 732),
       (100, 5572),
       (284, 42612),
       (780, 318652),
       (2172, 2403492),
       (5916, 17808732),
       (16268, 133062372),
       (44100, 980757812),
       (120292, 835465311),
       (324932, 1914170364),
       (881500, 1700914731),
       (2374444, 734502110),
       (6416596, 221632124),
       (17245332, 1339877605),
       (46466676, 2076844132),
       (124658732, 825092066),
       (335116620, 723413821),
       (897697164, 1287577280),
       (2408806028, 1054107590)]
DX, DY = (1, 0, -1, 0), (0, 1, 0, -1)
T0 = time.time()

def say(*a):
    print(*a, flush=True)

# ---------------------------------------------------------------- strip transfer matrix (vertical bridges)
# Frontier word: S+1 plugs, 3 bits each. 0 none, 1 "(", 2 ")", 3 joined to the start, 4 joined to the end.
# Edge class of a transition: 0 none, 1 along the strip (z), 2 across the strip (q = r z), 3 both.
def partner(s, p):
    d = 3 if (s >> p) & 7 == 1 else -3
    c = 0
    while True:
        w = (s >> p) & 7
        if w == 1: c += 1
        elif w == 2: c -= 1
        if c == 0: return p
        p += d

@lru_cache(maxsize=None)
def strip(S):
    """layers[i] = (from, to, class) arrays for site i+1 of a row, finals[i] = (from, class 0), sizes."""
    ids = [dict() for _ in range(S)]
    lst = [[] for _ in range(S)]
    tr = [(array('i'), array('i'), array('b')) for _ in range(S)]
    fin = [array('i') for _ in range(S)]
    ids[0][0] = 0; lst[0].append(0)
    done = [0] * S
    m3 = sum(1 << (3 * k) for k in range(S + 1))
    while any(done[i] < len(lst[i]) for i in range(S)):
        for i in range(1, S + 1):
            L = lst[i - 1]; F, T, E = tr[i - 1]; fi = fin[i - 1]
            last = i == S
            ni = 0 if last else i
            D, N = ids[ni], lst[ni]
            pa, pb = 3 * (i - 1), 3 * i
            j = done[i - 1]
            while j < len(L):
                s = L[j]
                a, b = (s >> pa) & 7, (s >> pb) & 7
                z = s & ~((7 << pa) | (7 << pb))
                lo, hi1, hi2 = s & m3, (s >> 1) & m3, (s >> 2) & m3
                cs = i == 1 and not (lo & hi1)     # start may be placed here
                ce = last and not hi2              # end may be placed here
                out = []; comp = False
                if not a and not b:
                    if not (last and z == 0): out.append((z, 0))
                    out.append((z | 1 << pa | 2 << pb, 3))
                    if cs: out.append((z | 3 << pa, 1)); out.append((z | 3 << pb, 2))
                    if ce: out.append((z | 4 << pa, 1))
                    comp = cs and ce
                elif not a or not b:
                    v = a or b; p = pa if a else pb
                    out.append((z | v << pa, 1)); out.append((z | v << pb, 2))
                    if cs:
                        if v == 4: comp = True
                        else:
                            q = partner(s, p); out.append((z & ~(7 << q) | 3 << q, 0))
                    if ce:
                        if v == 3: comp = True
                        else:
                            q = partner(s, p); out.append((z & ~(7 << q) | 4 << q, 0))
                elif a == 1 and b == 2: pass       # would close a loop
                elif a >= 3 and b >= 3: comp = True
                elif a >= 3:
                    q = partner(s, pb); out.append((z & ~(7 << q) | a << q, 0))
                elif b >= 3:
                    q = partner(s, pa); out.append((z & ~(7 << q) | b << q, 0))
                elif a == 2 and b == 1: out.append((z, 0))
                elif a == 1:
                    q = partner(s, pb); out.append((z & ~(7 << q) | 1 << q, 0))
                else:
                    q = partner(s, pa); out.append((z & ~(7 << q) | 2 << q, 0))
                if comp and z == 0: fi.append(j)
                for t, e in out:
                    if last:
                        if (t >> pb) & 7: continue
                        t <<= 3
                        if t == 0: continue
                    k = D.get(t)
                    if k is None:
                        k = D[t] = len(N); N.append(t)
                    F.append(j); T.append(k); E.append(e)
                j += 1
            done[i - 1] = j
    return tr, fin, [len(x) for x in lst]

def strip_series(S, nmax):
    """exact coefficients {(horizontal, vertical): count} of B_S up to total length nmax."""
    tr, fin, n = strip(S)
    adj = []
    for F, T, E in tr:
        d = {}
        for f, t, e in zip(F, T, E): d.setdefault(f, []).append((t, e))
        adj.append(d)
    cost = [(0, 0), (1, 0), (0, 1), (1, 1)]
    res, cur = {}, {(0, 0, 0): 1}
    while cur:
        for i in range(S):
            fs, nxt = set(fin[i]), {}
            for (s, h, v), c in cur.items():
                if s in fs: res[h, v + 1] = res.get((h, v + 1), 0) + c
                for t, e in adj[i].get(s, ()):
                    a, b = h + cost[e][0], v + cost[e][1]
                    if a + b + 1 <= nmax: nxt[t, a, b] = nxt.get((t, a, b), 0) + c
            cur = nxt
    return res

def brute_bridges(nmax):
    """direct enumeration of vertical bridges: {span: {(h, v): count}}, and the irreducible ones."""
    allb, irr = {}, {}
    path = [(0, 0)]; occ = {(0, 0)}
    def rec(h, v, top):
        x, y = path[-1]
        if y == top and y > 0:
            d = allb.setdefault(y, {}); d[h, v] = d.get((h, v), 0) + 1
            cut = False
            for lev in range(1, y):
                if sum(1 for a, b in zip(path, path[1:]) if {a[1], b[1]} == {lev, lev + 1}) == 1: cut = True
            if not cut:
                d = irr.setdefault(y, {}); d[h, v] = d.get((h, v), 0) + 1
        if h + v == nmax: return
        for e in range(4):
            p = (x + DX[e], y + DY[e])
            if p[1] <= 0 or p in occ: continue
            path.append(p); occ.add(p)
            rec(h + (e % 2 == 0), v + (e % 2), max(top, p[1]))
            path.pop(); occ.remove(p)
    rec(0, 0, 0)
    return allb, irr

# ---------------------------------------------------------------- certified strip sums
SC = 54            # vectors are integers in units of 2^-54
WB = 31            # weights are integers in units of 2^-31
MASK = (1 << WB) - 1

def scaled(w, x, up):
    """floor or ceil of w*x/2^31 for 0 <= w < 2^62, 0 <= x <= 2^31, exact in int64 (x = 2^31 is the weight 1)."""
    lo = (w & MASK) * x
    if up: lo = lo + MASK
    return (w >> WB) * x + (lo >> WB)

class Strip:
    def __init__(self, S):
        tr, fin, self.n = strip(S)
        self.S, self.lay = S, []
        for i in range(S):
            F, T, E = (np.frombuffer(a, dtype=t) for a, t in zip(tr[i], (np.int32, np.int32, np.int8)))
            m = self.n[(i + 1) % S]
            if len(T) == 0:
                self.lay.append((F, T, E, T, T, m)); continue
            o = np.argsort(T, kind='stable'); F, T, E = F[o], T[o], E[o]
            st = np.flatnonzero(np.r_[True, T[1:] != T[:-1]])
            self.lay.append((F, T, E, st, T[st], m))
        self.fin = [np.frombuffer(a, dtype=np.int32) if len(a) else np.zeros(0, np.int32) for a in fin]
        self.maxdeg = max([1] + [int(np.diff(np.r_[l[3], len(l[1])]).max()) for l in self.lay if len(l[1])])

    def bounds(self, z, r):
        """rational lo <= C_S(z) <= hi, C_S = weighted walks inside the strip."""
        S = self.S; q = r * z
        ex = [Fr(1), z, q, z * q]
        wl = [int(x * 2**WB) for x in ex]
        wu = [-int(-(x * 2**WB) // 1) for x in ex]
        assert all(0 <= Fr(a, 2**WB) <= x <= Fr(b, 2**WB) for a, x, b in zip(wl, ex, wu))
        res = []
        for up in (True, False):                   # the upper vector is also needed for the lower bound
            w = np.array(wu if up else wl, dtype=np.int64)
            eps = 2.0**(5 - SC); infl = 1 + 1e-11 if up else 1 - 1e-11
            mats = [csr_matrix((w[E] / 2.0**WB * infl, (T, F)), shape=(m, self.n[i]))
                    for i, (F, T, E, _, _, m) in enumerate(self.lay)]
            x = [np.zeros(k) for k in self.n]
            for it in range(4000):
                old = x[0]
                for i in range(S):
                    y = mats[i] @ x[i]
                    if (i + 1) % S == 0: y[0] += 1.0
                    y = y + eps if up else np.maximum(y - eps, 0.0)
                    if y.max() > 2.0**(61 - SC): raise RuntimeError('strip sum too large')
                    if i + 1 < S: x[i + 1] = y
                x[0] = y
                if it > 3 and np.max(np.abs(y - old)) < 2.0**-48 * max(1.0, y.max()): break
            else: raise RuntimeError('no convergence')
            # one more sweep so that all layers belong to the same vector
            for i in range(S - 1):
                y = mats[i] @ x[i]; x[i + 1] = y + eps if up else np.maximum(y - eps, 0.0)
            X = [np.floor(v * 2.0**SC).astype(np.int64) for v in x]
            self.top = max(float(v.max()) for v in x)
            assert self.top < 2.0**(61 - SC) and min(int(v.min()) for v in X) >= 0
            # exact test: up: X >= source + X T + 1 unit ; down: X <= source + X T
            for i in range(S):
                F, T, E, st, tt, m = self.lay[i]
                rhs = np.zeros(m, dtype=np.int64)
                if len(T):
                    c = scaled(X[i][F], w[E], up)
                    # no int64 overflow: the floating-point sums (relative error below 1e-12) stay under 2^61
                    assert np.add.reduceat(c.astype(np.float64), st).max() < 2.0**61
                    rhs[tt] = np.add.reduceat(c, st)
                if (i + 1) % S == 0: rhs[0] += 1 << SC
                Y = X[(i + 1) % S]
                ok = np.all(Y >= rhs + 1) if up else np.all(Y <= rhs)
                if not ok: raise RuntimeError('certificate rejected (S=%d, upper=%s)' % (S, up))
            res.append(Fr(sum(int(X[i][self.fin[i]].sum(dtype=object)) if len(self.fin[i]) else 0
                              for i in range(S)), 2**SC))
        return res[1], res[0]

_strips = {}
def get_strip(S):
    if S not in _strips: _strips[S] = Strip(S)
    return _strips[S]

def renewal_mass(L, r, S):
    """certified lower bound of A_1+...+A_S at z = 1/L."""
    z = 1 / L; q = r * z
    Bl, Bu, Al, Au = [Fr(1)], [Fr(1)], [Fr(0)], [Fr(0)]
    for s in range(1, S + 1):
        lo, hi = get_strip(s).bounds(z, r)
        Bl.append(q * lo); Bu.append(q * hi)
        Al.append(max(Fr(0), Bl[s] - sum(Au[i] * Bu[s - i] for i in range(1, s))))
        Au.append(Bu[s] - sum(Al[i] * Bl[s - i] for i in range(1, s)))
    return sum(Al), sum(Au)

# ---------------------------------------------------------------- memory automaton
def automaton(k):
    """states: forbidden sites near the head with remaining time, up to the reflections of the two axes."""
    code = lambda x, y, m: (x + 32) << 12 | (y + 32) << 6 | m
    tab = {}
    for e in range(4):
        for fx in (1, -1):
            for fy in (1, -1):
                t = {}
                for x in range(-k, k + 1):
                    for y in range(-k + abs(x), k - abs(x) + 1):
                        for m in range(1, k):
                            X, Y = x - DX[e], y - DY[e]
                            t[code(x, y, m)] = code(fx * X, fy * Y, m - 1) if abs(X) + abs(Y) <= m - 1 else 0
                tab[e, fx, fy] = t
    # after step e reflect so that the last step points in a positive direction. One free reflection remains.
    opts = []
    for e in range(4):
        fx = [DX[e]] * 2 if DX[e] else [1, -1]
        fy = [DY[e]] * 2 if DY[e] else [1, -1]
        new = code(-abs(DX[e]), -abs(DY[e]), k - 1)
        opts.append(tuple((tab[e, a, b].__getitem__, new) for a, b in zip(fx, fy)))
    hit = [{code(DX[e], DY[e], m) for m in range(1, k)} for e in range(4)]
    ids = {(): 0}; lst = [()]; nxt = array('i')
    j = 0
    while j < len(lst):
        s = lst[j]; j += 1
        for e in range(4):
            if not hit[e].isdisjoint(s): nxt.append(-1); continue
            best = None
            for g, new in opts[e]:
                t = [c for c in map(g, s) if c]; t.append(new); t.sort(); t = tuple(t)
                if best is None or t < best: best = t
            i = ids.get(best)
            if i is None: i = ids[best] = len(lst); lst.append(best)
            nxt.append(i)
    return np.frombuffer(nxt, dtype=np.int32).reshape(-1, 4)

def upper_vector(nx, r, sweeps=3000, tol=2e-8):
    n = len(nx); rows, cols, val = [], [], []
    for e in range(4):
        ok = np.flatnonzero(nx[:, e] >= 0)
        rows.append(ok); cols.append(nx[ok, e]); val.append(np.full(len(ok), float(r) if e % 2 else 1.0))
    A = csr_matrix((np.concatenate(val), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
    v = np.ones(n)
    for it in range(sweeps):
        w = A @ v
        if it % 20 == 19:
            q = w / v
            if q.max() - np.median(q) < tol: break
        v = w + 0.3 * w.max() / v.max() * v; v /= v.max()
    return v, float((A @ v / v).max())

def upper_check(nx, v, r, lam, repairs=60):
    """exact test of T V <= lam V with V a positive integer vector, lam in units of 10^-6.
    V starts as the rounded float vector and is raised where the test fails (V = ceil(T V / lam))."""
    V = np.floor(v * 2.0**32).astype(np.int64) + 1
    p, q = r.numerator, r.denominator
    assert 2 * (p + q) * M6 < 2**29 and lam * q < 2**29
    for _ in range(repairs):
        assert int(V.max()) <= 2**33 and int(V.min()) >= 1        # keeps all products below 2^62
        s = np.zeros(len(nx), dtype=np.int64)
        for e in range(4):
            t = nx[:, e]
            s += np.where(t >= 0, V[np.maximum(t, 0)], 0) * (p if e % 2 else q)
        s *= M6
        if np.all(s <= lam * q * V): return True
        V = np.maximum(V, -(-s // (lam * q)))
    return False

# ---------------------------------------------------------------- the (4,10) matrix
def alm410():
    walks = []
    def rec(path, dirs, n):
        if len(dirs) == n: walks.append(tuple(dirs)); return
        x, y = path[-1]
        for e in range(4):
            p = (x + DX[e], y + DY[e])
            if p in path: continue
            path.append(p); dirs.append(e); rec(path, dirs, n); path.pop(); dirs.pop()
    rec([(0, 0)], [], 4); four = {w: i for i, w in enumerate(walks)}
    walks = []; rec([(0, 0)], [], 10)
    G = np.zeros((100, 100, 7), dtype=np.int64)
    for w in walks: G[four[w[:4]], four[w[-4:]], sum(e % 2 for e in w[4:])] += 1
    return four, G, len(walks)

def simple(ds):
    p = (0, 0); seen = {p}
    for e in ds:
        p = (p[0] + DX[e], p[1] + DY[e])
        if p in seen: return False
        seen.add(p)
    return True

# ---------------------------------------------------------------- parts
def series_sub(B, nmax):
    """A_s from B_s = sum A_i B_{s-i}, truncated polynomials."""
    A = {}
    for s in sorted(B):
        d = dict(B[s])
        for i in range(1, s):
            for (a, b), c in A[i].items():
                for (h, v), k in B[s - i].items():
                    if a + b + h + v <= nmax: d[a + h, b + v] = d.get((a + h, b + v), 0) - c * k
        A[s] = {k: c for k, c in d.items() if c}
    return A

def part_algebra():
    import sympy as sp
    nmax = 13
    allb, irr = brute_bridges(nmax)
    ok = True
    top = 6
    TM = {s: strip_series(s, nmax) for s in range(1, top + 1)}
    ok &= all(TM[s] == allb[s] for s in TM)
    say('  strip matrix = direct enumeration of bridges, spans 1-%d, length <= %d:' % (top, nmax), ok)
    mod, good = 2**61 - 1, []
    for s in range(1, SPAN + 1):
        c = strip_series(s, 23)
        good.append((sum(c.values()), sum(n * pow(3, h, mod) * pow(5, v, mod) for (h, v), n in c.items()) % mod) == B23[s - 1])
    ok &= all(good)
    say('  strip matrix = independent enumeration, spans 1-%d, length <= 23 (count and weighted sum):' % SPAN, all(good))
    A = series_sub(TM, nmax)
    k = all(A[s] == irr.get(s, {}) for s in A); ok &= k
    say('  renewal subtraction = direct count of irreducible bridges:', k)
    rng = np.random.default_rng(1)
    w = np.r_[rng.integers(0, 2**62, 20000), rng.integers(0, 2**33, 20000), 0, 1, 2**31 - 1, 2**31, 2**62 - 1,
              rng.integers(0, 2**62, 20000), 0, 1, 2**31 - 1, 2**31, 2**62 - 1]
    x = np.r_[rng.integers(0, 2**31, 40000), 2**31 - 1, 2**31 - 1, 2**31 - 1, 1, 2**31 - 1,
              np.full(20005, 2**31)]
    k = all(int(a) == (int(u) * int(y)) >> 31 and int(b) == -((-int(u) * int(y)) >> 31)
            for u, y, a, b in zip(w, x, scaled(w, x, False), scaled(w, x, True))); ok &= k
    say('  rounded products agree with exact integer arithmetic on %d cases, weight 1 included:' % len(w), k)
    z, q, r, m = sp.symbols('z q r m')
    a = z / (1 - z); F = z * (1 + z + z**2) / ((1 - z)**2 * (1 + z))
    A1 = q * (1 + z) / (1 - z); A2 = 2 * q**4 * F**2 / (1 - q**2 * a**2)
    for s, f in ((1, A1), (2, A2)):
        # z -> t z, q -> t q marks the length. Compare all coefficients up to nmax.
        n_, d_ = sp.fraction(sp.together(f)); n_, d_ = sp.Poly(n_, z, q), sp.Poly(d_, z, q)
        lhs = {}
        for (i, j), c in d_.terms():
            for (h, v), k in irr[s].items():
                if i + j + h + v <= nmax: lhs[i + h, j + v] = lhs.get((i + h, j + v), 0) + int(c) * k
        rhs = {(i, j): int(c) for (i, j), c in n_.terms() if i + j <= nmax}
        k = {x: c for x, c in lhs.items() if c} == {x: c for x, c in rhs.items() if c}; ok &= k
        say('  closed form of A_%d matches the enumeration up to length %d:' % (s, nmax), k)
    P = (1 + r + sp.sqrt(1 + 6 * r + r**2)) / 2
    k = sp.simplify(sp.expand(P**2 - (1 + r) * P - r)) == 0 and \
        sp.simplify(sp.together(A1.subs(q, r * z).subs(z, 1 / m) - 1) * m * (m - 1) + (m**2 - (1 + r) * m - r)) == 0
    ok &= bool(k); say('  A_1 = 1 is m^2 - (1+r) m - r = 0 with root P(r):', bool(k))
    bad = dict(TM[2]); bad[2, 4] = bad.get((2, 4), 0) + 1
    k = series_sub({1: TM[1], 2: bad}, nmax)[2] != irr[2]; ok &= k
    say('  negative control, one wrong coefficient is detected:', k)
    return bool(ok)

def automaton_counts(k, nmax):
    """{(n, v): number of memory-k walks with n steps, v vertical} from the automaton."""
    nx = automaton(k); cur = {(0, 0): 1}; res = {}
    for n in range(1, nmax + 1):
        new = {}
        for (s, v), c in cur.items():
            for e in range(4):
                t = int(nx[s, e])
                if t >= 0: new[t, v + e % 2] = new.get((t, v + e % 2), 0) + c
        cur = new
        for (s, v), c in cur.items(): res[n, v] = res.get((n, v), 0) + c
    return res

def direct_counts(k, nmax):
    """the same numbers by listing the walks: no site is visited twice within k steps."""
    res = {}
    def rec(path, v):
        n = len(path) - 1
        if n: res[n, v] = res.get((n, v), 0) + 1
        if n == nmax: return
        x, y = path[-1]
        for e in range(4):
            p = (x + DX[e], y + DY[e])
            if p in path[-k:]: continue
            path.append(p); rec(path, v + e % 2); path.pop()
    rec([(0, 0)], 0)
    return res

def part_matrix():
    four, G, n10 = alm410(); ok = len(four) == 100 and n10 == 44100
    pat = (G.sum(axis=2) > 0).astype(np.int64)
    k = bool(np.all(pat @ pat > 0)); ok &= k
    say('  4-step walks %d, 10-step walks %d, square of the zero pattern of G has no zero:' % (len(four), n10), k)
    # a 16-step walk with self-avoiding first and last 10 steps that contains a loop of 10 steps
    loop = (0, 0, 0, 1, 1, 2, 2, 2, 3, 3); wit = None
    for pre in product(range(4), repeat=3):
        for suf in product(range(4), repeat=3):
            w = pre + loop + suf
            if simple(w[:10]) and simple(w[-10:]) and not simple(w[3:13]): wit = w; break
        if wit: break
    ok &= wit is not None; say('  witness for the strict inequality:', ''.join('ENWS'[e] for e in wit))
    # a test with memory k says something beyond SAWs only for more than k + 1 steps
    k = all(automaton_counts(m, n) == direct_counts(m, n) for m, n in ((4, 10), (6, 10), (8, 12), (12, 14))); ok &= k
    say('  automaton counts = direct counts of memory-k walks, (k, steps) = (4,10), (6,10), (8,12), (12,14):', k)
    k = automaton_counts(6, 10) != direct_counts(8, 10); ok &= k
    say('  negative control, memory 6 and memory 8 counts differ:', k)
    he = True
    for r, (lo, hi) in zip(RS, HE):
        p, q = r.numerator, r.denominator
        H = sum(G[:, :, v].astype(object) * (p**v * q**(6 - v)) for v in range(7))
        Hf = H.astype(float); x = np.ones(100)
        for _ in range(300): x = Hf @ x; x /= x.max()
        X = np.array([int(c * 2**40) for c in x], dtype=object); Y = H.dot(X)
        # lo^6 X < G X < hi^6 X, strictly, componentwise
        a = all(X > 0) and all(y * M6**6 > lo**6 * q**6 * c for y, c in zip(Y, X)) \
            and all(y * M6**6 < hi**6 * q**6 * c for y, c in zip(Y, X))
        he &= a
    say('  sixth roots of the Perron roots of G lie in the four stated brackets:', he)
    return bool(ok), bool(he)

def long_counts(nx, nmax):
    """for n = 1..nmax: number of accepted n-step walks, and the sum of 5^vertical modulo 2^31 - 1 (int64)."""
    p = 2**31 - 1; ok = nx >= 0; ix = np.maximum(nx, 0)
    x = np.ones(len(nx), dtype=np.int64); y = x.copy(); res = []
    for n in range(nmax):                          # 4^21 < 2^63, so the numbers do not overflow
        x = sum(np.where(ok[:, e], x[ix[:, e]], 0) for e in range(4))
        y = sum(np.where(ok[:, e], y[ix[:, e]], 0) * (5 if e % 2 else 1) for e in range(4)) % p
        res.append((int(x[0]), int(y[0])))
    return res

def part_memory(nx):
    """the automaton of the certificate forbids all loops of at most 20 steps, so up to 21 steps it accepts exactly the SAWs."""
    ok = long_counts(nx, 21) == C21
    say('  memory %d automaton accepts exactly the SAWs up to 21 steps (independent enumeration):' % MEM, ok)
    k = long_counts(automaton(18), 20); c = k[:19] == C21[:19] and k[19][0] > C21[19][0]; ok &= c
    say('  negative control, memory 18 accepts %d walks of 20 steps against %d SAWs:' % (k[19][0], C21[19][0]), c)
    return bool(ok)

def part_lower(r, L, control=False):
    lo, hi = renewal_mass(Fr(L, M6), r, SPAN)
    say('  r=%s  L=%.6f  renewal mass up to span %d in [%.9f, %.9f]' % (r, L / M6, SPAN, float(lo) - 5e-10, float(hi) + 5e-10))
    a, b = MASS[RS.index(r)]
    ok = lo >= 1 and Fr(a) <= lo and hi <= Fr(b)     # the table of proof.md, Section 2
    say('  inside the printed bounds %s and %s: %s' % (a, b, ok))
    if control:
        l2, h2 = renewal_mass(Fr(L + 200, M6), r, SPAN); k = h2 < 1; ok &= k
        say('  negative control, L + 0.0002 has mass below 1 and is not accepted:', k)
    return bool(ok)

def part_upper(nx, r, U, control=False):
    v, est = upper_vector(nx, r)
    ok = upper_check(nx, v, r, U)
    say('  r=%s  U=%.6f  states %d  T V <= U V: %s' % (r, U / M6, len(nx), ok))
    if control:
        k = not upper_check(nx, v, r, U - 100); ok &= k
        say('  negative control, U - 0.0001 is rejected:', k)
    return bool(ok)

def comparisons():
    ok = True
    for r, l, u, (h, _) in zip(RS, LOW, UPP, HE):
        L = Fr(l, M6); mk = Fr(2**64, 7005116370000000000)
        a = L * L - (1 + r) * L - r > 0          # L > P(r), the positive root
        b = L * L > r * mk * mk                  # L > sqrt(r) mu_K
        c = L < Fr(u, M6) < Fr(h, M6)            # U below the lower end of the (4,10) bracket
        ok &= a and b and c
        say('  r=%s  L > span-1: %s  L > sqrt(r) mu_K: %s  L < U < (4,10): %s' % (r, a, b, c))
    for r, l, u, w, meets in zip(RS, LOW, UPP, (Fr(1, 40), Fr(1, 30), Fr(1, 30), Fr(1, 30)), (True, True, False, False)):
        d = Fr(u - l, M6); ok &= (d <= w) == meets   # the target is met at 1/10 and 1/4 and missed at 1/2 and 3/4
        say('  r=%s  width U - L = %.6f  target %s  met: %s' % (r, float(d), w, d <= w))
    return ok

def root2(r):
    """L_2(r) in floating point: 1/z with A_1 + A_2 = 1."""
    r = float(r); lo, hi = 0.0, 1.0
    for _ in range(100):
        z = (lo + hi) / 2; q = r * z; a = z / (1 - z); F = z * (1 + z + z * z) / ((1 - z)**2 * (1 + z))
        if q * a < 1 and q * (1 + z) / (1 - z) + 2 * q**4 * F * F / (1 - q * q * a * a) < 1: lo = z
        else: hi = z
    return 1 / hi

def search(r):
    """propose a bracket (bisection with the exact routine), then certify it."""
    global SC
    if not (Fr(1, 20) <= r <= 1 and r.numerator + r.denominator <= 268):
        raise SystemExit('use r = p/q with 1/20 <= r <= 1 and p + q <= 268. For r > 1 use mu(1,r) = r mu(1,1/r).')
    if r < Fr(1, 10): SC = 50                      # larger strip sums need more room
    nx = automaton(14); v, est = upper_vector(nx, r); U = int(est * M6) + 2
    assert upper_check(nx, v, r, U)
    S = 8; lo, hi = int(root2(r) * M6) - 1, U
    while hi - lo > 1:
        mid = (lo + hi) // 2
        try: good = renewal_mass(Fr(mid, M6), r, S)[0] >= 1
        except RuntimeError: good = True          # sums diverge at 1/mid. The final value is certified below.
        if good: lo = mid
        else: hi = mid
    assert renewal_mass(Fr(lo, M6), r, S)[0] >= 1
    say('r = %s: %d/10^6 <= mu(1,r) <= %d/10^6 (certified, span %d, memory 14)' % (r, lo, U, S))

def main(argv):
    if argv[:1] == ['--r']: search(Fr(argv[1])); return 0
    part = argv[1] if argv[:1] == ['--part'] else None
    if part:
        name, _, j = part.partition(':')
        if name == 'algebra': ok = part_algebra()
        elif name == 'matrix': ok = all(part_matrix())
        elif name == 'memory': ok = part_memory(automaton(MEM))
        elif name == 'lower': ok = part_lower(RS[int(j)], LOW[int(j)], j == '3')
        elif name == 'upper': ok = part_upper(automaton(MEM), RS[int(j)], UPP[int(j)], j == '3')
        say('part', part, 'PASS' if ok else 'FAIL', '%.0f s' % (time.time() - T0)); return 0 if ok else 1
    res = []
    def claim(n, ok, text):
        res.append(ok); say('CLAIM %d: %s  %s  [%.0f s]' % (n, 'PASS' if ok else 'FAIL', text, time.time() - T0))
    claim(1, part_algebra(), 'finite facts behind the lower bound for all r (the theorem itself is proved in proof.md)')
    mat, he = part_matrix()
    claim(2, mat, 'finite facts behind U_k(r) < (4,10) bound for all r (the theorem itself is proved in proof.md)')
    claim(3, all([part_lower(r, l, r == RS[3]) for r, l in zip(RS, LOW)]), 'certified lower bounds at r = 1/10, 1/4, 1/2, 3/4')
    nx = automaton(MEM)
    mem = part_memory(nx)
    claim(4, mem and all([part_upper(nx, r, u, r == RS[3]) for r, u in zip(RS, UPP)]), 'certified upper bounds at r = 1/10, 1/4, 1/2, 3/4')
    claim(5, he and comparisons(), 'the comparisons hold with strict inequality, and the width targets are met at r = 1/10 and 1/4 (not at 1/2 and 3/4)')
    say('ALL PASS' if all(res) else 'SOME CLAIM FAILED')
    return 0 if all(res) else 1

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
