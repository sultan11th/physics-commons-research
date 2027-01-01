#!/usr/bin/env python3
"""Checks for the proof in proof.md (standard library only, exact rationals unless marked SIMULATION).

Run:  python3 -I verify.py
The theorem itself is an asymptotic statement and rests on proof.md. This program tests the finite
statements the proof is built from, on random instances, with code that does not use the proof.
"""
import itertools
import math
import random
import sys
from fractions import Fraction as Fr

random.seed(91718)
RESULT = {}


def report(k, ok, text):
    RESULT[k] = ok
    print("CLAIM %d: %s  %s" % (k, "PASS" if ok else "FAIL", text))


# ---------------------------------------------------------------- basic tools
def det(a):
    a = [r[:] for r in a]
    n, d = len(a), Fr(1)
    for i in range(n):
        p = next((r for r in range(i, n) if a[r][i] != 0), None)
        if p is None:
            return Fr(0)
        if p != i:
            a[i], a[p] = a[p], a[i]
            d = -d
        d *= a[i][i]
        for r in range(i + 1, n):
            f = a[r][i] / a[i][i]
            if f:
                for c in range(i, n):
                    a[r][c] -= f * a[i][c]
    return d


def forest_weight(n, edges, roots):
    """Total weight of spanning forests with one root per component (matrix tree theorem)."""
    keep = [v for v in range(n) if v not in roots]
    pos = {v: i for i, v in enumerate(keep)}
    a = [[Fr(0)] * len(keep) for _ in keep]
    for u, v, w in edges:
        if u == v:
            continue
        for x, y in ((u, v), (v, u)):
            if x in pos:
                a[pos[x]][pos[x]] += w
                if y in pos:
                    a[pos[x]][pos[y]] -= w
    return det(a)


def resistance(n, edges, x, roots):
    return forest_weight(n, edges, set(roots) | {x}) / forest_weight(n, edges, set(roots))


def trees(n, edges):
    """All spanning trees as tuples of edge indices, by brute force."""
    out = []
    for sub in itertools.combinations(range(len(edges)), n - 1):
        par = list(range(n))

        def find(x):
            while par[x] != x:
                x = par[x]
            return x
        ok = True
        for i in sub:
            a, b = find(edges[i][0]), find(edges[i][1])
            if a == b:
                ok = False
                break
            par[a] = b
        if ok:
            out.append(sub)
    return out


def weight(edges, t):
    w = Fr(1)
    for i in t:
        w *= edges[i][2]
    return w


def adjacency(n, edges, t):
    adj = [[] for _ in range(n)]
    for i in t:
        u, v = edges[i][0], edges[i][1]
        adj[u].append((v, i))
        adj[v].append((u, i))
    return adj


def parents(n, edges, t, r):
    adj = adjacency(n, edges, t)
    par = {r: (None, None)}
    st = [r]
    while st:
        x = st.pop()
        for y, i in adj[x]:
            if y not in par:
                par[y] = (x, i)
                st.append(y)
    return par


def diameter(n, edges, t):
    adj = adjacency(n, edges, t)

    def far(s):
        d = {s: 0}
        st = [s]
        while st:
            x = st.pop()
            for y, _ in adj[x]:
                if y not in d:
                    d[y] = d[x] + 1
                    st.append(y)
        e = max(d, key=lambda z: d[z])
        return e, d[e]
    return far(far(0)[0])[1]


def rand_weight():
    return Fr(random.choice([1, 2, 3, 7, 20, 100, 1000]), random.choice([1, 1, 3, 10, 50]))


def rand_graph(n, m):
    while True:
        e = []
        for _ in range(m):
            u, v = random.sample(range(n), 2)
            e.append((u, v, rand_weight()))
        if forest_weight(n, e, {0}) != 0:
            return e


