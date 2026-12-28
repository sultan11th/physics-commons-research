#!/usr/bin/env python3
"""Checker for the sharp free Dirac-Sobolev inequality in dimensions d >= 5.
   Theorem 1: C_d = S_d for 5 <= d <= 74.    Theorem 2: (1 - 0.27/d^3) S_d <= C_d <= S_d for d >= 75.
Run: python3 -I verify.py            (numpy, and mpmath for the self-tests of the enclosures)
The pointwise conditions of proof.md are checked with outward rounded interval arithmetic on cells that cover
all amplitudes a in (0,1/2].  With arguments (python3 -I verify.py 5 6 7) only the listed dimensions are run."""
import sys, time
from fractions import Fraction
import numpy as np
try:
    import mpmath as mp
except ImportError:
    mp = None
np.seterr(all="ignore")
DMIN, DMAX = 5, 74
INF = np.inf

# ---------------------------------------------------------------- interval arithmetic (numpy arrays lo, hi)
def dn(x): return np.nextafter(x, -INF)
def up(x): return np.nextafter(x, INF)
class I:
    __slots__ = ("lo", "hi")
    def __init__(s, lo, hi=None):
        s.lo = np.asarray(lo, float); s.hi = s.lo if hi is None else np.asarray(hi, float)
    def __neg__(s): return I(-s.hi, -s.lo)
    def __add__(s, o): o = iv(o); return I(dn(s.lo + o.lo), up(s.hi + o.hi))
    __radd__ = __add__
    def __sub__(s, o): return s + (-iv(o))
    def __rsub__(s, o): return iv(o) + (-s)
    def __mul__(s, o):
        o = iv(o)
        p = [s.lo * o.lo, s.lo * o.hi, s.hi * o.lo, s.hi * o.hi]
        p = [np.where(np.isnan(q), 0.0, q) for q in p]          # 0*inf = 0 for bounds
        return I(dn(np.minimum.reduce(p)), up(np.maximum.reduce(p)))
    __rmul__ = __mul__
    def inv(s):                                                 # only for intervals inside [0, inf]
        assert np.all(s.lo >= 0)
        return I(dn(1.0 / s.hi), up(1.0 / s.lo))
    def __truediv__(s, o): return s * iv(o).inv()
    def __rtruediv__(s, o): return iv(o) * s.inv()
    def sq(s):
        m = np.where((s.lo <= 0) & (s.hi >= 0), 0.0, np.minimum(np.abs(s.lo), np.abs(s.hi)))
        M = np.maximum(np.abs(s.lo), np.abs(s.hi))
        return I(np.maximum(dn(m * m), 0.0), up(M * M))
def iv(x): return x if isinstance(x, I) else I(x)
def frac(q):
    q = Fraction(q); f = q.numerator / q.denominator
    return I(f) if Fraction(f) == q else I(dn(f), up(f))
REL = 4e-15                                                     # allowance for numpy elementary functions
def widen(lo, hi): return I(lo - np.abs(lo) * REL - 1e-320, hi + np.abs(hi) * REL + 1e-320)
def iexp(x): r = widen(np.exp(x.lo), np.exp(x.hi)); return I(np.maximum(r.lo, 0.0), r.hi)
def iexpm1(x): return widen(np.expm1(x.lo), np.expm1(x.hi))
def ilog1p(x): return widen(np.log1p(x.lo), np.log1p(x.hi))
def meet(x, y):
    r = I(np.maximum(x.lo, y.lo), np.minimum(x.hi, y.hi)); assert np.all(r.lo <= r.hi); return r
def pos(x): return I(np.maximum(x.lo, 0.0), x.hi)

