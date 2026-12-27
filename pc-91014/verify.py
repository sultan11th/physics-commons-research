#!/usr/bin/env python3
"""Checks for the negative answer to PC-91014. Run: python3 -I verify.py  (numpy, scipy, sympy, mpmath; one core, a few minutes)
The theorems are proved in proof.md. This program checks the exact algebra and the constants used there, and tests the
key statements on independently computed solutions. The simulations are tests, they are not part of the proof."""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ.setdefault(v, "1")
import sys, time
from fractions import Fraction as Fr
import numpy as np, sympy as sp, mpmath as mp, scipy.fft as sf
T0 = time.time(); ok = {}
def chk(c, name, cond, info=""):
    ok.setdefault(c, []).append(bool(cond)); print(f"  [{'ok' if cond else 'FAILED'}] ({c}) {name} {info}", flush=True)

# ---------- smooth step: F'(z)=S(z/eta), S(t)=3t^2-2t^3 on [0,1], F=int F' ----------
def Fp(z, e): t = np.clip(z/e, 0, 1); return t*t*(3-2*t)
def F0(z, e): t = np.clip(z/e, 0, 1); return e*(t**3-t**4/2)+np.maximum(z-e, 0)
def Fpp(z, e): t = np.clip(z/e, 0, 1); return 6*t*(1-t)/e

# ---------- A. scaling (Section 2), exact ----------
def scaling():
    x, y, t, L, h, M, nu, ka = sp.symbols('x y t L h M nu kappa', positive=True); X, Y, s = sp.symbols('X Y s')
    U, V, Th, P = [sp.Function(n)(X, Y, s) for n in ('U', 'V', 'Th', 'P')]
    up = lambda f: f.subs({X: x/L, Y: y/h, s: M*t/L**2}, simultaneous=True).doit()
    u1, u2, th, p = up(M/L*U), up(M*h/L**2*V), up(M**2/(L**2*h)*Th), up((M/L)**2*P)
    D = lambda f, g, k: sp.diff(f, t)+u1*sp.diff(f, x)+u2*sp.diff(f, y)
    d = lambda f: sp.diff(f, s)+U*sp.diff(f, X)+V*sp.diff(f, Y)
    ga = (h/L)**2; ep = nu/M; tau = h**4/(ka*M); Sig = M*h**2/(ka*L**2)
    e1 = D(u1, 0, 0)+sp.diff(p, x)-nu*sp.diff(u1, x, 2)
    e2 = D(u2, 0, 0)+sp.diff(p, y)-nu*sp.diff(u2, x, 2)-th
    e3 = D(th, 0, 0)+u2-ka*sp.diff(th, y, 2)
    r1 = d(U)+sp.diff(P, X)-ep*sp.diff(U, X, 2)
    r2 = ga*(d(V)-ep*sp.diff(V, X, 2))+sp.diff(P, Y)-Th
    r3 = Sig*d(Th)+tau*V-sp.diff(Th, Y, 2)
    z = [sp.simplify(sp.expand((e1-up(M**2/L**3*r1)).doit())), sp.simplify(sp.expand((e2-up(M**2/(L**2*h)*r2)).doit())),
         sp.simplify(sp.expand((e3-up(ka*M**2/(L**2*h**3)*r3)).doit()))]
    chk(1, "rescaled equations", z == [0, 0, 0])
    bad = sp.simplify(sp.expand((e3-up(ka*M**2/(L**2*h**3)*(r3+tau*V))).doit()))
    chk(1, "negative control: wrong coupling is detected", bad != 0)
    # energy: divide by (M/L)^2
    c_th = sp.simplify((M**2/(L**2*h))**2/(M/L)**2); c_d = sp.simplify(ka*(M**2/(L**2*h**2))**2*(L**2/M)/(M/L)**2)
    chk(1, "energy coefficients", c_th == M**2/(L**2*h**2) and sp.simplify(c_d-1/tau) == 0)
    N, de = sp.symbols('N delta', positive=True); Ls = (M*N/(h**sp.Rational(3, 2)*de))**2
    chk(1, "delta=M N L^(-1/2)h^(-3/2) gives L^2/M = M^3 N^4 h^-6 delta^-4",
        sp.simplify(Ls**2/M-M**3*N**4/(h**6*de**4)) == 0 and sp.simplify((M/L)*sp.sqrt(L*h)/h**2-M/sp.sqrt(L)/h**sp.Rational(3, 2)) == 0)

