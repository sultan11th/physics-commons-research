#!/usr/bin/env python3
"""Checks for: weak contracted Bianchi identity of static Einstein-BLTP point charges.
Units c = kappa = 1, g = G Q^2 kappa^2/c^4, h = kappa G |M_bare|/c^2.
Exact parts use sympy and fractions. The numerical parts are floating-point tests of the
theorems on solutions computed by a method (Picard iteration plus finite differences) that
does not use the predicted limits. Run: python3 -I verify.py"""
import sys, time
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
from scipy.linalg import solve_banded

FAIL = []
def sub(ok, text):
    print("   [%s] %s" % ("ok" if ok else "BAD", text)); return bool(ok)
def claim(n, oks, text):
    good = all(oks); print("CLAIM %d: %s  %s\n" % (n, "PASS" if good else "FAIL", text), flush=True)
    if not good: FAIL.append(n)

# ------------------------------------------------------------------ claim 1: exact identities
def claim1():
    t, r, th, ph, g = sp.symbols('t r theta phi g', positive=True)
    al, be, ch = [sp.Function(n)(r) for n in ('alpha', 'beta', 'chi')]
    co = [t, r, th, ph]
    G = sp.diag(-sp.exp(2*al)/be, be, r**2, r**2*sp.sin(th)**2); Gi = G.inv()
    Gam = [[[sp.simplify(sum(Gi[a, d]*(sp.diff(G[d, b], co[c]) + sp.diff(G[d, c], co[b]) - sp.diff(G[b, c], co[d]))
            for d in range(4))/2) for c in range(4)] for b in range(4)] for a in range(4)]
    def ric(b, c):
        return sum(sp.diff(Gam[a][b][c], co[a]) - sp.diff(Gam[a][b][a], co[c])
                   + sum(Gam[a][a][d]*Gam[d][b][c] - Gam[a][c][d]*Gam[d][b][a] for d in range(4)) for a in range(4))
    R = sp.Matrix(4, 4, lambda b, c: sp.simplify(ric(b, c)))
    Rs = sp.simplify(sum(Gi[a, a]*R[a, a] for a in range(4)))
    E = sp.Matrix(4, 4, lambda a, b: sp.simplify(Gi[a, a]*R[a, b] - (Rs/2 if a == b else 0)))
    c1 = sp.diff(ch, r)
    da = -g*c1**2/r**3
    db = be*(1-be)/r + g*(be**2*(1-ch**2) - be*c1**2)/r**3
    # (e^a chi'/(r^2 b))' = chi e^a/r^2 solved for chi''
    ddc = be*ch - c1*(da - 2/r - db/be)
    def red(e):
        for _ in range(3):
            e = e.subs(sp.diff(al, r, 2), sp.diff(da, r)).subs(sp.diff(be, r, 2), sp.diff(db, r))
            e = e.subs(sp.diff(ch, r, 2), ddc).subs(sp.diff(al, r), da).subs(sp.diff(be, r), db)
        return sp.simplify(e)
    ok = []
    ok.append(sub(all(E[a, b] == 0 for a in range(4) for b in range(4) if a != b), "Einstein tensor is diagonal"))
    A, B = (1-ch**2)/r**4, c1**2/(be*r**4)
    ok.append(sub(red(E[1, 1] + g*(A+B)) == 0, "G^r_r = -g[(1-chi^2)+chi'^2/beta]/r^4"))
    ok.append(sub(red(E[0, 0] + g*(A-B)) == 0, "G^t_t = -g[(1-chi^2)-chi'^2/beta]/r^4"))
    ok.append(sub(red(E[2, 2] - g*(A-B)) == 0 and red(E[3, 3] - g*(A-B)) == 0, "G^theta_theta = G^phi_phi = +g[(1-chi^2)-chi'^2/beta]/r^4"))
    ok.append(sub(sp.simplify(ddc - ((3-be)*c1/r + be*ch + g*be*(1-ch**2)*c1/r**3)) == 0, "expanded chi equation"))
    X = [sp.Function('X%d' % i)(*co) for i in range(4)]
    w = sp.exp(al)*r**2*sp.sin(th)
    lhs = w*sum(E[m, m]*(sp.diff(X[m], co[m]) + sum(Gam[m][m][l]*X[l] for l in range(4))) for m in range(4))
    rhs = sum(sp.diff(w*E[m, m]*X[m], co[m]) for m in range(4))
    ok.append(sub(sp.simplify(sp.expand(lhs-rhs)) == 0, "density of G^mu_nu nabla_mu X^nu is a divergence, for arbitrary alpha, beta, X"))
    ok.append(sub(red(E[1, 1] + g*(A-B)) != 0, "negative control: wrong sign of chi'^2 in G^r_r is rejected"))
    claim(1, ok, "Einstein tensor of the reduced system and the divergence identity (exact)")

