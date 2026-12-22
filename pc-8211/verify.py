#!/usr/bin/env python3
"""Checks for the two-sided bounds on the ring KPZ generating function.
Run:  python3 -I verify.py        (needs numpy, scipy, sympy, mpmath)
Prints one line 'CLAIM n: PASS/FAIL' per claim. Exit code 0 only if all pass.
Exact arithmetic is used for the algebraic identities behind the proof.
The Galerkin matrices are floating point illustrations, not part of the proof.
The exact first and second moments of Z test the continuum inequality and the centring m."""
import sys, math, itertools, functools
from fractions import Fraction as Fr
import numpy as np, scipy.sparse as sp, sympy as S, mpmath as mp
from scipy.sparse.linalg import expm_multiply, eigsh

mp.mp.dps = 30
PI = math.pi
results = {}
def report(n, parts, text):
    ok = all(p[1] for p in parts)
    for name, good, info in parts:
        print(f"   [{'ok' if good else 'BAD'}] {name}: {info}")
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}\n")
    results[n] = ok

# ---------- basic functions ----------
def a(k): return 2*mp.pi**2*k**2
def term(k, v):                      # a+v-sqrt(a^2+2av) = v^2/(a+v+w), stable form
    v = mp.mpf(v); w = mp.sqrt(a(k)**2+2*a(k)*v); return v*v/(a(k)+v+w)
@functools.lru_cache(None)
def G(v, K=4000):
    """Enclosure (lo, hi) of G(v)=sum_k (a_k+v-w_k). For k>K the term lies between
    v^2/(2a_k+2|v|) and v^2/(2a_k) (1+2|v|/a_k)  (proved in proof.md, Lemma 6)."""
    v = mp.mpf(v); s = mp.fsum(term(k, v) for k in range(1, K+1))
    lo = v*v/(4*mp.pi**2)/(1+abs(v)/a(K+1))/(K+1)      # sum_{k>K}1/k^2 >= 1/(K+1)
    hi = v*v/(4*mp.pi**2)*(1+2*abs(v)/a(K+1))/K          # sum_{k>K}1/k^2 <= 1/K
    return s+lo-mp.mpf(10)**-20, s+hi+mp.mpf(10)**-20
def GN(v, N): return float(mp.fsum(term(k, v) for k in range(1, N+1)))

# ---------- exact Galerkin algebra: modes (k,'c'), (k,'s') ----------
def fourier(kind, k):                # cos or sin as {freq: (re, im)}
    return {k:(Fr(1,2),Fr(0)), -k:(Fr(1,2),Fr(0))} if kind=='c' else {k:(Fr(0),Fr(-1,2)), -k:(Fr(0),Fr(1,2))}
def mul(p, q):
    r = {}
    for (f, x), (g, y) in itertools.product(p.items(), q.items()):
        z = r.get(f+g, (Fr(0), Fr(0)))
        r[f+g] = (z[0]+x[0]*y[0]-x[1]*y[1], z[1]+x[0]*y[1]+x[1]*y[0])
    return r
def drift(N):
    """b_i = lam*int u^2 e_i' = lam*pi*sqrt(2) * sum_{jl} tau[i,j,l] x_j x_l, tau exact.
    e = sqrt2 cos, sqrt2 sin.  e_i' = 2 pi k * (-sqrt2 sin or sqrt2 cos)."""
    modes = [(k, c) for k in range(1, N+1) for c in 'cs']; tau = {}
    for i, (k, c) in enumerate(modes):
        d = fourier('s' if c=='c' else 'c', k); sg = -1 if c=='c' else 1
        for j, l in itertools.product(range(2*N), repeat=2):
            z = mul(mul(fourier(modes[j][1], modes[j][0]), fourier(modes[l][1], modes[l][0])), d).get(0, (Fr(0),Fr(0)))
            assert z[1] == 0
            if z[0]: tau[i, j, l] = sg*4*k*z[0]    # 2 pi k*2 sqrt2*I = pi sqrt2*(4 k I)
    return modes, tau
def energy_ok(tau):                  # sum_i x_i b_i = 0 as a polynomial
    p = {}
    for (i, j, l), t in tau.items():
        m = tuple(sorted((i, j, l))); p[m] = p.get(m, 0)+t
    return all(x == 0 for x in p.values())
def div_ok(tau, n):                  # sum_i d b_i/dx_i = 0
    p = [Fr(0)]*n
    for (i, j, l), t in tau.items():
        if j == i: p[l] += t
        if l == i: p[j] += t
    return all(x == 0 for x in p)

