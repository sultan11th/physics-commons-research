"""Independent test of Theorems A and B. Shares no code with verify.py.
Maps are built as super-operators on matrix units, W by applying id x Phi to psi psi^* in a random (non-Schmidt) basis.
Usage: python3 -I independent_test.py SEED SECONDS"""
import sys, time, math, itertools, numpy as np
r = np.random.default_rng(int(sys.argv[1])); end = time.time() + float(sys.argv[2])
g = lambda *s: r.standard_normal(s) + 1j * r.standard_normal(s)
def choi_map(X):                       # Choi's positive non-decomposable map on 3 x 3 matrices
    d = np.diag(X); return np.diag([d[0] + d[2], d[1] + d[0], d[2] + d[1]]) - X + np.diag(d)
worstA = worstB = -9.0; nA = nB = 0; rat = 0.0
while time.time() < end:
    m, n = [(3, 3), (3, 4), (4, 3), (4, 4), (5, 4), (3, 2)][r.integers(6)]; dec = r.random() < .5 or (m, n) != (3, 3)
    ks = [(g(n, m), r.random() < .75) for _ in range(r.integers(1, 5))]; sc = [r.choice([.1, 1, 3]) for _ in ks]
    A, B = g(3, 3), g(3, 3)
    def phi(X):
        Y = sum(c * K @ (X.T if t else X) @ K.conj().T for (K, t), c in zip(ks, sc))
        return Y if dec else .05 * Y + B @ choi_map(A @ X @ A.conj().T) @ B.conj().T
    # trace preserving normalisation: X -> phi(H X H), Tr phi(E_ij) = <j|G|i>
    G = np.array([[np.trace(phi(np.outer(np.eye(m)[j], np.eye(m)[i]))) for j in range(m)] for i in range(m)])
    l, U = np.linalg.eigh(G);
    if l[0] < 1e-9 * l[-1]: continue
    H = U @ np.diag(l ** -.5) @ U.conj().T; Phi = lambda X: phi(H @ X @ H)
    M = g(m, m) @ np.diag(r.random(m) ** 2 + 1e-3) @ g(m, m); M /= np.linalg.norm(M)      # psi = sum M_ij e_i x e_j
    W = np.zeros((m * n, m * n), complex)
    for i in range(m):
        for j in range(m): W[i * n:(i + 1) * n, j * n:(j + 1) * n] = Phi(np.outer(M[i], M[j].conj()))
    assert abs(np.trace(W) - 1) < 1e-6
    s = np.linalg.svd(M, compute_uv=False); p = sorted((a * b for a, b in itertools.combinations(s, 2)), reverse=True); k = len(p) - 1
    if k > m * n: continue
    F = -np.sort(np.linalg.eigvalsh((W + W.conj().T) / 2))[:k].sum(); R = math.fsum(p[:k])
    if dec: worstA = max(worstA, F - R); nA += 1
    else:
        b = s[-1] / s[-2]; worstB = max(worstB, F - R - (m - 2) * s[-2] ** 2 * b * ((b * b + 8) ** .5 - b - 2) / 2); nB += 1
    rat = max(rat, F / R)
print(f"seed {sys.argv[1]}: {nA} decomposable maps, largest excess {worstA:.2e}. {nB} filtered Choi maps, largest excess {worstB:.2e}. Largest F/R {rat:.4f}")
sys.exit(0 if max(worstA, worstB) < 1e-8 else 1)
