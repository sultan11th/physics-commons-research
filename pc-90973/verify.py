#!/usr/bin/env python3
"""Checks for the inverse-order penalty of spherical encoding. Run: python3 -I verify.py  (about one minute).
Exact parts use fractions. Parts marked (float) are numerical tests of lemmas that are proved in proof.md."""
import sys, math, random
from fractions import Fraction as Fr
import numpy as np
from scipy.fft import dst
from scipy.linalg import eigh

random.seed(5); rng = np.random.default_rng(5)
results = {}
def check(claim, name, ok, info=""):
    results.setdefault(claim, []).append(bool(ok))
    print("  [%s] claim %d: %s %s" % ("ok" if ok else "BAD", claim, name, info), flush=True)

# ---------- exact polynomials on [0,1], lists of Fractions ----------
def add(a, b, s=1):
    m = max(len(a), len(b)); return [(a[i] if i < len(a) else Fr(0)) + s*(b[i] if i < len(b) else Fr(0)) for i in range(m)]
def mul(a, b):
    r = [Fr(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i+j] += x*y
    return r
def sc(a, c): return [c*x for x in a]
def J(a): return [Fr(0)] + [x/(i+1) for i, x in enumerate(a)]
def der(a): return [i*x for i, x in enumerate(a)][1:] or [Fr(0)]
def I01(a): return sum(x/(i+1) for i, x in enumerate(a))
def ev(a, t):
    r = 0
    for x in reversed(a): r = r*t + x
    return r
def Q(a, b): return I01(mul(J(a), J(b)))
def gap(n, deg=2):
    """random polynomial with moments 0..n equal to zero (Rodrigues form)"""
    p = [Fr(random.randint(-5, 5)) for _ in range(deg)] + [Fr(random.randint(1, 5))]
    for _ in range(n+1): p = mul(p, [Fr(0), Fr(1), Fr(-1)])
    for _ in range(n+1): p = der(p)
    return p
def moment(a, j): return I01(mul([Fr(0)]*j+[Fr(1)], a))
T1 = [Fr(0), Fr(1)]; T2 = [Fr(0), Fr(0), Fr(1)]

print("exact identities")
ok = okneg = True
for n in range(0, 7):
    for _ in range(3):
        u = gap(n+2); r = J(J(u)); tu = mul(T1, u); ttu = mul(T2, u)
        ok &= all(moment(ttu, j) == 0 for j in range(n+1)) and Q(tu, tu)-Q(u, ttu) == 3*I01(mul(r, r)) > 0
bad = gap(0); bad = add(bad, [Fr(1)]); rb = J(J(bad))         # negative control: zeroth moment is not zero
okneg = Q(mul(T1, bad), mul(T1, bad))-Q(bad, mul(T2, bad)) != 3*I01(mul(rb, rb))
check(1, "surgery identity Q(tu)-Q(u,t^2u)=3 int r^2 (exact, n=0..6)", ok)
check(1, "negative control: identity fails when a moment is wrong", okneg)

# ---------- Theorem B ingredients, exact ----------
ok = True
for n in range(0, 5):
    g = [gap(n, 3) for _ in range(3)]
    a = [moment(x, n+1) for x in g]; b = [moment(x, n+2) for x in g]
    c = [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
    if not any(c): c = [Fr(1), Fr(0), Fr(0)] if not a[0] and not b[0] else c
    u = add(add(sc(g[0], c[0]), sc(g[1], c[1])), sc(g[2], c[2])); r = J(J(u))
    ok &= any(c) and all(moment(u, j) == 0 for j in range(n+3)) and I01(mul(r, r))*I01(mul(u, u)) >= Q(u, u)**2 > 0
check(2, "three components always give a direction with two extra moments, and |r|^2|u|^2>=Q(u)^2 (exact)", ok)

# ---------- surgery and commutator with a pole at zeta0, exact / float ----------
def cpx(zr, zi):  # real polynomials |t-z|^2, Re (t-z)^2, Im (t-z)^2  (here (t-conj z)^2 is u/B divided by e)
    return [zr*zr+zi*zi, -2*zr, Fr(1)], [zr*zr-zi*zi, -2*zr, Fr(1)], [-2*zr*zi*-1, -2*zi]
ok1 = ok2 = ok3 = True; worst = 0.
gx, gw = np.polynomial.legendre.leggauss(400); gt = (gx+1)/2; gw = gw/2
fl = lambda a: ev([float(x) for x in a], gt)
for n in range(1, 5):
    zr, zi = Fr(random.randint(-3, 6), 5), Fr(random.randint(2, 6), 5)
    m2, re2, im2 = cpx(zr, zi)
    e, e2 = gap(n+2), gap(n+2)
    u, a = mul(m2, e), mul(m2, e2)              # both have Stieltjes transform zero at zeta0
    u1, u2, a1 = mul(re2, e), mul(im2, e), mul(re2, e2)
    ok1 &= all(moment(x, j) == 0 for x in (u, u1, u2, a1) for j in range(n+1))
    d = add(add(mul(u1, u1), mul(u2, u2)), mul(u, u), -1); ok2 &= not any(d)
    z = complex(float(zr), float(zi)); B = (gt-z)/(gt-z.conjugate()); B1 = (z-z.conjugate())/(gt-z.conjugate())**2; B2 = -2*B1/(gt-z.conjugate())
    # gain formula, r_i = J(rho_i' q) = rho_i q - J(rho_i u)
    qu, Uu, qa, Ua = J(u), J(J(u)), J(a), J(J(a))
    gain = float(Q(u1, u1)+Q(u2, u2)-Q(u, u))
    rho = [B.real, B.imag]; rp = [B1.real, B1.imag]
    sg = 1. if np.allclose(rho[1]*fl(u), fl(u2)) else -1.
    ri = [rho[0]*fl(qu)-fl(J(u1)), rho[1]*fl(qu)-sg*fl(J(u2))]
    rhs = sum(2*(gw*fl(Uu)*rp[i]*ri[i]).sum()+(gw*ri[i]**2).sum() for i in (0, 1))
    com = float(Q(u, a1)-Q(a, u1)); rhs2 = (gw*(2*B1.real*fl(qa)*fl(Uu)+B2.real*fl(Uu)*fl(Ua))).sum()
    scale = float(Q(u, u)); sc2 = math.sqrt(float(Q(u, u)*Q(a, a)))
    worst = max(worst, abs(gain-rhs)/scale, abs(com-rhs2)/sc2)
check(3, "multiplication by Re B, Im B keeps all moments (exact)", ok1)
check(3, "squares of the two new functions add up to u^2 (exact)", ok2)
check(3, "gain formula and commutator formula (float quadrature)", worst < 1e-9, "max rel err %.1e" % worst)

# ---------- angular tools (float) ----------
def angular(coef, N, M):
    """coef[j] = v_{N+j} (real, shape (J,d)). returns theta, G, q, U on the midpoint grid by the exact mode formulas"""
    th = (np.arange(M)+.5)*np.pi/M; k = np.arange(N, N+len(coef)).astype(float)
    top = N+len(coef)+3; s = np.sin(np.outer(th, np.arange(top)))
    def lower(v):  # sine coefficients -> sine coefficients of the primitive in t
        o = np.zeros_like(v); m = np.arange(len(v))
        for i in range(2, len(v)-1):
            o[i-1] += v[i]/(4*(i-1)); o[i+1] -= v[i]/(4*(i+1))
        return o
    v = np.zeros((top,)+coef.shape[1:]); v[N:N+len(coef)] = coef
    q = lower(v); U = lower(q)
    return th, s@v, s@q, s@U
def fval(coef, z): return np.array([sum(coef[j, i]*z**j for j in range(len(coef))) for i in range(coef.shape[1])])
coef = rng.normal(size=(6, 3))*np.array([1, .8, .5, .3, .2, .1])[:, None]
errs = []; z0 = 0.4*np.exp(1.1j); zeta = (1-(z0+1/z0)/2)/2
for N in (20, 40, 80, 160):
    M = 6000; th, G, q, U = angular(coef, N, M); t = (1-np.cos(th))/2; w = np.sin(th)/2*np.pi/M
    f = fval(coef, np.exp(1j*th)).T
    Bm = (q*w[:, None]).T@q; lead = (f*(np.sin(th)**3)[:, None]).T@f.conj()
    e1 = abs(16*N*N*Bm - (lead.real*np.pi/M)).max()/abs(lead*np.pi/M).max()
    B1 = (zeta-zeta.conjugate())/(t-zeta.conjugate())**2
    lhs = 2*(w*B1*q[:, 1]*U[:, 0]).sum(); r2 = (B1*np.sin(th)**4*(f[:, 0]*f[:, 1].conj()).imag).sum()*np.pi/M/16/N**3
    st = abs((w*G[:, 0]/(t-zeta)).sum()/(np.pi*z0**N*fval(coef, z0)[0])-1) if N == 20 else 0
    errs.append((e1, abs(lhs-r2)/abs(r2), st))
check(4, "Stieltjes transform equals pi z0^N f(z0) (float)", errs[0][2] < 1e-3, "rel err %.1e" % errs[0][2])
check(4, "energy tensor and commutator limits, error falls like 1/N (float)",
      all(errs[-1][i] < .05 and errs[-1][i] < .6*errs[-2][i] for i in (0, 1)), str([tuple(round(float(x), 4) for x in e[:2]) for e in errs]))
# final rigidity step: n0 x m(zeta0) vanishes for a plane and not for a genuinely spatial null curve
def rigidity(spin):
    t = gt; X = 2*t-1; th = np.arccos(-X); s = spin(np.exp(1j*th)); V = np.array([1-s*s, 1j*(1+s*s), 2*s]); a, b = V.real, V.imag
    n = np.cross(a.T, b.T); n /= np.linalg.norm(n, axis=1)[:, None]
    z0 = .5*np.exp(.9j); ze = (1-(z0+1/z0)/2)/2; s0 = spin(z0); V0 = np.array([1-s0*s0, 1j*(1+s0*s0), 2*s0]); n0 = np.cross(V0.real, V0.imag); n0 /= np.linalg.norm(n0)
    m = ((gw*(1-X*X)**1.5/(t-ze)**2)[:, None]*n).sum(0); return np.linalg.norm(np.cross(n0, m))/np.linalg.norm(m)
p0, p1 = rigidity(lambda z: .3+0*z), rigidity(lambda z: .3+.8*z)
check(4, "rigidity vector is zero for a planar curve, nonzero for a spatial one (negative control, float)", p0 < 1e-12 and p1 > .05, "%.1e, %.3f" % (p0, p1))

# ---------- compactness lemma: Green identity with the tapered weight (float) ----------
def green(alpha, cf, wrong=0.):
    gb, wb = np.polynomial.legendre.leggauss(40); b = (gb+1)*np.pi/4; wb = wb*np.pi/4
    A = np.linspace(-16, 16, 641); da = A[1]-A[0]; vx, vw = np.polynomial.legendre.leggauss(120)
    g0 = lambda x: 2*np.log(np.cosh(np.clip(x, -300, 300)/2))
    def E(a, b):
        h = np.pi/2-b; v = vx*h; s = np.arctanh(np.clip(np.tan(b)*np.tan(v), -1+1e-15, 1-1e-15)); return (vw*h/np.pi*g0(a[:, None]+s)).sum(1)
    def Ea(a, b):
        h = np.pi/2-b; v = vx*h; s = np.arctanh(np.clip(np.tan(b)*np.tan(v), -1+1e-15, 1-1e-15)); return (vw*h/np.pi*np.tanh((a[:, None]+s)/2)).sum(1)
    F = lambda z: np.polyval(cf[::-1], z); dF = lambda z: np.polyval((cf*np.arange(len(cf)))[1:][::-1], z)
    tot = 0.
    for bi, wi in zip(b, wb):
        w = np.exp(A+1j*bi); z = (w-1)/(w+1); dz = 2*w/(w+1)**2; x, y = z.real, z.imag
        d = 1e-4; Eb = (E(A, bi+d)-E(A, bi-d))/(2*d); H = alpha*(1-2*bi/np.pi)-3*E(A, bi)
        dlogh = -.5*(-3*Ea(A, bi)-1j*(-2*alpha/np.pi-3*Eb))                  # (log h)' in the strip variable
        sig = (3*y-3*x*x*y+y**3)/4
        tot += wi*(sig*abs(dF(z)*dz-F(z)*dlogh)**2*np.exp(H)).sum()*da
    M = 4000; th = (np.arange(M)+.5)*np.pi/M; z = np.exp(1j*th); y = np.sin(th); f = F(z)
    xg, wg = np.polynomial.legendre.leggauss(3000)
    dE = np.array([2*yy/np.pi*(wg*(1-xg**2)*(-np.log(1-xg**2))/abs(zz-xg)**4).sum() for yy, zz in zip(y, z)])
    lhs = (y**3*2*(f.conj()*z*dF(z)).real).sum()*np.pi/M
    mdH = 2*alpha/np.pi/y-3*dE
    rhs = 4*tot+((abs(f)**2)*(.75*(np.sin(th)-np.sin(3*th))+y**3*mdH)).sum()*np.pi/M-(.75+wrong)*(wg*(1-xg**2)*F(xg)**2*np.exp(alpha)*(1-xg**2)**3).sum()
    return lhs, rhs, 4*tot
cf = np.array([.7, -1.1, .4, .6]); g1 = green(1.5, cf); g2 = green(1.5, cf, .1)
check(5, "Green identity with weight h (float)", abs(g1[0]-g1[1]) < 2e-3*g1[2], "%.5f %.5f remainder %.3f" % g1)
check(5, "negative control: a wrong diameter weight breaks it", abs(g2[0]-g2[1]) > 5e-3*g2[2])
x = np.linspace(0, 50, 200001); dl = .5-(1+x)**-2+.5*(1+2*x)**-2
check(5, "multiplier inequality used for the reserve p/4 (float grid)", (dl >= -1e-15).all() and (dl[x >= 1] > .25).all())

# ---------- planar construction (float) ----------
rows = []
for N in (50, 200, 800, 3200):
    M = 2**18; th = (np.arange(M)+.5)*np.pi/M; c = math.log(N)/2/math.pi; eps = N**-.5
    L = np.exp(-1j*c*np.log(1/np.tan(th/2))); Ls = eps/L; zN = np.exp(1j*N*th); ex = zN*(1+eps*zN**2)
    G = np.array([((L+Ls)*ex).imag, (1j*(L-Ls)*ex).imag]); peak = np.sqrt((G**2).sum(0)).max()
    v = dst(G, type=2, axis=1)/M; v = np.concatenate([np.zeros((2, 1)), v], 1)[:, :M]; low = abs(v[:, 1:N]).max()
    k = np.arange(M); qh = np.zeros_like(v); qh[:, 1:-1] = v[:, 2:]/4/np.maximum(k[1:-1], 1); qh[:, 2:] -= v[:, 1:-1]/4/k[2:]
    q = np.zeros((2, M)); s3 = dst(np.concatenate([qh[:, 1:], np.zeros((2, 1))], 1), type=3, axis=1)/2; q = s3
    K = 4*((q**2).sum(0)*np.sin(th)).sum()*np.pi/M/2/peak**2
    rows.append((N, N*(peak-1), N*(1-1.5*N*N*K)-.375*math.log(N), low))
check(5, "planar waveform: N(peak-1) <= 3+2/sqrt(N)+1/(2N) as proved, N*loss-(3/8)log N bounded (float)", all(a[1] <= 3+2/a[0]**.5+.5/a[0] and a[2] < 6 and a[3] < 1e-3 for a in rows), str([(a[0], round(float(a[1]), 3), round(float(a[2]), 3)) for a in rows]))

# ---------- finite-order primal/dual comparison (float) ----------
def modes(m, th): return np.sin(np.outer(th, m))/m
def fixed(n, d, it=60):
    N = n+2; M = max(1200, 40*N); R = 12*N+30; th = (np.arange(M)+.5)*np.pi/M; t = (1-np.cos(th))/2; w = np.sin(th)*np.pi/M/2
    k = np.arange(N, R+1); S = np.sin(np.outer(th, k)); JJ = lambda m: .25*(modes(m-1, th)-modes(m+1, th))
    q1 = JJ(k); U1 = .25*(JJ(k-1)/(k-1)-JJ(k+1)/(k+1)); P = np.polynomial.legendre.legvander(2*t-1, n)*np.sqrt(2*np.arange(n+1)+1)
    best = None
    for seed in range(2):
        g = S@(rng.normal(size=(len(k), d))*np.exp(-(k-N)/3)[:, None]); old = 0
        for _ in range(it):
            Y = -U1@(2/M*(S.T@g)); s = abs(Y).max(); Y = Y/s; c = (P.T*w)@Y
            for e in (1e-1, 1e-2, 1e-3, 1e-4):
                for _ in range(8):
                    r = Y-P@c; a = np.sqrt((r**2).sum(1)+e*e); gr = (P.T*w)@(r/a[:, None]); H = np.zeros(((n+1)*d,)*2)
                    for i in range(d):
                        for j in range(d): H[i*(n+1):(i+1)*(n+1), j*(n+1):(j+1)*(n+1)] = (P.T*(((i == j)/a-r[:, i]*r[:, j]/a**3)*w))@P
                    dl = np.linalg.solve(H, gr.T.ravel()).reshape(d, n+1).T; st = 1.; f0 = (w*a).sum()
                    while st > 1e-5 and (w*np.sqrt(((Y-P@(c+st*dl))**2).sum(1)+e*e)).sum() > f0: st /= 2
                    c = c+st*dl
                    if abs(dl).max() < 1e-9: break
            r = Y-P@c; g = r/np.sqrt((r**2).sum(1)+1e-9)[:, None]; val = 4*(w[:, None]*(q1@(2/M*(S.T@g)))**2).sum()
            if abs(val-old) < 1e-9*val: break
            old = val
        lam = s*np.sqrt((r**2).sum(1)); A = (S*(lam*w)[:, None]).T@S; Bq = (q1*w[:, None]).T@q1
        nu = 1/eigh(Bq, A, eigvals_only=True)[::-1][:3]; Lm = (w*lam).sum(); sv = np.linalg.svd(g*np.sqrt(w)[:, None], compute_uv=False)
        if best is None or val > best[0]: best = (val, 4*Lm/nu[0], 12*Lm/nu.sum(), sv)
    return best
ok = okb = True; line = []; pen = []; store = {}
for n in (2, 4, 6):
    F, D, Sd, sv = fixed(n, 3); store[n] = (F, Sd); ok &= abs(F/D-1) < 2e-3 and sv[2] < 1e-3*sv[0]; line.append("n=%d F=%.6f dual=%.6f third sv %.0e" % (n, F, D, sv[2]))
    pen.append((n, (n+2)*(1-Sd/F))); okb = okb and F-Sd >= Sd**4/144/F
check(1, "ascent with three free axes ends in a plane, value equals the dual value (float)", ok, " | ".join(line))
check(2, "inequality holds with the discretised dual value in place of S_n (float, n=2,4,6)", okb)
check(4, "dual values: N(1-S/F) about (discretised, evidence only)", all(p > .5 for _, p in pen), str([(n, round(float(p), 3)) for n, p in pen]))

# ---------- random exactly spherical waveforms in Legendre form (float, independent of the angular tools) ----------
def random_spherical(n, trials):
    tt = np.linspace(0, 1, 4001); best = 0.
    for _ in range(trials):
        K = 14; cL = np.zeros((n+1+K, 3)); cL[n+1:] = rng.normal(size=(K, 3))*np.exp(-np.arange(K)/rng.uniform(1, 6))[:, None]
        qL = np.zeros((n+2+K, 3))                                          # primitive of P_m is (P_{m+1}-P_{m-1})/(2(2m+1))
        for m in range(n+1, n+1+K): qL[m+1] += cL[m]/(2*(2*m+1)); qL[m-1] -= cL[m]/(2*(2*m+1))
        Bm = (qL/(2*np.arange(n+2+K)+1)[:, None]).T@qL; e, O = np.linalg.eigh(Bm); Wh = O@np.diag(e**-.5)@O.T
        Bw = Wh@Bm@Wh; assert abs(Bw-np.eye(3)).max() < 1e-8                # whitened, so B is a multiple of the identity
        g = np.polynomial.legendre.legval(2*tt-1, cL@Wh); best = max(best, 12/(np.linalg.norm(g, axis=0).max()*1.001)**2)
    return best
line = []; ok = True
for n in (2, 4, 6):
    k = random_spherical(n, 300); F, Sd = store[n]; ok &= 0 < k <= Sd and F-k >= k**4/144/F; line.append("n=%d best random %.6f <= bound %.6f" % (n, k, Sd))
check(2, "random exactly spherical waveforms respect the bounds (float, 300 each)", ok, " | ".join(line))

names = {1: "tests for: every free optimum is planar and F_n equals its convex dual (all n proved in proof.md)",
         2: "tests for: F_n - S_n >= S_n^4/(144 F_n) (all n proved in proof.md)",
         3: "tests for: pole surgery and commutator identities (proved in proof.md)",
         4: "tests for: liminf N(1-S_n/F_n) > 0, limit formulas and rigidity step (the limit is proved in proof.md)",
         5: "tests for: compactness lemma ingredients and planar lower bound (proved in proof.md)"}
for c in sorted(names): print("CLAIM %d: %s  %s" % (c, "PASS" if all(results[c]) else "FAIL", names[c]))
sys.exit(0 if all(all(v) for v in results.values()) else 1)