# ---------- B. identities behind the convexity inequality (Section 5), exact ----------
def convex_identities():
    X, s, sg, e, z = sp.symbols('X s sigma epsilon z'); W = sp.Function('W'); F = sp.Function('F'); U = sp.Function('U')(X)
    c = s+sg; f1 = lambda a: sp.diff(F(z), z).subs(z, a); f2 = lambda a: sp.diff(F(z), z, 2).subs(z, a)
    lhs = c*f2(c*U-X)*sp.diff(U, X)
    rhs = sp.diff(f1(c*U-X)-f1(-X), X)+f2(c*U-X)-f2(-X)
    chk(3, "c F''(cU-X) U_X = d_X[F'(cU-X)-F'(-X)] + F''(cU-X)-F''(-X)", sp.simplify((lhs-rhs).doit()) == 0)
    b = F(c*z-X)-F(-X)
    chk(3, "source term beta_s + z beta_X = z F'(-X)", sp.simplify((sp.diff(b, s)+z*sp.diff(b, X)).doit()-z*f1(-X).doit()) == 0)
    c2 = sg-s; b2 = F(c2*z-X)-F(-X)
    chk(3, "negative control: weight sigma-s leaves a source", sp.simplify((sp.diff(b2, s)+z*sp.diff(b2, X)).doit()-z*f1(-X).doit()) != 0)
    t = sp.symbols('t'); S = 3*t**2-2*t**3; FF = sp.integrate(S, (t, 0, t))
    g = [Fr(i, 400) for i in range(401)]
    chk(3, "F: 0<=F'<=1, F'''<=6/eta^2 in size, F(z)=z-eta/2 past eta, F(z)>=z-eta/2",
        S.subs(t, 1) == 1 and sp.factor(sp.diff(S, t)-6*t*(1-t)) == 0 and FF.subs(t, 1) == sp.Rational(1, 2)
        and sp.diff(S, t, 2).subs(t, 0) == 6 and sp.diff(S, t, 2).subs(t, 1) == -6 and all(3*q**2-2*q**3 <= 1 for q in g)
        and all(q**3-q**4/2 >= q-Fr(1, 2) and q**3-q**4/2 <= q for q in g))

# ---------- C. the axis: viscous Burgers and the fan (Section 6) ----------
def axis():
    # S0(y)-S0(0) >= y^2/4 for X in [1/4,3/4] with A0(y)=min(max(y,0),1), T=1. The expressions are affine in X, so X=1/4 and X=3/4 suffice.
    good = True
    for X in (Fr(1, 4), Fr(3, 4)):
        good &= (X >= 0)                               # y<=0 : |y|X + y^2/2
        good &= (1-X >= 0)                             # 0<=y<=1 : y(1-X)+y^2/2
        good &= (X*X-4*Fr(1, 4)*1 <= 0)                # y>=1 : y^2/4 - X y + 1 >= 0 (discriminant)
    chk(4, "phase bound S0(y)-S0(0) >= y^2/4 (exact)", good)
    chk(4, "negative control: X=5/4 breaks it", not (1-Fr(5, 4) >= 0 and Fr(25, 16)-1 <= 0))
    mp.mp.dps = 50; res = []
    def A(y, w):                                       # primitive of the piecewise linear ramp profile between 1_[0,1] and 1_[-w,1+w]
        r = lambda q: mp.mpf(0) if q <= 0 else (q*q/(2*w) if q < w else q-w/2)
        return r(y+w)-r(y-1)
    for ep in (mp.mpf('1e-2'), mp.mpf('1e-4'), mp.mpf('1e-6'), mp.mpf(1)/1600**3, mp.mpf(1)/16000**3, mp.mpf('1e-18')):
        eta = ep**(mp.mpf(1)/3); bound = eta+21*mp.exp(-1/(8*eta)); worst = mp.mpf(0)
        for X in (mp.mpf(1)/4, mp.mpf(1)/2, mp.mpf(3)/4):
            S = lambda y: (X-y)**2/2+A(y, ep); S00 = S(mp.mpf(0)); q = mp.sqrt(ep)
            pts = sorted(set([-40*q, -10*q, -3*q, -ep, 0, ep, 3*q, 10*q, 40*q, mp.mpf(1), 1+ep, mp.mpf(3)]))
            w = lambda y: mp.exp(-(S(y)-S00)/(2*ep))
            b = mp.quad(lambda y: (X-y)*w(y), pts)/mp.quad(w, pts); worst = max(worst, abs(b-X)/bound)
        lem = eta <= mp.mpf(1)/1600*(1+mp.mpf(10)**-40); res.append(worst <= 1 and (not lem or bound <= 2*eta))
        chk(4, f"Hopf-Cole test, eta={mp.nstr(eta, 4)} ({'inside' if lem else 'outside'} the range of Lemma 6)", res[-1], f"|b-X| / (eta+21 exp(-1/(8 eta))) <= {mp.nstr(worst, 3)}")

