"""Connected pairs with equal W_2..W_2r and different triangle counts (Theorem B construction).

Pieces (tail length L = r): K3+ (triangle with a path of L edges at a vertex),
C4+ (4-cycle with a path of L edges at a vertex), X_s (star K_{1,s} with a path of L edges at
the centre), s = 0..r.  Solve sum_s lam_s = 0, sum_s lam_s kappa_2j(X_s) = kappa_2j(K3+) - kappa_2j(C4+),
clear denominators, glue every piece's tail end to one new vertex z.
W_{2j} computed exactly as sum over sigma of c_j(sigma)^2, c_j = coefficients of A^j (sparse).
Usage: python3 -I connected.py RMAX CHECKMAX OUTFILE
"""
import sys
from fractions import Fraction
from math import comb, lcm


def sparse_W(edges, K):
    """W_0..W_K (K even) via W_{2j} = sum_sigma c_j(sigma)^2, W_odd = 0.
    Permutations stored as frozenset of (point, image) for moved points."""
    J = K // 2
    cur = {frozenset(): 1}
    W = [1] + [0] * K
    for j in range(1, J + 1):
        nxt = {}
        for perm, c in cur.items():
            d = dict(perm)
            for (a, b) in edges:
                # right multiplication sigma o (a b): new(a) = sigma(b), new(b) = sigma(a)
                sa, sb = d.get(a, a), d.get(b, b)
                e = dict(d)
                e[a] = sb
                e[b] = sa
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


def solve(M, b):
    n = len(M)
    A = [list(map(Fraction, row)) + [Fraction(b[i])] for i, row in enumerate(M)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c] / A[c][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [A[i][n] / A[i][i] for i in range(n)]


def tail(edges, root, nv, L):
    """append a path of L edges at root; vertices nv..nv+L-1; return edges, new nv, end vertex"""
    E = list(edges)
    prev = root
    for i in range(L):
        E.append((prev, nv + i))
        prev = nv + i
    return E, nv + L, prev


def piece(kind, s, L):
    """returns (edges on 0..v-1, v, tail end)"""
    if kind == "K3":
        E, v, end = tail([(0, 1), (0, 2), (1, 2)], 0, 3, L)
    elif kind == "C4":
        E, v, end = tail([(0, 1), (1, 2), (2, 3), (0, 3)], 0, 4, L)
    else:  # star with s leaves, centre 0
        E, v, end = tail([(0, i) for i in range(1, s + 1)], 0, s + 1, L)
    return E, v, end


def triangles(E):
    adj = {}
    for a, b in E:
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    return sum(len(adj[a] & adj[b]) for a, b in E) // 3


def glue(parts):
    """parts: list of (edges, v, end). New vertex z = 0 adjacent to every tail end."""
    E = []
    off = 1
    for edges, v, end in parts:
        E += [(a + off, b + off) for a, b in edges]
        E.append((0, end + off))
        off += v
    return E, off


def build(r):
    L = r
    K = 2 * r
    pk = {}
    for name, kind, s in [("K3", "K3", 0), ("C4", "C4", 0)] + [(f"X{s}", "X", s) for s in range(r + 1)]:
        E, v, end = piece(kind, s, L)
        pk[name] = (E, v, end, cumulants(sparse_W(E, K)))
    # unknowns lam_0..lam_r ; equations: sum lam = 0 ; sum lam kappa_2j(X_s) = kappa_2j(K3+) - kappa_2j(C4+)
    M = [[Fraction(1)] * (r + 1)] + [[pk[f"X{s}"][3][2 * j] for s in range(r + 1)] for j in range(1, r + 1)]
    b = [Fraction(0)] + [pk["K3"][3][2 * j] - pk["C4"][3][2 * j] for j in range(1, r + 1)]
    lam = solve(M, b)
    D = lcm(*[x.denominator for x in lam])
    alpha = {s: -D * lam[s] for s in range(r + 1) if lam[s] < 0}
    beta = {s: D * lam[s] for s in range(r + 1) if lam[s] > 0}
    partsG = [pk["K3"][:3]] * D + [pk[f"X{s}"][:3] for s, c in alpha.items() for _ in range(int(c))]
    partsH = [pk["C4"][:3]] * D + [pk[f"X{s}"][:3] for s, c in beta.items() for _ in range(int(c))]
    EG, nG = glue(partsG)
    EH, nH = glue(partsH)
    return dict(r=r, L=L, lam=lam, D=D, alpha=alpha, beta=beta, EG=EG, EH=EH, nG=nG, nH=nH)


if __name__ == "__main__":
    RMAX, CHECK = int(sys.argv[1]), int(sys.argv[2])
    out = open(sys.argv[3], "w")
    for r in range(1, RMAX + 1):
        P = build(r)
        line = (f"r={r} L={P['L']} D={P['D']} lam={[str(x) for x in P['lam']]} alpha={ {s: int(c) for s, c in P['alpha'].items()} } "
                f"beta={ {s: int(c) for s, c in P['beta'].items()} } nG={P['nG']} nH={P['nH']} mG={len(P['EG'])} mH={len(P['EH'])} "
                f"TG={triangles(P['EG'])} TH={triangles(P['EH'])}")
        print(line, file=out, flush=True)
        if r <= CHECK:
            WG = sparse_W(P["EG"], 2 * r + 2)
            WH = sparse_W(P["EH"], 2 * r + 2)
            print(f"   direct W_2..W_{2*r+2}: G {WG[2::2]}  H {WH[2::2]}", file=out, flush=True)
