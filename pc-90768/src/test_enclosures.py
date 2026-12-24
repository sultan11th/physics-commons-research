"""Test of the interval functions of verify.py against mpmath with 50 digits. Usage: python3 -I test_enclosures.py ../verify.py"""
import sys, random
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps = 80
src = open(sys.argv[1]).read().split("# ---------------------------------------------------------------- bookkeeping")[0]
g = {"__name__": "x"}; exec(compile(src, "head", "exec"), g)
Iv, exp_iv = g["Iv"], g["exp_iv"]
M = lambda q: mp.mpf(q.numerator) / mp.mpf(q.denominator)
random.seed(1); bad = 0; n = 0
TOL = mp.mpf(10) ** -70   # error of the 80-digit reference values, far below the interval resolution 2^-200 = 6e-61
def inside(v, i):
    global bad, n
    n += 1
    if not (M(i.lo()) - TOL <= v <= M(i.hi()) + TOL):
        bad += 1; print("failure", n, "value", mp.nstr(v, 25), "miss", mp.nstr(max(M(i.lo()) - v, v - M(i.hi())), 5), "width", mp.nstr(M(i.hi() - i.lo()), 5))
def rnd():
    return Fr(random.randint(-10**12, 10**12), random.randint(1, 10**12)) * Fr(10) ** random.randint(-12, 3)
for _ in range(3000):
    x, y, u, v = rnd(), rnd(), abs(rnd()), abs(rnd()); X, Y = Iv.of(x, x + u), Iv.of(y, y + v)
    a = x + u * Fr(random.randint(0, 8), 8); b = y + v * Fr(random.randint(0, 8), 8); A, B = M(a), M(b)
    inside(A + B, X + Y); inside(A - B, X - Y); inside(A * B, X * Y); inside(-A, -X)
    if Y.a > 0: inside(A / B, X / Y)
    if x >= 0: inside(mp.sqrt(A), X.sqrt())
for q in [Fr(0), Fr(1), Fr(-1), Fr(-300), Fr(120), Fr(1, 10**40), Fr(-1, 10**40)] + [Fr(random.randint(-10**6, 10**5), 10**4) for _ in range(400)]:
    inside(mp.exp(M(q)), exp_iv(Iv.of(q)))
inside(+mp.pi, g["PI"])
for L in (3, 4, 8, 16, 64):
    for j, c in enumerate(g["cos_table"](L)): inside(mp.cos(2 * mp.pi * j / L), c)
    inside(-sum(mp.sqrt(1 + 2 * (1 - mp.cos(2*mp.pi*i/L)) * (1 - mp.cos(2*mp.pi*j/L))) for i in range(L) for j in range(L)) / L**2, g["eA_grid"](L))
for r in (mp.mpf(1)/2, mp.mpf(1)/3):
    for k in (1, 2, 5, 9): inside(mp.taylor(lambda z: mp.sqrt(1 - z), 0, k)[k] * -1, Iv.of(g["binom_c"](k) - Fr(1, 10**30), g["binom_c"](k) + Fr(1, 10**30)))
# e_A from an independent quadrature
import numpy as np
x, w = np.polynomial.legendre.leggauss(80); x = (x + 1) * np.pi / 2; w = w / 2
e = -(w[:, None] * w[None, :] * np.sqrt(1 + 2 * np.outer(1 - np.cos(x), 1 - np.cos(x)))).sum()
ea = Iv(Iv.of(g["eA_grid"](64).lo() - g["delta"](64)).a, g["eA_grid"](64).b)
print("Gauss quadrature e_A", e, "enclosure", ea, "difference", abs(e - float(ea.lo())))
print("tests", n, "failures", bad)
