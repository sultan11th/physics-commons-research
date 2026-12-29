#!/usr/bin/env python3
"""Checker. Run: python3 -I verify.py  (numpy, scipy, mpmath). Exit code 0 only if every claim passes.
Interval arithmetic (mpmath.iv, 100 bits) for every number that enters a theorem. The lemmas themselves are proved in proof.md."""
import sys, math, itertools
from fractions import Fraction
import numpy as np, scipy.linalg as sl
import mpmath
from mpmath import mp, iv
iv.prec = 100; mp.dps = 50
I = iv.mpf; PI = iv.pi
def up(x): return I(x).b
def lo(x): return I(x).a
ok_all = True; bessel_max = mp.mpf(0); BESSEL_TESTED = 500
def claim(n, ok, text):
    global ok_all; ok_all &= bool(ok); print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)
def lemma(ok, text):
    global ok_all; ok_all &= bool(ok); print("LEMMA 2 (%s): %s" % ("test passed" if ok else "TEST FAILED", text), flush=True)
def dec(s): return I(s)                         # decimal string -> enclosing interval
def show(x, d=7, down=False):
    """decimal string with d significant digits, rounded up (or down): the printed bound is never sharper than the computed one."""
    x = mp.mpf(x)
    if x == 0 or mp.isinf(x): return str(x)
    e = int(mp.floor(mp.log10(abs(x)))) - d + 1; q = x/mp.mpf(10)**e
    return mpmath.nstr((mp.floor(q) if down else mp.ceil(q))*mp.mpf(10)**e, d)

# ---------- enclosures ----------
def bessel(nu, x):
    """I_nu(x), integer nu, x>0 interval. Positive series, tail bounded by a geometric series of ratio <= 1/2."""
    global bessel_max; bessel_max = max(bessel_max, up(x))
    q = x*x/4; t = I(1)
    for j in range(1, nu+1): t = t*(x/2)/j
    s = t; k = 0
    while True:
        k += 1; t = t*q/(k*(k+nu)); s += t
        if up(q/((k+1)*(k+1+nu))) < 0.5 and up(t) < lo(s)*mp.mpf(2)**-110: break
    return s + iv.mpf([0, up(2*t)])
def logz(c): return iv.log(bessel(1, 2*c)/c)     # z(c)=int exp(c tr U)dU = I_1(2c)/c
def kappa(k):
    """upper enclosure of kappa(k)=1/(4c(1-c)), c=cos(k/2), used only for 0<k<=2pi/3; the value is 1 beyond."""
    s = iv.sin(k/4); return 1/(8*iv.cos(k/2)*s*s)
def Akap(k):                                     # antiderivative of kappa on (0,2pi/3]
    c = iv.cos(k/2); s = iv.sin(k/2); return (iv.log((1+s)/c) - iv.cos(k/4)/iv.sin(k/4))/2
def Mb(b, L, a=2): return ((1+a/b)**L - 1)/8     # sum rule constant (a=4 is the published SU(2) constant of Borgs and Seiler)
def test_enclosures():
    rng = np.random.default_rng(5); bad = 0
    for x in list(rng.uniform(0.01, BESSEL_TESTED, 80)) + [1e-3, 0.5, 400.0, 476.4, float(BESSEL_TESTED)]:
        for nu in (1, 2):
            e = bessel(nu, I(float(x))); v = mp.besseli(nu, mp.mpf(float(x))); bad += not (e.a <= v <= e.b)
    for k in list(rng.uniform(1e-3, 2.09, 40)):
        k = float(k); e = kappa(I(k)); c = mp.cos(mp.mpf(k)/2); v = 1/(4*c*(1-c)); bad += not (e.a <= v <= e.b)
        d = Akap(I(2.0)) - Akap(I(k)) if k < 1.9 else None
        if d is not None:
            v = mp.quad(lambda t: 1/(4*mp.cos(t/2)*(1-mp.cos(t/2))), mp.linspace(k, 2, 9)); bad += not (d.a-mp.mpf(10)**-20 <= v <= d.b+mp.mpf(10)**-20)
    return bad == 0

# ---------- Lemma 2 (written proof): sum rule, numerical test plus exact noise identity ----------
def qmul(a, b):
    a0,a1,a2,a3 = np.moveaxis(a,-1,0); b0,b1,b2,b3 = np.moveaxis(b,-1,0)
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0], -1)
def ptrace(V):
    g = V[..., 0, :]
    for l in range(1, V.shape[-2]): g = qmul(g, V[..., l, :])
    return g[..., 0]
def haar(rng, *s):
    v = rng.normal(size=s+(4,)); return v/np.linalg.norm(v, axis=-1, keepdims=True)