# ---------- Galerkin matrices in the normalised Hermite basis ----------
class Gal:
    def __init__(self, N, D):
        self.N, self.n = N, 2*N; self.modes, self.tau = drift(N)
        def comps(n, d):
            if n == 1: yield (d,); return
            for f in range(d+1):
                for r in comps(n-1, d-f): yield (f,)+r
        B = [c for d in range(D+3) for c in comps(self.n, d)]
        ix = {c: q for q, c in enumerate(B)}; self.B = B
        self.m = sum(1 for c in B if sum(c) <= D); M = len(B); self.an = []
        for i in range(self.n):
            r, c_, v = [], [], []
            for c, q in ix.items():
                if c[i]:
                    e = list(c); e[i] -= 1; r.append(ix[tuple(e)]); c_.append(q); v.append(math.sqrt(c[i]))
            self.an.append(sp.csr_matrix((v, (r, c_)), shape=(M, M)))
        X = [A+A.T for A in self.an]; crop = lambda T: T.tocsr()[:self.m, :self.m]
        LA = sp.csr_matrix((M, M))
        for (i, j, l), t in self.tau.items(): LA = LA + float(t)*(X[j]@(X[l]@self.an[i]))
        self.LA = crop(LA)*PI*math.sqrt(2)
        self.LS = sp.diags([-sum(2*PI**2*self.modes[i][0]**2*c[i] for i in range(self.n)) for c in B[:self.m]])
        self.Q = crop(sum(x@x for x in X)) - self.n*sp.identity(self.m)
    def K(self, lam, v): return (self.LS+lam*self.LA-0.5*v*self.Q).tocsr()
    def expvec(self, coef):          # Hermite coefficients of exp(sum coef_i x_i)
        w = math.exp(0.5*sum(c*c for c in coef))
        return np.array([w*math.prod(coef[i]**b[i]/math.sqrt(math.factorial(b[i])) for i in range(self.n)) for b in self.B[:self.m]])
    def g(self, x):                  # g(x)=height minus mean = sum_i coef_i x_i
        return [math.sqrt(2)*(math.sin(2*PI*k*x) if c=='c' else -math.cos(2*PI*k*x))/(2*PI*k) for k, c in self.modes]

def product(v, t, K, stat=True):     # weak coupling factor(s), modes 1..K
    p = mp.mpf(1); v = mp.mpf(v)
    for k in range(1, K+1):
        w = mp.sqrt(a(k)**2+2*a(k)*v); c = (a(k)+v if stat else a(k))/w
        p *= mp.exp((a(k)+v)*t)/(mp.cosh(w*t)+c*mp.sinh(w*t))
    return p

g2, g3 = Gal(2, 14), Gal(3, 7)
one = lambda g: np.eye(1, g.m)[0]

# ===== CLAIM 1 =====
P = []
ok = all(energy_ok(drift(N)[1]) and div_ok(drift(N)[1], 2*N) for N in range(1, 7))
P.append(("exact: b.u=0 and div b=0 for the Galerkin drift, N=1..6", ok, "integer arithmetic"))
bad = dict(drift(2)[1]); key = next(iter(bad)); bad[key] = 2*bad[key]
P.append(("negative control: one drift coefficient doubled", not energy_ok(bad), "energy identity is violated, as it must be"))
def tau_const(N, l, c):              # tau of Lemma 4a for the test mode (l,c)
    md = [(k, z) for k in range(1, N+1) for z in 'cs']; s_ = 0.0; e = fourier(c, l)
    for i, j in itertools.product(range(2*N), repeat=2):
        z = mul(mul(fourier(md[i][1], md[i][0]), fourier(md[j][1], md[j][0])), e).get(0, (Fr(0), Fr(0)))[0]
        s_ += 2*8*float(z*z)/(2*PI**2*(md[i][0]**2+md[j][0]**2))
    return s_
tm = max(tau_const(10, l, c) for l in (1, 2, 5) for c in 'cs')
P.append(("Lemma 4a constant tau <= 16/3, N=10, l in {1,2,5}", 0 < tm <= 16/3, f"largest tau {tm:.4f}"))
x, A_, r = S.symbols('x a r', positive=True)      # r = sqrt(1+2v/a), so v=a(r^2-1)/2
v_ = A_*(r**2-1)/2; kap = (r-1)/2; psi = S.exp(-kap*x**2/2)
res = S.simplify((A_*(S.diff(psi, x, 2)-x*S.diff(psi, x))-v_/2*(x**2-1)*psi)/psi - (A_+v_-A_*r)/2)
P.append(("symbolic: Gaussian ground state and eigenvalue (a+v-w)/2 per real mode", res == 0, f"residual {res}"))
worst = -9; low = 9
for g, nm in ((g2, 'N=2'), (g3, 'N=3')):
    asym = abs(g.LA+g.LA.T).max(); P.append((f"{nm}: matrix of L_A antisymmetric", asym < 1e-9, f"max defect {asym:.1e}"))
    for v in (-9.5, -5, 3, 20):
        H = g.K(0, v); top = eigsh(H, k=1, which='LA', return_eigenvectors=False)[0]
        worst = max(worst, top-GN(v, g.N))
        for lam in (0.5, 2, 5):
            for t in (0.02, 0.2):
                val = math.log(expm_multiply(t*g.K(lam, v), one(g))[0])
                worst = max(worst, val-t*GN(v, g.N)); low = min(low, val)
