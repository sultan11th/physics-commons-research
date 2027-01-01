#!/usr/bin/env python3
"""Checks for the nonexistence theorem for H^2 half-plane gSQG patches, 1/6 < alpha <= 1/4.

The theorem itself rests on the written proof (proof.md). This program checks
  CLAIM 1  the exponent conditions of the theorem, in exact rational arithmetic,
  CLAIM 2  the velocity formulas, the sign and the identity h_t = -dF/dx (against direct area integrals),
  CLAIM 3  the flux inequality (Lemma 5) with the explicit constants of the proof, on random profiles,
  CLAIM 4  the normal velocity bound (Lemma 3) with the explicit constants of the proof, on random profiles,
  CLAIM 5  the comparison step (Lemma 6), closed form and contradiction at an explicit r0.
  CLAIM 6  the exponent conditions of the general theorem for C^{1,gamma} boundaries, in exact rational arithmetic.
Each claim has a negative control which must fail. Claims 2 to 4 are floating point tests, not proofs.
Run: python3 -I verify.py
"""
import sys
from fractions import Fraction as Fr
import numpy as np
from scipy import integrate
import mpmath as mp

rng = np.random.default_rng(12240)
GX, GW = np.polynomial.legendre.leggauss(20)
RESULT = {}


def report(n, ok, text):
    RESULT[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)


# ---------------------------------------------------------------- quadrature
def mesh(lo, hi, centres, tiny):
    """Gauss nodes on [lo,hi], panels graded geometrically towards every centre (relative size 1e-11 off 0)."""
    pts = {lo, hi}
    for c in centres:
        if lo <= c <= hi:
            pts.add(c)
        d = max(tiny, 1e-11 * abs(c))
        while d < hi - lo:
            for p in (c - d, c + d):
                if lo < p < hi:
                    pts.add(p)
            d *= 1.7
    p = np.array(sorted(pts))
    a, b = p[:-1], p[1:]
    keep = b > a
    a, b = a[keep], b[keep]
    x = (0.5 * (a + b)[:, None] + 0.5 * (b - a)[:, None] * GX[None, :]).ravel()
    w = (0.5 * (b - a)[:, None] * GW[None, :]).ravel()
    return x, w


# ---------------------------------------------------------------- CLAIM 1
def exponents_ok(alpha, gamma):
    """Conditions used in the proof, and a nonempty range 1+gamma < b < 1/s."""
    s = 1 - 2 * alpha
    return (gamma >= 2 * alpha and gamma > alpha and gamma + s >= 1
            and 1 + gamma - 2 * alpha >= 1 and (1 + gamma) * s < 1)


def claim1():
    half = Fr(1, 2)
    # All conditions are affine in alpha for gamma = 1/2, so the endpoints decide:
    # gamma-2alpha >= 0 on (1/6,1/4] and 1-(1+gamma)s = 3alpha-1/2 > 0 exactly for alpha > 1/6.
    affine = (half - 2 * Fr(1, 4) == 0 and half - 2 * Fr(1, 6) > 0 and
              3 * Fr(1, 6) - half == 0 and 3 * Fr(1, 4) - half > 0)
    grid = all(exponents_ok(Fr(1, 6) + Fr(k, 12 * 400), half) for k in range(1, 401))
    neg = (not exponents_ok(Fr(1, 6), half)) and (not exponents_ok(Fr(1, 4) + Fr(1, 10**6), half)) \
        and (not exponents_ok(Fr(1, 10), half))
    report(1, affine and grid and neg,
           "exponent conditions hold exactly for 1/6 < alpha <= 1/4 (controls alpha=1/10, 1/6 and 1/4+1e-6 fail). "
           "The theorem rests on the written proof")