# ---------------------------------------------------------------- constants
PI = I(3.141592653589793, up(np.float64(3.141592653589793)))
def omega(d):
    """omega_d = 2 S_d^d / V_0 = 2^{d+1} |S^{d-1}| B((d-1)/2,(d+1)/2) / (q |S^d|), q=2d/(d-1).
    With Gamma(n)=(n-1)!, Gamma(n+1/2)=(2n)! sqrt(pi)/(4^n n!) this is a rational times a power of pi."""
    def G(two):                                                 # Gamma(two/2) = r * pi^(e/2)
        if two % 2 == 0:
            r = Fraction(1)
            for k in range(1, two // 2): r *= k
            return r, 0
        n = (two - 1) // 2; r = Fraction(1)
        for k in range(n): r *= Fraction(2 * k + 1, 2)
        return r, 1
    num = [G(d + 1), G(d - 1), G(d + 1)]; den = [G(d), G(2 * d)]
    r = Fraction(2 ** (d + 1) * (d - 1), 2 * d); e = -1         # 1/sqrt(pi)
    for x, k in num: r *= x; e += k
    for x, k in den: r /= x; e -= k
    assert e % 2 == 0
    e //= 2; v = frac(r)
    for _ in range(abs(e)): v = v * PI if e > 0 else v / PI
    return v

# ---------------------------------------------------------------- grid in z = log((1-a)/a)
ZMAX = 600.0
GRID = np.concatenate([np.arange(0, 3 * 2048) / 2048.0, 3 + np.arange(0, 5 * 512) / 1024.0, 5.5 + np.arange(0, 2048) / 4096.0,
                       6 + np.arange(0, 6 * 512) / 512.0, 12 + np.arange(0, 28 * 64) / 64.0, 40 + np.arange(0, 560 * 8 + 1) / 8.0])

class Fun:
    """a, c=1-a, S, w-1, gamma, u, v, e ... as intervals on z-intervals Z, for b=1/(d-1)"""
    def __init__(s, d, Z):
        b = frac(Fraction(1, d - 1)); s.d = d
        s.a = 1.0 / (1.0 + iexp(Z)); s.c = 1.0 / (1.0 + iexp(-Z))
        lc = -ilog1p(iexp(-Z))
        s.cb = iexp(b * lc); s.ab = iexp(b * (lc - Z))                       # c^b, a^b
        s.S = s.a * s.ab + s.c * s.cb
        Sm1 = s.a * s.ab + iexpm1((1.0 + b) * lc)
        s.wm1 = pos(iexpm1(-(float(d - 1) * ilog1p(Sm1))))
        if np.any(Z.lo < Z.hi):                                              # S increases and w decreases in z
            p, q = Fun(d, I(Z.lo)), Fun(d, I(Z.hi))
            s.S = I(p.S.lo, q.S.hi); s.wm1 = I(q.wm1.lo, p.wm1.hi)
        s.w = 1.0 + s.wm1
        s.dcb = pos(s.cb * (-iexpm1(-(b * Z))))                              # c^b - a^b >= 0
        s.gam = s.dcb / (2.0 * s.S)
        s.u = s.cb / s.S; s.v = s.ab / s.S; s.e = pos(s.c * s.cb - s.a * s.ab) / s.S
        s.ac = s.a * s.c
        # a c gamma'(a) = -(b/2)(c^b a + a^b c)/S + 2(1+b) gamma^2 a c
        s.acgp = 2.0 * (1.0 + b) * s.gam.sq() * s.ac - (b * 0.5) * (s.cb * s.a + s.ab * s.c) / s.S

def recursions(ds):
    """Enclosures at the grid points and on the cells of the positive integrals (weight W=(ac)^{d/2}):
       A1=int a, W1=int (w-1), A2=-A1', W2=-W1'  (derivatives in z), each int_z^inf W(zeta)/W(z) ... dzeta."""
    n = len(GRID) - 1; m = len(ds); D2 = np.array(ds) / 2.0
    lo, hi = GRID[:-1], GRID[1:]; dz = hi - lo                               # exact dyadic numbers
    P = Fun(ds[0], I(GRID)); ag = P.a
    dt = 2.0 * (I(ag.lo[:-1], ag.hi[:-1]) - I(ag.lo[1:], ag.hi[1:])); dt = pos(dt)
    t = pos(1.0 - 2.0 * ag)
    F = [Fun(d, I(lo, hi)) for d in ds]
    acell = F[0].a; accell = F[0].ac
    wm = I(np.array([f.wm1.lo for f in F]), np.array([f.wm1.hi for f in F]))
    wz = [2.0 * f.d * f.gam * f.ac * f.w for f in F]
    wz = I(np.array([x.lo for x in wz]), np.array([x.hi for x in wz]))
    L = {k: np.zeros((m, n + 1)) for k in ("A1", "W1", "A2", "W2")}; U = {k: np.zeros((m, n + 1)) for k in L}
    CL = {k: np.zeros((m, n)) for k in L}; CU = {k: np.zeros((m, n)) for k in L}
    # tail z >= ZMAX: see proof.md, Lemma 8. eta covers all factors 1+O(e^{-ZMAX})
    eta = 1e-12; aend = ag; gl = np.array([f.gam.lo[-1] for f in F])
    h1 = D2 + 1.0
    L["A1"][:, n] = aend.lo[-1] / h1 * (1 - eta); U["A1"][:, n] = aend.hi[-1] / h1 * (1 + eta)
    L["A2"][:, n] = aend.lo[-1] / h1 * (1 - eta); U["A2"][:, n] = aend.hi[-1] / h1 * (1 + eta)
    L["W2"][:, n] = 4 * D2 * gl * aend.lo[-1] / h1 * (1 - eta); U["W2"][:, n] = 2 * D2 * aend.hi[-1] / h1 * (1 + eta)
    L["W1"][:, n] = 0.0; U["W1"][:, n] = 2 * D2 * aend.hi[-1] / h1 * (1 + eta)
    r0, r1 = 1 - 3e-15, 1 + 3e-15
    # exact ratio W(z_{i+1})/W(z_i) = exp(-(d/2) rho_i), rho_i = dz_i + 2 log1p(e^{-z_{i+1}}) - 2 log1p(e^{-z_i})
    lq = ilog1p(iexp(-I(GRID))); rho = I(dz) + 2.0 * (I(lq.lo[1:], lq.hi[1:]) - I(lq.lo[:-1], lq.hi[:-1]))
    def mm(kap, s): return np.where(kap * s < 1e-9, s, -np.expm1(-kap * s) / np.maximum(kap, 1e-300))
    for i in range(n - 1, -1, -1):
        s = dz[i]; k0 = D2 * t.lo[i] * r0; k1 = D2 * t.hi[i + 1] * r1        # slope of -log W on the cell
        mL = mm(k1, s) * r0 * (1 - 1e-9 * (k1 * s < 1e-9)); mU = mm(k0, s) * r1
        eL = np.exp(-D2 * rho.hi[i] * r1) * r0; eU = np.exp(-D2 * max(rho.lo[i], 0.0) * r0) * r1
        xL = np.exp(-k1 * s) * r0; xU = np.exp(-k0 * s) * r1                 # factors of the comparison functions with constant slope
        q = D2 * dt.hi[i] * r1; ql = D2 * dt.lo[i] * r0
        f = {"A1": (acell.lo[i], acell.hi[i]), "W1": (wm.lo[:, i], wm.hi[:, i]),
             "A2": (accell.lo[i], accell.hi[i] + q * acell.hi[i]), "W2": (wz.lo[:, i], wz.hi[:, i] + q * wm.hi[:, i])}
        nx = {"A1": (L["A1"][:, i + 1], U["A1"][:, i + 1]), "W1": (L["W1"][:, i + 1], U["W1"][:, i + 1])}
        for k in ("A1", "W1", "A2", "W2"):
            nL, nU = L[k][:, i + 1], U[k][:, i + 1]
            jl, ju = (0.0, 0.0) if k in nx else (ql * nx[k[0] + "1"][0], q * nx[k[0] + "1"][1])
            L[k][:, i] = (mL * f[k][0] + eL * (nL + jl)) * r0
            U[k][:, i] = (mU * f[k][1] * r1 + eU * (nU + ju)) * r1
            # inside the cell: comparison function with slope k1 (lower) or k0 (upper), monotone, so its two end values suffice
            CL[k][:, i] = np.minimum(nL, (mL * f[k][0] + xL * nL) * r0)
            CU[k][:, i] = np.maximum((nU + ju) * r1, (mU * f[k][1] * r1 + xU * (nU + ju) * r1) * r1)
    # direct recursions for h: backward h = (d/2) int_z^inf W/W(z) (omega-w), forward from h(z=0)=0
    om = [omega(d) for d in ds]; oL = np.array([x.lo for x in om]); oU = np.array([x.hi for x in om])
    fL = D2[:, None] * (oL[:, None] - 1.0 - wm.hi) - 1e-14 * D2[:, None]
    fU = D2[:, None] * (oU[:, None] - 1.0 - wm.lo) + 1e-14 * D2[:, None]
    # mean value of f on a cell: trapezoid rule, error <= s^2/12 sup|f''|, |f''| <= 3 d/2 (proof.md, Lemma 7)
    wp = [Fun(d, I(GRID)).wm1 for d in ds]
    pL = D2[:, None] * (oL[:, None] - 1.0 - np.array([x.hi for x in wp])); pU = D2[:, None] * (oU[:, None] - 1.0 - np.array([x.lo for x in wp]))
    tr = (dz * dz)[None, :] * D2[:, None] / 4.0 + 1e-14 * D2[:, None]
    bL = np.maximum((pL[:, :-1] + pL[:, 1:]) / 2 - tr, fL); bU = np.minimum((pU[:, :-1] + pU[:, 1:]) / 2 + tr, fU); osc = (fU - fL) / 4 * (1 + 1e-14)
    HL = np.full((m, n), -INF); HU = np.full((m, n), INF); GL = np.full((m, n), -INF); GU = np.full((m, n), INF)
    PL = np.zeros((m, n + 1)); PU = np.zeros((m, n + 1))
    D = 2 * D2; hl = (oL - 1) * (1 + D * L["A1"][:, n]) - D2 * U["W1"][:, n] - 1e-13; hu = (oU - 1) * (1 + D * U["A1"][:, n]) + 1e-13
    PL[:, n], PU[:, n] = hl, hu
    def sm(x, p, q): return np.minimum(x * p, x * q)
    def bg(x, p, q): return np.maximum(x * p, x * q)
    for i in range(n - 1, -1, -1):
        s = dz[i]; k0 = D2 * t.lo[i] * r0; k1 = D2 * t.hi[i + 1] * r1
        mL = mm(k1, s) * r0 * (1 - 1e-9 * (k1 * s < 1e-9)); mU = mm(k0, s) * r1
        eL = np.exp(-D2 * rho.hi[i] * r1) * r0; eU = np.exp(-D2 * max(rho.lo[i], 0.0) * r0) * r1; a0, a1 = fL[:, i], fU[:, i]; b0, b1 = bL[:, i], bU[:, i]
        HL[:, i] = sm(hl, eL, 1.0) + np.minimum(0, a0 * mU); HU[:, i] = bg(hu, eL, 1.0) + np.maximum(0, a1 * mU)
        cv = osc[:, i] * s * (1.001 - eL); hl = sm(hl, eL, eU) + sm(b0, mL, mU) - cv; hu = bg(hu, eL, eU) + bg(b1, mL, mU) + cv
        hl = hl - 1e-15 * (np.abs(hl) + 1); hu = hu + 1e-15 * (np.abs(hu) + 1)
        PL[:, i], PU[:, i] = hl, hu
        HL[:, i] -= 1e-15 * (1 + np.abs(HL[:, i])); HU[:, i] += 1e-15 * (1 + np.abs(HU[:, i]))
    hl = np.zeros(m); hu = np.zeros(m)
    for i in range(int(np.searchsorted(GRID, 3.0))):
        s = dz[i]; k0 = D2 * t.lo[i] * r0; k1 = D2 * t.hi[i + 1] * r1
        eL = np.exp(D2 * rho.lo[i] * r0) * r0; eU = np.exp(D2 * rho.hi[i] * r1) * r1; mU = s * eU * r1; mL = s * r0; a0, a1 = -fU[:, i], -fL[:, i]; b0, b1 = -bU[:, i], -bL[:, i]
        l = sm(hl, 1.0, eU) + np.minimum(0, a0 * mU); u = bg(hu, 1.0, eU) + np.maximum(0, a1 * mU)
        HL[:, i] = np.maximum(HL[:, i], l - 1e-15 * (1 + np.abs(l))); HU[:, i] = np.minimum(HU[:, i], u + 1e-15 * (1 + np.abs(u)))
        cv = osc[:, i] * s * (eU - 0.999); hl = sm(hl, eL, eU) + sm(b0, mL, mU) - cv; hu = bg(hu, eL, eU) + bg(b1, mL, mU) + cv
        hl = hl - 1e-15 * (np.abs(hl) + 1); hu = hu + 1e-15 * (np.abs(hu) + 1)
        PL[:, i + 1] = np.maximum(PL[:, i + 1], hl); PU[:, i + 1] = np.minimum(PU[:, i + 1], hu)
    PL[:, 0] = PU[:, 0] = 0.0
    assert np.all(PL <= PU)
    assert np.all(HL <= HU)
    CL["h"] = HL; CU["h"] = HU; CL["hp"] = PL; CU["hp"] = PU
    return L, U, CL, CU, F

def dataset(d, idx, CL, CU, Fc):
    """all coefficient functions on the cells plus the last box a in [0, a(ZMAX)]"""
    om = omega(d); D = float(d)
    def ap(lo, hi, l, h): return I(np.append(lo, l), np.append(hi, h))
    ftail = Fun(d, I(np.array([ZMAX]), np.array([ZMAX])))
    aend = ftail.a.hi[0]; g0 = ftail.gam.lo[0]; ab = ftail.ab.hi[0]; h1 = d / 2 + 1; eta = 1e-12
    # last box (Lemma 8)
    a = ap(Fc.a.lo, Fc.a.hi, 0.0, aend); c = ap(Fc.c.lo, Fc.c.hi, 1 - eta, 1.0)
    gam = ap(Fc.gam.lo, Fc.gam.hi, g0 * (1 - eta), 0.5); u = ap(Fc.u.lo, Fc.u.hi, 1 - eta, 1 + eta)
    v = ap(Fc.v.lo, Fc.v.hi, 0.0, ab * (1 + eta)); e = ap(Fc.e.lo, Fc.e.hi, 1 - eta, 1.0)
    ac = ap(Fc.ac.lo, Fc.ac.hi, 0.0, aend)
    acgp = ap(Fc.acgp.lo, Fc.acgp.hi, -ab / (2 * (d - 1)) * (1 + eta), eta)
    A1 = ap(CL["A1"][idx], CU["A1"][idx], 0.0, 2 * aend); W1 = ap(CL["W1"][idx], CU["W1"][idx], 0.0, 4 * D * aend)
    A2r = I(CL["A2"][idx], CU["A2"][idx]) / Fc.ac; W2r = I(CL["W2"][idx], CU["W2"][idx]) / Fc.ac
    A2r = ap(A2r.lo, A2r.hi, (1 - eta) / h1, (1 + eta) / h1)
    W2r = ap(W2r.lo, W2r.hi, 2 * D * g0 / h1 * (1 - eta), D / h1 * (1 + eta))
    h = (om - 1.0) * (1.0 + D * A1) - (D / 2) * W1                           # h_d
    h = meet(h, ap(CL["h"][idx], CU["h"][idx], -INF, INF))
    G = 2.0 * D * gam * h + (D / 2) * W2r - (om - 1.0) * D * A2r             # G = 2 d gamma h - h'
    wm = ap(Fc.wm1.lo, Fc.wm1.hi, 0.0, 2 * D * aend)                          # second enclosure: h' from the equation
    G = meet(G, D * (2.0 * gam * h + ((1.0 - 2.0 * a) * h + 1.0 + wm - om) / pos(2.0 * ac)))
    # third enclosure: mean value form G(z) in G(z_i) + [0, s] G_z(cell), with h'' from the differentiated equation
    Fp = Fun(d, I(GRID[:-1])); hp = I(CL["hp"][idx][:-1], CU["hp"][idx][:-1])
    dh = lambda t_, h_, wm_, ac_: (D / 2) * (om - 1.0 - wm_ - t_ * h_) / ac_  # h'(a)
    Gp = 2.0 * D * Fp.gam * hp - dh(1.0 - 2.0 * Fp.a, hp, Fp.wm1, Fp.ac)
    tc = 1.0 - 2.0 * Fc.a; hc = I(h.lo[:-1], h.hi[:-1]); Gc = I(G.lo[:-1], G.hi[:-1]); h1c = 2.0 * D * Fc.gam * hc - Gc
    Gz = (D / 2) * (2.0 * hc - (1.0 + frac(Fraction(2, d))) * tc * h1c - 2.0 * D * Fc.gam * Fc.w) - 2.0 * D * Fc.acgp * hc - 2.0 * D * Fc.gam * Fc.ac * h1c
    Gm = Gp + I(0.0, np.diff(GRID)) * Gz
    G = meet(G, ap(Gm.lo, Gm.hi, -INF, INF))
    al = (D - 1.0) / om
    kH = frac(Fraction(d, 4 * (d - 1))) * u.sq() / a; kJ = frac(Fraction(d, 4 * (d - 1))) * v.sq() / c
    return dict(d=d, D=D, om=om, al=al, a=a, c=c, ac=ac, gam=gam, u=u, v=v, e=e, acgp=acgp, h=h, G=G, kH=kH, kJ=kJ)

def lower_form(Q, K, th, kj):
    """Lemma 5 of proof.md.  Form Phi with parameters K, theta and j = 4 kj gamma|gamma|.
    For every cell: smallest eta such that Phi >= -eta is certified (inf if no splitting works)."""
    D = Q["D"]; g = Q["gam"]; g2 = g.sq(); a, c, ac, G, h = Q["a"], Q["c"], Q["ac"], Q["G"], Q["h"]
    LH = K - th * D * c * h; LJ = K + th * D * a * h; CT = K * (D * (D - 1)) * g2 - th * (D / 2) * G
    j = 4.0 * kj * g2
    acD = 8.0 * kj * g * Q["acgp"] - (2 * D + 4.0) * g * j * ac                # a c D, D = j' - (2d+4) gamma j
    acD = I(np.zeros_like(acD.lo), np.maximum(np.abs(acD.lo), np.abs(acD.hi)))
    CP = (I(2.0) / D) * G - (I(4.0) * K * (D - 1) / D) * g2 + j * Q["e"] - (I(2.0) / D) * acD
    ok = (LH.lo > 0) & (LJ.lo > 0); best = np.full(a.lo.shape, INF); exact = float(np.max(np.abs((1.0 - th).hi))) < 1e-15
    lin2 = I(0.0) if exact else ((1.0 - th) * G).sq()                         # leftover linear term (1-theta) G X.B
    l1 = I(np.where(ok, LH.lo, 1.0)); l2 = I(np.where(ok, LJ.lo, 1.0)); j2 = j.sq()
    t1 = j2 * c.sq() * a / l1; t2 = j2 * a.sq() * c / l2; aD2 = acD.sq(); HH = LH * Q["kH"]; JJ = LJ * Q["kJ"]
    for f in (0.0001, 0.0005, 0.002, 0.008, 0.03, 0.1, 0.3):
        for fJ in (0.0001, 0.0005, 0.005, 0.05, 0.2):
            c0 = (1.0 - iv(f)) * HH + (1.0 - iv(fJ)) * JJ - CT
            good = ok & (c0.lo > 0); cc = I(np.where(good, c0.lo, 1.0))
            for q in ((1.0,) if exact else (0.003, 0.03)):
                cp = CP - t1 / iv(f) - t2 / iv(fJ) - aD2 / (16.0 * (iv(q) * cc)); eta = I(0.0)
                if not exact:
                    c1 = (1.0 - iv(q)) * cc; cp = cp + lin2 / (4.0 * c1); eta = lin2 * ac / (4.0 * c1)
                best = np.minimum(best, np.where(good & (cp.lo > 0), eta.hi, INF))
    return best

def steps(d):
    """list of (x, theta, K/d): the step is used for M from e^{x/d} to the next start (the last one to omega)"""
    last = (Fraction(12, 100), Fraction(1, 2), Fraction(72, 100))
    if d <= 72: return [last]
    if d == 73: return [(Fraction(6, 100), Fraction(7, 10), Fraction(816, 1000)), last]
    return [(Fraction(25, 1000), Fraction(85, 100), Fraction(888, 1000)), last]
def kappa(x, d):
    """kappa(M) = (1-1/M)/(1-M^{-2/d}), M = e^{x/d}, for an interval x not containing 0"""
    n = -iexpm1(-(x / float(d))); m = -iexpm1(-(2.0 * x / float(d * d)))
    return n / m if np.all(n.lo > 0) else (-n) / (-m)

def check_dim(d, idx, CL, CU, Fc, noj=False):
    Q = dataset(d, idx, CL, CU, Fc); D = float(d); out = {}; om = Q["om"]
    g2ac = Q["gam"].sq() * Q["ac"]; s0 = iv(float(np.max(g2ac.hi)))
    out["I0"] = float((1.0 - 4.0 * D * (D - 2) * s0).lo)                     # 1/(ac) > 4 d (d-2) gamma^2
    x0 = I((-(iv(D * D / 2) * ilog1p(4.0 * s0))).lo); out["x0"] = float(x0.lo)  # d log M_0
    st = steps(d); xs = [frac(s[0]) for s in st]
    # condition (I): theta = 1, K = omega d/(d-1) kappa(M) at the two ends of [M_0, e^{x1/d}]
    fac = om * D / (D - 1.0); kj = iv(0.0 if noj else D - 2.0); one = iv(1.0)
    out["I_hi"] = bool(np.all(lower_form(Q, I((fac * kappa(x0, d)).hi), one, kj) == 0))
    out["I_lo"] = bool(np.all(lower_form(Q, I((fac * kappa(xs[0], d)).lo), one, kj) == 0))
    # condition (II)
    F = []; etas = []
    for i, (x, th, k2) in enumerate(st):
        K = frac(k2 * d); et = float(np.max(lower_form(Q, K, frac(th), K))); etas.append(et * d)
        xe = xs[i + 1] if i + 1 < len(st) else D * ilog1p(om - 1.0)
        for y in (xs[i], xe):                                                # F(1/M) at both ends of the step
            F.append(float((om * (-iexpm1(-(y / D))) - et - K * (D - 1.0) / D * (-iexpm1(-(2.0 * y / (D * D))))).lo))
    out["eta*d"] = max(etas); out["F*d"] = min(F) * d
    out["okI"] = out["I0"] > 0 and out["I_hi"] and out["I_lo"]; out["okII"] = min(F) > 0
    return out

# ---------------------------------------------------------------- uniform part, all d >= 75, beta = 1/d in [0, 1/75]
def phi1(y):
    """(1-e^{-y})/y, decreasing on y >= 0"""
    def p(x): return np.where(x < 1e-9, 1.0, -np.expm1(-x) / np.maximum(x, 1e-300))
    return I(p(y.hi) - 2e-9, p(y.lo) + 1e-14)
Y0 = 0.2316; UX1 = 0.7; UZ1, UZ2, USIG = 1.4, 3.2, 0.16
def uniform(be, z):
    """checks conditions (U0), (U1), (U2) of proof.md on cells z (interval array) and beta (interval)"""
    f, fJ = 0.02, 0.03; b = be / (1.0 - be); a = 1.0 / (1.0 + iexp(z)); c = 1.0 / (1.0 + iexp(-z)); ac = a * c
    lc = ilog1p(iexp(-z)); la = lc + z; cb = iexp(-(b * lc)); ab = iexp(-(b * la)); S = a * ab + c * cb
    S1 = a * la * phi1(b * la) + c * lc * phi1(b * lc); y = b * S1           # S = 1 - b S1
    H = S1 * I(np.ones_like(y.lo), up(1.0 / dn(1.0 - y.hi)))                 # log w = -log(1-y)/b
    g = cb * z * phi1(b * z) / (2.0 * (1.0 - be) * S); gam = be * g; g2 = g.sq()
    t = pos(1.0 - 2.0 * a); th = 1.0 / (1.0 - be * be); e = t + 4.0 * ac * gam; e = I(e.lo, np.minimum(e.hi, 1.0))
    s = lambda x: USIG * np.clip((x - UZ1) / (UZ2 - UZ1), 0, 1)
    sig = I(np.where(z.hi <= UZ1, 0, s(z.lo) - 1e-15), np.where(z.hi <= UZ1, 0, s(z.hi) + 1e-15))
    act = (z.hi > UZ1) & (z.lo < UZ2); sz = I(np.zeros_like(z.lo), np.where(act, up(USIG / (UZ2 - UZ1) + 1e-15), 0.0))
    Gh = th * (2.0 * g * t + 2.0); k = th * t - sig; lam = 2.0 * g * sig + sz / ac; Gk = Gh - lam
    om = I((2.0 - be / (1.0 - be * be)).lo, (4.0 * (1.0 - be).sq() / (2.0 - 3.0 * be)).hi)
    al = (1.0 - be) / om; Nw = al
    dal = I(((1.0 - 2.0 * be * be) / (2.0 * (2.0 - be - 2.0 * be * be))).lo, (1.0 / (4.0 * (1.0 - be))).hi)
    u = 1.0 + 2.0 * a * gam; v = 1.0 - 2.0 * c * gam; q4 = 4.0 * (1.0 - be)
    G1 = 2.0 * (1.0 + b) * be * g2 * ac - (cb * a + ab * c) / (2.0 * (1.0 - be) * S)
    acD = be * (4.0 * g * G1 - (4.0 + 8.0 * be) * g * g2 * ac); aD = I(np.maximum(np.abs(acD.lo), np.abs(acD.hi)))
    slack = pos(iexpm1(H)) + b - 4.0 * (1.0 + b) * ac                        # w - 2 + (1+b) t^2
    res = {}; m = []
    for kp in (I(UX1 / 4 * (1 - 1e-15), UX1 / 4 * (1 + 1e-15)), I(-Y0 / 4 * np.exp(Y0 / 75) * (1 + 1e-14))):
        rest = be * (dal * c * k - kp) - 0.5 * be * be * th * c * t
        lH = 0.5 * a * (3.0 - 2.0 * a) + 0.5 * c * sig + rest; lJ = 0.5 - be * kp + al * a * k
        CT = (0.5 - be * kp) * (1.0 - be) * g2 - 0.5 * al * Gk
        cx = (1.0 - iv(f)) * (0.5 * (3.0 - 2.0 * a) + 0.5 * c * sig / a + rest / a) * u.sq() / q4 + (1.0 - iv(fJ)) * lJ * v.sq() / (q4 * c) - CT
        ok = (lH.lo > 0) & (cx.lo > 0) & (lJ.lo > 0)
        l1, l2, cc = (I(np.where(ok, x.lo, 1.0)) for x in (lH, lJ, cx)); g4 = g2.sq()
        CP = 2.0 * g2 * (e - (1.0 - 2.0 * be * kp) * (1.0 - be)) + 2.0 * al * Gh - 2.0 * aD
        CP = CP - 4.0 * be.sq() * g4 * c.sq() * a / (iv(f) * l1) - 4.0 * be.sq() * g4 * a.sq() * c / (iv(fJ) * l2) - aD.sq() / (8.0 * cc)
        act2 = z.hi > UZ1; lin = slack - Nw * lam.sq() * ac * be / (2.0 * cc)
        m += [np.where(ok, CP.lo, -INF).min(), cx.lo.min(), np.where(act2, lin.lo, INF).min()]
    res["U1"] = min(m[0], m[3]); res["U1x"] = min(m[1], m[4]); res["U1s"] = min(m[2], m[5])
    res["U0"] = float((g2 * ac).hi.max())                                     # sup g^2 a c
    c0 = 0.5 * ((1.0 / ac + 4.0 * gam.sq()) / q4 - (1.0 - be) * g2); pp = g2 - Gh; res["U2c"] = c0.lo.min()
    eta = float((Gh.sq() * ac / (4.0 * I(np.maximum(c0.lo, 1e-9))) + 2.0 * ac * I(np.maximum(pp.lo, 0), np.maximum(pp.hi, 0))).hi.max())
    omt = 2.0 - be / (1.0 - be * be); x1 = iv(UX1); A = be * (1.0 + 2.0 * be - 4.0 * be.sq()) / ((2.0 - 3.0 * be) * (1.0 - be * be))
    res["eta*d"] = eta; res["F1*d"] = float((x1 * (omt - (1.0 - be)) - A - 0.5 * om * x1.sq() * be - eta).lo)
    res["F2"] = float((omt - 1.0 - be * eta - (1.0 - be) * ilog1p(om - 1.0)).lo)
    return res

# ---------------------------------------------------------------- algebra of Lemma 3 and Lemma 5 with explicit Clifford matrices
def clifford(d):
    X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1.0 + 0j, -1]); E = np.eye(2)
    n = d // 2; gs = []
    def kron(l):
        m = np.eye(1)
        for x in l: m = np.kron(m, x)
        return m
    for i in range(n):
        for s in (X, Y): gs.append(kron([Z] * i + [s] + [E] * (n - 1 - i)))
    if d % 2: gs.append(kron([Z] * n))
    return [-1j * g for g in gs[:d]]                                          # c_j = -i gamma_j, c_j^* = -c_j, c_j^2 = -1
