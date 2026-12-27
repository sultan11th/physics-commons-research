#!/usr/bin/env python3
"""Checks of the ingredients of the claims in README.md / proof.md. The theorems are proved in proof.md. This program does not prove them.
Run: python3 -I verify.py  (numpy, scipy, sympy, mpmath)."""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(v, "1")
import sys, time, random
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
import mpmath as mp
from mpmath import iv
from scipy.special import jv
from scipy.optimize import minimize_scalar

T0 = time.time()
results = {}
def note(s): print(f"  [{time.time()-T0:6.1f}s] {s}", flush=True)
def close(n, ok, text):
    results[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)

AP = 1.018792971647471          # |a_1'|, enclosed rigorously in claim 3
KAP = 2 ** (2 / 3) * AP
CSTAR = 35 / 24 * KAP

# ------------------------------------------------------------------ shared numerics: the explicit field
def nu_of(R):
    r = minimize_scalar(lambda m: -jv(m, R) ** 2, bounds=(R - 1.6 * R ** (1 / 3), R - 0.1 * R ** (1 / 3)),
                        method="bounded", options=dict(xatol=1e-10))
    return r.x, jv(r.x, R)

def legendre_window(lmin, lmax, z):
    """L2(dsigma)-normalised associated Legendre functions (no sign factor), degrees lmin..lmax, orders 0..lmax+1."""
    s = np.sqrt(1 - z * z); M = lmax + 1; ms = np.arange(M + 1); nt = len(z)
    lc = np.concatenate([[0], np.cumsum(.5 * np.log((2 * ms[1:] + 1) / (2 * ms[1:])))])
    Pmm = np.exp(lc[:, None] + ms[:, None] * np.log(s)); out = {}
    p0 = np.zeros((M + 1, nt)); p1 = np.zeros((M + 1, nt))
    for l in range(lmax + 1):
        new = np.zeros((M + 1, nt)); m = ms[:l]
        if l > 0:
            a = np.sqrt((4 * l * l - 1) / (l * l - m * m)); new[:l] = a[:, None] * z * p1[:l]
            if l > 1:
                b = np.sqrt((2 * l + 1) * ((l - 1) ** 2 - m * m) / ((2 * l - 3) * (l * l - m * m)))
                new[:l] -= b[:, None] * p0[:l]
        new[l] = Pmm[l]; p0, p1 = p1, new
        if l >= lmin: out[l] = new
    return out

def d_theta(l, Pl):
    ms = np.arange(Pl.shape[0])
    up = np.zeros_like(Pl); up[:-1] = Pl[1:]
    dn = np.zeros_like(Pl); dn[1:] = Pl[:-1]; dn[0] = -Pl[1]
    cm = np.sqrt(np.maximum((l + ms) * (l - ms + 1), 0)); cp = np.sqrt(np.maximum((l - ms) * (l + ms + 1), 0))
    return .5 * (cm[:, None] * dn - cp[:, None] * up)

def step(t):
    """C-infinity cutoff Theta: 0 for t <= 1, 1 for t >= 2."""
    u = np.clip(np.asarray(t, float) - 1, 1e-12, 1 - 1e-12)
    return 1 / (1 + np.exp(np.clip(1 / u - 1 / (1 - u), -700, 700)))

def chi(x, y, z, eps):
    """The smooth partition of Section 5 of proof.md."""
    rho = np.sqrt(y * y + z * z); s = np.sqrt(x * x + y * y)
    c1 = z * step(rho / eps); c2 = s * step(s / eps)
    near_x = rho <= .5; near_z = s <= .5
    chi1 = np.where(near_z, np.sign(z) * np.sqrt(np.maximum(1 - c2 ** 2, 0)), c1)
    chi2 = np.where(near_x, np.sqrt(np.maximum(1 - c1 ** 2, 0)), c2)
    return chi1, chi2

