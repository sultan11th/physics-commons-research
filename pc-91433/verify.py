#!/usr/bin/env python3
"""Checks for the sharp constant in N^2 Delta_N.   Run: python3 -I verify.py   (inside out/, one core, minutes)

What is exact and what is numerical:
  claims 1, 2, 5 use integers and fractions only (rigorous),
  claims 3, 4 contain 30-digit or double precision tests of statements that are proved in proof.md.
The limit theorem itself rests on the written proof, not on this program."""
import sys, json, os, functools, math, random, time
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp

T = a = Fr(9, 10); A = Fr(11, 10)
OK = {}
T0 = time.time()

def report(n, ok, text):
    OK[n] = bool(ok)
    print("CLAIM %d: %s  %s   [%.0f s]" % (n, "PASS" if ok else "FAIL", text, time.time() - T0), flush=True)

# ---------------------------------------------------------------- outward decimal rounding
def dec(x, digits, up):
    s = 10**digits; v = x * s
    n = -((-v.numerator) // v.denominator) if up else v.numerator // v.denominator
    sg = "-" if n < 0 else ""; n = abs(n)
    return "%s%d.%0*d" % (sg, n // s, digits, n % s)

def sqrt_iv(q, bits=200):
    """rational lo <= sqrt(q) < hi"""
    s = 1 << bits
    n = math.isqrt((q.numerator * s * s) // q.denominator)
    return Fr(n, s), Fr(n + 1, s)

# ---------------------------------------------------------------- complete elliptic integrals, scaled by 2/pi
def KE(m, terms=110):
    """rational enclosures of 2K(m)/pi and 2E(m)/pi for rational 0<m<1.
    K: sum c_n^2 m^n, E: 1 - sum_{n>=1} c_n^2 m^n/(2n-1), c_n=binom(2n,n)/4^n<=1. Tails are below m^terms/(1-m)."""
    c = Fr(1); p = Fr(1); k = Fr(0); e = Fr(0)
    for n in range(terms):
        u = c * c * p
        k += u; e += u if n == 0 else -u / (2 * n - 1)
        c = c * (2 * n + 1) / (2 * n + 2); p *= m
    tail = p / (1 - m)
    return (k, k + tail), (e - tail, e)

def mean_iv(m):                 # 2E/K-1
    k, e = KE(m); return 2 * e[0] / k[1] - 1, 2 * e[1] / k[0] - 1

def energy_iv(m, n=1):          # (16 n^2/pi^2) K (E-(1-m)K) = 4 n^2 khat (ehat-(1-m)khat)
    k, e = KE(m)
    return 4*n*n * k[0] * (e[0] - (1 - m) * k[1]), 4*n*n * k[1] * (e[1] - (1 - m) * k[0])

def solve_m(lo_t, hi_t, bits=130):
    """rational m1<m2 with 2E/K-1 > hi_t at m1 and < lo_t at m2. The function decreases (proof.md, Lemma 12)."""
    l, h = Fr(1, 1000), Fr(9, 10)
    assert mean_iv(l)[0] > hi_t and mean_iv(h)[1] < lo_t
    for _ in range(bits):
        c = (l + h) / 2; c = Fr(round(c * 2**160), 2**160); v = mean_iv(c)
        if v[0] > hi_t: l = c
        elif v[1] < lo_t: h = c
        else: break
    return l, h

@functools.lru_cache(None)
def limit_enclosure():
    s = sqrt_iv(Fr(5)); q = Fr(1369, 1404) / 3
    mu = (s[0] * q, s[1] * q)
    m1, m2 = solve_m(*mu)
    E = (energy_iv(m1)[0], energy_iv(m2)[1])
    c = Fr(1800, 31487)
    return mu, (m1, m2), E, (c * E[0], c * E[1])

def claim1():
    mu, m, E, L = limit_enclosure()
    inside = lambda iv, lo, hi: Fr(lo) <= iv[0] and iv[1] <= Fr(hi)
    ok = (inside(mu, "0.72677518072", "0.72677518073") and inside(m, "0.26318897653", "0.26318897654")
          and inside(E, "0.58812547996", "0.58812547997") and inside(L, "0.03362104563", "0.03362104564"))
    # comparison value from an independent routine (AGM, mpmath)
    mp.mp.dps = 50
    MU = mp.sqrt(5) / 3 * mp.mpf(1369) / 1404
    mm = mp.findroot(lambda x: 2 * mp.ellipe(x) / mp.ellipk(x) - 1 - MU, mp.mpf("0.26"))
    LL = mp.mpf(1800) / 31487 * 16 / mp.pi**2 * mp.ellipk(mm) * (mp.ellipe(mm) - (1 - mm) * mp.ellipk(mm))
    f = lambda q: mp.mpf(q.numerator) / q.denominator
    ok &= f(L[0]) - mp.mpf(10)**-35 < LL < f(L[1]) + mp.mpf(10)**-35
    bad = Fr("0.03362104564") <= L[0]          # negative control: a shifted digit must be rejected
    print("   mu in [%s, %s]  m in [%s, %s]" % (dec(mu[0],11,0), dec(mu[1],11,1), dec(m[0],11,0), dec(m[1],11,1)))
    print("   E* in [%s, %s]  L in [%s, %s]" % (dec(E[0],11,0), dec(E[1],11,1), dec(L[0],11,0), dec(L[1],11,1)))
    report(1, ok and not bad, "the constant L=(1800/31487)E* lies in [0.03362104563, 0.03362104564] (exact rational enclosure)")
    return L

# ---------------------------------------------------------------- claim 2: exact algebra
def series_mul(p, q, n):
    r = [Fr(0)] * n
    for i, u in enumerate(p[:n]):
        if u:
            for j, v in enumerate(q[:n - i]): r[i + j] += u * v
    return r

def claim2():
    ok = True
    kf = lambda b: 2 * T * b / (T + b * b)
    ks = kf(a); ok &= ks == Fr(18, 19) and (1 - ks) / (1 + ks) == Fr(1, 37)
    # kappa is not monotone on [a,A]: k>=18/19 needs the separate argument in Lemma 3
    ok &= kf(A) < ks and T * (2*ks/a - ks**2/a**2) == ks**2
    slope = 2 * T * (T - a * a) / (T + a * a)**2
    ok &= slope == Fr(20, 361) and 2 / (1 + ks)**2 == Fr(722, 1369) and Fr(722, 1369) * slope == Fr(40, 1369)
    # phase of the cell: 2cot(phi)=cot(x/2)/a-(a/T)tan(x/2), phi=a x+alpha x^3+..., test 2cos(phi) S=sin(phi) R to order x^5
    alpha = a / 12 + a * a * a / (4 * T) - a**3 / 3
    ok &= 6 * alpha == Fr(207, 1000)
    n = 6; ph = [Fr(0), a, Fr(0), alpha, Fr(0), Fr(0)]
    p2 = series_mul(ph, ph, n); p3 = series_mul(p2, ph, n)
    sinp = [u - v / 6 for u, v in zip(ph, p3)]; cosp = [Fr(int(i == 0)) - u / 2 for i, u in enumerate(p2)]
    # cot(x/2)=(1+cos x)/sin x, tan(x/2)=(1-cos x)/sin x
    sx = [Fr(0), Fr(1), Fr(0), Fr(-1, 6), Fr(0), Fr(1, 120)]; cx = [Fr(1), Fr(0), Fr(-1, 2), Fr(0), Fr(1, 24), Fr(0)]
    one = [Fr(1)] + [Fr(0)] * 5
    rhs = [(o + c) / a - (a / T) * (o - c) for o, c in zip(one, cx)]
    l = series_mul([2 * u for u in cosp], sx, n); r = series_mul(sinp, rhs, n)
    ok &= all(l[i] == r[i] for i in range(4))       # coefficients up to x^3 decide a and alpha
    local = a * a / (2 * 6 * alpha)
    ok &= local == Fr(45, 23) and Fr(40, 1369) * local == Fr(1800, 31487)
    # first transmission coefficient over sqrt(T): t=sqrtT[(1+z)^2/a-(1-z)^2]/[(1+z)^2/a+(1-z)^2+2(1-z^2)]
    n0, n1, d0, d1 = 1/a - 1, 2*(1/a + 1), 1/a + 3, 2*(1/a - 1)
    t1 = (n1 * d0 - n0 * d1) / d0**2
    ok &= t1 == Fr(1404, 1369) and n0 / d0 == Fr(1, 37)
    ok &= Fr("0.946607") < T * t1**2 < Fr("0.946608")
    ok &= 1 / (2 * T * t1**2) == Fr(5, 9) * Fr(1369, 1404)**2      # mu^2
    # delay of the cell: tau=(342+18X)/(325+38X+37X^2), a<=tau<A
    d = (T - a*a) / (T + a*a)
    for X in [Fr(i, 7) for i in range(-7, 8)]:
        J = (X + d)**2 + ks**2 * (1 - X*X)
        ok &= ks * (1 + d*X) / J == (342 + 18*X) / (325 + 38*X + 37*X*X)
        ok &= (342 + 18*X) - a*(325 + 38*X + 37*X*X) == (1 - X)*(Fr(495, 10) + Fr(333, 10)*X)
    q2, q1, q0 = A*37, A*38 - 18, A*325 - 342
    ok &= q2 > 0 and q1*q1 - 4*q2*q0 < 0
    # negative control: another lower delay bound must not give the same constant
    b = Fr(91, 100); ctl = b*b / (2*6*(b/12 + b**3/(4*T) - b**3/3)) == Fr(45, 23)
    report(2, ok and not ctl, "chain slope 20/361, cell curvature 207/1000, local cost 45/23, factor 1800/31487, |t_1|^2=0.946607.. (exact)")

# ---------------------------------------------------------------- claim 3: the exact rigidity identity
def random_network(rng, nf):
    """symmetric inner S=W^T diag(b0,1) W with W a product of constant unitaries and Blaschke-Potapov factors"""
    def unit():
        th, u, v, w = [mp.mpf(rng.random()) * 2 * mp.pi for _ in range(4)]
        c, s = mp.cos(th), mp.sin(th)
        return mp.matrix([[c*mp.expj(u), s*mp.expj(v)], [-s*mp.expj(w - v), c*mp.expj(w - u)]])
    zer = [mp.mpf(rng.uniform(.1, .8)) * mp.expj(rng.uniform(0, 2*math.pi)) for _ in range(nf + 1)]
    us = [unit() for _ in range(nf + 1)]
    bl = lambda w, z: (z - w) / (1 - mp.conj(w) * z)
    def S(z):
        W = us[0]
        for w, u in zip(zer[1:], us[1:]):
            W = W * mp.matrix([[bl(w, z), 0], [0, 1]]) * u
        return W.T * mp.matrix([[bl(zer[0], z), 0], [0, 1]]) * W
    mult = [1] + [2] * nf
    return S, zer, mult

def rigidity_defect(rng, nf, spoil=False):
    S0, zer, mult = random_network(rng, nf)
    D0 = S0(mp.mpf(0)); d0 = -(D0[0,0]*D0[1,1] - D0[0,1]*D0[1,0])
    rot = mp.sqrt(mp.conj(d0) / abs(d0))            # now B(0)>0
    S = lambda z: rot * S0(z)
    def B(z):
        M = S(z); return -(M[0,0]*M[1,1] - M[0,1]*M[1,0])
    r = mp.re(B(mp.mpf(0)))
    def rate(th):                                   # tau = half the phase speed of B
        return sum(k * (1 - abs(w)**2) / abs(mp.expj(th) - w)**2 for w, k in zip(zer, mult)) / 2
    grid = 4000 ; h = 2*mp.pi/grid ; deg = sum(mult)
    # increasing phase of B by integration of the exact speed, then Newton
    def nodes(target):
        res = []; prev = mp.arg(B(mp.mpf(1)) / target)
        for i in range(1, grid + 1):
            cur = mp.arg(B(mp.expj(i*h)) / target)
            if prev < 0 <= cur and cur - prev < 3:
                th = i*h
                for _ in range(8): th -= mp.arg(B(mp.expj(th)) / target) / (2*rate(th))
                res.append(th)
            prev = cur
        return res
    th1, thm = nodes(mp.mpf(1)), nodes(mp.mpf(-1))
    if len(th1) != deg or len(thm) != deg: return None
    cot = lambda y: mp.cos(y/2) / mp.sin(y/2)
    s1 = lambda th: S(mp.expj(th))[0,0]
    eps = [s1(m) / (4*rate(m)) for m in thm]
    if spoil: eps[0] *= mp.mpf("1.001")
    e = lambda th: 1j * sum(x*cot(th - m) for x, m in zip(eps, thm))
    U = lambda th: s1(th) / (1 + B(mp.expj(th)))
    c = U(mp.mpf("0.3")) - e(mp.mpf("0.3"))
    defect = max(abs(U(th) - c - e(th)) for th in (mp.mpf("1.1"), mp.mpf("2.7"), mp.mpf(5)))
    gl = [mp.im(mp.conj(c)*x) for x in eps]
    g = lambda th: sum(x*cot(th - m) for x, m in zip(gl, thm))
    c0 = mp.mpf(1)/40                               # (1-T)/4
    t2 = lambda th: abs(S(mp.expj(th))[0,1])**2
    kap0 = (abs(c)**2 - c0) / 2
    dj = [(abs(e(p))**2 + (t2(p) - mp.mpf(9)/10)/4) / 2 for p in th1]
    defect = max([defect] + [abs(g(p) - kap0 - x) for p, x in zip(th1, dj)])
    k = (1 - r) / (1 + r)
    wt = [x / (2*rate(p)) for x, p in zip(dj, th1)]
    defect = max(defect, abs(kap0 + k*sum(wt)))
    C1 = sum(gl) / k
    def rhs(th):
        ta = mp.tan(mp.arg(B(mp.expj(th))) / 2)
        return kap0 - C1*ta + ta*sum(w*cot(th - p) for w, p in zip(wt, th1))
    for th in (mp.mpf("0.77"), mp.mpf("1.9"), mp.mpf("3.3"), mp.mpf("4.6")):
        defect = max(defect, abs(g(th) - rhs(th)))
    # derivative of |t|^2 at B=1: equals 8g'-4(|e|^2)'
    p = th1[1]; f = lambda th: 8*g(th) - 4*abs(e(th))**2
    defect = max(defect, abs(mp.diff(t2, p) - mp.diff(f, p)) * mp.mpf(10)**-8)
    return defect

def claim3():
    mp.mp.dps = 30
    rng = random.Random(20261229); worst = mp.mpf(0); done = 0
    while done < 3:
        d = rigidity_defect(rng, 1 + done % 2)
        if d is None: continue
        worst = max(worst, d); done += 1
    ctl = rigidity_defect(random.Random(5), 1, spoil=True)
    ok = worst < mp.mpf(10)**-18 and ctl is not None and ctl > mp.mpf(10)**-8
    print("   largest defect %s on 3 random networks, spoiled control %s" % (mp.nstr(worst, 3), mp.nstr(ctl, 3)))
    report(3, ok, "the rigidity identity of proof.md Lemma 6 holds on random symmetric inner matrices (30-digit test, the proof is written)")

# ---------------------------------------------------------------- claim 4: the variational problem
def claim4():
    _, m, E, _ = limit_enclosure()
    ok = True
    # other periodic critical points: n>=2 periods cost n^2 E*, and mean cos=-mu needs a larger parameter
    ok &= energy_iv(m[0], 2)[0] > E[1]
    ok &= mean_iv(Fr(4, 5))[0] > 0                  # at m=0.8 the mean is still positive, so -mu needs m>0.8
    ok &= energy_iv(Fr(4, 5))[0] > E[1]             # and the energy increases with m
    # direct minimisation in Fourier space, no elliptic functions
    from scipy.optimize import minimize
    M = 96; J = 10; th = 2*np.pi*np.arange(M)/M; n = np.arange(1, J+1)
    Cn, Sn = np.cos(np.outer(th, n)), np.sin(np.outer(th, n)); mu = math.sqrt(5)/3*1369/1404
    f = lambda v: .5*float(np.sum(n*n*(v[:J]**2 + v[J:]**2)))
    gf = lambda v: np.concatenate([n*n*v[:J], n*n*v[J:]])
    def con(v):
        z = np.exp(1j*(Cn@v[:J] + Sn@v[J:])).mean(); return mu*mu - abs(z)**2
    def gcon(v):
        w = np.exp(1j*(Cn@v[:J] + Sn@v[J:])); z = w.mean()
        dz = np.concatenate([(1j*w)@Cn, (1j*w)@Sn])/M; return -2*np.real(np.conj(z)*dz)
    rng = np.random.default_rng(1); vals = []
    for _ in range(12):
        v0 = rng.normal(size=2*J)*2/np.concatenate([n, n])
        s_ = minimize(f, v0, jac=gf, constraints=[dict(type="ineq", fun=con, jac=gcon)], method="SLSQP", options=dict(maxiter=500, ftol=1e-13))
        if s_.success and con(s_.x) > -1e-9: vals.append(s_.fun)
    best = min(vals); e0 = float(E[0])
    ok &= len(vals) >= 6 and abs(best - e0) < 1e-6
    # negative control: half a period on the circle (the pinned elastica) has a quarter of the energy and is not periodic
    ok &= not abs(best - e0/4) < 1e-2
    print("   direct minimisation from %d random starts: least value %.9f, E* = %.9f" % (len(vals), best, e0))
    report(4, ok, "other critical points cost more (exact), a direct minimisation finds E* (numerical, the proof is written)")

# ---------------------------------------------------------------- claim 5: certified finite networks
def conv(p, q):
    r = [0]*(len(p) + len(q) - 1)
    for i, u in enumerate(p):
        if u:
            for j, v in enumerate(q): r[i+j] += u*v
    return r

def cos_mul(p, q):
    """product of cosine series sum p_i cos(i th), integer lists; returns twice the product"""
    r = [0]*(len(p) + len(q) - 1)
    for i, u in enumerate(p):
        if u:
            for j, v in enumerate(q):
                w = u*v; r[i+j] += w; r[abs(i-j)] += w
    return r

def lin(*tc):
    n = max(len(p) for _, p in tc); r = [0]*n
    for c, p in tc:
        for i, u in enumerate(p): r[i] += c*u
    return r

def to_bernstein(cs):
    """cosine series -> Bernstein coefficients on X in [-1,1], times a positive factor, exact integers"""
    n = len(cs) - 1
    # power basis in X by the Chebyshev recurrence
    t0 = np.array([1] + [0]*n, dtype=object); t1 = np.array([0, 1] + [0]*(n-1), dtype=object)
    P = cs[0]*t0 + cs[1]*t1
    for i in range(2, n+1):
        t2 = -t0; t2[1:] += 2*t1[:-1]; P = P + cs[i]*t2; t0, t1 = t1, t2
    # X=(u-1)/(1+u)... coefficients of sum P_i (u-1)^i (1+u)^(n-i): these are binom(n,i) b_i
    acc = np.array([0]*(n+1), dtype=object); up = np.array([1] + [0]*n, dtype=object)
    for i in range(n, -1, -1):                       # Horner in homogeneous form
        new = -acc; new[1:] += acc[:-1]              # acc*(u-1)
        acc = new + P[i]*up
        if i:
            up2 = up.copy(); up2[1:] += up[:-1]; up = up2
    L = math.factorial(n)
    return [int(acc[i]) * (L // math.comb(n, i)) for i in range(n+1)]

def positive(cs, maxdepth=60):
    """True only if the cosine series is >0 on the whole circle. Bernstein coefficients are only ever rounded down."""
    b = np.array(to_bernstein(cs), dtype=object); n = len(b) - 1; keep = 3*n + 120   # the coefficients spread over about 1.3 n bits
    def trim(v):
        s = max(abs(int(x)).bit_length() for x in v) - keep
        return v if s <= 0 else np.array([int(x) >> s for x in v], dtype=object)
    stack = [(trim(b), 0)]; boxes = 0
    while stack:
        v, dep = stack.pop(); boxes += 1
        if v.min() > 0: continue
        if v[0] <= 0 or v[n] <= 0 or dep >= maxdepth: return False, boxes
        lo = [0]*(n+1); hi = [0]*(n+1); w = v
        for i in range(n+1):                         # de Casteljau at 1/2 without divisions
            lo[i] = int(w[0]) << (n-i); hi[n-i] = int(w[-1]) << (n-i)
            if i < n: w = w[:-1] + w[1:]
        stack.append((trim(np.array(lo, dtype=object)), dep+1)); stack.append((trim(np.array(hi, dtype=object)), dep+1))
    return True, boxes

def network(N, Q, abar):
    """C=z^N Q(1/z)/Q(z) composed with the cell of parameter abar. Returns the facts used in the claim."""
    while len(Q) > 1 and Q[-1] == 0: Q = Q[:-1]
    out = {"inner": len(Q) <= N and Q[0] > sum(abs(q) for q in Q[1:])}
    d = (T - abar**2) / (T + abar**2); k = 2*T*abar / (T + abar**2); R = (1-k)/(1+k)
    out["d0"] = 0 < d < 1; out["def"] = N*N*(Fr(1, 37) - R)
    n = len(Q)
    H = [sum(Q[i]*Q[i+j] for i in range(n-j)) * (1 if j == 0 else 2) for j in range(n)]
    ZQ = [sum((i+j)*Q[i+j]*Q[i] + (i*Q[i]*Q[i+j] if j else 0) for i in range(n-j)) for j in range(n)]   # Re(zQ' conj Q)
    L = lin((N, H), (-2, ZQ))                        # phase speed of C times |Q|^2
    G = [0]*(N+1)
    for i, u in enumerate(conv(Q, Q)): G[abs(i-N)] += u   # Re(C)|Q|^2 = Re(z^-N Q^2)
    dd = d.denominator*k.denominator; di = int(d*dd); ki = int(k*dd)
    # phase speed of t: k L (H+dG)/[(G+dH)^2+k^2(H^2-G^2)]. Everything times dd^2 and the factor 2 of cos_mul
    X1 = lin((dd, G), (di, H)); X2 = lin((dd, H), (di, G))
    den = lin((1, cos_mul(X1, X1)), (ki*ki, cos_mul(H, H)), (-ki*ki, cos_mul(G, G)))
    num = [ki*v for v in cos_mul(L, X2)]
    aN, AN = a*N, A*N; q = aN.denominator*AN.denominator
    out["low"], b1 = positive(lin((q, num), (-int(aN*q), den)))
    out["up"], b2 = positive(lin((int(AN*q), den), (-q, num)))
    out["boxes"] = b1 + b2
    # coefficient N of t/sqrt(T)=(1+R)[PQ+d(Q^2+P^2)/2]/[Q^2+(1+R)dPQ+R P^2], P=z^N Q(1/z), exact integers
    P = [0]*(N+1)
    for i, u in enumerate(Q): P[N-i] = u
    P = P[:N+1]; cut = lambda p: (p + [0]*(N+1))[:N+1]
    PQ, QQ, PP = cut(conv(P, Q)), cut(conv(Q, Q)), cut(conv(P, P))
    c1, c2, c3, c4 = 1+R, (1+R)*d/2, (1+R)*d, R
    s = math.lcm(*(c.denominator for c in (c1, c2, c3, c4)))
    nu = lin((int(c1*s), PQ), (int(c2*s), QQ), (int(c2*s), PP)); de = lin((s, QQ), (int(c3*s), PQ), (int(c4*s), PP))
    y = []; pw = [1]
    for j in range(N+1): pw.append(pw[-1]*de[0])
    nz = [i for i in range(1, N+1) if de[i]]
    for j in range(N+1):
        y.append(nu[j]*pw[j] - sum(de[i]*pw[i-1]*y[j-i] for i in nz if i <= j))
    out["slot"] = T * Fr(y[N], pw[N+1])**2
    return out

BOUNDS = {64: "0.03464", 96: "0.03433", 128: "0.03417", 192: "0.03401", 256: "0.03392"}   # printed upper bounds

def direct_check(N, Q, abar):
    """double precision, straight from the matrix: unitarity, power, finite-difference delay, slot energy by FFT, determinant at 0"""
    al = float(abar); G = 128*N; th = 2*np.pi*(np.arange(G) + .5)/G; q = np.array([v/Q[0] for v in Q])
    Z = lambda z: z**N*np.polyval(q[::-1], 1/z)/np.polyval(q[::-1], z)
    def S(w):
        n = (1+w)**2/al - al/.9*(1-w)**2; d = (1+w)**2/al + al/.9*(1-w)**2 + 2*(1-w*w)
        b = ((1+w)**2/al + al/.9*(1-w)**2 - 2*(1-w*w))/d; return .5j*math.sqrt(.1)*(1+b), math.sqrt(.9)*n/d
    z = np.exp(1j*th); s, t = S(Z(z))
    unit = max(np.abs(abs(s)**2+abs(t)**2-1).max(), np.abs(s*np.conj(t)+t*np.conj(s)).max())
    ph = np.unwrap(np.angle(t)); step = 2*np.pi/G
    tot = ph[-1] - ph[0] + np.angle(t[0]/t[-1]); rate = np.diff(ph)/step/N
    tn = abs(np.mean(t*np.exp(-1j*N*th)))**2
    s0, t0 = S(0.0)
    return dict(unit=unit, pmin=(abs(t)**2).min(), wind=tot/(2*np.pi), lo=rate.min(), hi=rate.max(), slot=tn, deficit=N*N*(1/37-abs(s0*s0-t0*t0)))

def claim5(L):
    here = os.path.dirname(os.path.abspath(__file__))
    ok = True; rows = {c["N"]: c for c in json.load(open(os.path.join(here, "certificates.json")))}
    for N, bd in BOUNDS.items():
        c = rows[N]; o = network(N, list(c["Q"]), Fr(*c["abar"]))
        good = o["inner"] and o["d0"] and o["low"] and o["up"] and o["slot"] <= Fr(1, 2) and 0 < o["def"] < Fr(bd)
        ok &= good
        print("   N=%3d: N^2 Delta_N <= %s (%s), over L at most %s, |t_N|^2 < %s, boxes %d  %s" %
              (N, bd, dec(o["def"], 8, 1), dec(Fr(bd)/L[0], 4, 1), dec(o["slot"], 8, 1), o["boxes"], "ok" if good else "NOT ok"), flush=True)
    c = rows[64]; o = network(64, list(c["Q"]), Fr(*c["abar"])); v = direct_check(64, c["Q"], Fr(*c["abar"]))
    same = (v["unit"] < 1e-11 and v["pmin"] > .9-1e-11 and abs(v["wind"]-64) < 1e-9 and v["lo"] > .9-1e-9 and v["hi"] < 1.1
            and abs(v["slot"]-float(o["slot"])) < 1e-10 and abs(v["deficit"]-float(o["def"])) < 1e-9)
    ok &= same
    print("   direct matrix evaluation at N=64 agrees (double precision): %s, SAMPLED delay/N on a grid from %.7f to %.5f (not an enclosure, the certified statement is 0.9<=delay/N<=1.1)" % (same, v["lo"], v["hi"]))
    # negative controls
    c = rows[64]
    o1 = network(64, list(c["Q"]), a)                                    # no correction of the delay floor
    half = a + (Fr(*c["abar"]) - a)/2; o3 = network(64, list(c["Q"]), half)
    o2 = network(64, [1], Fr(*c["abar"]))                                # uniform grid keeps the energy in slot N
    c = rows[48]; o4 = network(48, list(c["Q"]), Fr(*c["abar"]))         # N=48 is too small, the delay exceeds 11N/10
    ctl = (not o1["low"]) and (not o3["low"]) and o2["slot"] > Fr(9, 10) and o4["low"] and not o4["up"]
    print("   controls: zero correction rejected %s, half correction rejected %s, uniform grid has slot energy above 0.9 %s, N=48 rejected by the upper delay bound %s" %
          (not o1["low"], not o3["low"], o2["slot"] > Fr(9, 10), not o4["up"]))
    report(5, ok and ctl, "explicit admissible networks with |t_N|^2<=1/2 and the printed bounds on N^2 Delta_N (exact integers)")

if __name__ == "__main__":
    L = claim1(); claim2(); claim3(); claim4(); claim5(L)
    good = len(OK) == 5 and all(OK.values())
    print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED")
    sys.exit(0 if good else 1)