def ip(x, y): return float(np.real(np.vdot(x, y)))
def jet_test(d, rng, Qd, trials):
    """random first jets: worst relative error of the formula for grad P, worst |R|/bound, worst (Phi+eta)/scale"""
    cs = clifford(d); N = cs[0].shape[0]; b = 1.0 / (d - 1); err = 0.0; ratio = 0.0; low = INF
    zz, hq, Gq, omq = Qd; K = 0.72 * d; th = 0.5
    rs = lambda: rng.normal(size=N) + 1j * rng.normal(size=N)
    for it in range(trials):
        z = rng.uniform(-12, 12); i = int(np.argmin(np.abs(zz - abs(z)))); sg = 1.0 if z >= 0 else -1.0; z = sg * zz[i]
        a = 1 / (1 + np.exp(z)); c = 1 - a; h = sg * hq[i]; G = Gq[i]; w = (a ** (1 + b) + c ** (1 + b)) ** (1 - d)
        S = a ** (1 + b) + c ** (1 + b); gam = (c ** b - a ** b) / (2 * S); u = c ** b / S; v = a ** b / S
        A = rs(); C = rs()
        if it % 2: C = cs[rng.integers(d)] @ A + rng.uniform(0, 0.5) * C      # close to P = 0
        A *= np.sqrt(a / ip(A, A)); C *= np.sqrt(c / ip(C, C))
        B = np.array([ip(cj @ C, A) for cj in cs]); X = rng.normal(size=d) * 10 ** rng.uniform(-2, 0) * np.sqrt(a * c)
        if it % 3 == 0: X = B * rng.uniform(-4, 4)
        def traceless(W, val):                                               # random T_k with sum c_k T_k = 0, <T_k,W> = val_k
            R = [rs() for _ in range(d)]; tr = sum(cj @ r for cj, r in zip(cs, R)); R = [r + cj @ tr / d for cj, r in zip(cs, R)]
            pi = lambda j: [(W if k == j else 0 * W) + cs[k] @ cs[j] @ W / d for k in range(d)]
            f = d / ((d - 1) * ip(W, W)); T0 = [0 * W for _ in range(d)]
            for j in range(d):
                p = pi(j); co = f * ip(R[j], W)
                R = [r - co * q for r, q in zip(R, p)]; T0 = [r + f * val[j] * q for r, q in zip(T0, p)]
            s = 10 ** rng.uniform(-3, 0) * (it % 5 != 0)
            return [x + s * r for x, r in zip(T0, R)]
        al = traceless(A, u * X / 2); be = traceless(C, -v * X / 2)
        y = X - 2 * B / d; cy = sum(yk * ck for yk, ck in zip(y, cs))
        GA = -d * gam * cy @ A + u * C; GC = -d * gam * cy @ C + v * A        # Dirac derivatives in the metric lambda^2 dx^2
        dA = [x - ck @ GA / d for x, ck in zip(al, cs)]; dC = [x - ck @ GC / d for x, ck in zip(be, cs)]
        assert max(abs(2 * ip(x, A) - yk) for x, yk in zip(dA, y)) < 1e-9     # grad |A|^2 = y
        P = a * c - B @ B
        dB = np.array([[ip(cj @ dC[k], A) + ip(cj @ C, dA[k]) for cj in cs] for k in range(d)])
        dP = np.array([(c - a) * y[k] - 2 * B @ dB[k] for k in range(d)]); R = dP + 4 * gam * P * y
        TH = sum(ip(x, x) for x in al); TJ = sum(ip(x, x) for x in be)
        FA = 2 * c * A - 2 * sum(Bj * cj @ C for Bj, cj in zip(B, cs)); FC = 2 * a * C + 2 * sum(Bj * cj @ A for Bj, cj in zip(B, cs))
        R2 = np.array([ip(FA, x) + ip(FC, r) for x, r in zip(al, be)])
        err = max(err, np.abs(R - R2).max() / (np.sqrt(TH + TJ) + 1e-3))
        ratio = max(ratio, np.linalg.norm(R) / (2 * np.sqrt(max(P, 0)) * (np.sqrt(c * TH) + np.sqrt(a * TJ)) + 1e-9))
        gp = -(b / 2) * (c ** (b - 1) + a ** (b - 1)) / S + 2 * (1 + b) * gam ** 2
        jj = 4 * K * gam * abs(gam); jp = 8 * K * abs(gam) * gp; e = c - a + 4 * a * c * gam
        divB = sum(dB[k][k] for k in range(d))
        err = max(err, abs(divB + e + 2 * d * gam * y @ B) / (np.sqrt(TH + TJ) + 1e-3)) # flat gauge: the connection terms cancel
        mdiv = -(jp * P * y @ B + jj * dP @ B - jj * P * (e + 2 * d * gam * y @ B))
        Phi = K * (TH + TJ - d * (d - 1) * gam ** 2 * (X @ X + 4 * P / d ** 2)) + th * d / 2 * (G * X @ X - 2 * h * (c * TH - a * TJ)) + (1 - th) * G * X @ B + 2 / d * G * P + mdiv
        low = min(low, Phi + 0.07 / d)
    return err, ratio, low