# ---------------------------------------------------------------- CLAIM 2
def claim2():
    """Patch {|x|^b < y < 1, |x| < 1}, strength 1, odd reflection. Area integrals against contour integrals."""
    worst = 0.0
    sign_ok = True
    for alpha, b in ((0.2, 1.6), (0.25, 1.75)):
        s = 1 - 2 * alpha
        H = lambda x: np.abs(x)**b
        dH = lambda x: b * np.abs(x)**(b - 1) * np.sign(x)

        def area(x, y):
            def K(yp, xp, comp):
                r2m = (x - xp)**2 + (y - yp)**2
                r2p = (x - xp)**2 + (y + yp)**2
                if comp == 1:
                    return -(y - yp) * r2m**(-1 - alpha) + (y + yp) * r2p**(-1 - alpha)
                return (x - xp) * (r2m**(-1 - alpha) - r2p**(-1 - alpha))
            out = []
            for comp in (1, 2):
                tot = 0.0
                for lo, hi in ((-1, 0), (0, x), (x, 1)):
                    if hi > lo:
                        v, _ = integrate.dblquad(K, lo, hi, lambda q: abs(q)**b, 1.0, args=(comp,),
                                                 epsabs=1e-7, epsrel=1e-7)
                        tot += v
                out.append(tot)
            return np.array(out)

        def contour(x, y):
            xp, w = mesh(-1.0, 1.0, (0.0, x), 1e-13)
            km = lambda h: ((x - xp)**2 + (y - h)**2)**(-alpha)
            kp = lambda h: ((x - xp)**2 + (y + h)**2)**(-alpha)
            g = H(xp)
            u1 = np.sum(w * (km(g) + kp(g) - km(1.0) - kp(1.0))) / (2 * alpha)
            u2 = np.sum(w * dH(xp) * (km(g) - kp(g))) / (2 * alpha)
            return np.array([u1, u2])

        for x, frac in ((0.3, 0.5), (0.45, 0.25), (0.0, 0.0)):
            y = frac * H(x)
            if x == 0.0:
                y = -0.0
                x, y = 0.2, 0.0      # a wall point
            worst = max(worst, float(np.max(np.abs(area(x, y) - contour(x, y)))))

        def F(x):
            h = H(x)
            yy, ww = mesh(0.0, h, (h,), 1e-9 * h)
            return float(np.sum(ww * np.array([contour(x, v)[0] for v in yy])))

        for x in (0.15, 0.35):
            e = 1e-3 * x
            dF = (8 * (F(x + e) - F(x - e)) - (F(x + 2 * e) - F(x - 2 * e))) / (12 * e)
            u = contour(x, H(x))
            worst = max(worst, abs(-dF - (u[1] - u[0] * dH(x))))
            sign_ok &= contour(0.0, 0.0)[0] > contour(x, H(x))[0]
    # control: the opposite sign of the contour formula must disagree
    neg = np.max(np.abs(area(0.3, 0.1) + contour(0.3, 0.1))) > 1e-2
    report(2, worst < 1e-7 and sign_ok and neg,
           "area integrals, contour formulas and h_t = -dF/dx agree, all differences below 1e-7, "
           "fluid on the interface lags the contact point (control with reversed sign disagrees)")


