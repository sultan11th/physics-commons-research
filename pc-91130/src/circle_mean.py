"""Test of the circle-mean bound (3.0): largest observed ratio mean / bound, radius 1 (the bound is scale invariant)."""
import numpy as np
from scipy.special import ellipk
X = np.concatenate([np.linspace(0, 5, 20011), 1 + np.logspace(-14, 0, 200), 1 - np.logspace(-14, -.01, 200), np.logspace(1, 8, 50)])
X = X[X != 1]
# mean of 1/|X-e^{i t}| = (2/pi) K(m)/(1+X), m = 4X/(1+X)^2, checked against direct quadrature
mean = lambda X: 2 / np.pi * ellipk(4 * X / (1 + X)**2) / (1 + X)
t = (np.arange(200000) + .5) * 2 * np.pi / 200000
for x in (0.3, 0.9, 1.2, 4.0): assert abs(np.mean(1 / np.abs(x - np.exp(1j * t))) - mean(x)) < 1e-9
X = X[np.abs(X - 1) > 1e-7]
bound = (1 + np.maximum(0, np.log(1 / np.abs(X - 1)))) / np.maximum(X, 1)
print("sup of mean/bound: %.4f" % (mean(X) / bound).max())
