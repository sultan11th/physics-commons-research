# Float: criterion (6) at the trapezoid solution for masses (M,M,1,1). Value < 1 means the trapezoid is not a local minimum.
import numpy as np
from scipy.optimize import brentq, minimize_scalar


def crit(M, s):
    def T_of(dl):
        g = lambda lt: s * (lt - np.log(M)) - np.log1p(dl * np.exp(lt)) + np.log1p(dl * np.exp(-lt))
        return np.exp(brentq(g, 0, np.log(M) * 1.5 + 5, xtol=1e-15))

    def h(dl):
        T = T_of(dl)
        x, y, l = (1 + dl / T)**(-1 / s), (1 + dl * T)**(-1 / s), (1 + dl)**(-1 / s)
        return l * l + x * y - (1 - dl)**(-2 / s)
    dl = brentq(h, 1e-9, 1 - 1e-12, xtol=1e-16)
    T = T_of(dl)
    x, y, l = (1 + dl / T)**(-1 / s), (1 + dl * T)**(-1 / s), (1 + dl)**(-1 / s)
    d = (1 - dl)**(-1 / s)
    k2, sg = 4 * l * l / (x - y)**2 - 1, (x + y) / (x - y)
    return d**-s + s / 2 * x * y * k2 / (d**(s + 2) + sg**2 * l**(s + 2)), (x, y, l, d)


def acrit(M):
    return brentq(lambda a: crit(M, a + 2)[0] - 1, 15, 25, xtol=1e-13)


r = minimize_scalar(lambda L: acrit(np.exp(L)), bracket=(8.5, 9.0, 9.5), tol=1e-10)
print("smallest critical a on trapezoids: %.10f at M = %.3f" % (r.fun, np.exp(r.x)))
for M in (7900, 7943, 7950, 8000):
    print(M, "%.8f" % acrit(M), crit(M, 20.769)[0] - 1, crit(M, acrit(M) + 2)[1])
