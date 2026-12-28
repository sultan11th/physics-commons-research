# the own interval class against mpmath with 150 digits: random arguments of very different sizes, all operations, signs, narrow and wide intervals
import sys; sys.path.insert(0, sys.argv[1]); from verify import Iv, cos_iv, Fr
import random; from mpmath import mp, mpf
mp.dps = 400; random.seed(5); m = lambda f: mpf(f.numerator) / f.denominator; n = bad = 0
def rnd():
    c = Fr(random.randint(-10**30, 10**30), 10**30) * Fr(10) ** random.choice([-90, -40, -9, -1, 0, 1, 6, 20]); w = abs(c) * Fr(10) ** random.choice([-80, -30, -3, 0]) * random.choice([0, 1])
    I = Iv(Iv.of(c - w).lo, Iv.of(c + w).hi); return I, [m(c - w), m(c), m(c + w)]
def has(I, t):
    global n, bad; n += 1; bad += not (m(I.a) - mpf(10) ** -390 <= t <= m(I.b) + mpf(10) ** -390)
for _ in range(20000):
    (x, xs), (y, ys) = rnd(), rnd(); s, t = random.choice(xs), random.choice(ys)
    has(x + y, s + t); has(x - y, s - t); has(x * y, s * t); has(-x, -s); has(3 - x, 3 - s)
    if not y.lo <= 0 <= y.hi: has(x / y, s / t); has(1 / y, 1 / t)
    if x.lo >= 0: has(x.sqrt(), mp.sqrt(s))
for k in range(1, 200): has(cos_iv(Fr(k, 201)), mp.cos(mpf(k) / 201))
c = cos_iv(Fr(1, 50)); print("inclusions tested %d, violated %d, width of cos(0.02) %.1e" % (n, bad, float(c.b - c.a))); sys.exit(bad > 0)