def field(R, sign=1, window=3.0, eps=None):
    """Coefficients of K and G, truncated to |l+1/2-nu| <= window R^(1/3).
    eps=None: corrected two-patch field without smoothing. Otherwise: the smoothed field of the proof of Theorem 1."""
    nu, J0 = nu_of(R); W = window * R ** (1 / 3)
    ls = np.arange(int(np.ceil(nu - W - .5)), int(np.floor(nu + W - .5)) + 1); lmax = int(ls[-1])
    nt = int(1.6 * lmax) + 20; nt += nt % 2; nph = 2 * (int(1.6 * lmax) + 20)
    z, wt = np.polynomial.legendre.leggauss(nt); s = np.sqrt(1 - z * z); ph = 2 * np.pi * np.arange(nph) / nph
    X = s[:, None] * np.cos(ph); Y = s[:, None] * np.sin(ph); Z = z[:, None] * np.ones(nph)
    rho = np.sqrt(Y * Y + Z * Z); S1 = np.arctan2(rho, X); th = np.arccos(z)[:, None]; h = R ** (-2 / 3)
    F = KAP * (Z * Z + 1.5 - .75 * Z * Z / rho ** 2)
    K = Z * (1 + h * F / 2) * np.exp(1j * nu * S1) / nu
    G = (s[:, None] * (1 + h * F / 2) * np.exp(1j * nu * th) + sign * 1.5 * KAP * h * Y / rho * np.exp(1j * nu * S1)) / nu
    if eps is not None:
        c1, c2 = chi(X, Y, Z, eps); K = c1 * np.exp(1j * nu * S1) / nu; G = c2 * np.exp(1j * nu * th) / nu
    P = legendre_window(ls[0], lmax, z); ms = np.arange(lmax + 2); coef = {}
    fK, fG = np.fft.fft(K, axis=1) / nph, np.fft.fft(G, axis=1) / nph; norm = 0.
    for l in ls:
        for sg in (1, -1):
            mm = ms if sg == 1 else ms[1:]
            for tag, f in (("K", fK), ("G", fG)):
                co = .5 * np.einsum("t,tm,mt->m", wt, f[:, (sg * mm) % nph], P[l][mm]); coef[tag, int(l), sg] = co
                norm += l * (l + 1) * np.sum(abs(co) ** 2)
    dist = np.minimum(rho, s[:, None])
    return dict(R=R, nu=nu, J0=J0, ls=ls, nph=nph, z=z, wt=wt, s=s, P=P, coef=coef, norm=norm, dist=dist)

def synth(P, dP, s, ms, coefs, sg, nph, acc, wr, wt_):
    mm = ms if sg == 1 else ms[1:]; idx = (sg * mm) % nph
    if wr is not None: acc[0][:, idx] += wr * (coefs[:, None] * P[mm]).T
    acc[1][:, idx] += wt_ * (coefs[:, None] * dP[mm]).T
    acc[2][:, idx] += wt_ * (1j * sg * mm * coefs)[None, :] * P[mm].T / s[:, None]

def shell(f):
    """Scaled pointwise deficit R^(2/3)(1 - |E|^2/((pi/2R)J_nu^2 |a|^2)) from the multipole output formula."""
    R, J0, nph, s = f["R"], f["J0"], f["nph"], f["s"]; nt = len(s)
    A = [np.zeros((nt, nph), complex) for _ in range(3)]; B = [None] + [np.zeros((nt, nph), complex) for _ in range(2)]
    ms = np.arange(int(f["ls"][-1]) + 2)
    for l in f["ls"]:
        l = int(l); j = jv(l + .5, R) / J0; dj = .5 * (jv(l - .5, R) - jv(l + 1.5, R)) / J0 + j / (2 * R)
        dP = d_theta(l, f["P"][l])
        for sg in (1, -1):
            synth(f["P"][l], dP, s, ms, f["coef"]["K", l, sg], sg, nph, A, l * (l + 1) * j / R, dj)
            synth(f["P"][l], dP, s, ms, f["coef"]["G", l, sg], sg, nph, B, None, j)
    ft = lambda a: np.fft.ifft(a, axis=1) * nph
    Er, Kt, Kp, Gt, Gp = ft(A[0]), ft(A[1]), ft(A[2]), ft(B[1]), ft(B[2])
    I = (abs(Er) ** 2 + abs(Kt + 1j * Gp) ** 2 + abs(Kp - 1j * Gt) ** 2) / f["norm"]
    return (1 - I) * R ** (2 / 3), .5 * np.sum(f["wt"] * (1 - I).mean(1)) * R ** (2 / 3)

def predicted(f, eps):
    """Scaled deficit of the smoothed field from Corollary 6, including the oscillating interference term."""
    nph, z, s = f["nph"], f["z"], f["s"]; ph = 2 * np.pi * np.arange(nph) / nph
    X = s[:, None] * np.cos(ph); Y = s[:, None] * np.sin(ph); Z = z[:, None] * np.ones(nph); rho = np.sqrt(Y * Y + Z * Z)
    S1 = np.arctan2(rho, X); al = np.arctan2(Z, Y); th = np.arccos(z)[:, None] * np.ones(nph); d = 1e-4
    g1 = lambda S: chi(np.cos(S), np.sin(S) * np.cos(al), np.sin(S) * np.sin(al), eps)[0]
    g2 = lambda t: chi(np.sin(t) * np.cos(ph), np.sin(t) * np.sin(ph), np.cos(t), eps)[1]
    def DD(g, S):                                  # D = d/dS + cot(S)/2 along the geodesics, central differences
        a, b, c = g(S - d), g(S), g(S + d); q = 1 / np.tan(S); p1 = (c - a) / (2 * d)
        return b, p1 + q * b / 2, (c - 2 * b + a) / d ** 2 + q * p1 + (q * q / 4 - (1 + q * q) / 2) * b
    c1, D1, DD1 = DD(g1, S1); c2, _, DD2 = DD(g2, th); Sph = Y / (s[:, None] * rho)
    return KAP * (c1 ** 2 - c1 * DD1 - c2 * DD2 - 2 * c2 * D1 * Sph * np.cos(f["nu"] * (S1 - th)))