# ---------------------------------------------------------------- random profiles on [-4rho,4rho]
class Profile:
    """h(q+X) = sum of A_i |X|^{b_i} (1+e_i cos(w_i log|X|+f_i)), possibly flat on one side, possibly times a
    factor with a second exact zero at z. Every function below takes the coordinate X = x - q."""

    def __init__(self, rho, q, gamma):
        self.gamma = gamma
        self.rho, self.q = rho, q
        self.terms = []
        for _ in range(rng.integers(1, 4)):
            b = 1 + gamma + rng.choice([0.0, rng.uniform(0, 0.5)])
            side = rng.choice([0, 0, 1, -1])       # 0 both sides, otherwise flat on one side (segment contact)
            self.terms.append((rng.uniform(0.2, 1.0), b, rng.uniform(0, 0.9), rng.uniform(0.5, 4),
                               rng.uniform(0, 6.28), side))
        self.z = rng.uniform(0.02, 1.0) * rho * rng.choice([-1, 1]) if rng.random() < 0.5 else None
        self.scale = 1.0
        self.lo, self.hi = -4 * rho - q, 4 * rho - q      # the window in the coordinate X = x' - q
        g = np.concatenate([s * np.geomspace(1e-9 * rho, 6 * rho, 260) for s in (-1, 1)])
        if self.z is not None:
            g = np.concatenate([g, self.z + np.geomspace(1e-7 * rho, rho, 60), self.z - np.geomspace(1e-7 * rho, rho, 60)])
        g = np.unique(g[(g > self.lo) & (g < self.hi)])
        d = self.dh(g)
        D = np.abs(g[:, None] - g[None, :])
        np.fill_diagonal(D, 1)
        N = np.max(np.abs(d[:, None] - d[None, :]) / D**gamma)
        # normalise so that 7 N (6 rho)^gamma <= 1, with 5 percent room for the sampled Hoelder constant
        target = rng.uniform(0.3, 1.0) / (7 * (6 * rho)**gamma)
        self.scale = target / (1.05 * N)
        self.N = target

    def _raw(self, x):
        X = x
        r = np.abs(X)
        r = np.where(r == 0, 1e-300, r)
        h = np.zeros_like(r)
        dh = np.zeros_like(r)
        for A, b, e, w, f, side in self.terms:
            on = np.ones_like(r) if side == 0 else (np.sign(X) == side).astype(float)
            arg = w * np.log(r) + f
            h += on * A * r**b * (1 + e * np.cos(arg))
            dh += on * A * r**(b - 1) * (b * (1 + e * np.cos(arg)) - e * w * np.sin(arg)) * np.sign(X)
        if self.z is not None:                   # second exact zero at z
            v = np.abs(x - self.z)
            e, c = 1 + self.gamma, self.rho**(1 + self.gamma)
            m = v**e / (v**e + c)
            dm = e * v**self.gamma * c / (v**e + c)**2 * np.sign(x - self.z)
            h, dh = h * m, dh * m + h * dm
        return h, dh

    def h(self, x):
        return self.scale * self._raw(np.asarray(x, float))[0]

    def dh(self, x):
        return self.scale * self._raw(np.asarray(x, float))[1]


def u_loc(P, alpha, x, y):
    """Local velocity (strength 1) at the point (q+x, y)."""
    cs = [x, 0.0] + ([P.z] if P.z is not None else [])
    xp, w = mesh(P.lo, P.hi, cs, 1e-30)
    g, dg = P.h(xp), P.dh(xp)
    km = ((xp - x)**2 + (y - g)**2)**(-alpha)
    kp = ((xp - x)**2 + (y + g)**2)**(-alpha)
    return np.sum(w * (km + kp)) / (2 * alpha), np.sum(w * dg * (km - kp)) / (2 * alpha)


def flux_constants(alpha, gamma, N, rho):
    """c and L_loc of Lemma 5 (local part, no far field)."""
    s = 1 - 2 * alpha
    c0 = 2 * float(mp.quad(lambda t: t**(-2 * alpha) - (t * t + mp.mpf(1) / 4)**(-alpha), [0, 0.01, 0.1, 1]))
    L1 = 2 * (2 * rho)**(-2 * alpha)
    L2 = 12 * alpha * N**2 * (9 * rho)**(2 * gamma - 2 * alpha)
    L3 = (4 * alpha * (alpha + 1) * N**2 * 1.5**(2 + 2 * gamma) * 2**(3 + 2 * alpha)
          * 2 * (6 * rho)**(2 * gamma - 2 * alpha) / (2 * gamma - 2 * alpha))
    return c0 / (2 * alpha), (L1 + L2 + L3) / (2 * alpha)


