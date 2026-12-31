"""Checks for the proof of D_N >= c sqrt(log N / N) (point-mass lenses).

The theorem itself is proved in proof.md. It is not a numerical statement and this program does not
prove it. The program tests the identities and elementary inequalities on which the proof is built.
Exact rational arithmetic is used where the statement is algebraic, 40-digit arithmetic for the
differential identities, and floating point for the wall experiment (labelled as an experiment).
Run: python3 -I verify.py          (all claims, under a minute on one core)
     python3 -I verify.py 2 3      (only the listed claims, so parts can run side by side)
"""
import random, sys
from fractions import Fraction as Q
import mpmath as mp
import numpy as np

mp.mp.dps = 40
rng = random.Random(20261231)
results = {}

def report(n, ok, text):
    results[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)

def rat():
    return Q(rng.randint(-999, 999), rng.randint(1, 999))

# ---------------------------------------------------------------- helpers
class Lens:
    def __init__(self, n):
        self.a = [mp.mpc(rng.uniform(-1.5, 1.5), rng.uniform(-1.5, 1.5)) for _ in range(n)]
        w = [mp.mpf(rng.uniform(0.05, 1)) for _ in range(n)]
        t = mp.fsum(w)
        self.m = [x / t for x in w]
    def G(self, z): return mp.fsum(m / (z - a) for m, a in zip(self.m, self.a))
    def g(self, z): return mp.fsum(m / (z - a) ** 2 for m, a in zip(self.m, self.a))
    def F(self, z): return z - mp.conj(self.G(z))
    def tau(self, y, z):
        return abs(z) ** 2 / 2 - mp.fsum(m * mp.log(abs(z - a)) for m, a in zip(self.m, self.a)) - mp.re(mp.conj(y) * z)
    def far(self, z): return min(abs(z - a) for a in self.a) > 0.05

def pt(): return mp.mpc(rng.uniform(-2, 2), rng.uniform(-2, 2))
def dbar(f, z, h=mp.mpf(10) ** -10):
    return ((f(z + h) - f(z - h)) + 1j * (f(z + 1j * h) - f(z - 1j * h))) / (4 * h)
def d(f, z, h=mp.mpf(10) ** -10):
    return ((f(z + h) - f(z - h)) - 1j * (f(z + 1j * h) - f(z - 1j * h))) / (4 * h)
def lap4(f, z, h=mp.mpf(10) ** -8):      # d dbar f
    return (f(z + h) + f(z - h) + f(z + 1j * h) + f(z - 1j * h) - 4 * f(z)) / (4 * h * h)
def U(c, s, w):
    w = w - c
    return w if abs(w) < s else s * s / mp.conj(w)
def Us(c, s, w):
    w = w - c
    return mp.mpf(0) if abs(w) < s else -s * s / mp.conj(w) ** 2

# ---------------------------------------------------------------- claim 1
def claim1():
    # Exponent bookkeeping of the theorem with alpha = 1/16 (exact). The analytic part rests on proof.md.
    def exponents(al):
        loss_over_r2 = -4 * al + 2 * al          # local loss divided by the smallest r^2, must be < 0
        bad = 4 * al - Q(1, 2)                   # sum of e^2 over bad triples, must be < 0
        stars = 3 * al - al                      # k_i >= N^{3 al} against N^{al} surplus terms, must be > 0
        return loss_over_r2 < 0 and bad < 0 and stars > 0
    growth = 4 * mp.pi - 3 * mp.pi - mp.mpf(1) / 100 > 3      # T = 2 in Proposition 10
    ok1 = exponents(Q(1, 16)) and growth and not exponents(Q(1, 7))
    report(1, ok1, "exponent and growth bookkeeping of the theorem (alpha=1/16 works, control alpha=1/7 fails). "
           "The theorem itself rests on the written proof")