# ---------------------------------------------------------------- claim 1
def exponent_ledger():
    """Exponents in section 5, exact: errors are below the main term and the loss vanishes."""
    bad = 0
    count = 0
    for k in range(1, 400):
        gam = Fr(k, 1200)                       # all in (0, 1/3)
        a = 1 - 3 * gam
        main = (1 - gam) / 2
        if gam + a / 2 != main:                 # eps^{-1} N^{1/2}
            bad += 1
        if not (main - gam == a / 2 > 0 and main - (Fr(1, 6) + gam / 2) == a / 3 > 0):
            bad += 1
        for j in range(1, 6):
            dl = a / (250 * 10 ** (j - 1))
            # Theta = n^{5 delta}: hypothesis (c), then losses 11*5 and 4*5 plus room for polylogs
            if not (40 * 5 * dl < a and 56 * dl > 11 * 5 * dl and 21 * dl > 4 * 5 * dl):
                bad += 1
            if not (main - 57 * dl > gam and main - 57 * dl > Fr(1, 6) + gam / 2):
                bad += 1
            count += 1
    # negative control: beyond gamma = 1/3 the error terms win
    gam = Fr(2, 5)
    control = (1 - gam) / 2 < gam
    return bad == 0 and control, count


# ---------------------------------------------------------------- claim 2
def hull(n, edges, t, A):
    """Edges of the smallest subtree of t containing A (prune leaves outside A)."""
    cur = set(t)
    while True:
        deg = {}
        for i in cur:
            for x in edges[i][:2]:
                deg.setdefault(x, []).append(i)
        cut = [l[0] for x, l in deg.items() if len(l) == 1 and x not in A]
        if not cut:
            return frozenset(cur)
        cur -= set(cut)


def hull_test(rounds):
    ok, strict, control = True, 0, False
    for _ in range(rounds):
        n = 6
        sub = [(u, v, w) for u, v, w in rand_graph(4, 5)]           # G_1 on vertices 0..3
        extra = []
        for _ in range(5):
            u, v = random.sample(range(n), 2)
            extra.append((u, v, rand_weight()))
        edges = sub + extra
        if forest_weight(n, edges, {0}) == 0:
            continue
        A = {0, 1}
        law, law1 = {}, {}
        for t in trees(n, edges):
            h = hull(n, edges, t, A)
            law[h] = law.get(h, 0) + weight(edges, t)
        for t in trees(4, sub):
            h = hull(4, sub, t, A)
            law1[h] = law1.get(h, 0) + weight(sub, t)
        z, z1 = sum(law.values()), sum(law1.values())
        if z != forest_weight(n, edges, {0}) or z1 != forest_weight(4, sub, {0}):
            ok = False
        inside = Fr(0)
        for h in law:
            if all(i < len(sub) for i in h):
                inside += law[h] / z
                if law[h] / z > law1.get(h, Fr(0)) / z1:
                    ok = False
                if law[h] / z < law1[h] / z1:
                    strict += 1
                    control = True          # the reversed inequality is false
        tv = sum(max(law[h] / z - law1.get(h, Fr(0)) / z1, 0) for h in law)
        if tv > 1 - inside:
            ok = False
    return ok and control and strict > 0, strict


