#!/usr/bin/env python3
"""Checker for the smeared supergluon kernels of arXiv:2606.09980, Eqs. (65), (67), (72), (94)-(96).
Run: python3 -I verify.py   (needs sympy, numpy, mpmath; reads certificate.json next to this file)
All identities used in the proof are checked in exact arithmetic. Floating point is used only for a
cross-check in claim 2 and the illustrations in claim 5, never for a step of the proof."""
import json, os, sys
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
CERT = json.load(open(os.path.join(HERE, "certificate.json")))
R = sp.Rational
x, u, mu, N, P, o, w = sp.symbols("x u mu N P o w")
A, B, C, D = sp.symbols("A B C D")
NAMES = ("D", "E", "F", "G", "Y00", "gluon")
zero = lambda e: sp.simplify(sp.together(e)) == 0

# ---------- kernels exactly as printed (m stands for m^2, o for the forward value of P_J) ----------
def printed(m, u, P, o):
    q, r, d, h = m + u, m - u, m*m - u*u, 2*m + u
    return {
     "D": [-m*o/(496*r), m*o/(240*r), h*P/(3*q) - 2*m*(78*m - 77*u)*o/(465*d), (h*P/q - m*o/q)/6, 0*o, (h*P/q + m*o/q)/2],
     "E": [0*o, (P - u*o/r)/15, ((9*m - u)*P/q + u*(11*m - 9*u)*o/d)/15, -2*(m*P + u*o)/(3*q), (P - u*o/r)/15, -(P - u*o/r)/15],
     "F": [0*o, (h*P/q + u*o/q)/15, -(h*P/q + u*(11*m + 9*u)*o/d)/15, 2*u*o/(3*r), -(h*P/q - u*o/q)/15, (h*P/q - u*o/q)/15],
     "G": [(m*P + u*o)/(496*q), -(m*P + u*o)/(240*q), ((156*m + 155*u)*P/q - 2*u*(77*m + 78*u)*o/d)/465, (P - u*o/r)/6, 0*o, -(P - u*o/r)/2],
     "Y00": [c*o for c in (0, 1, -11, 10, -3, 3)],
     "gluon": [c*m*P/15 for c in (0, 1, -11, 10, 1, -1)]}

# ---------- channel map, Eqs. (48)-(49), and its inverse rows ----------
def channels(su, st, tu, su2, st2, tu2, N):
    S2 = st2 + su2
    return [(N-1)*(st+su)/2 + tu/2 + N*(N-1)*tu2/2 + S2, (N-2)*(st+su)/4 + tu/2 + S2, tu/2 + S2, -tu + S2,
            (N-2)*(su-st)/4 + st2 - su2, st2 - su2]
def inverse_rows(N):
    s, r = sp.symbols("a1:7"), sp.symbols("r1:7")
    sol = sp.solve([a - b for a, b in zip(channels(*s, N), r)], s, dict=True)[0]
    return [sp.Matrix([sp.factor(sp.expand(sol[q]).coeff(z)) for z in r]) for q in s]
def structural(rows, P):          # units m^2=1, u=-x
    A1, C1, B1, A2, C2, B2 = rows
    return {"D": (2-x)/(1-x)*P*C2 - A2/(1-x) - B2/(1+x),
            "E": P*A1 + P/(1-x)*B1 + x/(1+x)*A1 - x/(1-x)*B1,
            "F": (2-x)/(1-x)*P*C1 - x/(1-x)*A1 + x/(1+x)*B1,
            "G": P*A2 + P/(1-x)*B2 + x/(1+x)*A2 - x/(1-x)*B2,
            "Y00": 15*(2*C1 - A1 - B1), "gluon": P*(A1 - B1)}

# ---------- amplitude family ----------
def residues(A, B, C, D, u):      # residues at s=mu of M(s,u), M(s,t), M(t,u) for both traces
    a, b = 1/(mu-u), 1/(2*mu+u)   # 1/(mu-u) and 1/(mu-t) at s=mu
    return (B*a + C*b, B*b + C*a, C*(a+b)), (A*a + D*b, A*b + D*a, D*(a+b))
