# 1) recompute the certificate inequality of random leaves with 60 digits and exact cells (vertices rebuilt from the splits)
import sys, numpy as np
sys.path.insert(0, sys.argv[1]); import verify as V
from mpmath import mp, mpf
mp.dps = 60; rng = np.random.default_rng(int(sys.argv[2])); NL = int(sys.argv[3])
lines = V.read_tree(sys.argv[1] + "/tree.txt.xz"); got = []
real = V.certificate
def spy(G, err, *a):
    r = real(G, err, *a)
    for k in np.nonzero(r)[0]: got.append((G[k], [q[k] for q in a]))
    return r
V.certificate = spy
def unit(v): n = mp.sqrt(sum(c * c for c in v)); return [c / n for c in v]
def cells(r, s):                       # leaves of one root in 60 digits, by recursion on an explicit stack
    G0 = [[mpf(float(c)) for c in v] for v in V.root_cells()[r]]; st = [G0]; out = []
    ia = [1] + [V.OFF[i] + e for i in range(2, 6) for e in range(3)]; ib = [2] + [V.OFF[i] + (e + 1) % 3 for i in range(2, 6) for e in range(3)]
    for ch in s:
        g = st.pop()
        if ch in ".+": out.append((ch, g)); continue
        c = ord(ch) - 74; w = unit([p + q for p, q in zip(g[ia[c]], g[ib[c]])])
        x = list(g); y = list(g); x[ia[c]] = w; y[ib[c]] = w; st += [y, x]
    return out
roots = [r for r in range(4096) if 30 < len(lines[r]) < 6000]; n = 0; worst = mpf(1); dv = 0
while n < NL:
    r = int(rng.choice(roots)); lv = cells(r, lines[r]); pick = [q for q in lv if q[0] == "."]
    for j in rng.choice(len(pick), min(12, len(pick)), replace=False):
        g = pick[j][1]; got.clear(); gf = np.array([[float(c) for c in v] for v in g])[None]
        f, _ = V.solve_batch(gf, np.array([1e-13])); assert f.all() and len(got) == 1
        y, c, w1, w2, o = [np.vectorize(lambda t: mpf(float(t)), otypes=[object])(q) for q in got[0][1]]
        nr = lambda v: mp.sqrt(sum(t * t for t in v)); B = sum(nr(v) for v in y)
        Y = [[sum(V.SIGNS[k][i] * y[k][d] for k in range(31)) / 2 + c[d] for d in range(3)] for i in range(6)]
        for i in range(5): Y[i + 1] = [a + b for a, b in zip(Y[i + 1], w1[i])]
        for i in range(4): Y[i + 2] = [a + b for a, b in zip(Y[i + 2], w2[i])]
        for i in range(3): Y[i + 2][2] -= o[i]; Y[i + 3][2] += o[i]
        n1, n2 = sum(nr(v) for v in w1), sum(nr(v) for v in w2)
        kap = min(sum(a * b for a, b in zip(Y[V.OWN[k]], g[k])) - (n1 if k == 0 else n2 if k < 3 else 0) for k in range(15))
        assert kap > 0 and B < kap * mpf("3.7289322"); worst = min(worst, 1 - B / (kap * mpf("3.7289322"))); n += 1
print("certificates rechecked with 60 digits: %d, smallest relative margin %s" % (n, mp.nstr(worst, 3)))
