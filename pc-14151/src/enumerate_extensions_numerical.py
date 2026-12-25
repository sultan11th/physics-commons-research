"""Numerical evidence (not part of the proof) that the lists of 129 and 65 extensions are complete.
For each stored parent matrix A, random starts for the two new rows x, y and Levenberg-Marquardt steps solve all conditions
Pf(B[S+v]) = (-1)^e(S+v). Converged runs are sorted by the gauge-invariant matrix W = x^T y - y^T x and compared with the stored list.
Usage: python3 -I enumerate_extensions_numerical.py ../runs/certificates.json STARTS PROCESSES"""
import sys, json, itertools
import numpy as np
from multiprocessing import Pool
C5 = {(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)}
def val(s):
    r, i = s.split(','); f = lambda t: float(t.split('/')[0])/float((t + '/1').split('/')[1]); return complex(f(r), f(i))
def pf(M):
    n = len(M)
    if n == 0: return 1
    M = M.copy(); r = 1
    for k in range(0, n, 2):
        j = k + 1 + int(np.argmax(abs(M[k, k + 1:])))
        if abs(M[k, j]) < 1e-12: return 0
        if j != k + 1: M[[j, k + 1]] = M[[k + 1, j]]; M[:, [j, k + 1]] = M[:, [k + 1, j]]; r = -r
        r *= M[k, k + 1]; u, v = M[k, k + 2:]/M[k, k + 1], M[k + 1, k + 2:]
        M[k + 2:, k + 2:] -= np.outer(u, v) - np.outer(v, u)
    return r
def task(a):
    A, E, nb, starts, seed = a; N = len(A); n = N//2; pr = list(itertools.combinations(range(N), 2)); ix = {p: i for i, p in enumerate(pr)}
    I, J = np.array(pr).T; R, c = [], []
    for k in range(1, n + 1):
        for S in itertools.combinations(range(n), k):
            ms = [m for s in S for m in (2*s, 2*s + 1)]; row = np.zeros(len(pr), complex)
            for p, q in itertools.combinations(range(len(ms)), 2):
                rest = [m for t, m in enumerate(ms) if t not in (p, q)]; row[ix[ms[p], ms[q]]] = (-1)**(q - p + 1)*pf(A[np.ix_(rest, rest)])
            e = (-1)**sum(t in E for t in itertools.combinations(S, 2)); R.append(row); c.append(e*(-1)**len(set(S) & set(nb)) - e)
    R, c = np.array(R), np.array(c, complex); rng = np.random.default_rng(seed); found = []; conv = 0
    def res(x, y): return R@(x[I]*y[J] - y[I]*x[J]) + c
    for _ in range(starts):
        x, y = (rng.normal(size=(2, N)) + 1j*rng.normal(size=(2, N)))*rng.choice([.4, .7, 1.2]); mu = 1.; f = res(x, y); cost = np.vdot(f, f).real
        for _ in range(400):
            D = np.zeros((len(pr), 2*N), complex); t = np.arange(len(pr))
            D[t, I] += y[J]; D[t, N + J] += x[I]; D[t, N + I] -= x[J]; D[t, J] -= y[I]
            K = R@D; d = np.linalg.solve(K.conj().T@K + mu*np.eye(2*N), K.conj().T@f); x2, y2 = x - d[:N], y - d[N:]; f2 = res(x2, y2); c2 = np.vdot(f2, f2).real
            if c2 < cost: x, y, f, cost = x2, y2, f2, c2; mu = max(mu/3, 1e-13)
            else: mu *= 4
            if cost < 1e-24 or mu > 1e10: break
        if cost < 1e-20:
            conv += 1; W = x[I]*y[J] - y[I]*x[J]
            if not any(abs(W - V).max() < 1e-5 for V in found): found.append(W)
    return conv, found
if __name__ == '__main__':
    data = json.load(open(sys.argv[1])); starts, procs = int(sys.argv[2]), int(sys.argv[3]); ok = True
    M = lambda k: [np.array([[val(x) for x in r] for r in A]) for A in data[k]]
    P5, P6, P7 = M('C5'), M('C5+(0, 1)'), M('C5+(0, 1)+(0, 1, 2)'); E6 = C5 | {(0, 5), (1, 5)}
    with Pool(procs) as pool:
        for name, par, ch, E, nb in (('six sites', P5, P6, C5, (0, 1)), ('seven sites', P6, P7, E6, (0, 1, 2))):
            out = pool.map(task, [(A, E, nb, starts, 1000 + i) for i, A in enumerate(par)], chunksize=1)
            N = len(par[0]); I, J = np.array(list(itertools.combinations(range(N), 2))).T; same = True; tot = 0
            for A, (cv, found) in zip(par, out):
                ref = [B[N][I]*B[N + 1][J] - B[N + 1][I]*B[N][J] for B in ch if abs(B[:N, :N] - A).max() < 1e-12]; tot += len(ref)
                near = lambda V, L: any(abs(V - W).max() < 1e-5 for W in L)
                same &= len(ref) == len(found) and all(near(V, ref) for V in found) and all(near(V, found) for V in ref)
            ok &= same and tot == len(ch)
            print(name, ':', len(par), 'parents,', starts*len(par), 'runs,', sum(o[0] for o in out), 'converged,', sum(len(o[1]) for o in out),
                  'different W found, stored list has', len(ch), ', equal sets for every parent:', same, flush=True)
    sys.exit(0 if ok else 1)