# ---------------------------------------------------------------- claim 2
def claim2():
    # (3.1) as an exact identity, the split of losses, and Lemma 1 at computed global minima.
    ok, ctrl = True, 0
    for _ in range(3000):
        k1, k2, w, z, de = [(rat(), rat()) for _ in range(5)]
        dot = lambda u, v: u[0] * v[0] + u[1] * v[1]
        sub = lambda u, v: (u[0] - v[0], u[1] - v[1])
        kap = rat()
        tau = kap + dot(sub(w, k1), sub(w, k1)) / 2
        yy = (z[0] - k1[0] + de[0], z[1] - k1[1] + de[1])      # y' - y
        lhs = tau - dot(yy, sub(w, k2))
        e2 = dot(sub(k1, k2), sub(k1, k2)); b2 = dot(sub(w, k2), sub(w, k2))
        t3 = dot(sub(sub(w, z), de), sub(w, k2))
        ok &= lhs == kap + (e2 - b2) / 2 + t3
        ctrl += lhs == kap + (e2 + b2) / 2 + t3
        x = [abs(rat()) for _ in range(4)]
        ok &= sum(max(t - 2, 0) for t in x) <= max(sum(x) - 2, 0)
    ok &= ctrl < 30
    slack = []
    for trial in range(12):
        L = Lens(rng.randint(2, 7)); y = pt() / 2
        best = None
        for _ in range(12):
            z = pt()
            step = mp.mpf(1) / 4
            val = L.tau(y, z)
            for _ in range(400):
                gr = L.F(z) - y
                z2 = z - step * gr
                v2 = L.tau(y, z2) if min(abs(z2 - a) for a in L.a) > 0 else mp.inf
                if v2 < val: z, val, step = z2, v2, min(step * 1.5, mp.mpf(1))
                else: step /= 2
                if abs(gr) < mp.mpf(10) ** -12: break
            if best is None or val < best[0]: best = (val, z)
        k = best[1]
        for R in [mp.mpf(j) / 10 for j in range(1, 40)]:
            s = R * R / 2 - mp.fsum(m * mp.log(max(R / abs(a - k), 1)) for m, a in zip(L.m, L.a))
            slack.append(s)
            # circle mean formula: mean of tau - tau(k) over |w-k|=R by the trapezoid rule
        R = mp.mpf('0.37')
        if min(abs(abs(a - k) - R) for a in L.a) > 0.05:
            n = 400
            mean = mp.fsum(L.tau(y, k + R * mp.expjpi(mp.mpf(2 * i) / n)) for i in range(n)) / n - L.tau(y, k)
            form = R * R / 2 - mp.fsum(m * mp.log(max(R / abs(a - k), 1)) for m, a in zip(L.m, L.a))
            ok &= abs(mean - form) < mp.mpf(10) ** -8
    ok &= min(slack) > -mp.mpf(10) ** -15
    report(2, ok, f"identity (3.1) exact on 3000 random inputs (sign control fails), splitting of (mu-2)_+ exact, "
           f"Lemma 1 circle means nonnegative at {12} computed minima")

