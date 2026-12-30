# Test of core.stage2: value against an independent lambda_max(G), true shapes never excluded, gradients against differences.
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv = [sys.argv[0], "1"]
import chk1
from chk1 import shape, tr_G
from core import J, model, finish, stage2, fexp, flog
import mpmath as mp

np.seterr(all="ignore")
rng = np.random.default_rng(11)
rows = []
while len(rows) < 1500:
    e, x, z = rng.random(3)
    s = rng.uniform(2, 20.7)
    h = shape(e, x, z, s)
    if h and e > 0.03 and z > 0.01 and x > 0.01 and h[0] > 0.01:
        ev, _ = tr_G(e, s, *h[1:])
        rows.append((e, x, h[0], z, s, (1 - ev[0]) * (1 - ev[1]), ev[1]))
R = np.array(rows).T
v = [J(R[i], R[i]) for i in range(5)]
ok, F, parts, zc = model(v)
D, Tr = finish(parts, zc)
Pxx, Pyy, Pxy, *_ = parts
detM = np.sqrt((Pxx * Pyy - Pxy.sq()).l)
print("valid", ok.mean(), "max |F|", np.abs(F.l).max(), "det(I-G) error", np.abs(D.l / detM**2 - R[5]).max(), "thin width", (D.h - D.l).max())
# gradient test
N = R.shape[1]
I = np.zeros((5, 5, N))
for i in range(5):
    I[i, i] = 1
ok, F, parts, _ = model([J(R[i], R[i], I[i], I[i]) for i in range(5)])
D, Tr = finish(parts, zc)
h = 1e-6
for i in range(5):
    val = []
    for sg in (1, -1):
        Q = R[:5].copy()
        Q[i] += sg * h
        _, f, p, _ = model([J(Q[k], Q[k]) for k in range(5)])
        d, t = finish(p, zc)
        val.append((f.l, d.l, t.l))
    print("grad", i, [float(np.abs(((val[0][k] - val[1][k]) / (2 * h) - g.a[i]) / (1 + np.abs(g.a[i])))[ok].max()) for k, g in enumerate((F, D, Tr))])
for w in (1e-5, 1e-3, 1e-2):
    b = []
    for k in (0, 1, 3, 2, 4):
        lo = np.maximum(1e-3, R[k] - w * rng.random(N))
        b += [lo, lo + w]
    b = np.array(b)
    dead, pr, y1, y2, pen, ok, val = stage2(b)
    lost = ((y1 > R[2]) | (y2 < R[2])) & ok
    print("w", w, "ok", ok.mean(), "dead", int(dead.sum()), "lost", int(lost.sum()), "proved", pr.mean(), "wrongly proved", int((pr & (R[6] >= 1)).sum()))
xs = np.concatenate([rng.uniform(-690, 690, 3000), rng.uniform(-1, 1, 3000)])
mp.mp.dps = 40
fx = fexp(xs)
print("exp rel err", max(abs(float(mp.mpf(float(a)) / mp.exp(mp.mpf(float(q))) - 1)) for a, q in zip(fx, xs)))
ys = np.concatenate([np.exp(rng.uniform(-600, 600, 3000)), rng.uniform(0.5, 2, 3000)])
l, er = flog(ys)
print("log err/bound", max(float(abs(mp.mpf(float(a)) - mp.log(mp.mpf(float(q))))) / float(t) for a, q, t in zip(l, ys, er)))
