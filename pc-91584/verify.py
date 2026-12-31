"""Checks for: lim sqrt(u) a_d(u) = (gamma_d/2) sqrt(d/kappa_d) for random interlacements, d >= 5.

The theorem rests on the written proof in proof.md. This program tests finite statements used there
(exact arithmetic or exhaustive enumeration where stated) and compares the constant with simulations.
Run: python3 -I verify.py   (from inside out/). Exit code 0 only if every claim line says PASS.
"""
import itertools
import math
import os
import random
import re
import sys
from collections import deque
from fractions import Fraction as Fr

import numpy as np
from scipy.special import ive

HERE = os.path.dirname(os.path.abspath(__file__))
FAILED = []


def report(k, ok, text):
    print("CLAIM %d: %s  %s" % (k, "PASS" if ok else "FAIL", text), flush=True)
    if not ok:
        FAILED.append(k)


def control(name, wrong_passes):
    print("  negative control (%s): %s" % (name, "NOT REJECTED" if wrong_passes else "rejected as it must be"))
    return not wrong_passes


# ---------------------------------------------------------------- claim 1: exponents and constants of the proof
def exponents_ok(d, runs_divisor=80):
    """Exact inequalities between exponents and constants used in proof.md, for one dimension d."""
    ok = True
    # Section 0: with x = theta^2, speed(theta) = theta/(2d) + 2/theta. At x = 4d both terms are equal,
    # so by the inequality of means the minimum squared is 4*(1/(2d))*2 = 4/d.
    x = Fr(4 * d)
    ok &= x / (4 * d * d) == Fr(4) / x and 4 * Fr(1, 2 * d) * 2 == Fr(4, d)
    ok &= x / (2 * d) == 2                                  # Section 15: tilt exponent per unit time
    # Lemma 5.2: prefix u^(-5/6)
    ok &= Fr(2, d - 2) < Fr(5, 6) < 1 and Fr(5, 6) * (Fr(d, 2) - 1) - 1 >= Fr(1, 4)
    ok &= Fr(11, 12) - Fr(5, 6) == Fr(1, 12) and Fr(11, 24) < Fr(1, 2)
    # Lemma 9.1: sum over Z^2 of |z|^(2-d) converges, and the prefactor is a positive power of u
    ok &= d - 2 > 2 and Fr(d - 2, 2) - 1 == Fr(d - 4, 2) and Fr(d - 4, 2) > 0
    # Lemma 13.2, case B, with xi = 1: gain (d-4)/40 against d*beta
    beta = Fr(1, runs_divisor * d)
    ok &= beta <= Fr(1, 40) and Fr(1, 2) * (Fr(1, 8) - Fr(1, 40)) == Fr(1, 20)
    ok &= Fr(d - 4, 2) * Fr(1, 20) - d * beta >= Fr(1, 80)
    # Proposition 15.1 on a grid of eps
    for i in range(1, 25):
        e = Fr(i, 100)
        xi = e / 100
        ok &= (1 - 5 * xi) * (1 - e / 2) > 1 - e
        ok &= (1 + e / 8) * (1 - e / 2) <= 1 - 3 * e / 8 and (1 - e / 8) - (1 - 3 * e / 8) == e / 4
        ok &= 2 + 2 * (1 + xi) * (1 + xi) < 4 * (1 + e / 8)
        # Lemma 17.1: eps_j stays below eps
        ej = e / 2
        for j in range(40):
            ej += e * Fr(1, 2 ** (j + 2))
            ok &= ej < e
    # Lemma 16.1: 2p <= b/8 and log(2)/2 - 1/8 >= 1/5, with 0.69 < log 2
    ok &= Fr(69, 200) - Fr(1, 8) >= Fr(1, 5)
    # Lemma 17.1: growth of the error exponent, factor M^(d-2)/2 >= 2 for M >= 8
    ok &= Fr(8 ** (d - 2), 2) >= 2
    return ok


