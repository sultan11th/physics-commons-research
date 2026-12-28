#!/usr/bin/env python3
"""Checker for: V(t) = stationary E log^2 R of R' = |R^{-1} e_1 + sqrt(2t) Z| has exactly one global minimizer.
Run as  python3 -I verify.py  inside the folder that contains this file and cert/ . Needs numpy, scipy (claim 5 only) and mpmath. Lemma numbers refer to proof.md."""
import json, os, sys, time
from fractions import Fraction as Fr
from math import comb
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np, mpmath
from mpmath import mp, iv
mp.dps = 40; iv.dps = 40
HERE = os.path.dirname(os.path.abspath(__file__))
def load(n): return json.load(open(os.path.join(HERE, "cert", n)))
U = 2.0**-53
REL = 2000*U            # a-priori relative rounding bound against the majorant (Lemma 12)
UP = 1 + 1e-9           # outward factor for sums of nonnegative floats
YMAX = 200.0
TSTAR = ("0.34818", "0.34822"); VMIN = ("0.558749", "0.558750"); CSTAR = ("0.10546", "0.10559"); LIM = ("2.76243", "2.76244")   # printed enclosures

# ---------- floating point exponential with a proved error bound (Lemma 12) ----------
ETAB = np.array([float(mp.exp(-mp.mpf(m)/64)) for m in range(int(YMAX*64)+2)])
def expneg(y):
    """e^{-y} for 0 <= y <= 200, relative error below 8 U."""
    m = np.rint(y*64); r = m/64 - y
    p = 1+r*(1+r/2*(1+r/3*(1+r/4*(1+r/5*(1+r/6)))))
    return ETAB[m.astype(np.int64)]*p

# ---------- exact coefficients: (1+s)^{-1} exp(-y e^{2h}/(1+s)) = e^{-y} sum F_{nk}(y) s^n h^k ----------
def fpolys(N, K):
    D = N+K+1; F = {}
    for n in range(N+1):
        F[n, 0] = [Fr((-1)**(n+i)*comb(n, i), fact(i)) if i <= n else Fr(0) for i in range(D)]
        for k in range(K):
            p = F[n, k]; q = [Fr(0)]*D
            for i in range(D):
                if i >= 1: q[i] += Fr(2*i, k+1)*p[i]
                if i+1 < D: q[i+1] -= Fr(2, k+1)*p[i]
                else: assert p[i] == 0
            F[n, k+1] = q
    M = np.array([[[float(c) for c in F[n, k]] for k in range(K+1)] for n in range(N+1)])
    return M
def fact(i):
    r = 1
    for j in range(2, i+1): r *= j
    return r
def tail_sums(r, s, N, K, D):
    """Upper bounds, for m = 0,1,2, of sum over (n,k) outside [0,N]x[0,K] of (n+D)^m * 2 (2r)^n (2s)^k,
    plus the k > K tail of the inverse term."""
    a = 2*r*UP; b = 2*s*UP; assert a < 0.25 and b < 0.25
    n = np.arange(0, 200.0); an = a**n; kt = b**(K+1)/(1-b); ka = 1/(1-b); out = []
    for m in range(3):
        w = (n+D)**m if m else np.ones_like(n)
        out.append(float((2*(w*an)[:N+1].sum()*kt + 2*(w*an)[N+1:].sum()*ka)*1.001 + kt*max(D, 1)**m)*UP)
    return out