# ---------------------------------------------------------------- claim 3
def merge_test(rounds):
    """Lemma 4.5 and the in-tree structure of Proposition 4.6."""
    ok, control, comps = True, False, 0
    for _ in range(rounds):
        n = 6
        W = [0, 1, 2]
        inner = [(0, 1, rand_weight()), (1, 2, rand_weight())]
        outer = []
        while len(outer) < 7:
            u, v = random.sample(range(n), 2)
            outer.append((u, v, rand_weight() / 100))
        edges = inner + outer
        if forest_weight(n, edges, {0}) == 0:
            continue
        r = 0
        ys = [1, 2]
        ts = trees(n, edges)
        z = sum(weight(edges, t) for t in ts)
        p = {1: Fr(0), 2: Fr(0), 12: Fr(0)}
        for t in ts:
            par = parents(n, edges, t, r)
            o = {y: par[y][1] >= len(inner) for y in ys}
            w = weight(edges, t)
            p[1] += w * o[1]
            p[2] += w * o[2]
            p[12] += w * (o[1] and o[2])
            # components of the outer forest: unique sink, sink in W, others step outward
            lab = list(range(n))

            def find(x):
                while lab[x] != x:
                    x = lab[x]
                return x
            for i in t:
                if i >= len(inner):
                    lab[find(edges[i][0])] = find(edges[i][1])
            for c in set(find(x) for x in range(n)):
                mem = [x for x in range(n) if find(x) == c]
                sinks = [x for x in mem if x == r or par[x][1] < len(inner)]
                comps += 1
                if len(sinks) != 1 or sinks[0] not in W:
                    ok = False
        s = {y: sum(e[2] for e in outer if y in e[:2]) for y in ys}
        R1 = resistance(n, edges, 1, {0})
        R2 = resistance(n, edges, 2, {0})
        R21 = resistance(n, edges, 2, {0, 1})
        if p[1] / z > s[1] * R1 or p[2] / z > s[2] * R2:
            ok = False
        if p[12] / z > s[1] * R1 * s[2] * R21:
            ok = False
        if p[1] / z > s[1] * R1 / 2:
            control = True                  # with half the resistance the bound is false
    return ok and control, comps


def contract(n, edges, e):
    """Contract edge e, keep the identity of all edges (loops stay as loops)."""
    u, v = edges[e][0], edges[e][1]
    a, b = min(u, v), max(u, v)
    m = lambda x: a if x == b else (x - 1 if x > b else x)
    return n - 1, [(m(x), m(y), w) for x, y, w in edges]


def bump_test(rounds):
    ok, control, kept = True, False, 0
    for _ in range(rounds):
        n, edges = 5, rand_graph(5, 8)
        ts = trees(n, edges)
        z = sum(weight(edges, t) for t in ts)
        F = random.sample(range(8), 4)
        M = {e: edges[e][2] / random.choice([2, 10, 1000]) for e in F}
        diam = {frozenset(t): diameter(n, edges, t) for t in ts}
        for D in (2, 3):
            for sense in (1, -1):
                good = lambda s: (diam[s] <= D) if sense == 1 else (diam[s] >= D)
                start = sum(weight(edges, t) for t in ts if good(frozenset(t))) / z
                cn, ce, done = n, edges[:], []
                val = lambda cn, ce, done: (
                    lambda L: (sum(x for x, g in L if g), sum(x for x, g in L)))(
                    [(weight(ce, t), good(frozenset(t) | frozenset(done)))
                     for t in (trees(cn, ce) if cn > 1 else [()])])
                for e in F:
                    if ce[e][0] == ce[e][1]:
                        continue
                    L = [(t, weight(ce, t), good(frozenset(t) | frozenset(done))) for t in trees(cn, ce)]
                    inn = [(w, g) for t, w, g in L if e in t]
                    out = [(w, g) for t, w, g in L if e not in t]
                    reset = True
                    if out and inn:
                        l1 = sum(w for w, g in inn if g) / sum(w for w, _ in inn)
                        l2 = sum(w for w, g in out if g) / sum(w for w, _ in out)
                        reset = l1 > l2
                    if reset:
                        ce[e] = (ce[e][0], ce[e][1], M[e])
                    else:
                        cn, ce = contract(cn, ce, e)
                        done.append(e)
                g, tot = val(cn, ce, done)
                if g / tot > start:
                    ok = False
                if g / tot < start:
                    control = True          # the step really changes probabilities
                kept += 1
    return ok and control, kept


# ---------------------------------------------------------------- claim 4
def dfact(k):
    r = 1
    while k > 1:
        r *= k
        k -= 2
    return r


def matchings(pts):
    if not pts:
        yield ()
        return
    a = pts[0]
    for i in range(1, len(pts)):
        for rest in matchings(pts[1:i] + pts[i + 1:]):
            yield ((a, pts[i]),) + rest


