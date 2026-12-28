"""Limit state of the noise of Theorem C at small N, by projection onto the commutant (floating point).
python3 -I small_sizes.py N all|simple [seed]    'simple' leaves out the six ribbons per window that cross an edge twice."""
import sys, itertools, json, os, time
import numpy as np
from scipy.sparse import csr_matrix
N = int(sys.argv[1]); kind = sys.argv[2]; T0 = time.time()
els = list(itertools.permutations(range(3))); num = {g: k for k, g in enumerate(els)}
mul = np.array([[num[tuple(a[b[i]] for i in range(3))] for b in els] for a in els]); e = num[(0, 1, 2)]
inv = np.array([next(b for b in range(6) if mul[a, b] == e) for a in range(6)])
C = [k for k, g in enumerate(els) if sum(g[i] == i for i in range(3)) == 1]
# all tuples with product 1, in the free coordinates x_1..x_{N-1}
X = np.array(list(itertools.product(range(6), repeat=N - 1))).T; p = X[0]
for x in X[1:]: p = mul[p, x]
X = np.vstack([X, inv[p]]); code = lambda Y: sum(Y[k] * 6 ** (N - 2 - k) for k in range(N - 1))
orb = np.min([code(np.array([mul[mul[g, x], inv[g]] for x in X])) for g in range(6)], axis=0)
reps, lab = np.unique(orb, return_inverse=True); size = np.bincount(lab); D = len(reps)
ribbons = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'certificate_s3.json')))['ribbons']
wind = {(1, (-1, -1)), (1, (1, 1)), (2, (-2, -2)), (2, (2, 2)), (2, (-2, 1)), (2, (2, -1))}
if kind == 'simple': ribbons = [r for r in ribbons if (r[0], tuple(r[1])) not in wind]
def s(Y, j, k):                                   # braiding of sites j and j+1 (cyclic), k = +1 or -1
    a, b = Y[j % N].copy(), Y[(j + 1) % N].copy()
    if k > 0: Y[j % N], Y[(j + 1) % N] = mul[mul[a, b], inv[a]], a
    else: Y[j % N], Y[(j + 1) % N] = b, mul[mul[inv[b], a], b]
Ks = {}
for w in range(N):
    for st, word in ribbons:
        M = csr_matrix((D, D))
        for c in C:
            Y = [x[reps].copy() for x in X]
            for j in reversed(word): s(Y, w + abs(j), -np.sign(j))
            a = (w + st - 1) % N; b = (a + 1) % N; Y[a] = mul[Y[a], c]; Y[b] = mul[inv[c], Y[b]]
            for j in word: s(Y, w + abs(j), np.sign(j))
            t = lab[code(Y)]; M = M + csr_matrix((np.sqrt(size[t]) ** -1 * np.sqrt(size), (np.arange(D), t)), shape=(D, D)) / 3
        assert abs(M - M.T).max() < 1e-12
        M.sum_duplicates(); M.sort_indices(); Ks[(M.indices.tobytes(), np.round(M.data, 9).tobytes())] = M
Ks = list(Ks.values())
v = np.zeros(D); v[lab[code(np.full((N, 1), e))[0]]] = 1.0
# block decomposition of the algebra: a generic Hermitian element A has one eigenspace (of dimension the multiplicity) per dimension of each
# irreducible block, and a second generic element B links the eigenspaces of one block by multiples of isometries
rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
lin = lambda: sum(float(a) * K for a, K in zip(rng.normal(size=len(Ks)), Ks)) / len(Ks) ** .5
def generic():
    a, b, c, d = lin(), lin(), lin(), lin(); P = (a @ b + (a @ c) @ d).toarray(); return lin().toarray() + P + P.T + 1j * (P - P.T)
w, U = np.linalg.eigh(generic()); cut = [0] + [k for k in range(1, D) if w[k] - w[k - 1] > 1e-9] + [D]; ns = len(cut) - 1
spread = max(w[b - 1] - w[a] for a, b in zip(cut, cut[1:])); gap = min(w[c] - w[c - 1] for c in cut[1:-1])
B2 = U.conj().T @ generic() @ U; x = U.conj().T @ v; R = np.zeros((D, D), complex); left = set(range(ns)); blocks = []
sl = [slice(a, b) for a, b in zip(cut, cut[1:])]; nrm = np.array([[0.0]])
S = np.zeros((D, ns)); S[np.arange(D), np.repeat(np.arange(ns), np.diff(cut))] = 1; nrm = np.sqrt(S.T @ abs(B2) ** 2 @ S)
while left:
    a = min(left); T = {a: np.eye(cut[a + 1] - cut[a], dtype=complex)}; todo = [a]
    while todo:                                   # transport along the largest links first
        b = todo.pop(0)
        for c in sorted((c for c in left if c not in T and nrm[c, b] > 1e-7), key=lambda c: -nrm[c, b]):
            M = B2[sl[c], sl[b]]; T[c] = M @ T[b] / np.sqrt((abs(M) ** 2).sum() / M.shape[1]); todo.append(c)
    blocks.append((len(T), T[a].shape[0])); left -= set(T)
    red = sum(np.outer(T[c].conj().T @ x[sl[c]], (T[c].conj().T @ x[sl[c]]).conj()) for c in T) / len(T)      # reduced state on the multiplicity space
    for c in T: R[sl[c], sl[c]] = T[c] @ red @ T[c].conj().T
R = U @ R @ U.conj().T
comm = max(abs((K @ R) - (K @ R.conj().T).conj().T).max() for K in Ks)      # R commutes with the noise
proj = abs((abs(R) ** 2).sum() - (v @ R @ v).real)                          # R is the orthogonal projection of the ground state
ok = comm < 1e-8 and proj < 1e-8 and abs(np.trace(R) - 1) < 1e-8
dist = np.abs(np.linalg.eigvalsh((R + R.conj().T) / 2 - np.eye(D) / D)).sum() / 2
psi = np.zeros(6 ** (N - 1)); Z3 = [g for g in range(6) if g not in C]
def Psi(a, b):
    c = inv[mul[a, b]]; z = np.isin(a, Z3) & np.isin(b, Z3); return np.where(z, np.where((a == b) & (b == c), 2, -1), 0)
B = (Psi(X[0][reps], X[1][reps]) * np.sqrt(size)).astype(float)[:, None]; B /= np.linalg.norm(B); new = B
while new.shape[1]:                               # module generated by psi_1
    c = np.hstack([K @ new for K in Ks])
    for _ in range(2): c = c - B @ (B.T @ c)
    G = c @ c.T if c.shape[1] > D else None
    if G is not None: w, U = np.linalg.eigh(G); new = U[:, w > 1e-14 * D]
    else: U, w, _ = np.linalg.svd(c, full_matrices=False); new = U[:, w > 1e-7]
    B = np.hstack([B, new])
m = (N - 1) // 3
print('N=%d %s: %d operators, dim H_N %d, module of psi_1 has dimension %d, weight of the ground state outside it %.6f' % (N, kind, len(Ks), D, B.shape[1], 1 - ((B.T @ v) ** 2).sum()))
print('  blocks (dimension, multiplicity): number', {b: blocks.count(b) for b in sorted(set(blocks), reverse=True)})
print('  half trace distance of the limit state to rho_e %.6f, bound of Theorem C %.4f' % (dist, (7 / 9) ** m + 6 * (5 / 9) ** m))
print('  checks: commutator %.0e, projection identity %.0e, eigenvalue clusters %.0e against gaps %.0e, passed %s, %.0f s' % (comm, proj, spread, gap, ok, time.time() - T0))
sys.exit(0 if ok else 1)