# ------------------------------------------------------------------ solver
class Sol: pass
def solve(g, h, n=24000, rmin=1e-13, rmax=45.0, tol=5e-11):
    """1-chi = eta solves d/dtau(e^a eta_tau/(r^3 b)) = -(e^a/r)(1-eta), tau = ln r (linear for given a, b).
    alpha and m are then updated by quadrature. No asymptotic information is used.
    The condition eta(rmin)=0 leaves an error of relative size rmin/r, so rmin is far below the radii that are read.
    The stopping value lies just above the rounding floor (about 2e-11) of the iteration."""
    tau = np.linspace(np.log(rmin), np.log(rmax), n+1); d = tau[1]-tau[0]; r = np.exp(tau); rh = np.exp(tau[:-1]+d/2)
    al = np.zeros(n+1); be = r/(r+2*h)
    old = None
    for it in range(400):
        kh = np.exp((al[1:]+al[:-1])/2)/(rh**3*np.sqrt(be[1:]*be[:-1]))/d**2
        q = np.exp(al)/r
        ab = np.zeros((3, n+1)); rhs = np.zeros(n+1)
        sc = 1/(kh[1:]+kh[:-1])
        ab[1, 1:-1] = -(1 + q[1:-1]*sc); ab[0, 2:] = kh[1:]*sc; ab[2, :-2] = kh[:-1]*sc
        rhs[1:-1] = -q[1:-1]*sc
        ab[1, 0] = 1; rhs[0] = 0; ab[1, -1] = 1; rhs[-1] = 1
        eta = solve_banded((1, 1), ab, rhs)
        et = np.gradient(eta, d, edge_order=2)            # eta_tau = -r chi'
        V = et/r**2; D = eta/r**2
        f = 0.5*g*((2-eta)*D - V**2/be)                   # m'
        m = -h + f[0]*r[0] + np.concatenate([[0], np.cumsum(d*(f[1:]*r[1:]+f[:-1]*r[:-1])/2)])
        gv = g*V**2
        an = np.concatenate([np.cumsum((d*(gv[1:]+gv[:-1])/2)[::-1])[::-1], [0]])
        bn = 1/(1-2*m/r)
        if np.any(bn <= 0): raise RuntimeError("beta not positive")
        dif = max(np.max(np.abs(an-al)), np.max(np.abs(bn/be-1)))
        s = 1.0 if g < 0.2 else 0.5
        al = al+s*(an-al); be = 1/(1/be+s*(1/bn-1/be))
        if dif < tol: break
    S = Sol(); S.g, S.h, S.it, S.dif = g, h, it, dif
    S.r, S.tau, S.d, S.al, S.be, S.V, S.D, S.eta = r, tau, d, al, be, V, D, eta
    S.chi = 1-eta; S.u = V/be
    A = (2-eta)*D; B = V**2/be
    S.Err, S.Ett, S.Eth = -g*(A+B), -g*(A-B), g*(A-B)     # r^2 G
    S.F = np.exp(al)*S.Err
    S.rbp = be*(1-be) + g*be**2*A - g*be*V**2             # r beta'
    lr = np.sqrt(be); I = np.concatenate([[0], np.cumsum(d*(lr[1:]+lr[:-1])/2)])
    S.rho = np.exp(I-I[-1])*r[-1]                          # d rho/rho = sqrt(beta) dr/r
    return S
def at(S, f, r0): return float(np.interp(np.log(r0), S.tau, f))

# ------------------------------------------------------------------ test fields, pairing by Christoffel symbols
GL = np.polynomial.legendre.leggauss(12)
TT = np.linspace(-1, 1, 81)[1:-1]
def cut(s, R):
    x = np.minimum((s/R)**2, 1-1e-12); c = np.where(s < R, np.exp(1-1/(1-x)), 0.0)
    return c, np.where(s < R, c*(-1/(1-x)**2)*2*s/R**2, 0.0)
