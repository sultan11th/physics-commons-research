#!/usr/bin/env python3
"""Checker for: exactly one L > 0 with l_e(L) = l_s(L) (unit tube, cosine law).
Run inside this folder: python3 -I verify.py . Needs numpy and mpmath.
Notation and lemma numbers are those of proof.md. All matrices are only used to PROPOSE trial
functions. What is tested is a residual of the trial, with an explicit bound for the rounding errors."""
import json, math, os, sys, time
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import mpmath as mp
HERE = os.path.dirname(os.path.abspath(__file__))
U = 2.0**-53
PI = math.pi                   # below the true value
PI_UP = math.nextafter(PI, 4)  # above the true value
S, S1 = 4.0e5, 3.3e4          # the fits are used on [0,S] (p) and [0,S1] (J1,J2,J3)
UP = 1 + 1e-13                # outward factor for short positive scalar formulas
DN = 1 - 1e-13
def phi_up(X):
    """upper bound of 6(e^X-1-X-X^2/2)/X^3 for 0 < X <= 10: 30 terms and a bound of the remainder"""
    assert 0 < X <= 10
    return (6*sum(X**i/math.factorial(i + 3) for i in range(30)) + 12*X**30/math.factorial(33))*UP

# ---------------------------------------------------------------- exact kernels (Lemma 1)
def tt(s): return np.sqrt(s*s + 4)
def f_p(s):
    t = tt(s); return 4*(2 + s/t)/((s + t)**2*t*t)
def f_p2(s): return 60*s/tt(s)**7
def f_J2(s):
    t = tt(s); return 4*(t + 2*s)/(t*(t + s)**2)
def ellKE(m1):
    """complete elliptic integrals K,E at parameter 1-m1 by the arithmetic-geometric mean"""
    a = np.ones_like(m1); b = np.sqrt(m1); ss = (1 - m1)/2; f = 0.5
    for _ in range(12):
        c = (a - b)/2; a, b = (a + b)/2, np.sqrt(a*b); f *= 2; ss = ss + f*c*c
    K = PI/(2*a); return K, K*(1 - ss)
def f_J13_small(s):           # s <= 1/2
    t = tt(s); m = 4/t**2; m1 = (s/t)**2; K, E = ellKE(np.maximum(m1, 1e-300))
    K = np.where(m1 > 0, K, 0.0); E = np.where(m1 > 0, E, 1.0)
    return 16/(PI*t**3*m*m)*((1 + m1)*E - 2*m1*K), 16/(3*PI*t*m*m)*((2 - 4*m1)*E + (3*m1*m1 - m1)*K)