def covering_ok(d, spacing_squared):
    """Is the covering radius of spacing*Z^d at most 1/2? (unit s_j = 1, exact)"""
    return d * spacing_squared / 4 <= Fr(1, 4)


def branching_ok(d, c_ratio):
    """Find delta, t0 in Lemma 7.1 for c_* = c_ratio * 2/sqrt(d) with first moment at least 2 (explicit bound)."""
    cs = c_ratio * 2 / math.sqrt(d)
    logball = (d / 2) * math.log(math.pi) - math.lgamma(d / 2 + 1)
    for k in range(4, 14):
        delta = 2.0 ** -k
        g = 1
        while g * delta < 1e6:
            t0 = g * delta
            low = (math.log(0.5) + g * math.log1p(2 * delta) + logball + (d / 2) * math.log(d / (2 * math.pi * t0))
                   - d * (cs * t0 + 2) ** 2 / (2 * (1 - 4 * delta) * t0))
            if low >= math.log(2) + 1e-6:
                return True
            g *= 2
    return False


def claim1():
    ok = all(exponents_ok(d) for d in range(5, 61))
    ok &= all(covering_ok(d, Fr(1, d)) for d in range(5, 61))
    ok &= all(branching_ok(d, r) for d in (5, 6, 7, 10, 20) for r in (0.5, 0.9, 0.97))
    c = control("dimension 4 in the exponent inequalities", exponents_ok(4))
    c &= control("too many runs, beta = xi/(20 d) in dimension 5", exponents_ok(5, 20))
    c &= control("grid s_j Z^d instead of (s_j/sqrt d) Z^d in dimension 5", covering_ok(5, Fr(1)))
    c &= control("speed above 2/sqrt d", branching_ok(5, 1.03))
    report(1, ok and c, "limit theorem for every d>=5: the theorem is proved in proof.md. Tested here: the exponent and "
           "constant inequalities of the proof (exact, d=5..60) and the first moment in Lemma 7.1 at up to 0.97 of the speed")


# ---------------------------------------------------------------- claim 2: the constants gamma and kappa
def alpha_exact(d, k):
    """E[graph distance between the ends of a k-step walk in its own trace], exact, using lattice symmetry."""
    total = Fr(0)

    def dist(path):
        adj = {}
        for a, b in zip(path, path[1:]):
            adj.setdefault(a, set()).add(b)
            adj.setdefault(b, set()).add(a)
        seen, q = {path[0]: 0}, deque([path[0]])
        while q:
            a = q.popleft()
            if a == path[-1]:
                return seen[a]
            for b in adj[a]:
                if b not in seen:
                    seen[b] = seen[a] + 1
                    q.append(b)

    def rec(path, used, weight):
        nonlocal total
        if len(path) == k + 1:
            total += weight * dist(path)
            return
        a = path[-1]
        for i in range(used):
            for s in (1, -1):
                b = a[:i] + (a[i] + s,) + a[i + 1:]
                rec(path + [b], used, weight * Fr(1, 2 * d))
        if used < d:                                        # a new axis: 2(d-used) equivalent steps
            b = a[:used] + (a[used] + 1,) + a[used + 1:]
            rec(path + [b], used + 1, weight * Fr(2 * (d - used), 2 * d))

    rec([(0,) * d], 0, Fr(1))
    return total


