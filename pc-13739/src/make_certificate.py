"""Find the S3 certificate: a rational subspace Good of Fun(G^3) with Good x Fun(G) inside A_4 iota(Good).
Usage: python3 -I make_certificate.py OUTPUT.json   (search only, the check is in verify.py)"""
import sys, json, itertools
import numpy as np
P = 32749
els = list(itertools.permutations(range(3)))
pos = {e: i for i, e in enumerate(els)}
mul = np.array([[pos[tuple(a[b[k]] for k in range(3))] for b in els] for a in els])
inv = np.array([int(np.where(mul[a] == 0)[0][0]) for a in range(6)])
TR = [i for i, e in enumerate(els) if sum(e[k] == k for k in range(3)) == 1]

def rref(M):
    M = np.array(M, dtype=np.int64) % P
    r, piv = 0, []
    for c in range(M.shape[1]):
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0: continue
        k = r + nz[0]; M[[r, k]] = M[[k, r]]
        M[r] = M[r] * pow(int(M[r, c]), -1, P) % P
        o = np.nonzero(M[:, c])[0]; o = o[o != r]
        M[o] = (M[o] - np.outer(M[o, c], M[r])) % P
        piv.append(c); r += 1
        if r == len(M): break
    return M[:r], piv
def null(M, n):
    R, p = rref(M) if len(M) else (np.zeros((0, n), dtype=np.int64), [])
    s = set(p); free = [c for c in range(n) if c not in s]
    Z = np.zeros((len(free), n), dtype=np.int64)
    for k, f in enumerate(free): Z[k, f] = 1; Z[k, p] = (-R[:, f]) % P
    return Z
def ix(X):
    r = 0
    for x in X: r = r * 6 + x
    return r
X3 = [np.arange(216) // 36, np.arange(216) // 6 % 6, np.arange(216) % 6]
prod3 = mul[mul[X3[0], X3[1]], X3[2]]
def arcs(t):
    X = X3 + [mul[inv[prod3], t]]
    sig = {}
    for j in (1, 2):
        Y = list(X); a, b = X[j], X[j + 1]; Y[j] = mul[mul[a, b], inv[a]]; Y[j + 1] = a
        s = ix(Y[:3]); q = np.empty_like(s); q[s] = np.arange(216); sig[j] = s; sig[-j] = q
    fam = {}; todo = []
    for i in (0, 1):
        ps = []
        for c in TR:
            Y = list(X); Y[i] = mul[X[i], c]; Y[i + 1] = mul[inv[c], X[i + 1]]; ps.append(ix(Y[:3]))
        fam[(i + 1, ())] = np.array(ps); todo.append((i + 1, ()))
    seen = {np.sort(f, axis=0).tobytes() for f in fam.values()}
    while todo:
        n = todo.pop(0)
        if len(n[1]) == 2: continue
        for j in (1, -1, 2, -2):
            q = sig[j][fam[n][:, sig[-j]]]; k = np.sort(q, axis=0).tobytes()
            if k not in seen: seen.add(k); m = (n[0], n[1] + (j,)); fam[m] = q; todo.append(m)
    return X, fam
def spin(F, V):
    V, _ = rref(V)
    while True:
        W, _ = rref(np.vstack([V] + [sum(V[:, p] for p in f) for f in F]))
        if len(W) == len(V): return V
        V = W
def rational(v):
    """integer vector proportional to v mod P with small entries"""
    best = None
    for d in range(1, 61):
        w = v * d % P; w = np.where(w > P // 2, w - P, w)
        if best is None or abs(w).max() < abs(best).max(): best = w
    assert abs(best).max() < 60, abs(best).max()
    return [int(x) for x in best // np.gcd.reduce(best)]
conj = [ix([mul[mul[inv[g], x], g] for x in X3]) for g in range(6)]
reps = [0, TR[0], next(i for i in range(6) if i and i not in TR)]
data = [(t,) + arcs(t) for t in reps]
good = np.eye(216, dtype=np.int64)
while True:
    bad = [null(good, 216)]; Ws = []
    for t, X, fam in data:
        M = spin(list(fam.values()), good[:, ix([mul[X[0], X[1]], X[2], X[3]])])
        W = null(M, 216); Ws.append(W)
        for g in range(6):
            for s in range(6): bad.append(W[:, conj[g]] * (prod3 == s))
    B = null(null(np.vstack(bad), 216), 216)
    new = null(B, 216)
    print('good', len(new), 'modules', [216 - len(W) for W in Ws])
    if len(new) == len(good): break
    good = new
json.dump({'group': 'S3 as permutations of 0,1,2 in lexicographic order', 'orthogonal_complement_of_Good': [rational(v) for v in rref(B)[0]],
           'Good': [rational(v) for v in rref(good)[0]],
           'W': {str(t): [rational(v) for v in rref(W)[0]] for (t, _, _), W in zip(data, Ws)},
           'ribbons': sorted([[n[0], list(n[1])] for n in data[0][2]])}, open(sys.argv[1], 'w'), separators=(',', ':'))
print('ribbons', [len(d[2]) for d in data])
