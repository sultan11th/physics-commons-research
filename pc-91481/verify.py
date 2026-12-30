"""Checker for proof.md. Run: python3 -I verify.py   (needs mpmath only)

Part A is exact rational arithmetic. Every sup bound used in proof.md is recomputed from its
majorant with upper bounds for pi and for square roots, and each inequality is tested in Fractions.
Part B is high precision floating point (34 digits). It builds mixtures from the construction, then
evaluates the ORIGINAL deflection integral of the question on them. Part B is evidence, not proof.
"""
import math, os, random, sys, time
from fractions import Fraction as Fr
import multiprocessing as mup
import mpmath as mp

mp.mp.dps = 34
OK = {}
def claim(n, good, text):
    OK[n] = bool(good)
    print(f"CLAIM {n}: {'PASS' if good else 'FAIL'} {text}", flush=True)
def show(tag, val, rel, bound, good):
    print(f"   {tag}: {float(val):.6g} {rel} {float(bound):.6g} {'ok' if good else 'VIOLATED'}")
    return good

# ---------------------------------------------------------------- Part A: exact constants
PU, PL = Fr(31415927, 10**7), Fr(31415926, 10**7)          # PL < pi < PU
def ru(x, d=10**12):                                      # upper bound for sqrt(x), x>=0 rational
    x = Fr(x); n = x.numerator * d * d; q = x.denominator
    return Fr(math.isqrt(n // q) + 1, d)
def rl(x, d=10**12):                                      # lower bound for sqrt(x)
    x = Fr(x); return Fr(math.isqrt((x.numerator * d * d) // x.denominator), d)

def closed_form_identity():
    """int_a^b (y-a)^2(b-y)^2 y^(-3/2) dy with b=a+1 equals (16/105)[b^(3/2)(1-12a-48a^2)+a^(3/2)(48a^2+84a+35)].
    The antiderivative times sqrt(y) is a polynomial. Both sides are polynomials of degree <=4 in a: 12 points decide."""
    for j in range(12):
        a = Fr(j + 1, 3); b = a + 1; s = a + b; p = a * b
        A = lambda y: Fr(2,7)*y**4 - Fr(4,5)*s*y**3 + Fr(2,3)*(s*s+2*p)*y**2 - 4*s*p*y - 2*p*p
        if A(b) != Fr(16,105)*b*b*(1-12*a-48*a*a): return False
        if -A(a) != Fr(16,105)*a*a*(48*a*a+84*a+35): return False
        # derivative of sqrt(y)^(-1) A(y) equals (y-a)^2 (b-y)^2 y^(-3/2): coefficients
        for y in (Fr(1), Fr(2), Fr(3), Fr(5), Fr(7)):
            dA = Fr(8,7)*y**3 - Fr(12,5)*s*y**2 + Fr(4,3)*(s*s+2*p)*y - 4*s*p
            if y*dA - A(y)/2 != ((y-a)*(b-y))**2: return False
    return True

W = Fr(4 * 10**6)
def edge_constants(nu, say=True):
    """Section 5 of proof.md: positivity of K_h near and between the edges."""
    out = []; S = show if say else (lambda t, v, r, b, g: g)
    r = Fr(3, 4); z = ru(r); k = 16*PU/7; q = ru(1 + r)
    M = k*((1+r)*q*(1+12*r+48*r*r) + r*z*(35+84*r+48*r*r))
    M1 = k*(3*z*q*(1+12*r+48*r*r) + (1+r)*q*(24*z+192*r*z) + 105*r + 420*r*r + 336*r**3)
    out.append(S("sup|GG| on |zeta|^2<=3/4", M, "<=", 1200, M <= 1200))
    out.append(S("sup|GG'| there", M1, "<=", 6620, M1 <= 6620))
    out.append(S("sup|w| there", Fr(11,4)*1200**2, "<=", W, Fr(11,4)*1200**2 <= W))
    s = 2*nu*W/r
    out.append(S("s=2 nu W/(3/4)", s, "<", 1, s < 1))
    R2 = Fr(37, 50)
    out.append(S("inner disc: 37/50", R2, "<", r*(1-s)**2, s < 1 and R2 < r*(1-s)**2))
    qq = nu*1200**2
    out.append(S("nu M^2", qq, "<=", Fr(1,2), qq <= Fr(1,2)))
    delta = 6620*s*z + 1200*qq
    out.append(S("delta", delta, "<", Fr(629,100), delta < Fr(629,100)))
    xi = Fr(1,2) + nu*W
    out.append(S("xi_max", xi, "<", R2, xi < R2))
    if xi < R2:
        # evaluated at the printed bound delta=6.29 (or at delta itself when that is larger)
        lhs = Fr(3,8)/PL*max(delta, Fr(629,100))/(R2*rl(R2))/(1 - xi/R2); rhs = 30*(1-xi)**2
        out.append(S("edge perturbation with delta=6.29", lhs, "<=", Fr(365,100), lhs <= Fr(365,100)))
        out.append(S("30(1-xi_max)^2", rhs, ">=", Fr(748,100), rhs >= Fr(748,100)))
        out.append(S("K_h/xi^2 lower bound", rhs-lhs, ">=", Fr(38,10), rhs-lhs >= Fr(38,10)))
    return all(out)

def domain_constants(nu, c, say=True):
    """Sections 4 and 6 of proof.md: bounds on closed Omega."""
    out = []; S = show if say else (lambda t, v, r, b, g: g)
    g0 = 30*PU*ru(3)/9*2*ru(2); g1 = 30*PU*2*2*ru(2)
    out.append(S("|G| on closed upper half plane", g0, "<=", Fr(514,10), g0 <= Fr(514,10)))
    out.append(S("|G'| there", g1, "<=", Fr(5333,10), g1 <= Fr(5333,10)))
    a = ru(Fr(1,2)); sa = ru(a); Q = 24 + 84*a + 35; k2 = 32*PU/7
    G0 = g0 + k2*a*sa*Q; G1 = g1 + k2*(Fr(3,2)*sa*Q + a*sa*(96*a+84))
    out.append(S("|G| in the dip", G0, "<=", 1100, G0 <= 1100))
    out.append(S("|G'| in the dip", G1, "<=", 3980, G1 <= 3980))
    f0 = PU*ru(2); f1 = 3*PU*ru(2)
    out.append(S("far |G||u|^(3/2)", f0, "<=", Fr(45,10), f0 <= Fr(45,10)))
    out.append(S("far |G'||u|^(5/2)", f1, "<=", Fr(1334,100), f1 <= Fr(1334,100)))
    wm = max(2*Fr(1100)**2, 4*Fr(514,10)**2, Fr(45,10)**2/16)
    out.append(S("|w| on Omega", wm, "<=", W, wm <= W))
    wp = max(Fr(1100)**2 + 4*1100*3980, Fr(514,10)**2 + 8*Fr(514,10)*Fr(5333,10),
             (Fr(45,10)**2 + 2*Fr(45,10)*Fr(1334,100))/64)
    tp = nu*wp
    out.append(S("|T'-1|", tp, "<=", Fr(1,500), tp <= Fr(1,500)))
    e = nu*Fr(1100)**2
    out.append(S("|T/u-1|", e, "<=", Fr(1,8000), e <= Fr(1,8000)))
    # factors: |T'| |T/u|^(-1/2) |ratio|^(-1/2)
    fac = (1+Fr(1,500))/rl(1-Fr(1,8000))/rl(1-Fr(1,500))
    out.append(S("product of three factors", fac, "<=", Fr(101,100), fac <= Fr(101,100)))
    I0 = 1100*2*ru(Fr(1,2)) + Fr(514,10)*2*ru(5) + Fr(45,10)/(Fr(9,10)*rl(Fr(9,10)))/5
    out.append(S("I0", I0, "<=", 1800, I0 <= 1800))
    lam = Fr(101,100)*1800/(2*PL)
    out.append(S("|Lambda|", lam, "<=", 290, lam <= 290))
    # g' : |g'| <= (T/u)^(-1/2) ( |G'| + 1/2 |G| (T/u)^(-1) nu (4|G||G'| + |G|^4/W) )
    def gp(g, d): 
        b = 1-Fr(1,8000); return (d + Fr(1,2)*g/b*nu*(4*g*d + g**4/W))/rl(b)
    d1, d2 = gp(Fr(1100), Fr(3980)), gp(Fr(514,10), Fr(5333,10))
    d3 = gp(Fr(45,10), Fr(1334,100))      # far: every extra power of |u|>=4 only helps
    out.append(S("|g'| in the dip", d1, "<=", 4000, d1 <= 4000))
    out.append(S("|g'| on closed half plane", d2, "<=", 535, d2 <= 535))
    out.append(S("far |g'||u|^(5/2)", d3, "<=", Fr(134,10), d3 <= Fr(134,10)))
    I1 = 4000*2*ru(Fr(1,2)) + 535*2*ru(5) + Fr(134,10)/(Fr(81,100)*rl(Fr(9,10)))/50
    out.append(S("I1", I1, "<=", 8060, I1 <= 8060))
    tl = (1+Fr(1,8000))*8*Fr(101,100)*8060/(2*PL)
    out.append(S("|T Lambda'|, |y|<=8", tl, "<=", 10400, tl <= 10400))
    tf = (1+Fr(1,8000))*Fr(101,100)/(2*PL)*Fr(134,10)*Fr(5,2)/8
    out.append(S("|T Lambda'|, |y|>=8", tf, "<=", 1, tf <= 1))
    x = 2*c*290; ex = x/(1-x) if x < 1 else Fr(10**9)      # |e^z-1| <= |z|/(1-|z|)
    td = (1+ex)*(1+tp+2*c*10400) - 1
    out.append(S("|2c Lambda|", x, "<=", Fr(58,10000), x <= Fr(58,10000)))
    out.append(S("|tau'-1|", td, "<=", Fr(1,4), td <= Fr(1,4)))
    return all(out)

# ---------------------------------------------------------------- Part B: numerics
pi = mp.pi; J = mp.mpc(0, 1); rJ = mp.sqrt(J)
def rt(z): return mp.sqrt(-J*z)*rJ                         # sqrt continued from Im z>0, cut downward
def gauss(n, a, b):
    o = []
    for i in range(n):
        t = mp.cos(pi*(i + mp.mpf(3)/4)/(n + mp.mpf(1)/2))
        for _ in range(8):
            p0, p1 = mp.mpf(1), t
            for k in range(2, n+1): p0, p1 = p1, ((2*k-1)*t*p1 - (k-1)*p0)/k
            dp = n*(t*p1 - p0)/(t*t - 1); t -= p1/dp
        o.append(((a+b)/2 + (b-a)/2*t, (b-a)/((1-t*t)*dp*dp)))
    return o
kh = lambda l: 30*((l-1)*(2-l))**2
GL = [(l, w*kh(l)) for l, w in gauss(24, mp.mpf(1), mp.mpf(2))]
GP = gauss(8, mp.mpf(1), mp.mpf(2))
def GG(u):
    """G and G' on closed Omega."""
    if abs(u) > 12:
        s = d = mp.mpc(0)
        for l, w in GL:
            q = u + l; e = w/(q*rt(q)); s += e; d += e/q
        return pi/2*s, -3*pi/4*d
    a = u + 1; b = u + 2; ra = rt(a); rb = rt(b); k = 16*pi/7
    P = 1 - 12*a - 48*a*a; Q = 48*a*a + 84*a + 35
    return k*(b*rb*P + a*ra*Q), k*(1.5*rb*P - b*rb*(12+96*a) + 1.5*ra*Q + a*ra*(96*a+84))
def calG(z):
    return 16*pi/7*((1+z*z)*mp.sqrt(1+z*z)*(1-12*z**2-48*z**4) + z**3*(35+84*z**2+48*z**4))
def TT(u, h):
    """T, T', g, w for the shear h(w)=sum h[i] w^(i+1)."""
    G, Gp = GG(u); w = u*G*G; k = d = mp.mpf(0)
    for i in range(len(h), 0, -1): k = k*w + h[i-1]; d = d*w + i*h[i-1]
    return u - k*w, 1 - d*(G*G + 2*u*G*Gp), G/mp.sqrt(1 - G*G*k), w
HS, NN = mp.mpf(1)/22, 97
NODES = []
for i in range(-NN, NN+1):
    s_ = mp.exp(pi/2*mp.sinh(i*HS)); NODES.append((s_*s_, HS*pi*mp.cosh(i*HS)*s_))
def Lam(y, h):
    T0, T1, _, _ = TT(y, h); s = mp.mpc(0)
    for v, wt in NODES:
        T, Tp, g, _ = TT(y + J*v, h)
        s += wt*g*Tp/mp.sqrt((T-T0)/(J*v) if v > 1e-20 else T1)
    return T0, s*rJ/(2*pi)
def Lam0(y):
    """h=0: (1/2) int kh(l)/(y+l) dl in closed form."""
    if y in (-1, -2): return mp.mpc(mp.mpf(5)/4 if y == -1 else -mp.mpf(5)/4)
    ky = kh(-y); lg = lambda z: mp.log(-J*z) + J*pi/2
    return (ky*(lg(y+2) - lg(y+1)) + sum(w*((kh(l)-ky)/(l+y)) for l, w in GP))/2
def tauD(y, c, h):
    if any(h): T0, L = Lam(y, h)
    else: T0, L = y, Lam0(y)
    return T0*mp.exp(2*c*L), mp.exp(-2*c*L)
def support(c, h): return [-tauD(mp.mpc(-e), c, h)[0].real for e in (1, 2)]
HQ, NQ = mp.mpf(1)/12, 31
def node(job):
    """One quadrature node of the mixture: returns s, weight c*dmu(s), density/(c*reference)."""
    i, c, h, a, b = job
    q = pi/2*mp.sinh(i*HQ); e = 1/(1+mp.exp(-2*q)); f = 1/(1+mp.exp(2*q))
    s = a + (b-a)*e; ref = c*30*(e*f)**2; y = mp.mpc(-(1+e), -pi*ref*(1+e)); y0 = None
    for _ in range(30):
        t0, d = tauD(y, c, h); r = t0 + s
        st = r if y0 is None or r == r0 else r*(y-y0)/(r-r0)
        y0, r0 = y, r; y -= st
        if abs(st) < 1e-26: break
    t0, d = tauD(y, c, h); rho = d.imag/pi
    return s, rho*HQ*(b-a)*pi*mp.cosh(i*HQ)*e*f, rho/ref, e, abs(t0+s)
PH = []
for i in range(-107, 80):
    p_ = mp.exp(pi/2*mp.sinh(mp.mpf(i)/24)); PH.append((p_*p_, pi/48*mp.cosh(mp.mpf(i)/24)*p_))
def chi(x, M):
    """The deflection integral of the question at b^2=x, for the potential V/E=sum w/(r^2+s).
    Nothing from the proof is used here. With t=r_b^2, r^2=t+p^2 and
    r^2 D(r)-b^2 = p^2 q(p), q=1-sum w s/((t+s)(r^2+s)), the integral is
    chi = pi - 2 (b/r_b) int_0^inf r_b/(t+p^2) q^(-1/2) dp, and int_0^inf r_b/(t+p^2) dp = pi/2."""
    m = sum(w for s, w in M); t = x + m
    for _ in range(60):
        f = t*(1 - sum(w/(t+s) for s, w in M)) - x
        st = f/(1 - sum(w*s/(t+s)**2 for s, w in M)); t -= st
        if abs(st) < mp.mpf(10)**-31*t: break
    ws = [(s, w*s/(t+s)) for s, w in M]; tot = mp.mpf(0); r = mp.sqrt(t)
    for p2, wt in PH:
        r2 = t + p2; e = sum(w/(r2+s) for s, w in ws); q = mp.sqrt(1-e)
        tot += wt*r/r2*e/(q*(1+q))                         # q^(-1/2)-1 without cancellation
    k = mp.sqrt(x/t)
    return pi*(1-k) - 2*k*tot
def solve(M, th, x0, x1):
    f0, f1 = chi(x0, M)-th, chi(x1, M)-th
    for _ in range(40):
        if f1 == f0: break
        x2 = x1 - f1*(x1-x0)/(f1-f0); x0, f0, x1 = x1, f1, x2; f1 = chi(x1, M)-th
        if abs(x1-x0) < mp.mpf(10)**-26: break
    return x1
def area_job(job):
    """Sigma/pi at angle theta from the original integral, and the inner root."""
    M, th, gi, go = job
    a = solve(M, th, gi, gi*(1+mp.mpf(10)**-6)); b = solve(M, th, go, go*(1+mp.mpf(10)**-6))
    return b - a, a
def chi_job(job): return chi(*job)

def fhat(x): return (mp.sqrt(x)*GG(mp.mpc(x))[0]).real
def roots(y):                                              # both solutions of fhat=y, bisection
    top = mp.mpf('0.72'); f = lambda x: fhat(x) - y; r = []
    for lo, hi in ((mp.mpf(10)**-9, top), (mp.mpf(4000), top)):
        for _ in range(60):
            m = (lo+hi)/2
            if f(m) < 0: lo = m
            else: hi = m
        r.append((lo+hi)/2)
    return r
def moments(M, c, n): return [sum(w*s**j for s, w in M)/c for j in range(n+1)]
def dm_formula(h):
    n = next(i for i, q in enumerate(h) if q) + 1
    return 2*n+1, h[n-1]*(pi/2)**(2*n+1)*mp.beta(2*n+2, mp.mpf(1)/2)/pi

def main():
    t0 = time.time(); rnd = random.Random(20261230); bad = []
    NU, C0 = Fr(1, 10**10), Fr(1, 10**5)
    procs = min(8, len(os.sched_getaffinity(0)) if hasattr(os, 'sched_getaffinity') else 1)
    pool = mup.Pool(procs)
    print("Part A: exact rational bounds")
    idn = closed_form_identity(); ec = edge_constants(NU); dc = domain_constants(NU, C0)

    print("Part B: 34 digit numerics")
    # B1 formulas against direct quadrature, sup bounds on random points
    e1 = mp.mpf(0)
    for x in ('0.01', '0.7', '3', '11.9', '12.1', '90'):
        x = mp.mpf(x); q = pi/2*mp.quad(lambda l: kh(l)/(x+l)**mp.mpf(1.5), [1, 2]); e1 = max(e1, abs(GG(mp.mpc(x))[0]/q-1))
    for _ in range(40):
        r = mp.mpf(rnd.random())*mp.mpf('0.49')
        y = mp.mpc(-1-r, 0); e1 = max(e1, abs(GG(y)[0]-calG(J*mp.sqrt(r))))
        y = mp.mpc(-2+r, 0); e1 = max(e1, abs(GG(y)[0]-J*calG(-J*mp.sqrt(r))))
    sup = [0, 0, 0, 0]
    for _ in range(4000):
        x = rnd.uniform(-2, -1); d = min(x+2, -1-x); g = GG(mp.mpc(x, -d*rnd.choice([1, rnd.random()])))
        sup[0] = max(sup[0], abs(g[0])); sup[1] = max(sup[1], abs(g[1]))
        z = mp.sqrt(0.75)*mp.expjpi(rnd.uniform(-1, 1)); sup[2] = max(sup[2], abs(calG(z)))
        g = GG(mp.mpc(rnd.uniform(-4, 4), rnd.choice([0, rnd.random()**3]))); sup[3] = max(sup[3], abs(g[0]))
    supok = sup[0] <= 1100 and sup[1] <= 3980 and sup[2] <= 1200 and sup[3] <= 51.4
    print("   closed form error", mp.nstr(e1, 3), " sampled sups", [mp.nstr(q, 6) for q in sup])
    # B2 Lambda: quadrature against closed form, reality outside the slit for random h in the ball
    e2 = max(abs(Lam(y, [mp.mpf(0)])[1]-Lam0(y)) for y in (mp.mpc(3), mp.mpc(0), mp.mpc('-1.3', '-.05'), mp.mpc('-1.9', '-.01'), mp.mpc(-7)))
    e3 = mp.mpf(0)
    for y in (0.4, -0.3, -1, -2, -2.6, -30):
        co = [mp.mpf(rnd.uniform(-1, 1))/3*mp.mpf(10)**-10/(j*mp.mpf(4*10**6)**(j-1)) for j in (1, 2, 3)]
        e3 = max(e3, abs(Lam(mp.mpc(y), co)[1].imag))
    print("   Lambda against closed form", mp.nstr(e2, 3), " imaginary part outside the slit", mp.nstr(e3, 3))

    # B3 the mixtures
    Z = [mp.mpf(0)]
    specs = {'base': (mp.mpf('1e-5'), Z), 'cert': (mp.mpf('1e-5'), [mp.mpf('1e-10')]),
             'base3': (mp.mpf('1e-3'), Z), 'big': (mp.mpf('1e-3'), [mp.mpf('3e-6')]),
             'quad': (mp.mpf('1e-3'), [mp.mpf(0), mp.mpf('1e-11')])}
    # a random member of the certified family: random c and three random coefficients with nu(h)<=1e-10
    cr = mp.mpf(rnd.uniform(0.2, 1))/10**5; W_ = mp.mpf(4*10**6)
    specs['rbase'] = (cr, Z)
    specs['rand'] = (cr, [mp.mpf(rnd.choice([-1, 1])*rnd.uniform(0.3, 1))/3/mp.mpf(10)**10/(j*W_**(j-1)) for j in (1, 2, 3)])
    jobs, sup_ = [], {}
    for k, (c, h) in specs.items():
        a, b = support(c, h); sup_[k] = (a, b); jobs += [(i, c, h, a, b) for i in range(-NQ, NQ+1)]
    res = pool.map(node, jobs, chunksize=4); MOD = {}; dens = {}; mass = {}
    for j, k in enumerate(specs):
        R = res[j*(2*NQ+1):(j+1)*(2*NQ+1)]; MOD[k] = [(r[0], r[1]) for r in R]
        # the relative density is meaningful where the reference is far above rounding
        dens[k] = min(r[2] for r in R if 1e-6 < r[3] < 1-1e-6); mass[k] = abs(sum(r[1] for r in R)/specs[k][0]-1)
        v0 = sum(w/s for s, w in MOD[k])
        print(f"   {k}: c={mp.nstr(specs[k][0],3)} h={[mp.nstr(q,3) for q in specs[k][1]]} support [{mp.nstr(sup_[k][0],14)}, {mp.nstr(sup_[k][1],14)}]"
              f" min density ratio {mp.nstr(dens[k],6)} |mass-1| {mp.nstr(mass[k],3)} V(0)/E {mp.nstr(v0,6)} Newton residual {mp.nstr(max(r[4] for r in R),2)}")
    PAIRS = (('cert', 'base'), ('rand', 'rbase'), ('big', 'base3'), ('quad', 'base3'))
    # moments
    mm = {k: moments(MOD[k], specs[k][0], 6) for k in MOD}; mok = {}
    for k, b in PAIRS:
        n, pr = dm_formula(specs[k][1]); df = [mm[k][j]-mm[b][j] for j in range(7)]
        low = max(abs(q) for q in df[1:n]); mok[k] = low < 1e-4*abs(pr) and abs(df[n]/pr-1) < 1e-3
        print(f"   {k}: moment differences 1..{n-1} at most {mp.nstr(low,3)}, m{n} difference {mp.nstr(df[n],10)} predicted {mp.nstr(pr,10)}")
    # necessary relation for equal cross sections from formula (10), j=4, of the proposers' note (not used in the proof)
    n10 = {}
    for k, b in PAIRS[:2]:
        c = specs[k][0]; ratio = (mm[k][4]-mm[b][4])/(mm[k][3]-mm[b][3]); want = mp.mpf(16)/3*mm[b][1] - 4*c/3
        n10[k] = abs(ratio/want-1); print(f"   {k}: ratio of the m4 and m3 differences {mp.nstr(ratio,12)}, required by the note {mp.nstr(want,12)}")
    # deflection on the shifted argument
    xs = [mp.mpf(q) for q in ('0.03', '0.4', '0.72', '2', '15')]; dj = []; tags = []
    for k, b in PAIRS:
        c, h = specs[k]
        for x in xs:
            dj += [(TT(mp.mpc(x), h)[0].real, MOD[k]), (x, MOD[b]), (x, MOD[k])]; tags.append((k, c, x))
    dr = pool.map(chi_job, dj, chunksize=1); dev = {}; sig = {}
    for i, (k, c, x) in enumerate(tags):
        f = c*fhat(x); dev[k] = max(dev.get(k, 0), abs(dr[3*i]/f-1), abs(dr[3*i+1]/f-1)); sig[k] = max(sig.get(k, 0), abs(dr[3*i+2]/f-1))
    for k in dev: print(f"   {k}: chi_h(T(x)) and chi_0(x) against c*fhat(x): rel. error {mp.nstr(dev[k],3)}, without the shift {mp.nstr(sig[k],3)}")
    # areas at six angles from the original integral only
    top = fhat(mp.mpf('0.72')); fr = ('0.03', '0.2', '0.5', '0.8', '0.95', '0.995'); aj = []
    wrong = [(s, w*(1+mp.mpf(10)**-9*(s-mp.mpf('1.5')))) for s, w in MOD['base']]     # control mixture
    trip = tuple((b, k) for k, b in PAIRS) + (('base', 'wrong'),); MOD['wrong'] = wrong
    for q in fr:
        th = top*mp.mpf(q); gi, go = roots(th)
        for a, b in trip:
            c = specs[a][0]; aj += [(MOD[a], c*th, gi, go), (MOD[b], c*th, gi, go)]
    ar = pool.map(area_job, aj, chunksize=1); worst = {b: mp.mpf(0) for a, b in trip}; shift = dict(worst); i = 0
    shok = True
    for q in fr:
        th = top*mp.mpf(q)
        for a, b in trip:
            (A1, r1), (A2, r2) = ar[i], ar[i+1]; i += 2
            worst[b] = max(worst[b], abs(A1-A2)); shift[b] = max(shift[b], abs(r1-r2))
            if b in ('cert', 'rand', 'big'): shok &= abs((r1-r2)/(specs[b][1][0]*th**2)-1) < 1e-4
    for b in worst: print(f"   {b}: six angles, largest |difference of Sigma/pi| {mp.nstr(worst[b],3)}, largest shift of the inner b^2 {mp.nstr(shift[b],3)}")
    pool.close(); pool.join()

    # negative controls
    print("Negative controls")
    n1 = not edge_constants(Fr(1, 10**8), False); n2 = not domain_constants(NU, Fr(1, 10**4), False)
    n3 = worst['wrong'] > 1e-12
    y = mp.mpc('-0.5'); G = GG(y)[0]; w = y*G*G
    n4 = abs((w*mp.sqrt(w)).imag) > 0.1 and abs(w.imag) < 1e-25        # odd shear fhat^3 is not real on (-1,0)
    print(f"   nu=1e-8 must break the edge inequality: {n1}\n   c=1e-4 must break the domain inequality: {n2}")
    print(f"   a mixture reweighted by 1e-9 must change the areas ({mp.nstr(worst['wrong'],3)}): {n3}\n   the odd shear must lose reality on (-1,0): {n4}")

    claim(1, idn and e1 < 1e-25 and supok, "exact closed form of G. Its two edge expansions and the sup bounds hold at all sampled points.")
    claim(2, ec and n1, "all inequalities behind K_h>=3.8 xi^2>0 (xi the distance to the nearer edge) hold in exact arithmetic for nu(h)<=1e-10 (the lemma itself rests on proof.md, Section 5).")
    claim(3, dc and n2 and e2 < 1e-24 and e3 < 1e-18, "all inequalities behind |tau'-1|<=1/4 hold in exact arithmetic for c<=1e-5 (the lemma rests on Sections 4 and 6). Lambda is real off the slit in 6 numerical tests.")
    claim(4, all(dens[k] > 0.9 and mass[k] < 1e-12 for k in specs) and max(dev['cert'], dev['rand']) < 1e-22 and max(worst['cert'], worst['rand']) < 2e-21 and shift['cert'] > 1.6e-11
          and worst['big'] < 1e-11 and worst['quad'] < 1e-14 and shok and n3 and n4,
          "computed mixtures are positive with mass 1. By the original integral Sigma/pi agrees within 2e-21 at six angles for c=1e-5, h=1e-10 w and for a random certified member, while the inner b^2 of the first pair moves by more than 1.6e-11 (numerical, equality at every angle rests on Section 8).")
    claim(5, all(mok.values()) and max(n10.values()) < 1e-9, "moments 1..2n agree and moment 2n+1 differs by the stated formula, for n=1 (three pairs) and n=2 (numerical, proof in Section 9). The m4 and m3 differences obey the relation of the note for equal cross sections.")
    print(f"processes {procs}")
    print(f"time {time.time()-t0:.0f} s", file=sys.stderr)
    sys.exit(0 if len(OK) == 5 and all(OK.values()) else 1)
if __name__ == "__main__":
    main()