class Green:
    """Lattice Green function by the integral of products of scaled Bessel functions."""

    def __init__(self, d):
        self.d, self.tab = d, {}
        x, w = np.polynomial.legendre.leggauss(24)
        edges = np.concatenate([np.linspace(0, 10, 11), np.geomspace(10, 1e5, 60)[1:]])
        self.t = np.concatenate([(b - a) / 2 * x + (a + b) / 2 for a, b in zip(edges, edges[1:])])
        self.w = np.concatenate([(b - a) / 2 * w for a, b in zip(edges, edges[1:])])
        self.tail = 2 * (d / (2 * math.pi)) ** (d / 2) * 1e5 ** (1 - d / 2) / (d - 2)
        self.b = {}

    def bes(self, k):
        if k not in self.b:
            self.b[k] = ive(k, self.t / self.d)
        return self.b[k]

    def __call__(self, x):
        key = tuple(sorted(abs(int(v)) for v in x))
        if key not in self.tab:
            f = self.w.copy()
            for k in key:
                f = f * self.bes(k)
            self.tab[key] = float(f.sum()) + self.tail
        return self.tab[key]

    def cap(self, pts):
        """Capacity of a finite set: sum of the solution of G e = 1."""
        p = np.array(pts)
        df = np.sort(np.abs(p[:, None, :] - p[None, :, :]), axis=2)
        code = df @ (4096 ** np.arange(self.d, dtype=np.int64) if self.d <= 5 else 256 ** np.arange(self.d, dtype=np.int64))
        _, first, inv = np.unique(code.ravel(), return_index=True, return_inverse=True)
        flat = df.reshape(-1, self.d)
        a = np.array([self(flat[i]) for i in first])[inv].reshape(code.shape)
        return float(np.linalg.solve(a, np.ones(len(p))).sum())


def kappa_sample(gr, w):
    """2 (cap(W) - half the sum over the four quarters)/N. Its mean 2(b_N - 2 b_(N/4))/N has no term of order N^(-1/2)."""
    n = len(w) - 1
    k = n // 4
    quarters = sum(gr.cap(sorted(set(w[i * k:(i + 1) * k + 1]))) for i in range(4))
    return 2 * (gr.cap(sorted(set(w))) - quarters / 2) / n


def walk(rng, d, n):
    st = np.zeros((n, d), dtype=int)
    st[np.arange(n), rng.integers(0, d, n)] = 2 * rng.integers(0, 2, n) - 1
    return [tuple(v) for v in np.vstack([np.zeros((1, d), int), np.cumsum(st, 0)])]


def trace_distance(path, i, j):
    adj = {}
    for a, b in zip(path, path[1:]):
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    seen, q = {path[i]: 0}, deque([path[i]])
    while q:
        a = q.popleft()
        if a == path[j]:
            return seen[a]
        for b in adj[a]:
            if b not in seen:
                seen[b] = seen[a] + 1
                q.append(b)


def claim2():
    ok = True
    rng = np.random.default_rng(5)
    g5 = Green(5)
    ok &= abs(g5((0,) * 5) - 1.156308) < 2e-5               # equals 1/(1 - return probability 0.135178) in d=5
    est = {}
    for d in (5, 6, 7):
        al = [alpha_exact(d, k) for k in range(1, 7)]
        ok &= al[0] == 1 and all(al[i + j + 1] <= al[i] + al[j] for i in range(6) for j in range(6) if i + j + 1 < 6)
        bound = min(a / (k + 1) for k, a in enumerate(al))
        n = 6000
        # slope between two lengths removes the boundary term
        v = [(trace_distance(w, 0, n) - trace_distance(w[:1501], 0, 1500)) / (n - 1500)
             for w in (walk(rng, d, n) for _ in range(40))]
        gam = float(np.mean(v))
        ok &= 0 < gam < float(bound)
        gr = g5 if d == 5 else Green(d)
        caps = []
        for _ in range(16):
            w = walk(rng, d, 800)
            assert max(max(map(abs, x)) for x in w) < 128   # keeps the integer codes in Green.cap injective
            caps.append(kappa_sample(gr, w))
        kap = float(np.mean(caps))
        ok &= 0 < kap < 1
        est[d] = (gam, np.std(v, ddof=1) / 40 ** .5, kap, np.std(caps, ddof=1) / 16 ** .5)
        print("  d=%d: gamma <= E d_k/k = %s <= %.4f (exact fraction, k<=6), short-walk estimates gamma=%.3f(%.3f) kappa=%.3f(%.3f)"
              % (d, bound, math.ceil(bound * 10000) / 10000, *est[d]))
    # agreement with the larger runs of the C++ program (64000 steps), within 4 combined standard errors
    big = {}
    for d in (5, 6, 7):
        last = open(os.path.join(HERE, "runs", "walk%d.log" % d)).read().strip().splitlines()[-1]
        g = re.search(r"gamma=(\S+) se=(\S+) kappa=(\S+) se=(\S+)", last)
        bg, sg, bk, sk = (float(v) for v in g.groups())
        big[d] = (bg, bk)
        zg, zk = (est[d][0] - bg) / math.hypot(sg, est[d][1]), (est[d][2] - bk) / math.hypot(sk, est[d][3])
        ok &= abs(zg) < 4 and abs(zk) < 4
        print("  d=%d: long walks (runs/walk%d.log) gamma=%.3f(%.4f) kappa=%.3f(%.4f), differences %.1f and %.1f combined "
              "standard errors, predicted limit about %.2f" % (d, d, bg, sg, bk, sk, zg, zk, bg / 2 * math.sqrt(d / bk)))
    c = control("gamma_5 = 1 against the exact upper bound", 1 <= alpha_exact(5, 6) / 6)
    report(2, ok and c, "gamma_d, kappa_d in (0,1]: positivity is proved in proof.md. Tested here: exact E d_k (k<=6) is "
           "subadditive and bounds gamma_d above, and two independent programs agree on both constants for d=5,6,7 within 4 combined standard errors")
    return big


