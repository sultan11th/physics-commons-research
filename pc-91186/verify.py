#!/usr/bin/env python3
"""Checker for: bounded detunings reach the ideal subradiant exponent (quarter-wave chain).
Run: python3 -I verify.py   (from inside out/)   needs mpmath only.
RIGOROUS parts use exact integers and outward rounded intervals (mpmath.iv).
TEST parts compare a statement of proof.md with high precision numbers. They support the proof and do not replace it."""
import json, os, sys, time, random
from fractions import Fraction as Fr
from operator import mul
from mpmath import mp, mpf, mpc, iv

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time(); LINES = []; STATE = {}
def say(s): print(s, flush=True)
def check(claim, name, ok, info=""):
    STATE.setdefault(claim, []).append(bool(ok))
    say(f"  [{claim}] {'ok  ' if ok else 'BAD '} {name}{'  ' + info if info else ''}")
def lo(x): return mp.make_mpf(x._mpi_[0])      # exact endpoints, no rounding
def hi(x): return mp.make_mpf(x._mpi_[1])
def frac(x):                                   # exact value of an mpf
    s, m, e, _ = x._mpf_; v = Fr(int(m))*(Fr(2)**e); return -v if s else v

# ---------- construction (proof.md Section 3), not trusted by the certificates ----------
def base(r):
    """integer coefficients of S = F^n + (z/F)^n, n = 4r"""
    A, B = [2], [2, 2, 2]
    for h in range(1, 2*r):
        C = [0]*(2*h+3)
        for i, v in enumerate(B):
            v *= 2; C[i] += v; C[i+1] += v; C[i+2] += v
        for i, v in enumerate(A): C[i+2] -= v
        A, B = B, C
    return B

def design(r, K, t, rhofac=1):
    """returns (c, rho, kappa, a, E) in floating point with many digits"""
    n = 4*r; D = n+2*K; a = base(r)
    mp.dps = int(D/2*float(mp.log10(12*n/K))+D)+50
    nu = mpf(K*(D-K))/D
    kap = nu*mp.fsum(mpf((-1)**l*v)/(l+K) for l, v in enumerate(a))
    e = [mpf(0)]*(D+1)
    for l, v in enumerate(a):
        p = l+K; e[p] = mpf(v*(p-K)*(D-p-K))/(p*(D-p))
    def f(x):
        y = mpf(0)
        for v in reversed(e[K:n+K+1]): y = y*x+v
        return y*x**K-kap*(1+x**D)
    P = mp.prec; mp.prec = 2*n+100
    a0, b0 = mpf(0), mpf(1)
    for _ in range(60):
        m = (a0+b0)/2
        if f(m) > 0: b0 = m
        else: a0 = m
    mp.prec = P; x0, x1 = a0, b0; f0, f1 = f(x0), f(x1)
    for _ in range(40):
        if f1 == f0: break
        x2 = x1-f1*(x1-x0)/(f1-f0); x0, f0, x1 = x1, f1, x2; f1 = f(x1)
        if abs(x1-x0) < mpf(2)**(20-P): break
    rho = x1*rhofac; w = rho+1/rho; h = (D-2)//2; c = [kap]
    for j in range(1, h+1): c.append(w*c[-1]-(c[-2] if j > 1 else 0)-e[j])
    c = c+c[:h][::-1]
    for _ in range(t): c = [x+y for x, y in zip(c+[mpf(0)], [mpf(0)]+c)]
    E = [-v for v in e]; E[0] += kap; E[D] += kap
    return c, rho, kap, a, E

def to_int(c, shift=40):
    s = mpf(2)**shift; v = [int(mp.floor(x*s)) for x in c]; N = len(v)
    return [v[min(i, N-1-i)] for i in range(N)]