class Kernel:
    """Taylor data of rho(x,t) = x^2 - H_t f(e^x) + f(e^{-x}), f = sum_j c_j(T) exp(-r^2/b_j), t = tc + w T."""
    def __init__(s, N, K, logd, X):
        s.N, s.K, s.d, s.logd = N, K, 2.0**-logd, logd
        s.F = fpolys(N, K); s.Fa = np.abs(s.F)
        L = int(X*2**(logd-1)); s.x0 = np.arange(-L, L+1)*(2*s.d); s.X = X
        s.v = np.array([float(mp.exp(2*mp.mpf(float(x)))) for x in s.x0])
        s.vi = s.v[::-1].copy()
        s.pw = np.arange(N+K+1)
        cap = float((s.Fa*YMAX**s.pw).sum(-1).max())*float(mp.exp(-YMAX))*UP     # rounded up by the factor UP
        s.extra = (4*cap+1e-290)*UP
    def table(s, y, nmax):
        """values and majorants, arrays [n][k][points]"""
        y = np.minimum(y, YMAX); e = expneg(y); Y = np.empty((len(s.pw),)+y.shape); Y[0] = e
        for i in s.pw[1:]: Y[i] = Y[i-1]*y
        sh = y.shape; Y = Y.reshape(len(s.pw), -1); q = (nmax+1)*(s.K+1)
        A = (s.F[:nmax+1].reshape(q, -1)@Y).reshape((nmax+1, s.K+1)+sh)
        B = (s.Fa[:nmax+1].reshape(q, -1)@Y).reshape((nmax+1, s.K+1)+sh)
        return A, B
    def coeffs(s, b, c, tc, w, y1, y2):
        """Coefficient arrays E[m][k][x] of  -H_t f + f(1/.)  in T^m H^k (h = d H) and error bounds."""
        P = len(c); N, K = s.N, s.K; B = b+4*tc; r = 4*w/B; pre = b/B
        nx = len(y1); E = np.zeros((N+P, K+1, nx)); G = np.zeros_like(E)
        A, Aa = s.table(y1, N); dk = np.array([2.0**(-s.logd*k) for k in range(K+1)])
        rn = np.ones_like(r)
        for n in range(N+1):
            if n: rn = rn*r                          # plain products, so that the rounding count of Lemma 12 applies
            for p in range(P):
                g = c[p]*pre*rn
                E[n+p] -= (A[n]@g)*dk[:, None]; G[n+p] += (Aa[n]@np.abs(g))*dk[:, None]
        if y2 is not None:
            A, Aa = s.table(y2, 0); sg = (-1.0)**np.arange(K+1)
            for p in range(P):
                E[p] += (A[0]@c[p])*(dk*sg)[:, None]; G[p] += (Aa[0]@np.abs(c[p]))*dk[:, None]
        C = float(np.abs(c).sum())
        return E, G*REL*UP + s.extra*C, C
    def cell(s, b, c, tc, w, v=None):
        """E, error for the complete rho (minus v(T) if given), all x cells."""
        B = b+4*tc
        Es, Gs = [], []
        for a in range(0, len(s.x0), 128):
            q = slice(a, a+128)
            E, G, C = s.coeffs(b, c, tc, w, s.v[q][:, None]/B, s.vi[q][:, None]/b); Es.append(E); Gs.append(G)
        E = np.concatenate(Es, 2); G = np.concatenate(Gs, 2)
        E[0, 0] += s.x0**2; E[0, 1] += 2*s.x0*s.d; E[0, 2] += s.d**2; G[0] += 8*U*(s.x0**2+1+2*np.abs(s.x0))
        if v is not None:
            for m, vm in enumerate(v): E[m, 0] -= vm; G[m, 0] += 8*U*(abs(vm)+np.abs(E[m, 0]))
        rem = tail_sums(w/tc*UP, s.d, s.N, s.K, len(c)-1)
        return E, G, C, rem