P.append(("0 <= log E exp(-(v/2)V) <= t G_N(v), lambda in {0.5,2,5}", worst < 1e-9 and low > -1e-9, f"largest excess {worst:.2e}, smallest log {low:.2e}"))
val = math.log(expm_multiply(1.0*g2.K(0.5, 20), one(g2))[0])
P.append(("negative control: rate G_N/2 is too small", val > 0.5*GN(20, 2), f"log={val:.4f} > {0.5*GN(20,2):.4f}"))
report(1, P, "two-sided bound for the spatial mean, stationary data, all lambda and t, s>=-pi^2/(2 lambda)")

# ===== CLAIM 2 =====
P = []
z2 = S.summation(1/S.Symbol('k', positive=True, integer=True)**2, (S.Symbol('k', positive=True, integer=True), 1, S.oo))
P.append(("exact: Var(height minus mean)=2*zeta(2)/(4 pi^2)=1/12", S.simplify(2*z2/(4*S.pi**2)-S.Rational(1, 12)) == 0, "sympy"))
worst, low = -9, 9
for lam, s, t, xx in itertools.product((0.5, 2), (-1.0, 0.7, 2.0), (0.02, 0.2), (0.0, 0.3)):
    v = 2*lam*s; c0, c1 = g2.g(0.0), g2.g(xx)
    left, right = g2.expvec([-s*c for c in c0]), g2.expvec([s*c for c in c1])
    # <left, exp(t K) right>: K acts on functions of the starting point
    val = math.log(left@expm_multiply(t*g2.K(lam, v), right))
    worst = max(worst, val-(s*s*2*sum(c*c for c in c0)+t*GN(v, 2))); low = min(low, val)
P.append(("Galerkin N=2 point height: 0 <= log <= 2 s^2 Var_N + t G_N", worst < 1e-9 and low > -1e-6, f"largest excess {worst:.2e}, smallest log {low:.2e}"))
def pt(y, t): return 1+2*mp.fsum(mp.exp(-a(k)*t)*mp.cos(2*mp.pi*k*y) for k in range(1, 60))
def mm(l): return mp.mpf(l)+mp.mpf(l)**3/3
good, info = True, []
for l, t, xx in itertools.product(('0.1', '0.5', '1', '1.5'), ('0.02', '0.3', '3'), (0, mp.mpf('0.3'))):
    l_, t_ = mp.mpf(l), mp.mpf(t); s = -2*l_
    ex = mp.log(mp.quad(lambda y: pt(xx-y, t_)*mp.exp(2*l_**2*y*(1-y)), [0, .1, .2, .3, .4, .6, .8, .9, 1]))+2*l_*mm(l)*t_
    lo, up = s*s*t_/2, s*s*t_/2+s*s/6+t_*G(2*l_*s)[0]
    good &= bool(lo <= ex <= up)
    if t == '3' and xx == 0: info.append(f"lam={l}: {mp.nstr(lo,5)}<={mp.nstr(ex,5)}<={mp.nstr(up,5)}")
P.append(("exact continuum first moment E Z, stationary data, t in {0.02,0.3,3}", good, "; ".join(info)))
report(2, P, "two-sided bound for the height at a point, stationary data")