def average(entries_PJ, dens_u, dens_0):
    """sum over channels and spins: P_J -> residue function at u, constants -> its value at u=0 (P_J(1)=1)"""
    return sp.together(sum(sp.sympify(e).subs({P: dens_u[i], o: dens_0[i]}, simultaneous=True) for i, e in enumerate(entries_PJ))/mu)
def dens(par, u, N):
    r1, r2 = residues(*par, u)
    return channels(*r1, *r2, N)

def up(v, digits=4):      # decimal string >= v, for upper bounds
    d = Decimal(str(v)); return "%.3e" % d.quantize(Decimal(1).scaleb(d.adjusted() - digits + 1), rounding=ROUND_CEILING)
def down(v, digits=4):    # decimal string <= v, for lower bounds
    d = Decimal(str(v)); return "%.3e" % d.quantize(Decimal(1).scaleb(d.adjusted() - digits + 1), rounding=ROUND_FLOOR)

def claim1():
    rows = [v.subs(N, 32) for v in inverse_rows(N)]
    st, pr = structural(rows, P), printed(sp.Integer(1), -x, P, sp.Integer(1))
    ok = all(zero(a-b) for k in NAMES for a, b in zip(st[k], pr[k]))
    A1, C1, B1, A2, C2, B2 = rows
    ok &= [sum(v) for v in rows] == [0, 0, 0, 0, 1, 0]
    ok &= sp.Matrix.hstack(A1, B1, C1, A2, B2).rank() == 5
    # forward parts (P_J -> 0) of the printed kernels are traceless as rational functions of x
    fwd = {k: [sp.sympify(e).subs(P, 0) for e in pr[k]] for k in NAMES}
    ok &= all(zero(sum(fwd[k])) for k in NAMES)
    # moments: vanishing of the A1,B1 (A2,B2) coefficients at order n forces e_n=-(-1)^n phi_n, d_n=-(-1)^n g_n
    co = lambda f, n: sp.series(f, x, 0, n+1).removeO().coeff(x, n)
    e, f, d, g = sp.symbols("e f d g")
    for n in range(1, 13):
        s = (-1)**n
        eqs = [co(x/(1+x), n)*e - co(x/(1-x), n)*f, -co(x/(1-x), n)*e + co(x/(1+x), n)*f]
        ok &= sp.solve(eqs, [e, f], dict=True) == [{e: -s*f}]
        eqs = [-co(1/(1-x), n)*d + co(x/(1+x), n)*g, -co(1/(1+x), n)*d - co(x/(1-x), n)*g]
        ok &= sp.solve(eqs, [d, g], dict=True) == [{d: -s*g}]
    # the same relations read off directly from the six printed diagonal entries with P_J -> 0
    for n in range(1, 9):
        tot = [e*co(fwd["E"][i], n) + f*co(fwd["F"][i], n) + d*co(fwd["D"][i], n) + g*co(fwd["G"][i], n) for i in range(6)]
        s = (-1)**n
        ok &= sp.solve(tot, [e, d], dict=True) == [{e: -s*f, d: -s*g}]
    # atoms at p=0: e0=15y, f0=-15y, g0=0 cancel the constant null kernel exactly
    at0 = printed(sp.Integer(1), sp.Integer(0), sp.Integer(1), sp.Integer(1))
    ok &= all(15*a - 15*b + c == 0 for a, b, c in zip(at0["E"], at0["F"], at0["Y00"]))
    # negative controls: a sign error in D_11, and the unimproved kernel whose matrix C2 has trace 1
    bad = list(pr["D"]); bad[0] = -bad[0]
    ctrl = not zero(sum(sp.sympify(z).subs(P, 0) for z in bad)) and sum(C2) == 1 and all(z >= 0 for z in C2)
    return ok and ctrl, "printed kernels = structural form, all J->infinity limits traceless, moment relations n<=12 (n<=8 also from the printed entries), controls rejected"