# ---------- outer cells: lower bound of V on [t1,t2] (Lemmas 5 and 13) ----------
def lower_bound(ker, cell, ratio=0.04):
    t1, t2 = cell["t1"], cell["t2"]; b = np.array(cell["b"]); c0 = np.array(cell["c"])
    T1, T2 = Fr(t1), Fr(t2); ns = int(np.ceil((t2-t1)/(t1+t2)/ratio)); best = np.inf
    assert len(c0) == 3 and (b > 0).all()
    for i in range(ns):
        # subcell in the variable S of the cell: S = S0 + h T. Its half width is enlarged by 1e-12 to cover rounding
        S0 = (2*i+1)/ns-1; h = 1/ns
        tc = float((T1+T2)/2+(T2-T1)/2*Fr(S0)); w = float((T2-T1)/2/ns)*(1+1e-12)+1e-15
        # the certificate function on the subcell is any quadratic in T. Its coefficients are the floats below
        c = np.array([c0[0]+S0*c0[1]+S0*S0*c0[2], h*c0[1]+2*S0*h*c0[2], h*h*c0[2]])
        E, G, C, rem = ker.cell(b, c, tc, w)
        L = E[0, 0]-(np.abs(E).sum((0, 1))-np.abs(E[0, 0]))*UP-G.sum((0, 1))*UP-C*rem[0]*UP-1e-12
        best = min(best, float(L.min()))
        # |x| > X
        X = ker.X; ex = float(mp.exp(-2*X))*UP
        E, G, C = ker.coeffs(b, c, tc, w, np.zeros((1, len(b))), None)
        left = float((np.abs(E[:, 0]).sum()+G[:, 0].sum()+C*rem[0])*UP)
        ca = np.abs(c).sum(0); left += float((ca*ex/b).sum())*UP + C*1e-80
        right = float((np.abs(c.sum(1)).sum()+1e-12*C+(ca*ex/b).sum())*UP) + C*1e-80
        assert float(mp.exp(2*X))/(b.max()+4*t2) > 190
        best = min(best, X*X-left-1e-9, X*X-right-1e-9)
    return best, ns

# ---------- small t: exact rational polynomials (Lemma 7) ----------
def padd(p, q, a=1, b=1):
    n = max(len(p), len(q)); return [a*(p[i] if i < len(p) else 0)+b*(q[i] if i < len(q) else 0) for i in range(n)]
def pmul(p, q):
    r = [Fr(0)]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q): r[i+j] += x*y
    return r
def pder(p): return [i*p[i] for i in range(1, len(p))] or [Fr(0)]
def lap(p): return pmul([Fr(1), Fr(-2), Fr(1)], pder(pmul([Fr(1), Fr(0), Fr(-1)], pder(p))))
def legendre(n):
    a, b = [Fr(1)], [Fr(0), Fr(1)]
    if n == 0: return a
    for k in range(1, n): a, b = b, padd(pmul([Fr(0), Fr(2*k+1, k+1)], b), a, 1, -Fr(k, k+1))
    return b