def self_test(rng):
    """every elementary enclosure and the enclosures of h and G against mpmath with 50 digits"""
    mp.mp.dps = 50; bad = 0
    xs = np.concatenate([rng.uniform(-700, 700, 400), rng.normal(size=400), 10 ** rng.uniform(-300, 2, 400), -10 ** rng.uniform(-300, 2, 400), [0.0, 700.0, -740.0]])
    for fn, mf, X in ((iexp, mp.exp, xs), (iexpm1, mp.expm1, xs), (ilog1p, mp.log1p, xs[xs > -0.999])):
        r = fn(I(X))
        for x, l, h in zip(X, r.lo, r.hi):
            y = mf(mp.mpf(float(x))); bad += not (mp.mpf(float(l)) <= y <= mp.mpf(float(h)))
    for _ in range(400):                                                      # ring operations and division
        x, y = rng.normal(size=2) * 10 ** rng.uniform(-150, 150, 2); X, Y = mp.mpf(float(x)), mp.mpf(float(y))
        for r, t in ((I(x) + y, X + Y), (I(x) * y, X * Y), (I(x) - y, X - Y), (I(x) / abs(y), X / abs(Y)), (I(x).sq(), X * X)):
            bad += not (mp.mpf(float(r.lo)) <= t <= mp.mpf(float(r.hi)))
    for d in (5, 6, 37, 74, 75, 200):                                         # omega_d by the Gamma formula
        D = mp.mpf(d); w = (D - 1) ** 2 / D * (mp.gamma((D - 1) / 2) / mp.gamma(D / 2)) ** 2; r = omega(d)
        bad += not (mp.mpf(float(r.lo)) <= w <= mp.mpf(float(r.hi)))
    return bad
