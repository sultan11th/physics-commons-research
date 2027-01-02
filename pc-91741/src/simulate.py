"""Direct simulation of the rule on the sphere (numpy). Shares no code with verify.py. It is an illustration, not part of the proof.
usage: python3 -I simulate.py n p steps seed.  Noise writes 1 at random pairs."""
import sys
import numpy as np
n, p, steps, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
g = np.arange(-n, n + 1)
P = np.array([(x, y, z) for x in g for y in g for z in {n - abs(x) - abs(y), abs(x) + abs(y) - n} if abs(x) + abs(y) <= n])
idx = {tuple(q): i for i, q in enumerate(P)}
# two vertices are neighbours if they differ by 1 in two coordinates, or around an edge of the octahedron, in the sense |d|_1 = 2, |d|_inf = 1
mv = [d for d in np.ndindex(3, 3, 3) if sorted(abs(np.array(d) - 1)) == [0, 1, 1]]
nb = [[idx[tuple(q + np.array(d) - 1)] for d in mv if tuple(q + np.array(d) - 1) in idx] for q in P]
col = (abs(P[:, 0]) - abs(P[:, 1])) % 3
deg = np.array([len(a) for a in nb])
assert len(P) == 4 * n * n + 2 and sorted(set(deg)) == ([4, 6] if n > 1 else [4]) and (deg == 4).sum() == 6
V = np.array([([w for w in nb[i] if col[w] == (col[i] - 1) % 3] + [i])[:3] for i in range(len(P))])
rng = np.random.default_rng(seed)
v = np.zeros(len(P), int)
tot = np.zeros(len(P))
for s in range(steps):
    c = col == s % 3
    new = np.where(c, v[V].sum(1) >= 2, v)
    v = np.where(rng.random(len(P)) < p, 1, new).astype(int)
    tot += v
print("n=%d p=%g steps=%d seed=%d mean=%.4f worst vertex=%.4f degree-4 vertices=%.4f" % (n, p, steps, seed, tot.mean() / steps, tot.max() / steps, tot[deg == 4].mean() / steps))
