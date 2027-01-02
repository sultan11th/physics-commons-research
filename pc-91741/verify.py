#!/usr/bin/env python3
"""Checks for proof.md. Standard library only, exact integer and rational arithmetic.
Run:  python3 -I verify.py      (from inside out/)

What the program tests is finite. The theorem for all n rests on the written proof.
"""
import random
import sys
import time
from collections import deque
from fractions import Fraction as Fr

T0 = time.time()
OK = {}


def need(cond, msg):
    if not cond:
        raise AssertionError(msg)


# ------------------------------------------------------------------ the sphere
class Sphere:
    """Vertices: integer points with |x|+|y|+|z| = n. Class = |x|-|y| mod 3."""

    def __init__(self, n):
        self.n = n
        ids = {}
        pts = []

        def vid(p):
            if p not in ids:
                ids[p] = len(pts)
                pts.append(p)
            return ids[p]

        tris = []
        for sx in (1, -1):
            for sy in (1, -1):
                for sz in (1, -1):
                    def P(a, b, c):
                        return vid((sx * a, sy * b, sz * c))
                    for a in range(n):
                        for b in range(n - a):
                            c = n - 1 - a - b
                            tris.append((P(a + 1, b, c), P(a, b + 1, c), P(a, b, c + 1)))
                    for a in range(n - 1):
                        for b in range(n - 1 - a):
                            c = n - 2 - a - b
                            tris.append((P(a, b + 1, c + 1), P(a + 1, b, c + 1), P(a + 1, b + 1, c)))
        self.pts = pts
        self.cls = [(abs(p[0]) - abs(p[1])) % 3 for p in pts]
        self.tris = []
        self.eps = []
        for t in tris:
            t = tuple(sorted(t, key=lambda v: self.cls[v]))
            need([self.cls[v] for v in t] == [0, 1, 2], "classes not proper")
            a, b, c = (pts[v] for v in t)
            det = (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0])
                   + a[2] * (b[0] * c[1] - b[1] * c[0]))
            need(det != 0, "degenerate")
            self.tris.append(t)
            self.eps.append(1 if det > 0 else -1)
        nb = [set() for _ in pts]
        for t in self.tris:
            for i in range(3):
                nb[t[i]].add(t[(i + 1) % 3])
                nb[t[(i + 1) % 3]].add(t[i])
        self.nb = nb
        # voters: neighbours of the class updated before
        self.vot = [[w for w in sorted(nb[v]) if self.cls[w] == (self.cls[v] - 1) % 3]
                    for v in range(len(pts))]


# ------------------------------------------------- the 3-fold branched cover X
class Cover:
    """Triangles (T,phi). The plus edge class i -> i+1 of T has label phi + i*eps(T).
    Two labelled triangles are glued along a base edge when its labels agree.
    star[v] = counterclockwise list of (other end, label, sign, base edge),
    sign +1 if the plus edge leaves v, -1 if it enters v (then the other end is a voter)."""

    def __init__(self, S):
        self.S = S
        side = {}
        for T, t in enumerate(S.tris):
            for phi in range(3):
                for i in range(3):
                    lab = (phi + i * S.eps[T]) % 3
                    side.setdefault((t[i], t[(i + 1) % 3], lab), []).append((T, phi))
        need(all(len(v) == 2 for v in side.values()), "not a closed surface")
        self.nedges = len(side)
        self.ntris = 3 * len(S.tris)
        corner = {}
        self.base = []
        raw = []
        for T, t in enumerate(S.tris):
            for phi in range(3):
                for i in range(3):
                    if (T, phi, i) in corner:
                        continue
                    me = len(raw)
                    st = []
                    cur = (T, phi)
                    while (cur[0], cur[1], i) not in corner:
                        corner[(cur[0], cur[1], i)] = me
                        TT, ph = cur
                        tt, ep = S.tris[TT], S.eps[TT]
                        out = (tt[i], tt[(i + 1) % 3], (ph + i * ep) % 3)
                        inn = (tt[(i + 2) % 3], tt[i], (ph + (i + 2) * ep) % 3)
                        first, second = (out, inn) if ep == 1 else (inn, out)
                        st.append(first)          # first edge of the corner, counterclockwise
                        a, b = side[second]
                        cur = b if a == cur else a
                    need(cur == (T, phi), "star does not close")
                    raw.append(st)
                    self.base.append(t[i])
        self.nverts = len(raw)
        where = {}
        for v, st in enumerate(raw):
            for j, e in enumerate(st):
                where.setdefault(e, []).append((v, j))
        self.star, self.rev = [], []
        for v, st in enumerate(raw):
            s, r = [], []
            for j, e in enumerate(st):
                a, b = where[e]
                o = b if a == (v, j) else a
                need({self.base[v], self.base[o[0]]} == {e[0], e[1]}, "edge ends")
                s.append((o[0], e[2], 1 if e[0] == self.base[v] else -1, (e[0], e[1])))
                r.append(o[1])
            self.star.append(s)
            self.rev.append(r)