# ---------------------------------------------------------------- claim 3
def claim3():
    # dbar identities (3.2) and (3.6), injectivity of the four auxiliary functions, conformal step.
    ok, bad = True, 0
    chi = lambda t: mp.atan(3 * t) / mp.pi + mp.mpf(1) / 2
    chip = lambda t: 3 / (1 + 9 * t * t) / mp.pi
    cnt = 0
    while cnt < 150:
        L = Lens(rng.randint(2, 8)); z = pt(); c = pt(); s = mp.mpf(rng.uniform(0.1, 2)); p0 = pt() / 4
        if not L.far(z) or abs(abs(L.F(z) - c) - s) < 1e-3: continue
        cnt += 1
        gb = mp.conj(L.g(z)); f = L.F(z); one = 1 if abs(f - c) < s else 0
        lhs = dbar(lambda w: U(c, s, L.F(w)), z); rhs = one * gb + Us(c, s, f)
        ok &= abs(lhs - rhs) < mp.mpf(10) ** -10 * (1 + abs(gb)) ** 3
        # kappa hat has gradient h = F - w + p0
        kh = lambda w: L.tau(0, w) - abs(w) ** 2 / 2 + mp.re(mp.conj(p0) * w)
        h = f - z + p0
        lhs = dbar(lambda w: chi(kh(w)) * U(c, s, L.F(w)), z)
        rhs = chi(kh(z)) * rhs + chip(kh(z)) * h / 2 * U(c, s, f)
        wrong = rhs - chip(kh(z)) * h * U(c, s, f)
        tol = mp.mpf(10) ** -8 * (1 + abs(gb)) ** 3
        ok &= abs(lhs - rhs) < tol
        bad += abs(lhs - wrong) < tol
    ok &= bad == 0
    s = mp.mpf(1) / 8
    balls = [(0, s), (0, s / 2), (s / 2, s / 4), (-s / 2, s / 4)]
    vec = lambda w: [U(c, r, w) for c, r in balls]
    for _ in range(2000):                       # reflected points agree for one ball and are separated by the others
        w = pt() * mp.mpf(10) ** rng.uniform(-3, 1)
        w2 = s * s / mp.conj(w)
        if abs(abs(w) - s) < 1e-6: continue
        ok &= abs(U(0, s, w) - U(0, s, w2)) < 1e-30 and max(abs(a - b) for a, b in zip(vec(w), vec(w2))) > 1e-7
        ok &= abs(w * U(0, s, w)) <= s * s * (1 + mp.mpf(10) ** -30)
    # segment [-2,2]: xi(w) = 1/phi, |xi|<=1, residue gamma = 1 = diam/4
    def xi(w):
        r = mp.sqrt(w - 2) * mp.sqrt(w + 2)
        return (w - r) / 2
    ok &= all(abs(xi(pt() * 2)) <= 1 + mp.mpf(10) ** -30 for _ in range(300))
    n = 200
    res = mp.fsum(xi(5 * mp.expjpi(mp.mpf(2 * i) / n)) * 5 * mp.expjpi(mp.mpf(2 * i) / n) for i in range(n)) / n
    ok &= abs(res - 1) < mp.mpf(10) ** -25
    report(3, ok, "dbar identities (3.2) and (3.6) at 150 random points in 40 digits (wrong sign of the potential term fails), "
           "separation of reflected points, |zeta U|<=s^2, conformal residue diam/4 for a segment")

# ---------------------------------------------------------------- claim 4
def claim4():
    # Lemma 8: pointwise identity for d dbar Upsilon(F-y'') and the mass at a star, and the CS weights of Lemma 9.
    ok = True
    def Ups(w, s): return abs(w) ** 2 if abs(w) < s else s * s * (1 + mp.log(abs(w) ** 2 / s ** 2))
    cnt = 0
    while cnt < 150:
        L = Lens(rng.randint(2, 8)); z = pt(); y = pt(); s = mp.mpf(rng.uniform(0.1, 2))
        p = L.F(z) - y
        if not L.far(z) or abs(abs(p) - s) < 1e-2: continue
        cnt += 1
        g = L.g(z); one = 1 if abs(p) < s else 0
        Uzz = 0 if one else -s * s / p ** 2
        lhs = lap4(lambda w: Ups(L.F(w) - y, s), z)
        rhs = one * (1 + abs(g) ** 2) + 2 * mp.re(Uzz * mp.conj(g))
        ok &= abs(lhs - rhs) < mp.mpf(10) ** -8 * (1 + abs(g)) ** 6
    L = Lens(5); y = pt(); s = mp.mpf('0.3')       # mass at a star: flux of the gradient through a small circle
    eps = mp.mpf(10) ** -6; n = 64
    fl = mp.fsum(((Ups(L.F(L.a[0] + (eps * (1 + mp.mpf(10) ** -8)) * mp.expjpi(mp.mpf(2 * i) / n)) - y, s)
                 - Ups(L.F(L.a[0] + (eps * (1 - mp.mpf(10) ** -8)) * mp.expjpi(mp.mpf(2 * i) / n)) - y, s))
                 / (2 * eps * mp.mpf(10) ** -8)) for i in range(n)) * 2 * mp.pi * eps / n / 4
    ok &= abs(fl + mp.pi * s * s) < mp.mpf(10) ** -4
    for _ in range(2000):                         # Omega^2 <= 2 sum r^-2 for distinct dyadic (ratio 4) scales
        js = rng.sample(range(0, 40), rng.randint(1, 25))
        inv = [Q(4) ** j for j in js]
        ok &= sum(inv) ** 2 <= 2 * sum(t * t for t in inv)
    same = [Q(1)] * 5                             # control: equal scales violate the inequality
    ok &= not (sum(same) ** 2 <= 2 * sum(t * t for t in same))
    report(4, ok, "identity of Lemma 8 at 150 random points, mass -pi s^2 at a star, weights of Lemma 9 exact "
           "(control with equal scales fails)")

