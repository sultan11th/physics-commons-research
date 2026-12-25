"""Independent adversarial search: minimise  sum_k Var_rho(A_k+B_k) - U_A - U_B  over operators and over the unitary orbit of rho.
A negative value (relative to the scale tr) would be a violation of the CMC. usage: attack.py m n seed K spectrum...
Starts: even seeds use Gaussian operators, odd seeds use independent random orthonormal families of traceless operators (the same rule for every spectrum)."""
import sys, numpy as np
from scipy.optimize import minimize
m, n, seed, K = map(int, sys.argv[1:5]); lam = np.sort(np.array([float(x) for x in sys.argv[5:]]))[::-1]; d = m * n; lam /= lam.sum(); rng = np.random.default_rng(seed)
def sym(z): z = z + z.conj().transpose(0, 2, 1); return z - np.trace(z, axis1=1, axis2=2)[:, None, None] / z.shape[1] * np.eye(z.shape[1])
def low(A, P0):
    S = np.einsum('kij,kjl->il', A, A); best = None
    for p in P0:
        for _ in range(60):                       # self consistent iteration with shift, monotone for the concave part
            e = np.einsum('i,kij,j->k', p.conj(), A, p).real; H = S - 2 * np.einsum('k,kij->ij', e, A); w, V = np.linalg.eigh(H); q = V[:, 0]
            if abs(abs(q.conj() @ p) - 1) < 1e-13: break
            p = q
        e = np.einsum('i,kij,j->k', p.conj(), A, p).real; f = (p.conj() @ S @ p).real - e @ e
        if best is None or f < best[0]: best = (f, p, e)
    return best
def dvar(A, R, e): X = A @ R; return X + X.conj().transpose(0, 2, 1) - 2 * e[:, None, None] * R
def run(K):
    st = {}
    def unpack(x):
        x = x.reshape(2, -1); z = x[0] + 1j * x[1]; return sym(z[:K * m * m].reshape(K, m, m)), sym(z[K * m * m:].reshape(K, n, n))
    PA = [v / np.linalg.norm(v) for v in rng.normal(size=(6, m)) + 1j * rng.normal(size=(6, m))]; PB = [v / np.linalg.norm(v) for v in rng.normal(size=(6, n)) + 1j * rng.normal(size=(6, n))]
    def f(x):
        A, B = unpack(x); O = np.einsum('kij,ab->kiajb', A, np.eye(n)).reshape(K, d, d) + np.einsum('ij,kab->kiajb', np.eye(m), B).reshape(K, d, d); SO = np.einsum('kij,kjl->il', O, O)
        c = st.get('c', np.zeros(K))
        for _ in range(30):
            w, V = np.linalg.eigh(SO - 2 * np.einsum('k,kij->ij', c, O)); rho = (V * lam) @ V.conj().T; c2 = np.einsum('kij,ji->k', O, rho).real
            if np.abs(c2 - c).max() < 1e-10: break
            c = c2
        st['c'] = c = c2; val = np.trace(rho @ SO).real - c @ c; ua, pa, ea = low(A, PA); ub, pb, eb = low(B, PB)
        g = dvar(O, rho, c).reshape(K, m, n, m, n); gA = np.einsum('kiaja->kij', g) - dvar(A, np.outer(pa, pa.conj()), ea); gB = np.einsum('kiaib->kab', g) - dvar(B, np.outer(pb, pb.conj()), eb)
        s = (np.abs(A)**2).sum() / m + (np.abs(B)**2).sum() / n; F = (val - ua - ub) / s
        gA = (gA - F * 2 * A / m) / s; gB = (gB - F * 2 * B / n) / s; z = np.r_[sym(gA).ravel(), sym(gB).ravel()]; return F, np.r_[z.real, z.imag]
    x = rng.normal(size=2 * K * (m * m + n * n))
    if seed % 2:
        def fam(N):
            g = sym(rng.normal(size=(N * N - 1, N, N)) + 1j * rng.normal(size=(N * N - 1, N, N))).reshape(N * N - 1, -1)
            q = np.linalg.qr(np.c_[g.real, g.imag].T)[0].T; q = (q[:, :N * N] + 1j * q[:, N * N:]).reshape(-1, N, N); r = np.zeros((K, N, N), complex); r[:min(K, len(q))] = q[:K]; return r.ravel() / 2
        z = np.r_[fam(m), fam(n)]; x = np.r_[z.real, z.imag] + 1e-2 * rng.normal(size=x.size)
    # The exact objective is not smooth (plain L-BFGS stalls), so optimise a soft minimum over sampled pure states with growing beta.
    def cloud(N, c): p = rng.normal(size=(c, N)) + 1j * rng.normal(size=(c, N)); return p / np.linalg.norm(p, axis=1)[:, None]
    def soft(A, p, beta):
        Ap = np.einsum('kij,cj->kci', A, p); e = np.einsum('ci,kci->kc', p.conj(), Ap).real; v = (np.abs(Ap)**2).sum((0, 2)) - (e * e).sum(0)
        t = np.exp(-beta * (v - v.min())); val = v.min() - np.log(t.mean()) / beta; t /= t.sum()
        R = np.einsum('c,ci,cj->ij', t, p, p.conj()); X = A @ R; return val, X + X.conj().transpose(0, 2, 1) - 2 * np.einsum('kc,ci,cj->kij', e * t, p, p.conj())
    def fs(x, beta, pa, pb):
        A, B = unpack(x); s = (np.abs(A)**2).sum() / m + (np.abs(B)**2).sum() / n; A = A / s**.5; B = B / s**.5
        O = np.einsum('kij,ab->kiajb', A, np.eye(n)).reshape(K, d, d) + np.einsum('ij,kab->kiajb', np.eye(m), B).reshape(K, d, d); SO = np.einsum('kij,kjl->il', O, O); c = np.zeros(K)
        for _ in range(30):
            w, V = np.linalg.eigh(SO - 2 * np.einsum('k,kij->ij', c, O)); rho = (V * lam) @ V.conj().T; c2 = np.einsum('kij,ji->k', O, rho).real
            if np.abs(c2 - c).max() < 1e-9: break
            c = c2
        ua, ga = soft(A, pa, beta); ub, gb = soft(B, pb, beta); g = dvar(O, rho, c2).reshape(K, m, n, m, n)
        gA = np.einsum('kiaja->kij', g) - ga; gB = np.einsum('kiaib->kab', g) - gb; q = (np.einsum('kij,kji', gA, A) + np.einsum('kij,kji', gB, B)).real
        z = np.r_[sym(gA - q * A / m).ravel(), sym(gB - q * B / n).ravel()] / s**.5; return np.trace(rho @ SO).real - c2 @ c2 - ua - ub, np.r_[z.real, z.imag]
    for beta in (10, 40, 160, 640):
        ca, cb = cloud(m, 300), cloud(n, 300); x = minimize(fs, x, args=(beta, ca, cb), jac=True, method='L-BFGS-B', options=dict(maxiter=120)).x
    return f(x)[0]            # exact objective at the end
r = [run(K)]; print(m, n, 'K', K, 'seed', seed, 'spectrum', ' '.join('%.3g' % (x / lam[-1]) for x in lam), 'min', ' '.join('%.4f' % x for x in r), flush=True)
