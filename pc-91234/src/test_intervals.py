"""Tests every enclosure function of verify.py against mpmath with 50 digits, random arguments and extremes."""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from verify import *
rng = np.random.default_rng(1); mp.dps = 50; bad = 0
def chk(nm, E, ex):
    global bad; b = sum(not (mp.mpf(float(l)) <= v <= mp.mpf(float(h))) for l, h, v in zip(np.ravel(E.lo), np.ravel(E.hi), ex)); bad += b; print(nm, len(ex), 'points, violations', b, 'largest width %.1e' % np.max(E.hi - E.lo))
M = lambda x: [mp.mpf(float(v)) for v in x]
a = np.r_[rng.uniform(-8, 8, 3000), 0., 8., -8., 1e-300, np.pi, np.pi/2]
chk('sin', sincos(I(a))[0], [mp.sin(v) for v in M(a)]); chk('cos', sincos(I(a))[1], [mp.cos(v) for v in M(a)])
x = np.r_[np.exp(rng.uniform(-300, 300, 3000)), 1., 0.7071, 0.70710678, 1.4142, 1.41421357, np.nextafter(1, 0), np.nextafter(1, 2)]; chk('log', log(I(x)), [mp.log(v) for v in M(x)])
x = np.r_[rng.uniform(-9, 9, 2000), np.exp(rng.uniform(-30, 30, 1000)), 0., 1e10, -1e10, 1e15, -1e15, 1e300, -1e300, 5e-324]; chk('atan', atan(I(x)), [mp.atan(v) for v in M(x)]); chk('arccot', arccot(I(x)), [mp.pi/2 - mp.atan(v) for v in M(x)])
x, y = rng.normal(size=3000)*10**rng.uniform(-9, 9, 3000), rng.normal(size=3000)*10**rng.uniform(-9, 9, 3000); X, Y = M(x), M(y)
for nm, E, f in (('add', I(x) + I(y), lambda p, q: p + q), ('sub', I(x) - I(y), lambda p, q: p - q), ('mul', I(x)*I(y), lambda p, q: p*q), ('div', I(x)/I(y), lambda p, q: p/q), ('sq', I(x).sq(), lambda p, q: p*p)): chk(nm, E, [f(p, q) for p, q in zip(X, Y)])
# wide intervals: the image of a random inner point must be inside
r = rng.uniform(0, .5, 3000); m = rng.uniform(-7, 7, 3000); t = np.clip(m + r*rng.uniform(-1, 1, 3000), m - r, m + r); J = I(m - r, m + r)
chk('sin wide', sincos(J)[0], [mp.sin(v) for v in M(t)]); chk('cos wide', sincos(J)[1], [mp.cos(v) for v in M(t)]); chk('atan wide', atan(J), [mp.atan(v) for v in M(t)]); chk('sq wide', J.sq(), [v*v for v in M(t)])
for k in ('B', 'w', 'S', 'T', 'hp', 'kp', 'c0', 'e0', 'z1a', 'z2a', 'z1b', 'z2b', 't1a', 't2a', 't1b', 't2b', 'Lgb'):
    q = KIV[k]; E = getattr(C, k); ok = bool(iv.mpf(float(E.lo)).b <= q.a and iv.mpf(float(E.hi)).a >= q.b); bad += not ok
print('constants enclosed', bad == 0)
# spline values and derivatives against an exact de Boor recursion in rational numbers
W = Cert(json.load(open(os.path.join(HERE, 'certificate.json')))); u1, u2 = np.r_[rng.random(60), 0., W.kn1[5]], np.r_[rng.random(60), W.kn2[7], 0.]
def N(K, i, d, u):
    if d == 0: return Fraction(int(K[i] <= u < K[i + 1]))
    return (u - K[i])/(K[i + d] - K[i])*N(K, i, d - 1, u) + (K[i + d + 1] - u)/(K[i + d + 1] - K[i + 1])*N(K, i + 1, d - 1, u)
def dN(K, i, d, u, a): return N(K, i, d, u) if a == 0 else d*(dN(K, i, d - 1, u, a - 1)/(K[i + d] - K[i]) - dN(K, i + 1, d - 1, u, a - 1)/(K[i + d + 1] - K[i + 1]))
K1, K2 = [Fraction(float(v)) for v in W.K1], [Fraction(float(v)) for v in W.K2]; n1, n2 = len(W.kn1), len(W.kn2)
_, _, o = W.ev(u1, u2, DERS); ex = {d: [] for d in DERS}
for p, q in zip(u1, u2):
    p, q = Fraction(float(p)), Fraction(float(q)); j1 = max(i for i in range(n1) if K1[n1 + i] <= p); j2 = max(i for i in range(n2) if K2[n2 + i] <= q)
    for (a, b) in DERS:
        s = sum(dN(K1, n1 + i, 3, p, a)*dN(K2, n2 + j, 3, q, b)*Fraction(float(W.cf[i % n1, j % n2])) for i in range(j1 - 3, j1 + 1) for j in range(j2 - 3, j2 + 1)); ex[a, b].append(mp.mpf(s.numerator)/s.denominator/mp.pi**(a + b))
for d in DERS: chk('W derivative %s' % (d,), o[d], ex[d])
print('PASS' if bad == 0 else 'FAIL'); sys.exit(bad > 0)