# ---------------------------------------------------------------- claim 3: planar percolation lemma
NN = ((1, 0), (-1, 0), (0, 1), (0, -1))
KING = tuple((a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a, b) != (0, 0))


def outer(c):
    x0, x1 = min(x for x, _ in c) - 2, max(x for x, _ in c) + 2
    y0, y1 = min(y for _, y in c) - 2, max(y for _, y in c) + 2
    seen, q = {(x0, y0)}, [(x0, y0)]
    while q:
        x, y = q.pop()
        for a, b in NN:
            z = (x + a, y + b)
            if x0 <= z[0] <= x1 and y0 <= z[1] <= y1 and z not in c and z not in seen:
                seen.add(z)
                q.append(z)
    return seen


def connected(s):
    s = set(s)
    q = [next(iter(s))]
    s.discard(q[0])
    while q:
        x, y = q.pop()
        for a, b in NN:
            z = (x + a, y + b)
            if z in s:
                s.discard(z)
                q.append(z)
    return not s


def boundary(c, adj):
    return {z for z in outer(c) if any((z[0] + a, z[1] + b) in c for a, b in adj)}


def animals(kmax):
    def norm(c):
        mx, my = min(x for x, _ in c), min(y for _, y in c)
        return frozenset((x - mx, y - my) for x, y in c)
    level = {frozenset([(0, 0)])}
    for k in range(1, kmax + 1):
        yield k, level
        if k < kmax:
            level = {norm(c | {(x + a, y + b)}) for c in level for x, y in c for a, b in KING if (x + a, y + b) not in c}


def detour_path(L, closed):
    """The path of Step 2 of Lemma 6.1, or None if an endpoint is enclosed. Returns (path, sum of cluster sizes)."""
    comp = {}

    def cluster(s):
        if s not in comp:
            cl, q = {s}, [s]
            while q:
                x, y = q.pop()
                for a, b in KING:
                    z = (x + a, y + b)
                    if z in closed and z not in cl:
                        cl.add(z)
                        q.append(z)
            f = frozenset(cl)
            for z in f:
                comp[z] = f
        return comp[s]

    axis = [(j, 0) for j in range(L + 1)]
    total = sum(len(cluster(z)) for z in axis if z in closed)
    for cl in {cluster(z) for z in closed}:
        out = outer(cl)
        xs = [x for x, _ in cl]
        ys = [y for _, y in cl]
        for e in (axis[0], axis[-1]):
            if e in cl or (min(xs) <= e[0] <= max(xs) and min(ys) <= e[1] <= max(ys) and e not in out):
                return None
    path, pos = [axis[0]], 0
    while pos < L:
        nxt = (pos + 1, 0)
        if nxt not in closed:
            path.append(nxt)
            pos += 1
            continue
        cl = cluster(nxt)
        out, bd = outer(cl), boundary(cl, KING)
        last = max(j for j in range(L + 1) if min(x for x, _ in cl) - 2 <= j <= max(x for x, _ in cl) + 2 and (j, 0) not in out)
        goal, start = (last + 1, 0), path[-1]
        assert start in bd and goal in bd
        prev, q = {start: None}, deque([start])
        while q and goal not in prev:
            x, y = q.popleft()
            for a, b in NN:
                z = (x + a, y + b)
                if z in bd and z not in prev:
                    prev[z] = (x, y)
                    q.append(z)
        back, z = [], goal
        while z != start:
            back.append(z)
            z = prev[z]
        path += back[::-1]
        pos = last + 1
    return path, total