def small_t(cert, goal=0.562, M=2**16):
    t0 = Fr(cert["t0"]); G = [Fr(0)]; H = [Fr(0)]
    for n, a in cert["G"].items(): assert int(n) % 2 == 0; G = padd(G, legendre(int(n)), 1, Fr(a, cert["den"]))
    for n, a in cert["H"].items(): assert int(n) % 2 == 1; H = padd(H, legendre(int(n)), 1, Fr(a, cert["den"]))
    LG = lap(G); L2G = lap(LG); LH = lap(H)
    R0 = padd(LG, H, 1, 2); R1 = padd(L2G, LH, Fr(1, 2), 1)
    Q0 = R0; Q1 = padd(R0, R1, 1, t0); Q2 = [q/2 for q in lap(LH)]; Q3 = padd(lap(L2G), lap(LH), Fr(1, 4), Fr(1, 2))
    polys = []
    for q in (Q0, Q1, Q2, Q3):                      # scale to integers in the variable z = i/M
        den = 1
        for a in q: den = den*a.denominator//gcd(den, a.denominator)
        n = len(q)-1; polys.append(([int(a*den)*M**(n-j) for j, a in enumerate(q)], den*M**n))
    def taylor(q, i):                               # integers T_k with p((i+e)/M) = sum T_k e^k / den
        a = q[::-1]; out = []
        while a:
            for j in range(1, len(a)): a[j] += i*a[j-1]
            out.append(a.pop())
        return out
    # cells |z - i/M| <= 1/M at the finest level M, coarser cells |z - i/M| <= e/M are bisected when too rough
    def upper(j, i, e):
        q, den = polys[j]; T = taylor(q, i)
        return Fr(T[0]+sum(abs(a)*e**k for k, a in enumerate(T) if k), den)
    e0 = M//256; start = [(i, e0) for i in range(-M+e0, M, 2*e0)]; S = Fr(0)
    for i, e in start: S = max(S, upper(2, i, e), upper(3, i, e))
    best = None; stack = start[:]; count = 0
    while stack:
        i, e = stack.pop(); m = max(abs(i)-e, 0); at = iv.log(iv.mpf(M+m)/iv.mpf(M-m))/2; sq = at*at
        val = min((sq-up_iv(upper(j, i, e)+(t0*t0*S if j else 0))).a for j in (0, 1))
        if val < goal and e > 1: stack += [(i-e//2, e//2), (i+e//2, e//2)]; continue
        count += 1; best = val if best is None or val < best else best
    return best, float(S), count
def gcd(a, b):
    while b: a, b = b, a % b
    return a
def up_iv(f): return iv.mpf(f.numerator)/iv.mpf(f.denominator)

# ---------- constants of the perturbation bound (Lemma 9), valid for all t in [t1,t2] ----------
def constants(t1, t2):
    lo, hi = iv.mpf(t1), iv.mpf(t2); sp = iv.sqrt(iv.pi); one = iv.mpf(1)
    il = 1/iv.sqrt(lo); sh = iv.sqrt(hi)
    B = sp/2*il; A = sp*sh+B; p = A+B; kap = 1-iv.exp(-1/(4*lo))
    G = 2+(A+2*p+4*p/(1-kap))/2
    q1 = (2/iv.e+(2*sh+3*sp/4*il)/2)/lo
    q2 = (2+(4*sh+15*sp/4*il)/2)/lo**2
    f = lambda z: float(z.b)*UP
    return dict(p=f(p), kap=f(kap), G=f(G), q1=f(q1), q2=f(q2), d10=f(p*q1*G), d11=f(p),
                d20=f(2*p*q1*q1*G*G+p*q2*G), d21=f(2*p*q1*G), d22=f(p))

def central(ker, b, cell):
    """sup |eps|/W, |eps_t|/W, |eps_tt|/W on the cell, and the resulting bounds for V, V', V''."""
    tc, w = cell["tc"], cell["w"]; c = np.array(cell["c"]); v = cell["v"]
    E, G, C, rem = ker.cell(b, c, tc, w, v); M = np.arange(E.shape[0], dtype=float); D = len(c)-1
    X = ker.X; eta = []
    ax = np.abs(ker.x0); W = np.array([float(mp.exp(mp.mpf(float(a)))+mp.exp(-mp.mpf(float(a)))) for a in ax])*(1-2*ker.d)
    S = np.abs(E).sum(1)+G.sum(1); vs = sum(abs(q) for q in v)
    n = np.arange(200.0); a = 2*w/tc*UP
    for m in range(3):
        f = M**0 if m == 0 else (M if m == 1 else M*(M-1))
        mid = float((((f[:, None]*S).sum(0)+C*rem[m])/W).max())
        t = 2*C*float(((n+D)**m*a**n).sum())*1.001+C*max(D, 1)**m+vs*max(D, 1)**m+(X*X if m == 0 else 0)
        eta.append(max(mid, t*float(mp.exp(-X)))/w**m*UP*(1+1e-7))   # 1e-7 covers |T| <= 1+1e-10
    k = constants(tc-w-1e-12, tc+w+1e-12)
    V2low = (2*v[2]-sum(m*(m-1)*abs(v[m]) for m in range(3, len(v)))*UP)/w**2-1e-6
    err0 = k["p"]*eta[0]*UP; err1 = (k["d10"]*eta[0]+k["d11"]*eta[1])*UP
    err2 = (k["d20"]*eta[0]+k["d21"]*eta[1]+k["d22"]*eta[2])*UP
    return dict(tc=tc, w=w, v=v, eta=eta, err0=err0, err1=err1, err2=err2, V2=V2low-err2, k=k)
def vpoly(cell, t, der=0):
    """interval value of v or v' at the exact number t"""
    T = (iv.mpf(t)-iv.mpf(cell["tc"]))/iv.mpf(cell["w"]); s = iv.mpf(0)
    for m, a in enumerate(cell["v"]):
        if der == 0: s += iv.mpf(a)*T**m
        elif m: s += m*iv.mpf(a)*T**(m-1)/iv.mpf(cell["w"])
    return s

def pde_moment(A, t, N, nt):
    """Legendre modes a_n = <P_n(u)> of omega p_th = d_u{(1-u^2)(p_u - A sin(th) p)} with lambda tuned to t_A = t.
    Floating point TR-BDF2 steps over half periods. Returns E artanh(u)^2 at a zero of the field."""
    from scipy.linalg import solve_banded
    from scipy.special import ive
    from scipy.optimize import brentq
    lam = brentq(lambda l: np.log(np.pi*l/(2*A)*ive(0, 2*l))+2*l-np.log(t), .05, 40); om = A/lam
    n = np.arange(N+1.0); D = n*(n+1)/om; C = A*n*(n+1)/(2*n+1)/om; h = np.pi/nt; g = 2-2**.5; sg = (-1.0)**n
    def rhs(th, a):
        r = -D*a; r[1:] += np.sin(th)*C[1:]*a[:-1]; r[:-1] -= np.sin(th)*C[:-1]*a[1:]; return r
    def solve(th, c, b):
        ab = np.zeros((3, N+1)); ab[1] = 1+c*D; ab[2, :-1] = -c*np.sin(th)*C[1:]; ab[0, 1:] = c*np.sin(th)*C[:-1]
        return solve_banded((1, 1), ab, b)
    a = np.zeros(N+1); a[0] = 1
    for _ in range(9):
        for i in range(nt):
            th = i*h-np.pi/2
            m = solve(th+g*h, g*h/2, a+g*h/2*rhs(th, a))
            a = solve(th+h, (1-g)/(2-g)*h, m/(g*(2-g))-a*(1-g)**2/(g*(2-g)))
        a = a*sg                                     # half turn relation
    x, w = np.polynomial.legendre.leggauss(1500)
    return float((w*np.polynomial.legendre.legval(x, a*(2*n+1)/2)*np.arctanh(x)**2).sum())

def e3(z):
    """positive number as d.dde-xx rounded up"""
    q = Fr(float(z)); e = 0
    while q < 1: q *= 10; e += 1
    while q >= 10: q /= 10; e -= 1
    m = -((-q.numerator*100)//q.denominator); return "%d.%02de%+03d" % (m//100, m % 100, -e)
def dn(z, up, d=10):
    """end point of an interval as a decimal with d digits after the point, rounded down or up"""
    p, q = mp.mpf(z), mp.mpf(10)**d; n = int(mp.ceil(p*q) if up else mp.floor(p*q))
    return "%s%d.%0*d" % ("-" if n < 0 else "", abs(n)//10**d, d, abs(n) % 10**d)
def box(i, d=10): return "[%s, %s]" % (dn(mp.mpf(i.a.a if hasattr(i.a, "a") else i.a), 0, d), dn(mp.mpf(i.b.b if hasattr(i.b, "b") else i.b), 1, d))
def f6(z, up): 
    """decimal string with 6 digits rounded down or up"""
    q = Fr(float(z))*10**6; n = -((-q.numerator)//q.denominator) if up else q.numerator//q.denominator
    return "%s%d.%06d" % ("-" if n < 0 else "", abs(n)//10**6, abs(n) % 10**6)

if __name__ == "__main__":
    T0 = time.time(); ok = {}
    def say(n, good, txt): ok[n] = bool(good); print("CLAIM %d: %s  %s" % (n, "PASS" if good else "FAIL", txt), flush=True)
    def info(txt): print("   "+txt+"  [%.0fs]" % (time.time()-T0), flush=True)
    # ---- claim 1: 0 < t <= 1/2000
    sm = load("small.json"); t0 = Fr(sm["t0"]); lb, S, cnt = small_t(sm); lb = float(mp.mpf(lb.a))*(1-1e-15)
    info("small t: V >= %s on (0, %s], remainder constant S <= %s, %d cells" % (f6(lb, 0), t0, f6(S*UP, 1), cnt))
    say(1, lb > 0.561 and t0 == Fr(1, 2000), "V(t) > 0.561 for 0 < t <= 1/2000 (exact polynomials, Lemma 7)")
    # ---- claim 2: outer cells and t >= 2
    kers = [(Kernel(7, 4, 8, 9), .04), (Kernel(7, 4, 9, 9), .02), (Kernel(7, 4, 10, 9), .01)]; outer = load("outer.json")["cells"]; low = []
    for cl in outer:
        for ker, ratio in kers:
            L, ns = lower_bound(ker, cl, ratio)
            if L >= 0.562: break
        low.append(L); info("cell [%g, %g], %d subcells: V >= %s" % (cl["t1"], cl["t2"], ns, f6(L, 0)))
    left = [c for c in outer if c["t2"] <= .25]; right = [c for c in outer if c["t1"] >= .45]
    chain = lambda q, a, z: q[0]["t1"] <= a and q[-1]["t2"] >= z and all(q[i]["t2"] >= q[i+1]["t1"] for i in range(len(q)-1))
    cover = len(left)+len(right) == len(outer) and chain(left, .0005, .25) and chain(right, .45, 2.0)
    # decimal end points are doubles. The enlargement of w by more than 1e-15 in lower_bound covers their rounding
    cover = cover and Fr(left[0]["t1"]) <= t0+Fr(1, 10**16) and Fr(right[0]["t1"]) <= Fr(9, 20)+Fr(1, 10**16)
    big = ((iv.log(iv.mpf(8))-iv.euler)/2)**2
    say(2, cover and min(low) > 0.559 and big.a > 0.564,
        "V(t) > 0.559 on [1/2000, 1/4] and [9/20, 2] (min %s), V(t) > 0.564 for t >= 2" % f6(min(low), 0))
    # ---- claim 3: convexity on [1/4, 9/20]
    kc = Kernel(11, 8, 6, 32); cen = load("central.json"); b = np.array(cen["b"]); R = []
    for cl in cen["cells"]:
        r = central(kc, b, cl); R.append(r)
        info("center %.3f: |eps|/W <= %s, |V-v| <= %s, |V'-v'| <= %s, |V''-v''| <= %s, V'' >= %s" % (r["tc"], e3(r["eta"][0]), e3(r["err0"]), e3(r["err1"]), e3(r["err2"]), f6(r["V2"], 0)))
    # each cell is proved for |T| <= 1+1e-10, that is 1e-12 beyond its ends, which covers the rounding of the end points
    ends = [(Fr(r["tc"])-Fr(r["w"]), Fr(r["tc"])+Fr(r["w"])) for r in R]; gap = Fr(1, 10**12)
    cover3 = ends[0][0] <= Fr(1, 4)+gap and ends[-1][1] >= Fr(9, 20)-gap and all(ends[i][1] >= ends[i+1][0]-gap for i in range(len(R)-1))
    v2 = min(r["V2"] for r in R)
    say(3, cover3 and v2 > 0.85 and max(r["eta"][0] for r in R) < 2.61e-8, "V'' > 0.85 on [1/4, 9/20] (computed lower bound %s), residual below 2.61e-8 W" % f6(v2, 0))
    # ---- claim 4: the minimizer
    r = [q for q in R if q["tc"]-q["w"] < 0.3482 < q["tc"]+q["w"]][0]; cl = r
    a, z = TSTAR; da = vpoly(r, a, 1)+iv.mpf([-r["err1"], r["err1"]]); dz = vpoly(r, z, 1)+iv.mpf([-r["err1"], r["err1"]])
    # minimum value: V(a) >= min V >= V(a) - |V'(a)| (z - a) by convexity
    va = vpoly(r, a)+iv.mpf([-r["err0"], r["err0"]]); mlow = (va-abs(da)*(iv.mpf(z)-iv.mpf(a))).a; mup = va.b
    cst = iv.log(4*iv.sqrt(2/iv.pi)*iv.mpf([iv.mpf(a).a, iv.mpf(z).b]))
    inside = Fr(r["tc"])-Fr(r["w"]) < Fr(a) < Fr(z) < Fr(r["tc"])+Fr(r["w"])
    info("V'(%s) in %s, V'(%s) in %s" % (a, box(da), z, box(dz))); info("min V in %s, c_* in %s" % (box(iv.mpf([mlow.a, mup.b])), box(cst)))
    good4 = inside and da.b < 0 and dz.a > 0 and mlow.a > iv.mpf(VMIN[0]).b and mup.b < iv.mpf(VMIN[1]).a and cst.a > iv.mpf(CSTAR[0]).b and cst.b < iv.mpf(CSTAR[1]).a
    good4 = good4 and iv.mpf(VMIN[1]).b < 0.559
    lim = 2*(iv.pi**2/12+iv.mpf([mlow.a, mup.b])); good4 = good4 and lim.a > iv.mpf(LIM[0]).b and lim.b < iv.mpf(LIM[1]).a
    say(4, good4 and ok[1] and ok[2] and ok[3], "V has exactly one global minimizer t_*, %s < t_* < %s, %s < V(t_*) < %s, %s < log(4 sqrt(2/pi) t_*) < %s, %s < 2(pi^2/12+V(t_*)) < %s" % (a, z, *VMIN, *CSTAR, *LIM))
    # ---- negative controls, every one must be rejected by the same routines
    bad = [c for c in outer if c["t1"] == .45][0]; m = {**bad, "c": [list(q) for q in bad["c"]]}
    j = max(range(len(m["b"])), key=lambda i: abs(m["c"][0][i])); m["c"][0][j] *= 1.05
    n1 = lower_bound(*kers[1][:1], m, .02)[0]                      # one coefficient changed by 5 percent
    n2 = lower_bound(kers[1][0], {**bad, "t1": .34, "t2": .36}, .02)[0]   # certificate used at the minimizer, where the bound is false
    n3 = small_t({**sm, "t0": "1/50"}, M=2**10)[0]; n3 = float(mp.mpf(n3.a))    # small t certificate stretched to 1/50
    mid = cen["cells"][4]; n4 = central(kc, b, {**mid, "c": [mid["c"][0]]+[[0.0]*len(b)]*(len(mid["c"])-1)})["V2"]   # no t dependence
    n5 = central(kc, b, {**mid, "c": [[q*(1+1e-3*(i == 150)) for i, q in enumerate(mid["c"][0])]]+mid["c"][1:]})["V2"]
    info("rejected values: %.4f %.4f %.4f (need > 0.559), %.3g %.3g (need > 0.85)" % (n1, n2, n3, n4, n5))
    ok["controls"] = n1 < 0.559 and n2 < 0.55874 and n3 < 0.559 and n4 < 0.85 and n5 < 0.85
    print("NEGATIVE CONTROLS: %s  five corrupted or misplaced certificates are rejected" % ("PASS" if ok["controls"] else "FAIL"))
    # ---- claim 5: numerical consistency of the reduction with the Smoluchowski equation. Not a proof step
    q3 = pde_moment(1e3, .35, 160, 1500); q4 = pde_moment(1e4, .35, 320, 4000)
    v35 = sum(a*((.35-r["tc"])/r["w"])**m for m, a in enumerate(r["v"]))
    info("E artanh(u)^2 at a field zero for t_A = 0.35: %.6f (A = 10^3), %.6f (A = 10^4), V(0.35) = %.6f" % (q3, q4, v35))
    say(5, ok[4] and abs(q3-v35) < 0.01 and abs(q4-v35) < 0.0015, "numerical consistency only: the periodic Smoluchowski solution at A = 10^3, 10^4 has E artanh(u)^2 within 0.01, 0.0015 of V(0.35). "
        "This does not test the value of c_*, which only shows up as A tends to infinity. The existence of c_* follows from claim 4 by the written proof of Theorem A, which no program checks")
    print("total %.0fs" % (time.time()-T0)); sys.exit(0 if all(ok.values()) else 1)