def pairing(S, kind, chart, p, R=3.0, r_lo=1e-7):
    """Return r, cumulative integral over {r > eps}, the same for |density|, and the flux Phi(eps).
    kind 'E': X^s = T(a0 + a1 mu + a2 s mu^2) C(s), X^t = T2 b0 mu C, X^S = T e1 grad_S mu C.
    kind 'C': Cartesian field with constant vector (0,0,p0) plus p1*y plus p2*|y|^2 e_z, times T C(|y|)."""
    i0 = np.searchsorted(S.r, r_lo); sl = slice(i0, None); r = S.r[sl]
    ea = np.exp(S.al[sl]); be = S.be[sl]; bpb = S.rbp[sl]/be/r; app = -S.g*S.V[sl]**2/r
    nu1 = app - bpb/2
    if chart == 'r': s, sp_, spp = r, np.ones_like(r), np.zeros_like(r)
    else:
        s = S.rho[sl]; sp_ = s*np.sqrt(be)/r                # ds/dr
        spp = sp_*(sp_/s - 1/r + bpb/2)
    C, Cs = cut(s, R); T = np.exp(-1/(1-TT**2)); dt = TT[1]-TT[0]; T1 = T*(-2*TT/(1-TT**2)**2)
    mu, wm = GL; tot = np.zeros_like(r); absl = np.zeros_like(r); fl = np.zeros_like(r)
    for tt, tp in zip(T, T1):
        for m, w in zip(mu, wm):
            if kind == 'E':
                a0, a1, a2, b0, e1 = p; pol = a0+a1*m+a2*s*m*m
                Xs = tt*pol*C; Xs_s = tt*(a2*m*m*C + pol*Cs); Xt_t = tp*b0*m*C; dS = tt*e1*(-2*m)*C
            else:
                p0, p1, p2 = p; q = p0+p2*s*s
                Xs = tt*C*(q*m+p1*s); Xs_s = tt*(Cs*(q*m+p1*s) + C*(2*p2*s*m+p1)); Xt_t = 0.0
                dS = tt*C*q*(-2*m)/s
            Xr = Xs/sp_; Xr_r = Xs_s - Xs*spp/sp_**2
            dens = ea*(S.Ett[sl]*(Xt_t+nu1*Xr) + S.Err[sl]*(Xr_r+0.5*bpb*Xr) + S.Eth[sl]*(dS+2*Xr/r))
            W = 2*np.pi*w*dt
            tot += W*dens; absl += W*np.abs(dens); fl += W*S.F[sl]*Xr
    def cum(f):
        y = f*r; c = S.d*(y[1:]+y[:-1])/2
        return np.concatenate([np.cumsum(c[::-1])[::-1], [0]])
    return r, cum(tot), cum(absl), fl
def val(r, f, x): return float(np.interp(np.log(x), np.log(r), f))

def delta_of(g):
    lo, hi = 0.0, 1.0
    for _ in range(200):
        x = (lo+hi)/2
        if x*(1+x)**2/(1+x*x)**2 < g: lo = x
        else: hi = x
    return lo

# ------------------------------------------------------------------ claim 2: negative bare mass
def claim2():
    ok = []; fld = (0.7, -0.4, 0.9, 0.5, 0.8)
    for g, h in ((1e-4, 0.3), (0.1, 0.05), (0.1, 1.0), (0.5, 0.5), (2.0, 1.0)):
        S = solve(g, h); r = S.r; k = r < 1
        i1 = np.searchsorted(r, 1.0); C0 = S.V[i1]*r[i1]/S.be[i1]
        l1 = np.all(S.u[k] <= (1+C0*r[k])*(1+1e-5)); x = 1e-5
        ratio = at(S, S.F, x)/x/(-5*g/(6*h)*np.exp(S.al[0]))
        Fp = np.abs(np.gradient(S.F, S.d)/r)[(r > 1e-7) & k].max()/g
        good = S.dif < 5e-11 and l1 and abs(ratio-1) < 2e-3 and Fp < 50/min(h, 1)
        txt = ""
        for kind, ch, p in (('E', 'r', fld), ('E', 'rho', fld), ('C', 'r', (0.6, 0.3, -0.5))):
            if ch == 'rho':   # excision radius rho_0 > 0: use s = rho - rho_0
                S2 = S.rho; rho0 = S2[0]; S.rho = S2
                rr, I, A, P = pairing_shift(S, p, rho0)
            else: rr, I, A, P = pairing(S, kind, ch, p)
            sc = val(rr, A, 1e-7)
            good &= abs(val(rr, I, 1e-7))/sc < 1e-4 and abs(val(rr, P, 1e-7))/sc < 1e-5 and (sc-val(rr, A, 1e-5))/sc < 1e-3
            txt += " %.0e" % (abs(val(rr, I, 1e-7))/sc)
        ok.append(sub(good, "g=%g h=%g: u<=1+C0 r, F/(r F_pred)=%.6f, sup|F'|/g=%.2f, |integral|/integral|.| for E_r, E_rho, C_r:%s" % (g, h, ratio, Fp, txt)))
    claim(2, ok, "negative bare mass: integrable, flux tends to 0, integral 0 (proof in proof.md, tests on solutions)")
