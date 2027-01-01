#!/usr/bin/env python3
"""Numerical and exact checks of the explicit lemmas used in proof.md.

The theorem itself rests on the written proof and on two quoted results of Berger and Turaev.
This program does not prove it. Each line says what was tested. Run: python3 -I verify.py
"""
import sys, math
import numpy as np
import sympy as sp
import mpmath as mp

ok_all = True
def report(n, good, text):
    global ok_all
    ok_all &= bool(good)
    print("CLAIM %d: %s %s" % (n, "PASS" if good else "FAIL", text))
def info(text): print("   " + text)

# ---------------------------------------------------------------- claim 1
# Exact correction lemma (Lemma 3) on the flat strip ds^2+dx^2.
# Three curves p=A', p=W', p=W2' at s=0. Rays of the unperturbed metric are straight lines.
S1 = 0.5
KAP = 0.05
def bump(z):
    return math.exp(1 - 1/(1 - z*z)) if abs(z) < 1 else 0.0
def dbump(z):
    return bump(z)*(-2*z/(1 - z*z)**2) if abs(z) < 1 else 0.0
amp = 0.12
def Wf(x):  return KAP*(0.9*x + 0.1*math.sin(x))
def dW(x):  return KAP*(0.9 + 0.1*math.cos(x))
def ddW(x): return -KAP*0.1*math.sin(x)
def Af(x):  return Wf(x) + KAP*amp*bump(x/0.6)
def dA(x):  return dW(x) + KAP*amp*dbump(x/0.6)/0.6
def W2f(x): return KAP*(-0.8*x + 0.05*x*x)
def dW2(x): return KAP*(-0.8 + 0.1*x)
def foot(dF, s, x):
    """label x0 of the straight ray of the graph dF through (s,x)"""
    x0 = x
    for _ in range(60):
        p = dF(x0); new = x - s*p/math.sqrt(1 - p*p)
        if abs(new - x0) < 1e-16: break
        x0 = new
    return x0
def eik(F, dF, s, x):
    x0 = foot(dF, s, x); p = dF(x0); q = math.sqrt(1 - p*p)
    return F(x0) + s/q*1.0 - 0.0, q, p     # value of u, u_s, u_x
def theta(s):
    z = s/0.3
    if z <= -1: return 0.0, 0.0
    if z >= 1: return 1.0, 0.0
    a, b = math.exp(-1/(1 + z)), math.exp(-1/(1 - z))
    da, db = a/(1 + z)**2, -b/(1 - z)**2
    return a/(a + b), (da*b - a*db)/(a + b)**2/0.3
def qform(s, x, mode):
    """inverse metric (g11,g12,g22) of the corrected metric"""
    uA, uAs, uAx = eik(Af, dA, s, x)
    uW, uWs, uWx = eik(Wf, dW, s, x)
    th, dth = theta(s)
    ws = uAs + th*(uWs - uAs) + dth*(uW - uA)
    wx = uAx + th*(uWx - uAx)
    eta = 1 - ws*ws - wx*wx
    if mode == "conformal":
        c = 1/(ws*ws + wx*wx)
        return c, 0.0, c, eta, ws, wx
    _, u2s, u2x = eik(W2f, dW2, s, x)
    r2 = u2x/u2s
    den = ws*(wx - r2*ws)
    return 1 - eta*r2/den, eta/den/2, 1.0, eta, ws, wx
def rhs(s, x, p, mode):
    """Hamiltonian flow of K=-p_s with s as time"""
    def ps(x, p):
        a, b, c = qform(s, x, mode)[:3]
        return (-b*p + math.sqrt(b*b*p*p - a*(c*p*p - 1)))/a
    h = 2e-4
    d = lambda f: (8*(f(h) - f(-h)) - (f(2*h) - f(-2*h)))/(12*h)
    return -d(lambda e: ps(x, p + e)), d(lambda e: ps(x + e, p))
