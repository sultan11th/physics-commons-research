"""Random test of Lemma 5 (coarse graining), also for eta > 2/lambda, with kernels scaled to avoid underflow.
Prints the largest sampled (dG/ds - M(rho)) / (eta^2 rho), which the lemma bounds by a constant for each lambda.
Also tests k(y+v) <= exp(2 lambda |v|) k(y), and M(k)(0) = -lambda^3/3 (Lemma 8')."""
import numpy as np

rng = np.random.default_rng(11)
LN2 = np.log(2.0)


def lcosh(x):
    a = np.abs(x)
    return a + np.log1p(np.exp(-2 * a)) - LN2


worst = -np.inf
for lam in (0.5, 3, 5, 12, 40):
    y, v = rng.uniform(-6, 6, 200000), rng.uniform(-1, 1, 200000)
    worst = max(worst, np.max(2 * lcosh(lam * y) - 2 * lcosh(lam * (y + v)) - 2 * lam * np.abs(v)))
print(f"largest sampled ln k(y+v) - ln k(y) - 2 lambda |v|: {worst:.2e} (at most 0 up to rounding)")

for lam in (1.0, 5.0, 20.0):
    h = 1e-3 / lam
    k = lambda y: lam / 2 / np.cosh(lam * y) ** 2
    print(f"lambda {lam:4.0f}: M(k)(0)/lambda^3 = {(k(h) - 2 * k(0) + k(-h)) / h**2 / 3 / lam**3:.6f} (expected -1/3)")

etas = (1.0, 0.7, 0.5, 0.3, 0.1, 0.05)
print("eta      " + " ".join(f"{e:9.2f}" for e in etas))
bad = 0
for lam in (1, 3, 5, 8, 12):
    row = []
    for eta in etas:
        best = -np.inf
        for t in range(600):
            m = int(rng.integers(1, 30))
            if t % 3 == 0:
                lp = -rng.uniform(0, 2 * lam * eta) * np.arange(m)
            else:
                lp = rng.normal(0, rng.choice([0.1, 1, 4]), m)
            p = np.zeros(m + 2)
            p[1:-1] = np.exp(lp - lp.max())
            p /= p.sum()
            z = eta * (np.arange(m + 2) - m / 2)
            y = rng.uniform(z[0] - 1, z[-1] + 1, 40)[:, None]
            x = lam * (y - z)
            lk = -2 * lcosh(x)
            top = np.max(lk[:, 1:-1], axis=1, keepdims=True)
            k = lam / 2 * np.exp(lk - top)
            T = np.tanh(x)
            r0 = k @ p
            r1 = (-2 * lam * T * k) @ p
            r2 = ((6 * T * T - 2) * lam**2 * k) @ p
            # current through the bond: integral of k over one cell, by the exact formula
            kap = 0.5 * np.sinh(lam * eta) * np.exp(-lcosh(x[:, :-1]) - lcosh(x[:, 1:]) - top)
            dG = (kap @ (2 * np.sqrt(p[:-1] * p[1:])) - 2 * eta * r0) / eta**3
            q = (dG - r2 / 3 + r1**2 / (4 * r0)) / (eta**2 * r0)
            bad += int(np.sum(~np.isfinite(q)))
            best = max(best, float(np.max(q)))
        row.append(best)
    print(f"lambda {lam:2d}" + " ".join(f"{v:9.2e}" for v in row))
print("samples that were not finite:", bad)