# ---------- D. constants of the curvature bound (Sections 7 and 8) ----------
def constants():
    iv = mp.iv; iv.dps = 30; third = iv.mpf(1)/3; pi = iv.pi
    c1 = iv.mpf(1)/16*iv.exp(-third*iv.log(2))*iv.exp(2*third*iv.log(iv.mpf(3)/64))
    chk(4, "c1 > 0.0064", c1.a > 0.0064, f"c1 in {mp.nstr(mp.mpf(c1.a), 8)}..")
    chk(4, "4 exp(1.625) < 21, sqrt(2 pi)/4 < 0.63, 15 sqrt(pi) < 27",
        (4*iv.exp(iv.mpf(13)/8)).b < 21 and (iv.sqrt(2*pi)/4).b < 0.63 and (15*iv.sqrt(pi)).b < 27)
    e0 = iv.mpf(1)/1600
    chk(4, "at eta=1/1600: 21 exp(-1/(8 eta)) <= eta and 4.5 eta <= sqrt(eta)/8", (21*iv.exp(-1/(8*e0))-e0).b <= 0 and Fr(9, 2)/1600 <= Fr(1, 40)/8)
    cc = (iv.mpf('0.0064')/28); cst = cc*iv.sqrt(cc)
    chk(4, "(0.0064/28)^(3/2) > 3.4e-6", cst.a > 3.4e-6, mp.nstr(mp.mpf(cst.a), 5))
    Y = sp.symbols('Y', real=True); g = sp.exp(-Y**2); I = lambda f: sp.integrate(sp.expand(f), (Y, -sp.oo, sp.oo))
    chk(4, "Gaussian integrals of g, g^2, (g'')^2", sp.simplify(I(g)-sp.sqrt(sp.pi)) == 0 and sp.simplify(I(g**2)-sp.sqrt(sp.pi/2)) == 0
        and sp.simplify(I(sp.expand(sp.diff(g, Y, 2)**2))-3*sp.sqrt(sp.pi/2)) == 0)

def contradiction():
    # Section 8: eps=(1.6e-6/K)^12. The bound of Lemma 7 divided by K does not depend on K, so K=1 covers all K>=1.
    iv = mp.iv; iv.dps = 30; e = iv.mpf(16)/10**7; eps = e**12
    low = iv.mpf(34)/10**7/e; up = iv.sqrt(1+2*eps)*iv.sqrt(3*iv.sqrt(iv.pi/2))
    chk(1, "constants of Section 8: eps^(1/3) <= 1/1600 and lower bound of K1/K exceeds its upper bound", (eps*1600**3).b <= 1 and low.a > 2 and up.b <= 2, f"{mp.nstr(mp.mpf(low.a), 5)} > 2 >= {mp.nstr(mp.mpf(up.b), 5)}")
    e2 = iv.mpf(1)/10**5; chk(1, "negative control: eps=(1e-5/K)^12 gives no contradiction", not (iv.mpf(34)/10**7/e2).a > 2)