MT = 128
_s2 = np.sin(PI*(np.arange(MT//2) + 0.5)/MT)**2      # midpoint nodes, symmetric about pi/2
def trap(s, fun):             # (8/M) sum over a full period of sin^4 * fun(d^2)
    out = np.empty_like(s)
    for i in range(0, len(s), 20000):
        d2 = s[i:i+20000, None]**2 + 4*_s2; out[i:i+20000] = (16/MT)*(_s2**2*fun(d2, s[i:i+20000, None])).sum(1)
    return out
def f_J1(s):
    s = np.asarray(s, float); r = np.empty_like(s); k = s < 0.5
    if k.any(): r[k] = f_J13_small(s[k])[0]
    if (~k).any(): r[~k] = trap(s[~k], lambda d2, x: d2**-1.5)
    return r
def f_J3(s):
    s = np.asarray(s, float); r = np.empty_like(s); k = s < 0.5
    if k.any(): r[k] = f_J13_small(s[k])[1]
    if (~k).any(): r[~k] = trap(s[~k], lambda d2, x: d2**-0.5)
    return r
def f_J1dd(s): return trap(s, lambda d2, x: -3*d2**-2.5 + 15*x*x*d2**-3.5)   # s >= 1/2

# ---------------------------------------------------------------- fitted kernels
class Fit:
    def __init__(self, path):
        d = json.load(open(path)); self.k = np.array(d["kappa"]); self.c = np.array(d["c"]); self.J = len(self.k)
        self.atil = 2*(self.c[0]/self.k**3).sum(); self.z0 = None
    def ev(self, i, s, der=0):
        """value of the der-th derivative of fit i, and a bound for its rounding error"""
        c = self.c[i]*(-self.k)**der; v = np.empty_like(s); e = np.empty_like(s)
        for a in range(0, len(s), 20000):
            x = np.outer(s[a:a+20000], self.k); q = np.exp(-x)
            v[a:a+20000] = q@c; e[a:a+20000] = (q*(self.J + 20 + 2*x))@np.abs(c)*2*U
        return v, e
    def absd(self, i, s, der):
        return np.exp(-np.outer(s, self.k))@np.abs(self.c[i]*self.k**der)*UP

def cells(blocks, width):
    """subdivide consecutive blocks [b_i,b_{i+1}] uniformly with step <= width_i"""
    a, w = [], []
    for x, y, h in zip(blocks[:-1], blocks[1:], width):
        n = max(1, math.ceil((y - x)/h)); e = x + (y - x)*np.arange(n + 1)/n; e[-1] = y; a.append(e[:-1])
    a = np.concatenate(a + [np.array([blocks[-1]])]); return a

def certify_kernels(F):
    """Lemma 3. eps: |p-pt| <= eps*pt on [0,S]. eta_i: int_0^{S1}|J_i-Jt_i|. rel_i: sup |J_i-Jt_i|/J_i."""
    b = np.concatenate([[0], np.linspace(0.002, 0.2, 100), 0.2*1.02**np.arange(1, 2000)]); b = b[b < S]; b = np.append(b, S)
    B3 = 420/tt(b[:-1])**7 + F.absd(0, b[:-1], 3)
    e = cells(b, (1.0e-9*f_p(b[1:])*16/B3)**(1/3))
    a, h = e[:-1], np.diff(e); mid = (e[:-1] + e[1:])/2
    v, ve = F.ev(0, e); f = np.abs(f_p(e) - v) + ve + 60*U*f_p(e)
    v2, v2e = F.ev(0, mid, 2); f2 = np.abs(f_p2(mid) - v2) + v2e + 60*U*f_p2(mid)
    B = 420/tt(a)**7 + F.absd(0, a, 3)
    rel = (np.maximum(f[:-1], f[1:]) + h*h/8*(f2 + h*B/2)*UP)/(f_p(e[1:])*DN)
    r = rel.max()*UP; out = {"eps": r/(1 - r)*UP, "ncell": [len(h)], "eta": [0.0], "rel": [r]}
    # J1
    c1 = 1.0e-4; n = math.ceil(2*math.sqrt(0.5)/c1); e0 = 0.5*(np.arange(n + 1)/n)**2
    b = 0.5*1.02**np.arange(2000); b = b[b < S1]; b = np.append(b, S1)
    B3 = 60*f_J1(b[:-1])/b[:-1]**3 + F.absd(1, b[:-1], 3)
    e1 = cells(b, (1.0e-9*f_J1(b[1:])*12/B3)**(1/3))
    eta, rel = 0.0, 0.0
    for e, small in ((e0, True), (e1, False)):
        v, ve = F.ev(1, e); J = f_J1(e); f = np.abs(J - v) + ve + 200*U*(1 if small else J)
        a, h = e[:-1], np.diff(e); mid = (e[:-1] + e[1:])/2; v2, v2e = F.ev(1, mid, 2)
        if small:
            D2 = np.empty_like(h); D2[1:] = 12*f_p(a[1:])/a[1:]*UP + np.abs(v2[1:]) + v2e[1:] + h[1:]/2*F.absd(1, a[1:], 3); D2[0] = 0
        else:
            D2 = np.abs(f_J1dd(mid) - v2) + v2e + 200*U*15*J[:-1]/a**2 + h/2*(60*J[:-1]/a**3 + F.absd(1, a, 3))
        I = h*(f[:-1] + f[1:])/2 + h**3/12*D2*UP; Q = (np.maximum(f[:-1], f[1:]) + h*h/8*D2*UP)/(J[1:]*DN)
        if small:      # first cell: J1 decreasing, fit Lipschitz
            q = f[0] + (J[0] - J[1]) + 400*U + h[0]*F.absd(1, np.zeros(1), 1)[0]; I[0] = h[0]*q; Q[0] = q/J[1]*UP
        eta += I.sum()*UP; rel = max(rel, Q.max()*UP); out["ncell"].append(len(h))
    out["eta"].append(eta); out["rel"].append(rel)
    # J2, J3: coarse
    for i, fun, C in ((2, f_J2, 6.0), (3, f_J3, 2.0)):
        e = np.concatenate([[0], 1e-4*1.002**np.arange(20000)]); e = np.append(e[e < S1], S1)
        v, ve = F.ev(i, e); J = fun(e); f = np.abs(J - v) + ve + 200*U*np.maximum(J, (e < 0.5)*1.0)
        a, h = e[:-1], np.diff(e); D2 = np.zeros_like(h); D2[1:] = C*J[1:-1]/a[1:]**2*UP + F.absd(i, a[1:], 2)
        I = h*(f[:-1] + f[1:])/2 + h**3/12*D2*UP; Q = (np.maximum(f[:-1], f[1:]) + h*h/8*D2*UP)/(J[1:]*DN)
        q = f[0] + (J[0] - J[1]) + 400*U + h[0]*F.absd(i, np.zeros(1), 1)[0]; I[0] = h[0]*q; Q[0] = q/J[1]*UP
        out["eta"].append(I.sum()*UP); out["rel"].append(Q.max()*UP); out["ncell"].append(len(h))
    k = F.k; c = F.c[0]; q = np.exp(-k*S)
    out["t1"] = float((np.abs(c)*q*(S/k + 1/k**2)).sum()*(1 + 1e-9)); out["t2"] = 1.5/S**2*UP
    q1 = np.exp(-k*S1); out["QS1"] = [float((F.c[i]/k*q1).sum() - 1e-12*(np.abs(F.c[i])/k*q1).sum()) for i in range(4)]
    out["qS"] = float((c/k*q).sum() - (np.abs(c)/k*q*(F.J + 20 + 2*k*S)).sum()*2*U); out["qSabs"] = float((np.abs(c)/k*q).sum()*(1 + 1e-9))
    return out

# ---------------------------------------------------------------- certificates at one length
class Cert:
    def __init__(self, F, ker):
        self.F = F; self.K = ker; self.Ke = (F.J + 64)*4*U; k = F.k
        r = F.c[0]/k; P = np.eye(F.J) - np.outer(r, np.ones(F.J))/r.sum()
        w = np.linalg.eigvals(P@np.diag(k*k)); w = w[np.argsort(np.abs(w))][1:].astype(complex)
        self.z0 = np.sqrt(self.newton(w, r, 0.0)); self.nchk = 0
        self.atil_err = 2*(np.abs(F.c[0])/k**3).sum()*self.Ke
    def newton(self, w, num, mc):
        k2 = self.F.k**2
        for _ in range(4):
            D = k2[:, None] - w[None]; w = w - (mc - (num[:, None]/D).sum(0))/(-(num[:, None]/D**2).sum(0))
        return w
    def common(self, z, h):
        k = self.F.k[:, None]; den = (k - z)*(k + z); q = np.exp(-2*z.real*h)
        T = np.tanh(z*h); cosr = np.abs(1 + np.exp(-2*z*h)); chi = (1 + q)/cosr*(1 + 1e-12)
        return k, den, T, cosr, chi
    # ---- steady problem, Lemma 4
    def E(self, L):
        F = self.F; h = L/2; k1 = F.k; z = self.z0; k, den, T, cosr, chi = self.common(z, h)
        A = np.empty((F.J, F.J), complex); A[:, 0] = (k1*h + 1)/k1**2; A[:, 1:] = (k*T + z)/den; b = 0.5/k1
        sc = np.abs(A).max(1); x = np.linalg.solve(A/sc[:, None], b/sc); be = x[0].real; a = x[1:]
        t = np.abs(k*T/den)*np.abs(a) + np.abs(z/den)*np.abs(a)
        R = be*(k1*h + 1)/k1**2 + ((k*T + z)/den*a).sum(1) - b
        Ra = np.abs(R) + self.Ke*(abs(be)*(k1*h + 1)/k1**2 + t.sum(1) + b)
        g = 2*F.c[0][:, None]/(k*den); Ga = np.abs(g.sum(0)) + self.Ke*np.abs(g).sum(0)
        l1 = ((np.abs(a)*np.abs(z)**2*Ga*chi*np.minimum(L, 2/z.real)).sum() + 2*(np.abs(F.c[0])*Ra*np.minimum(L, 1/k1)).sum())*(1 + 1e-12)
        # |z/cosh(zh)| = 2|z| exp(-Re z h)/|1+exp(-2zh)|
        ce = (np.abs(a)*2*np.abs(z)*np.exp(-z.real*h)/cosr*Ga).sum() + 2*(np.abs(F.c[0])/k1*np.exp(-k1*h)*Ra).sum()
        v = F.atil*be; err = 1.5*l1 + ce*(1 + 1e-12) + abs(be)*self.atil_err + 4*U*abs(v)
        lo = (1 - self.K["eps"])*(v - err - self.K["t1"])*DN; hi = ((1 + self.K["eps"])*(v + err + self.K["t1"]) + self.K["t2"])*UP
        self.nchk += 1
        return lo, hi
    # ---- escape problem, Lemma 5
    def tau(self, L, lam):
        X = lam*(L + 2/L if L > 2 else math.sqrt(L*L + 4))*UP
        phi = phi_up(X)
        eta = self.K["eta"]; m3 = 3.4*math.asinh(L/2)
        lp = (lam, lam**2/2, phi*lam**3/6)
        tot = 2*sum(l*(M + e) for l, M, e in zip(lp, (1, 8/3, m3), eta[1:]))
        ta = (2*(self.K["qSabs"] + 1/S**3) + 2*sum(l*e for l, e in zip(lp, eta[1:])) + self.K["eps"]*tot)/(1 - self.K["eps"])*UP
        return ta, phi
    def solve(self, L, lam, mu, phi):
        """trial for (m-mu-K) at rate lam. mu is a signed shift of the diagonal"""
        F = self.F; k1 = F.k; h = L/2; w3 = phi*lam**3/6
        La = lam*F.c[1] + lam**2/2*F.c[2] + w3*F.c[3]; Laa = lam*np.abs(F.c[1]) + lam**2/2*np.abs(F.c[2]) + w3*np.abs(F.c[3])
        num = 2*(F.c[0] + La)*k1; m = 2*(F.c[0]/k1).sum() - mu
        w = np.linalg.eigvals(np.diag(k1**2) - np.outer(num, np.ones(F.J))/m).astype(complex)
        w = self.newton(w, num, m); i = int(np.argmin(w.real)); om = math.sqrt(max(-w[i].real, 0.0)); z = np.sqrt(np.delete(w, i))
        for _ in range(3):                    # polish om with the cancellation-free symbol
            q = k1**2 + om*om; f = -mu + om*om*(2*F.c[0]/(k1*q)).sum() - (2*La*k1/q).sum()
            df = 2*om*((2*F.c[0]*k1/q**2).sum() + (2*La*k1/q**2).sum()); om -= f/df
        k, den, T, cosr, chi = self.common(z, h)
        A = np.empty((F.J, F.J), complex); A[:, 0] = 1/k1; A[:, 1:] = (k + z*T)/den
        b = -(k1*math.cos(om*h) - om*math.sin(om*h))/(k1**2 + om**2); sc = np.abs(A).max(1)
        x = np.linalg.solve(A/sc[:, None], b/sc)
        return dict(L=L, lam=lam, mu=mu, om=om, z=z, A=x[0].real, a=x[1:], La=La, Laa=Laa, k=k, den=den, T=T, cosr=cosr, chi=chi, b=b)
    def side(self, L, lam, sign):
        """sign=+1: certify gamma(L) > lam. sign=-1: certify gamma(L) < lam."""
        F = self.F; k1 = F.k; h = L/2; ta, phi = self.tau(L, lam); mu = sign*ta
        s = self.solve(L, lam, mu, phi if sign > 0 else 1.0); self.nchk += 1; self.last = s
        om, z, A, a, k, den, T = s["om"], s["z"], s["A"], s["a"], s["k"], s["den"], s["T"]; Ke = self.Ke; aa = np.abs(a)
        D0 = -mu - (2*s["La"]/k1).sum(); D0e = Ke*(ta + (2*s["Laa"]/k1).sum())
        if not (D0 + D0e < 0): return False
        q = k1**2 + om*om
        Dw = -mu + om*om*(2*F.c[0]/(k1*q)).sum() - (2*s["La"]*k1/q).sum()
        Dwa = abs(Dw) + Ke*(ta + om*om*(2*np.abs(F.c[0])/(k1*q)).sum() + (2*s["Laa"]*k1/q).sum())
        g = 2*F.c[0][:, None]/(k*den); hh = 2*s["La"][:, None]*k/den; hha = 2*s["Laa"][:, None]*k/np.abs(den)
        Dz = -mu - z*z*g.sum(0) - hh.sum(0); Dza = np.abs(Dz) + Ke*(ta + np.abs(z)**2*np.abs(g).sum(0) + hha.sum(0))
        R = A/k1 + ((k + z*T)/den*a).sum(1) - s["b"]
        Ra = np.abs(R) + Ke*(abs(A)/k1 + ((k + np.abs(z*T))/np.abs(den)*aa).sum(1) + (k1 + om)/q)
        # shift of the trial by the constant sign*c0 (Lemma 5): it adds sign*c0*(Q(x)+Q(L-x)) to the residual, Q(s)=sum C_j e^{-kap_j s}/kap_j
        c0 = 60*Ke; A1 = A + sign*c0
        x = np.minimum(np.concatenate([[0], 1e-2*1.12**np.arange(200)]), h); x = np.unique(x)
        s["x"] = x; s["A1"] = A1
        e1 = np.exp(-np.outer(x, k1)); e2 = np.exp(-np.outer(L - x, k1)); C = F.c[0] + s["La"]; Ca = np.abs(F.c[0]) + s["Laa"]
        Q = e1@(C/k1) - self.Ke*((e1*(1 + np.outer(x, k1)))@(Ca/k1))
        ratio = (np.exp(-np.outer(x, z.real)) + np.exp(-np.outer(L - x, z.real)))/s["cosr"]
        r = (Dwa + ratio@(aa*Dza) + (e1 + e2)@(Ca*Ra))*(1 + 1e-12)
        c1 = c0 - 2*U*abs(A1)*UP      # A1 is a rounded sum: |A1-(A+sign*c0)| <= u|A1|, and it multiplies Q(x)+Q(L-x) <= 2Q(x)
        const = -sign*A1*(abs(D0) - D0e)*DN; self.res = r[0]
        if not (const > 0 and c1 > 0): return False
        if not (np.all(const + c1*Q[1:]*DN > r[:-1])): return False
        return self.positive(s)
    def positive(self, s):
        """trial > 0 on [0,L]: grid in the distance x to the end and a Lipschitz bound"""
        h = s["L"]/2; om = s["om"]; z = s["z"]; a = s["a"]; aa = np.abs(a); rz = z.real; x = s["x"]
        e1 = np.exp(-np.outer(x, z)); e2 = np.exp(-np.outer(2*h - x, z)); den = 1 + np.exp(-2*z*h)
        t = (e1 + e2)/den; v = s["A1"] + np.cos(om*(h - x)) + (t@a).real
        ta = np.abs(t)@aa; v = v - self.Ke*(abs(s["A1"]) + 1 + ta + (np.abs(t)*np.outer(x + 1, np.abs(z)))@aa)
        lip = om*np.minimum(1, om*(h - x)*(1 + 1e-12)) + ((np.exp(-np.outer(x, rz)) + np.exp(-np.outer(2*h - x, rz)))/s["cosr"])@(aa*np.abs(z))
        self.vmin = v.min()
        if not np.all(v[:-1] - np.diff(x)*lip[:-1]*(1 + 1e-9) > 0): return False
        return bool(v[-1] > 0)
    def gamma(self, L):
        """enclosure lo < gamma(L) < hi"""
        lo, hi = self.E(L); l0 = 3*PI**2*(lo + hi)**2/32; a, b = l0, l0*(1 + 1e-4); fa = self.solve(L, a, 0.0, 1.0)["A"]; fb = self.solve(L, b, 0.0, 1.0)["A"]
        for _ in range(8):
            if fb == fa or abs(b - a) < 1e-9*b: break
            c = b - fb*(b - a)/(fb - fa); a, fa, b = b, fb, c; fb = self.solve(L, b, 0.0, 1.0)["A"]
        ta, phi = self.tau(L, b); X = (phi - 1)*b**2/6*3.4*math.asinh(L/2)      # relative size of the phi correction
        d = ta/(2*b); out = []
        for sign, base in ((+1, d + X), (-1, d)):
            f = 1.02; ex = 1e-10
            for _ in range(14):
                lam = b*(1 - sign*(base*f + ex))
                if self.side(L, lam, sign): break
                f *= 1.3; ex *= 4
            else: raise RuntimeError("no enclosure of gamma at L=%g" % L)
            out.append(lam)
        return out[0], out[1], lo, hi
    def lengths(self, L):
        """enclosures of l_s and l_e, and gamma"""
        g0, g1, lo, hi = self.gamma(L)
        return (4/3/hi*DN, 4/3/lo*UP), (PI*math.sqrt(2/3/g1)*DN, PI*math.sqrt(2/3/g0)*UP), (g0, g1)

# ---------------------------------------------------------------- short tubes, Lemma 6
def short_range(C, La):
    """Delta < 0 on [1/4,La] by steps [a,b]: gamma(b) > 3 pi^2 E(a)^2/8. Returns list of steps."""
    a = 0.25; st = []; step = 0.3
    while a < La:
        hi = C.E(a)[1]; lam = 3*PI**2*hi*hi/8*UP; ok = False
        while step > 1e-3:
            b = min(a + step, La)
            try: ok = C.side(b, lam, +1)
            except (np.linalg.LinAlgError, ZeroDivisionError, ValueError): ok = False
            if ok: break
            step *= 0.8
        if not ok: return None, a
        st.append((a, b)); a = b; step *= 1.15
    return st, a

# ---------------------------------------------------------------- analytic continuation in tau = log L, Lemma 7
def exp_minorant():
    """p(s) >= 0.395 exp(-s) for all s>=0: cells on [0,4], beyond 4 p e^s increases (Lemma 7a)"""
    s = np.linspace(0, 4, 4001); return bool(np.all(f_p(s[1:])*np.exp(s[:-1])*DN > 0.395))
def feshbach(L, g0, g1, rho, eta):
    """returns the ratio of the perturbation to mu*, which has to be < eta"""
    X = g1*(L + 2/L)*UP; d = (math.exp(2*rho) - 1)*UP; phi = phi_up(X)
    om = (2*g1 + 8/3*g1**2 + phi*g1**3/3*3.4*math.asinh(L/2))*UP
    loss = min(math.sqrt(h*h + 4)*om + math.sqrt(1 + 4/h**2)*3/h**2 for h in [2*1.2**k for k in range(60)])*UP
    mu = g0*(2 - loss)*DN; h = L/2; xi = (PI + math.atan(h/(1.5*PI_UP)))/h; gap = (0.79*xi*xi/(1 + xi*xi))*DN - om
    if mu <= 0 or gap <= 0: return math.inf
    chi = 1 + om/gap; e1 = (1 + eta)*math.exp(rho) - 1; ex = math.exp((1 + eta)*math.exp(rho)*X); eW = (1 + eta)*ex*(e1*X/2 + d)
    cr = d*math.sqrt(chi) + (eta*math.sqrt(2*om*max(om - mu, 0)) + eW*om)/math.sqrt(gap*mu); qp = 1 - d*chi - (eta + eW)*om/gap
    return math.inf if qp <= 0 else (d + eW + cr*cr/qp)*(1 + 1e-10)
def radius(L, g0, g1):
    for rho in (.06, .055, .05, .045, .04, .035, .03):
        for eta in (.3, .4, .5, .6, .7, .75):
            if feshbach(L, g0, g1, rho, eta) < eta: return rho, eta
    return None
def cell(C, a, b, n, deriv=False):
    """Lemma 8. Bounds for Delta (or L dDelta/dL) on [a,b] from n Chebyshev nodes in log L"""
    t0 = (math.log(a) + math.log(b))/2; h = (math.log(b) - math.log(a))/2*(1 + 1e-9) + 1e-13; L0 = math.exp(t0)
    s, e, g = C.lengths(L0); r = radius(L0, *g)
    if r is None: return None
    rho, eta = r; d = (math.exp(2*rho) - 1)*UP
    M = (e[1]*((1 - eta)**-0.5 - 1) + s[1]*d/(1 - 2*d))*(1 + 1e-9)
    if not (h < rho): return None
    x = np.cos(PI*(np.arange(n) + 0.5)/n); lo, hi = [], []
    for xi in x:
        s, e, g = C.lengths(math.exp(t0 + h*xi)); lo.append(e[0] - s[1]); hi.append(e[1] - s[0])
    lo, hi = np.array(lo), np.array(hi); mid = (lo + hi)/2; en = (hi - lo).max()/2 + 1e-12*L0
    c = np.array([2/n*(mid*np.cos(k*PI*(np.arange(n) + 0.5)/n)).sum() for k in range(n)]); c[0] /= 2
    Y = rho/h*DN; Y = Y + math.sqrt(Y*Y - 1); lead = M*2/(Y**n - Y**-n)*(1 + 1e-9); leb = 2/PI*math.log(n) + 1
    out = dict(a=a, b=b, L0=L0, rho=rho, eta=eta, n=n, M=M)
    if not deriv:
        err = lead*rho/(rho - h) + leb*en + 1e-12*np.abs(c).sum(); sp = np.abs(c[1:]).sum()
        out.update(err=err, lo=c[0] - sp - err, hi=c[0] + sp + err)
    else:
        err = lead*rho*((n*n/h)/(rho - h) + 1/(rho - h)**2) + (n - 1)**2/h*(leb*en + 1e-12*np.abs(c).sum()); k = np.arange(n)
        sp = (k[2:]**2*np.abs(c[2:])).sum()/h
        out.update(err=err, lo=c[1]/h - sp - err, hi=c[1]/h + sp + err)
    return out
def cover(C, a, b, sign):
    """cover [a,b] by cells on which sign*Delta > 0 and the error is at most 0.4 times the central value"""
    res = []; x = a; w = 0.03 if a < 60 else 0.045
    while x < b*(1 - 1e-12):
        y = min(x*math.exp(w), b); ok = False
        for n in (7, 9, 11, 13):
            r = cell(C, x, y, n)
            if r is not None and (r["lo"] > 0 if sign > 0 else r["hi"] < 0) and r["err"] <= 0.4*abs(r["lo"] + r["hi"])/2: ok = True; break
            if r is not None and r["err"] < 1e-5: break
        if ok: res.append(r); x = y; w = min(w*1.3, 0.045 if x > 60 else 0.032)
        else:
            w *= 0.6
            if w < 1e-4: return res, x
    return res, b

# ---------------------------------------------------------------- long tubes, Lemma 9
def limit_constant():
    """partial sums 20 and 21 of the alternating series bracket the limit"""
    mp.mp.dps = 40; s = mp.mpf(-2); v = []
    for k in range(1, 22):
        s += (-1)**(k + 1)*mp.pi**(2*k)/mp.factorial(2*k)*(mp.mpf(2*k)/(2*k - 1) - mp.mpf(1)/k)
        if k >= 20: v.append(s*3/8)
    return min(v), max(v)
def psi_ok(al=0.5, be=1.7):
    """supersolution inequality on [0,17] (beyond 17 it is proved by hand for al=1/2)"""
    x = np.linspace(0, 17, 17001); a, b = x[:-1], x[1:]
    f = 2*be/tt(b) + al*np.maximum(0, 4/3 - 2/np.maximum(a, 1e-9))*(a + tt(a))**2/(2*(1 + b)**2) - 1 - 2*al/(a + 2)
    return float(f.min())
def tail_margin(L, parts=False):
    a = 4/3; lg = math.log(L); Ub = 3.4 + math.log(1 + L/2); lim = float(limit_constant()[0])*DN
    e1 = (6.38/L + 6.67/L**2)/a; e2 = 11.22*Ub/L/a
    kap = 8*Ub/L + 2*PI**2*Ub**2/L**2; Y = 4/3*Ub + lg + 2.78 + 13.2*Ub**2/L; e3 = kap*Y/a
    lv = L/2*(3.71 + 3*lg); hh = 100.0; lu = math.sqrt(hh*hh + 4)*4/3*Ub + 3*L*Ub**2/hh**2*(1 + 1/hh**2)
    N = L**3/(2*PI**2); ye = (4/3*Ub + lg + 2.78)/a; e4 = (math.sqrt(lv) + math.sqrt(lu))**2/N/2*L/(1 - ye/L)
    m = lim - (e1 + e2 + e3 + e4)*UP
    return (m, e1, e2, e3, e4) if parts else m

# ---------------------------------------------------------------- tests of the enclosure functions with 50 digits
def mp_kernels(s):
    s = mp.mpf(s); t = mp.sqrt(s*s + 4); m1 = (s/t)**2; m = 1 - m1; K = mp.ellipk(m) if s > 0 else mp.mpf(0); E = mp.ellipe(m) if s > 0 else mp.mpf(1)
    p = (1 - s*(s*s + 6)/t**3)/2; J1 = 16/(mp.pi*t**3*m**2)*((1 + m1)*E - 2*m1*K); J2 = 1 - s*s/2 + s**3/(2*t)
    J3 = 16/(3*mp.pi*t*m**2)*((2 - 4*m1)*E + (3*m1*m1 - m1)*K); return p, J1, J2, J3
def test_functions(F):
    """largest observed error divided by the allowance used in the program (must be < 1)"""
    mp.mp.dps = 50; rng = np.random.default_rng(1); w = {}
    s = np.concatenate([[0.0, 1e-9, 2.5e-9, 0.4999999, 0.5, S1], 0.5*rng.random(40)**2, np.exp(rng.uniform(math.log(.5), math.log(S1), 60))])
    ex = [mp_kernels(x) for x in s]; small = np.maximum(1.0*(s < 0.5), 0)
    def rec(name, val, exact, allow): w[name] = max(w.get(name, 0), max(float(abs(mp.mpf(float(v)) - e)/mp.mpf(float(a))) for v, e, a in zip(val, exact, allow)))
    J1, J2, J3 = f_J1(s), f_J2(s), f_J3(s)
    rec("p", f_p(s), [e[0] for e in ex], 60*U*f_p(s)); rec("J1", J1, [e[1] for e in ex], 200*U*np.maximum(J1, small))
    rec("J2", J2, [e[2] for e in ex], 200*U*np.maximum(J2, small)); rec("J3", J3, [e[3] for e in ex], 200*U*np.maximum(J3, small))
    s2 = np.concatenate([[0.5], s[s > 0.5][:12]]); mp.mp.dps = 80
    ex2 = []
    for x in s2:
        h = mp.mpf(10)**-18*(1 + mp.mpf(float(x))); X = mp.mpf(float(x)); ex2.append((mp_kernels(X + h)[1] - 2*mp_kernels(X)[1] + mp_kernels(X - h)[1])/h**2)
    mp.mp.dps = 50; rec("J1''", f_J1dd(s2), ex2, 200*U*15*f_J1(s2)/s2**2)
    s3 = np.concatenate([[0.0, S], np.exp(rng.uniform(-9, math.log(S), 20))])
    for i, d in ((0, 0), (0, 2), (1, 0), (1, 2), (2, 0), (3, 0)):
        v, e = F.ev(i, s3, d); q = [mp.fsum(mp.mpf(float(c))*(-mp.mpf(float(k)))**d*mp.exp(-mp.mpf(float(k))*mp.mpf(float(x))) for c, k in zip(F.c[i], F.k)) for x in s3]
        rec("fit", v, q, e)
    # elementary functions: exp, cos, complex tanh, relative allowance 64u
    x = np.concatenate([-rng.uniform(0, 700, 60), -np.exp(rng.uniform(-30, 0, 40))]); rec("exp", np.exp(x), [mp.exp(mp.mpf(float(v))) for v in x], 64*U*np.exp(x))
    x = rng.uniform(0, 1.6, 60); rec("cos", np.cos(x), [mp.cos(mp.mpf(float(v))) for v in x], 4*U*np.ones(60))
    r = np.exp(rng.uniform(-14, 14, 150)); z = r*np.exp(1j*rng.uniform(-.6, .6, 150)); T = np.tanh(z)
    w["tanh"] = max(float(abs(mp.mpc(complex(a)) - mp.tanh(mp.mpc(complex(b))))/abs(mp.mpc(complex(a)))/(64*U)) for a, b in zip(T, z))
    return w
def test_residual(C, L, F):
    """recompute with 50 digits the residual of one escape trial and compare with its claimed positivity"""
    g = C.lengths(L)[2]; ok = C.side(L, g[0], +1); s = C.last; mp.mp.dps = 50; M = lambda x: mp.mpf(float(x)); Z = lambda x: mp.mpc(complex(x))
    lam = M(g[0]); phi = M(C.tau(L, g[0])[1]); mu = M(s["mu"]); h = M(L)/2; k = [M(x) for x in F.k]
    Cj = [M(F.c[0][j]) + lam*M(F.c[1][j]) + lam**2/2*M(F.c[2][j]) + phi*lam**3/6*M(F.c[3][j]) for j in range(F.J)]
    m = 2*mp.fsum(M(F.c[0][j])/k[j] for j in range(F.J)) - mu; om = M(s["om"]); A = M(s["A1"]); z = [Z(x) for x in s["z"]]; a = [Z(x) for x in s["a"]]
    worst = mp.inf
    for y in (0, 0.3, 0.9, 0.99, 0.9999, 1):
        y = h*M(y); tot = m*(A + mp.cos(om*y) + mp.fsum((c*mp.cosh(q*y)/mp.cosh(q*h)).real for c, q in zip(a, z)))
        for j in range(F.J):      # exact integrals of exp(-k|y-y'|) times 1, cos, cosh
            e = lambda q: 2*k[j]*mp.cosh(q*y)/(k[j]**2 - q**2) - 2*mp.exp(-k[j]*h)*mp.cosh(k[j]*y)*(k[j]*mp.cosh(q*h) + q*mp.sinh(q*h))/(k[j]**2 - q**2)
            tot -= Cj[j]*(A*e(mp.mpf(0)) + e(mp.mpc(0, om)).real + mp.fsum((c*e(q)/mp.cosh(q*h)).real for c, q in zip(a, z)))
        worst = min(worst, tot)
    return ok and worst > 0, float(worst)

# ---------------------------------------------------------------- main
def main():
    T0 = time.time(); allok = True; edge0, edge1, L3, La = 85.2, 87.1, 3.0e4, 32.0
    def claim(n, ok, text):
        nonlocal allok; allok = allok and bool(ok); print("CLAIM %d: %s  %s  [%.0f s]" % (n, "PASS" if ok else "FAIL", text, time.time() - T0), flush=True)
    F = Fit(os.path.join(HERE, "kernel_fit.json")); K = certify_kernels(F); w = test_functions(F); C = Cert(F, K)
    print("kernel cells", K["ncell"], "eps %.3e eta %s sup rel %s" % (K["eps"], ["%.2e" % x for x in K["eta"][1:]], ["%.1e" % x for x in K["rel"][1:]]))
    print("observed error / allowance:", {k: round(v, 3) for k, v in w.items()})
    tr = [test_residual(C, L, F) for L in (2.0, 86.0, 2.0e4)]; print("50-digit residual minima", ["%.2e" % x[1] for x in tr])
    claim(1, K["eps"] < 7.6e-9 and K["eta"][1] < 5.8e-9 and K["eta"][2] < 1.6e-5 and K["eta"][3] < 5e-5 and max(K["rel"]) < 0.05 and max(w.values()) < 1 and all(x[0] for x in tr)
          and K["qS"] > 0 and min(K["QS1"]) > 0 and K["t1"] < 5e-11, "kernel fits: eps < 7.6e-9 on [0,4e5], L1 errors < 5.8e-9, 1.6e-5, 5e-5 on [0,3.3e4], positive kernels, enclosure functions agree with 50 digits")
    q = 0.125*math.exp(3*PI**2/32*math.sqrt(4.0625))*UP; st, a = short_range(C, La)
    claim(2, q < 0.81 and st is not None and a == La, "Delta < 0 on (0,32]: %d steps on [1/4,32], and (L/2)exp(3 pi^2 H/32) < 0.81 at L = 1/4" % (len(st) if st else 0))
    mino = exp_minorant(); r1, x1 = cover(C, La, edge0, -1); r2, x2 = cover(C, edge1, L3, +1)
    m1 = min(-r["hi"] for r in r1); m2 = min(r["lo"] for r in r2); m3 = min(r["lo"] for r in r2 if r["b"] > 1000)
    claim(3, mino and x1 == edge0 and x2 == L3 and m1 > 0.0012 and m2 > 0.0012 and m3 > 0.11, "Delta < -0.0012 on [32,85.2] (%d cells), Delta > 0.0012 on [87.1,30000] (%d cells), Delta > 0.11 on [1000,30000]" % (len(r1), len(r2)))
    wd = cell(C, edge0, edge1, 9, True); sa, ea, _ = C.lengths(86.133); sb, eb, _ = C.lengths(86.140)
    claim(4, mino and wd is not None and wd["lo"] > 0.08 and wd["hi"] < 0.17 and ea[1] - sa[0] < 0 < eb[0] - sb[1],
          "0.08 < L dDelta/dL < 0.17 on [85.2,87.1], Delta(86.133) < %.1e < 0 < %.1e < Delta(86.140)" % (ea[1] - sa[0], eb[0] - sb[1]))
    lm = limit_constant(); ps = psi_ok(); tm = tail_margin(L3)
    claim(5, lm[0] > 0.19555 and lm[1] < 0.19556 and ps > 0.05 and tm > 0.1, "tail constants of Lemma 9: Delta > 0.1 for all L >= 30000 (margin %.4f, supersolution slack %.3f)" % (tm, ps))
    # negative controls and an interpolation test
    g = C.lengths(86.0)[2]; bad = []
    bad.append(C.side(86.0, g[1]*(1 + 1e-6), +1)); bad.append(C.side(86.0, g[0]*(1 - 1e-6), -1))       # wrong side of gamma
    r = cell(C, 86.0, 88.0, 9); bad.append(r["hi"] < 0 or r["lo"] > 0)                                   # no sign on a cell with the root
    G = Fit(os.path.join(HERE, "kernel_fit.json")); G.c = G.c.copy(); G.c[0, G.J//2] *= 1 + 1e-5; bad.append(certify_kernels(G)["eps"] < 7.6e-9)     # wrong coefficient
    bad.append(math.isfinite(feshbach(86.0, *g, 0.3, 0.75))); bad.append(tail_margin(3000.0) > 0)        # radius too large, tail too early
    rng = np.random.default_rng(7); inside = True
    for q in [r1[3], r1[-1], r2[0], r2[40], r2[-1]]:
        for L in rng.uniform(q["a"], q["b"], 3): s, e, _ = C.lengths(float(L)); inside &= q["lo"] <= e[1] - s[0] and e[0] - s[1] <= q["hi"]
    claim(6, not any(bad) and inside, "six negative controls rejected, direct enclosures at 15 random lengths lie in the cell bounds")
    print("The PASS lines test the numerical hypotheses of proof.md. The lemmas themselves are proved there.")
    if "--dump" in sys.argv:
        num = lambda r: {k: (float(v) if not isinstance(v, int) else v) for k, v in r.items()}
        json.dump({"steps": st, "cells_minus": [num(r) for r in r1], "window": num(wd), "cells_plus": [num(r) for r in r2]}, open(os.path.join(HERE, "runs", "ranges.json"), "w"))
    print("ALL PASS" if allok else "SOME CLAIM FAILED"); return 0 if allok else 1
if __name__ == "__main__":
    sys.exit(main())