def box(x, p, mode, n=240):
    x = x - S1*p/math.sqrt(1 - p*p); s = -S1; h = 2*S1/n
    for _ in range(n):
        k1 = rhs(s, x, p, mode)
        k2 = rhs(s + h/2, x + h/2*k1[0], p + h/2*k1[1], mode)
        k3 = rhs(s + h/2, x + h/2*k2[0], p + h/2*k2[1], mode)
        k4 = rhs(s + h, x + h*k3[0], p + h*k3[1], mode)
        x += h/6*(k1[0] + 2*k2[0] + 2*k3[0] + k4[0]); p += h/6*(k1[1] + 2*k2[1] + 2*k3[1] + k4[1]); s += h
    return x - S1*p/math.sqrt(1 - p*p), p
def claim1():
    xs = [-0.55, -0.4, -0.22, -0.05, 0.13, 0.3, 0.47, 0.58]
    e1 = e2 = 0.0; jump = 0.0; c2 = 0.0; maxeta = 0.0; cneg = 0.0
    for x in xs:
        X, P = box(x, dA(x), "two"); e1 = max(e1, abs(P - dW(X)))
        jump = max(jump, abs(dA(x) - dW(x)))
        X, P = box(x, dW2(x), "two"); e2 = max(e2, abs(P - dW2(X)))
        X, P = box(x, dA(x), "conformal"); c2 = max(c2, abs(P - dW(X)))
        X, P = box(x, dW2(x), "conformal"); cneg = max(cneg, abs(P - dW2(X)))
    for s in np.linspace(-S1, S1, 21):
        for x in np.linspace(-0.7, 0.7, 29):
            a, b, c, eta, ws, wx = qform(s, x, "two"); maxeta = max(maxeta, abs(a*ws*ws + 2*b*ws*wx + c*wx*wx - 1))
    info("two strands: errors %.1e (A'->W'), %.1e (W2' kept), initial gap %.1e, |dw|^2-1 at most %.1e" % (e1, e2, jump, maxeta))
    info("conformal metric: first strand %.1e. Negative control: it moves the second strand by %.1e" % (c2, cneg))
    global KAP
    sizes = []
    for KAP in (0.05, 0.005, 0.0005):
        m = [0.0, 0.0]
        for s in np.linspace(-0.29, 0.29, 15):
            for x in np.linspace(-0.6, 0.6, 25):
                a, b, c = qform(s, x, "two")[:3]; m[0] = max(m[0], abs(a - 1), abs(b))
                m[1] = max(m[1], abs(qform(s, x, "conformal")[0] - 1))
        sizes.append(m)
    KAP = 0.05
    info("size of the metric change for kappa=0.05, 0.005, 0.0005: two strands " + ", ".join("%.3f" % m[0] for m in sizes) + ", conformal " + ", ".join("%.1e" % m[1] for m in sizes))
    mp.mp.dps = 120
    tab = [scaled_join(r, B) for B in (14, 18) for r in ('0.5', '0.25', '0.125')]
    lo, hi = [min(c) for c in zip(*tab)], [max(c) for c in zip(*tab)]
    info("powers of rho in (28), rho=1/2,1/4,1/8 and B=14,18: smallest and largest ratio for derivatives of order 0,1,2: " + ", ".join("%.3f %.3f" % z for z in zip(lo[:3], hi[:3])))
    info("same for the Hamiltonian of the box map, bound t^2 rho^(-4): %.3f %.3f" % (lo[3], hi[3]))
    powers = all(h < 1.1*l for l, h in zip(lo, hi))
    flat = max(m[0] for m in sizes) < 1.3*min(m[0] for m in sizes) and sizes[2][1] < 0.02*sizes[0][1]
    return powers and flat and e1 < 1e-7 and e2 < 1e-7 and c2 < 1e-7 and maxeta < 1e-12 and cneg > 1e-3 and jump > 5e-3