def sup_ratio(rng, b, L, nc, sign, n=260):
    """largest <psi,(1/2)|dPhi|^2 K psi>/<psi,K psi>/nc over all psi on n random points (regularised, so a lower estimate of the true sup)."""
    V = haar(rng, n, nc, L); X = V.reshape(n, -1); K = np.exp(2*b*(X@X.T) - 2*b*nc*L); Phi = ptrace(V)@sign
    D = 0.5*(Phi[:, None]-Phi[None])**2*K
    return sl.eigh(D, K+1e-10*np.eye(n), eigvals_only=True, subset_by_index=[n-1, n-1])[0]/nc
def noise_identity(rng, b, L):
    """average of P(v+z)P(v'+z) over z (exact second moments through signs +-sigma) against the segment formula of proof.md."""
    v, w = haar(rng, L), haar(rng, L); s = math.sqrt(1/(2*b)); tot = 0.
    S = np.array(list(itertools.product((-s, s), repeat=4*L))).reshape(-1, L, 4); tot = np.mean(ptrace(v+S)*ptrace(w+S))
    def ordered(a, i, j):                         # product of links i+1..j-1 cyclically
        g = np.array([1., 0, 0, 0]); k = (i+1) % L
        for _ in range((j-i-1) % L if j != i else L-1): g = qmul(g, a[k]); k = (k+1) % L
        return g
    f = ptrace(v)*ptrace(w)
    for r in range(1, L+1):
        for T in itertools.combinations(range(L), r):
            p = 0.25*b**-r
            for a in range(r): p *= 2*float(ordered(v, T[a], T[(a+1) % r])@ordered(w, T[a], T[(a+1) % r]))
            f += p
    return abs(tot-f), tot-ptrace(v)*ptrace(w) <= ((1+2/b)**L-1)/4+1e-12

# ---------- claims 1, 2: infrared constant ----------
def Imean(v, ks):
    """upper bound of (1/pi) int_0^pi min(v,kappa) for v>=1: any split point ks in (0,2pi/3] is allowed."""
    return (v*ks + (Akap(2*PI/3) - Akap(ks)) + PI/3)/PI
