"""Bidegrees c_{n,k} of the sub-Pfaffian graph and CCdeg(S_+(2n)) from Theorem 2 of proof.md.
Usage: python3 -I ccdeg_spinor.py N   prints n, CCdeg and the list c_{n,0..m} for n = 2..N (exact rationals, standard library only)."""
import sys
from fractions import Fraction as Q
from math import factorial as f, comb
def pfaffian(A):
    A = [r[:] for r in A]; n = len(A); res = Q(1)
    for s in range(0, n, 2):
        p = next((j for j in range(s + 1, n) if A[s][j] != 0), None)
        if p is None: return Q(0)
        if p != s + 1:
            A[p], A[s+1] = A[s+1], A[p]
            for r in A: r[p], r[s+1] = r[s+1], r[p]
            res = -res
        v = A[s][s+1]; res *= v
        for i in range(s + 2, n):
            for j in range(s + 2, n): A[i][j] -= (A[s][i]*A[s+1][j] - A[s][j]*A[s+1][i]) / v
    return res
def bidegrees(n):
    r, e, m = n//2, n % 2, comb(n, 2); C = Q(1)
    for k in range(1, n): C /= f(k)
    E = lambda N, a: sum(Q(a)**i / f(i) for i in range(N + 1))
    vals = [C*pfaffian([[Q(0) if j == k else (k-j)*f(j+k-1+2*e)*E(j+k+2*e, a) for k in range(2*r)] for j in range(2*r)])
            for a in range(m + 1)]
    d = vals[:]                                  # Newton interpolation through a = 0..m
    for i in range(1, m + 1):
        for j in range(m, i - 1, -1): d[j] = (d[j] - d[j-1]) / i
    p = [Q(0)]
    for i in range(m, -1, -1):
        q = [Q(0)] + p
        for j, x in enumerate(p): q[j] -= i*x
        q[0] += d[i]; p = q
    return [p[m-k]*f(m-k) for k in range(m + 1)]
if __name__ == "__main__":
    for n in range(2, int(sys.argv[1]) + 1):
        c = bidegrees(n); print(n, sum(c), [str(x) for x in c])