def expansions(nmax, dim):
    """z^n = sum_J a[n][J] P_J(z), from z P_J = ((J+dim-3) P_{J+1} + J P_{J-1})/(2J+dim-3)"""
    a = [{0: Fr(1)}]
    for n in range(nmax):
        new = {}
        for J, c in a[-1].items():
            den = 2*J + dim - 3
            new[J+1] = new.get(J+1, 0) + c*Fr(J+dim-3, den)
            if J: new[J-1] = new.get(J-1, 0) + c*Fr(J, den)
        a.append(new)
    return a
def PJ_exact(J, dim):
    z = sp.symbols("z"); a = R(dim-3)
    return z, sp.expand(sum(sp.rf(-J, k)*sp.rf(J+dim-3, k)/(sp.rf(R(dim-2, 2), k)*sp.factorial(k))*((1-z)/2)**k for k in range(J+1)))

def claim2():
    p = tuple(sp.Integer(CERT["obstruction"][k]) for k in "ABCD")
    du, d0 = dens(p, u, 32), dens(p, sp.Integer(0), 32)
    pr = printed(mu, u, P, o)
    av = {k: average(pr[k], du, d0) for k in NAMES}
    ok = all(zero(av[k]) for k in ("D", "E", "F", "Y00", "gluon")) and zero(av["G"] - 2/mu**2)
    S, T = 1/(mu-u) + 1/(2*mu+u), 1/(mu-u) - 1/(2*mu+u)
    ok &= all(zero(du[i] - c*S) for i, c in enumerate((497, 1, 1, 1))) and all(zero(du[i] - T) for i in (4, 5))
    z = sp.symbols("z")   # u = mu(z-1)/2
    ok &= zero(S.subs(u, mu*(z-1)/2) - 2/mu*(1/(3-z) + 1/(3+z))) and zero(T.subs(u, mu*(z-1)/2) - 2/mu*(1/(3-z) - 1/(3+z)))
    a = expansions(40, 10)
    ok &= all(c >= 0 for r in a for c in r.values()) and all(a[J][J] > 0 for J in range(41)) and all(sum(r.values()) == 1 for r in a)
    ok &= all((J-n) % 2 == 0 for n, r in enumerate(a) for J, c in r.items() if c)
    for J in range(1, 9):   # the recurrence holds for the printed 2F1 normalisation
        z, p0 = PJ_exact(J-1, 10); _, p1 = PJ_exact(J, 10); _, p2 = PJ_exact(J+1, 10)
        ok &= sp.expand(z*p1*(2*J+7) - (J+7)*p2 - J*p0) == 0
    # independent check: sum the partial waves J<=40 numerically at mu=1 for several u
    cj = [sum(float(a[n].get(J, 0))*4/3.0**(n+1) for n in range(41)) for J in range(41)]
    for u0 in (-0.9, -0.5, -0.13):
        pj = gegen(list(range(41)), np.array([1+2*u0])); tot = dict.fromkeys(NAMES, 0.0)
        for J in range(41):
            e = printed(1.0, u0, float(pj[J][0]), 1.0)
            for k in NAMES:
                tot[k] += sum(cj[J]*c*e[k][i] for i, c in (enumerate((497, 1, 1, 1)) if J % 2 == 0 else ((4, 1), (5, 1))))
        ok &= abs(tot["G"] - 2) < 1e-9 and all(abs(tot[k]) < 1e-9 for k in NAMES if k != "G")
    # control: a wrong third-channel weight breaks the D rule
    wrong = list(du); wrong[2] = 2*wrong[2]
    w0 = list(d0); w0[2] = 2*w0[2]
    ctrl = not zero(average(pr["D"], wrong, w0))
    return ok and ctrl, "G=g_YM=g0(1)=0, g0(2)=2/mu^2, densities (497,1,1,1 | 1,1) times positive series, control rejected"

