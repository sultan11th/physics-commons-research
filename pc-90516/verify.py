"""Checker for PC-90516: finitely many even moments of the interchange spectrum do not determine
the number of triangles (Question 4, second part, of arXiv:2610.14373), with explicit pairs.

Run from inside out/:  python3 -I verify.py      (reads pairs.json, exact integer/rational arithmetic)
Notation: for a graph G with edge set E, W_k(G) = tr(A_G^k)/n! = number of words of length k in the
transpositions of E whose product is the identity (M_k = n! W_k).  Z_G(t) = sum_k W_k t^k/k!.
kappa_k(G) = k! [t^k] log Z_G(t).
"""
import sys
import os
import json
import itertools
import time
from fractions import Fraction
from math import comb, factorial, lcm
import numpy as np

T0 = time.time()
RESULTS = {}


def report(n, ok, msg):
    RESULTS[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'} - {msg}", flush=True)


# ---------------------------------------------------------------- exact tools
def brute_W(n, E, K):
    """Regular representation of S_n, iterate v <- sum_e v(sigma o tau_e), read the identity entry.
    Python integers (object arrays), exact."""
    perms = list(itertools.permutations(range(n)))
    idx = {p: i for i, p in enumerate(perms)}
    tr = []
    for (u, v) in E:
        tgt = np.empty(len(perms), dtype=np.int64)
        for i, p in enumerate(perms):
            q = list(p)
            q[u], q[v] = q[v], q[u]
            tgt[i] = idx[tuple(q)]
        tr.append(tgt)
    vec = np.zeros(len(perms), dtype=object)
    vec[idx[tuple(range(n))]] = 1
    W = [1]
    for _ in range(K):
        new = np.zeros(len(perms), dtype=object)
        for t in tr:
            new = new + vec[t]
        vec = new
        W.append(int(vec[idx[tuple(range(n))]]))
    return W


def brute_W_fast(n, E, K):
    """Same walk as brute_W, vectorised with int64. Exact as long as m^K < 2^62 (asserted):
    every entry of the walk vector after k steps is at most m^k."""
    m = len(E)
    assert m ** K < 2 ** 62
    P = np.array(list(itertools.permutations(range(n))), dtype=np.int64)  # lexicographic order
    w = n ** np.arange(n - 1, -1, -1, dtype=np.int64)
    codes = P @ w  # increasing, since the order is lexicographic
    tr = []
    for (u, v) in E:
        c2 = codes + (P[:, v] - P[:, u]) * w[u] + (P[:, u] - P[:, v]) * w[v]
        tr.append(np.searchsorted(codes, c2))
    vec = np.zeros(len(P), dtype=np.int64)
    vec[0] = 1  # the identity is the first permutation
    W = [1]
    for _ in range(K):
        new = np.zeros(len(P), dtype=np.int64)
        for t in tr:
            new += vec[t]
        vec = new
        W.append(int(vec[0]))
    return W


def sparse_W(E, K):
    """W_0..W_K using W_{2j} = sum_sigma c_j(sigma)^2 where A^j = sum c_j(sigma) sigma (sparse),
    and W_odd = 0 (an odd product of transpositions is odd)."""
    cur = {frozenset(): 1}
    W = [1] + [0] * K
    for j in range(1, K // 2 + 1):
        nxt = {}
        for perm, c in cur.items():
            d = dict(perm)
            for (a, b) in E:
                e = dict(d)
                sa, sb = d.get(a, a), d.get(b, b)
                e[a], e[b] = sb, sa
                if e[a] == a:
                    del e[a]
                if e[b] == b:
                    del e[b]
                key = frozenset(e.items())
                nxt[key] = nxt.get(key, 0) + c
        cur = nxt
        W[2 * j] = sum(c * c for c in cur.values())
    return W


def cumulants(W):
    K = len(W) - 1
    k = [Fraction(0)] * (K + 1)
    for n in range(1, K + 1):
        k[n] = Fraction(W[n]) - sum(comb(n - 1, j - 1) * k[j] * W[n - j] for j in range(1, n))
    return k


def moments_from_cumulants(k):
    K = len(k) - 1
    W = [Fraction(1)] + [Fraction(0)] * K
    for n in range(1, K + 1):
        W[n] = sum(comb(n - 1, j - 1) * k[j] * W[n - j] for j in range(1, n + 1))
    return W


def egf_product(W1, W2):
    K = min(len(W1), len(W2)) - 1
    return [sum(comb(k, j) * W1[j] * W2[k - j] for j in range(k + 1)) for k in range(K + 1)]


def union_W(parts, K):
    """parts: list of (W list, multiplicity); exact EGF product."""
    # Z of a disjoint union is the product of the Z of the parts (Lemma 2), so cumulants add.
    # Multiplicities can be huge (D up to 2.6e10 for r = 8), hence the cumulant route.
    k = [Fraction(0)] * (K + 1)
    for Wc, mult in parts:
        kc = cumulants(Wc[:K + 1])
        for i in range(K + 1):
            k[i] += mult * kc[i]
    W = moments_from_cumulants(k)
    assert all(x.denominator == 1 for x in W)
    return [int(x) for x in W]


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def dim(lam):
    n = sum(lam)
    if n == 0:
        return 1
    conj = [sum(1 for r in lam if r > j) for j in range(lam[0])]
    h = 1
    for i, r in enumerate(lam):
        for j in range(r):
            h *= (r - j - 1) + (conj[j] - i - 1) + 1
    return factorial(n) // h


def star_W(s, K):
    """W_k(K_{1,s}): A = Jucys-Murphy element J_{s+1}; eigenvalue = content of the box b added to mu |- s,
    multiplicity f_mu f_{mu+b} in the regular representation."""
    W = [0] * (K + 1)
    for mu in partitions(s):
        fmu = dim(mu)
        rows = list(mu) + [0]
        for i in range(len(rows)):
            if i == 0 or rows[i] < rows[i - 1]:
                lam = list(rows)
                lam[i] += 1
                lam = tuple(x for x in lam if x > 0)
                c = rows[i] - i
                w = fmu * dim(lam)
                p = 1
                for k in range(K + 1):
                    W[k] += w * p
                    p *= c
    nf = factorial(s + 1)
    assert all(x % nf == 0 for x in W)
    return [x // nf for x in W]


def k3_W(K):
    # spectrum of A_{K3} on S_3: 3 (trivial), -3 (sign), 0 with multiplicity 4
    return [1] + [(3 ** k + (-3) ** k) // 6 for k in range(1, K + 1)]


def solve(M, b):
    n = len(M)
    A = [list(map(Fraction, row)) + [Fraction(b[i])] for i, row in enumerate(M)]
    for c in range(n):
        p = next((r for r in range(c, n) if A[r][c] != 0), None)
        if p is None:
            return None
        A[c], A[p] = A[p], A[c]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c] / A[c][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [A[i][n] / A[i][i] for i in range(n)]


def det(M):
    n = len(M)
    A = [list(map(Fraction, row)) for row in M]
    d = Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if A[r][c] != 0), None)
        if p is None:
            return Fraction(0)
        if p != c:
            A[c], A[p] = A[p], A[c]
            d = -d
        d *= A[c][c]
        for r in range(c + 1, n):
            f = A[r][c] / A[c][c]
            A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return d


def triangles(E):
    adj = {}
    for a, b in E:
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    return sum(len(adj[a] & adj[b]) for a, b in E) // 3


def is_connected(E):
    adj = {}
    for a, b in E:
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    start = next(iter(adj))
    seen, stack = {start}, [start]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return len(seen) == len(adj)


def relabel(E):
    vs = sorted({v for e in E for v in e})
    m = {v: i for i, v in enumerate(vs)}
    return len(vs), [(m[a], m[b]) for a, b in E]


def star_edges(s):
    return [(0, i) for i in range(1, s + 1)]


def parse(s):
    return [(int(e[0]) - 1, int(e[1]) - 1) for e in s.split(",")]


# ---------------------------------------------------------------- CLAIM 1
def claim1():
    ok = True
    # (a) brute force reproduces arXiv:2610.14373 Proposition 7(a)
    G1 = parse("15,16,17,26,27,36,37,46,47,57,67")
    G2 = parse("14,16,17,25,26,27,35,37,46,47,57")
    W1, W2 = brute_W(7, G1, 10), brute_W(7, G2, 10)
    ok &= W1[2:8:2] == [11, 337, 15837] == W2[2:8:2]
    ok &= (W1[8], W2[8]) == (948029, 958353)
    ok &= (triangles(G1), triangles(G2)) == (5, 4)
    ok &= all(W1[k] == 0 for k in range(1, 11, 2))
    # (b) sparse method agrees with brute force
    ok &= sparse_W(G1, 10) == W1 and sparse_W(G2, 10) == W2
    # (c) product rule for disjoint unions, isolated sites irrelevant
    K = 12
    Wk3, Wst2 = k3_W(K), star_W(2, K)
    ok &= brute_W(3, [(0, 1), (0, 2), (1, 2)], K) == Wk3
    ok &= brute_W(3, [(0, 1), (0, 2)], K) == Wst2
    Wu = brute_W(7, [(0, 1), (0, 2), (1, 2), (3, 4), (3, 5)], K)  # K3 + K_{1,2} + one isolated site
    ok &= Wu == egf_product(Wk3, Wst2)
    ok &= brute_W(5, [(0, 1), (0, 2), (1, 2)], K) == Wk3
    # negative control: a plain (non-binomial) convolution must not reproduce the union
    wrong = [sum(Wk3[j] * Wst2[k - j] for j in range(k + 1)) for k in range(K + 1)]
    neg = wrong != Wu
    # (d) locality lemma on a test graph X: g_2j(Q) = sum_{S subset Q} (-1)^{|Q-S|} kappa_2j(S)
    X = [(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (4, 5), (1, 6)]  # triangle with a 3-path and a pendant edge
    J = 4
    kap = {}
    for mask in range(1 << len(X)):
        S = [X[i] for i in range(len(X)) if mask >> i & 1]
        kap[mask] = cumulants(sparse_W(S, 2 * J))
    loc_ok = True
    for Qm in range(1, 1 << len(X)):
        Q = [X[i] for i in range(len(X)) if Qm >> i & 1]
        nv = len({v for e in Q for v in e})
        conn = is_connected(Q)
        sub = Qm
        g = [Fraction(0)] * (J + 1)
        while True:
            sign = (-1) ** (bin(Qm).count("1") - bin(sub).count("1"))
            for j in range(1, J + 1):
                g[j] += sign * kap[sub][2 * j]
            if sub == 0:
                break
            sub = (sub - 1) & Qm
        for j in range(1, J + 1):
            if (not conn or nv > j + 1) and g[j] != 0:
                loc_ok = False
    ok &= loc_ok
    return ok and neg, (f"moment code reproduces Prop. 7(a) (W=11,337,15837; W_8=948029/958353); sparse=brute; "
                        f"Z(K3+K12+K1)=Z(K3)Z(K12); locality g_2j(Q)=0 for disconnected Q or |V(Q)|>j+1 "
                        f"(all {2**len(X)-1} edge subsets of a 7-edge graph, j<=4); negative control rejected={neg}")


# ---------------------------------------------------------------- CLAIM 2
def semicircle_cumulants(J):
    W = [0] * (2 * J + 1)
    for j in range(J + 1):
        W[2 * j] = comb(2 * j, j) // (j + 1)
    return cumulants(W)


def claim2():
    ok = True
    K = 12
    for s in range(1, 6):
        ok &= star_W(s, K) == brute_W(s + 1, star_edges(s), K)
    # stars with up to 8 leaves (all stars used by the pairs of Claim 3), orders up to 18
    for s in range(1, 9):
        ok &= star_W(s, 18) == brute_W_fast(s + 1, star_edges(s), 18)
    # the fast walk agrees with the object-array walk on the paper's 7-site graphs
    G1 = parse("15,16,17,26,27,36,37,46,47,57,67")
    ok &= brute_W_fast(7, G1, 10) == brute_W(7, G1, 10)
    JMAX = 10
    c = semicircle_cumulants(60)
    neg_fail = True
    for j in range(1, JMAX + 1):
        svals = list(range(0, j + 5))
        Wv = [star_W(s, 2 * j)[2 * j] for s in svals]
        kv = [cumulants(star_W(s, 2 * j))[2 * j] for s in svals]

        def diffs(v, order):
            for _ in range(order):
                v = [v[i + 1] - v[i] for i in range(len(v) - 1)]
            return v
        cat = comb(2 * j, j) // (j + 1)
        ok &= all(x == 0 for x in diffs(Wv, j + 1))
        ok &= all(x == factorial(j) * cat for x in diffs(Wv, j))
        ok &= all(x == 0 for x in diffs(kv, j + 1))
        ok &= all(x == factorial(j) * c[2 * j] for x in diffs(kv, j))
        ok &= kv[0] == 0
        # negative control: "degree <= j-1" must be false
        neg_fail &= any(x != 0 for x in diffs(kv, j))
    signs = all(((-1) ** (j - 1)) * c[2 * j] > 0 for j in range(1, 61))
    ok &= signs and [c[2], c[4], c[6], c[8]] == [1, -1, 5, -56]
    # numerical sanity of the Bessel-zero formula c_2n = (2n)! (-1)^(n-1) 4^n sigma_n / n, n = 2..6
    import mpmath
    mpmath.mp.dps = 30
    zs = [mpmath.besseljzero(1, k) for k in range(1, 401)]
    num_ok = True
    for nn in range(2, 7):
        sig = mpmath.fsum(z ** (-2 * nn) for z in zs)
        val = factorial(2 * nn) * (-1) ** (nn - 1) * 4 ** nn * sig / nn
        num_ok &= abs(val - c[2 * nn]) < mpmath.mpf(10) ** -6 * abs(c[2 * nn])
    ok &= num_ok
    return ok and neg_fail, (f"star moments (content formula = brute force, s<=8, orders<=18); for j<=10 W_2j(K_1s) has degree j "
                             f"with s^j coefficient Cat_j and kappa_2j(K_1s) has degree j with leading coefficient c_2j; "
                             f"(-1)^(j-1) c_2j > 0 for j<=60; Bessel-zero formula matches n=2..6 numerically; "
                             f"negative control (degree <= j-1) rejected={neg_fail}")


# ---------------------------------------------------------------- CLAIM 3
def claim3(P):
    ok = True
    RM = 12
    K = 2 * RM
    starK = {s: cumulants(star_W(s, K)) for s in range(1, RM + 1)}
    for r in range(1, RM + 1):
        ok &= det([[starK[s][2 * j] for s in range(1, r + 1)] for j in range(1, r + 1)]) != 0
    k3K = cumulants(k3_W(K))
    sizes = []
    neg_ok = True
    for rec in P["star_pairs"]:
        r = rec["r"]
        lam = solve([[starK[s][2 * j] for s in range(1, r + 1)] for j in range(1, r + 1)],
                    [k3K[2 * j] for j in range(1, r + 1)])
        ok &= [str(x) for x in lam] == rec["lambda"]
        D = rec["D"]
        al = {int(s): c for s, c in rec["G_stars"].items()}
        be = {int(s): c for s, c in rec["H_stars"].items()}
        KK = 2 * r + 2
        Wst = {s: star_W(s, KK) for s in range(1, r + 1)}
        WG = union_W([(k3_W(KK), D)] + [(Wst[s], c) for s, c in al.items()], KK)
        WH = union_W([(Wst[s], c) for s, c in be.items()], KK)
        ok &= all(WG[2 * j] == WH[2 * j] for j in range(1, r + 1)) and WG[KK] != WH[KK]
        nG = 3 * D + sum((s + 1) * c for s, c in al.items())
        nH = sum((s + 1) * c for s, c in be.items())
        ok &= rec["n"] == max(nG, nH) and D >= 1
        sizes.append(rec["n"])
        # triangle counts: D disjoint triangles vs a forest
        if r <= 3:
            EG, off = [], 0
            for _ in range(D):
                EG += [(off, off + 1), (off, off + 2), (off + 1, off + 2)]
                off += 3
            for s, c in al.items():
                for _ in range(c):
                    EG += [(off, off + i) for i in range(1, s + 1)]
                    off += s + 1
            ok &= triangles(EG) == D
            if r <= 2:  # direct check of the whole union by sparse word counts
                EH, off = [], 0
                for s, c in be.items():
                    for _ in range(c):
                        EH += [(off, off + i) for i in range(1, s + 1)]
                        off += s + 1
                ok &= sparse_W(EG, KK) == WG and sparse_W(EH, KK) == WH
        # negative control: remove one star from H
        s0 = min(be)
        be2 = dict(be)
        be2[s0] -= 1
        WH2 = union_W([(Wst[s], c) for s, c in be2.items()], KK)
        neg_ok &= any(WG[2 * j] != WH2[2 * j] for j in range(1, r + 1))
    return ok and neg_ok, (f"star matrices invertible for r<=12; pairs D*K3+stars vs stars equal in W_2..W_2r, "
                           f"differ at W_2r+2, T = D vs 0, for r=1..8 with n = {sizes}; negative control rejected={neg_ok}")


# ---------------------------------------------------------------- CLAIM 4
def tail(edges, root, nv, L):
    E, prev = list(edges), root
    for i in range(L):
        E.append((prev, nv + i))
        prev = nv + i
    return E, nv + L, prev


def piece(kind, s, L):
    if kind == "K3":
        return tail([(0, 1), (0, 2), (1, 2)], 0, 3, L)
    if kind == "C4":
        return tail([(0, 1), (1, 2), (2, 3), (0, 3)], 0, 4, L)
    return tail(star_edges(s), 0, s + 1, L)


def glue(parts):
    E, off = [], 1
    for edges, v, end in parts:
        E += [(a + off, b + off) for a, b in edges]
        E.append((0, end + off))
        off += v
    return E, off


def connected_system(r, L):
    pk = {}
    for name, kind, s in [("K3", "K3", 0), ("C4", "C4", 0)] + [(f"X{s}", "X", s) for s in range(r + 1)]:
        E, v, end = piece(kind, s, L)
        pk[name] = ((E, v, end), cumulants(sparse_W(E, 2 * r)))
    M = [[Fraction(1)] * (r + 1)] + [[pk[f"X{s}"][1][2 * j] for s in range(r + 1)] for j in range(1, r + 1)]
    b = [Fraction(0)] + [pk["K3"][1][2 * j] - pk["C4"][1][2 * j] for j in range(1, r + 1)]
    return pk, M, b


def build_connected(r, L):
    pk, M, b = connected_system(r, L)
    lam = solve(M, b)
    D = lcm(*[x.denominator for x in lam])
    al = {s: int(-D * lam[s]) for s in range(r + 1) if lam[s] < 0}
    be = {s: int(D * lam[s]) for s in range(r + 1) if lam[s] > 0}
    G = [pk["K3"][0]] * D + [pk[f"X{s}"][0] for s, c in al.items() for _ in range(c)]
    H = [pk["C4"][0]] * D + [pk[f"X{s}"][0] for s, c in be.items() for _ in range(c)]
    (EG, nG), (EH, nH) = glue(G), glue(H)
    return lam, D, EG, nG, EH, nH


def claim4(P):
    ok = True
    info = []
    for rec in P["connected_pairs"]:
        r = rec["r"]
        lam, D, EG, nG, EH, nH = build_connected(r, r)
        EGs = [tuple(e) for e in rec["G_edges"]]
        EHs = [tuple(e) for e in rec["H_edges"]]
        ok &= EG == EGs and EH == EHs and nG == nH == rec["n"] and D == rec["D"]
        ok &= is_connected(EG) and is_connected(EH)
        ok &= len({v for e in EG for v in e}) == nG and len({v for e in EH for v in e}) == nH
        TG, TH = triangles(EG), triangles(EH)
        ok &= TG - TH == D and D >= 1
        KK = 2 * r + 2 if r <= 2 else 2 * r
        WG, WH = sparse_W(EG, KK), sparse_W(EH, KK)
        ok &= all(WG[2 * j] == WH[2 * j] for j in range(1, r + 1))
        if r <= 2:
            ok &= WG[KK] != WH[KK]
        info.append(f"r={r}: n={nG}, m={len(EG)}, T={TG} vs {TH}, W_2..W_{2*r}={WG[2:2*r+1:2]}")
    # the linear system of Theorem B is uniquely solvable for r <= 5
    for r in range(1, 6):
        _, M, _ = connected_system(r, r)
        ok &= det(M) != 0
    # negative control: same recipe for r = 2 but tails of length 0 (heads glued directly) must fail
    lam, D, EG, nG, EH, nH = build_connected(2, 0)
    WG, WH = sparse_W(EG, 4), sparse_W(EH, 4)
    neg = nG != nH or WG[2] != WH[2] or WG[4] != WH[4]
    return ok and neg, ("connected pairs built by the tail-and-glue recipe; direct word counts on the whole graphs: "
                        + "; ".join(info) + f"; system invertible for r<=5; negative control (no tails) rejected={neg}")


# ---------------------------------------------------------------- CLAIM 5
def claim5(P):
    ok = True
    cache = {}
    info = []
    for rec in P["lll_pairs"]:
        r = rec["r"]
        KK = 2 * r + 2
        sides = []
        for side in ("G", "H"):
            parts, nv, T = [], 0, 0
            for edges, mult in rec[side]:
                E = [(a - 1, b - 1) for a, b in edges]
                n, E = relabel(E)
                ok &= is_connected(E) and n <= 7
                key = (n, tuple(sorted(E)))
                if key not in cache or len(cache[key]) < KK + 1:
                    cache[key] = brute_W(n, E, KK)
                parts.append((cache[key], mult))
                nv += n * mult
                T += triangles(E) * mult
            sides.append((union_W(parts, KK), nv, T))
        (WG, nG, TG), (WH, nH, TH) = sides
        ok &= all(WG[2 * j] == WH[2 * j] for j in range(1, r + 1)) and WG[KK] != WH[KK]
        ok &= TG - TH == rec["dT"] != 0 and max(nG, nH) == rec["n"]
        info.append(f"r={r}: n={rec['n']}, T={TG} vs {TH}")
    return ok, "disjoint unions of connected graphs on <=7 sites, brute-force component moments: " + "; ".join(info)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    P = json.load(open(os.path.join(here, "pairs.json")))
    for n, f in [(1, claim1), (2, claim2), (3, lambda: claim3(P)), (4, lambda: claim4(P)), (5, lambda: claim5(P))]:
        t = time.time()
        try:
            ok, msg = f()
        except Exception as e:  # any crash is a failure
            ok, msg = False, f"exception {e!r}"
        report(n, ok, msg + f" [{time.time() - t:.0f}s]")
    print(f"total time {time.time() - T0:.0f}s")
    sys.exit(0 if all(RESULTS.values()) and len(RESULTS) == 5 else 1)