def pairing_shift(S, p, rho0):
    keep = S.rho; r = S.r
    # rho - rho0 computed by quadrature to avoid cancellation, with the innermost piece rho0*2*sqrt(beta)
    y = keep*np.sqrt(S.be); c = S.d*(y[1:]+y[:-1])/2
    s = 2*rho0*np.sqrt(S.be[0]) + np.concatenate([[0], np.cumsum(c)])
    i0 = np.searchsorted(r, 1e-7); sl = slice(i0, None)
    ea = np.exp(S.al[sl]); be = S.be[sl]; rr = r[sl]; bpb = S.rbp[sl]/be/rr; nu1 = -S.g*S.V[sl]**2/rr - bpb/2
    s = s[sl]; sp_ = keep[sl]*np.sqrt(be)/rr; spp = sp_*(sp_/keep[sl] - 1/rr + bpb/2)
    C, Cs = cut(s, 3.0); T = np.exp(-1/(1-TT**2)); dt = TT[1]-TT[0]; T1 = T*(-2*TT/(1-TT**2)**2)
    tot = 0*rr; ab = 0*rr; fl = 0*rr; a0, a1, a2, b0, e1 = p
    for tt, tp in zip(T, T1):
        for m, w in zip(*GL):
            pol = a0+a1*m+a2*s*m*m; Xs = tt*pol*C; Xs_s = tt*(a2*m*m*C+pol*Cs)
            Xr = Xs/sp_; Xr_r = Xs_s - Xs*spp/sp_**2
            dens = ea*(S.Ett[sl]*(tp*b0*m*C+nu1*Xr)+S.Err[sl]*(Xr_r+0.5*bpb*Xr)+S.Eth[sl]*(-2*m*tt*e1*C+2*Xr/rr))
            W = 2*np.pi*w*dt; tot += W*dens; ab += W*np.abs(dens); fl += W*S.F[sl]*Xr
    def cum(f):
        y = f*rr; c = S.d*(y[1:]+y[:-1])/2
        return np.concatenate([np.cumsum(c[::-1])[::-1], [0]])
    return rr, cum(tot), cum(ab), fl

# ------------------------------------------------------------------ claims 3 to 5: zero bare mass
def claim3():
    ok = []
    for g in (1e-4, 0.02, 0.1, 0.3, 0.6):
        S = solve(g, 0.0); r = S.r; k = (r > 1e-7) & (r < 1)
        r2 = 0.5; j = np.searchsorted(r, r2); kk = (r > 1e-7) & (r < r2)
        M = S.V[r <= r[j]].max()*(1+1e-6); e = 1+g*M*M
        low = S.chi[j]/e*(1-(r[kk]/r[j])**e)
        lb = np.all(S.u[kk] >= low*(1-1e-5))
        # isotropic radius: int(sqrt b-1)dt/t >= (1/2) int A dt/t, with int A dt/t rewritten through u, V, D (A = 1-1/beta)
        i = np.searchsorted(r, 1e-7); A = 1-1/S.be
        def I(f):
            y = f[i:j+1]; c = S.d*(y[1:]+y[:-1])/2
            return np.concatenate([np.cumsum(c[::-1])[::-1], [0]])
        lhs = I(np.sqrt(S.be)-1); jump = lambda f: f[j]-f[i:j+1]
        rhs = 0.5*(g*I(S.V*(1-S.u)) - g*jump(S.D) - g*I(r**2*S.D**2) - jump(A))
        Fr = S.F*r/(S.rho*np.sqrt(S.be)); R1, R2, R3 = [at(S, Fr, x) for x in (1e-2, 1e-4, 1e-6)]
        lb = lb and np.all(lhs >= rhs-1e-7) and R3 < R2 < R1 < 0
        B = S.be[k].max(); F1, F2, F3 = [at(S, S.F, x) for x in (1e-2, 1e-4, 1e-6)]
        good = S.dif < 5e-11 and lb and F3 < F2 < F1 < 0 and at(S, S.al, 1e-6) > at(S, S.al, 1e-4) > 0
        ok.append(sub(good, "g=%g: sup beta=%.4f, bounds on u and rho hold, F(1e-2,1e-4,1e-6) = %.6g %.6g %.6g, F_rho = %.6g %.6g %.6g" % (g, B, F1, F2, F3, R1, R2, R3)))
    claim(3, ok, "zero bare mass, beta bounded, any g>0: V>=c>0, exp(alpha) and |flux| unbounded in r and in rho (proof in proof.md, tests here)")