# Powers of rho in Section 3.4, flat metric with f=rho, 120 digits. Data as there: w=rho^6, sigma=rho^B, t=rho^(B-8).
# Returned: sup of the metric change and of its first and second derivatives, divided by rho^(3-7j)*t^2 (bound (28)),
# and sup of the Hamiltonian of the box map times rho^4, divided by t^2.
def scaled_join(rho,B):
    rho=mp.mpf(rho); w=rho**6; sg=rho**B; t=rho**(B-8); sc=rho*w     # x_phys = sc*X
    sl=sg/rho                                                       # slope p_phys = sl*Y
    bump=lambda z: mp.exp(1-1/(1-z*z)) if abs(z)<1 else mp.mpf(0)
    db=lambda z: bump(z)*(-2*z/(1-z*z)**2) if abs(z)<1 else mp.mpf(0)
    W=(lambda X: X+mp.sin(X)/5, lambda X: 1+mp.cos(X)/5)
    A=(lambda X: W[0](X)+t*t*bump(X/0.6), lambda X: W[1](X)+t*t*db(X/0.6)/0.6)
    V=(lambda X: -X+X*X/10, lambda X: -1+X/5)
    def eik(F,s,x):
        X0=x/sc
        for _ in range(60):
            p=sl*F[1](X0); n=(x-s*p/mp.sqrt(1-p*p))/sc
            if abs(n-X0)<mp.mpf(10)**-110: break
            X0=n
        p=sl*F[1](X0); q=mp.sqrt(1-p*p)
        return w*sg*F[0](X0)+s/q,q,p
    S2=rho**4/4
    def th(s):
        z=s/S2
        if z<=-1: return mp.mpf(0),mp.mpf(0)
        if z>=1: return mp.mpf(1),mp.mpf(0)
        a,b=mp.exp(-1/(1+z)),mp.exp(-1/(1-z)); da,dbb=a/(1+z)**2,-b/(1-z)**2
        return a/(a+b),(da*b-a*dbb)/(a+b)**2/S2
    def ch(s,x):
        a,c,v=eik(A,s,x),eik(W,s,x),eik(V,s,x); h,dh=th(s)
        ws=a[1]+h*(c[1]-a[1])+dh*(c[0]-a[0]); wx=a[2]+h*(c[2]-a[2]); eta=1-ws*ws-wx*wx
        r2=v[2]/v[1]; den=ws*(wx-r2*ws)
        return -eta*r2/den, eta/den/2, eta
    H=mp.mpf(10)**-12
    m=[mp.mpf(0)]*3; k=mp.mpf(0)
    for i in (-3,0,3):
        for j in (-4,-1,2,5):
            s=S2*i/mp.mpf(5); X=mp.mpf(j)/10; x=X*sc
            for l in range(2):
                f=lambda d: ch(s,x+d*sc)[l]; g=lambda d: ch(s+d*S2,x)[l]
                v0=f(0); m[0]=max(m[0],abs(v0))
                for u,z in((f,sc),(g,S2)):
                    a,b=u(H),u(-H)
                    m[1]=max(m[1],abs(a-b)/(2*H*z)); m[2]=max(m[2],abs(a-2*v0+b)/(H*z)**2)
            e=ch(s,x)
            for Y in (-1,0,1): k=max(k,abs(e[0]+2*e[1]*sl*Y)/2/(w*sg)*rho**4/t**2)
    return [float(m[j]/(rho**(3-7*j)*t*t)) for j in range(3)]+[float(k)]
