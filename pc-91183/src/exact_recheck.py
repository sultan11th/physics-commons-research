# Second checker for Claims 3 and 4 in exact integer arithmetic, all leaves.  usage: python3 -I exact_recheck.py FOLDER [processes]
# It walks tree.txt.xz on its own with vertices kept to 240 bits.  Only the multipliers come from the float solver of verify.py. They are cut to
# 100 bits after the point and then used as exact numbers, which is allowed because the bound of Proposition 4 holds for arbitrary multipliers.
# Vertex error: e_new <= (e_A+e_B)/1.4 + 3 units of 2^-240, so below 2^94 units at depth 92.  The test allows 2^-140 instead of 2^-146.
import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[k] = "1"
import sys, json, lzma, time; from math import isqrt; from fractions import Fraction as Fr; from multiprocessing import Pool
import numpy as np
sys.path.insert(0, sys.argv[1]); import verify as V
S, Y, ONE = 240, 100, 1 << 240; NUM, DEN = 37289322, 10**7
up = lambda v: isqrt(v[0] * v[0] + v[1] * v[1] + v[2] * v[2]) + 1
dot = lambda a, b: a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
SG = [[1] + [1 if c >> k & 1 else -1 for k in range(5)] for c in range(31)]
def root(r):
    ax = lambda k, s: tuple(s * ONE if j == k else 0 for j in range(3)); octant = lambda m: [ax(k, -1 if m >> k & 1 else 1) for k in range(3)]
    b = r >> 1 & 3; return (([ax(2, 1)]), [ax(0, 1), ax(2, -1 if r & 1 else 1)], octant((b & 1) + 4 * (b >> 1)), octant(r >> 3 & 7), octant(r >> 6 & 7), octant(r >> 9 & 7))
def walk(r, s):
    st = [(root(r), 0)]; deep = 0
    for ch in s:
        g, dp = st.pop(); deep = max(deep, dp)
        if ch in ".+": yield ch, g, dp; continue
        c = ord(ch) - ord("J"); assert 0 <= c < 13 and dp < 92
        i, A, B = (1, 0, 1) if c == 0 else (2 + (c - 1) // 3, (c - 1) % 3, c % 3)
        x = tuple(p + q for p, q in zip(g[i][A], g[i][B])); n2 = dot(x, x); assert 100 * n2 > 196 * ONE * ONE
        n = isqrt(n2); w = tuple((t << S) // n for t in x)
        for drop in (B, A):                                   # the child that replaces A is visited first
            h = list(g); h[i] = [w if k == drop else v for k, v in enumerate(g[i])]; st.append((tuple(h), dp + 1))
    assert not st
def test(g, y, q, w1, w2, o):
    cut = lambda a: [[int(t * 2.0**Y) for t in v] for v in a.tolist()]
    y, w1, w2 = cut(y), cut(w1), cut(w2); q = cut(q[None])[0]; o = [int(t * 2.0**Y) for t in o.tolist()]
    if min(o) < 0: return None
    B = sum(map(up, y)); n1, n2 = sum(map(up, w1)), sum(map(up, w2)); A = B + up(q) + n1 + n2 + 2 * sum(o); K = None
    for i in range(6):
        v = [sum(SG[c][i] * y[c][k] for c in range(31)) + 2 * (q[k] + (w1[i - 1][k] if i else 0) + (w2[i - 2][k] if i > 1 else 0)) for k in range(3)]
        v[2] += 2 * ((o[i - 3] if 3 <= i <= 5 else 0) - (o[i - 2] if 2 <= i <= 4 else 0))
        for t in g[i]:
            m = dot(v, t) - 2 * (n1 if i == 0 else n2 if i == 1 else 0) * ONE; K = m if K is None else min(K, m)
    K -= A << (S - 140 + 1)
    l, r = 2 * B * DEN * ONE, K * NUM
    return float(Fr(r - l, r)) if K > 0 and l < r else None
real = V.certificate; got = {}
def spy(G, err, *a):
    r = real(G, err, *a)
    for k in np.nonzero(r)[0]: got[round(err[k] * 1e16) - 1] = [z[k].copy() for z in a]
    return r
V.certificate = spy
def work(job):
    lines, u, cs = job; n = bad = marked = off = deep = ctl = tried = 0; worst = 1.0; buf = []
    def flush():
        nonlocal n, bad, worst, ctl, tried
        if not buf: return
        G = np.array([[[float(Fr(t, ONE)) for t in v] for v in (g[0] + g[1] + g[2] + g[3] + g[4] + g[5])] for g in buf]); e = 1e-16 * (1 + np.arange(len(buf))); got.clear()
        d, _ = V.solve_batch(G, e)
        if not d.all(): V.solve_batch(G[~d], e[~d], itmax=200, fac=0.6)
        for k, g in enumerate(buf):
            m = test(g, *got[k]) if k in got else None; n += 1; bad += m is None; worst = min(worst, m if m is not None else 1)
        tried += 1
        if 0 in got: ctl += test(((tuple(-t for t in buf[0][0][0]),),) + buf[0][1:], *got[0]) is None     # control: p1 reversed, must fail
        buf.clear()
    for r, s in lines:
        for ch, g, dp in walk(r, s):
            deep = max(deep, dp)
            if ch == "+":
                marked += 1; off += not any(all(dot(v, u[p[i]]) > cs for i in range(6) for v in g[i]) for p in ((0, 1, 2, 3, 4, 5), (0, 1, 2, 4, 3, 5)))
            else:
                buf.append(g)
                if len(buf) == 1000: flush()
    flush(); return n, bad, marked, off, deep, worst, ctl, tried
if __name__ == "__main__":
    t0 = time.time(); P = int(sys.argv[2]) if len(sys.argv) > 2 else 1; L = lzma.open(sys.argv[1] + "/tree.txt.xz", "rt").read().split("\n")[:4096]; assert len(L) == 4096
    d = json.load(open(sys.argv[1] + "/event.json")); p = V.rows([Fr(t) for t in d["x"]], Fr(0)); u = []
    for v in p: z = [int(t * ONE) for t in v]; n = isqrt(dot(z, z)); u.append(tuple((t << S) // n for t in z))
    r = Fr(2, 100); cs = int((1 - r**2 / 2 + r**4 / 24 + Fr(1, 10**12)) * ONE * ONE)      # above cos(0.02), with room for all vertex errors
    J = [[] for _ in range(P * 4)]; size = [0] * len(J)
    for k in sorted(range(4096), key=lambda k: -len(L[k])): j = size.index(min(size)); J[j].append((k, L[k])); size[j] += len(L[k])
    with Pool(P) as pool: R = pool.map(work, [(j, u, cs) for j in J], chunksize=1)
    n, bad, marked, off = (sum(x[k] for x in R) for k in range(4))
    print("exact integer recheck: leaves %d, not proved %d, smallest relative margin %.2e" % (n, bad, min(x[5] for x in R)))
    print("marked leaves %d, not in the ball %d, depth %d, control with p1 reversed refused %d times of %d, processes %d, time %.0f s" % (marked, off, max(x[4] for x in R), sum(x[6] for x in R), sum(x[7] for x in R), P, time.time() - t0)); sys.exit(bad + off > 0)
