#!/usr/bin/env python3
"""Certified enclosure 0.115515 <= c_* <= 0.1155173.  Run: python3 -I verify.py  (needs numpy; reads lower_cert.json, upper_cert.json)

Notation of proof.md: t=cos(th)/2, R=pi*rho=sum a_n sin(n th), C=H rho=sum a_n cos(n th).
Rational data are exact Fractions. Trigonometric polynomials are evaluated in double precision at the nodes i*pi/(2N) from an
integer-arithmetic cosine table, with an a priori rounding bound, and extended to cells by a second derivative bound."""
import json, os, sys, time
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); T0 = time.time()
N = 100000                     # cells on [0, pi/2]
U53 = 2.0**-53
SC = 10**10                     # common denominator of all coefficients a_n

# ---------- pi and the cosine table (integers only) ----------
def pi_enclosure(bits=300):
    one = 1 << bits
    def atan_inv(m):            # floor sums of the alternating series, error < number of terms
        s = 0; k = 0; p = one // m
        while p:
            s += (p // (2*k+1)) * (1 if k % 2 == 0 else -1); p //= m*m; k += 1
        return s, 2*k + 4
    a, ea = atan_inv(5); b, eb = atan_inv(239)
    c = 16*a - 4*b; e = 16*ea + 4*eb
    return Fr(c-e, one), Fr(c+e, one)
PL, PU = pi_enclosure()
assert PL < PU and PU-PL < Fr(1, 10**80) and Fr(314159265358979, 10**14) < PL < Fr(314159265358980, 10**14)

def cos_table():
    B = 240; one = 1 << B
    h = int(PL/(2*N)*one)       # base angle, error < 2 units
    c = s = 0; term = one; k = 0
    while term:                 # Taylor series of cos h and sin h
        if k % 2 == 0: c += term if k % 4 == 0 else -term
        else: s += term if k % 4 == 1 else -term
        k += 1; term = term*h // (one*k)
    x, y = one, 0; q = [1.0]
    for _ in range(N):          # rotation: the error grows by < 100 units of 2^-240 per step
        x, y = (x*c - y*s) >> B, (x*s + y*c) >> B
        q.append(x/one)         # correctly rounded quotient
    assert abs(x) < 2**(B-180) and abs(y-one) < 2**(B-180)   # end point pi/2
    q[N] = 0.0; q = np.array(q)
    return np.concatenate([q, -q[N-1::-1], -q[1:N+1], q[N-1:0:-1]])   # cos(i pi/(2N)), 0<=i<4N
TAB = cos_table(); assert len(TAB) == 4*N
H = float(PU/(2*N))*(1+1e-12)                                 # upper bound of the cell width

# ---------- trigonometric polynomials f = sum c_k cos k th + sum s_k sin k th, exact coefficients ----------
class Trig:
    def __init__(s, c=None, d=None):
        s.c = {k: v for k, v in (c or {}).items() if v}; s.s = {k: v for k, v in (d or {}).items() if v and k}
    def __add__(f, g):
        c = dict(f.c); d = dict(f.s)
        for k, v in g.c.items(): c[k] = c.get(k, 0)+v
        for k, v in g.s.items(): d[k] = d.get(k, 0)+v
        return Trig(c, d)
    def scale(f, x): return Trig({k: v*x for k, v in f.c.items()}, {k: v*x for k, v in f.s.items()})
    def __sub__(f, g): return f + g.scale(-1)
    def __mul__(f, g):          # product formulas; result 2*f*g is collected, then halved
        c = {}; d = {}
        def ac(k, v): k = abs(k); c[k] = c.get(k, 0)+v
        def asn(k, v):
            if k < 0: k, v = -k, -v
            d[k] = d.get(k, 0)+v
        for k, v in f.c.items():
            for l, w in g.c.items(): x = v*w; ac(k+l, x); ac(k-l, x)
            for l, w in g.s.items(): x = v*w; asn(k+l, x); asn(l-k, x)
        for k, v in f.s.items():
            for l, w in g.c.items(): x = v*w; asn(k+l, x); asn(k-l, x)
            for l, w in g.s.items(): x = v*w; ac(k-l, x); ac(k+l, -x)
        return Trig(c, d).scale(Fr(1, 2))
    def symmetric(f): return all(k % 2 == 0 for k in f.c) and all(k % 2 == 1 for k in f.s)   # invariant under th -> pi-th
    def second(f):              # upper bound of |f''|
        return float(sum(k*k*abs(v) for k, v in f.c.items()) + sum(k*k*abs(v) for k, v in f.s.items()))*(1+1e-12)
    def nodes(f):               # values at i*pi/(2N), i=0..N, and a bound of the absolute error
        kc = np.array(sorted(f.c), dtype=np.int64); ks = np.array(sorted(f.s), dtype=np.int64)
        co = np.array([float(f.c[k]) for k in kc]+[float(f.s[k]) for k in ks]); n = len(co); out = np.empty(N+1)
        for i0 in range(0, N+1, 1000):
            i = np.arange(i0, min(N+1, i0+1000), dtype=np.int64)[:, None]
            idx = np.concatenate([(i*kc) % (4*N), (i*ks - N) % (4*N)], axis=1)      # sin x = cos(x-pi/2)
            out[i0:i0+1000] = TAB[idx] @ co
        # coefficient rounding, table rounding and any summation order cost (n+3) units of 2^-53,
        # nine more units cover the few later additions to these values
        return out, 1.01*(n+12)*U53*float(np.abs(co).sum())
    def lower_cells(f):         # lower bound on each cell: min of end values minus h^2/8 max|f''|
        v, e = f.nodes(); return np.minimum(v[:-1], v[1:]) - e - H*H/8*f.second()*(1+1e-9) - 1e-15
    def upper_cells(f): return -f.scale(-1).lower_cells()

def from_a(a):                  # R, C and |g|^2 = sum a_n a_m cos((n-m) th)
    R = Trig({}, {2*i+1: x for i, x in enumerate(a)}); C = Trig({2*i+1: x for i, x in enumerate(a)})
    num = [int(x*SC) for x in a]; assert all(Fr(x, SC) == y for x, y in zip(num, a))
    c = {2*d: Fr((1 if d == 0 else 2)*sum(x*y for x, y in zip(num, num[d:])), SC*SC) for d in range(len(a))}
    return R, C, Trig(c)
def int_sq(R):                  # integral over (0,pi) of R^2 sin(th)
    P = R*R; assert not P.s and all(k % 2 == 0 for k in P.c)
    return sum(v*Fr(2, 1-k*k) for k, v in P.c.items())

# ---------- upper bound ----------
def check_upper(a, M, target, say=None):
    if a[0] != 4: return False                                # mass one; a_2=0 holds because only odd n occur
    R, C, G2 = from_a(a)
    # rho>0 inside: R/sin(th) = sum a_n (1+2 sum_{j<=(n-1)/2} cos 2j th)
    tail = sum(a, Fr(0)); c = {0: tail}
    for j in range(1, len(a)): tail -= a[j-1]; c[2*j] = 2*tail
    m1 = Trig(c).lower_cells().min()
    # q<=M : M|g|^2 - R/pi >= 0, R>=0, so an upper bound of 1/pi may be used
    m2 = (G2.scale(M) - R.scale(1/PL)).lower_cells().min()
    sq = int_sq(R)/(2*PL*PL); edge = sum(a, Fr(0)); cost = M*edge/2
    if say is not None: say.append(f"min R/sin >= {m1:.3e}, min(M|g|^2-rho) >= {m2:.3e}, 10/9 - int rho^2 >= {float(Fr(10,9)-sq):.3e}, cost <= {float(cost):.9f}")
    return bool(m1 > 0 and m2 > 0 and sq < Fr(10, 9) and edge > 2 and cost < target)

# ---------- lower bound ----------
class Multiplier:
    """alpha = pi*al, kappa = lam/(2 pi), lam = sin(th)*p, p = sum p_j cos(2 j th)"""
    def __init__(s, al, p):
        P = Trig({2*j: x for j, x in enumerate(p)}); s.al = al; s.lam = P*Trig({}, {1: Fr(1)}); s.lsin = s.lam*Trig({}, {1: Fr(1)})
        s.pmin = P.lower_cells().min(); s.sup = s.lam.upper_cells().max(); s.gap = float(al)*(1-1e-15) - s.sup
        s.ok = bool(s.pmin > 0 and s.gap > 0)
def conj(f):                    # sum f_n sin n th -> sum f_n cos n th  (this is H/pi)
    assert not f.c; return Trig(dict(f.s))
def dual_value(mu, a, m0, sg):
    """rational lower bound of D(s), s=2 pi sg, by Lemma 5 of proof.md with reference rho0=R/pi"""
    if a[0] != 4 or not mu.ok: return None
    R, C, G2 = from_a(a)
    trig = R.scale(2*mu.al) + conj(mu.lam*C) - mu.lam*R + mu.lam.scale(sg) - Trig({0: m0})     # r = 2/sin^2 + trig
    assert trig.symmetric() and R.symmetric()
    v, e = trig.nodes(); B2 = trig.second(); sn = TAB[(np.arange(N+1)-N) % (4*N)]
    W = 2/(sn[1:]+1e-15)**2*(1-1e-14)                          # 2/sin^2 at the right end = its minimum on the cell
    W0 = np.full(N, np.inf); W0[1:] = 2/(sn[1:-1]+1e-15)**2*(1-1e-14)
    cv = np.zeros(N); cv[1:] = 12/(sn[1:-1]-1e-15)**4*(1+1e-14)   # bound of (2/sin^2)'' on the cell
    lo = np.minimum(v[:-1]+W0, v[1:]+W) - e - H*H/8*(B2+cv)*(1+1e-9) - 1e-12
    lo[0] = -np.inf
    crude = W - float(sum(abs(x) for x in trig.c.values())+sum(abs(x) for x in trig.s.values()))*(1+1e-12)
    crude = crude - 1e-12 - 1e-14*W                            # slack for the rounding of the subtraction
    rm = np.maximum(-np.maximum(lo, crude), 0.0)               # r_- <= rm on the cell
    Rp = np.maximum(R.upper_cells(), 0.0)
    pen = Fr(float((rm*(Rp + rm/(4*mu.gap))*(sn[1:]+1e-15)).sum())*H*2*(1+1e-9))
    pr = mu.lsin*G2; c0 = pr.c.get(0, Fr(0)); assert not pr.s  # int lam |g|^2 sin = pi*c0
    return m0 - Fr(10, 9)*PU*mu.al - mu.al*int_sq(R)/(2*PL) + c0/4 - pen/(2*PL)
def cost_bound(d, sg): return d/(4*PU*sg)                      # (M/2) D with M=1/(2 pi sg)

def main():
    lc = json.load(open(os.path.join(HERE, "lower_cert.json"))); uc = json.load(open(os.path.join(HERE, "upper_cert.json")))
    q = lambda l: [Fr(x, lc["scale"]) for x in l]
    L, U = Fr(115515, 10**6), Fr(1155173, 10**7); res = {}
    def claim(n, ok, txt): res[n] = bool(ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {txt}", flush=True)
    say = []; ua = [Fr(x, uc["scale"]) for x in uc["a"]]; uM = Fr(uc["M"])
    claim(1, check_upper(ua, uM, U, say), f"feasible pair with cost < {float(U)}. "+say[0])
    mus = [Multiplier(Fr(b["alpha"], lc["scale"]), q(b["p"])) for b in lc["blocks"]]
    claim(2, all(m.ok for m in mus), "multipliers nonnegative, Lagrangian strongly convex: "+", ".join(f"min p>={m.pmin:.1e} 1-sup/alpha>={m.gap/float(m.al):.3f}" for m in mus))
    ok = True; vals = []; dv = []
    for b, m in zip(lc["blocks"], mus):
        for e in b["ends"]:
            sg = Fr(e["sigma"]); d = dual_value(m, q(e["a"]), Fr(e["m0"], lc["scale"]), sg); dv.append(d)
            good = d is not None and cost_bound(d, sg) >= L; ok &= good
            vals.append("M=%.6f:%.9f" % (float(1/(2*PL*sg)), float(cost_bound(d, sg))-5e-10 if d is not None else -1))
    claim(3, ok, f"six end point bounds >= {float(L)}: "+" ".join(vals))
    E = [[Fr(e["sigma"]) for e in b["ends"]] for b in lc["blocks"]]
    chain = all(x[0] < x[1] for x in E) and all(E[i][1] == E[i+1][0] for i in range(len(E)-1))
    left = 1/(2*PU*E[0][0]) >= L                                # M >= L : cost >= M
    m = Fr(1, 12)-Fr(58, 1000); right = m > 0 and m*m > Fr(1, 1620) and 1/(2*PL*E[-1][1]) <= Fr(58, 1000)
    claim(4, chain and left and right, f"the three intervals of M are adjacent and cover [0.058, {float(L)}], every pair has M > 0.058")
    # negative controls: each must be rejected
    b1 = lc["blocks"][1]; e = b1["ends"][0]; a = q(e["a"]); m0 = Fr(e["m0"], lc["scale"]); sg = Fr(e["sigma"]); bad = []
    bad.append(("smaller cap", check_upper(ua, uM*Fr(9999, 10000), U)))
    w = list(ua); w[2] += Fr(1, 100); bad.append(("altered profile", check_upper(w, uM, U)))
    p = q(b1["p"]); p2 = list(p); p2[0] -= Fr(1, 1000); bad.append(("negative multiplier", Multiplier(mus[1].al, p2).ok))
    bad.append(("alpha too small", Multiplier(mus[1].al*Fr(6, 10), p).ok))
    d = dual_value(mus[1], a, m0+Fr(1, 20), sg); bad.append(("wrong mass multiplier", cost_bound(d, sg) >= L))
    w = list(a); w[1] += Fr(1, 20); d = dual_value(mus[1], w, m0, sg); bad.append(("wrong reference density", cost_bound(d, sg) >= L))
    bad.append(("bound above the design", max(cost_bound(dv[2], sg), cost_bound(dv[3], Fr(b1["ends"][1]["sigma"]))) >= U))
    d = dual_value(mus[0], q(lc["blocks"][2]["ends"][0]["a"]), Fr(lc["blocks"][2]["ends"][0]["m0"], lc["scale"]), Fr("2.2769")); bad.append(("mismatched block", cost_bound(d, Fr("2.2769")) >= L))
    ctl = not any(x for _, x in bad)
    claim(5, all(res[i] for i in (1, 2, 3, 4)) and ctl and U-L == Fr(23, 10**7), f"{float(L)} <= c_* <= {float(U)}, width {float(U-L):.1e}. {len(bad)} negative controls rejected: {ctl}" + ("" if ctl else str(bad)))
    print("time %.1f s, numpy %s, python %s" % (time.time()-T0, np.__version__, sys.version.split()[0]), file=sys.stderr)
    return 0 if all(res.values()) else 1
if __name__ == "__main__": sys.exit(main())
