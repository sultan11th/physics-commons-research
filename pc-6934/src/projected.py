"""Projected QFI of the pulsed drive (one dark level, block M_n) from the exact overlap F(phi) of the projected pair state.
Tracing the light out of R_phi|Omega><Omega| gives a linear master equation for the pair of emitters with rotated jump terms.
QFI = lim 8(1-F)/phi^2 because <G>=0. Usage: python3 -I projected.py n"""
import sys, math, numpy as np
from scipy.linalg import expm
n = int(sys.argv[1]); d = n+1; p = n-1
lam = ([1j, .5, -.5, 2.][:n-1] + [1])
M = np.diag(np.array(lam, complex)) + np.diag(np.ones(n-1), -1); L = np.zeros((d, d), complex); L[:n, :n] = M; R = L.conj().T@L
K = np.zeros((d, d), complex)                                       # K = -i H_b
for a in range(n):
    for b in range(a):
        if a == n-1: K[b, a] = R[b, a]/2; K[a, b] = -K[b, a].conjugate()
        elif b == 0 or a > b+1: K[a, b] = R[a, b]/2; K[b, a] = -K[a, b].conjugate()
K0 = np.zeros((d, d), complex)
for a in range(n-1): K0[a, n-1] = R[a, n-1]/2; K0[n-1, a] = -K0[a, n-1].conjugate()
I = np.eye(d); La, Lb = np.kron(L, I), np.kron(I, L); I2 = np.eye(d*d)
def gen(K, phi):
    k = K - R/2; k2 = np.kron(k, I) + np.kron(I, k); c, s = math.cos(phi), math.sin(phi)
    return np.kron(k2, I2) + np.kron(I2, k2.conj()) + np.kron(c*La + s*Lb, La.conj()) + np.kron(c*Lb - s*La, Lb.conj())
P1 = np.eye(d); P1[[n-1, n]] = P1[[n, n-1]]; W2 = np.zeros((d, d)); W2[0, n-1] = W2[n-1, n] = W2[n, 0] = 1
for a in range(1, n-1): W2[a, a] = 1
lift = lambda W: np.kron(np.kron(W, W), np.kron(W, W))
S0 = np.kron(K0 - R/2, I) + np.kron(I, (K0 - R/2).conj()) + np.kron(L, L.conj()); g = np.sort(-np.linalg.eigvals(S0).real)[2]
chi, u = I[0].astype(complex), I[n-1].astype(complex); f = (chi + u)/2**.5; ff = np.kron(f, f)
for m in [float(x) for x in sys.argv[2:]]:
    tau = (p+1)/g*math.log(1/m); N = int(math.factorial(p)/2/m**p); T = N*(m + tau); J = N*m
    phi = .02/J; out = []
    C0, C1 = [lift(W2)@expm(gen(K0, x)*tau)@lift(P1)@expm(gen(K, x)*m) for x in (0., phi)]
    C0, C1 = np.linalg.matrix_power(C0, N), np.linalg.matrix_power(C1, N)
    for th in np.linspace(0, 2*np.pi, 4, endpoint=False):
        psi = (chi + np.exp(1j*th)*u)/2**.5; v = np.kron(psi, psi); r = np.kron(v, v.conj()); q = []
        for P in (np.kron(ff, ff.conj()), np.eye(d*d).reshape(-1)):
            q += [(P.conj()@C0@r).real, 8*(1 - (P.conj()@C1@r)/(P.conj()@C0@r)).real/phi**2]
        out.append(q)
    b = max(out, key=lambda q: q[1]); print(f"n={n} m={m} N={N} T={T:.3e} pair success={b[0]:.4f} QFI_proj/T={b[1]/T:.3f} QFI_joint/T={b[3]/T:.3f} QFI_proj*m^{2*p-2}={b[1]*m**(2*p-2):.3f} QFI_proj/(T/logT)^(2-2/{p})={b[1]/(T/math.log(T))**(2-2/p):.3f}", flush=True)
