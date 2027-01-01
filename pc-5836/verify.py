#!/usr/bin/env python3
# Checks for the C^2 rigidity theorem. Lambda = 1, m = d-2, a = 1-1/m, t = log V.
# A PASS line covers only the test that it names. The theorems rest on proof.md.
import sys, math, itertools
from fractions import Fraction as Fr
import numpy as np, sympy as sp, mpmath as mp
mp.mp.dps = 50
res = {}
def report(n, ok, what):
    res[n] = bool(ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {what}", flush=True)
def sub(ok, what):
    print(f"   [{'ok' if ok else 'BAD'}] {what}", flush=True); return bool(ok)

# ---------- 1. reduced equations on inhomogeneous exact solutions ----------
# Schwarzschild-de Sitter with the ROTATION d/dphi as static Killing field: V=r sin(th), Dw and khat do not vanish.
def reduced(m, lam=1):
    z, r, th = sp.symbols('z r th', positive=True)
    Ms = sp.Rational(1, 7)
    P = 2*Ms/r**(m-1) + lam*r**2/sp.Integer(m+1) - 1
    X = [z, r, th] + list(sp.symbols('p1:%d' % (m-1)))          # coordinates of the quotient (dimension m+1)
    diag = [P, -1/P, r**2] + [r**2*sp.cos(th)**2*(1 if i == 0 else sp.prod([sp.sin(X[3+j])**2 for j in range(i)])) for i in range(m-2)]
    N = len(X); g = sp.diag(*diag); gi = sp.diag(*[1/x for x in diag]); V = r*sp.sin(th)
    G = [[[sum(gi[i, l]*(sp.diff(g[l, j], X[k])+sp.diff(g[l, k], X[j])-sp.diff(g[j, k], X[l])) for l in [i])/2
           for k in range(N)] for j in range(N)] for i in range(N)]
    pt = {r: sp.Rational(5, 2), th: sp.Rational(6, 5)}
    for i, s in enumerate(X[3:]): pt[s] = sp.Rational(7+i, 9)
    num = lambda e: mp.mpf(sp.N(sp.sympify(e).subs(pt), 45))
    d = lambda f, i: sp.diff(f, X[i])
    hess = lambda f: [[d(d(f, i), j)-sum(G[l][i][j]*d(f, l) for l in range(N)) for j in range(N)] for i in range(N)]
    def ric(i, j):
        return sum(d(G[l][i][j], l)-d(G[l][i][l], j)+sum(G[l][l][s]*G[s][i][j]-G[l][j][s]*G[s][i][l] for s in range(N)) for l in range(N))
    HV = hess(V); e1 = max(abs(num(ric(i, j)-HV[i][j]/V-g[i, j])) for i in range(N) for j in range(i, N))
    dot = lambda u, v: sum(gi[i, i]*u[i]*v[i] for i in range(N))
    dV = [d(V, i) for i in range(N)]
    w = sp.sqrt(-dot(dV, dV))/V
    nl = [-x/(w*V) for x in dV]; nu = [gi[i, i]*nl[i] for i in range(N)]
    n = lambda f: sum(nu[i]*d(f, i) for i in range(N))
    dn = [[d(nl[j], i)-sum(G[l][i][j]*nl[l] for l in range(N)) for j in range(N)] for i in range(N)]
    acc = [sum(nu[i]*dn[i][j] for i in range(N)) for j in range(N)]
    k = [[num(dn[i][j]+nl[i]*acc[j]) for j in range(N)] for i in range(N)]
    gin = [num(gi[i, i]) for i in range(N)]
    H = sum(gin[i]*k[i][i] for i in range(N)); k2 = sum(gin[i]*gin[j]*k[i][j]**2 for i in range(N) for j in range(N))
    wn, nw = num(w), num(n(w)); Dw2 = num(dot([d(w, i) for i in range(N)], [d(w, i) for i in range(N)]))+nw**2
    hw = hess(w); box = sum(gin[i]*num(hw[i][i]) for i in range(N))
    e2 = abs(nw-(1-wn**2-H*wn))
    e3 = abs(box-(wn-wn**3+wn*nw+Dw2/wn-wn*k2))
    e4 = None
    if m == 2:      # Gauss curvature of the level set V=v in the coordinates (z,th), r=v/sin(th)
        v = sp.symbols('v', positive=True); rr = v/sp.sin(th)
        A = P.subs(r, rr); B = rr**2-sp.diff(rr, th)**2/P.subs(r, rr)
        K = -sp.diff(sp.diff(A, th)/sp.sqrt(A*B), th)/(2*sp.sqrt(A*B))
        R = 2*mp.mpf(sp.N(K.subs(v, pt[r]*sp.sin(pt[th])).subs(pt), 45))
        e4 = abs(R-(m-2*H*wn-H**2+k2))
    return [e1, e2, e3]+([e4] if e4 is not None else []), float(Dw2), float(k2-H**2/m)
ok = True
for m in (2, 3):
    e, D2, kh2 = reduced(m)
    ok &= sub(max(e) < mp.mpf(10)**-25 and D2 > 1e-5 and kh2 > 1e-5, f"d={m+2}: residuals max {mp.nstr(max(e),3)}, |Dw|^2={D2:.3g}, |khat|^2={kh2:.3g} (both nonzero)")
e, _, _ = reduced(2, lam=sp.Rational(11, 10))
ok &= sub(max(e) > 1e-3, f"negative control: a metric with another cosmological constant fails (residual {mp.nstr(max(e),3)})")
report(1, ok, "reduced equations (Lemma 5) on inhomogeneous exact solutions, 50 digits")

# ---------- 2. exact energy identities for arbitrary data ----------
# The rates of (gamma,H,w) are given by the evolution equations. d/dt of the functionals is taken by a complex step.
def torus_test(m, seed, n=24, wrong=False):
    rng = np.random.default_rng(seed); a = 1-1/m
    ax = np.arange(n)*2*np.pi/n; Y = np.meshgrid(*[ax]*m, indexing='ij'); ki = np.fft.fftfreq(n, 1/n); ki[n//2] = 0
    KK = np.meshgrid(*[ki]*m, indexing='ij')
    D = lambda f, i: np.fft.ifftn(1j*KK[i]*np.fft.fftn(f.real)).real+1j*np.fft.ifftn(1j*KK[i]*np.fft.fftn(f.imag)).real
    def rf(s):
        o = np.zeros_like(Y[0])
        for _ in range(4):
            q = rng.integers(-1, 2, m); o += rng.normal()*np.cos(sum(q[i]*Y[i] for i in range(m))+rng.uniform(0, 6))
        return s*o
    g = np.zeros((m, m)+Y[0].shape, complex); k = np.zeros_like(g)
    for i in range(m):
        for j in range(i, m):
            g[i, j] = g[j, i] = (1 if i == j else 0)+rf(.03); k[i, j] = k[j, i] = rf(.08)
    mv = lambda T: np.moveaxis(T, (0, 1), (-2, -1)); inv = lambda g: np.moveaxis(np.linalg.inv(mv(g)), (-2, -1), (0, 1))
    w = (1.1+rf(.04)).astype(complex); gi = inv(g); det = np.linalg.det(mv(g))
    up = np.einsum('ia...,ab...->ib...', gi, k); H = np.einsum('ii...', up); k2 = np.einsum('ij...,ji...', up, up)
    vol = np.sqrt(det); N = 1/w
    lap = sum(D(vol*sum(gi[i, j]*D(N, j) for j in range(m)), i) for i in range(m))/vol
    Ht = H-k2/w+lap; wt = 1/w-w-H; gt = 2*k/w
    cY = 3.7; cell = (2*np.pi/n)**m
    def F(g, H, w):
        gi = inv(g); vol = np.sqrt(np.linalg.det(mv(g))); I = lambda f: (f*vol).sum()*cell; A = I(1+0*w)
        Dw = [D(w, i) for i in range(m)]; D2 = sum(gi[i, j]*Dw[i]*Dw[j] for i in range(m) for j in range(m))
        J = I(a*H*H+2*H*w-m)+cY*A**(1-2/m); eta = H-I(H)/A; om = w-I(w)/A
        return J, J+a*I(D2/w**2), I(eta**2+4*eta*om+2*om**2+D2/w**2), I, A, D2, eta, om, Dw, gi
    h = 1e-30; c = F(g+1j*h*gt, H+1j*h*Ht, w+1j*h*wt); Gt, St = c[1].imag/h, c[2].imag/h
    J, G, S, I, A, D2, eta, om, Dw, gi = F(g, H, w)
    kDD = sum(gi[i, p]*gi[j, q]*k[p, q]*Dw[i]*Dw[j] for i in range(m) for j in range(m) for p in range(m) for q in range(m))
    kh2 = k2-H**2/m; X = H/w; Ps = a*H*H+2*H*w; av = lambda f: I(f)/A; b = (1 if wrong else a)
    R1 = -2*I(kh2*(1+a*X))+(1-2/m)*(J/A)*I(X)+(1-2/m)*I((X-av(X))*(Ps-av(Ps)))+I((2/w**2-4*b/w**4+3*a*H/w**3)*D2)-2*a*I(kDD/w**3)
    R2 = (2*I(eta**2)-2*I(eta*k2/w)+I(X*eta**2)+I(-4*D2/w**4+3*H*D2/w**3-2*kDD/w**3)
          +4*I((H-k2/w)*om)+4*I(D2/w**2)+4*I(eta*(1/w-w-H))+4*I(X*eta*om)+4*I(om*(1/w-w-H))+2*I(X*om**2))
    return abs(Gt-R1.real), abs(St-R2.real), abs(Gt), abs(St)
ok = True
for m, n in ((2, 48), (3, 32)):
    t = [torus_test(m, s, n) for s in range(4)]
    ok &= sub(max(max(x[:2]) for x in t) < 1e-8 and min(x[2] for x in t) > 1e-3, f"m={m}: |G' - formula|, |Q' - formula| <= {max(max(x[:2]) for x in t):.1e}, smallest |G'| {min(x[2] for x in t):.2g}")
x = torus_test(2, 0, 48, True); ok &= sub(x[0] > 1e-4, f"negative control: wrong coefficient of |Dw|^2 fails (error {x[0]:.2g})")
report(2, ok, "identities for G' and Q' of Lemma 8 for random data on tori, m = 2, 3")

# ---------- 3. spectral constants and second variation ----------
ok = True
for m in range(2, 41):
    mu = lambda l: Fr(l*(l+m-1), m-1)
    ok &= (m-1)*mu(1) == m and mu(2)-2 == Fr(4, m-1) and (m-1)*mu(2)-m == m+2 and all(mu(l) >= mu(2) for l in range(2, 60))
ok = sub(ok, "mu_1=m/(m-1), mu_2-2=4/(m-1), (m-1)mu_2-m=m+2, m=2..40, exact fractions")
def berg(b):       # left-invariant metric sum b_i sigma_i^2 on S^3, unit sphere b=1
    p = b[0]*b[1]*b[2]
    Ri = [2*(b[i]**2-(b[(i+1) % 3]-b[(i+2) % 3])**2)/p for i in range(3)]
    return Ri, sum(Ri), mp.sqrt(p)*2*mp.pi**2
Y3 = 6*(2*mp.pi**2)**(mp.mpf(2)/3)
Yam = lambda b: Y3*berg(b)[2]**(mp.mpf(1)/3)-berg(b)[1]*berg(b)[2]
for s in ((1, -1, 0), (1, 1, -2), (3, -1, -2)):
    e = mp.mpf(10)**-12; h2 = sum(x*x for x in s)
    q = Yam([1+e*x for x in s])/(e*e*h2*2*mp.pi**2)
    ok &= sub(abs(q-2) < 1e-9, f"S^3 TT direction {s}: functional/(|h|^2 vol) = {mp.nstr(q,12)}, predicted (1/4)(6+2)=2")
rng = np.random.default_rng(1); mn = min(Yam([mp.mpf(x) for x in np.exp(rng.uniform(-.6, .6, 3))]) for _ in range(500))
ok &= sub(mn > 0, f"functional > 0 on 500 random left-invariant metrics (smallest {mp.nstr(mn,3)})")
# Inhomogeneous nonlinear initial data in d=4 (m=2) that solve both constraints exactly.
# gamma=(1+u)Omega with u orthogonal to l=0,1, khat=kap(e1e1-e2e2), kap=(1-c^2)p(c), c=cos(theta). Then w=W-H/2 with
# dW/dc=kap_c+kap*u_c/(1+u)-2cp, and the Hamiltonian constraint is a quadratic equation for H.
from numpy.polynomial import legendre as Le
def data4(de, seed, c0=1.0):
    rng = np.random.default_rng(seed); n = 80; c, wt = Le.leggauss(n); s2 = 1-c*c
    der = lambda f: Le.legval(c, Le.legder(fit(f))); fit = lambda f: np.array([(2*l+1)/2*(wt*f*Le.legval(c, np.eye(l+1)[l])).sum() for l in range(60)])
    u = de*Le.legval(c, np.r_[0, 0, rng.normal(size=4)]); p = de*Le.legval(c, rng.normal(size=4)); kap = s2*p; uc = der(u)
    W = Le.legval(c, Le.legint(fit(der(kap)+kap*uc/(1+u)-2*c*p))); W = W-(wt*W).sum()/2+c0
    phi = np.log(1+u)/2; R = 2/(1+u)*(1-der(s2*der(phi)))
    H = 2*W-np.sqrt(4*W*W-2*(2+2*kap**2-R)); w = W-H/2
    I = lambda f: 2*np.pi*(wt*f*(1+u)).sum(); A = I(1+0*c); eta = H-I(H)/A; om = w-I(w)/A; D2 = s2*der(w)**2/(1+u)
    k2 = 2*kap**2+H*H/2; X = H/w; kDD = (kap+H/2)*D2
    Q = I(eta**2+4*eta*om+2*om**2+D2/w**2)
    dQ = (2*I(eta**2)-2*I(eta*k2/w)+I(X*eta**2)+I(-4*D2/w**4+3*H*D2/w**3-2*kDD/w**3)+4*I((H-k2/w)*om)+4*I(D2/w**2)
          +4*I((eta+om)*(1/w-w-H))+4*I(X*eta*om)+2*I(X*om**2))
    Es = I(eta**2+om**2+D2); N2 = Es+I(2*kap**2)+2*np.pi*(wt*(u*u+s2*uc**2)).sum()
    l1 = (abs((wt*eta*c).sum())+abs((wt*om*c).sum()))*2*np.pi
    return Q, dQ, Es, N2, l1
small = [[data4(10.0**-e, s) for s in range(40)] for e in (2, 3, 4)]
sl = [max(x[4]/x[3]**.5 for x in row) for row in small]
ok &= sub(sl[1] < sl[0]/5 and sl[2] < sl[1]/5, "d=4 exact nonlinear constraint data: l=1 part of (eta,varpi) over N = "+", ".join(f"{x:.1e}" for x in sl)+" for amplitudes 1e-2, 1e-3, 1e-4")
lo = min(x[0]/x[2] for x in small[2]); up = max((x[1]-x[0]/2)/x[2] for x in small[2])
ok &= sub(lo > 0.1 and up < -0.05, f"same data: Q/E_s >= {lo:.3f}, (Q'-Q/2)/E_s <= {up:.3f} (E_s the scalar energy)")
report(3, ok, "Lemma 10: constants (exact), second variation on S^3, and the estimates on nonlinear constraint data")

# ---------- 4. nonlinear nonspherical solutions in d=5 ----------
m = 3; a = Fr(2, 3)
def rhs(t, y):
    b, k = y[:3], y[3:6]; w = y[6]; H = sum(k); Ri = berg(b)[0]
    return [2*b[i]*k[i]/w for i in range(3)]+[(-(H+w)*k[i]-Ri[i]+1)/w for i in range(3)]+[1/w-w-H]
def funcs(y):
    b, k, w = y[:3], y[3:6], y[6]; H = sum(k); _, R, A = berg(b); kh = sum(x*x for x in k)-H*H/3
    return H, w, A, kh, R, A*(kh-R)+Y3*A**(mp.mpf(1)/3), sum(x*x for x in k)-H*H-2*H*w-R+m
def rk(y, t0, t1, n):
    h = (t1-t0)/n; out = [(t0, y)]
    for i in range(n):
        t = t0+i*h; k1 = rhs(t, y); k2 = rhs(t, [u+h/2*v for u, v in zip(y, k1)]); k3 = rhs(t, [u+h/2*v for u, v in zip(y, k2)])
        k4 = rhs(t, [u+h*v for u, v in zip(y, k3)]); y = [u+h/6*(p+2*q+2*r+s) for u, p, q, r, s in zip(y, k1, k2, k3, k4)]; out.append((t+h, y))
    return out
mp.mp.dps = 25; ok = True
for s, amp in (((1, -1, 0), '1e-3'), ((1, 1, -2), '1e-3'), ((2, -3, 1), '5e-4')):
    e = mp.mpf(amp); b = [2*(1+e*x) for x in s]; kk = [e*x/3 for x in s[::-1]]
    R = berg(b)[1]; w = mp.mpf(1); k2 = sum(x*x for x in kk)
    c = mp.findroot(lambda c: funcs(b+[x+c for x in kk]+[w])[6], mp.mpf(0))
    sol = rk(b+[x+c for x in kk]+[w], mp.mpf(0), mp.mpf(-5), 1000)
    con = max(abs(funcs(y)[6]) for _, y in sol); P = [funcs(y)[5] for _, y in sol]
    mono = all(P[i+1]*mp.exp(-(sol[i+1][0]-sol[i][0])/2) >= P[i] for i in range(len(P)-1))     # e^{-t/2}G does not increase with t
    err = 0
    for i in range(50, 900, 170):
        h = sol[1][0]-sol[0][0]; dG = (-P[i+2]+8*P[i+1]-8*P[i-1]+P[i-2])/(12*h); H, w1, A, kh, R, J, _ = funcs(sol[i][1])
        err = max(err, abs(dG-(-2*A*kh*(1+mp.mpf(2)/3*H/w1)+J*H/w1/3))/abs(J))
    ok &= sub(con < 1e-8 and mono and err < 1e-6 and P[0] > 0, f"direction {s}: constraint {mp.nstr(con,2)}, G identity rel. error {mp.nstr(err,2)}, G(t=0)={mp.nstr(P[0],3)}, G(t=-5)={mp.nstr(P[-1],3)}")
report(4, ok, "nonlinear homogeneous vacuum solutions, d=5: G identity holds and e^{-t/2}G grows towards the horizon")

# ---------- 5. exact regions used in the global theorem ----------
mp.mp.dps = 50; ok = True; r, q = sp.symbols('r q', positive=True)
for m in range(2, 11):
    r0 = sp.sqrt(m-1); P = 2*r0**(m-1)/((m+1)*r**(m-1))+r**2/sp.Integer(m+1)-1
    c1 = sp.simplify(sp.diff(P, r)-2*r/sp.Integer(m+1)*(1-(r0/r)**(m+1))) == 0
    c2 = sp.simplify(P.subs(r, r0)) == 0 and sp.simplify(sp.diff(P, r, 2).subs(r, r0)-2) == 0
    # Einstein equations of P dx^2 - dr^2/P + r^2 Omega with Ric = g
    c3 = sp.simplify(sp.diff(P, r, 2)/2+m*sp.diff(P, r)/(2*r)-1) == 0 and sp.simplify((r*sp.diff(P, r)+(m-1)*(P+1))/r**2-1) == 0
    f = sp.lambdify(r, P, 'mpmath'); R0 = mp.sqrt(m-1)
    Xo = mp.quad(lambda s: 1/f(s), [2*R0, 4*R0, 20*R0, mp.inf]); Xi = mp.quad(lambda s: 1/f(s), [0, R0/4, R0/2])
    ok &= c1 and c2 and c3 and 0 < Xo < 100 and 0 < Xi < 100
ok = sub(ok, "d=4..12: P'=(2r/(m+1))(1-(r0/r)^(m+1)), P(r0)=P'(r0)=0, P''(r0)=2, Ric=g, and int dr/P finite away from r0")
M2 = sp.Rational(1, 5); Pb = 2*M2/r+r**2/3-1
ok &= sub(sp.simplify(Pb.subs(r, 1)) != 0, "negative control: a non-extremal mass has no double zero at r0")
report(5, ok, "the exact outer and inner regions (Lemma 12 and Theorem B)")
good = all(res.values()) and len(res) == 5
print("ALL CLAIM CHECKS PASS" if good else "SOME CHECK FAILED"); sys.exit(0 if good else 1)