def G_upper(N):
    f = I(1) if N == 2 else I(N)/(N-1); tot = I(0)
    for a in range(1, N//2+1):
        n = 2*N-1 if 2*a == N else 8*a
        k = 2*PI*a/N; v = f*(kappa(k) if 3*a < N else I(1))
        vm = max(float(v.mid), 1.0); c = (1+math.sqrt(max(0., 1-1/vm)))/2; ks = min(2*math.acos(min(1., c)), 2.0943951)
        tot += n*Imean(v, I(ks))
    return up(tot/(N*N))
def Ginf_upper(cells=3000):
    k1 = PI/50; x = k1/4; s = 3*k1*2*(x/iv.sin(x))**2/iv.cos(k1/2)       # kappa k^2 <= 2 (x/sin x)^2/cos(k1/2) on (0,k1]
    K = 2*PI/3; h = (K-k1)/cells
    for i in range(cells):
        a = k1+h*i; bb = a+h; s += kappa(a)*(bb**3-a**3)
    return up((s + PI**3 - K**3)/PI**3)
def ratio(M, G):
    m = I(1)/4 - M*G; return up(M/m) if lo(m) > 0 else mp.inf
def Qbound(R, N):                                  # Q_N <= (1+3 rho^N)^-8, rho >= 1-R/N^2
    return up((1+3*(1-I(R)/(N*N))**N)**-8)

# ---------- claims 3, 4: plaquette route ----------
def Fup(b, h):
    m = bessel(2, 2*h)/bessel(1, 2*h); return 6*b*(2-m**2-m**4) + 3*(2*h*m-logz(h))
def Flow(b, N):
    s = 3*N**4-3; c = 6*N**4*b/s; return I(s)/N**4*(2*c-logz(c))
def peel(N):
    """build the plaquette set S of proof.md and remove plaquettes one at a time by a link that no remaining plaquette contains."""
    def link(x, m): x = tuple(i % N for i in x); return (x, m)
    def plaq(x, m, n):
        e = lambda y, k: tuple(y[i]+(i == k) for i in range(4)); return frozenset([link(x, m), link(e(x, m), n), link(e(x, n), m), link(x, n)])
    R = range(N); S = []
    S += [plaq((t,a,b,c), 0, j) for t in range(N-1) for a in R for b in R for c in R for j in (1,2,3)]
    S += [plaq((0,a,b,c), 1, j) for a in range(N-1) for b in R for c in R for j in (2,3)]
    S += [plaq((0,0,b,c), 2, 3) for b in range(N-1) for c in R]
    S += [plaq((N-1,a,b,c), 0, 3) for a in R for b in R for c in range(N-1)] + [plaq((N-1,a,b,0), 0, 2) for a in R for b in range(N-1)] + [plaq((N-1,a,0,0), 0, 1) for a in range(N-1)]
    S += [plaq((0,N-1,b,c), 1, 3) for b in R for c in range(N-1)] + [plaq((0,N-1,b,0), 1, 2) for b in range(N-1)]
    S += [plaq((0,0,N-1,c), 2, 3) for c in range(N-1)]
    if len(set(S)) != len(S) or any(len(p) != 4 for p in S): return -1, False
    of = {}
    for i, p in enumerate(S):
        for l in p: of.setdefault(l, set()).add(i)
    stack = [l for l in of if len(of[l]) == 1]; gone = 0; alive = [True]*len(S)
    while stack:
        l = stack.pop()
        if len(of[l]) != 1: continue
        i = next(iter(of[l])); alive[i] = False; gone += 1
        for q in S[i]:
            of[q].discard(i)
            if len(of[q]) == 1: stack.append(q)
    return len(S), gone == len(S)
def plaquette_route(N, b, b1, h, e0, Mfac=1, a=2):
    """returns (delta upper, eps certificate holds, bound on Q_N). Shows eps > e0, valid for every coupling >= b."""
    b, b1, h, e0 = dec(b), dec(b1), dec(h), dec(e0)
    d = up((Fup(b, h)-Flow(b1, N))/(12*(b-b1)))
    u = 1 - I(d)*(1+e0)                             # vacuum plaquette when eps<=e0
    q = I(lo(u))**N; S = (1 + 4*sum((q**j for j in range(1, N//2)), I(0)) + 2*q**(N//2))/4
    rho = 1 - Mfac*Mb(b, N, a)/S
    good = lo(rho) > 0 and lo(3*rho**N) > e0.b
    P = max(up((1+e0**2)/(1+e0)**2), mp.mpf(1)/2)
    return d, good, up(I(P)**8), lo(S), lo(rho)

def main():
    print("mpmath %s numpy %s" % (mpmath.__version__, np.__version__))
    enc = test_enclosures(); print("enclosure functions contain the 50 digit values:", enc)
    global ok_all, bessel_max; ok_all &= enc; bessel_max = mp.mpf(0)   # from here on only arguments used for the claims are recorded
    # Lemma 2
    rng = np.random.default_rng(2026); worst = 0; ctrl = 0
    for b in (0.5, 1., 2., 4.):
        for L in (1, 2, 3):
            for nc in (1, 2):
                for sg in ([1.]*nc, [1.]+[-1.]*(nc-1)):
                    r = sup_ratio(rng, b, L, nc, np.array(sg)); worst = max(worst, r/(((1+2/b)**L-1)/8))
                    if L == 1: ctrl = max(ctrl, r/(1/(8*b)))
    nid = [noise_identity(rng, b, L) for b in (1., 3., 10.) for L in (1, 2, 3)]
    ok = worst <= 1 and max(x[0] for x in nid) < 1e-12 and all(x[1] for x in nid)
    print("  negative control: with half the constant the sum rule is violated by a factor %.3f" % ctrl); ok &= ctrl > 1
    lemma(ok, "written proof in proof.md section 2, numerical test only here: sum rule M=((1+2/b)^L-1)/8, largest tested ratio to the bound %.3f, noise identity error %.1e" % (worst, max(x[0] for x in nid)))
    # claims 1, 2
    N1 = 600; Rmax = 0; Qmax = 0; Gmax = 0; good = True
    for N in range(2, N1+1):
        G = G_upper(N); Gmax = max(Gmax, G); R = ratio(I(up(Mb(I(5)*N/2, N))), I(G)); Rmax = max(Rmax, R)
        if R >= N*N: good = False; break
        Qmax = max(Qmax, Qbound(R, N))
    Gi = Ginf_upper(); N = N1+1; f = I(N)/(N-1)
    Gt = up(f*(I(Gi) + (I(4)/N)*(1+iv.log(I(N)/2)))); Mt = I(up((iv.exp(dec("0.8"))-1)/8)); Rt = ratio(Mt, I(Gt))
    Qt = up((1+3*(1-I(3)/N))**-8)
    print("  G_N <= %s for N<=%d, G_inf <= %s, tail G <= %s" % (show(Gmax), N1, show(Gi), show(Gt)))
    digits = Gmax <= dec("1.2324").a and Gi <= dec("1.2330").a and Gt <= dec("1.2798").a and Rmax <= dec("2.4930").a and Rt <= dec("2.8394").a and Qmax <= dec("0.000176").a and Qt <= dec("0.0000158").a
    print("  constants printed in proof.md section 6 (1.2324, 1.2330, 1.2798, 2.4930, 2.8394, 1.76e-4, 1.58e-5) are upper bounds:", digits)
    claim(1, digits and good and Rmax <= 3 and Rt <= 3, "b>=2.5N, all N>=2: 1-lambda/lambda_0 <= 3/N^2 (constant <= %s for N<=%d, <= %s beyond)" % (show(Rmax, 5), N1, show(Rt, 5)))
    claim(2, good and Qmax <= dec("0.0002").a and Qt <= dec("0.0002").a and Rt <= 3, "b>=2.5N, all N>=2: Q_N(b) <= 0.0002 (largest bound %s for N<=%d, %s beyond)" % (show(Qmax, 4), N1, show(Qt, 4)))
    bad = ratio(I(up(Mb(I(10), 8))), I(G_upper(8)))
    print("  negative control: at b=10, N=8 the infrared route gives nothing:", bad == mp.inf); ok_all &= bad == mp.inf
    # claim 3
    n, pe = peel(8); print("  plaquette set for N=8: %d = 3*8^4-3, removable one by one: %s" % (n, pe))
    d, g, Q, S, rho = plaquette_route(8, "10", "3.02", "58.2", "0.007")
    ok = n == 3*8**4-3 and pe and g and Q <= dec("0.8948").a and d <= dec("0.1216").a and S >= dec("0.777").b and rho >= dec("0.469").b
    print("  certified: 1-u <= 0.1216, S >= 0.777, rho >= 0.469 (computed %s, %s, %s)" % (show(d), show(S, down=True), show(rho, down=True)))
    bad = plaquette_route(8, "10", "3.02", "58.2", "0.007", Mfac=2)[1]; bad2 = plaquette_route(8, "8", "2.41", "46.2", "0.0019")[1]
    print("  negative controls (sum rule constant doubled, coupling b=8) must fail:", not bad and not bad2); ok &= not bad and not bad2
    pub = plaquette_route(8, "10", "3.02", "58.2", "0.007", a=4)[1]
    pubA = ratio(I(up(Mb(I(10), 4, 4))), I(G_upper(4))) == mp.inf; pubB = ratio(I(up(Mb(I(5), 2, 4))), I(G_upper(2))) > 3
    print("  comparison: with the published constant ((1+4/b)^L-1)/8 the same computations do not give claim 3, claim 1 at N=2, b=5, or a 4^3 bound at b=10:", not pub and pubB and pubA); ok &= not pub and pubA and pubB
    claim(3, ok, "Q_8(b) <= 0.8948 < 0.9696 for every b>=10 (bound %s)" % show(Q))
    # claim 4
    ok = True
    for N, b, b1, h, e0, dd, qq in ((8,"9.6","2.89","55.8","0.0021","0.1266","0.9671"), (16,"23","6.97","136.2","0.0021","0.0533","0.9671"), (24,"40","12.14","238.2","0.0036","0.0308","0.9443")):
        d, g, Q, S, rho = plaquette_route(N, b, b1, h, e0); o = g and Q <= dec(qq).a and d <= dec(dd).a and dec(qq).b < dec("0.9696").a; ok &= o
        print("  N=%d, every b>=%s: 1-u <= %s, Q_N <= %s %s" % (N, b, dd, qq, "ok" if o else "FAILS"))
    claim(4, ok, "Q_N(b) < 0.9696 for (N=8, b>=9.6), (N=16, b>=23), (N=24, b>=40)")
    # claim 5
    r3 = up(I(ratio(I(up(Mb(I(10), 3))), I(G_upper(3))))/9); r4 = up(I(ratio(I(up(Mb(I(10), 4))), I(G_upper(4))))/16)
    claim(5, r3 <= dec("0.0679").a and r4 <= dec("0.0891").a, "b=10: 1-lambda_1/lambda_0 <= 0.0679 on 3^3 and <= 0.0891 on 4^3 (bounds %s, %s)" % (show(r3), show(r4)))
    inrange = bessel_max <= BESSEL_TESTED; ok_all &= bool(inrange)
    print("largest Bessel argument used: %s, inside the tested range (0, %d]: %s" % (show(bessel_max, 6), BESSEL_TESTED, bool(inrange)))
    print("ALL PASS" if ok_all else "SOME FAIL"); return 0 if ok_all else 1
if __name__ == "__main__": sys.exit(main())
