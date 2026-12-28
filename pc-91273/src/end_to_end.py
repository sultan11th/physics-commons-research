#!/usr/bin/env python3
"""Exploratory test of the final statement, no code shared with verify.py or the proof.
The field is found from its Laplace transform. With F(s) = sum w/(s + i x), the transform of B is
1 - exp(-F). Put g = -B. Differentiating exp(-F) in s gives t g = -(t phi) - (t phi)*g, which is
solved degree by degree for the Taylor coefficients.
Prints d, L and d L/log L for asymmetric pairs that share many moments, and for random pairs."""
import random, sys
from mpmath import mp, mpf, mpc, factorial, log
mp.dps = 120
rnd = random.Random(7)
def field(at, n):
    # t g = -(t phi) - (t phi)*g . f_j, g_j are derivatives at 0 (g = sum g_j t^j/j!)
    f = [sum(w * mpc(0, -x)**j for x, w in at) for j in range(n + 1)]
    h = [j * f[j - 1] if j else mpc(0) for j in range(n + 2)]       # derivatives of t phi
    g = []
    for m in range(n + 1):        # degree m+1: (t g)^(m+1) = (m+1) g_m, (h*g)^(m+1) = sum h_i g_{m-i}
        g.append(-(h[m + 1] + sum(h[i] * g[m - i] for i in range(1, m + 1))) / (m + 1))
    return [-x for x in g]
def sup_dI(p, q, n=90):
    b, c = field(p, n), field(q, n)
    best = mpf(0)
    for k in range(41):
        t = mpf(k) / 40
        B = sum(x * t**j / factorial(j) for j, x in enumerate(b)); C = sum(x * t**j / factorial(j) for j, x in enumerate(c))
        best = max(best, abs(abs(B)**2 - abs(C)**2))
    return best
def W1(p, q):
    ev = sorted([(x, w) for x, w in p] + [(x, -w) for x, w in q]); F = tot = mpf(0)
    for (a, w), (b, _) in zip(ev, ev[1:]):
        F += w; tot += F.__abs__() * (b - a)
    return tot
def dist(p, q): return min(W1(p, q), W1(p, [(-x, w) for x, w in q]))
def shared(n):      # weights of the divided difference on n+1 random nodes, split by sign, recentred
    xs = sorted(mpf(rnd.uniform(-1, 1)) for _ in range(n + 1))
    c = []
    for i, x in enumerate(xs):
        z = mpf(1)
        for j, y in enumerate(xs):
            if j != i: z *= (x - y)
        c.append(1 / z)
    P = [(x, a) for x, a in zip(xs, c) if a > 0]; Q = [(x, -a) for x, a in zip(xs, c) if a < 0]
    s = sum(a for _, a in P); m = sum(x * a for x, a in P) / s
    return [((x - m) / 2, a / s) for x, a in P], [((x - m) / 2, a / s) for x, a in Q]
def rand(k):
    xs = [mpf(rnd.uniform(-1, 1)) for _ in range(k)]; w = [mpf(rnd.random()) for _ in range(k)]; s = sum(w)
    m = sum(a * b for a, b in zip(xs, w)) / s
    return [((x - m) / 2, a / s) for x, a in zip(xs, w)]
worst = 0
for n in [int(a) for a in sys.argv[1:]]:
    top = (0, 0, 0)
    for _ in range(12):
        p, q = shared(n) if n else (rand(4), rand(5))
        L = -log(sup_dI(p, q)); d = dist(p, q)
        if L > 3: top = max(top, (float(d * L / log(L)), float(d), float(L)))
    print("shared moments below %2d: largest d L/log L = %.3f (d = %.4f, L = %.1f)" % ((n,) + top))