# ---------------------------------------------------------------- claim 2
# Lemma 9 and Lemma 10: limit of the long returns and the Henon form in small windows.
def claim2():
    mp.mp.dps = 60
    lam = mp.mpf('0.5')
    a = lambda x: mp.mpf('0.2')*mp.exp(-x/3); da = lambda x: -a(x)/3
    b = lambda x: mp.mpf('0.15')*mp.exp(x/2); db = lambda x: b(x)/2
    # area preserving saddle with generating function F(xi,etab)=lam*xi*etab+(xi*etab)^2*(1+xi+2*etab)
    def step(z):
        xi, eta = z
        e = eta/lam
        for _ in range(100):
            # eta = dF/dxi
            f = lam*e + 2*xi*e*e*(1 + xi + 2*e) + xi*xi*e*e - eta
            g = lam + 4*xi*e*(1 + xi + 2*e) + 4*xi*e*e + 2*xi*xi*e
            d = f/g; e -= d
            if abs(d) < mp.mpf(10)**(-55)*(1 + abs(e)): break
        return (lam*xi + 2*xi*xi*e*(1 + xi + 2*e) + 2*xi*xi*e*e, e)
    def E(x, y):
        e = y/da(x); return (a(x) + e/3 + e*e, e)
    def B(x, y):
        k = -y/db(x); return (k, b(x) + k/5)
    def TN(N, x, Y):
        z = E(x, lam**N*Y)
        for _ in range(N): z = step(z)
        k, v = z
        xb = mp.log((v - k/5)/mp.mpf('0.15'))*2
        return xb, -k*db(xb)/lam**N
    pts = [(mp.mpf(x)/10, mp.mpf(t)/10) for x in (-5, 1, 6) for t in (-4, 2, 5)]
    ratios = []
    for N in (20, 30, 40, 60):
        err = 0
        for x, xb0 in pts:
            Y = da(x)*b(xb0)
            xb, Yb = TN(N, x, Y)
            err = max(err, abs(xb - xb0), abs(Yb + a(x)*db(xb0)))
        ratios.append(err/(N*lam**N))
    info("error of the limit map divided by N*lambda^N for N=20,30,40,60: " + ", ".join(mp.nstr(r, 4) for r in ratios))
    good1 = max(ratios) < 10 and max(ratios) < 3*min(ratios)
    wrong = max(abs(TN(40, x, da(x)*b(t))[1] - a(x)*db(t)) for x, t in pts)   # wrong sign of the second component
    # windows
    sig = lambda v: a(2*mp.log(v/mp.mpf('0.15'))); dsig = lambda v: mp.diff(sig, v)
    sinv = lambda u: b(-3*mp.log(u/mp.mpf('0.2')))
    u0, u1, u2 = a(mp.mpf('0.3')), a(mp.mpf('0.32')), a(mp.mpf('0.35'))
    v1, v2 = sinv(u2), sinv(u0)
    psi = lambda X: mp.sin(X) + X*X/3
    r1 = dsig(v1); rr = []
    for delta in (mp.mpf(10)**-4, mp.mpf(10)**-5, mp.mpf(10)**-6):
        err = 0
        for X, Y in [(1, 1), (-1, mp.mpf('0.5')), (mp.mpf('0.3'), -2)]:
            u, v = u1 + delta*X, v1 + delta*Y
            ub, vb = sig(v), -u/dsig(v)
            vb += v2 + u1/dsig(sinv(ub)) + delta*psi((ub - u2)/delta)
            Xb, Yb = (ub - u2)/delta, (vb - v2)/delta
            err = max(err, abs(Xb - r1*Y), abs(Yb - (-X/r1 + psi(r1*Y))))
        rr.append(err/delta)
    info("Henon form in a window: error divided by delta for three values of delta: " + ", ".join(mp.nstr(r, 5) for r in rr))
    info("negative control: with the wrong sign in the second component the error is " + mp.nstr(wrong, 3))
    return good1 and max(rr) < 1.2*min(rr) and wrong > 1e-3