def hG_test(d, Q, zs):
    """h and G from the integral formula (quadrature with 30 digits) must lie in the stored enclosures"""
    mp.mp.dps = 30; D = mp.mpf(d); b = 1 / (D - 1); bad = 0
    om = (D - 1) ** 2 / D * (mp.gamma((D - 1) / 2) / mp.gamma(D / 2)) ** 2
    wf = lambda s: (s ** (1 + b) + (1 - s) ** (1 + b)) ** (1 - D)
    for z in zs:
        i = int(np.searchsorted(GRID, z)); zz = mp.mpf(float((GRID[i] + GRID[i + 1]) / 2)); a = 1 / (1 + mp.exp(zz)); c = 1 - a
        lcos = lambda x: 2 * mp.log(2 * mp.cosh(x / 2))
        F = lambda x: mp.exp(-D / 2 * (lcos(x) - lcos(zz))) * (om - wf(1 / (1 + mp.exp(x))))
        h = D / 2 * mp.quad(F, [zz, zz + mp.mpf(1) / 4, zz + 1, zz + 3, zz + 8, zz + 40])
        hp = D / (2 * a * c) * (om - wf(a) - (c - a) * h); S = a ** (1 + b) + c ** (1 + b); G = D * (c ** b - a ** b) / S * h - hp
        for n, x in (("h", h), ("G", G)): bad += not (mp.mpf(float(Q[n].lo[i])) <= x <= mp.mpf(float(Q[n].hi[i])))
    return bad