def claim4():
    ok = []; g1 = Fr(1, 7); k = Fr(1209, 1000)
    # y_* >= (1+sqrt(1-4g))/2 and k >= 1/y_*: need y0 = 1/k with y0 (1-y0) >= 1/7 and y0 > 1/2
    y0 = 1/k; ok.append(sub(y0 > Fr(1, 2) and y0*(1-y0) >= g1, "exact: 1/k > 1/2 and (1/k)(1-1/k) >= 1/7 for k = 1.209"))
    c1, c2 = g1*(2*k**2+3*k), g1*(2*k**3+2*k**2)
    ok.append(sub(max(c1, c2) < Fr(656, 700) < 1 and k*k/7 < Fr(21, 100), "exact: contraction factors %.4f, %.4f < 6.56/7, and k^2/7 < 0.21" % (c1, c2)))
    ok.append(sub(Fr(3, 20)*(2*Fr(1226, 1000)**2+3*Fr(1226, 1000)) >= 1, "negative control: the same bound does not close at g = 0.15"))
    d = sp.symbols('d', positive=True); b = 1+d**2; x = (1+d**2)/(1+d); G = d/x**2; u = 1/(1+d)
    ok.append(sub(all(sp.simplify(e) == 0 for e in (x-u*b, 1/b-(1-G*x+G*u*x), (2-b)*x-b+G*b*x**2, b*(1-b)+G*b**2*x-G*b*x**2)),
                  "exact: b=1+d^2, x=(1+d^2)/(1+d), g=d(1+d)^2/(1+d^2)^2 solves the limit equations"))
    ok.append(sub(sp.simplify(sp.diff(G, d)*d*(1+d)*(1+d**2)/G-(1-d)*(1+4*d+d**2)) == 0, "exact: g is increasing in d on (0,1), so d is unique there"))
    ok.append(sub(sp.simplify(1/(1+d)-(1-G*x+G*u*x)) != 0, "negative control: b=1+d is rejected"))
    # Amorim's h=0 constants: g0=2e-4, w1=24.3, so |1/beta-1| <= g w1 <= 1/2
    ok.append(sub(Fr(2, 10000)*Fr(243, 10) < Fr(1, 2) and Fr(2, 10000) < g1, "Amorim's h=0 constants give |1/beta-1| <= 0.00486 and g < 1/7"))
    # Amorim's thesis (2021), (1.5.22): X = (1-eps Y^2)/(1+eps Y), eps^2 Y^4 + eps Y^3 + Y + 1 = 0, exponent eps Y^2. Same values with eps = g, Y = -x
    thesis = lambda Y: (sp.simplify(G**2*Y**4+G*Y**3+Y+1) == 0, sp.simplify((1-G*Y**2)/(1+G*Y)-b) == 0, sp.simplify(G*Y**2-d) == 0)
    ok.append(sub(all(thesis(-x)) and sp.simplify(G*(x+x**2/b)-d*(2+d)/b) == 0, "exact: these are the critical point and the exponent in (1.5.22), (1.5.172) of Amorim's thesis"))
    ok.append(sub(not any(thesis(-x/(1+d))), "negative control: another Y is rejected"))
    for g in (1e-4, 1.9e-4, 0.02, 0.07, 1/7):
        S = solve(g, 0.0); dl = delta_of(g); b0 = 1+dl**2; x0 = b0/(1+dl); r0 = 1e-6
        e = [abs(at(S, S.V, r0)-x0), abs(2*at(S, S.D, r0)-x0), abs(at(S, S.be, r0)-b0), abs(g*at(S, S.V, r0)**2/dl-1),
             abs(at(S, S.Err, r0)/(-dl*(2+dl)/b0)-1), abs(at(S, S.Eth, r0)-dl**2/b0)]
        ok.append(sub(max(e) < 2e-5 and S.dif < 5e-11, "g=%.5g: delta=%.8f b=%.8f, errors at r=1e-6 below %.1e" % (g, dl, b0, max(e))))
    claim(4, ok, "zero bare mass, g<=1/7, beta<=2 near 0: convergence with closed-form limits")