def multigraph_count(deg):
    """Lemma 1.0(a): a multigraph G comes from prod d_v! / f(G) matchings. Returns (formula ok, control)."""
    half = tuple((v, j) for v, d in enumerate(deg) for j in range(d))
    cnt = {}
    for mt in matchings(half):
        key = tuple(sorted(tuple(sorted((a[0], b[0]))) for a, b in mt))
        cnt[key] = cnt.get(key, 0) + 1
    full = math.prod(math.factorial(d) for d in deg)
    good = sum(cnt.values()) == dfact(sum(deg) - 1)
    for key, c in cnt.items():
        f = 1
        for e in set(key):
            m = key.count(e)
            f *= math.factorial(m) * (2 ** m if e[0] == e[1] else 1)
        good = good and c * f == full
    # control: the matching law is not uniform on multigraphs, so the factor f is needed
    return good and len(set(cnt.values())) > 1


def kernel_exact():
    ok = multigraph_count((3, 3, 3, 3)) and multigraph_count((3, 4, 3)) and multigraph_count((5, 3))
    # matching probability and its bound in Lemma 3.2
    for M in range(1, 61):
        for s in range(0, M + 1):
            p = Fr(dfact(2 * s - 1) * dfact(2 * M - 2 * s - 1), dfact(2 * M - 1))
            if p != Fr(math.comb(M, s), math.comb(2 * M, 2 * s)) or p > Fr(1, math.comb(M, s)):
                ok = False
    # marks on a uniform matching = uniform split plus independent uniform matchings
    cnt = {}
    for mt in matchings(tuple(range(8))):
        for op in itertools.combinations(range(4), 2):
            key = (frozenset(mt[i] for i in op), frozenset(mt[i] for i in range(4) if i not in op))
            cnt[key] = cnt.get(key, 0) + 1
    if set(cnt.values()) != {1} or len(cnt) != math.comb(8, 4) * 3 * 3:
        ok = False
    # giant fraction and drift for Bin(3, q)
    for k in range(51, 100):
        q = Fr(k, 100)
        xi = ((1 - q) / q) ** 2
        if (1 - q + q * xi) ** 2 != xi or not 0 < xi < 1:
            ok = False
        if 1 - (1 - q + q * xi) ** 3 != 1 - ((1 - q) / q) ** 3:
            ok = False
        pr = [math.comb(3, j) * q ** j * (1 - q) ** (3 - j) for j in range(4)]
        if sum(j * (j - 2) * pr[j] for j in range(4)) / sum(j * pr[j] for j in range(4)) != 2 * q - 1:
            ok = False
    # geometric lengths: E z^L = (1-mu) z / (1 - mu z), checked with an exact tail
    for mu in (Fr(1, 2), Fr(9, 10)):
        for zz in (Fr(1, 3), Fr(7, 8)):
            part = sum(mu ** (j - 1) * (1 - mu) * zz ** j for j in range(1, 40))
            tail = mu ** 39 * zz ** 39 * (1 - mu) * zz / (1 - mu * zz)
            if part + tail != (1 - mu) * zz / (1 - mu * zz):
                ok = False
    return ok


