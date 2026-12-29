"""Floating-point search for the certificate (not part of the proof).
Usage: python3 -I search.py OUT.npz C MAXLEVELS
Breadth-first bisection of the reduced chart. Codes: 0 split, 1 bound, 2 local ball, 3 outside |c_j|<=1."""
import sys, time, itertools
import numpy as np
C = float(sys.argv[2]); MAXLEV = int(sys.argv[3])
RLOC = float(sys.argv[4]) if len(sys.argv) > 4 else 0.012
MARGIN = 1e-9
x = np.sqrt(2 + np.sqrt(5)); N = 5 + np.sqrt(5); i = 1j
V = np.array([(x,1,1,1),(x,1,-1,-1),(x,-1,1,-1),(x,-1,-1,1),
 (i,x,1,-i),(i,x,-1,i),(-i,x,1,i),(-i,x,-1,-i),
 (i,i,x,-1),(i,-i,x,1),(-i,i,x,1),(-i,-i,x,-1),
 (i,1,-i,x),(i,-1,i,x),(-i,1,i,x),(-i,-1,-i,x)])
W = V.conj() / np.sqrt(4 * N)
star = np.array([60207792, 39006652, -65044214, 24955025.])
def H(y):
    q = np.abs(W @ y) ** 2 / np.vdot(y, y).real
    return -(q * np.log(q)).sum()
# polish by Newton steps in the real direction (minimiser is real)
from scipy.optimize import minimize
r = minimize(lambda t: H(np.r_[t, 1.0].astype(complex)), star[:3] / star[3], method='BFGS', options={'gtol': 1e-12})
s = np.r_[r.x, 1.0]; s /= np.linalg.norm(s); HMIN = H(s.astype(complex))
def orbit():
    rays = []
    for pm in itertools.permutations(range(4)):
        for ph in itertools.product([1, 1j, -1, -1j], repeat=3):
            D = np.array((1,) + ph)
            for cj in (0, 1):
                A = (V.conj() if cj else V)[:, pm] * D
                G = np.abs(A.conj() @ V.T) ** 2 / N ** 2
                if (np.abs(G - 1) < 1e-9).any(1).all():
                    y = s[list(pm)] * D
                    if all(abs(abs(np.vdot(o, y)) - 1) > 1e-9 for o in rays): rays.append(y)
    return np.array(rays)
ORB = orbit()
# real form: delta = (Re, Im) in R^8
WR = np.concatenate([W.real, -W.imag], 1); WI = np.concatenate([W.imag, W.real], 1)
ISO = np.einsum('ka,kb->kab', WR, WR) + np.einsum('ka,kb->kab', WI, WI)
def bound(psi, R):
    """best lower bound of H over the ball, and its multiplier"""
    z = psi @ W.T; a = np.abs(z); m = a + R[:, None] / 6
    la = np.log(np.maximum(a, 1e-300))
    H0 = (-2 * a * a * la).sum(1)
    G = -(4 * la + 2)[..., None] * np.stack([z.real, z.imag], -1); G[a < 1e-150] = 0
    g = G[..., 0] @ WR + G[..., 1] @ WI
    p0 = np.concatenate([psi.real, psi.imag], 1); p1 = np.concatenate([-psi.imag, psi.real], 1)
    A = np.einsum('nk,kab->nab', -4 * np.log(m) - 6, ISO)
    T = (z.real[..., None] * WI - z.imag[..., None] * WR) * (2 / m)[..., None]
    A += np.einsum('nka,nkb->nab', T, T)
    lam = -(g * p0).sum(1); g = g + lam[:, None] * p0; g = g - (g * p1).sum(1)[:, None] * p1
    K = 1 / R; I = np.eye(8)
    A += (lam - K * R * R / 2)[:, None, None] * I
    A += (2 * K)[:, None, None] * np.einsum('na,nb->nab', p0, p0) + 50 * np.einsum('na,nb->nab', p1, p1)
    ev, U = np.linalg.eigh(A); c = np.einsum('nab,na->nb', U, g) ** 2
    lo = np.maximum(0, -ev[:, 0]) + 1e-7; hi = lo + np.sqrt(c.sum(1)) / R + 1e-7
    for _ in range(40):
        q = (lo + hi) / 2; big = (c / (ev + q[:, None]) ** 2).sum(1) > R * R
        lo = np.where(big, q, lo); hi = np.where(big, hi, q)
    mu = hi.astype(np.float32).astype(float) * (1 + 1e-6)
    return H0 - 0.5 * (c / (ev + mu[:, None])).sum(1) - 0.5 * mu * R * R, mu
if __name__ == '__main__':
    print('Hmin %.15f' % HMIN, 'orbit', len(ORB))
    lo = np.array([[0, 0, 0, -1, -1, -1.]]); hi = np.ones((1, 6))
    codes = []; mus = []; cnt = np.zeros(4, int); t0 = time.time(); worst = 9
    for lev in range(MAXLEV):
        cd = np.zeros(len(lo), np.uint8); mm = np.zeros(len(lo))
        for q in range(0, len(lo), 8192):
            l, h = lo[q:q+8192], hi[q:q+8192]; n = len(l)
            near = np.where((l <= 0) & (h >= 0), 0, np.minimum(abs(l), abs(h))) ** 2
            outb = (near.reshape(-1, 3, 2).sum(2) > 1).any(1)
            c = (l + h) / 2; rad = np.linalg.norm((h - l) / 2, axis=1); ny = np.sqrt(1 + (c * c).sum(1))
            sn = rad / ny; psi = np.concatenate([np.ones((n, 1)), c[:, ::2] + 1j * c[:, 1::2]], 1) / ny[:, None]
            T0 = np.sqrt(np.maximum(0, 1 - (np.abs(psi @ ORB.conj().T) ** 2).max(1)))
            Tm = np.minimum(1, T0 + sn); k = np.zeros(n, np.uint8)
            k[Tm <= RLOC - 1e-6] = 2; k[outb] = 3
            w = np.where((k == 0) & (sn < 0.5))[0]
            if len(w):
                R = np.sqrt(2 * sn[w] ** 2 / (1 + np.sqrt(1 - sn[w] ** 2)))
                b, mu = bound(psi[w], R); mg = b - (HMIN + C * Tm[w] ** 2); ok = mg > MARGIN
                k[w[ok]] = 1; mm[q + w[ok]] = mu[ok]
            cd[q:q+n] = k
        codes.append(cd); mus.append(mm[cd == 1]); cnt += np.bincount(cd, minlength=4)
        l, h = lo[cd == 0], hi[cd == 0]
        print(lev, len(lo), 'left', len(l), '%.0fs' % (time.time() - t0), flush=True)
        if not len(l): break
        k = np.argmax(h - l, 1); j = np.arange(len(l)); mid = (l[j, k] + h[j, k]) / 2
        h1 = h.copy(); h1[j, k] = mid; l2 = l.copy(); l2[j, k] = mid
        lo = np.concatenate([l, l2]); hi = np.concatenate([h1, h])
    else: print('NOT CLOSED'); sys.exit(1)
    print('split/bound/local/outside', cnt)
    np.savez_compressed(sys.argv[1], codes=np.concatenate(codes), mu=np.concatenate(mus).astype(np.float32))