def dL(i, label, sign):
    """Change of L_i when one walks along the edge away from the centre of a star."""
    return sign * (2 if i == label else -1)


def check_cover(n):
    S = Sphere(n)
    X = Cover(S)
    need(len(S.pts) == 4 * n * n + 2, "vertex count")
    deg = [len(a) for a in S.nb]
    need(deg.count(4) == 6 and deg.count(6) == 4 * n * n - 4, "degrees of S")
    need(X.nverts - X.nedges + X.ntris == -6, "Euler characteristic of X")
    for v in range(X.nverts):
        b = X.base[v]
        st = X.star[v]
        need(len(st) == (12 if deg[b] == 4 else 6), "degree in X")
        voters = {}
        for (w, lab, sg, e) in st:
            if sg == -1:
                voters.setdefault(X.base[w], []).append(lab)
        need(sorted(voters) == S.vot[b], "voters lift to voters")
        if deg[b] == 4:
            need(len(voters) == 2 and all(sorted(l) == [0, 1, 2] for l in voters.values()),
                 "apex: each voter must lift to all three labels")
        else:
            need(len(voters) == 3 and sorted(l[0] for l in voters.values()) == [0, 1, 2],
                 "regular: one voter for each label")
    for e in range(3):       # the cochain is closed on a triangle with labels 0,1,2, and has sum 0
        need(sum(dL(e, lab, 1) for lab in range(3)) == 0, "closed")
        need(sum(dL(i, e, 1) for i in range(3)) == 0, "sum zero")
    return S, X