# ---------------------------------------------------------------- claim 3
# Algebra behind Lemma 2, (21) and Lemma 11, exact.
def claim3():
    q1, q2, q3, s1, s2, s3, e, th = sp.symbols('q1 q2 q3 s1 s2 s3 e theta')
    J = sp.Matrix([[0, 1], [-1, 0]])
    Q = sp.Matrix([[q1, q2], [q2, q3]]); S = sp.Matrix([[s1, s2], [s2, s3]])
    D0 = th/2*sp.eye(2) + J*S
    c = [sp.expand(D0.det() - th**2/4 - S.det()) == 0,
         sp.expand((-(J*Q)*D0).trace() - (Q.adjugate()*S).trace()) == 0]
    M = -e*J*Q; ser = sum((M**k/sp.factorial(k) for k in range(5)), sp.zeros(2))
    t = sp.expand(ser.trace())
    c.append(sp.expand(t.coeff(e, 0) - 2) == 0 and sp.expand(t.coeff(e, 1)) == 0 and sp.expand(t.coeff(e, 2) + Q.det()) == 0)
    A, Bb, D = sp.symbols('A B D')
    dI = sp.Matrix([[-A/(1 + Bb), 1/(1 + Bb)]])                      # d(Ibar) in terms of (dtheta,dI)
    dth = sp.Matrix([[1 + Bb, 0]]) + D*dI
    F = sp.Matrix.vstack(dth, dI)
    c.append(sp.simplify(F.det() - 1) == 0)
    c.append(sp.simplify(F.trace() - 2 + (A*D - Bb**2)/(1 + Bb)) == 0)
    r, cc = sp.symbols('r c', nonzero=True)
    Dr = sp.Matrix([[0, r], [-1/r, 0]]); Sh = sp.Matrix([[1, 0], [cc, 1]])
    c.append(Dr**2 == -sp.eye(2) and Dr**4 == sp.eye(2))
    c.append(sp.simplify(Dr.inv()*Sh*Dr - sp.Matrix([[1, -cc*r**2], [0, 1]])) == sp.zeros(2))
    # powers of linear forms with d+1 directions span the forms of degree d
    for d in range(1, 9):
        m = sp.Matrix([[sp.binomial(d, j)*sp.Rational(k)**j for j in range(d + 1)] for k in range(d + 1)])
        c.append(m.det() != 0)
    bad = sp.Matrix([[sp.binomial(3, j)*sp.Rational(k)**j for j in range(4)] for k in (0, 1, 2, 2)]).det() == 0
    info("identities checked: %d, negative control (a repeated direction does not span): %s" % (len(c), bad))
    return all(c) and bad

