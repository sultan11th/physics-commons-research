"""Numerical sanity test (not a proof): count solution orbits for V_i = exp(i eps c_i H), H diagonal.
Usage: python3 -I src/sharp.py d eps starts seed"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verify as V
from fractions import Fraction as Fr
from search import FloatSys, gauss_newton, haar, A_to_x, x_to_A, orbit_key

d, eps, n, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
rng = np.random.default_rng(seed)
lam = np.sort(rng.random(d)) * 3
c = np.sort(rng.random(d)) * 3
Vf = [np.diag(np.exp(1j * eps * c[i] * lam)) for i in range(d)]
# build float system directly using exact builder on Fraction approximations of Vf
Vex = [[[(Fr(float(Vf[i][a, b].real)), Fr(float(Vf[i][a, b].imag))) for b in range(d)] for a in range(d)] for i in range(d)]
S = FloatSys(V.controlled_system(Vex), 2 * d * d)
keys = []
perm_like = 0
for s in range(n):
    x, res = gauss_newton(S, A_to_x(haar(d, rng)))
    if res < 1e-12:
        A = x_to_A(x, d)
        k = orbit_key(A)
        if all(np.max(np.abs(k - kk)) > 1e-6 for kk in keys):
            keys.append(k)
            perm_like += int(np.allclose(np.abs(A), np.round(np.abs(A)), atol=1e-8))
print("d", d, "eps", eps, "distinct orbits", len(keys), "monomial", perm_like, "starts", n)
