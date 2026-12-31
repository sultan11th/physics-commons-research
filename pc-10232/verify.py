#!/usr/bin/env python3
"""Checks for: the Bedford-Smillie map to the exterior solenoid has covering degree one.

The theorem is proved in proof.md. This program does not prove it. It tests each ingredient on
instances (exactly where stated, in floating point elsewhere). Needs mpmath.
Usage: python3 -I verify.py
"""
import cmath, math, random, sys
from multiprocessing import Pool
from fractions import Fraction as Fr
from math import gcd
import mpmath as mp

random.seed(20261231)
OK = {}

# ---------- maps: list of factors (coeffs c_0..c_{d-1} of a monic p, a), applied in list order ----------
def G(re, im=0):
    return (Fr(re), Fr(im))

MAPS = {
    "A: y^2 - 1/10 x":                 [([G(0), G(0)], G('1/10'))],
    "B: y^2 - 1.17 - 0.3 x":           [([G('-117/100'), G(0)], G('3/10'))],
    "C: y^2 - 3 - (0.4+0.5i) x":       [([G(-3), G(0)], G('2/5', '1/2'))],
    "D: y^3 + (1-i) y + 2 - 0.7 x":    [([G(2), G(1, -1), G(0)], G('7/10'))],
    "E: (y^2 - 2 - 0.5 x) then (y^3 + i - 0.9 x)":
        [([G(-2), G(0)], G('1/2')), ([G(0, 1), G(0), G(0)], G('9/10'))],
    "F: y^2 + 2i - x (volume preserving)": [([G(0, 2), G(0)], G(1))],
}

def deg(f):
    d = 1
    for c, a in f:
        d *= len(c)
    return d

# ---------- exact Gaussian rational arithmetic ----------
def add(u, v): return (u[0] + v[0], u[1] + v[1])
def sub(u, v): return (u[0] - v[0], u[1] - v[1])
def mul(u, v): return (u[0]*v[0] - u[1]*v[1], u[0]*v[1] + u[1]*v[0])
def ab2(u): return u[0]*u[0] + u[1]*u[1]
def div(u, v):
    n = ab2(v)
    w = mul(u, (v[0], -v[1]))
    return (w[0]/n, w[1]/n)
def ub(u): return abs(u[0]) + abs(u[1])            # upper bound of the modulus

def peval(c, y):
    r = G(1)
    for co in reversed(c):
        r = add(mul(r, y), co)
    return r
def step(fac, q):
    c, a = fac
    return (q[1], sub(peval(c, q[1]), mul(a, q[0])))
def back(fac, q):
    c, a = fac
    return (div(sub(peval(c, q[0]), q[1]), a), q[0])

def radius_ok(f, R):
    """Exact sufficient condition for the inequalities (1) and (2) of proof.md for all |t| >= R >= 1."""
    if R < 1:
        return False
    for c, a in f:
        d = len(c)
        low = 1 - sum(ub(c[i]) * R**(i - d) for i in range(d))      # |p(t)| >= low |t|^d, low increasing in |t|
        if low <= 0 or R**(d - 1) * low < 3 + 2*ub(a):
            return False
        if sum(ub(c[i]) * R**(i - d) for i in range(d)) + ub(a) * R**(1 - d) > Fr(1, 2):
            return False
    return True

def radius(f):
    R = Fr(1)
    while not radius_ok(f, R):
        R += Fr(1, 4)
    return R + Fr(1, 7)      # any larger R is fine too

def rnd(R):
    return (Fr(random.randint(-10**4, 10**4), 10**4) * R, Fr(random.randint(-10**4, 10**4), 10**4) * R)

def inV(q, R): return ab2(q[0]) <= R*R and ab2(q[1]) <= R*R
def inVm(q, R): return ab2(q[1]) >= R*R and ab2(q[1]) >= ab2(q[0])
def inVp(q, R): return ab2(q[0]) >= R*R and ab2(q[0]) >= ab2(q[1])

def filtration_violations(f, R, trials):
    bad = 0
    for _ in range(trials):
        s = random.choice([Fr(1), Fr(2), Fr(5)])
        q = (rnd(s*R), rnd(s*R))
        for fac in f:
            u, b = step(fac, q), back(fac, q)
            if inVm(q, R) and not (inVm(u, R) and ab2(u[1]) >= 4*ab2(q[1])): bad += 1
            if inV(q, R) and not (inV(u, R) or inVm(u, R)): bad += 1
            if inVp(q, R) and not (inVp(b, R) and ab2(b[0]) >= 4*ab2(q[0])): bad += 1
            if inV(q, R) and not (inV(b, R) or inVp(b, R)): bad += 1
    return bad