# ---------------------------------------------------------------- claim 4
# Section 3.3 and 3.4: almost equal branches O(t) and the exact join of a homoclinic band for a kicked twist map.
Vp = lambda x: -x + 2*x**3              # V=-x^2/2+x^4/2, loop on 0<x<=1
V0 = lambda x: -x*x/2 + x**4/2
def claim4():
    def G(z, t):
        x, y = z; x = x + t*y; return np.array([x, y - t*Vp(x)])
    def Ginv(z, t):
        x, y = z; y = y + t*Vp(x); return np.array([x - t*y, y])
    def action(z, t):
        # G^*(y dx)-y dx = dS, S = t*y^2/2 - t*V(x+t*y)
        x, y = z; return t*y*y/2 - t*V0(x + t*y)
    def branch(t, stable):
        """points on one fundamental interval near 0, with primitive, pushed along the curve"""
        M = np.array([[1, t], [t, 1 + t*t]])
        w, v = np.linalg.eigh(M)
        lam = w[1] if not stable else w[0]; vec = v[:, 1] if not stable else v[:, 0]
        vec = vec*np.sign(vec[0]); f = Ginv if stable else G; L = 1/lam if stable else lam
        pts = []
        n0 = int(math.ceil(math.log(1e-5/1e-9)/math.log(L)))      # start at 1e-9, linear part accurate
        for d in np.geomspace(1e-5, 1e-5*L, 400, endpoint=False):
            z = vec*d; beta = vec[0]*vec[1]*d*d/2
            for _ in range(int(20/t)):
                if stable:
                    zn = f(z, t); beta = beta - action(zn, t); z = zn
                else:
                    beta = beta + action(z, t); z = f(z, t)
                if 0.25 < z[0] < 0.75 and z[1] > 0: pts.append((z[0], z[1], beta))
                if (not stable and z[0] > 0.8): break
                if stable and z[1] > 0 and z[0] < 0.2: break
        pts = np.array(sorted(pts)); return pts
    from scipy.interpolate import CubicSpline, CubicHermiteSpline
    def fit(p):
        keep = np.concatenate(([True], np.diff(p[:, 0]) > 1e-7)); p = p[keep]
        return CubicHermiteSpline(p[:, 0], p[:, 2], p[:, 1]), CubicSpline(p[:, 0], p[:, 1])
    gaps = []
    for t in (0.2, 0.1, 0.05):
        U, dU = fit(branch(t, False)); Vv, dV = fit(branch(t, True))
        g = np.linspace(0.3, 0.7, 41)
        gaps.append(np.max(np.abs(dU(g) - np.sqrt(g**2 - g**4))))
        gap2 = np.max(np.abs(dU(g) - dV(g)))
        info("t=%.2f: distance of the unstable branch from the loop %.2e, splitting of the branches %.2e" % (t, gaps[-1], gap2))
    # The join on a map with a visible splitting: add an extra kick beyond the join region.
    t = 0.1
    extra = lambda x: 0.0005*dbump((x - 0.85)/0.1)/0.1              # kick potential 0.0005*bump, support (0.75,0.95)
    Kx = lambda z: np.array([z[0], z[1] + extra(z[0])])
    Kxi = lambda z: np.array([z[0], z[1] - extra(z[0])])
    def G2(z): return Kx(G(z, t))
    def act2(z): return action(z, t) + 0.0005*bump((G(z, t)[0] - 0.85)/0.1)
    def stable2():
        M = np.array([[1, t], [t, 1 + t*t]]); w, v = np.linalg.eigh(M); vec = v[:, 0]*np.sign(v[0, 0]); L = 1/w[0]
        pts = []
        for d in np.geomspace(1e-5, 1e-5*L, 400, endpoint=False):
            z = vec*d; beta = vec[0]*vec[1]*d*d/2
            for _ in range(200):
                zn = Ginv(Kxi(z), t); beta -= act2(zn); z = zn
                if 0.25 < z[0] < 0.75 and z[1] > 0: pts.append((z[0], z[1], beta))
                if z[1] > 0 and z[0] < 0.2: break
        return np.array(sorted(pts))
    U, dU = fit(branch(t, False)); Vv, dV = fit(stable2())
    c0 = U(0.5) - Vv(0.5); g = np.linspace(0.3, 0.7, 41); split = np.max(np.abs(dU(g) - dV(g)))
    def zeta(x):
        z = (x - 0.45)/0.05
        if z <= -1: return 0., 0.
        if z >= 1: return 1., 0.
        a, b = math.exp(-1/(1 + z)), math.exp(-1/(1 - z)); da, db = a/(1 + z)**2, -b/(1 - z)**2
        return a/(a + b), (da*b - a*db)/(a + b)**2/0.05
    def W(x):
        z, dz = zeta(x); D = Vv(x) + c0 - U(x); return U(x) + z*D, dU(x) + z*(dV(x) - dU(x)) + dz*D
    # A from formula (12); K is the exact shear with slope W'-A' (the limit of the conformal correction)
    err_mid = err_end = err_eq = 0.0
    xs = np.linspace(0.3, 0.64, 2000); img = []; Apot = []
    for x in xs:
        w, dw = W(x); z = np.array([x, dw]); zb = G2(z); img.append(zb); Apot.append(w + act2(z))
    img = np.array(img); Apot = np.array(Apot)
    diff = np.array([W(xb)[0] for xb in img[:, 0]]) - Apot          # potential of K
    outside = (img[:, 0] < 0.398) | (xs > 0.502)
    err_end = np.max(np.abs(diff[outside & (img[:, 0] < 0.74)])); size = np.max(np.abs(diff))
    k = CubicSpline(img[:, 0], diff)
    inside = (img[:, 0] > 0.32) & (img[:, 0] < 0.62)
    err_eq = np.max(np.abs(img[inside, 1] + k(img[inside, 0], 1) - np.array([W(x)[1] for x in img[inside, 0]])))
    nok = np.max(np.abs(img[inside, 1] - np.array([W(x)[1] for x in img[inside, 0]])))
    info("join with splitting %.1e: correction potential %.1e, outside [c1,F(c2)] it is %.1e, invariance defect %.1e, without correction %.1e" % (split, size, err_end, err_eq, nok))
    return gaps[0] > 1.6*gaps[1] > 2.5*gaps[2] and split > 1e-3 and err_end < 1e-7 and err_eq < 1e-4 and nok > 20*err_eq