# ===== CLAIM 3 =====
def rho(s): s = abs(mp.mpf(s)); return 1-s*mp.sqrt(mp.pi/8)*mp.exp(s*s/8)*mp.erfc(s/mp.sqrt(8))
P = []
err = max(abs(rho(s)-mp.quad(lambda r: 4*r*mp.exp(-2*r*r-s*r), [0, 1, 3, 9])) for s in (0.1, 1, 4, 10))
P.append(("rho(s)=E exp(-s M), M Rayleigh with P(M>r)=exp(-2 r^2)", err < 1e-18, f"max error {mp.nstr(err,3)}"))
P.append(("E M = sqrt(pi/8)", abs(mp.quad(lambda r: 4*r*r*mp.exp(-2*r*r), [0, 1, 3, 9])-mp.sqrt(mp.pi/8)) < 1e-18, mp.nstr(mp.sqrt(mp.pi/8), 8)))
rng = np.random.default_rng(1); good = True; ctrl = False
for _ in range(2000):
    lam = rng.uniform(.2, 3); Kx = rng.exponential(size=40)**3; b = rng.normal(size=40).cumsum()/6; b -= b[0]
    hb, hf = -np.log(Kx@np.exp(-2*lam*b))/(2*lam), -np.log(Kx.sum())/(2*lam); av = Kx@b/Kx.sum()
    good &= hf+b.min()-1e-12 <= hb <= min(hf+b.max(), hf+av)+1e-12; ctrl |= hb < hf+av-1e-3
P.append(("comparison h_flat+min b <= h_b <= h_flat+<b>_K on random positive kernels", bool(good), "2000 samples"))
P.append(("negative control: reversed Jensen inequality", bool(ctrl), "fails on samples, as it must"))
r1 = [(l, 2*mp.mpf(l)*mm(l), 2*mp.mpf(l)**2+G(-4*mp.mpf(l)**2)[0]) for l in ('0.1', '0.5', '1', '1.5')]
P.append(("exact continuum first moment E Z=1, flat data: exact rate <= bound", all(e <= u for _, e, u in r1), "; ".join(f"lam={l}: {mp.nstr(e,7)}<={mp.nstr(u,7)}" for l, e, u in r1)))
@functools.lru_cache(None)
def second(l):                       # (kappa, [q_n]) of the two-body problem
    c = 2*mp.mpf(l)**2; kp = mp.findroot(lambda z: z*mp.tanh(z/2)-c, (mp.sqrt(2*c), 2*mp.sqrt(2*c)+c), solver='anderson')
    f = lambda q: q*mp.sin(q/2)+c*mp.cos(q/2); qs = []
    for n in range(1, 41): qs.append(mp.findroot(f, ((2*n-1)*mp.pi, 2*n*mp.pi), solver='anderson'))
    assert all((2*n-1)*mp.pi < qs[n-1] < 2*n*mp.pi for n in range(1, 41)) and abs(kp*mp.tanh(kp/2)-c) < 1e-20
    return kp, qs
def EZ2(l, t):
    kp, qs = second(l); A = mp.sinh(kp)/kp; r = A/(mp.mpf(1)/2+A/2)*mp.exp(kp**2*t)
    return r+mp.fsum((mp.sin(q)/q)/(mp.mpf(1)/2+mp.sin(q)/(2*q))*mp.exp(-q*q*t) for q in qs)
good, info = True, []
for l, t in itertools.product(('0.1', '0.5', '1', '1.1'), ('0.02', '0.3', '3')):
    l_, t_ = mp.mpf(l), mp.mpf(t); s = -4*l_; ex = mp.log(EZ2(l, t_))+4*l_*mm(l)*t_
    lo, up = s*s*t_/2-abs(s)*mp.sqrt(mp.pi/8), s*s*t_/2+s*s/6+t_*G(2*l_*s)[0]; good &= bool(lo <= ex <= up)
P.append(("exact continuum second moment, flat data, t in {0.02,0.3,3}: inside the bounds", good, "lam in {0.1,0.5,1,1.1}"))
sm = EZ2('0.5', mp.mpf('1e-3')); chaos = 1+4*mp.mpf('0.25')*mp.sqrt(mp.mpf('1e-3')/mp.pi)
P.append(("two-body formula against its short-time expansion 1+4 lam^2 sqrt(t/pi)", abs(sm-chaos) < 1e-3, f"{mp.nstr(sm,8)} vs {mp.nstr(chaos,8)}"))
r2 = [(l, second(l)[0]**2+4*mp.mpf(l)*mm(l), 8*mp.mpf(l)**2+G(-8*mp.mpf(l)**2)[0]) for l in ('0.1', '0.5', '1', '1.1')]
P.append(("exact second-moment rate <= bound", all(e <= u for _, e, u in r2), "; ".join(f"lam={l}: {mp.nstr(e,7)}<={mp.nstr(u,7)}" for l, e, u in r2)))
l_ = mp.mpf('0.5'); P.append(("negative control: wrong centring m=lam+lam^3/2", 2*l_*(l_+l_**3/2) > 2*l_**2+G(-4*l_**2)[1], "violates the first-moment bound, as it must"))
l_ = mp.mpf('0.1'); P.append(("negative control: v^2/25 in place of G", 2*l_*mm('0.1') > 2*l_**2+(4*l_**2)**2/25, "violates the first-moment bound, as it must"))
report(3, P, "two-sided bound for the height at a point, flat data")

