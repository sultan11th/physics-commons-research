"""Sanity check of the three obstruction graphs, independent of the proof (numpy).
All labelled graphs on 7 vertices: mark the circle graphs (from all chord diagrams), then check that a graph is not a circle
graph exactly when some vertex-minor on 6 or 7 vertices is W5 or BW3. For W7 only minimality is checked here: every one-vertex
deletion of every local equivalent of W7 is a circle graph."""
import itertools, sys
import numpy as np
def pairs(n): return list(itertools.combinations(range(n), 2))
def circle_table(n):
    """boolean table over edge bitmasks of labelled circle graphs"""
    P = pairs(n); ix = {p: i for i, p in enumerate(P)}; T = np.zeros(1 << len(P), bool); seeds = set()
    def rec(free, ch):
        if not free:
            m = 0
            for (i, (a, b)), (j, (c, d)) in itertools.combinations(enumerate(ch), 2):
                if a < c < b < d or c < a < d < b: m |= 1 << ix[i, j]
            seeds.add(m); return
        a = free[0]
        for k in range(1, len(free)): rec(free[1:k] + free[k+1:], ch + [(a, free[k])])
    rec(list(range(2*n)), [])
    T[list(seeds)] = True
    front = np.array(sorted(seeds), dtype=np.int64)
    perms = []
    for t in range(n - 1):
        s = list(range(n)); s[t], s[t+1] = s[t+1], s[t]
        perms.append([ix[tuple(sorted((s[a], s[b])))] for a, b in P])
    while len(front):
        new = []
        for pm in perms:
            y = np.zeros_like(front)
            for i, j in enumerate(pm): y |= ((front >> i) & 1) << j
            y = np.unique(y); y = y[~T[y]]; T[y] = True; new.append(y)
        front = np.concatenate(new)
    return T, P, ix
def lc_all(n, P, ix, m):
    """yield local complements (vectorised) of edge masks m at each vertex"""
    for v in range(n):
        y = m.copy()
        for a, b in P:
            if v in (a, b): continue
            y ^= (((m >> ix[tuple(sorted((v, a)))]) & (m >> ix[tuple(sorted((v, b)))])) & 1) << ix[a, b]
        yield y
def closure(n, P, ix, T):
    """close a table under local complementation"""
    front = np.nonzero(T)[0].astype(np.int64)
    while len(front):
        new = []
        for y in lc_all(n, P, ix, front):
            y = np.unique(y); y = y[~T[y]]; T[y] = True; new.append(y)
        front = np.concatenate(new)
    return T
def orbit_table(n, P, ix, edges):
    T = np.zeros(1 << len(P), bool)
    for p in itertools.permutations(range(n)):
        T[sum(1 << ix[tuple(sorted((p[a], p[b])))] for a, b in edges)] = True
    return closure(n, P, ix, T)
def delete(n, P, ix, small_ix, m, v):
    y = np.zeros_like(m)
    r = [i - (i > v) for i in range(n)]
    for a, b in P:
        if v not in (a, b): y |= ((m >> ix[a, b]) & 1) << small_ix[r[a], r[b]]
    return y
W = lambda k: [(i, (i+1) % k) for i in range(k)] + [(i, k) for i in range(k)]
BW3 = [(i, (i+1) % 6) for i in range(6)] + [(0, 6), (2, 6), (4, 6)]
C6, P6, i6 = circle_table(6); C7, P7, i7 = circle_table(7)
C5t, _, _ = circle_table(5); print('n=5 all circle:', bool(C5t.all()))
print('circle graphs closed under local complementation:', all(bool(C7[y].all()) for y in lc_all(7, P7, i7, np.nonzero(C7)[0].astype(np.int64))))
w5 = orbit_table(6, P6, i6, W(5)); print('n=6: non-circle graphs are the class of W5:', bool((~C6 == w5).all()), int(w5.sum()))
allm = np.arange(1 << 21, dtype=np.int64)
has = np.zeros(1 << 21, bool)
for v in range(7): has |= w5[delete(7, P7, i7, i6, allm, v)]
has = closure(7, P7, i7, has)          # some local equivalent has a deletion in the class of W5
b = orbit_table(7, P7, i7, BW3)
print('n=7: BW3 class minimal (no W5 minor):', not bool((b & has).any()), ' non-circle = W5-minor or BW3:', bool((~C7 == (b | has)).all()), int(b.sum()), int((~C7).sum()))
P8 = pairs(8); i8 = {q: i for i, q in enumerate(P8)}
seen = {sum(1 << i8[tuple(sorted(e))] for e in W(7))}; front = np.array(sorted(seen), dtype=np.int64)
while len(front):
    new = {int(x) for y in lc_all(8, P8, i8, front) for x in y} - seen
    seen |= new; front = np.array(sorted(new), dtype=np.int64)
m = np.array(sorted(seen), dtype=np.int64)
print('n=8: labelled local class of W7 has', len(seen), 'graphs, all one-vertex deletions are circle graphs:',
      all(bool(C7[delete(8, P8, i8, i7, m, v)].all()) for v in range(8)))
