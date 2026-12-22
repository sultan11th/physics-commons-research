"""Monte Carlo of m = lam*E[int rho^2], rho = e^{-2 lam b}/int e^{-2 lam b}, b Brownian bridge. Compare lam+lam^3/3."""
import numpy as np, math
rng = np.random.default_rng(3); M = 1024; n = 40000; x = np.arange(M)/M
I = {l: [] for l in (0.5, 1.0, 2.0)}
for _ in range(n//2000):
    b = np.cumsum(rng.normal(size=(2000, M)), axis=1)/math.sqrt(M); b = b-np.arange(1, M+1)/M*b[:, -1:]
    for l in I: e = np.exp(-2*l*b); I[l].append(l*(e*e).mean(1)/e.mean(1)**2)
for l in I: v = np.concatenate(I[l]); print(f"lam={l}: MC {v.mean():.4f} +- {v.std()/math.sqrt(n):.4f}, lam+lam^3/3 = {l+l**3/3:.4f}")