# ===== CLAIM 4 =====
P = []; ok1 = ok2 = ok3 = True
for v in (0.01, 0.5, 1, 3, 9, 30, 100, 1000, 1e5):
    lo, hi = G(v); ok1 &= bool(hi <= mp.mpf(v)**2/24 and lo <= hi); ok2 &= bool(hi <= 2*mp.mpf(v)**1.5/(3*mp.pi))
for v in (-0.01, -1, -5, -9, -mp.pi**2): ok3 &= bool(G(v)[1] <= mp.mpf(v)**2/6)
P += [("G(v)<=v^2/24, v>=0", ok1, "enclosures"), ("G(v)<=2 v^{3/2}/(3 pi), v>=0", ok2, "enclosures"), ("G(v)<=v^2/6, -pi^2<=v<=0", ok3, "enclosures")]
def FEW(v): return mp.mpf(v)/2+mp.nsum(lambda k: mp.bernoulli(2*int(k)-2)*mp.mpf(v)**int(k)/(mp.factorial(int(k))*mp.factorial(int(k)-1)), [2, 60], method='direct')/2
e = [(v, G(v), FEW(v)-mp.mpf(v)/2) for v in (-3, 1, 3)]
P.append(("G(v)=F_EW(v)-v/2 with the published series", all(l-1e-15 <= f <= h+1e-15 for _, (l, h), f in e), "v=-3,1,3 inside the enclosures"))
def c2(l): return 2*l*mp.quad(lambda u: u*u*mp.exp(-u*u)/mp.tanh(l*u), [0, 1, 3, 12])
w = [(l, c2(l), 1+mp.mpf(l)**2/3) for l in (0.1, 0.5, 1, 3, 10)]
P.append(("published exact diffusivity satisfies 1<=c_2<=1+lambda^2/3", all(1 <= c <= u for _, c, u in w), "; ".join(f"{l}: {mp.nstr(c,6)}<={mp.nstr(u,6)}" for l, c, u in w)))
P.append(("negative control: 1+lambda^2/4 is not an upper bound", c2(0.5) > 1+0.25/4, f"c_2(0.5)={mp.nstr(c2(0.5),7)}"))
report(4, P, "explicit variance and tail bounds")

# ===== CLAIM 5 =====
P = []
def riccati(k, v, t):                # E exp(-(v/2) int (x^2-1)) for one real stationary OU mode, by its ODE
    ak = a(k); f = lambda s_, y: [mp.mpf(v)/2-2*ak*y[0]-4*ak*y[0]**2, mp.mpf(v)/2-2*ak*y[0]]
    y = [mp.mpf(0)]*2; n = 4000; h = mp.mpf(t)/n
    for _ in range(n):
        k1 = f(0, y); k2 = f(0, [y[i]+h/2*k1[i] for i in (0, 1)]); k3 = f(0, [y[i]+h/2*k2[i] for i in (0, 1)]); k4 = f(0, [y[i]+h*k3[i] for i in (0, 1)])
        y = [y[i]+h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]) for i in (0, 1)]
    return (mp.exp(y[1])/mp.sqrt(1+2*y[0]))**2
err = max(abs(riccati(k, v, t)*product(v, t, k-1)/product(v, t, k)-1) for k in (1, 2) for v, t in ((-6, .1), (5, .1), (40, .3)))
P.append(("stationary product factor against its Riccati equation", err < 1e-10, f"max relative error {mp.nstr(err,3)}"))
fl = abs(product(5, .1, 2, stat=False)/product(5, .1, 2)-1)
P.append(("negative control: flat factor is not the stationary one", fl > 1e-3, f"relative difference {mp.nstr(fl,3)}"))
seq = [abs(expm_multiply(0.2*g2.K(l, 5), one(g2))[0]/float(product(5, .2, 2))-1) for l in (0.4, 0.2, 0.1, 0)]
P.append(("Galerkin N=2 tends to the product as lambda->0", seq[0] > seq[1] > seq[2] and seq[3] < 1e-9, " ".join(f"{q:.1e}" for q in seq)))
T = 40; rate = mp.log(product(3, T, 60))/T; P.append(("growth rate of the product equals G", abs(rate-mp.fsum(term(k, 3) for k in range(1, 61))) < 1e-2, mp.nstr(rate, 8)))
report(5, P, "sharpness: explicit limit as lambda->0 at fixed v=2 lambda s")

sys.exit(0 if len(results) == 5 and all(results.values()) else 1)