# ---------------------------------------------------------------- claim 5
def claim5():
    # Experiment, not part of the proof. Periodic wall: stars at the integers, F = w - conj(pi m cot(pi w)),
    # jump 2 pi m. Good disk at height h r. The gain is integrated in the lens plane on a grid over one period,
    # shifted by every star spacing that meets D(z, 5r), so every image in V is counted.
    def wall_gain(jump, r, h, nx=400, ny=1600, H=2.2):
        m = jump / (2 * np.pi)
        q = -np.conj(-1j * np.pi * m); z = 1j * h * r; s = r / 8
        x = (np.arange(nx) + .5) / nx - .5; y = ((np.arange(ny) + .5) / ny * 2 - 1) * H
        X, Y = np.meshgrid(x, y); w = (X + 1j * Y).ravel()
        g = np.abs(np.pi ** 2 * m / np.sin(np.pi * w) ** 2)
        inside = np.abs(w[g > 1].imag).max() < H - 0.1       # V lies inside the strip of the grid
        w, g = w[g > 1], g[g > 1]
        F = w - np.conj(np.pi * m / np.tan(np.pi * w)) - z - q
        keep = np.abs(F.imag) < s                             # a shift by n changes only the real part
        w, g, F = w[keep], g[keep], F[keep]
        total = 0.0
        for n in range(-int(5 * r) - 2, int(5 * r) + 3):
            total += g[(np.abs(F + n) < s) & (np.abs(w + n - z) < 5 * r)].sum()
        return total * (2 * H / (nx * ny)) / r ** 2, inside
    vals, ok = [], True
    for r in (4, 16, 64, 256):
        for h in (0.5, 1.0, 2.0):
            v, e = wall_gain(4096.0, float(r), h)
            coarse, _ = wall_gain(4096.0, float(r), h, 200, 800)
            vals.append(v); ok &= bool(e) and abs(v - coarse) < 0.002       # grid refinement changes little
    ok &= min(vals) > 0.02 and max(vals) < 0.08
    v_far, _ = wall_gain(4096.0, 16.0, 6.0)       # control: the wall is outside D(z,5r), no gain
    ok &= v_far == 0
    print("  wall gains / r^2:", " ".join(f"{v:.4f}" for v in vals))
    report(5, ok, "experiment (approximate, all images counted): next to a periodic wall the gain divided by r^2 lies in "
           "(0.02, 0.08) for r = 4,16,64,256 star spacings (control: zero when the wall is out of reach)")

want = [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5]     # optional: check only the listed claims
for n in want:
    rng.seed(20261231 + n)
    globals()[f"claim{n}"]()
print("ALL PASS" if all(results.values()) else "SOME CHECK FAILED")
sys.exit(0 if all(results.values()) else 1)