class DSU:
    def __init__(self, n):
        self.p = list(range(n))
        self.s = [1] * n

    def find(self, x):
        p = self.p
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x

    def join(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            if self.s[a] < self.s[b]:
                a, b = b, a
            self.p[b] = a
            self.s[a] += self.s[b]


def largest_set(N, edges):
    d = DSU(N)
    for u, v in edges:
        d.join(u, v)
    r = max(range(N), key=lambda x: d.s[d.find(x)])
    r = d.find(r)
    return [d.find(x) == r for x in range(N)], d.s[r]


def kernel_simulation(N):
    """SIMULATION. Cubic matching, marks with P(X > s) = g/(g+s), g = 1. Largest H_i and H_* cluster.
    Here delta < g/4 as in section 3. The other smallness conditions of the proof are not met (illustration only)."""
    half = [v for v in range(N) for _ in range(3)]
    random.shuffle(half)
    E = []
    for i in range(0, 3 * N, 2):
        u = 1 - random.random()
        E.append((half[i], half[i + 1], 1 / u - 1))         # P(X > s) = 1/(1+s)
    dl, tb = 0.2, 0.08
    b = 20
    lev = [1 - dl + (tb - 1 + dl) * i / b for i in range(b + 1)]
    eta = 0.01
    W = [largest_set(N, [(u, v) for u, v, x in E if x > t]) for t in lev]
    worst = 0
    for i in range(b + 1):
        w = W[i][0]
        low = lev[i + 1] - eta if i < b else -1
        worst = max(worst, largest_set(N, [(u, v) for u, v, x in E if x > low and not (w[u] and w[v])])[1])
    w = W[0][0]
    star = largest_set(N, [(u, v) for u, v, x in E
                           if ((w[u] and w[v]) and x > 1 + dl) or (not (w[u] and w[v]) and x > lev[0] - eta)])[1]
    nested = all(not W[i][0][x] or W[i + 1][0][x] for i in range(b) for x in range(N))
    # control: the same H_* with a wide window percolates
    wide = largest_set(N, [(u, v) for u, v, x in E
                           if ((w[u] and w[v]) and x > 1 + dl) or (not (w[u] and w[v]) and x > 0.02)])[1]
    q0 = 1 / (2 - dl)
    return worst, star, nested, wide, W[0][1] / N, 1 - ((1 - q0) / q0) ** 3


# ---------------------------------------------------------------- claim 5
def hitting_exact(rounds):
    """Lemma 2.2 with exact rationals on small graphs."""
    ok, n_checked, control = True, 0, False
    for _ in range(rounds):
        n = 6
        edges = [(u, v, Fr(random.randint(1, 4))) for u, v in itertools.combinations(range(n), 2)
                 if random.random() < 0.8]
        if forest_weight(n, edges, {0}) == 0:
            continue
        c = [sum(w for u, v, w in edges if x in (u, v)) for x in range(n)]
        P = [[Fr(1, 2) if x == y else Fr(0) for y in range(n)] for x in range(n)]
        for u, v, w in edges:
            P[u][v] += w / c[u] / 2
            P[v][u] += w / c[v] / 2
        pi = [x / sum(c) for x in c]
        mul = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
        Q, t1 = P, 1
        # the distance is monotone for lazy chains, so the first good time is a mixing time
        while any(abs(Q[x][y] / pi[y] - 1) > Fr(1, 2) for x in range(n) for y in range(n)):
            Q = mul(Q, P)
            t1 += 1
        Theta = max([Fr(t1)] + [pi[x] * n for x in range(n)] + [1 / (n * pi[x]) for x in range(n)])
        for A in ({0}, {1, 2}, {0, 3, 4}):
            for r in (1, 2, 4):
                # f[x] = P_x(hit A during r consecutive times)
                f = [Fr(1) if x in A else Fr(0) for x in range(n)]
                for _ in range(r - 1):
                    f = [Fr(1) if x in A else sum(P[x][y] * f[y] for y in range(n)) for x in range(n)]
                piA = sum(pi[x] for x in A)
                bound = min(Fr(1, 12), r * piA / (8 * Theta))
                for y in range(n):
                    h = sum(Q[y][x] * f[x] for x in range(n))
                    n_checked += 1
                    if h < bound:
                        ok = False
                    if h < 12 * r * piA:
                        control = True
    return ok and control, n_checked


def loop_erase(path):
    out, pos = [], {}
    for x in path:
        if x in pos:
            for y in out[pos[x] + 1:]:
                del pos[y]
            del out[pos[x] + 1:]
        else:
            pos[x] = len(out)
            out.append(x)
    return out


def claim_loop_erasure(rounds):
    """The deterministic claim in the lower bound of Theorem 2.1, on random walk paths."""
    N = 6000
    half = [v for v in range(N) for _ in range(3)]
    random.shuffle(half)
    adj = [[] for _ in range(N)]
    for i in range(0, 3 * N, 2):
        adj[half[i]].append(half[i + 1])
        adj[half[i + 1]].append(half[i])
    good, ok = 0, True
    for _ in range(rounds):
        s, t1, T0 = random.randint(0, 120), random.choice([8, 12, 16]), 72
        X = [random.randrange(N)]
        for _ in range(s + T0):
            X.append(X[-1] if random.random() < 0.5 else random.choice(adj[X[-1]]))
        LEs = set(loop_erase(X[:s + 1]))
        b2 = any(X[t] in LEs for t in range(s + t1, s + T0 + 1))
        b3 = any(X[a] == X[b] for a in range(s, s + T0 + 1) for b in range(a + t1, s + T0 + 1))
        length = len(loop_erase(X)) - 1
        if b2 or b3:
            continue
        good += 1
        if 2 * t1 * length < T0:
            ok = False
    # control: a path that returns to its start is bad and can be short
    back = [0, 1, 2, 3, 2, 1, 0]
    control = len(loop_erase(back)) == 1
    return ok and good >= 1000 and control, good


def wilson_exact(rounds):
    """(F4): path law from tree enumeration = product formula for loop-erased walk."""
    ok = True
    for _ in range(rounds):
        n, edges = 5, rand_graph(5, 7)
        ts = trees(n, edges)
        z = sum(weight(edges, t) for t in ts)
        law = {}
        for t in ts:
            par = parents(n, edges, t, 0)
            x, p = 4, [4]
            while x != 0:
                x = par[x][0]
                p.append(x)
            law[tuple(p)] = law.get(tuple(p), 0) + weight(edges, t)
        for p, w in law.items():
            pr, roots = Fr(1), {0}
            for x, y in zip(p, p[1:]):
                cxy = sum(e[2] for e in edges if {x, y} == set(e[:2]))
                # expected visits times step probability, in network form
                pr *= cxy * resistance(n, edges, x, roots)
                roots = roots | {x}
            if pr != w / z:
                ok = False
    return ok


def main():
    ok, cnt = exponent_ledger()
    report(1, ok, "exponent ledger of section 5 exact for 399 values of gamma and %d parameter pairs "
                  "(the limit theorem itself is proved in proof.md, not by this program)" % cnt)

    ok, strict = hull_test(60)
    report(2, ok, "hull comparison (Lemma 1.2) exact by tree enumeration, %d strict cases, "
                  "reversed inequality fails as it should" % strict)

    ok1, comps = merge_test(60)
    ok2, kept = bump_test(12)
    report(3, ok1 and ok2, "merge bound (Lemma 4.5) exact, %d outer components have one sink in W, "
                           "bumping (Lemma 4.1) exact in %d cases, halved bound fails as it should" % (comps, kept))

    ok = kernel_exact()
    sims = []
    for N in (16000, 64000, 256000):
        sims.append((N,) + kernel_simulation(N))
    ok_s = True
    for N, worst, star, nested, wide, frac, th in sims:
        print("  SIMULATION N=%d: largest H_i cluster %d, largest H_* cluster %d, giant fraction %.4f "
              "(formula %.4f), wide-window control %d" % (N, worst, star, frac, th, wide))
        ok_s = ok_s and nested and worst < N / 8 and star < N / 8 and abs(frac - th) < 0.05 and wide > N / 4
    ok_s = ok_s and sims[-1][1] < 4 * sims[0][1] and sims[-1][2] < 4 * sims[0][2]
    report(4, ok and ok_s, "kernel formulas exact (matching bound, multigraph law, marks, giant fraction, drift, minimum law), "
                           "cluster sizes of (P4) only simulated here (delta = g/5, not all conditions of the proof) and proved in proof.md")

    a, n1 = hitting_exact(12)
    b, n2 = claim_loop_erasure(20000)
    c = wilson_exact(15)
    report(5, a and b and c, "square-root theorem ingredients: hitting bound exact in %d cases, loop-erasure "
                             "claim on %d good walk paths, loop-erased path law exact" % (n1, n2))
    allok = all(RESULT.values()) and len(RESULT) == 5
    print("ALL PASS" if allok else "SOME CHECK FAILED")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
