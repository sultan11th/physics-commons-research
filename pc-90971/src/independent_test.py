"""Floating point tests of the theorem and of each lemma. Shares no code with verify.py except in part D, which
compares the certified enclosures of verify.py with dense eigenvalue computations.
usage: python3 -I independent_test.py A|B|C|D [path to verify.py]"""
import sys, numpy as np, scipy.linalg as sl
part = sys.argv[1]; rng = np.random.default_rng(7)

def ops(x, N, form='X'):
    n = np.arange(N); w = 2 * n + 1.0; j = np.arange(2 * N + 1.0); t = x * x
    if form == 'X':
        a = t / (t + j * j); fam = [a, 2*a*(1-a), 4*a*(1-a)*(1-2*a)]
    else:
        b = 1 / (t + np.maximum(j, 1) ** 2); fam = [b, -b**2, 2*b**3]
    out = []
    for c in fam:
        c = c.copy(); c[0] = 0
        M = c[abs(n[:, None] - n)] + c[n[:, None] + n + 1]
        M[n, n] -= 2 * np.cumsum(c[:N])
        out.append(M / np.sqrt(np.outer(w, w)))
    return out

def top(K):
    v = np.ones(len(K)) / np.sqrt(np.arange(len(K)) + 1.0)
    if len(K) <= 300: return sl.eigh(K)[1][:, -1]
    for _ in range(40):
        v = K @ v + v; v /= np.linalg.norm(v)
    return v

def curv(x, N, form='X'):
    K, D, E = ops(x, N, form); v = top(K); h = v @ K @ v; m = v @ D @ v; g = D @ v - m * v
    y = np.linalg.solve(h * np.eye(N) - K + np.outer(v, v), g)
    return h, m, v @ E @ v + 2 * g @ y

if part == 'A':      # midpoint criterion h(x)^2 > h(x/r) h(x r) at random points
    h = lambda x: (lambda K: (lambda v: v @ K @ v)(top(K)))(ops(x, int(max(150, 8 * x)))[0])
    worst = 9
    for i in range(60):
        x = np.exp(rng.uniform(np.log(.02), np.log(120))); r = np.exp(rng.uniform(.2, .8))
        val = (2 * np.log(h(x)) - np.log(h(x / r)) - np.log(h(x * r))) / np.log(r) ** 2
        worst = min(worst, val)
    print('A: smallest of (2F(X)-F(X-d)-F(X+d))/d^2 over 60 random triples: %.5f' % worst)
if part == 'B':      # strip quantities
    c = np.pi / 6; res = []
    def strip(b, th, L=16):
        x = b * np.exp(1j * th); N = int(L * b); n = np.arange(N); r = n + .5; f = lambda z: 1 / (1 + z * z)
        s = r / x; a = f(np.arange(2 * N + 1.0) / x)
        R = (a[abs(n[:, None] - n)] + a[n[:, None] + n + 1]) / 2 - np.outer(f(s), f(s))
        R /= np.sqrt(np.outer(r, r)); q = 1 - a[:N]; R[n, n] += np.cumsum(q) / r
        u = f(s) / np.sqrt(r); return u, R
    for b in (30, 60, 120):
        for th in (0, .3, c):
            u, R = strip(b, th); w = R @ u; B1 = u @ w
            z = np.linalg.solve(8 * np.eye(len(u)) - R, w)
            row = (abs(R) @ (1 / np.sqrt(np.arange(len(u)) + .5)) * np.sqrt(np.arange(len(u)) + .5)).max()
            print('B: b=%d th=%.3f |w|^2=%.4f row=%.4f B1=%.6f%+.6fi V(8)=%.6f%+.6fi bound e_B=%.4f' % (b, th, np.linalg.norm(w)**2, row, B1.real, B1.imag, (w@z).real, (w@z).imag, (41+.75*(2.1+np.log(2*b)))/b**2))
if part == 'C':      # N', N'' and the scalar equation
    for x in (5., 20., 100., 400.):
        r = np.arange(int(3000 * x)) + .5; S = r / x; p = 1 / (1 + S * S)
        N1 = (4 * S * p**3).sum() / x; g2 = -(8 * S * p**3 - 24 * S**3 * p**4); N2 = g2.sum() / x
        print("C: x=%g |N'-1|=%.2e bound %.2e, |N''|=%.2e bound %.2e, N=%.4f upper %.4f" % (x, abs(N1-1), 2.5/x**2, abs(N2), 25/x**2, (p*p/r).sum(), 2+np.log(2*x)))
    for x in (40., 90., 200.):
        h, m, e = curv(x, int(12 * x)); print("C: x=%g h=%.5f h'=%.5f h''=%.5f h h''-h'^2=%.5f" % (x, h, m, e, h*e-m*m))
if part == 'D':      # certified enclosures against dense computations at random points of random cells
    import importlib.util
    from fractions import Fraction as Fr
    sp = importlib.util.spec_from_file_location('v', sys.argv[2]); v = importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
    B3 = Fr(v.boxes(2, 3.0, 7)[1]) - 1; bad = 0; n = 0; lam2 = -9
    for i in range(60):
        x = float(np.exp(rng.uniform(np.log(1.01), np.log(40)))); lo = Fr(round(x * 4096), 4096); hi = lo * Fr(102, 100)
        B = B3 if lo >= 3 else v.second_small(lo*lo, hi*hi, 'X')
        for full in (True, False):
            r = v.cell('X', lo, hi, B, full=full); y = float(lo) * (1 + .02 * rng.random())
            h, m, e = curv(y, int(max(400, 14 * y))); n += 1
            if full: bad += not (float(r[0]) - 1e-9 <= m / h <= float(r[1]) + 1e-9)
            else: bad += not ((h * e - m * m) / h**2 <= float(r[0]))
        K = ops(float(lo), 400)[0]; l2 = sl.eigvalsh(K)[-2]; lam2 = max(lam2, l2 - float(B)); bad += l2 > float(B)
        t = Fr(int(rng.integers(0, 100)), 100); r = v.cell('L', t, t + Fr(1, 50), v.second_small(t, t + Fr(1, 50), 'L'))
        y = float(t) + .02 * rng.random(); l, l1, l2 = curv(np.sqrt(y), 400, 'L'); bad += not (l * l1 + y * (l * l2 - l1**2) <= float(r[0]))
        D, E = ops(float(lo), 400)[1:]; M = float(v.norm_X(lo)); bad += sl.norm(D, 2) > M or sl.norm(E, 2) > 2 * M
    print('D: %d violations in %d enclosures, largest (second eigenvalue - bound) %.4f' % (bad, n, lam2))