def claim3():
    ok, counts, wrong = True, [], True
    for k, level in animals(7):
        counts.append(len(level))
        for c in level:
            ok &= connected(boundary(c, KING))
            if wrong and k <= 4:
                wrong = connected(boundary(c, NN))
    ok &= counts == [1, 4, 20, 110, 638, 3832, 23592]       # numbers of fixed polyplets
    rnd, L, done, short = random.Random(7), 60, 0, 0
    for q in (0.02, 0.05, 0.10):
        for _ in range(150):
            closed = {(x, y) for x in range(-25, L + 26) for y in range(-25, 26) if rnd.random() < q}
            r = detour_path(L, closed)
            if r is None:
                continue
            path, total = r
            done += 1
            ok &= not any(z in closed for z in path) and path[-1] == (L, 0)
            ok &= all(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for a, b in zip(path, path[1:]))
            ok &= len(path) - 1 <= L + 8 * total
            short += len(path) - 1 <= 1.25 * L and q == 0.02
    ok &= done >= 200 and short >= 100
    c = control("nearest-neighbour boundary instead of the *-boundary", wrong)
    report(3, ok and c, "short open paths (Lemma 6.1): proved in proof.md. Tested here: boundary connectivity for all %d "
           "*-connected sets of at most 7 sites, and the detour path with its length bound on %d random samples" % (sum(counts), done))


# ---------------------------------------------------------------- claim 4: avoidance sums
def claim4():
    ok, wrong = True, True
    rnd = random.Random(11)
    d = 5
    steps = [tuple(s if i == k else 0 for i in range(d)) for k in range(d) for s in (1, -1)]
    add = lambda a, b: tuple(x + y for x, y in zip(a, b))
    for _ in range(12):
        a = {(0,) * d}
        size = rnd.randint(1, 9)
        while len(a) < size:
            a.add(add(rnd.choice(sorted(a)), rnd.choice(steps + [add(steps[0], steps[2])])))
        imax = 4
        # left side: number of (z, walk of i steps) that hit A, by propagating non-hitting walks from all z
        near = set(a)
        for _ in range(imax):
            near |= {add(x, s) for x in near for s in steps}
        # f_i(z) = number of i-step walks from z that avoid A at times 0..i, scaled by (2d)^i
        f = {z: (0 if z in a else 1) for z in near}
        aj = []
        h = {x: 1 for x in a}                               # walks from A that avoid A after time zero
        for i in range(imax + 1):
            aj.append(Fr(sum(h.values()), (2 * d) ** i))
            left = sum((2 * d) ** i - v for v in f.values())
            ok &= Fr(left, (2 * d) ** i) == sum(aj)
            wrong &= Fr(left, (2 * d) ** i) == (i + 1) * aj[0]
            nh = {}
            for x, v in h.items():
                for s in steps:
                    y = add(x, s)
                    if y not in a:
                        nh[y] = nh.get(y, 0) + v
            h = nh
            f = {z: (0 if z in a else sum(f.get(add(z, s), (2 * d) ** i) for s in steps)) for z in near}
        ok &= all(x >= y for x, y in zip(aj, aj[1:]))
    c = control("no avoidance, sum of |A|", wrong)
    report(4, ok and c, "hitting mass of time blocks (Lemmas 5.1 and 11.2): proved in proof.md. Tested here: the identity "
           "sum_z P_z(hit A by time i) = a_0+...+a_i, exact, for 12 random sets in Z^5 and i<=4")