# ---------- E. limit equation solved numerically (half plane Y>0, even extension) ----------
def limit_run(eps, Nx, Ny, sg, eta, T=1.0, Lx=(-1.5, 3.0), Ly=5.0):
    dx = (Lx[1]-Lx[0])/Nx; dy = Ly/Ny; x = Lx[0]+(np.arange(Nx)+.5)*dx; y = (np.arange(Ny)+.5)*dy; X = x[:, None]; w = 0.1
    st = lambda q: np.clip(q, 0, 1)**2*(3-2*np.clip(q, 0, 1)); a = st((x+w)/w)*st((1+w-x)/w)
    U = a[:, None]*np.exp(-y**2)[None, :]; dA = 2*dx*dy; xf = (Lx[0]+np.arange(Nx+1)*dx)[:, None]
    def flux(U):
        uf = np.zeros((Nx+1, Ny)); uf[1:-1] = .5*(U[1:]+U[:-1])
        vf = np.zeros((Nx, Ny+1)); vf[:, 1:] = -np.cumsum((uf[1:]-uf[:-1])/dx, 1)*dy
        gx = np.zeros((Nx+1, Ny)); gx[1:-1] = (U[1:]-U[:-1])/dx
        E_ = np.concatenate([U[:, 1::-1], U, np.zeros((Nx, 2))], 1)               # even at Y=0, zero above
        lo = (-E_[:, :-3]+5*E_[:, 1:-2]+2*E_[:, 2:-1])/6; hi = (2*E_[:, 1:-2]+5*E_[:, 2:-1]-E_[:, 3:])/6; yf = np.where(vf > 0, lo, hi)
        fx = uf*uf-eps*gx; fy = vf*yf
        return -((fx[1:]-fx[:-1])/dx+(fy[:, 1:]-fy[:, :-1])/dy), gx, uf
    J = lambda U, c: (F0(c*U-X, eta)-F0(-X, eta)).sum()*dA
    rate = lambda U, c, gx, uf: ((U*Fp(-X, eta)).sum()*dA, -eps*(Fpp(c*uf-xf, eta)*(c*c*gx*gx-c*gx)).sum()*dA, eps*(Fpp(c*uf-xf, eta)-Fpp(-xf, eta)).sum()*dA)
    I0 = J(U, sg); m0 = U.sum()*dA; src = vis = top = 0.; s = 0.; Umin = 0.; mmax = m0; dtx = min(.2*dx, .4*dx*dx/eps)
    K0 = 0
    d2 = lambda U: np.sqrt((np.diff(np.concatenate([U[:, :1], U], 1), 2, axis=1)**2).sum()/dy**4*dA)
    K0 = d2(U)
    while s < T-1e-12:
        vmax = abs(np.cumsum(U[1:]-U[:-1], 1)).max()/dx*dy; dt = min(dtx, .5*dy/max(vmax, 1e-9), T-s)
        k1, gx, uf = flux(U); r = rate(U, sg+s, gx, uf); U1 = U+dt*k1; k2, gx, uf = flux(U1); r2 = rate(U1, sg+s+dt, gx, uf)
        U2 = .75*U+.25*(U1+dt*k2); k3 = flux(U2)[0]; U = U/3+2/3*(U2+dt*k3)
        src += dt*(r[0]+r2[0])/2; vis += dt*(r[1]+r2[1])/2; top += dt*(r[2]+r2[2])/2; s += dt; Umin = min(Umin, U.min()); mmax = max(mmax, U.sum()*dA)
    return dict(I0=I0, IT=J(U, sg+T), src=src, vis=vis, top=top, m0=m0, mmax=mmax, Umin=Umin, gain=d2(U)/K0, K=d2(U), x=x, b=U[:, 0], U=U, frozen=J(a[:, None]*np.exp(-y**2)[None, :], sg+T))

