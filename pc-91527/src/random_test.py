# Independent floating-point test of delta(psi) >= delta0 + (3/20)(1-H(psi)). Shares no code with verify.py or the search.
# W is evaluated from the definition: D_m from sympy Clebsch-Gordan coefficients, rotated states from exponentials of J_y.
import sys, numpy as np
from scipy.optimize import minimize
from sympy.physics.quantum.cg import CG
m = np.arange(3, -4, -1); D = np.array([sum((2*l+1)/7*float(CG(3, k, l, 0, 3, k).doit()) for l in range(7)) for k in m.tolist()])
Jp = np.diag(np.sqrt(12-m[1:]*(m[1:]+1.0)), 1); Jy = (Jp-Jp.T)/2j; w, V = np.linalg.eigh(Jy)
NX, NP = 240, 60; x, wx = np.polynomial.legendre.leggauss(NX); ph = 2*np.pi*np.arange(NP)/NP
d = np.einsum('ab,kb,cb->kac', V, np.exp(-1j*np.outer(np.arccos(x), w)), V.conj()).real; e = np.exp(1j*np.outer(ph, m))
dd = d.transpose(1, 0, 2).reshape(7, -1)
def W(c): a = ((e*c) @ dd).reshape(NP, NX, 7); return (np.abs(a)**2), np.abs(a[:, :, 0])**2
def delta(c): p, h = W(c/np.linalg.norm(c)); return (np.maximum(0, -(p @ D)) @ wx).mean()*3.5
def H(c):
    c = c/np.linalg.norm(c); p, h = W(c); i, k = np.unravel_index(h.argmax(), h.shape)
    b = np.sqrt([1, 6, 15, 20, 15, 6, 1]); f = lambda t: -abs(sum(b[a]*np.cos(t[0]/2)**(6-a)*np.sin(t[0]/2)**a*np.exp(-1j*a*t[1])*c[a] for a in range(7)))**2
    return -minimize(f, [np.arccos(x[k]), ph[i]], method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-14)).fun
rng = np.random.default_rng(int(sys.argv[1])); n = int(sys.argv[2]); d0 = delta(np.eye(7)[0].astype(complex)); worst = [9, 9]
def R(c): return (delta(c)-d0)/max(1e-300, 1-H(c))
for i in range(n):
    c = rng.normal(size=7)+1j*rng.normal(size=7)
    if i % 2: c = c*10**rng.uniform(-3, 0, 7)*10**rng.uniform(-2, 0); c[0] = 1
    if 1-H(c) > 1e-3: worst[i % 2] = min(worst[i % 2], R(c))
print("delta0 (quadrature) %.7f  smallest ratio (delta-delta0)/(1-H): random %.4f, near coherent %.4f" % (d0, *worst))
best = 9
for k in range(2):
    c = rng.normal(size=7)+1j*rng.normal(size=7); c[0] += 3
    r = minimize(lambda v: R(v[:7]+1j*v[7:]) if 1-H(v[:7]+1j*v[7:]) > 3e-3 else 9, np.r_[c.real, c.imag], method='Powell', options=dict(maxfev=1200)); best = min(best, r.fun)
print("smallest ratio found by minimisation (1-H > 0.003): %.4f" % best)
for u in (0.05, 0.1, 0.3, 1.0):
    c = np.eye(7)[0]+u*np.eye(7)[2]+0j; print("psi ~ |3>+%.2f|1>: ratio %.4f" % (u, R(c)))