# ---------------------------------------------------------------- claim 5: loop erasure of block paths
def claim5():
    """Lemma 14.1 on clouds of walks in Z^3 (more contacts than in d>=5, the lemma is deterministic)."""
    rnd, ok, wrong, seen, charged_blocks = np.random.default_rng(3), True, True, 0, 0
    for _ in range(60):
        m, box, nb, blocks = 12, 9, 6, []
        for t in range(9):
            w = np.array(walk(rnd, 3, m * nb)) + rnd.integers(0, box, 3)
            w = [tuple(int(v) for v in x) for x in w]
            blocks += [(t, i, w[i * m:(i + 1) * m + 1]) for i in range(nb)]
        rng = [set(b[2]) for b in blocks]
        n = len(blocks)
        meet = [[i != j and bool(rng[i] & rng[j]) for j in range(n)] for i in range(n)]
        nbr = lambda i, j: blocks[i][0] == blocks[j][0] and abs(blocks[i][1] - blocks[j][1]) == 1
        good = [all(nbr(i, j) for j in range(n) if meet[i][j]) for i in range(n)]
        adj, lab = {}, {}
        for i, b in enumerate(blocks):
            for x, y in zip(b[2], b[2][1:]):
                adj.setdefault(x, set()).add(y)
                adj.setdefault(y, set()).add(x)
                lab.setdefault(frozenset((x, y)), []).append(i)
        keys = sorted(adj)
        for _ in range(8):
            # a random path: walk with loops, then the lemma must still hold
            x = keys[rnd.integers(len(keys))]
            path = [x]
            for _ in range(int(rnd.integers(5, 260))):
                nx = sorted(adj[path[-1]])
                if len(path) > 1 and len(nx) > 1 and rnd.random() < 0.93:
                    nx = [z for z in nx if z != path[-2]]
                path.append(nx[rnd.integers(len(nx))])
            lb = [lab[frozenset(e)] for e in zip(path, path[1:])]
            lb = [c[rnd.integers(len(c))] for c in lb]
            lam, at, use = [], 0, {}
            while True:
                p = lb[at]
                end = at
                while end < len(lb) and lb[end] == p:
                    end += 1
                last = max(i for i in range(len(lb)) if lb[i] == p)
                lam.append(p)
                use[p] = (at, end)
                if last == len(lb) - 1:
                    break
                at = last + 1
            ok &= len(set(lam)) == len(lam) and all(meet[a][b] for a, b in zip(lam, lam[1:]))
            spans = []
            for i in range(1, len(lam) - 1):
                p = lam[i]
                if not good[p]:
                    continue
                a, e = use[p]
                q = lb[e]
                ok &= q != lam[i - 1] and nbr(p, q) and nbr(p, lam[i - 1])
                # the string joins the ranges of the two different chronological neighbours
                ok &= path[a] in rng[lam[i - 1]] and path[e] in rng[q]
                spans.append((a, e))
                charged_blocks += 1
            spans.sort()
            ok &= all(s[1] <= t[0] for s, t in zip(spans, spans[1:]))
            # chordless path inside the retained set
            prev, dq = {lam[0]: None}, deque([lam[0]])
            while dq:
                a = dq.popleft()
                for b in lam:
                    if meet[a][b] and b not in prev:
                        prev[b] = a
                        dq.append(b)
            ch, z = [], lam[-1]
            while z is not None:
                ch.append(z)
                z = prev[z]
            ok &= not any(meet[ch[i]][ch[j]] for i in range(len(ch)) for j in range(i + 2, len(ch)))
            runs = {}
            for pos, b in enumerate(ch):
                runs[b] = pos
            ok &= all(abs(runs[a] - runs[b]) == 1 for a in ch for b in ch if nbr(a, b))
            wrong &= len(lb) == len(set(lb))                # wrong claim: labels never repeat
            seen += 1
    ok &= charged_blocks >= 50
    c = control("labels of a path never repeat before erasure", wrong)
    report(5, ok and c, "cost along block paths (Lemma 14.1): proved in proof.md. Tested here on %d random paths in clouds of "
           "walks (%d charged blocks): erased path, disjoint strings between the two neighbours, chordless path, strings of runs"
           % (seen, charged_blocks))


