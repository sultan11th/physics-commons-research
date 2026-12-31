"""Floating point test, shares no code with verify.py or the proof.

python3 -I random_test.py
1. builds Psi_p from Clebsch-Gordan data in C^2 x C^2 (not in the Sym basis),
2. least-squares + alternating projection search for ANY simulating POVM of random POVMs on E at p=0.75,
   and of the four-outcome POVM at p=0.75 and p=0.70 (no simulator formula used),
3. random positive trace-preserving maps: checks <Phi|w|Phi> <= 3/4 tr(w P2).
"""
import numpy as np
rng = np.random.default_rng(5)
k = np.eye(2)


def model(p):
    s = np.zeros((5, 4, 2))              # A inside C^2xC^2 + C
    c = np.sqrt(p / 6)
    kk = lambda i, j: np.kron(k[i], k[j])
    v0 = 2 * np.outer(kk(0, 0), k[1]) - np.outer(kk(0, 1) + kk(1, 0), k[0])
    v1 = np.outer(kk(0, 1) + kk(1, 0), k[1]) - 2 * np.outer(kk(1, 1), k[0])
    s[:4, :2, 0], s[:4, :2, 1] = c * v0, c * v1
    s[4, 2, 0] = s[4, 3, 1] = np.sqrt(1 - p)
    s /= np.sqrt(2)
    B = np.zeros((5, 4))
    B[0, 0] = B[3, 2] = B[4, 3] = 1
    B[1, 1] = B[2, 1] = np.sqrt(.5)
    s = np.einsum('xa,xeb->aeb', B, s)
    assert abs((s**2).sum() - 1) < 1e-12
    return np.einsum('aeb,ced->abcd', s, s), np.einsum('aeb,afd->ebfd', s, s)


def povm(m, d=4):
    G = [rng.normal(size=(d, r)) + 1j * rng.normal(size=(d, r)) for r in rng.integers(1, 3, m)]
    G = [g @ g.conj().T for g in G]
    w, U = np.linalg.eigh(sum(G))
    R = (U / np.sqrt(w)) @ U.conj().T
    return np.array([R @ g @ R for g in G])


def search(F, p, it):
    """Dykstra between {matching, sum = I} and the psd cone. Returns the final least eigenvalue."""
    ra, re = model(p)
    m = len(F)
    T = np.einsum('xyz,zbyd->xbd', F, re).reshape(m, 4)
    L = np.einsum('zbyd->bdyz', ra).reshape(4, 16)       # M (y,z) -> cond
    A = np.vstack([np.kron(np.eye(m), L), np.kron(np.ones((1, m)), np.eye(16))])
    b = np.concatenate([T.ravel(), np.eye(4).ravel()])
    Ai = np.linalg.pinv(A, rcond=1e-10)
    x = Ai @ b
    P = Ai @ A
    x0 = x.copy()
    q = np.zeros_like(x)
    for _ in range(it):
        y = (x + q).reshape(m, 4, 4)
        y = (y + y.conj().transpose(0, 2, 1)) / 2
        w, U = np.linalg.eigh(y)
        z = np.einsum('xij,xj,xkj->xik', U, np.clip(w, 0, None), U.conj()).ravel()
        q = x + q - z
        x = z - P @ z + x0
    y = x.reshape(m, 4, 4)
    return np.linalg.norm(A @ x - b), np.linalg.eigvalsh((y + y.conj().transpose(0, 2, 1)) / 2).min()


def rand_ptp():
    """mixture of a channel and a channel after transposition, both random, biased to pure outputs"""
    out = []
    for _ in range(2):
        r = rng.integers(1, 5)
        K = rng.normal(size=(r, 4, 4)) + 1j * rng.normal(size=(r, 4, 4))
        K[:, :2] *= rng.choice([0, .1, 1])
        w, U = np.linalg.eigh(np.einsum('rea,reb->ab', K.conj(), K))
        out.append(K @ (U / np.sqrt(np.maximum(w, 1e-12))) @ U.conj().T)
    lam = rng.choice([0, 1, rng.random()])
    return out, lam


if __name__ == "__main__":
    worst = max(-search(povm(m), .75, 3000)[1] for m in (3, 5, 8, 12))
    print("p=0.75 random POVMs, largest negativity after search: %.2e" % worst)
    F4 = np.zeros((4, 4, 4))
    for i, e in enumerate((2, 3, 0, 1)):
        F4[i, e, e] = 1
    for p in (.80, .75, .70, .60):
        print("p=%.2f four-outcome POVM: residual %.1e, least eigenvalue %.4f" % ((p,) + search(F4, p, 6000)))
    best = -1
    f = np.zeros(8)
    f[4] = f[7] = np.sqrt(.5)
    for _ in range(20000):
        p = rng.uniform(.05, .98)
        ra, _ = model(p)
        (K1, K2), lam = rand_ptp()
        w = lam * np.einsum('rea,abcd,rfc->ebfd', K1, ra, K1.conj())
        w = w + (1 - lam) * np.einsum('rea,cbad,rfc->ebfd', K2, ra, K2.conj())
        w = w.reshape(8, 8)
        t = np.trace(w[4:, 4:]).real
        if t > 1e-6:
            best = max(best, (f @ w @ f).real / t)
    print("20000 random PTP maps: largest <Phi|w|Phi>/tr(w P2) = %.4f (bound 0.75)" % best)
