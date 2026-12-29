"""Independent illustration: Metropolis on link angles of a free box with 2x2x2 cubes (3x3x3 sites).
No duality, no heights. Compares measured loops with the bounds of proof.md. Usage: python3 -I link_mc.py b seed"""
import sys, math, itertools, numpy as np
from scipy.special import iv
b = float(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2]))
sites = list(itertools.product(range(3), repeat=3)); link = {}
step = lambda x, m: tuple(x[i] + (i == m) for i in range(3))
for x in sites:
    for m in range(3):
        if x[m] < 2: link[x, m] = len(link)
plaq = []
for x in sites:
    for m in range(3):
        for n in range(m + 1, 3):
            if x[m] < 2 and x[n] < 2:
                plaq.append(((link[x, m], 1), (link[step(x, m), n], 1), (link[step(x, n), m], -1), (link[x, n], -1)))
M = np.zeros((len(plaq), len(link)))
for i, p in enumerate(plaq):
    for l, s in p: M[i, l] = s
R = 4000; A = np.zeros((R, len(link))); touch = [np.nonzero(M[:, l])[0] for l in range(len(link))]
def loop(z, r, t):
    v = np.zeros(len(link))
    for i in range(r): v[link[(i, 0, z), 0]] += 1; v[link[(i, t, z), 0]] -= 1
    for k in range(t): v[link[(r, k, z), 1]] += 1; v[link[(0, k, z), 1]] -= 1
    return v
loops = {(z, r, t): loop(z, r, t) for z in (0, 1) for r, t in ((1, 1), (2, 1), (2, 2))}
acc = {k: [] for k in loops}; P = A @ M.T
for sweep in range(1300):
    for l in range(len(link)):
        d = rng.uniform(-2.2, 2.2, R) / max(1, b ** .5); T = touch[l]; new = P[:, T] + d[:, None] * M[T, l]
        ok = np.log(rng.random(R)) < b * (np.cos(new) - np.cos(P[:, T])).sum(1)
        A[:, l] += ok * d; P[:, T] = np.where(ok[:, None], new, P[:, T])
    if sweep >= 300 and sweep % 5 == 0:
        for k, v in loops.items(): acc[k].append(np.cos(A @ v))
kap = .5 * math.log(iv(0, b) / iv(1, b)); K1 = .25273101; s = 2 * (kap - K1) ** 2 / kap if kap > K1 else 0
for k, v in acc.items():
    c = np.array(v).mean(0); m, e = c.mean(), c.std() / R ** .5; a = k[1] * k[2]
    print("b=%.1f level %d %dx%d  W=%.5f +- %.5f   lower %.5f  upper %.5f  %s" % (b, *k, m, e, math.exp(-2 * kap * a), math.exp(-s * a), "ok" if math.exp(-2 * kap * a) - 4 * e <= m <= math.exp(-s * a) + 4 * e else "VIOLATION"))