# ---------- floating point: P_n, its derivative, log phi ----------
def cf(f):
    return [([complex(float(z[0]), float(z[1])) for z in c], complex(float(a[0]), float(a[1]))) for c, a in f]

def pf(c, y):
    r, dr = 1.0 + 0j, 0j
    for co in reversed(c):
        dr = dr*y + r
        r = r*y + co
    return r, dr

def orbit(fc, t, n):
    x, y, dx, dy = 0j, t, 0j, 1 + 0j
    orb = [(x, y)]
    for _ in range(n):
        for c, a in fc:
            v, dv = pf(c, y)
            x, y, dx, dy = y, v - a*x, dy, dv*dy - a*dx
        orb.append((x, y))
    return orb, y, dy

def log_phi_over_y(fc, x, y):
    """g = log(phi/y) on V^-, the absolutely convergent series of proof.md, Lemma 2."""
    g, w = 0j, 1.0
    for _ in range(60):
        for c, a in fc:
            d = len(c)
            y1 = pf(c, y)[0] - a*x
            w /= d
            g += w * cmath.log(y1 / y**d)
            x, y = y, y1
        if abs(y) > 1e25:
            break
    return g

def follow(fc, n, roots, L0, L1):
    """Continue all solutions of log P_n(t) = L from L0 to L1 along a segment."""
    s, h = 0.0, 1e-3
    while s < 1:
        h = min(h, 1 - s)
        target = cmath.exp(L0 + (L1 - L0)*(s + h))
        sep = min(abs(u - v) for i, u in enumerate(roots) for v in roots[:i])
        new, good = [], True
        for t in roots:
            u = t
            for _ in range(8):
                _, P, dP = orbit(fc, u, n)
                e = (P - target)/dP if dP != 0 else 1.0
                u -= e
                if abs(e) < 1e-13*max(1, abs(u)): break
            else:
                good = False
            if abs(u - t) > 0.15*sep: good = False
            if not good: break
            new.append(u)
        if good:
            roots, s, h = new, s + h, h*1.6
        else:
            h /= 2
            if h < 1e-12: raise RuntimeError("path too close to a critical value")
    return roots

def components(f, n, R):
    """Closed curves of {|P_n| = R}: list of (winding of y, winding of phi), with orbit checks."""
    fc, N, R = cf(f), deg(f)**n, float(R)
    th0 = 0.3712
    big = N*math.log(12*R)
    roots = [12*R*cmath.exp(1j*(th0 + 2*math.pi*j)/N) for j in range(N)]
    # first correct the start values
    for i in range(N):
        for _ in range(60):
            _, P, dP = orbit(fc, roots[i], n)
            roots[i] -= (P - cmath.exp(big + 1j*th0))/dP
    roots = follow(fc, n, roots, big + 1j*th0, math.log(R) + 1j*th0)
    M, cur, start = 240, roots, roots
    phase, worst, inside = [0.0]*N, 0.0, True
    def val(t):
        orb, _, _ = orbit(fc, t, n)
        return orb, orb[-1][1]*cmath.exp(log_phi_over_y(fc, *orb[-1]))
    old = [val(t)[1] for t in cur]
    for j in range(M):
        cur = follow(fc, n, cur, math.log(R) + 1j*(th0 + 2*math.pi*j/M), math.log(R) + 1j*(th0 + 2*math.pi*(j + 1)/M))
        for i, t in enumerate(cur):
            orb, v = val(t)
            inside &= all(abs(x) <= R*(1 + 1e-9) and abs(y) <= R*(1 + 1e-9) for x, y in orb)
            inc = cmath.phase(v/old[i])
            worst = max(worst, abs(inc))
            phase[i] += inc
            old[i] = v
    perm = [min(range(N), key=lambda k: abs(start[k] - t)) for t in cur]
    assert sorted(perm) == list(range(N))
    seen, out = set(), []
    for i in range(N):
        if i in seen: continue
        j, ln, ph = i, 0, 0.0
        while j not in seen:
            seen.add(j); ln += 1; ph += phase[j]; j = perm[j]
        out.append((ln, ph/(2*math.pi)))
    return out, inside, worst

def crit_inside(f, n, R):
    """Number of critical points of P_n with |P_n| < R, from the expanded polynomial at 80 digits."""
    mp.mp.dps = 80
    def pm(u, v):
        r = [mp.mpc(0)]*(len(u) + len(v) - 1)
        for i, a in enumerate(u):
            for j, b in enumerate(v): r[i + j] += a*b
        return r
    def cz(z): return mp.mpc(mp.mpf(z[0].numerator)/z[0].denominator, mp.mpf(z[1].numerator)/z[1].denominator)
    x, y = [mp.mpc(0)], [mp.mpc(0), mp.mpc(1)]
    for _ in range(n):
        for c, a in f:
            r = [mp.mpc(1)]
            for co in reversed(c):
                r = pm(r, y); r[0] += cz(co)
            for i, v in enumerate(x): r[i] -= cz(a)*v
            x, y = y, r
    N = len(y) - 1
    dcoef = [i*y[i] for i in range(N, 0, -1)]
    rts = mp.polyroots(dcoef, maxsteps=500, extraprec=400)
    return N, sum(1 for r in rts if abs(mp.polyval(y[::-1], r)) < mp.mpf(R.numerator)/R.denominator)