# ---------------------------------------------------------------- claim 6: comparison with direct simulation
def torus_slope(rng, u, W, X):
    """Independent Python version of src/front5.cpp (one long walk on a torus, slab-to-slab distance)."""
    d, size = 5, np.array([X, W, W, W, W])
    n = int(u * X * W ** 4)
    st = np.zeros((n, d), dtype=np.int64)
    st[np.arange(n), rng.integers(0, d, n)] = 2 * rng.integers(0, 2, n) - 1
    p = np.vstack([np.zeros((1, d), np.int64), np.cumsum(st, 0)]) % size
    mul = np.array([W ** 4, W ** 3, W ** 2, W, 1])
    key = (p @ mul).tolist()
    adj = {}
    for a, b in zip(key, key[1:]):
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    slab = W ** 4
    seen = {k: 0 for k in adj if k < slab}
    q, first = deque(seen), {}
    while q:
        a = q.popleft()
        x = a // slab
        x = min(x, X - x)
        first.setdefault(x, seen[a])
        for b in adj[a]:
            if b not in seen:
                seen[b] = seen[a] + 1
                q.append(b)
    lo, hi = X // 8, X // 2 - 2
    return (first[hi] - first[lo]) / (hi - lo) * math.sqrt(u)


def read_front(name):
    data = {}
    for line in open(os.path.join(HERE, "runs", name)):
        g = re.match(r"u=(\S+) .*slope\*sqrt\(u\)=(\S+)", line)
        if g:
            data.setdefault(float(g[1]), []).append(float(g[2]))
    return data


def claim6(big):
    gam, kap = big[5]
    pred = gam / 2 * math.sqrt(5 / kap)
    data = read_front("front5.log")
    us = sorted(data, reverse=True)
    mean = [float(np.mean(data[u])) for u in us]
    se = [float(np.std(data[u], ddof=1)) / len(data[u]) ** .5 for u in us]
    for u, a, b in zip(us, mean, se):
        print("  d=5 u=%.4f: slope*sqrt(u) = %.3f (standard error %.3f, %d samples), predicted limit %.3f" % (u, a, b, len(data[u]), pred))

    def consistent(limit):
        dev = [abs(a / limit - 1) for a in mean]
        return all(x > y for x, y in zip(dev, dev[1:])) and dev[-1] < 0.05

    ok = consistent(pred) and us == [0.1, 0.05, 0.025, 0.0125]
    rng = np.random.default_rng(17)
    mine = [torus_slope(rng, 0.2, 12, 60) for _ in range(12)]
    ref = read_front("front5_small.log")[0.2]
    s = math.sqrt(np.var(mine, ddof=1) / len(mine) + np.var(ref, ddof=1) / len(ref))
    ok &= abs(np.mean(mine) - np.mean(ref)) < 4 * s
    print("  second program at u=0.2 on a small torus: %.3f against %.3f (combined error %.3f)" % (np.mean(mine), np.mean(ref), s))
    c = control("constant with the speed of one arm without the doubling, gamma sqrt(d/(2 kappa))", consistent(pred * math.sqrt(2)))
    c &= control("limit zero, tested as half of the predicted value", consistent(pred / 2))
    report(6, ok and c, "numerical illustration only, not part of the proof: simulated slopes in d=5 decrease with u towards the "
           "predicted value %.2f and are within 5 percent of it at u=0.0125" % pred)


if __name__ == "__main__":
    claim1()
    constants = claim2()
    claim3()
    claim4()
    claim5()
    claim6(constants)
    print("ALL CLAIMS PASS" if not FAILED else "FAILED: %s" % FAILED)
    sys.exit(1 if FAILED else 0)
