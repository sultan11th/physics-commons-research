"""Extra tests, not part of the proof. Usage: python3 -I test_lemmas.py DIR_OF_VERIFY
1. interval functions against mpmath with 50 digits, 2. Lemma 5 on random matrices, 3. the closed forms in ratio coordinates."""
import sys, math, random
sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[1])
import verify as v, numpy as np, mpmath as mp
from fractions import Fraction as Fr
mp.mp.dps = 90; random.seed(3); bad = 0; count = 0
val = lambda q: mp.mpf(q.numerator) / q.denominator
def box(x, w): return v.I(math.floor((x - w) * v.ONE), math.ceil((x + w) * v.ONE))
def inside(iv, x): return val(iv.lo()) <= x <= val(iv.hi())
for k in range(4000):
    s1, s2 = (random.choice((1e-30, 1e-6, 1, 30)) for _ in range(2)); a, b = Fr(random.uniform(-s1, s1)), Fr(random.uniform(-s2, s2)); wa, wb = Fr(random.choice((0, 1e-40, 1e-9, .1))), Fr(random.choice((0, 1e-40, 1e-9, .1)))
    A, B = box(a, wa), box(b, wb); x, y = a + wa * Fr(random.uniform(-1, 1)), b + wb * Fr(random.uniform(-1, 1)); X, Y = val(x), val(y)
    tests = [(A + B, X + Y), (A - B, X - Y), (A * B, X * Y), (-A, -X), (v.I_sincos(A)[0], mp.sin(X)), (v.I_sincos(A)[1], mp.cos(X)), (v.I_atan(A), mp.atan(X)), (A.divint(7), X / 7), (A.timesint(-3), -3 * X)]
    if (B.a > 0 or B.b < 0) and abs(y) > Fr(1, 10 ** 20): tests.append((A / B, X / Y))
    for iv, t in tests: count += 1; bad += not inside(iv, t)
    if x >= 0: count += 1; bad += not val(v.I(math.floor(x * v.ONE), math.ceil(x * v.ONE)).sqrtlo()) <= mp.sqrt(X)
print("interval tests", count, "failures", bad)
rng = np.random.default_rng(5); used = wrong = 0
for _ in range(3000):
    n = 12; u = rng.normal(size=n); u /= np.linalg.norm(u); w = rng.normal(size=n) + rng.uniform(0, 3) * u; w /= np.linalg.norm(w); c = rng.uniform(.5, 6)
    E = rng.normal(size=(n, n)); E *= rng.uniform(0, .5) / np.linalg.norm(E, 2); A = c * np.outer(u, w) + E; eps = np.linalg.norm(E, 2); mu = c * (w @ u); e1 = w @ E @ u; a = np.linalg.norm(E @ u); b = np.linalg.norm(E.T @ w)
    ev = np.linalg.eigvals(A); ab = np.sort(abs(ev))[::-1]
    for r in np.linspace(eps * 1.01, 1.5, 40):
        eta = c * (abs(e1) / r + a * b / (r * (r - eps)))
        if mu > 0 and r + eta < mu:
            used += 1; l = ev[np.argmax(abs(ev))]; wrong += not (ab[0] > r >= ab[1] and abs(l.imag) < 1e-12 and abs(l - mu) <= eta + 1e-12)
print("Lemma 5 instances", used, "failures", wrong)
def ratio(th): s, c = np.sin(th), np.cos(th); return np.array([s[(j + 1) % 3] / (c[j] * c[(j + 1) % 3]) for j in range(3)])
worst = 0; refl = 0
for _ in range(200):
    th = rng.uniform(-1.2, 1.2, 3); t = ratio(th); f, _ = v.flow_float(th); h = 1e-6; dt = (ratio(th + h * f) - ratio(th - h * f)) / (2 * h)
    S = np.sin(th) ** 2; d = [(1 - S[(j + 1) % 3] + S[(j + 1) % 3] * S[(j + 2) % 3]) / (1 + S.prod()) for j in range(3)]; pL = np.cos(th) ** 2; pR = np.array([pL[(j + 1) % 3] * d[(j + 1) % 3] / d[j] for j in range(3)])
    g = np.array([-1 - t[j] ** 2 * (1 - (1 - pL[j]) * (1 - pR[j])) - t[j] * (t[j - 1] * pL[j - 1] + t[(j + 1) % 3] * pR[(j + 1) % 3]) for j in range(3)]); worst = max(worst, (abs(g - dt) / (1 + abs(g))).max())
print("ratio equation, largest relative error %.1e" % worst)
from scipy.integrate import solve_ivp
c0 = 0.6041504500963657; P = 3.552903116536988; x0 = [math.pi - math.atan(math.sin(c0)), 0., c0]
q = solve_ivp(lambda t, y: np.append(v.flow_float(y[:3])[0], math.sqrt(max(v.flow_float(y[:3])[1], 0))), (0, P / 4), x0 + [0.], rtol=1e-12, atol=1e-13); g = 4 * q.y[3, -1]
print("floating point (int_0^P gamma)^2 = %.6f, (int_0^2P gamma)^2 = %.6f" % (g * g, 4 * g * g))