def limit_tests():
    sg, eta = 0.2, 0.3; errs = []
    for eps in (0.03, 0.003):
        for (Nx, Ny) in ((300, 60), (600, 120)):
            r = limit_run(eps, Nx, Ny, sg, eta); bal = r['IT']-(r['I0']+r['src']+r['vis']); errs.append(abs(bal)/r['IT'])
            shp = r['I0']+r['src']+r['top']; bnd = r['I0']+r['src']+eps*6/eta**2*(sg+.5)*r['m0']
            print(f"    eps={eps} grid {Nx}x{Ny}: I(0)={r['I0']:.4f} source={r['src']:.4f} viscous={r['vis']:.4f} I(1)={r['IT']:.4f} balance error={bal:+.1e} bounds={shp:.4f} (sharp), {bnd:.4f} gain|U_YY|={r['gain']:.3f}")
        chk(2, f"eps={eps}: U>=0 and mass not above its initial value", r['Umin'] > -1e-3 and r['mmax'] <= r['m0']*(1+1e-6), f"min U {r['Umin']:.1e}")
        chk(3, f"eps={eps}: balance I(1)=I(0)+source+viscous converges", errs[-1] < errs[-2] and errs[-1] < 0.02, f"{errs[-2]:.1e} -> {errs[-1]:.1e}")
        chk(3, f"eps={eps}: inequality of Lemma 5", r['IT'] <= shp*1.002 and shp <= bnd)
        c1 = 0.0064; chk(4, f"eps={eps}: I(1) >= c1 sigma^(5/3) K^(-2/3)", r['IT'] >= c1*sg**(5/3)*r['K']**(-2/3))
    chk(3, "negative control: the frozen profile U0 violates the inequality", r['frozen'] > bnd, f"{r['frozen']:.3f} > {bnd:.3f}")