# ---------- rigorous certificate for an integer vector ----------
def certify(c):
    """c: positive palindromic integers. With d_j = -(Jc)_j/c_j (exact reals), the vector (-1)^j c_j is in the kernel of
    Re-type part of H, and proof.md Lemma 2 gives an eigenvalue with 0 < width <= N g(c)/|c|^2.
    Returns upper bounds for spread and for that width, and structure flags."""
    N = len(c); assert min(c) > 0 and c == c[::-1]
    lc = all(c[i]*c[i] >= c[i-1]*c[i+1] for i in range(1, N-1))
    s = max(c).bit_length()+80; one = 1 << s; tot = sum(c)
    # J_q = -(12/pi^3)(-1)^{q/2}/q^3 (q even), (6/pi^2)(-1)^{(q-1)/2}/q^2 (q odd). |stored - true*2^s| < 1
    X = [0]+[(-(-1)**(q//2)*(one//q**3) if q % 2 == 0 else 0) for q in range(1, N)]
    Y = [0]+[((-1)**((q-1)//2)*(one//q**2) if q % 2 else 0) for q in range(1, N)]
    WX, WY = X[:0:-1]+X, Y[:0:-1]+Y
    iv.dps = 50; k3 = 12/iv.pi**3; k2 = 6/iv.pi**2; dmin = dmax = dlo = dhi = None
    for j in range((N+1)//2):
        o = N-1-j
        x = sum(map(mul, WX[o:o+N], c)); y = sum(map(mul, WY[o:o+N], c))
        den = iv.mpf(one*c[j])
        d = -(k3*iv.mpf([x-tot, x+tot])+k2*iv.mpf([y-tot, y+tot]))/den
        dmin = lo(d) if dmin is None else min(dmin, lo(d)); dmax = hi(d) if dmax is None else max(dmax, hi(d))
        dlo = lo(d) if dlo is None else max(dlo, lo(d)); dhi = hi(d) if dhi is None else min(dhi, hi(d))
    spread = hi(iv.mpf(dmax)-iv.mpf(dmin)); smin = lo(iv.mpf(dlo)-iv.mpf(dhi))
    # g = sum Gamma_{j-k} c_j c_k. Gamma_0=1, q even: -(12/pi^2)(-1)^{q/2}/q^2, q odd: -(24/pi^3)(-1)^{(q-1)/2}/q^3
    ac = [sum(map(mul, c[q:], c)) for q in range(N)]
    x = sum(-(-1)**((q-1)//2)*(ac[q]*one//q**3) for q in range(1, N, 2))
    y = sum(-(-1)**(q//2)*(ac[q]*one//q**2) for q in range(2, N, 2))
    iv.dps = int(1.2*N)+60
    g = iv.mpf(ac[0])+2*(24/iv.pi**3*iv.mpf([x-N, x+N])+12/iv.pi**2*iv.mpf([y-N, y+N]))/iv.mpf(one)
    w = N*g/iv.mpf(ac[0]); wup = hi(w); pos = lo(w) > 0
    iv.dps = 50
    return dict(N=N, lc=lc, spread=spread, spread_low=smin, width=wup, wpos=pos)

def up(x, k):            # decimal string rounded up
    q = -((-frac(x)*10**k)//1); return f"{int(q)//10**k}.{int(q)%10**k:0{k}d}"

def interval_selftest():
    rnd = random.Random(3); bad = 0
    for dps in (50, 300):
        iv.dps = dps
        for _ in range(300):
            a, b = rnd.getrandbits(rnd.choice([5, 200, 3000]))+1, rnd.getrandbits(rnd.choice([5, 200, 3000]))+1; w = rnd.getrandbits(40)
            x, y = iv.mpf([a-w, a+w]), iv.mpf(b); ends = [Fr(a-w), Fr(a+w)]
            for z, vals in ((x*y, [q*b for q in ends]), (x/y, [q/b for q in ends]), (x+y, [q+b for q in ends]), (x-y, [q-b for q in ends]), (-x, [-q for q in ends])):
                if not (frac(lo(z)) <= min(vals) and max(vals) <= frac(hi(z))): bad += 1
        mp.dps = dps+50
        for f, g in ((iv.exp, mp.exp), (iv.log, mp.log), (iv.sqrt, mp.sqrt)):
            for q in [Fr(1, 10**9), Fr(1, 3), Fr(7, 5), Fr(301, 7)]+[Fr(rnd.randrange(1, 10**6), rnd.randrange(1, 10**5)) for _ in range(40)]:
                z = f(iv.mpf(q.numerator)/q.denominator); v = g(mpf(q.numerator)/q.denominator)
                if not lo(z) <= v <= hi(z): bad += 1
        if not lo(iv.pi) <= +mp.pi <= hi(iv.pi): bad += 1
    return bad

def upsci(x, digits=4):  # positive mpf as d.ddde-k, rounded up exactly
    v = frac(x); e = int(mp.floor(mp.log10(x)))
    while v >= Fr(10)**(e+1): e += 1
    while v < Fr(10)**e: e -= 1
    m = int(-((-v/Fr(10)**(e-digits+1))//1))
    if m == 10**digits: m //= 10; e += 1
    s = str(m); return f"{s[0]}.{s[1:]}e{e:+d}"

# ---------- 1. constants of the theorems, intervals ----------
def constants():
    check(1, "interval arithmetic self test against exact fractions and longer precision", interval_selftest() == 0); mp.dps = 60
    say("1. Constants used in proof.md (intervals)")
    iv.dps = 50; pi = iv.pi; a = pi/2; L = iv.log(1+iv.sqrt(2)); e = iv.exp(1); ln = iv.log
    k = 12/pi**3
    z3 = sum(iv.mpf(1)/iv.mpf(i)**3 for i in range(1, 2001))+iv.mpf(1)/(2*iv.mpf(2000)**2)   # upper bound of zeta(3)
    sig = iv.mpf(3)/4+k*z3/8
    check(1, "sum |J_q| <= 0.8082", hi(sig) <= lo(iv.mpf('0.8082')), mp.nstr(hi(sig), 8))
    check(1, "arc weight: (12/pi^3)(a^3/3) = 1/2", abs(hi(k*a**3/3)-mpf(1)/2) < mpf(10)**-40)
    check(1, "(12/pi^3)*5.5 <= 2.13", hi(k*iv.mpf('5.5')) <= lo(iv.mpf('2.13')))
    check(1, "(12/pi^3)(1+a^2/2) <= 0.87", hi(k*(1+a**2/2)) <= lo(iv.mpf('0.87')))
    c0 = k*(1+iv.mpf('5.5')*a**2)+1+iv.sqrt(2)+2*iv.mpf('0.8082')
    check(1, "constant term <= 9.7", hi(c0) <= lo(iv.mpf('9.7')), mp.nstr(hi(c0), 8))
    x = iv.mpf(1)/12
    check(1, "x e^x < 1/(4e) at x=1/12, so rho > K/(12n)", hi(x*iv.exp(x)) < lo(1/(4*e)))
    q = ln(2)/2-(1+ln(20))/20
    check(1, "(1/2)ln2-(1+ln20)/20 >= 0.1467", lo(q) >= hi(iv.mpf('0.1467')))
    s8 = iv.sqrt(8)
    check(1, "arc maximum <= c_0 at n=40", lo(iv.exp(iv.mpf('0.1467')*40)/2) >= hi(s8*(2+2*pi*2)))
    check(1, "arc maximum <= c_0 for n>40 (slopes at n=40)", lo(iv.mpf('0.1467')*iv.exp(iv.mpf('0.1467')*40)/2) >= hi(s8*2*pi/20))
    check(1, "sqrt8 (2+2 pi K) <= 24 K for K>=1", hi(s8*(2+2*pi)) <= 24)
    check(1, "1/(2*1.21) >= 0.4 and 576*144/0.16 = 518400", Fr(1, 2)*Fr(100, 121) >= Fr(2, 5) and Fr(576*144*100, 16) == 518400)
    f40 = Fr(100, 121)*Fr(12, 5)**40/41
    check(1, "root rho<1 exists at n=40, ratio grows after", f40 > 4*2**20 and Fr(144, 25) > 4 and lo(iv.exp(L)) > mpf('2.4')
          and Fr(12, 5)**2*41 > 2*43*1)
    check(2, "N>=552 gives K<=n/20 for b<=1/24", Fr(11*552, 240)-Fr(3, 10) >= Fr(552, 24)+2)
    kap = 2/pi**3
    check(3, "(2/pi^3)(T+12)^3 dominates B(T)", lo(36*kap) >= hi(iv.mpf('2.13')) and lo(432*kap) >= hi(iv.mpf('0.87')) and lo(1728*kap) >= hi(iv.mpf('9.7')))
    T = ln(iv.mpf('12.2')*24); B24 = kap*T**3+iv.mpf('2.13')*T**2+iv.mpf('0.87')*T+iv.mpf('9.7')
    check(3, "bound is trivial below B(1/24)", lo(iv.mpf('48.8')*L*iv.exp(12-(B24/kap)**(iv.mpf(1)/3))) > hi(2*L), "B(1/24) <= "+up(hi(B24), 2))
    tau = (iv.mpf('95.17')*pi**3/2)**(iv.mpf(1)/3)
    check(3, "numbers of Section 5: tau<=11.39, right side>=79, 2L<=1.77, B<225 suffices", hi(B24) <= lo(iv.mpf('95.17')) and hi(tau) <= lo(iv.mpf('11.39'))
          and lo(iv.mpf('48.8')*L*iv.exp(iv.mpf('0.61'))) >= 79 and hi(2*L) <= lo(iv.mpf('1.77')) and lo(kap*(12+ln(iv.mpf('24.4')))**3) >= 225)
    say("     eps   b=eps/(4L)   finite spread B_eps of Theorem 2 (rounded up)")
    for es in ("0.1", "0.01", "0.001"):
        b = iv.mpf(es)/(4*L); T = ln(iv.mpf('12.2')/b); B = kap*T**3+iv.mpf('2.13')*T**2+iv.mpf('0.87')*T+iv.mpf('9.7')
        check(2, f"eps={es}", hi(b) <= mpf(1)/24, f"b={mp.nstr(lo(b), 5)}  B_eps <= {up(hi(B), 2)}")

def Bbound(R1):          # interval value of the spread bound, T = log R1, R1 an exact fraction
    T = iv.log(iv.mpf(R1.numerator)/iv.mpf(R1.denominator))
    return 2/iv.pi**3*T**3+iv.mpf('2.13')*T**2+iv.mpf('0.87')*T+iv.mpf('9.7')

# ---------- 2. rigorous certificates ----------
CASES = [(10, 1, 0), (10, 1, 1), (12, 1, 2), (15, 3, 3), (50, 5, 2), (100, 11, 0), (100, 19, 1), (200, 5, 1), (200, 39, 0), (235, 29, 3)]
FILES = {"cert_N421.json": ("7.48", "2.81e-302"), "cert_N1000.json": ("7.83", "3.01e-717")}
def certificates():
    say("2. Rigorous finite certificates (exact integers, intervals for pi)")
    for r, K, t in CASES:
        c, rho, kap, a, E = design(r, K, t); n = 4*r; ci = to_int(c); z = certify(ci); N = z['N']
        B = Bbound(Fr(ci[1], ci[0])); L = iv.log(1+iv.sqrt(2)); thm = 518400*iv.mpf(N)**5*iv.exp(-2*L*n)   # intervals
        ok = z['lc'] and z['wpos'] and N == n+2*K-1+t and K*20 <= n and frac(rho) >= Fr(K, 12*n) and z['spread'] <= lo(B) and z['width'] <= lo(thm)
        rate = lo(-iv.log(iv.mpf(z['width']))/N/(2*L))
        check(1, f"N={N} (n={n},K={K},t={t})", ok, f"log-concave, spread<={up(z['spread'],3)} (theorem {up(hi(B),2)}), "
              f"width<={upsci(z['width'])} (theorem {upsci(hi(thm),3)}), rate/2L>={int(frac(rate)*10**5//1)/10**5}")
    for fn, (smax, wmax) in FILES.items():
        with open(os.path.join(HERE, "runs", fn)) as fh: J = json.load(fh)
        half = [int(v, 36) for v in J["half_base36"]]; N = J["N"]
        c = half+half[:N//2][::-1]; z = certify(c)
        ok = len(c) == N and z['wpos'] and frac(z['spread']) < Fr(smax) and frac(z['width']) < Fr(wmax)
        check(4, f"stored vector {fn}", ok, f"N={N}: spread < {smax} and width < {wmax}  (computed, rounded up: {up(z['spread'],4)}, {upsci(z['width'])})")

# ---------- 3. tests of the lemmas ----------
def lemma_tests():
    say("3. Tests of the lemmas of proof.md on high precision numbers")
    rnd = random.Random(7)
    for r, K, t in [(10, 1, 0), (15, 3, 2), (30, 5, 1), (60, 11, 3)]:
        c, rho, kap, a, E = design(r, K, t); n = 4*r; D = n+2*K; N = len(c); nu = mpf(K*(D-K))/D; R1 = c[1]/c[0]
        P = lambda z: mp.polyval(c[::-1], z)
        ok1 = all(0 <= P(-s) <= 5*kap/(1+s*R1) for s in [mpf(i)/60 for i in range(60)]+[rho*mpf(i)/7 for i in range(1, 15)])
        arcmax = max(abs(P(mp.expjpi(mpf(1)/2+mpf(i)/200))) for i in range(201))
        ok2 = arcmax <= mp.sqrt(2)**t*(2+2*mp.pi*nu) and (arcmax <= c[0])
        # range of U(-s)/c_j
        ok3 = True
        for j in {0, 1, 2, K, K+3, N//4, (N-1)//2}:
            for s in [mpf(rnd.random()) for _ in range(6)]+[mpf(1), 1/R1, rho/9]:
                u = mp.fsum(c[j+q]*(-s)**q for q in range(1, N-j))/c[j]; x = s*R1
                ex = 5/x if x > 1 else 0
                if not (-min(1, x)-ex-mpf(10)**-20 <= u <= ex+mpf(10)**-20): ok3 = False
        check(1, f"n={n},K={K},t={t}: 0<=P(-s)<=5c_0/(1+sR1), arc maximum, alternating sums", ok1 and ok2 and ok3, f"arc max {mp.nstr(arcmax,4)}")
    # contour formula for the upward sum
    c, rho, kap, a, E = design(10, 1, 0); mp.dps = 40; N = len(c); aa = mp.pi/2; bad = 0
    J = lambda q: (-12/mp.pi**3*mpc(0, -1)**q*mpc(1, -aa*q)/mpf(q)**3).real
    for j in (0, 3, 17):
        U = lambda z: mp.polyval([c[j+q] for q in range(N-1-j, 0, -1)]+[mpf(0)], z)/c[j]
        lhs = mp.fsum(J(q)*c[j+q] for q in range(1, N-j))/c[j]
        rad = mp.quad(lambda y: (y*y+aa**2)/2*U(-mp.exp(-y)), [0, 1, 2, 4, 8, 16, 32, 64, 110])
        arc = mp.quad(lambda f: (aa*f-f*f/2)*U(mp.expj(-f-aa)).imag, [0, aa/4, aa/2, aa])
        if abs(lhs+12/mp.pi**3*(rad-arc)) > mpf(10)**-15*(1+abs(lhs)): bad += 1
    check(1, "contour formula for the upward sum", bad == 0)
    # eigenvalue certificate on the physical matrix
    for r, K, t in [(6, 5, 0), (10, 1, 1)]:
        c, *_ = design(r, K, t); ci = to_int(c); z = certify(ci); N = len(ci); mp.dps = int(1.7*N)+40; aa = mp.pi/2
        d = [-mp.fsum((-12/mp.pi**3*mpc(0, -1)**abs(j-k)*mpc(1, -aa*abs(j-k))/mpf(abs(j-k))**3).real*ci[k] for k in range(N) if k != j)/ci[j] for j in range(N)]
        H = mp.matrix(N, N)
        for j in range(N):
            for k in range(N):
                x = aa*abs(j-k); H[j, k] = mpc(d[j], -0.5) if j == k else -3*mp.expj(x)/(2*x**3)*mpc(1, -x)
        v = mp.matrix([(-1)**j*mpf(ci[j])/max(ci) for j in range(N)]); lam = mpf(0)
        for _ in range(4):
            y = mp.lu_solve(H-lam*mp.eye(N), v); m = max(range(N), key=lambda i: abs(y[i])); lam = lam+v[m]/y[m]; v = y/y[m]
        res = max(abs(q) for q in H*v-lam*v); w = -2*lam.imag
        check(1, f"eigenvalue of H at N={N}", res < mpf(10)**(-N) and 0 < w <= z['width'], f"width {mp.nstr(w,5)} <= N g {mp.nstr(z['width'],5)}, residual {mp.nstr(res,2)}")
    # least radiation, Theorem 2 upper bound
    for N in (10, 25):
        mp.dps = 60; aa = mp.pi/2; G = mp.matrix(N, N)
        for j in range(N):
            for k in range(N):
                x = aa*abs(j-k); G[j, k] = 1 if j == k else 3*(mp.sin(x)-x*mp.cos(x))/x**3
        ev = min(mp.eigsy(G, eigvals_only=True)); L = mp.log(1+mp.sqrt(2)); eta = mp.exp(-3.2)/(2*N*N)/aa
        low = mpf(3)/32*eta**2*mp.exp(-2*L*(N-1))
        check(2, f"least eigenvalue of Gamma at N={N} above the proved floor", ev >= low, f"{mp.nstr(ev,4)} >= {mp.nstr(low,3)}")
    # Theorem 3: Z = A P - E, both paths, and size of A
    mp.dps = 25; aa = mp.pi/2; k3 = 12/mp.pi**3; N = 7
    u = [mpc(rnd.uniform(-1, 1), rnd.uniform(-1, 1)) for _ in range(N)]; h = lambda q: -k3*mpc(0, -1)**q*mpc(1, -aa*q)/mpf(q)**3
    Pu = lambda z: mp.polyval(u[::-1], z); bad = 0; worst = 0
    for tt, th in [(2, 0.3), (2, -1.4), (5, 2.0), (5, -1.6), (12, 0.1), (12, -1.5708)]:
        z = mp.exp(-tt)*mp.expj(th); Z = mp.fsum(z**j*h(q)*u[j+q] for j in range(N) for q in range(1, N-j))
        near = abs(th+mp.pi/2) < mp.pi/4; ts = [0, tt-1, tt, tt+1, tt+4, tt+12, tt+70]
        om = mpc(-1) if near else mpc(0, -1)
        wt = (lambda y: (y*y+aa**2)/2) if near else (lambda y: y*y/2-1j*aa*y)
        A = k3*mp.quad(lambda y: wt(y)*om*mp.exp(-y)/(om*mp.exp(-y)-z), ts); EE = k3*mp.quad(lambda y: wt(y)*Pu(om*mp.exp(-y))*om*mp.exp(-y)/(om*mp.exp(-y)-z), ts)
        if near:
            f1 = lambda f: (aa*f-f*f/2)*(-1j)*mp.expj(-f-aa)/(mp.expj(-f-aa)-z)
            A += k3*mp.quad(f1, [aa, 0]); EE += k3*mp.quad(lambda f: f1(f)*Pu(mp.expj(-f-aa)), [aa, 0])
        if abs(Z-(A*Pu(z)-EE)) > mpf(10)**-10: bad += 1
        worst = max(worst, abs(A-2/mp.pi**3*tt**3)/(1+tt**2))
    check(3, "identity Z = A P - E at 6 points, |A-(2/pi^3)t^3|/(1+t^2) bounded", bad == 0 and worst < 2, f"largest ratio {mp.nstr(worst,3)}")

# ---------- 4. negative controls ----------
def controls():
    say("4. Negative controls (wrong inputs must fail)")
    a = base(200); z = certify(a)
    check(5, "coefficient vector a of S, N=801: spread of d=-(Ja)/a exceeds 22.4 (rigorous)", frac(z['spread_low']) > Fr("22.4"), f"spread {int(frac(z['spread_low'])*1000//1)/1000}")
    q = certify(to_int(design(200, 5, 1)[0]))
    check(5, "corrected design, N=810, K=5: spread below 14.79 (rigorous)", q['N'] == 810 and frac(q['spread']) < Fr("14.79"), f"spread <= {up(q['spread'],4)}")
    c, *_ = design(50, 5, 2, rhofac=mpf(101)/100); ci = to_int(c); bad = min(ci) <= 0
    if not bad: q = certify(ci); bad = (not q['lc']) or q['spread'] > 50
    check(5, "pole moved by one percent: positivity, log-concavity or the spread bound must fail", bad)
    c, *_ = design(50, 5, 2); ci = to_int(c); ci[60] = ci[-61] = ci[60]*2; q = certify(ci)
    check(5, "one amplitude pair doubled: log-concavity and the linewidth bound must fail", not q['lc'] and q['width'] > 518400*mpf(211)**5*mp.exp(-400*mp.log(1+mp.sqrt(2))))

TEXT = {1: "Theorem 1 design: tested on %d chains with exact integers, lemmas tested, constants by intervals (the uniform statement rests on proof.md)" % len(CASES),
        2: "Theorem 2, limit = 2 log(1+sqrt2): constants and the radiation floor tested (the limit itself rests on proof.md)",
        3: "Theorem 3, two-sided rate: constants and the key identity tested (the theorem rests on proof.md)",
        4: "Finite certificates for the two stored vectors, rigorous: N=421 spread<7.48 width<2.81e-302, N=1000 spread<7.83 width<3.01e-717",
        5: "For the coefficient vector a of the uncorrected S at N=801 (one size) d=-(Ja)/a has spread > 22.4 (rigorous), at N=810 the corrected design has spread < 14.79, and two damaged designs are rejected"}
if __name__ == "__main__":
    parts = [constants, certificates, lemma_tests, controls]
    if len(sys.argv) > 1: parts = [parts[int(i)-1] for i in sys.argv[1]]
    for f in parts: f()
    say(""); allok = True
    for k in sorted(STATE):
        ok = all(STATE[k]); allok &= ok; say(f"CLAIM {k}: {'PASS' if ok else 'FAIL'}  {TEXT[k]}")
    print(f"time {time.time()-T0:.0f} s", file=sys.stderr)
    sys.exit(0 if allok else 1)