def main():
    if mp is None: print("mpmath is missing: claims 1 to 5 run without it, claim 6 needs it and cannot be tested", flush=True)
    t0 = time.time(); ds = [int(x) for x in sys.argv[1:]] or list(range(DMIN, DMAX + 1)); full = not sys.argv[1:]
    run = ds + ([DMAX + 1] if full else []); L, U, CL, CU, F = recursions(run); res = {}; rng = np.random.default_rng(7512); ok = {}
    print("recursions for h_d done, %.0f s" % (time.time() - t0), flush=True)
    for i, d in enumerate(ds):
        r = res[d] = check_dim(d, i, CL, CU, F[i])
        if d <= 8 or d % 8 == 0 or d >= 72 or not (r["okI"] and r["okII"]):
            print("  d=%d" % d, {k: (float("%.5g" % x) if isinstance(x, float) else x) for k, x in r.items()}, flush=True)
    name = "%d <= d <= %d" % (min(ds), max(ds))
    # claim 1: closed form of omega_d and S_d
    lo5 = []
    for d in range(5, 401):
        w = omega(d); W = omega_exact(d); lo5.append(W[0] and W[1])
    ok[1] = all(lo5)
    for d, (l, h) in S_PRINTED.items(): ok[1] = ok[1] and Fraction(l) < Fraction(float(Sd(d).lo)) and Fraction(float(Sd(d).hi)) < Fraction(h)
    print("  " + ", ".join("%s < S_%d < %s" % (l, d, h) for d, (l, h) in S_PRINTED.items()))
    print("CLAIM 1: %s  omega_d = 2 S_d^d/V_0 = ((d-1)^2/d)(Gamma((d-1)/2)/Gamma(d/2))^2 exactly for 5 <= d <= 400, printed values of S_d" % ("PASS" if ok[1] else "FAIL"))
    ok[2] = all(r["okI"] for r in res.values())
    print("CLAIM 2: %s  conditions (I0) and (I) hold for %s" % ("PASS" if ok[2] else "FAIL", name))
    ok[3] = all(r["okII"] for r in res.values())
    print("CLAIM 3: %s  condition (II) holds for %s (with claim 2 and proof.md: C_d = S_d)" % ("PASS" if ok[3] else "FAIL", name), flush=True)
    # claim 4: uniform part
    zg = np.concatenate([np.arange(1024) / 256.0, 4 + np.arange(36 * 64 + 1) / 64.0]); z = I(zg[:-1], zg[1:]); nb = 8; rs = []
    for i in range(nb):
        be = I(dn(i / nb / 75) if i else 0.0, up(up((i + 1) / nb / 75))); rs.append(uniform(be, z))
    tot = {k: (max if k in ("U0", "eta*d") else min)(float(r[k]) for r in rs) for k in rs[0]}
    print("  uniform part:", {k: float("%.4g" % x) for k, x in tot.items()})
    be = I(up(1.0 / 75)); A = (1.0 + 2.0 * be) / ((2.0 - 3.0 * be) * (1.0 - be * be)) / (2.0 - be / (1.0 - be * be)) * iexp(iv(UX1) * be)
    eps = A * be.sq(); const = float((A / (1.0 - eps)).hi)                    # 1-(1-eps)^{1/d} <= eps/(d (1-eps))
    ok[4] = min(tot[k] for k in ("U1", "U1x", "U1s", "U2c", "F1*d", "F2")) > 0 and tot["U0"] <= Y0 / 2 and const < 0.27
    print("CLAIM 4: %s  uniform conditions (U0)-(U2) for all d >= 75 on 0 <= z <= 40, and the constant %.4f < 0.27 (with proof.md: C_d >= (1-0.27/d^3) S_d)" % ("PASS" if ok[4] else "FAIL", const), flush=True)
    # claim 5: Clifford algebra on random jets
    ok[5] = True
    for d in ([5, 6, 7, 8, 9] if full else [x for x in ds if x < 10]):
        i = run.index(d); Q = dataset(d, i, CL, CU, F[i]); mid = lambda x: ((x.lo + x.hi) / 2)[:-1]
        e, r, l = jet_test(d, rng, ((GRID[:-1] + GRID[1:]) / 2, mid(Q["h"]), mid(Q["G"]), 0), 400)
        print("  jets d=%d: error %.1e, |R|/bound %.4f, min(Phi+eta) %.2e" % (d, e, r, l)); ok[5] = ok[5] and e < 1e-9 and r <= 1 + 1e-9 and l > 0
    print("CLAIM 5: %s  random jet test of Lemma 3 (gradient of P, divergence of B) and of Phi >= -eta with explicit Clifford matrices (floating point)" % ("PASS" if ok[5] else "FAIL"), flush=True)
    # claim 6: self-tests and negative controls
    if full:
        bad = hb = None
        if mp:
            bad = self_test(rng); hb = 0
            for d in (5, 20, 74): i = run.index(d); hb += hG_test(d, dataset(d, i, CL, CU, F[i]), [0.01, 0.3, 1.0, 2.9, 5.7, 9.0, 20.0])
        n1 = check_dim(75, len(ds), CL, CU, F[-1]); n2 = check_dim(8, run.index(8), CL, CU, F[run.index(8)], noj=True)
        if mp: print("  enclosure tests: %s failures, h and G against quadrature: %s failures" % (bad, hb))
        else: print("  enclosure tests: NOT RUN, mpmath is missing")
        print("  negative controls: d=75 condition (I) %s, d=8 without the new field j %s" % (("holds" if n1["okI"] else "fails"), ("holds" if n2["okI"] else "fails")))
        ok[6] = bad == 0 and hb == 0 and not n1["okI"] and not n2["okI"]
        print("CLAIM 6: %s  enclosures contain the 50 digit values, and the two wrong inputs are rejected" % ("PASS" if ok[6] else "FAIL" if mp else "FAIL (not tested, mpmath is missing)"))
    print("time %.0f s" % (time.time() - t0)); sys.exit(0 if all(ok.values()) else 1)

