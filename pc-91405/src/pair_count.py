#!/usr/bin/env python3
"""Independent illustration (not part of the proof): direct count of the excluded pairs of a barrier.
A barrier is a curve b with b'>=1, b(0)=0.  Speed field G(i,r) = least k with r <= k*L*b(i/L).
Counts (X,t): k=G(X), G(X+t(1,k-1)) >= k, heights K*L..M*K*L, and prints count/(L^3 log M).
The proof predicts a value >= 1/6 - o(1) for every curve, near 1/6 for b = x(2a-x)/(2(a-x)), a->1.
Usage: python3 -I pair_count.py L K M curve parameter"""
import math
import sys
import numpy as np

L, K, M, curve, par = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), sys.argv[4], float(sys.argv[5])
x = np.arange(1, L + 1) / L
if curve == "opt":
    b = x * (2 * par - x) / (2 * (par - x))
elif curve == "power":
    b = x + par * x**2
elif curve == "linear":
    b = (1 + par) * x
elif curve == "wave":
    b = x * (4 - x) / (2 * (2 - x)) + par * np.sin(9 * x) ** 2 * x / 20
if np.min(np.diff(b)) * L < 1:
    sys.exit("curve is not closed")
B = np.concatenate(([0.0], L * b))
rng = np.random.default_rng(7)
nc, nr = 300, 2000                       # stratified sample of columns and heights (log-uniform)
tot = 0.0
for c in range(nc):
    i = min(L, 1 + int((c + rng.random()) * L / nc))
    y = np.exp((np.arange(nr) + rng.random(nr)) * math.log(M) / nr)
    r = np.floor(K * L * y)
    k = np.ceil(r / B[i])
    t = np.arange(1, min(L - i, 6 * L // K + 1) + 1)      # longer pairs are left out, so the count is a lower estimate
    if len(t) == 0:
        continue
    # G(Y) >= k  iff  r + (k-1) t > (k-1) B[i+t].  convex curves: the set of t is an interval from 1
    cnt = np.zeros(nr)
    for q in range(0, nr, 500):
        s = slice(q, q + 500)
        cnt[s] = np.sum(r[s, None] + (k[s, None] - 1) * t[None, :] > (k[s, None] - 1) * B[i + t][None, :], axis=1)
    tot += float(np.mean(cnt * K * L * y))          # dr = K L y d(log y)
loss = K * (M - 1) / (2 * L * math.log(M))      # mean rounding loss of 1/2 in the number of t
print("L=%d K=%d M=%g %s %g  count/(L^3 log M) = %.4f, plus rounding loss %.4f: %.4f" % (L, K, M, curve, par, tot / nc / L**2, loss, tot / nc / L**2 + loss))