# ---------- F. full system, pseudo-spectral, scaled variables, nu=kappa=1 ----------
def full(M, h, L, theta=True, Nx=256, Ny=512, Lx=8., Ly=20., T=2., dt=0.008):
    ep = 1/M; ga = (h/L)**2; Sig = M*h*h/L**2; tau = h**4/M; x = np.arange(Nx)*Lx/Nx-2; y = (np.arange(Ny)-Ny//2)*Ly/Ny
    kx = 2*np.pi*np.fft.fftfreq(Nx, 1/Nx)/Lx; ky = 2*np.pi*np.arange(Ny//2+1)/Ly; KX, KY = np.meshgrid(kx, ky, indexing='ij')
    mask = (abs(KX) < 2/3*abs(kx).max()) & (KY < 2/3*ky.max()); q2 = KY**2+ga*KX**2; q2[0, 0] = 1
    R = sf.rfft2; Fi = lambda q: sf.irfft2(q, s=(Nx, Ny)); w = .12
    a = .5*(np.tanh(x/w)-np.tanh((x-1.5)/w)); Uh = R(a[:, None]*np.exp(-y**2)[None, :])*mask; Uh[KY == 0] = 0
    W = q2*Uh/np.where(KY == 0, 1, 1j*KY); H = 0*W                         # W = -(U_Y - ga V_X), psi = W/q2, U = psi_Y
    A = -ep*KX**2+0j; B = 1j*KX if theta else 0*KX; D = -KY**2/Sig+0j; C = (tau/Sig)*1j*KX/q2 if theta else 0*KX
    def expm(t):
        s = (A+D)/2; r = np.sqrt(((A-D)/2)**2+B*C); r = np.where(abs(r) < 1e-9, 1e-9, r); p, n = np.exp((s+r)*t), np.exp((s-r)*t)
        c, S = (p+n)/2, (p-n)/2/r; return c+(A-s)*S, B*S, C*S, c+(D-s)*S
    G = expm(dt/2); lin = lambda a, b: (G[0]*a+G[1]*b, G[2]*a+G[3]*b)
    def N(a, b):
        ps = a/q2; u = Fi(1j*KY*ps); v = Fi(-1j*KX*ps); f = lambda q: -(1j*KX*R(u*q)+1j*KY*R(v*q))*mask
        return f(Fi(a)), (f(Fi(b)) if theta else 0*b)
    def E(a, b):
        ps = a/q2; m = 1+(KX/L)**2+(KY/h)**2; n = lambda q: np.mean(Fi(m*q)**2)*Lx*Ly*L*h
        return np.sqrt(n(M/L*1j*KY*ps)+n(M*h/L**2*1j*KX*ps)+n(M*M/(L*L*h)*b))
    e0 = E(W, H); g = 1.
    for i in range(int(round(T/dt))):
        k1 = N(W, H); w1, h1 = lin(W, H); a1 = lin(*k1); k2 = N(w1+dt/2*a1[0], h1+dt/2*a1[1]); k3 = N(w1+dt/2*k2[0], h1+dt/2*k2[1])
        w2, h2 = lin(w1, h1); a3 = lin(*k3); k4 = N(w2+dt*a3[0], h2+dt*a3[1])
        s1 = lin(W+dt/6*k1[0], H+dt/6*k1[1]); W, H = lin(s1[0]+dt/3*(k2[0]+k3[0]), s1[1]+dt/3*(k2[1]+k3[1])); W = W+dt/6*k4[0]; H = H+dt/6*k4[1]
        if i % 25 == 24: g = max(g, E(W, H)/e0)
    return e0, g
def full_tests():
    res = {}
    for key in ((10, .3, 40., True), (40, .3, 40., True), (40, .3, 640., True), (40, .3, 640., False), (40, .15, 640., True), (40, .15, 640., False)):
        res[key] = full(*key); print(f"    M={key[0]} h={key[1]} L={key[2]:g} temperature={'on' if key[3] else 'off'}: delta={res[key][0]:.4g} max E/delta={res[key][1]:.4f} [{time.time()-T0:.0f}s]", flush=True)
    r = list(res.values())
    chk(1, "full system: the gain grows with M", r[1][1] > r[0][1]+.02, f"{r[0][1]:.3f} -> {r[1][1]:.3f}")
    chk(1, "full system: 16 times longer waves, delta 4 times smaller, same gain", abs(r[1][0]/r[2][0]-4) < .05 and abs(r[1][1]-r[2][1]) < .02)
    g3, g15 = abs(r[3][1]-r[2][1]), abs(r[5][1]-r[4][1])
    chk(5, "system without temperature: gain above 1.3 for h=0.3 and h=0.15", r[3][1] > 1.3 and r[5][1] > 1.3)
    chk(5, "effect of the temperature vanishes like tau=h^4/M (factor 16 predicted when h is halved, at least 8 required)", g15 < g3/8, f"{g3:.2e} -> {g15:.2e}")

if __name__ == "__main__":
    for f in (scaling, convex_identities, axis, constants, contradiction, limit_tests, full_tests): print(f.__name__); f()
    text = {1: "consistency tests for claim 1 (Theorem 1, proved in proof.md): scaling, constants of Section 8, full system with moderate gain",
            2: "consistency tests for claim 2 (Lemmas 3 and 4, proved in proof.md): sign and mass of computed limit flows", 3: "exact identities behind claim 3 (Lemma 5, proved in proof.md) and tests on computed limit flows",
            4: "exact constants of claim 4 (Lemmas 6 and 7, proved in proof.md) and tests of the fan", 5: "consistency tests for claim 5 (Theorem 2, proved in proof.md): full system without temperature"}
    print("A PASS line means that the checks listed for that claim passed. The theorems rest on proof.md, not on the simulations.")
    for c in sorted(text): print(f"CLAIM {c}: {'PASS' if ok.get(c) and all(ok[c]) else 'FAIL'}  {text[c]}")
    print(f"time {time.time()-T0:.0f} s"); sys.exit(0 if all(all(v) for v in ok.values()) and set(ok) == set(text) else 1)