# ================= CLAIM 1 (arithmetic end of the proof) =================
bad = [(d, k) for d in range(2, 61) for k in range(1, 400) if gcd(k, d) == 1 and k > 1 and pow(d, 40, k) == 0]
ctl = [(d, k) for d in range(2, 61) for k in range(2, 400) if pow(d, 40, k) == 0]     # coprimality dropped
c1 = not bad and len(ctl) > 0

# ================= CLAIM 2 (root lemma, finite models, exact) =================
def model(d, n, perm_shift, k):
    """Return map on classes (i mod d^n, sheet): i -> i+1, sheet moves by perm_shift when i wraps."""
    D = d**n
    cyc, seen = [], set()
    for st in range(D*k):
        if st in seen: continue
        ln, cur = 0, st
        while cur not in seen:
            seen.add(cur); ln += 1
            i, s = cur % D, cur // D
            cur = (i + 1) + D*s if i + 1 < D else D*((perm_shift[s]))
        cyc.append(ln)
    return cyc
c2 = True
n_conn = n_disc = 0
for _ in range(400):
    d, n, k = random.choice([2, 3, 4, 6]), random.randint(0, 3), random.randint(1, 7)
    p = list(range(k)); random.shuffle(p)
    cyc = model(d, n, p, k)
    if len(cyc) == 1:                    # connected: one cycle of length k d^n, so theta^(k d^n) = phi/|phi|
        n_conn += 1; c2 &= cyc[0] == k*d**n
    else:                                # disconnected covers give no k-th root (control)
        n_disc += 1; c2 &= any(l % (k*d**n) for l in cyc)
c2 &= n_conn > 20 and n_disc > 20

# ================= CLAIM 3 (filtration, exact) =================
c3 = True
RAD = {}
for name, f in MAPS.items():
    R = radius(f); RAD[name] = R
    v = filtration_violations(f, R, 400)
    print(f"  map {name}: R = {R}, exact filtration violations {v}")
    c3 &= radius_ok(f, R) and v == 0
v = filtration_violations(MAPS["C: y^2 - 3 - (0.4+0.5i) x"], Fr(1), 400)
print(f"  negative control, R = 1 for map C: {v} violations (must be > 0)")
c3 &= v > 0

# ================= CLAIM 4 (winding numbers, floating point) =================
def job4(arg):
    name, n = arg
    f = MAPS[name]; d = deg(f)
    comp, inside, worst = components(f, n, RAD[name])
    N, cr = crit_inside(f, n, RAD[name])
    ly, lp = [c[0] for c in comp], [c[1] for c in comp]
    good = (inside and worst < 1.5 and sum(ly) == N == d**n and len(comp) == N - cr
            and all(abs(a - b) < 1e-6 for a, b in zip(ly, lp)))
    good &= not [k for k in range(2, 30) if gcd(k, d) == 1 and all(l % k == 0 for l in ly)]
    line = f"  map {name[:1]}, n={n}: curves {len(comp)}, windings {sorted(ly)}, sum {sum(ly)}, components by critical points {N - cr}, ok={good}"
    return good, len(comp) > 1, line
JOBS = [(name, n) for name, f in MAPS.items()
        for n in ([1, 2, 3, 4] if deg(f) == 2 else [1, 2, 3] if deg(f) == 3 else [1, 2])]
with Pool(6) as pool:                    # plain speed-up, the jobs are independent
    RES = pool.map(job4, JOBS, chunksize=1)
c4 = all(r[0] for r in RES)
multi = sum(r[1] for r in RES)
for r in RES: print(r[2])
c4 &= multi > 0
# negative control: a closed curve winding 3 times (not of the form {|P_n|=R}) does admit a cube root for d = 2
ctl4 = [k for k in range(2, 30) if gcd(k, 2) == 1 and all(l % k == 0 for l in [3])]
print("  negative control, winding list [3], d=2: possible k =", ctl4, "(must be non-empty)")
c4 &= ctl4 == [3]

