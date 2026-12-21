"""Exact interchange spectra of all cographs on N sites (unlabelled), collision search.

For a graph G on k sites and a partition lam of k, s_G(lam) is the polynomial
sum over eigenvalues e of rho_lam(A_G) of x^e (integer coefficients).
  disjoint union: s_{G1+G2}(lam) = sum_{mu,nu} c^lam_{mu,nu} s_G1(mu) s_G2(nu)
  complement:     s_{co G}(lam)(x) = x^{c(lam)} s_G(lam)(1/x), c(lam) = content sum
(A_{co G} = C - A_G with C the central class sum of all transpositions.)
Full spectrum polynomial: sum_lam f_lam s_G(lam).
Usage: python3 -I cographs.py NMAX OUTFILE
"""
import sys
from math import factorial
from functools import lru_cache
import numpy as np


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


@lru_cache(maxsize=None)
def mn_char(lam, alpha):
    """Murnaghan-Nakayama: chi^lam at cycle type alpha (both tuples)."""
    if not alpha:
        return 1 if sum(lam) == 0 else 0
    r = alpha[0]
    rest = alpha[1:]
    L = len(lam)
    beta = [lam[i] + (L - 1 - i) for i in range(L)]
    bs = set(beta)
    total = 0
    for b in beta:
        nb = b - r
        if nb < 0 or nb in bs:
            continue
        sign = (-1) ** sum(1 for c in beta if nb < c < b)
        newb = sorted([c for c in beta if c != b] + [nb], reverse=True)
        L2 = len(newb)
        mu = tuple(x for x in (newb[i] - (L2 - 1 - i) for i in range(L2)) if x > 0)
        total += sign * mn_char(mu, rest)
    return total


def zee(alpha):
    from collections import Counter
    z = 1
    for i, m in Counter(alpha).items():
        z *= i ** m * factorial(m)
    return z


PARTS = {}
INDEX = {}
CHAR = {}


def setup(N):
    for k in range(0, N + 1):
        P = list(partitions(k))
        PARTS[k] = P
        INDEX[k] = {p: i for i, p in enumerate(P)}
        CHAR[k] = [[mn_char(l, a) for a in P] for l in P]


LR = {}


def lr(a, b):
    """dict (i_mu, j_nu) -> list of (l_lam, c) with c = c^lam_{mu nu} > 0."""
    if (a, b) in LR:
        return LR[(a, b)]
    from fractions import Fraction
    Pa, Pb, Pn = PARTS[a], PARTS[b], PARTS[a + b]
    za = [zee(x) for x in Pa]
    zb = [zee(x) for x in Pb]
    out = {}
    for i, mu in enumerate(Pa):
        for j, nu in enumerate(Pb):
            lst = []
            for l, lam in enumerate(Pn):
                s = Fraction(0)
                for ia, al in enumerate(Pa):
                    if CHAR[a][i][ia] == 0:
                        continue
                    for ib, be in enumerate(Pb):
                        if CHAR[b][j][ib] == 0:
                            continue
                        g = tuple(sorted(al + be, reverse=True))
                        s += Fraction(CHAR[a][i][ia] * CHAR[b][j][ib] * mn_char(lam, g), za[ia] * zb[ib])
                assert s.denominator == 1 and s >= 0
                if s:
                    lst.append((l, int(s)))
            out[(i, j)] = lst
    LR[(a, b)] = out
    return out


def content_sum(lam):
    return sum(j - i for i, r in enumerate(lam) for j in range(r))


def dimf(lam):
    return mn_char(lam, (1,) * sum(lam))


class G:
    __slots__ = ("k", "m", "s", "deg", "expr")

    def __init__(self, k, m, s, deg, expr):
        self.k, self.m, self.s, self.deg, self.expr = k, m, s, deg, expr


