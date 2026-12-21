"""Search for small pairs (G, H) with equal W_2..W_2r and different triangle counts,
as disjoint unions of connected cographs on <= KMAX sites (exact spectra from cographs.py).
Method: LLL on the lattice {c in Z^N} with large weight on the cumulant relations.
Usage: python3 -I smallpairs.py KMAX RMIN RMAX OUTFILE
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction
from math import factorial, lcm
import numpy as np
import cographs as C
from fallbackA import cumulants
from sympy.polys.matrices import DomainMatrix
from sympy import ZZ


def connected_cographs(KMAX):
    C.setup(KMAX)
    K1 = C.G(1, 0, np.ones((1, 1), dtype=np.int64), (0,), "K1")
    conn = {1: [K1]}
    for k in range(2, KMAX + 1):
        items = [(sz, i) for sz in range(1, k) for i in range(len(conn[sz]))]
        disc = []

        def rec(start, remaining, cur):
            if remaining == 0:
                disc.append(cur)
                return
            for t in range(start, len(items)):
                sz, i = items[t]
                if sz > remaining:
                    break
                g = conn[sz][i]
                rec(t, remaining - sz, g if cur is None else C.union(cur, g))

        rec(0, k, None)
        conn[k] = [C.complement(d) for d in disc if d is not None]
    out = []
    for k in range(2, KMAX + 1):
        for g in conn[k]:
            spec = sum(C.dimf(l) * g.s[i].astype(object) for i, l in enumerate(C.PARTS[k]))
            out.append((g, spec))
    return out


def moments(g, spec, K):
    k = g.k
    return [sum(int(spec[j]) * (j - g.m) ** p for j in range(len(spec)) if spec[j]) // factorial(k) for p in range(K + 1)]


def main():
    KMAX, RMIN, RMAX = map(int, sys.argv[1:4])
    outf = open(sys.argv[4], "w")
    pool = connected_cographs(KMAX)
    K = 2 * RMAX + 2
    data = []
    for g, spec in pool:
        W = moments(g, spec, K)
        data.append((g, W, cumulants(W), C.triangles(g)))
    print(f"pool size {len(data)}", file=outf, flush=True)
    N = len(data)
    for r in range(RMIN, RMAX + 1):
        den = lcm(*[d[2][2 * j].denominator for d in data for j in range(1, r + 1)])
        BIG = 10 ** 12
        rows = []
        for i, (g, W, kk, T) in enumerate(data):
            row = [0] * N
            row[i] = g.k  # weight by size
            row += [int(kk[2 * j] * den) * BIG for j in range(1, r + 1)]
            rows.append([ZZ(x) for x in row])
        M = DomainMatrix(rows, (N, N + r), ZZ).lll()
        Mm = M.to_Matrix()
        best = None
        for row in Mm.tolist():
            if any(row[N:]):
                continue
            c = [int(row[i]) // data[i][0].k for i in range(N)]
            dT = sum(c[i] * data[i][3] for i in range(N))
            if dT == 0:
                continue
            nP = sum(c[i] * data[i][0].k for i in range(N) if c[i] > 0)
            nN = sum(-c[i] * data[i][0].k for i in range(N) if c[i] < 0)
            n = max(nP, nN)
            if best is None or n < best[0]:
                best = (n, c, dT)
        if best is None:
            print(f"r={r}: no vector with dT != 0 in reduced basis", file=outf, flush=True)
            continue
        n, c, dT = best
        comps_G = [(data[i][0].expr, c[i]) for i in range(N) if c[i] > 0]
        comps_H = [(data[i][0].expr, -c[i]) for i in range(N) if c[i] < 0]
        # recheck moments exactly through cumulant sums
        kG = [sum(c[i] * data[i][2][q] for i in range(N) if c[i] > 0) for q in range(K + 1)]
        kH = [sum(-c[i] * data[i][2][q] for i in range(N) if c[i] < 0) for q in range(K + 1)]
        eq = all(kG[2 * j] == kH[2 * j] for j in range(1, r + 1))
        print(f"r={r}: n={n} dT={dT} eq={eq} next_cumulant_differs={kG[2*r+2] != kH[2*r+2]}", file=outf)
        print(f"  G: {[(C.edges(e, 1)[1], m) for e, m in comps_G]}", file=outf)
        print(f"  H: {[(C.edges(e, 1)[1], m) for e, m in comps_H]}", file=outf, flush=True)
        import json
        rec = {"r": r, "n": n, "dT": dT,
               "G": [[C.edges(e, 1)[1], m] for e, m in comps_G],
               "H": [[C.edges(e, 1)[1], m] for e, m in comps_H]}
        print("JSON " + json.dumps(rec), file=outf, flush=True)


if __name__ == "__main__":
    main()