def claim5():
    ok = []; d, s = sp.symbols('d s', positive=True); b = s**2
    Hr = d**2*(2+d)/b - 2*d**2/b
    Hrho = d*(2+d)*(d+s-1)/(b*s) - 2*d**2/b
    ok.append(sub(sp.simplify(Hr-d**3/b) == 0, "exact: limit of r exp(-alpha) H_r is delta^3/b > 0"))
    dif = sp.expand(sp.simplify((Hrho-d*(d**2+(s-1)*(2-d))/s**3)*s**3/d))
    ok.append(sub(dif == 0, "exact: limit of rho exp(-alpha) H_rho is delta[delta^2+(sqrt b-1)(2-delta)]/b^(3/2) > 0"))
    S = solve(0.1, 0.0); dl = delta_of(0.1); bb = 1+dl**2
    dr = dl; drho = dl+np.sqrt(bb)-1
    for ch, dd in (('r', dr), ('rho', drho)):
        r, I, A, P = pairing(S, 'E', ch, (0.7, -0.4, 0.9, 0.5, 0.8))
        bal = max(abs(val(r, I, x)+val(r, P, x))/abs(val(r, P, x)) for x in (1e-2, 1e-4, 1e-6))
        sl = -np.log(val(r, P, 1e-6)/val(r, P, 1e-5))/np.log(0.1)
        ok.append(sub(bal < 1e-4 and abs(sl-dd) < 1e-3, "E_%s, mean of X^s at center not 0: integral = -flux to %.0e, flux exponent %.5f, predicted %.5f" % (ch, bal, sl, dd)))
        r, I, A, P = pairing(S, 'E', ch, (0.0, 1.0, 0.9, 0.5, 0.8))
        gr = (val(r, A, 1e-6)-val(r, A, 1e-5))/(val(r, A, 1e-5)-val(r, A, 1e-4)); sc = val(r, A, 1e-2)
        ok.append(sub(abs(val(r, I, 1e-6))/sc < 1e-4 and gr > 1, "E_%s, zero mean but nonzero: integral over r>1e-6 is %.0e of scale, integral of |.| grows per decade by factor %.4f" % (ch, abs(val(r, I, 1e-6))/sc, gr)))
        r, I, A, P = pairing(S, 'E', ch, (0.0, 0.0, 0.9, 0.5, 0.8))
        gr = (val(r, A, 1e-6)-val(r, A, 1e-5))/(val(r, A, 1e-5)-val(r, A, 1e-4)); sc = val(r, A, 1e-6)
        ok.append(sub(abs(val(r, I, 1e-6))/sc < 1e-4 and gr < 0.2, "E_%s, X^s=0 at center: integral %.0e of scale, |.| increments shrink by %.4f per decade" % (ch, abs(val(r, I, 1e-6))/sc, gr)))
        r, I, A, P = pairing(S, 'C', ch, (0.6, 0.3, -0.5))
        gr = (val(r, A, 1e-6)-val(r, A, 1e-5))/(val(r, A, 1e-5)-val(r, A, 1e-4)); sc = val(r, A, 1e-2)
        ok.append(sub(abs(val(r, I, 1e-6))/sc < 1e-4 and abs(val(r, P, 1e-6))/sc < 1e-4 and gr > 1, "C_%s, nonzero at center: flux %.0e, integral %.0e of scale, |.| increments grow by %.4f per decade" % (ch, abs(val(r, P, 1e-6))/sc, abs(val(r, I, 1e-6))/sc, gr)))
        r, I, A, P = pairing(S, 'C', ch, (0.0, 0.3, -0.5))
        gr = (val(r, A, 1e-6)-val(r, A, 1e-5))/(val(r, A, 1e-5)-val(r, A, 1e-4)); sc = val(r, A, 1e-6)
        ok.append(sub(abs(val(r, I, 1e-6))/sc < 1e-4 and gr < 0.2, "C_%s, zero at center: integral %.0e of scale, |.| increments shrink by %.4f per decade" % (ch, abs(val(r, I, 1e-6))/sc, gr)))
    claim(5, ok, "zero bare mass: exact class of test fields for excision and Cartesian smoothness")

if __name__ == "__main__":
    print("python %s numpy %s sympy %s" % (sys.version.split()[0], np.__version__, sp.__version__))
    claim1(); claim2(); claim3(); claim4(); claim5()
    print("ALL CLAIMS PASS" if not FAIL else "FAILED: %s" % FAIL)
    sys.exit(1 if FAIL else 0)