def null_on(rs, n, l, fam):
    """Eq. (71) with rows replaced by the residue functions of the amplitude; m^2=mu"""
    su, st, tu = rs; a = n-l; W = -mu-u
    if fam == "X": e = (su/(mu**(a+1)*u**l) - su/(u**a*mu**(l+1))) - (tu/(W**(a+1)*u**l) - tu/(u**a*W**(l+1)))
    else:          e = (tu/(mu**(a+1)*u**l) - st/(u**a*mu**(l+1))) - (su/(W**(a+1)*u**l) - st/(u**a*W**(l+1)))
    k = max(a, l)
    return sp.simplify(sp.diff(sp.cancel(sp.together(e*u**k)), u, k).subs(u, 0)/sp.factorial(k))

def claim3():
    ok, cnt = True, 0
    for n in range(0, 7):
        for l in range(0, n//2+1):
            for t in residues(A, B, C, D, u):
                for fam in "XY":
                    ok &= null_on(t, n, l, fam) == 0; cnt += 1
    # Eq. (71) reproduces the printed Eq. (72) up to the factor -15
    A1, C1, B1, A2, C2, B2 = [v.subs(N, 32) for v in inverse_rows(N)]
    ok &= list(-15*(B1 - C1 + A1 - C1)) == [0, 1, -11, 10, -3, 3]
    # channel 1, J=0: D gives -1/(496(1+x)), G gives 1/496, E, F, Y00 and the gluon kernel give 0
    pr = printed(sp.Integer(1), -x, sp.Integer(1), sp.Integer(1))
    ok &= zero(pr["D"][0] + 1/(496*(1+x))) and zero(pr["G"][0] - R(1, 496)) and all(pr[k][0] == 0 for k in ("E", "F", "Y00", "gluon"))
    # homogeneity of Eq. (71): the J=0 rows scale as mu^-n
    lam = sp.symbols("lam", positive=True)
    for n in range(1, 5):
        for l in range(0, n//2+1):
            for fam in "XY":
                q = sp.symbols("q1:4"); v = null_on(q, n, l, fam)*mu
                ok &= zero(v.subs(mu, lam*mu)*lam**n - v)
    # control: a non-crossing-symmetric residue set is not annihilated
    ctrl = null_on((1/(mu-u), 2/(2*mu+u), sp.Integer(0)), 0, 0, "Y") != 0
    return ok and ctrl, "%d null constraints (n<=6) vanish on the whole four-parameter family, Eq. (72) reproduced, control rejected" % cnt

def claim4():
    pr = printed(mu, u, P, o); par = (A, B, C, D)
    du, d0 = dens(par, u, 32), dens(par, sp.Integer(0), 32)
    av = {k: average(pr[k], du, d0) for k in NAMES}
    ok = zero(av["D"]) and zero(av["Y00"]) and zero(av["E"] - (B+2*C)/mu**2) and zero(av["F"] - (B+2*C)/mu**2) and zero(av["G"] - (A+2*D)/mu**2)
    S, T = 1/(mu-u) + 1/(2*mu+u), 1/(mu-u) - 1/(2*mu+u)
    c = [sp.expand(sp.simplify(du[i]/(S if i < 4 else T))) for i in range(6)]
    ok &= all(not z.has(u) and not z.has(mu) for z in c)
    val = []
    for ray in CERT["window_rays_ABCD"]:
        s = dict(zip(par, map(sp.Integer, ray))); r = [z.subs(s) for z in c]
        ok &= all(z >= 0 for z in r) and r[0] > 0
        val.append(((B+2*C).subs(s), (A+2*D).subs(s)))
    ok &= val == [(1, 0), (-4, 3), (0, 2)]
    # the gluon kernel averages to (B-C)/(mu-u) while g_YM=0: members with B != C violate the strict Regge condition
    ok &= zero(av["gluon"] - (B-C)/(mu-u))
    m = {k: R(v) for k, v in CERT["window_multipliers"].items()}
    ok &= all(v >= 0 for v in m.values())
    ok &= sp.expand(3*(B+2*C) + 4*(A+2*D) - m["channel_2"]*c[1] - m["channel_3"]*c[2] - m["channel_6"]*c[5]) == 0
    s = dict(zip(par, (1, 4, -5, 1))); ctrl = any(z.subs(s) < 0 for z in c)     # past the edge: a density turns negative
    return ok and ctrl, "rays give (g0(1),g0(2)) = (1,0),(-4,3),(0,2)/mu^2, so 0 <= gamma <= (3/4) delta, dual certificate exact, control rejected"

# ---------- floating point illustrations ----------
def gegen(Js, z):
    out, a, b = {}, np.ones_like(z), z.copy()
    for k in range(0, max(Js)+1):
        if k == 0: c = a
        elif k == 1: c = b
        else: a, b = b, ((2*k+5)*z*b - (k-1)*a)/(k+6); c = b
        if k in Js: out[k] = c
    return out
def smear(wts, y, m2, J, node, PJ):
    e = printed(m2, -node**2, PJ, np.ones_like(node))
    v = sum(np.array([np.sum(wts[k]*np.broadcast_to(z, node.shape)) for z in e[k]]) for k in "DEFG")
    return v + y*np.array([0, 1, -11, 10, -3, 3])

def claim5():
    ok = True
    # exact: for f>=0 and b>=0 the J->infinity singlet entry of D + aE + cF + bG is -(1/(1+x) + b x/(1-x))/496
    b_ = sp.symbols("b", positive=True); pr = printed(sp.Integer(1), -x, P, sp.Integer(1))
    lim = (pr["D"][0] + b_*pr["G"][0]).subs(P, 0)
    ok &= zero(lim + (1/(1+x) + b_*x/(1-x))/496) and pr["E"][0] == 0 and pr["F"][0] == 0
    # Eq. (74) smeared with f=p^(3/2), M=1: first even J with a negative singlet entry, two independent quadratures
    t, wt = np.polynomial.legendre.leggauss(1500); s = (t+1)/2; node = s**2; jac = wt/2*2*s   # p=s^2
    f = node**1.5*jac; msg = []
    Js = list(range(0, 401, 2))
    for m2 in (1.21, 4.0, 25.0):
        G = gegen(Js, 1-2*node**2/m2)
        v = [smear({"D": f, "E": f/2, "F": 0*f, "G": 1.5*f}, 0.0, m2, J, node, G[J])[0] for J in Js]
        J0 = next(J for J, z in zip(Js, v) if z < 0)
        mp.mp.dps = 30
        g = lambda p: p**mp.mpf(1.5)*(-1/(1+p*p/m2) + mp.mpf(1.5)*(mp.hyp2f1(-J0, J0+7, 4, p*p/m2) - p*p/m2)/(1-p*p/m2))/496
        q = mp.quad(g, np.linspace(0, 1, J0//2+6).tolist())
        ok &= q < 0 and abs(q - v[Js.index(J0)]) < 1e-9
        msg.append("m^2=%.2f: J=%d, entry <= %s" % (m2, J0, up(q)))
    print("   Eq. (74) smeared with p^(3/2):", ", ".join(msg))
    # random signed weights obeying both g0 conditions, normalised to int f_D/p^2 = 1: a negative entry is always found
    rng = np.random.default_rng(4193); found = 0; trials = 200
    Js = list(range(0, 61)) + [100, 101, 200, 201, 400, 401]; m2s = (1.05, 1.5, 3.0, 10.0, 100.0)
    t, wt = np.polynomial.legendre.leggauss(400); node = (t+1)/2; wt = wt/2
    tab = {m2: gegen(Js, 1-2*node**2/m2) for m2 in m2s}
    for _ in range(trials):
        pol = lambda: sum(c*node**k for k, c in enumerate(rng.normal(size=6)))*node**1.5*wt
        fD, fE, fF, fG = pol(), pol(), pol(), pol(); base = node**1.5*wt
        fD = fD/np.sum(fD/node**2)
        fF = fF - base*np.sum(fE+fF)/base.sum(); fG = fG - base*fG.sum()/base.sum(); y = rng.normal()
        worst = 0
        for m2 in m2s:
            for J in Js:
                v = smear({"D": fD, "E": fE, "F": fF, "G": fG}, y, m2, J, node, tab[m2][J])
                worst = min(worst, (v[:4] if J % 2 == 0 else v[4:]).min())
        found += worst < -1e-9
    ok &= found == trials
    # positive control: the same grid and quadrature report no negative entry for the unimproved kernel
    # (2-x)/(1-x) P_J (its channel matrix C2 has trace 1) smeared with p^(3/2)(1-p)^2, while Eq. (74) with the same weight fails
    good = node**1.5*(1-node)**2*wt
    low = min(np.sum(good*(2-node**2/m2)/(1-node**2/m2)*tab[m2][J]) for m2 in m2s for J in Js)
    ok &= low > 0
    s74 = min(smear({'D': good, 'E': good/2, 'F': 0*good, 'G': 1.5*good}, 0.0, m2, J, node, tab[m2][J])[0] for m2 in m2s for J in Js if J % 2 == 0)
    ok &= s74 < -1e-6
    return bool(ok), "singlet limit exact and negative for every m>M, witnesses found, %d/%d random weight sets have a negative entry, positive control accepted (min >= %s)" % (found, trials, down(low))

def claim6():
    rows = inverse_rows(N)
    ok = [sp.simplify(sum(v)) for v in rows] == [0, 0, 0, 0, 1, 0]
    A1, C1, B1, A2, C2, B2 = rows
    G5 = sp.Matrix.hstack(A1, B1, C1, A2, B2); ok &= G5.rank() == 5
    minors = [sp.factor(G5.extract([i for i in range(6) if i != k], list(range(5))).det()) for k in range(6)]
    nz = [q for q in minors if q != 0]
    ok &= any(sp.numer(q).is_number for q in nz)            # one minor has no zero in N, so the rank is 5 for every N>2
    st = structural(rows, P)
    par = (sp.Integer(0),)*3 + (sp.Integer(1),)
    # forward constants need o: homogenise by writing kernel = P*(coefficient) + o*(rest)
    for k, tgt in (("D", 0), ("E", 0), ("F", 0), ("G", 2/mu**2), ("Y00", 0), ("gluon", 0)):
        ent = []
        for e in st[k]:
            c1 = sp.diff(e, P); ent.append(P*c1 + o*sp.simplify(e - P*c1))
        ent = [sp.sympify(e).subs(x, -u/mu) for e in ent]
        ok &= zero(average(ent, dens(par, u, N), dens(par, sp.Integer(0), N)) - tgt)
    S = 1/(mu-u) + 1/(2*mu+u)
    ok &= zero(dens(par, u, N)[0] - (N*(N-1)/2 + 1)*S)
    for dim in (4, 5, 6, 7, 8, 9, 10, 11):
        a = expansions(24, dim)
        ok &= all(c >= 0 for r in a for c in r.values()) and all(a[J][J] > 0 for J in range(25))
    ctrl = sp.simplify(sum(C2)) != 0
    return ok and ctrl, "traces, rank and amplitude identities hold for symbolic N, positive expansions for D=4..11"

if __name__ == "__main__":
    allok = True
    for i, fn in enumerate((claim1, claim2, claim3, claim4, claim5, claim6), 1):
        ok, msg = fn(); allok &= bool(ok)
        print("CLAIM %d: %s  %s" % (i, "PASS" if ok else "FAIL", msg), flush=True)
    print("ALL PASS" if allok else "SOME CLAIM FAILED")
    sys.exit(0 if allok else 1)