def leading_regime():
    """40-digit test of Lemma 5 at tiny |x-q|, where c h^s is at least 5 times L|x-q|.
    Profile h(q+X) = S |X|^b (1 + e cos(w log|X| + f)), q = 0. Returns gap/(c h^s - L d) for several cases."""
    mp.mp.dps = 50
    gl = [(mp.mpf(0), mp.mpf(0))]
    n = 24
    nodes = []
    for k in range(n):
        z = mp.mpf(float(np.polynomial.legendre.leggauss(n)[0][k]))
        for _ in range(5):                                  # Newton at 50 digits
            p0, p1 = mp.mpf(1), z
            for j in range(2, n + 1):
                p0, p1 = p1, ((2 * j - 1) * z * p1 - (j - 1) * p0) / j
            dp = n * (z * p1 - p0) / (z * z - 1)
            z -= p1 / dp
        nodes.append((z, 2 / ((1 - z * z) * dp * dp)))
    gl = nodes
    out = []
    rho = mp.mpf(1) / 50
    for alpha, b, e, d in (('0.25', '1.5', '0', '1e-14'), ('0.25', '1.55', '0.3', '1e-17'), ('0.22', '1.5', '0.3', '1e-24'),
                           ('0.2', '1.5', '0', '1e-36')):
        al, b, e, d = mp.mpf(alpha), mp.mpf(b), mp.mpf(e), mp.mpf(d)
        s, w, f = 1 - 2 * al, mp.mpf(1), mp.mpf(1)
        shape = lambda X: abs(X)**b * (1 + e * mp.cos(w * mp.log(abs(X)) + f))
        # |h''| <= S K |X|^(b-2) gives the Hoelder constant 2 S K 2^(1/2) (4 rho)^(b-3/2)/ (b-1) as a safe upper bound
        K = b * (b - 1) + e * (b * (b - 1) + (2 * b - 1) * w + w * w)
        H1 = 2 * mp.sqrt(2) * K / (b - 1) * (4 * rho)**(b - mp.mpf(3) / 2)
        N = 1 / (7 * mp.sqrt(6 * rho))
        S = N / H1
        h = S * shape(d)
        y = h / 2
        pts = {-4 * rho, 4 * rho, mp.mpf(0), d}
        for c0 in (mp.mpf(0), d):
            st = d * mp.mpf(10)**-60
            while st < 8 * rho:
                pts |= {q for q in (c0 - st, c0 + st) if -4 * rho < q < 4 * rho}
                st *= 2
        pts = sorted(pts)
        gap = mp.mpf(0)
        for lo, hi in zip(pts[:-1], pts[1:]):
            if hi - lo < d * mp.mpf(10)**-45:
                continue
            m, r = (lo + hi) / 2, (hi - lo) / 2
            for z, wt in gl:
                X = m + r * z
                g = S * shape(X)
                gap += wt * r * (2 * (X * X + g * g)**(-al) - ((X - d)**2 + (y - g)**2)**(-al) - ((X - d)**2 + (y + g)**2)**(-al))
        gap /= 2 * al
        c, L = flux_constants(float(al), 0.5, float(N), float(rho))
        out.append((float(c * h**s / (L * d)), float(gap / (c * h**s - L * d))))
    return out