def check_disc(S, X):
    """The part of X over {x >= 1} is connected with Euler characteristic 1."""
    inside = [S.pts[X.base[v]][0] >= 1 for v in range(X.nverts)]
    V = [v for v in range(X.nverts) if inside[v]]
    E = sum(1 for v in V for s in X.star[v] if inside[s[0]])
    F = 0
    for v in V:
        st = X.star[v]
        for j in range(len(st)):
            if inside[st[j][0]] and inside[st[(j + 1) % len(st)][0]]:
                F += 1
    need(E % 2 == 0 and F % 3 == 0, "count")
    need(len(V) - E // 2 + F // 3 == 1, "Euler characteristic of the lifted star")
    seen = {V[0]}
    q = deque(seen)
    while q:
        v = q.popleft()
        for s in X.star[v]:
            if inside[s[0]] and s[0] not in seen:
                seen.add(s[0])
                q.append(s[0])
    need(len(seen) == len(V), "lifted star not connected")
    cnt = {}
    for v in V:
        cnt[X.base[v]] = cnt.get(X.base[v], 0) + 1
    need(max(cnt.values()) <= 3, "fibre")
    for v, p in enumerate(S.pts):   # one coordinate moves by at most 1 per edge, and one is >= n/3
        need(3 * max(map(abs, p)) >= S.n, "largest coordinate")
        need(all(abs(S.pts[w][c] - p[c]) <= 1 for w in S.nb[v] for c in range(3)), "Lipschitz")


# --------------------------------------------- a ball in the universal cover
class Patch:
    """Ball of radius R around a lift of the X-vertex x0 in the universal cover of X.
    All vertices at distance < R have a complete star."""

    def __init__(self, X, x0, R, cap=10 ** 7):
        self.X = X
        self.xv = [x0]
        self.nbr = [[-1] * len(X.star[x0])]
        self.dist = [0]
        q = deque([0])
        while q:
            v = q.popleft()
            if self.dist[v] >= R:
                break
            self.complete(v, q)
            need(len(self.xv) < cap, "patch too large")
        # the three functions, with a consistency test on every edge
        self.L = [None] * len(self.xv)
        self.L[0] = (0, 0, 0)
        q = deque([0])
        while q:
            v = q.popleft()
            st = X.star[self.xv[v]]
            for j, w in enumerate(self.nbr[v]):
                if w < 0:
                    continue
                val = tuple(self.L[v][i] + dL(i, st[j][1], st[j][2]) for i in range(3))
                if self.L[w] is None:
                    self.L[w] = val
                    q.append(w)
                need(self.L[w] == val, "L_i is not single valued")
        need(all(sum(l) == 0 for l in self.L), "sum of L_i")

    def link(self, a, j, b):
        """b is the neighbour of a at position j, and back."""
        r = self.X.rev[self.xv[a]][j]
        need(self.X.star[self.xv[a]][j][0] == self.xv[b], "wrong type")
        need(self.nbr[a][j] in (-1, b) and self.nbr[b][r] in (-1, a), "coincidence in the patch")
        self.nbr[a][j] = b
        self.nbr[b][r] = a

    def complete(self, v, q):
        X = self.X
        x = self.xv[v]
        d = len(X.star[x])
        nb = self.nbr[v]
        rev = X.rev[x]
        for _ in range(2):         # what the finished triangles already determine
            for j in list(range(d)) + list(range(d - 1, -1, -1)):
                w = nb[j]
                if w >= 0:
                    dw = len(self.nbr[w])
                    up = self.nbr[w][(rev[j] - 1) % dw]
                    dn = self.nbr[w][(rev[j] + 1) % dw]
                    if up >= 0:
                        self.link(v, (j + 1) % d, up)
                    if dn >= 0:
                        self.link(v, (j - 1) % d, dn)
        for j in range(d):
            if nb[j] < 0:
                y = X.star[x][j][0]
                self.xv.append(y)
                self.nbr.append([-1] * len(X.star[y]))
                self.dist.append(self.dist[v] + 1)
                w = len(self.xv) - 1
                self.link(v, j, w)
                q.append(w)
        for j in range(d):         # third sides of the triangles at v
            w, w2 = nb[j], nb[(j + 1) % d]
            self.link(w, (rev[j] - 1) % len(self.nbr[w]), w2)


# ---------------------------------------------------- histories on the sphere
def history(S, steps, p, rng, mode):
    """Returns noise set and wrong[s] = set of wrong vertices of class s mod 3 after step s.
    mode 0: the adversary writes 1.  mode 1: it writes a random value.  Noise hits all pairs,
    also those whose vertex is not updated."""
    N = len(S.pts)
    val = [0] * N
    E = set()
    wrong = []
    for s in range(steps):
        new = list(val)
        for v in range(N):
            if S.cls[v] == s % 3:
                votes = [val[w] for w in S.vot[v]]
                if len(votes) == 2:
                    votes.append(val[v])
                new[v] = 1 if sum(votes) >= 2 else 0
        for v in range(N):
            if rng.random() < p:
                E.add((v, s))
                new[v] = 1 if mode == 0 else rng.randint(0, 1)
        val = new
        wrong.append({v for v in range(N) if S.cls[v] == s % 3 and val[v]})
    return E, wrong


# --------------------------------------------------- explanation graphs (Lemmas 3 to 6)
class Explain:
    def __init__(self, P, E, wrong, s0, need_two=True):
        self.P, self.E, self.wrong = P, E, wrong
        self.s0 = s0
        X = P.X
        self.exc = {}
        levels = [set() for _ in range(s0 + 1)]
        levels[s0].add(0)
        for s in range(s0, -1, -1):
            for x in levels[s]:
                b = X.base[P.xv[x]]
                need(b in wrong[s], "event is not wrong")
                if (b, s) in E:
                    continue
                need(s > 0, "error at the first step without noise")
                e = self.excuses(x, s, need_two)
                self.exc[(x, s)] = e
                levels[s - 1].update(e)
        # clusters, from the bottom up
        self.cl = [dict() for _ in range(s0 + 1)]
        for s in range(s0 + 1):
            par = {x: x for x in levels[s]}

            def find(a):
                while par[a] != a:
                    par[a] = par[par[a]]
                    a = par[a]
                return a
            rep = {}
            for x in levels[s]:
                if (x, s) in self.exc:
                    for y in self.exc[(x, s)]:
                        c = self.cl[s - 1][y]
                        if c in rep:
                            par[find(x)] = find(rep[c])
                        else:
                            rep[c] = x
            self.cl[s] = {x: find(x) for x in levels[s]}
        self.members = [dict() for _ in range(s0 + 1)]
        for s in range(s0 + 1):
            for x, c in self.cl[s].items():
                self.members[s].setdefault(c, []).append(x)

    def excuses(self, x, s, need_two):
        P, X = self.P, self.P.X
        st = X.star[P.xv[x]]
        wr = []
        for j, (w, lab, sg, e) in enumerate(st):
            if sg == -1 and X.base[w] in self.wrong[s - 1]:
                need(P.nbr[x][j] >= 0, "outside the patch")
                wr.append((lab, P.nbr[x][j], X.base[w]))
        if len(st) == 12:            # use the three lifts of one wrong voter
            need(wr, "apex without a wrong voter")
            b = min(a[2] for a in wr)
            wr = [a for a in wr if a[2] == b][:]
            by = {}
            for lab, y, _ in wr:
                by.setdefault(lab, y)
            need(sorted(by) == [0, 1, 2], "labels at the apex")
            out = [by[(i + 1) % 3] for i in range(3)]
        else:
            by = {lab: y for lab, y, _ in wr}
            if need_two:
                need(len(by) >= 2, "regular vertex with fewer than two wrong voters")
            out = []
            for i in range(3):
                c = [l for l in sorted(by) if l != i]
                need(c, "no excuse for L_%d" % i)
                out.append(by[c[0]])
        for i in range(3):
            need(P.L[out[i]][i] == P.L[x][i] + 1, "gain of L_i")
        return tuple(out)

    def build(self, s, c, poles):
        """Explanation graph of the cluster c at step s with the given poles.
        Returns (vertices, arrows, forks, refinements)."""
        L = self.P.L
        span = sum(L[poles[i]][i] for i in range(3))
        if (poles[0], s) not in self.exc:
            need(self.members[s][c] == [poles[0]] and len(set(poles)) == 1, "noise cluster not single")
            return {(poles[0], s)}, set(), set(), 0
        u = [self.exc[(poles[i], s)][i] for i in range(3)]
        need(sum(L[u[i]][i] for i in range(3)) == span + 3, "one step back gains 3")
        low = self.cl[s - 1]
        adj = {}
        for x in self.members[s][c]:
            e = self.exc[(x, s)]
            for a in range(3):
                adj.setdefault(low[e[a]], {})
                for b in range(a):
                    y, z = e[a], e[b]
                    if y != z:
                        sp = sum(max(L[y][i], L[z][i]) for i in range(3))
                        need(sp <= 3, "span of a fork")
                    if low[y] != low[z]:
                        adj.setdefault(low[y], {})[low[z]] = (y, z)
                        adj.setdefault(low[z], {})[low[y]] = (z, y)
        R = [low[a] for a in u]
        # spanning tree from R[0], all cause clusters must be reached, then prune leaves
        par = {R[0]: None}
        order = [R[0]]
        for a in order:
            for b in adj[a]:
                if b not in par:
                    par[b] = a
                    order.append(b)
        need(len(par) == len(adj), "cause graph not connected")
        keep = set()
        for r in R:
            while r is not None and r not in keep:
                keep.add(r)
                r = par[r]
        tadj = {a: [] for a in keep}
        for a in keep:
            if par[a] is not None:
                need(par[a] in keep, "prune")
                tadj[a].append(par[a])
                tadj[par[a]].append(a)
        # prune the branch above, if R[0] is not needed it still is a terminal, so nothing to do
        pol = {a: [None] * 3 for a in keep}
        fspan = 0
        fpol = {}
        for i in range(3):
            pol[R[i]][i] = u[i]
            seen = {R[i]}
            q = [R[i]]
            for a in q:
                for b in tadj[a]:
                    if b not in seen:
                        seen.add(b)
                        q.append(b)
                        yb, ya = adj[b][a]        # yb in b, ya in a, a is nearer to R_i
                        pol[b][i] = yb
                        fpol.setdefault(frozenset((a, b)), [None] * 3)[i] = ya
        forks = set()
        for f, ps in fpol.items():
            a, b = tuple(f)
            y, z = adj[a][b]
            sp = sum(L[ps[i]][i] for i in range(3))
            need(sp <= 3, "span of a fork with poles")
            fspan += sp
            need(y in pol[a] and z in pol[b], "fork end is not a pole")
            forks.add(frozenset(((y, s - 1), (z, s - 1))))
        need(len(forks) == len(keep) - 1, "number of forks in the tree")
        need(fspan + sum(L[pol[a][i]][i] for a in keep for i in range(3)) == span + 3,
             "telescoping identity")
        V, A, ref = set(), set(), 1
        F = set(forks)
        for a in keep:
            v1, a1, f1, r1 = self.build(s - 1, a, pol[a])
            need(not (V & v1), "branches not disjoint")
            V |= v1
            A |= a1
            F |= f1
            ref += r1
        for i in range(3):
            need((u[i], s - 1) in V, "arrow target missing")
            V.add((poles[i], s))
            A.add(((poles[i], s), (u[i], s - 1)))
        need(span + 3 * ref <= 3 * len(F), "induction inequality")
        return V, A, F, ref

    def run(self):
        V, A, F, ref = self.build(self.s0, self.cl[self.s0][0], (0, 0, 0))
        base = self.P.X.base
        noise = {(x, s) for (x, s) in V if (base[self.P.xv[x]], s) in self.E}
        need(len(F) == len(noise) - 1, "forks = noise - 1")
        need(len(A) <= 3 * ref and len(A) <= 3 * len(F), "arrows <= 3 forks")
        adj = {v: [] for v in V}
        for e in list(A) + [tuple(f) for f in F]:
            adj[e[0]].append(e[1])
            adj[e[1]].append(e[0])
        seen = {(0, self.s0)}
        st = [(0, self.s0)]
        while st:
            a = st.pop()
            for b in adj[a]:
                if b not in seen:
                    seen.add(b)
                    st.append(b)
        need(len(seen) == len(V), "explanation graph not connected")
        return len(noise), len(A), len(F)


def explanation_trials(n, steps, p, runs, rng, per_run=12, **kw):
    S = Sphere(n)
    X = Cover(S)
    patches = {}
    lifts = {}
    for v in range(X.nverts):
        lifts.setdefault(X.base[v], v)
    tot = big = apex = arrows = 0
    size = 0
    for r in range(runs):
        E, wrong = history(S, steps, p, rng, r % 2)
        cand = [(v, s) for s in range(steps) for v in wrong[s] if (v, s) not in E]
        late = [c for c in cand if c[1] >= steps - 3]
        rng.shuffle(cand)
        rng.shuffle(late)
        # half of the roots lie next to a vertex of degree four, where the rule is special
        near = [c for c in late if len(S.nb[c[0]]) == 4 or any(len(S.nb[w]) == 4 for w in S.nb[c[0]])]
        for (v, s) in near[:per_run] + late[:per_run] + cand[:per_run // 2]:
            if v not in patches:
                if len(patches) >= 12:
                    continue
                patches[v] = Patch(X, lifts[v], steps)
                size = max(size, len(patches[v].xv))
            ex = Explain(patches[v], E, wrong, s, **kw)
            m, a, f = ex.run()
            tot += 1
            big = max(big, m)
            arrows = max(arrows, a)
            apex += any(len(X.star[patches[v].xv[x]]) == 12 for (x, _) in ex.exc)
    return tot, apex, big, arrows, size


# ------------------------------------------------------- cutting a tree (Lemma 8)
def cut_tree(par, k):
    """par[v] < v is the parent, vertex 0 the root. Edge v = (v, par[v]).
    Returns a partition of the edges into connected pieces with k to 3k-2 edges."""
    m = len(par)
    pend = [[] for _ in range(m)]      # edges of the not yet removed branch below v
    pieces = []
    for v in range(m - 1, -1, -1):
        # pend[v] is a list of branches, each with at most k edges
        cur = []
        for br in pend[v]:
            cur = cur + br
            if len(cur) >= k:
                pieces.append((v, cur))
                cur = []
        if v:
            pend[par[v]].append(cur + [v])
        else:
            rest = cur
    if rest:
        v, last = pieces[-1]
        pieces[-1] = (v, last + rest)
    return [p for _, p in pieces]


def connected_edges(par, edges):
    adj = {}
    for v in edges:
        adj.setdefault(v, []).append(par[v])
        adj.setdefault(par[v], []).append(v)
    s = next(iter(adj))
    seen = {s}
    st = [s]
    while st:
        a = st.pop()
        for b in adj[a]:
            if b not in seen:
                seen.add(b)
                st.append(b)
    return len(seen) == len(adj) == len(edges) + 1


# --------------------------------------------------------------------- claims
def claim(k, text, fn):
    name = "CLAIM %d" % k if k < 5 else "CONTROL"
    try:
        info = fn()
        OK[k] = True
        print("%s: PASS  %s  [%s]" % (name, text, info))
    except AssertionError as e:
        OK[k] = False
        print("%s: FAIL  %s  [%s]" % (name, text, e))
    sys.stdout.flush()


def c1():
    for n in range(1, 13):
        S, X = check_cover(n)
    return "n = 1..12, every vertex of the cover"


def c2():
    rng = random.Random(20270102)
    out = {}
    for n, steps, p, runs in ((1, 5, 0.15, 100), (1, 5, 0.30, 60), (2, 8, 0.12, 100), (3, 10, 0.10, 80),
                              (4, 13, 0.10, 60), (6, 16, 0.10, 40), (12, 24, 0.08, 40), (12, 24, 0.10, 30)):
        t, a, b, ar, sz = explanation_trials(n, steps, p, runs, rng)
        need(t > 20 and b > 3 and a > 0, "too few cases at n=%d" % n)
        o = out.setdefault(n, [0, 0, 0, 0])      # one entry for each n, also with two noise rates
        out[n] = [o[0] + t, o[1] + a, max(o[2], b), max(o[3], ar)]
    return ". ".join("n=%d: %d graphs, %d through a lifted apex, up to %d noise events and %d arrows" % ((n,) + tuple(o))
                     for n, o in out.items())


def c3():
    for n in range(2, 16):
        S = Sphere(n)
        check_disc(S, Cover(S))
    # at most 12 projected steps from any event: arrows down, arrows up, forks
    for n in range(2, 10):
        S = Sphere(n)
        read = [[] for _ in S.pts]
        for v in range(len(S.pts)):
            for w in S.vot[v]:
                read[w].append(v)
        for v in range(len(S.pts)):
            f = sum(1 if len(S.nb[x]) == 4 else len(S.vot[x]) - 1 for x in read[v])
            need(len(S.vot[v]) + len(read[v]) + f <= 12, "more than 12 steps")
    rng = random.Random(7)
    for _ in range(4000):
        m = rng.randint(2, 200)
        w = rng.choice((1, 2, 5, 1000))
        par = [0] + [rng.randint(max(0, v - w), v - 1) for v in range(1, m)]
        k = rng.randint(1, m - 1)
        ps = cut_tree(par, k)
        need(sorted(e for p in ps for e in p) == list(range(1, m)), "not a partition")
        need(all(k <= len(p) <= max(k, 3 * k - 2) for p in ps), "piece size")
        need(all(connected_edges(par, p) for p in ps), "piece not connected")
    return "lifted star is a disc with fibres <= 3 for n = 2..15, step count for n = 2..9, 4000 random trees"


def c4():
    """p0 = 10^-30, c = 1/50, q = 96 p0^(1/12). Exact rational arithmetic."""
    p0 = Fr(1, 10 ** 30)
    q = Fr(304, 1000)
    need(q ** 12 >= Fr(96) ** 12 * p0, "q <= 0.304")                  # upper bound for q
    # e < 2.7182818285 (upper bound), tested by the series with its tail bound 2/20!
    s, f = Fr(0), 1
    for j in range(20):
        s += Fr(1, f)
        f *= j + 1
    eup = Fr(27182818285, 10 ** 10)
    need(s + Fr(2, f) < eup, "upper bound for e")
    e20 = eup ** 20                                                   # >= e^(1000/50)
    # n <= 1000: some noise pair exists
    small = (4 * 1000 ** 2 + 2) * (e20 + 1) * p0
    need(small <= Fr(1, 10 ** 14), "n <= 1000")
    # n >= 1000: r^18 >= q, so q^(n/18-1) <= r^n/q
    r = Fr(937, 1000)
    need(r ** 18 >= q, "r")
    g = Fr(10203, 10000)
    need(g ** 50 >= eup, "g >= e^(1/50)")
    need(Fr(1001, 1000) ** 2 * g * r < 1, "the bound decreases in n")
    large = (4 * 1000 ** 2 + 2) * (e20 + 1) * 2 * r ** 1000 / q / (1 - Fr(304, 1000))
    need(large <= Fr(1, 10 ** 11), "n >= 1000, large pieces")
    near = 2 * Fr(1, 10 ** 10) / (1 - Fr(304, 1000)) + 2 * p0
    need(near <= Fr(3, 10 ** 10), "n >= 1000, small graphs")
    need(near + large <= Fr(1, 10 ** 9), "total")
    return "total error probability <= 1e-9 <= 1/4"


def c5():
    """Negative controls. Each wrong input must be rejected."""
    bad = 0
    # 1. without the cover the labels do not close up around a vertex of degree four
    S = Sphere(3)
    for v in range(len(S.pts)):
        m = len(S.nb[v]) // 2
        closes = m % 3 == 0
        need(closes == (len(S.nb[v]) == 6), "holonomy")
    # 2. a history in which a regular vertex is wrong with one wrong voter only
    rng = random.Random(5)
    X = Cover(S)
    for v in range(X.nverts):
        b = X.base[v]
        if len(S.nb[b]) == 6 and bad < 20:
            s = 3 + S.cls[b]
            wrong = [set() for _ in range(s + 1)]
            wrong[s] = {b}
            w = rng.choice(S.vot[b])
            wrong[s - 1] = {w}
            E = {(w, s - 1)}
            try:
                Explain(Patch(X, v, 2), E, wrong, s, need_two=False).run()
            except AssertionError:
                bad += 1
            else:
                need(False, "wrong history accepted")
    need(bad == 20, "controls")
    # 3. p0 = 10^-23 is too large for the count
    need(Fr(96) ** 12 * Fr(1, 10 ** 23) > 1, "control for p0")
    return "labels on the sphere itself, 20 impossible histories, p0 = 1e-23"


if __name__ == "__main__":
    claim(1, "cover: degrees 6 and 12, voters lift with the labels the proof needs, L_i closed with sum 0", c1)
    claim(2, "explanation graphs on random histories: forks = noise-1, arrows <= 3 forks, connected, telescoping exact", c2)
    claim(3, "fibres of size <= 3 over a star, at most 12 steps, cutting of trees", c3)
    claim(4, "constants p0 = 1e-30 and c = 1/50 (the reduction to these inequalities is in proof.md)", c4)
    claim(5, "negative controls are rejected", c5)
    print("time %.0f s" % (time.time() - T0))
    sys.exit(0 if all(OK.values()) and len(OK) == 5 else 1)