def gam_half(two):
    """Gamma(two/2) = r pi^{e/2}, e in {0,1}"""
    r = Fraction(1)
    if two % 2 == 0:
        for k in range(1, two // 2): r *= k
        return r, 0
    for k in range((two - 1) // 2): r *= Fraction(2 * k + 1, 2)
    return r, 1
def omega_exact(d):
    """both closed forms of omega_d as (rational, power of sqrt(pi)); also the bounds 2-d/(d^2-1) <= omega <= 4(d-1)^2/(d(2d-3))"""
    g = gam_half; num = [g(d + 1), g(d - 1), g(d + 1)]; den = [g(d), g(2 * d)]
    r1 = Fraction(2 ** (d + 1) * (d - 1), 2 * d); e1 = -1
    for x, k in num: r1 *= x; e1 += k
    for x, k in den: r1 /= x; e1 -= k
    a, b = g(d - 1), g(d); r2 = Fraction((d - 1) ** 2, d) * (a[0] / b[0]) ** 2; e2 = 2 * (a[1] - b[1])
    w = omega(d); lo = I(2.0) - frac(Fraction(d, d * d - 1)); hi = frac(Fraction(4 * (d - 1) ** 2, d * (2 * d - 3)))
    return (r1, e1) == (r2, e2), bool(w.lo > lo.hi and w.hi < hi.lo)
def ilog(x):
    """log of a positive interval through log1p"""
    return ilog1p(x - 1.0)
def Sd(d):
    """S_d = (omega V_0/2)^{1/d}, V_0 = (d/2)^d |S^d|, |S^d| = 2 pi^{(d+1)/2}/Gamma((d+1)/2)"""
    r, e = gam_half(d + 1); p = d + 1 - e; assert p % 2 == 0
    v = frac(Fraction(d, 2) ** d / r) * omega(d)
    return iexp((ilog(v) + (p / 2) * ilog(PI)) / float(d))
S_PRINTED = {5: ("4.87079048", "4.87079049"), 6: ("5.30106146", "5.30106147"), 7: ("5.69608754", "5.69608755"), 8: ("6.06381250", "6.06381251"),
             10: ("6.73677219", "6.73677220"), 20: ("9.39281373", "9.39281374"), 74: ("17.85763662", "17.85763663")}
if __name__ == "__main__":
    main()