def zonal_wave(R, nu, J0, amp, m, ang, parts):
    """Output profiles of the wave amp(S) e^{i nu S}/nu (times cos(alpha) if m=1) about its own axis, S = distance to the axis.
    Degrees with |l+1/2-nu| <= R^(1/3), as in the proof. Trapezoidal rule in S (amp vanishes near S = 0 and S = pi)."""
    n = int(2.2 * R) + 400; S = np.pi * np.arange(1, n) / n; sup = amp(S) != 0; S = S[sup]
    A = amp(S) * np.exp(1j * nu * S) / nu * np.sin(S) * np.pi / n / 2
    al = np.concatenate([S, ang]); x = np.cos(al); sn = np.sin(al); k = len(S)
    p0 = np.zeros(len(al)); p1 = np.sqrt(1.5) * sn if m else np.ones(len(al)); l = m
    lo, hi = int(np.ceil(nu - R ** (1 / 3) - .5)), int(np.floor(nu + R ** (1 / 3) - .5)); out = {q: np.zeros(len(ang), complex) for q in parts}
    while l < hi:
        l += 1
        g = np.sqrt((4 * l * l - 1) / (l * l - m * m)); b = np.sqrt((2 * l + 1) * ((l - 1) ** 2 - m * m) / ((2 * l - 3) * (l * l - m * m))) if l > m + 1 else 0.
        p0, p1 = p1, g * x * p1 - b * p0
        if l >= lo:
            c = np.dot(A, p1[:k]); P = p1[k:]; dP = (l * x[k:] * P - np.sqrt((2 * l + 1) * (l * l - m * m) / (2 * l - 1)) * p0[k:]) / sn[k:]
            j = jv(l + .5, R) / J0; dj = .5 * (jv(l - .5, R) - jv(l + 1.5, R)) / J0 + j / (2 * R)
            if m: out["r"] += c * l * (l + 1) / R * j * P; out["S"] += c * dj * dP; out["a"] -= c * dj * P / sn[k:]
            else: out["mag"] += -1j * c * j * dP
    return out