# ---------------------------------------------------------------- claim 5
# Section 2.3 on a model: rotation number constant and irrational, kicks with non-affine mean.
def claim5():
    mp.mp.dps = 50
    rho = (mp.sqrt(5) - 1)/2; tp = 2*mp.pi
    # khat(theta,I)=-( I+I^2/2 + (0.3+0.2 I)cos(2 pi theta) ), mean -m with m=I+I^2/2, m'(0)=m''(0)=1, c=1/m'(0)=1
    al, be = mp.mpf('0.3'), mp.mpf('0.2')
    def P(th, I, eps):
        """exact area preserving map with generating function eps*khat(theta,Ibar), and its Jacobian"""
        s, c = mp.sin(tp*th), mp.cos(tp*th)
        Ib = (I - eps*al*tp*s)/(1 + eps*be*tp*s)
        thb = th + rho - eps*(1 + Ib) - eps*be*c
        den = 1 + eps*be*tp*s
        Ith, II = -(eps*al*tp*tp*c + Ib*eps*be*tp*tp*c)/den, 1/den
        return thb, Ib, mp.matrix([[1 - eps*Ith + eps*be*tp*s, -eps*II], [Ith, II]])
    good = True
    for p, q in ((2, 3), (3, 5), (5, 8), (8, 13)):
        beta = q*rho - p; eps = beta/q
        def orb(z):
            th, I = z; M = mp.eye(2)
            for _ in range(q):
                th, I, J = P(th, I, eps); M = J*M
            return mp.matrix([th - p - z[0], I - z[1]]), M
        tr = []
        for j in range(8):
            z = mp.matrix([mp.mpf(j)/(8*q) + mp.mpf('0.003'), mp.mpf(0)])
            for it in range(200):
                f, M = orb(z)
                if mp.norm(f) < mp.mpf(10)**-42: break
                st = mp.lu_solve(M - mp.eye(2), -f)
                nrm = mp.sqrt((q*st[0])**2 + st[1]**2)
                if nrm > mp.mpf('0.1'): st = st*(mp.mpf('0.1')/nrm)
                z = z + st
            if mp.norm(f) < mp.mpf(10)**-40 and abs(z[1]) < mp.mpf('0.5'):
                tr.append(M[0, 0] + M[1, 1] - 2); good &= abs(mp.det(M) - 1) < mp.mpf(10)**-40
        good &= len(tr) > 1 and -4 < min(tr) < -mp.mpf(10)**-35 and max(tr) > mp.mpf(10)**-35
        info("p/q=%d/%d: %d periodic points found, trace minus 2 is %s at the elliptic one and %s at the hyperbolic one" % (p, q, len(tr), mp.nstr(min(tr), 3), mp.nstr(max(tr), 3)) if tr else "none")
    return good

if __name__ == "__main__":
    print("Checks of the explicit steps. The theorem itself is proved in proof.md.")
    report(1, claim1(), "exact two-strand correction (Lemma 3) by integrating the corrected geodesic flow, and the powers of rho in (28), both tested on the flat strip")
    report(2, claim2(), "limit of long returns (Lemma 9) and Henon form in windows (Lemma 10), tested on a model saddle with 60 digits")
    report(3, claim3(), "trace formulas of Lemma 2 and (21), algebra of Lemma 11, exact symbolic identities")
    report(4, claim4(), "branches O(t) close to the loop and the join formula (12), tested on a kicked twist map in floating point")
    report(5, claim5(), "non-hyperbolic periodic points of Section 2.3, tested on a model map with 50 digits")
    print("ALL PASS" if ok_all else "SOME CHECK FAILED")
    sys.exit(0 if ok_all else 1)