def union(g1, g2):
    a, b = g1.k, g2.k
    m = g1.m + g2.m
    s = np.zeros((len(PARTS[a + b]), 2 * m + 1), dtype=np.int64)
    L = lr(a, b)
    for (i, j), lst in L.items():
        conv = np.convolve(g1.s[i], g2.s[j])
        for l, c in lst:
            s[l] += c * conv
    return G(a + b, m, s, tuple(sorted(g1.deg + g2.deg)), ("U", g1.expr, g2.expr))


def complement(g):
    k = g.k
    M = k * (k - 1) // 2 - g.m
    s = np.zeros((len(PARTS[k]), 2 * M + 1), dtype=np.int64)
    for l, lam in enumerate(PARTS[k]):
        c = content_sum(lam)
        # eigenvalue e -> c - e ; old index e + m, new index c - e + M
        old = g.s[l]
        for idx in np.nonzero(old)[0]:
            e = idx - g.m
            s[l, c - e + M] += old[idx]
    return G(k, M, s, tuple(sorted(k - 1 - d for d in g.deg)), ("C", g.expr))


def triangles(g):
    """from cotree expression, via edges"""
    E = edges(g.expr, 0)[1]
    adj = {}
    for u, v in E:
        adj.setdefault(u, set()).add(v)
        adj.setdefault(v, set()).add(u)
    t = 0
    for u, v in E:
        t += len(adj[u] & adj[v])
    return t // 3


def edges(expr, start):
    """returns (vertex list, edge list) with vertices start.."""
    if expr == "K1":
        return [start], []
    if expr[0] == "U":
        V1, E1 = edges(expr[1], start)
        V2, E2 = edges(expr[2], start + len(V1))
        return V1 + V2, E1 + E2
    V, E = edges(expr[1], start)
    Es = set(E)
    comp = [(u, v) for i, u in enumerate(V) for v in V[i + 1:] if (u, v) not in Es and (v, u) not in Es]
    return V, comp


def main():
    N = int(sys.argv[1])
    outf = sys.argv[2]
    setup(N)
    K1 = G(1, 0, np.ones((1, 1), dtype=np.int64), (0,), "K1")
    conn = {1: [K1]}  # connected cographs by size
    fdims = {k: np.array([dimf(l) for l in PARTS[k]], dtype=object) for k in range(N + 1)}
    log = open(outf, "w")
    for k in range(2, N + 1):
        # disconnected cographs on k: multisets of >=2 connected cographs, sizes sum to k
        items = [(sz, i) for sz in range(1, k) for i in range(len(conn[sz]))]
        disc = []

        def rec(start, remaining, cur, ncomp):
            if remaining == 0:
                if ncomp >= 2:
                    disc.append(cur)
                return
            for t in range(start, len(items)):
                sz, i = items[t]
                if sz > remaining:
                    break
                g = conn[sz][i]
                rec(t, remaining - sz, g if cur is None else union(cur, g), ncomp + 1)

        rec(0, k, None, 0)
        conn[k] = [complement(d) for d in disc]
        allg = disc + conn[k]
        # full spectra
        seen = {}
        coll = 0
        for g in allg:
            fd = fdims[k]
            spec = np.zeros(2 * g.m + 1, dtype=object)
            for l in range(len(PARTS[k])):
                spec = spec + fd[l] * g.s[l].astype(object)
            key = (g.m, tuple(spec))
            if key in seen:
                coll += 1
                h = seen[key]
                t1, t2 = triangles(g), triangles(h)
                print(f"COLLISION k={k} m={g.m} T={t1},{t2} deg={g.deg} / {h.deg}", file=log, flush=True)
                print(f"  G1 edges {edges(g.expr, 1)[1]}", file=log)
                print(f"  G2 edges {edges(h.expr, 1)[1]}", file=log, flush=True)
            else:
                seen[key] = g
            assert spec.sum() == factorial(k)
        print(f"k={k} cographs={len(allg)} connected={len(conn[k])} distinct_spectra={len(seen)} collisions={coll}",
              file=log, flush=True)
        if k + 1 > N:
            break
        # free memory of disconnected list (connected kept for later unions)
        del disc, allg, seen


if __name__ == "__main__":
    main()