def claim3():
    worst = np.inf
    nconc = 0
    count = 0
    bad_control = 0
    controls = 0
    for alpha, gamma in ((1 / 6 + 1e-3, 0.5), (0.2, 0.5), (0.23, 0.5), (0.25, 0.5), (0.1, 0.2), (0.35, 0.8), (0.3, 1.0)):
        s = 1 - 2 * alpha
        for _ in range(60):
            rho = 10**rng.uniform(-3, -1)
            q = rng.uniform(-1, 1) * rho
            P = Profile(rho, q, gamma)
            c, L = flux_constants(alpha, gamma, P.N, rho)
            d = rng.choice([-1, 1]) * 10**rng.uniform(-7, 0) * rho
            x = d
            h = float(P.h(x))
            if not h > 1e-26:
                continue
            V = u_loc(P, alpha, 0.0, 0.0)[0]
            for fr in (0.0, 0.5, 0.97, 1.0):
                gap = V - u_loc(P, alpha, x, fr * h)[0]
                rhs = c * h**s - L * abs(d)
                worst = min(worst, (gap - rhs) / (c * h**s + L * abs(d)))
                count += 1
            # the two pointwise facts of the proof: p >= 0, and p >= f_x outside |x'-x| < 2d
            xp, _w = mesh(P.lo, P.hi, (x, 0.0), 1e-9 * rho)
            g = P.h(xp)
            r = np.abs(xp - x)
            y = rng.uniform(0, 1) * h
            p = 2 * r**(-2 * alpha) - (r**2 + (y - g)**2)**(-alpha) - (r**2 + (y + g)**2)**(-alpha)
            fx = 2 * (r**(-2 * alpha) - (r**2 + g**2)**(-alpha))
            out = r > 2 * abs(d)
            tol = 1e-12 * r**(-2 * alpha)
            nconc += int(np.sum(p < -tol)) + int(np.sum((p - fx)[out] < -tol[out]))
            # control: reversed orientation (strength -1) must violate the inequality at small d
            if abs(d) < 1e-5 * rho and h**s * c > 3 * L * abs(d):
                controls += 1
                bad_control += int(-(V - u_loc(P, alpha, x, 0.5 * h)[0]) < c * h**s - L * abs(d))
    lead = leading_regime()
    ok = worst > -1e-9 and nconc == 0 and controls > 0 and bad_control == controls
    ok &= all(a >= 5 and g >= 1 for a, g in lead)
    print("  Lemma 5 in the leading regime: (c h^s/(L d), gap/lower bound) = "
          + ", ".join(f"({np.floor(a * 10) / 10:.1f}, {np.floor(g * 1e3) / 1e3:.3f})" for a, g in lead))
    report(3, ok, f"flux inequality u1(q,0)-u1(x,y) >= c h^s - L|x-q| held in {count} random tests, smallest relative margin "
                  f"{np.floor(worst * 1e3) / 1e3:.3f} (reversed strength failed in {bad_control} of {controls} controls)")


def normal_constant(alpha, gamma, N, rho, h, p):
    """Right side of Lemma 3 before the last simplification, local part, written out term by term."""
    s = 1 - 2 * alpha
    R = 6 * rho

    def I(e):                       # int_h^R r^e dr
        return np.log(R / h) if abs(e + 1) < 1e-12 else (R**(e + 1) - h**(e + 1)) / (e + 1)
    near = (p * h**s / s + N * h**(gamma + s) / (gamma + s)) / alpha
    far = 4 * h * (p * h * I(-2 - 2 * alpha) + p * p * I(-1 - 2 * alpha) + 2 * p * N * I(gamma - 1 - 2 * alpha)
                   + N * h * I(gamma - 2 - 2 * alpha) + N * N * I(2 * gamma - 1 - 2 * alpha))
    return near + far


def N1(P):
    return max(1.0, P.N)


def claim4():
    top, top2, count = 0.0, 0.0, 0
    ctrl = 0.0
    for alpha, gamma in ((1 / 6 + 1e-3, 0.5), (0.2, 0.5), (0.25, 0.5), (0.1, 0.2), (0.35, 0.8), (0.3, 1.0)):
        s = 1 - 2 * alpha
        for _ in range(80):
            rho = 10**rng.uniform(-3, -1)
            q = rng.uniform(-1, 1) * rho
            P = Profile(rho, q, gamma)
            x = rng.choice([-1, 1]) * 10**rng.uniform(-7, 0) * rho
            h, p = float(P.h(x)), abs(float(P.dh(x)))
            if not (h > 1e-26 and h < rho):
                continue
            u2 = abs(u_loc(P, alpha, x, h)[1])
            mid = normal_constant(alpha, gamma, P.N, rho, h, p)
            C1 = max(1 / (alpha * s) + 4 / (1 + 2 * alpha) + 2 / alpha + 4 * N1(P) / (alpha * np.e),
                     N1(P) / alpha + 4 * N1(P) + 2 * N1(P)**2 / (gamma - alpha))
            top = max(top, u2 / mid)
            top2 = max(top2, mid / (C1 * (p * h**s + h)))
            count += 1
            # control: without the slope term, |u2| <= C h fails
            ctrl = max(ctrl, u2 / h)
    print(f"  Lemma 3: |u2|/(sum of the terms in the proof) <= {np.ceil(top * 1e3) / 1e3:.3f}, "
          f"(sum of terms)/(C1 (|p| h^s + h)) <= {np.ceil(top2 * 1e3) / 1e3:.3f}")
    report(4, top <= 1 and top2 <= 1 and ctrl > 1e3, f"normal velocity bound |u2| <= C1(|h_x| h^s + h) held in {count} random tests "
           "(control: |u2|/h exceeds 1000, so a bound by C h alone would be wrong)")


