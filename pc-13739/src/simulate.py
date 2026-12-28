"""Independent simulation of the one-sided ribbon noise. No step of the proof is used.
A state vector on G^n (coordinates y_1..y_n) starts at y=(1,..,1) and is hit by random unitaries exp(i a K)
with K = (w K_I + conj(w) K_I^*)/2, w a random phase, I a random interval. The long-time average gives the fixed point.
Usage: python3 -I simulate.py GROUP CLASSES N SAMPLES SEED [RANGE]"""
import sys, itertools
import numpy as np
GEN = {'S3': [(1,0,2),(1,2,0)], 'D4': [(1,2,3,0),(0,3,2,1)], 'D5': [(1,2,3,4,0),(0,4,3,2,1)], 'A4': [(1,2,0,3),(1,0,3,2)], 'S4': [(1,0,2,3),(1,2,3,0)]}
name, cls, n, samples, seed = sys.argv[1], [int(c) for c in sys.argv[2].split(',')], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
rmax = int(sys.argv[6]) if len(sys.argv) > 6 else n
g0 = GEN[name]; els = [tuple(range(len(g0[0])))]
for e in els:
    for g in g0:
        h = tuple(e[k] for k in g)
        if h not in els: els.append(h)
q = len(els); pos = {e: i for i, e in enumerate(els)}
mul = np.array([[pos[tuple(a[k] for k in b)] for b in els] for a in els])
inv = np.argmin(mul, axis=1)
classes = []
for a in range(q):
    c = sorted({int(mul[mul[g, a], inv[g]]) for g in range(q)})
    if c not in classes: classes.append(c)
rng = np.random.default_rng(seed)
shape = (q,) * n
def shift(f, c, i, j):            # (L_I(c) f)(y) = f(c^-1 y_l on I)
    for l in range(i, j): f = np.take(f, mul[inv[c]], axis=l)
    return f
def K(f, C, i, j, w): return sum(w * shift(f, c, i, j) + np.conj(w) * shift(f, inv[c], i, j) for c in C) / (2 * len(C))
def evolve(f, C, i, j, a, w):     # exp(i a K) with K = (w K_I + conj(w) K_I^*)/2, |w| = 1, so |K| <= 1
    out = f.copy(); t = f
    for k in range(1, 26): t = K(t, C, i, j, w) * (1j * a / k); out = out + t
    return out
f = np.zeros(shape, complex); f[(0,) * n] = 1
acc = []; burn = 40 * n
mid = n // 2
for step in range(burn + samples):
    C = classes[cls[rng.integers(len(cls))]]
    i = int(rng.integers(n)); j = int(rng.integers(i + 1, min(n, i + rmax) + 1))
    f = evolve(f, C, i, j, rng.uniform(0, 3), np.exp(2j * np.pi * rng.random()))
    norm = np.linalg.norm(f)
    if abs(norm - 1) > 1e-8: sys.exit('norm lost: %r' % norm)   # the step must be unitary
    if step >= burn:
        p = np.abs(f) ** 2
        m = p.sum(axis=tuple(k for k in range(n) if k != mid))
        two = p.sum(axis=tuple(k for k in range(n) if k not in (mid - 1, mid)))
        x = np.zeros(q)
        for a in range(q):
            for b in range(q): x[mul[inv[a], b]] += two[a, b]      # flux of plaquette mid+1
        acc.append([m[0] * q, x[0] * q] + [x[c].sum() * q / len(c) for c in classes[1:]])
acc = np.array(acc); b = acc[: len(acc) // 20 * 20].reshape(20, -1, acc.shape[1]).mean(1)
print(name, 'classes', cls, 'sizes', [len(classes[c]) for c in cls], 'n', n, 'range', rmax, '| |G|P(y=1) %.3f(%.0e)' % (b[:, 0].mean(), b[:, 0].std() / 4.4),
      '| flux weights/uniform', ' '.join('%.3f(%.0e)' % (b[:, k].mean(), b[:, k].std() / 4.4) for k in range(1, b.shape[1])))