def smoothed(R, eps, n=6000, seed=1):
    """Electric wave with amplitude z Theta(rho/eps) and magnetic wave with amplitude s Theta(s/eps). Both are amplitude families
    of Corollary 6 (chi_1 near +-x and chi_2 near +-z of Section 5). Their squares sum to I0, which is 1 where rho, s >= 2 eps.
    Returns R^(2/3)(I0-I) and its prediction from Corollary 6 at random points, a fifth of them near +x."""
    nu, J0 = nu_of(R); r = np.random.default_rng(seed); v = r.normal(size=(3, n)); v /= np.sqrt((v ** 2).sum(0))
    q = r.normal(size=(3, n // 4)) * 1.5 * eps; q[0] = 1; q /= np.sqrt((q ** 2).sum(0)); v = np.concatenate([v, q], 1); x, y, z = v
    rho = np.sqrt(y * y + z * z); s = np.sqrt(x * x + y * y); S1 = np.arctan2(rho, x); th = np.arctan2(s, z); ca, sa = z / rho, y / rho   # alpha from +z
    amp = lambda S: np.sin(S) * step(np.sin(S) / eps)
    e = zonal_wave(R, nu, J0, amp, 1, S1, ("r", "S", "a")); g = zonal_wave(R, nu, J0, amp, 0, th, ("mag",))["mag"]
    Sh = np.array([-rho, x * sa, x * ca]); ah = np.array([0 * x, ca, -sa]); ph = np.array([-y / s, x / s, 0 * x])
    E = e["r"] * ca * v + e["S"] * ca * Sh + e["a"] * sa * ah + g * ph; I = (abs(E) ** 2).sum(0); d = 1e-4
    def DD(S):
        a, b, c = amp(S - d), amp(S), amp(S + d); q = 1 / np.tan(S); p1 = (c - a) / (2 * d)
        return b, p1 + q * b / 2, (c - 2 * b + a) / d ** 2 + q * p1 + (q * q / 4 - (1 + q * q) / 2) * b
    b1, D1, DD1 = (ca * w for w in DD(S1)); b2, _, DD2 = DD(th); I0 = b1 ** 2 + b2 ** 2; r23 = R ** (2 / 3)
    pred = KAP * (b1 ** 2 - b1 * DD1 - b2 * DD2 - 2 * b2 * D1 * (y / (s * rho)) * np.cos(nu * (S1 - th)))
    return (I0 - I) * r23, pred, rho < 2 * eps, abs(I0 - 1) < 1e-12

# ------------------------------------------------------------------ CLAIM 1
def claim1():
    ok = True
    # (a) contour inequality of Lemma 1, certified with intervals: g(u) = Re(sinh t - t) + u^3/12 <= 0, t = u e^{i pi/3}
    iv.dps = 30
    s3 = iv.sqrt(3); q = 4 * iv.pi ** 2 / 3        # u^2 <= q
    lead = -iv.mpf(1) / 6 + q / 240 + q ** 2 / 10080
    group = 1 - q / 220 - q ** 2 / 34320            # sign of the grouped higher terms
    a = lead.b < -mp.mpf(1) / 12 and group.a > 0
    n = 4000; worst = -1
    for i in range(400, n):                          # direct interval evaluation away from u = 0
        u = (2 * iv.pi / s3) * iv.mpf([i, i + 1]) / n
        e = (iv.exp(u / 2) - iv.exp(-u / 2)) / 2 * iv.cos(s3 * u / 2) - u / 2 + u ** 3 / 12
        worst = max(worst, float(e.b))
    a = a and worst < 0; ok &= a
    note(f"contour inequality Re(sinh t - t) <= -u^3/12: {a} (leading coefficient {float(lead.b):.4f} < -1/12, interval sweep max {worst:.2e})")
    # (b) global maximum over mu >= 1/2 lies in the transition window; scaled derivative bounds
    b = True; c = []
    for R in (50., 317.3, 2000.7, 30000.):
        nu, J0 = nu_of(R)
        mu = np.concatenate([np.linspace(.5, R - 3 * R ** (1 / 3), 20000), np.linspace(R + .1 * R ** (1 / 3), R + 9 * R ** (1 / 3), 2000)])
        b &= abs(jv(mu, R)).max() < .999 * abs(J0) and abs(nu - R) < 1.2 * R ** (1 / 3)
        h = .02 * R ** (1 / 3); x = np.linspace(-1, 1, 41) * R ** (1 / 3) + nu
        st = np.array([jv(x + k * h, R) for k in range(-3, 4)]); D = [st[3], (st[4] - st[2]) / (2 * h), (st[4] - 2 * st[3] + st[2]) / h ** 2,
             (st[5] - 2 * st[4] + 2 * st[2] - st[1]) / (2 * h ** 3), (st[5] - 4 * st[4] + 6 * st[3] - 4 * st[2] + st[1]) / h ** 4]
        dR = .5 * (jv(nu - 1, R) - jv(nu + 1, R))
        c.append([abs(D[k]).max() * R ** ((1 + k) / 3) for k in range(5)] + [abs(dR) * R ** (4 / 3), J0 * R ** (1 / 3)])
    c = np.array(c); b &= bool((c.max(0) / c.min(0) < 1.6).all()) and bool((c[:, -1] > .6).all()); ok &= b
    note(f"Bessel lemma, scaled sup of d^k_mu J (k=0..4), dJ/dR at nu, J_nu R^(1/3) at R=30000: {np.round(c[-1],3)} bounded in R: {b}")
    # (c) the explicit field: the scaled deficit does not grow, and tends to C* away from the exceptional points
    rows = []
    for R in (50., 100., 200., 280.5):
        f = field(R); d, mean = shell(f); far = f["dist"] > .3
        rows.append((R, mean, d.max(), d[far].max(), d[far].min(), (f["norm"] - 1) * R ** (2 / 3)))
        note("R=%.1f mean scaled deficit %.4f, grid max %.3f, grid max/min away from +-x and poles %.3f / %.3f, (|a|^2-1)R^(2/3)=%.4f" % rows[-1])
    r = np.array(rows)
    cc = (r[:, 2] < 7).all() and (r[:, 1] < CSTAR).all() and (np.diff(r[:, 1]) > 0).all() and abs(r[-1, 1] - CSTAR) < .2 \
        and abs(r[-1, 3] - CSTAR) < .45 and r[-1, 4] > 1.35 and (np.diff(r[:, 4]) > 0).all()
    ok &= cc
    # (d) smoothed waves, the kind the theorems use, against the expansion of Corollary 6 at large R
    S = {}
    for eps in (.25, .45):
        for R in (400., 1600., 6400., 25600.):
            d, q, near, flat = smoothed(R, eps); S[eps, R] = abs(d - q).max()
            note(f"smoothed waves eps={eps} R={R:.0f}: R^(2/3)(I0-I) in [{d.min():.2f}, {d.max():.2f}], Corollary 6 in [{q.min():.2f}, {q.max():.2f}], sup difference {S[eps, R]:.2f}, max near +-x {d[near].max():.2f}")
    v = [S[.45, R] for R in (400., 1600., 6400., 25600.)]; w = [S[.25, R] for R in (400., 1600., 6400., 25600.)]
    sm = all(a > b for a, b in zip(v, v[1:])) and all(a > b for a, b in zip(w, w[1:])) and v[-1] < 2.5
    wrong = abs(d + q).max() > 20; ok &= sm and wrong
    note(f"the difference from Corollary 6 decreases with R: {sm}; negative control (opposite sign of the h term) fails to match: {wrong}")
    f = field(100., sign=-1); d, _ = shell(f); neg = d[f["dist"] > .3].max() > 5
    note(f"negative control (wrong sign of the correction wave) is far from flat: {neg}"); ok &= neg
    close(1, ok, "ingredients of Theorem 1 pass (the theorem itself is proved in proof.md, not by this program)")

# ------------------------------------------------------------------ CLAIM 2
def claim2():
    """Output formula, input norm, transversality and darkness by direct plane-wave quadrature at R = 14 (no Bessel functions in the integral)."""
    R = 14.; f = field(R, window=2.0); ls = f["ls"]; ok = ls[0] >= 2
    lm = int(ls[-1]); n = 60; z, w = np.polynomial.legendre.leggauss(n); nph = 120; s = np.sqrt(1 - z * z); ph = 2 * np.pi * np.arange(nph) / nph
    def ang(z, s, nph, wk, wg, wr=None):
        """tangential vector sum wk grad K_l + wg L G_l (and radial part) on a grid, components r, th, ph"""
        P = legendre_window(ls[0], lm, z); ms = np.arange(lm + 2)
        A = [np.zeros((len(z), nph), complex) for _ in range(3)]; B = [None] + [np.zeros((len(z), nph), complex) for _ in range(2)]
        for i, l in enumerate(ls):
            l = int(l); dP = d_theta(l, P[l])
            for sg in (1, -1):
                synth(P[l], dP, s, ms, f["coef"]["K", l, sg], sg, nph, A, 0 if wr is None else wr[i], wk[i])
                synth(P[l], dP, s, ms, f["coef"]["G", l, sg], sg, nph, B, None, wg[i])
        A = [np.fft.ifft(a, axis=1) * nph for a in A]; B = [np.fft.ifft(b, axis=1) * nph for b in B[1:]]
        return A[0], A[1] + 1j * B[1], A[2] - 1j * B[0]
    def cart(vr, vt, vp, z, s, ph):
        c, d = np.cos(ph), np.sin(ph); z = z[:, None]; s = s[:, None]
        return np.array([vr * s * c + vt * z * c - vp * d, vr * s * d + vt * z * d + vp * c, vr * z - vt * s])
    phase = np.array([(-1j) ** int(l) for l in ls])
    a = cart(*ang(z, s, nph, 1j * phase, phase), z, s, ph)                       # a = L g + i grad h
    S = np.array([s[:, None] * np.cos(ph), s[:, None] * np.sin(ph), z[:, None] * np.ones(nph)]); W = .5 * w[:, None] / nph * np.ones(nph)
    trans = abs((S * a).sum(0)).max(); dark = abs((a * W).sum((1, 2))).max(); nrm = ((abs(a) ** 2).sum(0) * W).sum()
    zz = np.array([-.83, -.31, .02, .44, .9]); ss = np.sqrt(1 - zz ** 2); np2 = 2 * (lm + 3); p2 = 2 * np.pi * np.arange(np2) / np2
    jl = np.array([jv(l + .5, R) for l in ls]) * np.sqrt(np.pi / (2 * R))
    djl = np.array([.5 * (jv(l - .5, R) - jv(l + 1.5, R)) for l in ls]) * np.sqrt(np.pi / (2 * R)) - jl / (2 * R)
    E = cart(*ang(zz, ss, np2, djl + jl / R, jl, ls * (ls + 1) * jl / R), zz, ss, p2)
    O = np.array([ss[:, None] * np.cos(p2), ss[:, None] * np.sin(p2), zz[:, None] * np.ones(np2)])
    err = 0.
    for i in range(5):
        for k in range(0, np2, 5):
            e = np.exp(1j * R * np.tensordot(O[:, i, k], S, 1)); err = max(err, abs((a * e * W).sum((1, 2)) - E[:, i, k]).max())
    scale = abs(E).max(); same_norm = abs(nrm / f["norm"] - 1) < 1e-10
    # negative control: dropping the radial electric part must be visible
    E0 = cart(*ang(zz, ss, np2, djl + jl / R, jl), zz, ss, p2); neg = abs(E - E0).max() > .1 * scale
    ok = ok and same_norm and trans < 1e-12 and dark < 1e-13 and err < 1e-11 and neg
    note(f"degrees {ls[0]}..{ls[-1]}, max|s.a|={trans:.1e}, |int a|={dark:.1e}, norm error {abs(nrm/f['norm']-1):.1e}, "
         f"output formula error {err:.1e} (field scale {scale:.2f}), negative control {neg}")
    close(2, ok, "transversality, darkness, norm and output formula of Lemma 3 pass at R=14 (proved for all R in proof.md)")

# ------------------------------------------------------------------ CLAIM 3
def airy_prime_iv(x):
    """Ai'(x) for an interval x in [-1.1,-1], Maclaurin series with outward rounding and an explicit tail bound."""
    f = iv.mpf(0); g = iv.mpf(1); t = iv.mpf(1); u = x
    for k in range(1, 25):
        t = t * x * x * x / ((3 * k - 1) * (3 * k)); f = f + 3 * k * t / x           # derivative of the f-series
        u = u * x * x * x / ((3 * k) * (3 * k + 1)); g = g + (3 * k + 1) * u / x
    # every later term is at most 1/1000 of the one before (|x| <= 1.1, k >= 25), so twice the last term kept bounds the tail
    top = 2 * max(abs(3 * k * t / x).b, abs((3 * k + 1) * u / x).b); tail = iv.mpf([-1, 1]) * iv.mpf(top)
    c1 = 1 / (iv.mpf(3) ** (iv.mpf(2) / 3) * iv.mpf(GA[1])); c2 = 1 / (iv.mpf(3) ** (iv.mpf(1) / 3) * iv.mpf(GA[0]))
    return c1 * (f + tail) - c2 * (g + tail)
GA = None

def claim3():
    global GA
    ok = True; mp.mp.dps = 40; iv.dps = 30
    pad = mp.mpf(10) ** -28
    GA = [[mp.gamma(mp.mpf(1) / 3) - pad, mp.gamma(mp.mpf(1) / 3) + pad], [mp.gamma(mp.mpf(2) / 3) - pad, mp.gamma(mp.mpf(2) / 3) + pad]]
    lo, hi = iv.mpf("-1.0187929717"), iv.mpf("-1.0187929716")
    A, B = airy_prime_iv(lo), airy_prime_iv(hi); sgn = (A.a > 0 and B.b < 0) or (A.b < 0 and B.a > 0)
    test = all(abs(airy_prime_iv(iv.mpf(x)).mid - mp.airyai(mp.mpf(x), derivative=1)) < mp.mpf(10) ** -20 for x in ("-1.1", "-1.05", "-1"))
    C = iv.mpf(35) / 24 * iv.mpf(2) ** (iv.mpf(2) / 3) * iv.mpf(["1.0187929716", "1.0187929717"])
    ok &= sgn and test and C.a > mp.mpf("2.3584") and C.b < mp.mpf("2.3585")
    note(f"a_1' enclosed in [-1.0187929717,-1.0187929716]: {sgn}; C* in [{mp.nstr(mp.mpf(C.a),9)}, {mp.nstr(mp.mpf(C.b),9)}]")
    # exact integral, in units of kappa: chi1^2 + (D1 chi1)^2 + (D2 chi2)^2 with chi1 = cos th, chi2 = sin th
    t = sp.symbols("t", real=True); av = lambda e: sp.integrate(e, (t, -1, 1)) / 2
    val = av(t ** 2) + av(sp.Rational(9, 4) * t ** 2) + av(sp.Rational(9, 4) * t ** 2 / 2)   # last: axis x, z^2 averages to rho^2/2
    ok &= val == sp.Rational(35, 24); note(f"mean of F/kappa = {val}")
    # pointwise identities at random points, D_i by exact symbolic differentiation
    th, ph = sp.symbols("theta phi", real=True); x = sp.sin(th) * sp.cos(ph); y = sp.sin(th) * sp.sin(ph); z = sp.cos(th); rho = sp.sqrt(1 - x ** 2); S = sp.acos(x)
    grad = lambda f: (sp.diff(f, th), sp.diff(f, ph) / sp.sin(th))
    lap = lambda f: sp.diff(sp.sin(th) * sp.diff(f, th), th) / sp.sin(th) + sp.diff(f, ph, 2) / sp.sin(th) ** 2
    gS = grad(S); D1 = lambda f: sum(p * q for p, q in zip(gS, grad(f))) + lap(S) * f / 2
    D2 = lambda f: sp.diff(f, th) + sp.cot(th) * f / 2
    c = sp.Rational(3, 2) * y / rho
    ids = {"eikonal": gS[0] ** 2 + gS[1] ** 2 - 1, "D1 chi1": D1(z) - sp.Rational(3, 2) * x * z / rho, "D2 chi2": D2(sp.sin(th)) - sp.Rational(3, 2) * z,
           "F": z ** 2 - z * D1(D1(z)) - sp.sin(th) * D2(D2(sp.sin(th))) - (z ** 2 + sp.Rational(3, 2) - sp.Rational(3, 4) * z ** 2 / rho ** 2),
           "cancel": D1(z) * gS[1] + c * gS[0]}
    fn = {k: sp.lambdify((th, ph), v, "mpmath") for k, v in ids.items()}; rnd = random.Random(5)
    pts = [(mp.mpf(rnd.uniform(.2, 2.9)), mp.mpf(rnd.uniform(.1, 6.2))) for _ in range(40)]
    worst = {k: max(abs(g(*p)) for p in pts) for k, g in fn.items()}; i2 = all(v < mp.mpf(10) ** -25 for v in worst.values())
    bad = sp.lambdify((th, ph), D1(z) * gS[1] - c * gS[0], "mpmath"); neg = max(abs(bad(*p)) for p in pts) > .1
    ok &= i2 and neg; note(f"identities for D1, D2, F and the interference cancellation at 40 random points: {i2}; negative control {neg}")
    # the four multiplier expansions: Airy values against Bessel functions at large R
    R = 2.0e5; nu, J0 = nu_of(R); h = .05 * R ** (1 / 3); r23 = R ** (2 / 3)
    j2 = (jv(nu + h, R) - 2 * J0 + jv(nu - h, R)) / h ** 2 / J0 * r23
    dr = lambda m: .5 * (jv(m - 1, R) - jv(m + 1, R)); j3 = (dr(nu + h) - dr(nu - h)) / (2 * h) / J0 * r23; off = (1 - nu / R) * r23
    e = max(abs(j2 + KAP), abs(j3 - KAP), abs(off - KAP / 2)); ok &= e < .01
    note(f"multiplier limits at R=2e5: {j2:.4f}, {j3:.4f}, {off:.4f} against -kappa, kappa, kappa/2 with kappa={KAP:.4f}")
    close(3, ok, "ingredients of Theorem 2 pass, and (35/24) 2^(2/3) |a_1'| < 2.3585 is certified (the limsup bound is proved in proof.md)")

# ------------------------------------------------------------------ CLAIM 4
def gmul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def claim4():
    ok = True; x = sp.symbols("x")
    # (a) spin ladder and product chain, exact arithmetic on SO(3): G = sum of c (a.g e3)^l with a.a = 0
    I = sp.I; u = sp.symbols("u1:4"); v = sp.symbols("v1:4"); ub = sp.symbols("p1:4"); vb = sp.symbols("q1:4")
    def D(f, j):       # j=0: D1, j=1: D2
        r = 0
        for w in (u, v, ub, vb): r += sp.diff(f, w[2]) * w[j] - sp.diff(f, w[j]) * w[2]
        return sp.expand(r)
    eth = lambda f: sp.expand(D(f, 0) + I * D(f, 1)); bar = lambda f: sp.expand(D(f, 0) - I * D(f, 1))
    # rational rotation from the unit quaternion (1,2,2,0)/3
    a0, b0, c0, d0 = sp.Rational(1, 3), sp.Rational(2, 3), sp.Rational(2, 3), 0
    g = sp.Matrix([[a0**2+b0**2-c0**2-d0**2, 2*(b0*c0-a0*d0), 2*(b0*d0+a0*c0)], [2*(b0*c0+a0*d0), a0**2-b0**2+c0**2-d0**2, 2*(c0*d0-a0*b0)],
                   [2*(b0*d0-a0*c0), 2*(c0*d0+a0*b0), a0**2-b0**2-c0**2+d0**2]])
    va, vb_ = sp.Matrix([3, 4, 5 * I]), sp.Matrix([12, 5, 13 * I])
    sub = {}
    for w, wc, vec in ((u, ub, va), (v, vb, vb_)):
        for j in range(3):
            val = sp.expand((vec.T * g[:, j])[0]); sub[w[j]] = val; sub[wc[j]] = sp.conjugate(val)
    ev = lambda f: sp.expand(f.subs(sub)) if f != 0 else sp.Integer(0)
    good = g * g.T == sp.eye(3); neg = False
    for l in (4, 5):
        F = {0: u[2] ** l + (2 - I) * v[2] ** l}; Fb = {0: ub[2] ** l + (2 + I) * vb[2] ** l}; lam = l * (l + 1); c2 = lambda a: lam - a * (a + 1)
        for a in range(4):
            F[a + 1] = eth(F[a]); F[-a - 1] = -bar(F[-a]); Fb[a + 1] = bar(Fb[a]); Fb[-a - 1] = -eth(Fb[-a])   # Fb[a] = conj F[a]
        for a in range(1, 5):
            good &= ev(bar(F[a]) + c2(a - 1) * F[a - 1]) == 0 and ev(eth(F[-a]) - c2(-a) * F[1 - a]) == 0
        neg |= ev(bar(F[3]) + (c2(2) + 1) * F[2]) != 0
        for (a, b) in ((1, 1), (2, 0), (0, -2)):   # Leibniz rule for products of spin a and conj spin b
            good &= ev(eth(F[a] * Fb[b]) - eth(F[a]) * Fb[b] - F[a] * eth(Fb[b])) == 0
    ok &= bool(good) and bool(neg); note(f"spin ladder in exact arithmetic, l=4,5: {bool(good)}; negative control {bool(neg)}")
    cd = all((b * (b - 1) - a * (a + 1)) == ((L * (L + 1) - a * (a + 1)) - (L * (L + 1) - b * (b - 1))) for L in (9, 20) for a in range(-3, 4) for b in range(-3, 4)); ok &= cd
    # (b) closed form of the kernels, exact, and its Fourier-Legendre coefficients
    qk = {2: (3 * x**2 - 9 * x + 8) / 2, 4: (35 * x**4 - 175 * x**3 + 345 * x**2 - 325 * x + 128) / 16}; kb = True
    for k in (2, 4):
        odd = range(1, 2 * k, 2); G = 0
        for w in odd:
            y = -sp.legendre(w, x) * sp.log(1 - x); rem = sp.simplify(sp.diff((1 - x**2) * sp.diff(y, x), x) + w * (w + 1) * y)
            kb &= sp.Poly(rem, x).degree() <= w       # log-free polynomial remainder
            G += y / sp.prod([w * (w + 1) - o * (o + 1) for o in odd if o != w])
        for _ in range(2 * k): G = sp.diff(G, x)
        kb &= sp.simplify(sp.together(G * (1 - x) ** (k + 1)) - qk[k]) == 0
        kb &= sp.simplify(sp.together(G * (1 - x) ** (k + 1)) - qk[k] - x) != 0
        for L in range(2 * k, 2 * k + 6):             # coefficient: int Gamma^(2k)(x)(1-x^2)^{2k} P_L^(2k) dx = 2 (L+2k)!/(L-2k)!/prod
            integrand = sp.cancel(qk[k] * (1 + x) ** (2 * k) * (1 - x) ** (k - 1) * sp.diff(sp.legendre(L, x), x, 2 * k))
            kb &= sp.integrate(sp.expand(integrand), (x, -1, 1)) == 2 * sp.factorial(L + 2 * k) / sp.factorial(L - 2 * k) / sp.prod([L * (L + 1) - o * (o + 1) for o in odd])
    ok &= bool(kb); note(f"singular kernels eta^(2k) q_k(x)/(1-x)^(k+1), k=2,4, exact with 6 coefficients each: {bool(kb)}")
    mb = all(Fr((L - s) * (L + s + 1), (L + s + 2) * (L - s - 1)) < 2 for s in range(0, 8, 2) for L in range(s + 2, 3000)); ok &= mb
    # (b2) the product chain as an L2 statement: w_4 - S_2 w_0 and w_8 - S_4 w_0 are O(1/l) for zonal harmonics
    tab = []
    for l in (30, 60, 120):
        z, w = np.polynomial.legendre.leggauss(3 * l); w = w / 2; P = legendre_window(0, 2 * l, z); row = []
        for k in (2, 4):
            w0 = P[l][1] ** 2; wk = -P[l][k + 1] * P[l][k - 1]; dif = wk.copy()
            for L in range(2 * k, 2 * l + 1):
                sig = np.sqrt(np.prod([(L * (L + 1) - s * (s + 1.)) / (L * (L + 1) - (s + 1.) * (s + 2)) for s in range(0, 2 * k, 2)]))
                dif -= sig * np.sum(w * w0 * P[L][0]) * P[L][2 * k]
            row.append(l * np.sqrt(np.sum(w * dif ** 2) / np.sum(w * wk ** 2)))
        tab.append(row)
    tab = np.array(tab); tb = (tab[2] < 1.3 * tab[0]).all() and tab.max() < 60; ok &= tb
    note(f"l * relative L2 error of w_2k = S_k w_0 at l=30,60,120: k=2 {np.round(tab[:,0],2)}, k=4 {np.round(tab[:,1],2)}: {tb}")
    # (c) two orthogonal waves: w_4 = e^{4i th}, w_8 = e^{8i th}; a non-orthogonal pair must fail
    rnd = np.random.default_rng(3)
    def w2k(k, cs, ths, pts):
        J = lambda a: sum(c * (1j * np.exp(1j * t)) ** a * np.exp(1j * (np.cos(t) * pts[0] + np.sin(t) * pts[1])) for c, t in zip(cs, ths))
        return .5 * (J(k + 1) * np.conj(J(1 - k)) + J(k - 1) * np.conj(J(-k - 1)))
    wb = True; ng = True
    for _ in range(50):
        c = rnd.normal(size=2) + 1j * rnd.normal(size=2); c /= np.sqrt(np.sum(abs(c) ** 2)); t = rnd.uniform(0, 6.3); p = rnd.normal(size=(2, 30)) * 5
        for sg in (1, -1):
            ths = [t, t + sg * np.pi / 2]
            wb &= abs(w2k(0, c, ths, p) - 1).max() < 1e-12 and all(abs(w2k(k, c, ths, p) - np.exp(2j * k * t)).max() < 1e-11 for k in (2, 4))
        ng &= abs(w2k(0, c, [t, t + 1.2], p) - 1).max() > 1e-3
    ok &= wb and ng; note(f"plane-wave pairs: |grad h|=1, w_4 and w_8 unimodular: {wb}; negative control (angle 1.2) not constant: {ng}")
    # (d) cost of every other multipole
    d = []
    for R in np.concatenate([np.linspace(60, 75, 46), np.linspace(900, 912, 37), [5000.3, 40000.8]]):
        nu, J0 = nu_of(R); l0 = int(np.floor(nu - .5)); L = np.arange(0, int(R + 12 * R ** (1 / 3))); j = jv(L + .5, R) ** 2; j /= j.max()
        o = np.ones(len(L), bool); o[[l0, l0 + 1]] = False; l = L[1:-1]; el = ((l + 1) * j[:-2] + l * j[2:]) / (2 * l + 1)
        d.append((min((1 - j[o]).min(), (1 - el).min()) * R ** (2 / 3)))
    ok &= min(d) > .3; note(f"R^(2/3)(1-gain) for all multipoles except the two best magnetic degrees, minimum over {len(d)} radii: {min(d):.3f}")
    close(4, ok, "ingredients of Theorem 3 pass (the theorem itself is proved in proof.md by compactness, not by this program)")

if __name__ == "__main__":
    for c in (claim1, claim2, claim3, claim4): c()
    allok = all(results.values()) and len(results) == 4
    print(f"ALL CHECKS: {'PASS' if allok else 'FAIL'}  ({time.time()-T0:.0f}s)")
    sys.exit(0 if allok else 1)
