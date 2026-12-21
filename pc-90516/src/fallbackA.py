"""Fallback A exploration: star cumulants, K3 in the span of stars, explicit pairs.

Usage: python3 -I fallbackA.py RMAX
All arithmetic exact (int, Fraction).
"""
import sys
from fractions import Fraction
from math import comb, factorial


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
    """Number of standard Young tableaux (hook length formula)."""
    n = sum(lam)
    conj = [sum(1 for r in lam if r > j) for j in range(lam[0])] if lam else []
    h = 1
    for i, r in enumerate(lam):
        for j in range(r):
            h *= (r - j - 1) + (conj[j] - i - 1) + 1
    return factorial(n) // h


def star_moments(s, K):
    """W_k(K_{1,s}) for k = 0..K. Spectrum of the JM element J_{s+1}:
    eigenvalue c(b) with multiplicity f_mu * f_{mu+b} over mu |- s, b addable."""
    W = [0] * (K + 1)
    n = s + 1
    for mu in partitions(s):
        fmu = dim(mu)
        rows = list(mu) + [0]
        for i in range(len(rows)):
            if i == 0 or rows[i] < rows[i - 1]:
                lam = list(rows)
                lam[i] += 1
                lam = tuple(r for r in lam if r > 0)
                c = rows[i] - i  # content of the added box (column rows[i], row i)
                w = fmu * dim(lam)
                p = 1
                for k in range(K + 1):
                    W[k] += w * p
                    p *= c
    nf = factorial(n)
    assert all(x % nf == 0 for x in W)
    return [x // nf for x in W]


def k3_moments(K):
    return [1] + [(3 ** k + (-3) ** k) // 6 for k in range(1, K + 1)]


def cumulants(W):
    """k_j from moments W_j (W_0 = 1): W_n = sum_{j=1}^n C(n-1,j-1) k_j W_{n-j}."""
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


def solve(M, b):
    """Solve M x = b exactly (M square, list of lists of Fractions)."""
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


def semicircle_cumulants(J):
    cat = [comb(2 * j, j) // (j + 1) for j in range(J + 1)]
    W = [0] * (2 * J + 1)
    for j in range(J + 1):
        W[2 * j] = cat[j]
    return cumulants(W)


if __name__ == "__main__":
    from math import lcm
    RMAX = int(sys.argv[1])
    K = 2 * RMAX + 2
    starW = {s: star_moments(s, K) for s in range(1, RMAX + 1)}
    starK = {s: cumulants(starW[s]) for s in starW}
    k3K = cumulants(k3_moments(K))
    sc = semicircle_cumulants(RMAX + 1)
    print("semicircle cumulants c_2j:", [str(sc[2 * j]) for j in range(1, RMAX + 2)])
    for r in range(1, RMAX + 1):
        M = [[starK[s][2 * j] for s in range(1, r + 1)] for j in range(1, r + 1)]
        a = solve(M, [k3K[2 * j] for j in range(1, r + 1)])
        D = lcm(*[x.denominator for x in a])
        neg = {s: -D * a[s - 1] for s in range(1, r + 1) if a[s - 1] < 0}
        pos = {s: D * a[s - 1] for s in range(1, r + 1) if a[s - 1] > 0}
        nG = 3 * D + sum((s + 1) * c for s, c in neg.items())
        nH = sum((s + 1) * c for s, c in pos.items())
        # check moments via cumulant sums
        kG = [D * k3K[i] + sum(c * starK[s][i] for s, c in neg.items()) for i in range(K + 1)]
        kH = [sum(c * starK[s][i] for s, c in pos.items()) for i in range(K + 1)]
        WG, WH = moments_from_cumulants(kG), moments_from_cumulants(kH)
        eq = all(WG[2 * j] == WH[2 * j] for j in range(1, r + 1))
        print(f"r={r} D={D} a={[str(x) for x in a]} nG={nG} nH={nH} equal={eq} "
              f"W_{2*r+2}: {WG[2*r+2]} vs {WH[2*r+2]}")