# ---------------------------------------------------------------- CLAIM 5
def claim5():
    mp.mp.dps = 50
    ok = True
    for _ in range(300):
        al = mp.mpf(1) / 6 + mp.mpf(rng.uniform(1e-3, 1)) / 12
        s = 1 - 2 * al
        c, B = mp.mpf(10)**rng.uniform(-3, 3), mp.mpf(10)**rng.uniform(-3, 6)
        low = -(s / (1 + s)) * (c * (1 + s))**(-1 / s) * B**(1 + 1 / s)
        hs = (B / (c * (1 + s)))**(1 / s)
        ok &= abs(c * hs**(1 + s) - B * hs - low) <= abs(low) * mp.mpf(10)**-40
        for _k in range(10):
            h = hs * mp.mpf(10)**rng.uniform(-3, 3)
            ok &= c * h**(1 + s) - B * h >= low * (1 + mp.mpf(10)**-40)

    def contradiction(al, b, c, L, t):
        """Is there r0 = 10^-k with r0^(b+1)/(b+1) > t K (r0/t + L r0)^(1+1/s)?"""
        s = 1 - 2 * al
        K = (s / (1 + s)) * (c * (1 + s))**(-1 / s)
        for k in range(1, 4001):
            r0 = mp.mpf(10)**-k
            if r0**(b + 1) / (b + 1) > t * K * (r0 / t + L * r0)**(1 + 1 / s):
                return k
        return None
    found = []
    for al in (mp.mpf('0.17'), mp.mpf('0.2'), mp.mpf('0.25')):
        b = (mp.mpf(3) / 2 + 1 / (1 - 2 * al)) / 2
        found.append(contradiction(al, b, mp.mpf(1), mp.mpf(1000), mp.mpf('1e-3')))
    neg = contradiction(mp.mpf('0.2'), mp.mpf('1.7'), mp.mpf(1), mp.mpf(1000), mp.mpf('1e-3'))   # b > 1/s = 5/3
    neg2 = contradiction(mp.mpf(1) / 6, mp.mpf('1.51'), mp.mpf(1), mp.mpf(1000), mp.mpf('1e-3'))
    ok &= all(f is not None for f in found) and neg is None and neg2 is None
    report(5, ok, f"closed form of the minimum confirmed at 50 digits, contradiction reached at r0 = 10^-k with k = {found} for "
                  "alpha = 0.17, 0.2, 0.25 and c=1, L=1000, t=0.001 (controls b > 1/s and alpha = 1/6 give none)")


# ---------------------------------------------------------------- CLAIM 6
def claim6():
    ok, n = True, 0
    for k in range(1, 200):
        al = Fr(k, 400)                                     # 0 < alpha < 1/2
        top = min(Fr(1), 2 * al / (1 - 2 * al))             # admissible: 2 alpha <= gamma <= 1, gamma < 2alpha/(1-2alpha)
        for j in range(0, 20):
            g = 2 * al + (top - 2 * al) * Fr(j, 20)
            ok &= exponents_ok(al, g)
            n += 1
        neg = not exponents_ok(al, 2 * al / (1 - 2 * al)) and not exponents_ok(al, 2 * al - Fr(1, 10**6))
        ok &= neg
    report(6, ok, f"exponent conditions of Theorem 2 hold exactly at {n} rational pairs with 2alpha <= gamma < min(1, 2alpha/(1-2alpha)) "
                  "(controls at gamma = 2alpha/(1-2alpha) and gamma < 2alpha fail). Theorem 2 and Corollary 3 rest on the written proof")


if __name__ == "__main__":
    claim1()
    claim2()
    claim3()
    claim4()
    claim5()
    claim6()
    good = len(RESULT) == 6 and all(RESULT.values())
    print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED")
    sys.exit(0 if good else 1)