# ================= CLAIM 5 (direct test of injectivity on a leaf, floating point) =================
def leaf_test(c, a, nmax, rho=0.5, steps=160):
    """h=(y, y^2+c-a x). Follow {phi = exp(rho + i theta)} in the unstable leaf of a fixed saddle.
    chi = first return. Returns |chi^(2^n)(p) - p| for n = 0..nmax."""
    disc = cmath.sqrt((1 + a)**2 - 4*c)
    best = None
    for s in (1, -1):
        y = ((1 + a) + s*disc)/2
        for r in (1, -1):
            l = y + r*cmath.sqrt(y*y - a)
            if best is None or abs(l) > abs(best[1]): best = (y, l)
    y0, lam = best
    def psi(s):
        N = max(0, math.ceil(math.log(max(abs(s), 1e-30)*1e8)/math.log(abs(lam))))
        e = s/lam**N
        x, y, dx, dy = y0 + e, y0 + lam*e, 1/lam**N, lam/lam**N
        for _ in range(N):
            x, y, dx, dy = y, y*y + c - a*x, dy, 2*y*dy - a*dx
        return x, y, dx, dy
    def F(s, Lwant):
        """log phi at psi(s), branch nearest to Lwant, and its derivative."""
        x, y, dx, dy = psi(s)
        pt = (x, y)
        m = 0
        while abs(y) < 1e6 or abs(y) < abs(x):
            x, y, dx, dy = y, y*y + c - a*x, dy, 2*y*dy - a*dx
            m += 1
            if m > 60: raise RuntimeError("point does not escape")
        L = (cmath.log(y) + cmath.log((y*y + c - a*x)/(y*y))/2)
        q = 2*math.pi
        L += 1j*q*round((Lwant.imag*2**m - L.imag)/q)
        return L/2**m, dy/y/2**m, pt
    # start: far out on a ray of the leaf, then go down to level rho
    s = None
    for tr in range(400):
        z = cmath.rect(1.0, 0.0157*tr)
        try:
            L, dL, pt = F(z, 0j)
        except RuntimeError:
            continue
        s = z; break
    cur = L
    def move(s, cur, tgt):
        k = max(1, math.ceil(abs(tgt - cur)/(2*math.pi/steps)))
        for i in range(1, k + 1):
            w = cur + (tgt - cur)*i/k
            for _ in range(30):
                L, dL, pt = F(s, w)
                e = (L - w)/dL
                s -= e
                if abs(e) < 1e-12*abs(s): break
        return s, tgt, pt
    s, cur, p0 = move(s, cur, complex(rho, cur.imag))
    base, res = cur, []
    for n in range(nmax + 1):
        s, cur, pt = move(s, cur, base + 2j*math.pi*2**n)
        res.append(math.hypot(abs(pt[0] - p0[0]), abs(pt[1] - p0[1])))
    return res
def job5(ca):
    r = leaf_test(complex(ca[0]), complex(ca[1]), 8)
    # degree one: the returns chi^(2^n)(p) approach p (rounding stops the decrease near 1e-4)
    return r, r[8] < 1e-2*r[0] and r[0] > 0.1
LEAF = [(0, 0.1), (-1, 0.1), (-1.17, 0.3), (-0.12 + 0.74j, 0.05), (0.1, -0.3)]
with Pool(5) as pool:
    RES5 = pool.map(job5, LEAF, chunksize=1)
c5 = all(g for r, g in RES5)
for (c, a), (r, g) in zip(LEAF, RES5):
    print(f"  c={c}, a={a}: |chi^(2^n)p - p| for n=0..8: " + " ".join(f"{v:.1e}" for v in r), f"ok={g}")
# negative control: the first return itself (n = 0) must not satisfy the closeness test
c5 &= not any(r[0] < 1e-2 for r, g in RES5)

print("CLAIM 1:", "PASS" if c1 else "FAIL", "- tested: no k > 1 prime to d divides a power of d (d <= 60, k < 400), and dropping coprimality breaks this. The theorem k = 1 rests on proof.md")
print("CLAIM 2:", "PASS" if c2 else "FAIL", f"- tested: finite models of the return map ({n_conn} connected, {n_disc} disconnected). The root lemma rests on proof.md")
print("CLAIM 3:", "PASS" if c3 else "FAIL", "- tested in exact arithmetic: explicit R and the filtration at random points of six maps. The general statement rests on proof.md")
print("CLAIM 4:", "PASS" if c4 else "FAIL", "- tested in floating point: total winding d^n of y and of phi on {|P_n| = R}, orbits inside V, curve count by critical points. The general statement rests on proof.md")
print("CLAIM 5:", "PASS" if c5 else "FAIL", "- numerical illustration only: chi^(2^n)(p) returns to p on five quadratic maps, as degree one requires")
sys.exit(0 if all([c1, c2, c3, c4, c5]) else 1)
