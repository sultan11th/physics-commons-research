#!/usr/bin/env python3
"""Checker for: every subextremal Kerr-de Sitter black hole with a != 0 has a scalar
quasinormal mode with -kappa_-/2 < Im sigma < 0.   Run:  python3 -I verify.py
Exact parts: integers, fractions, Sturm sequences, sympy identities.
Numerical parts (marked 'numerical') illustrate the theorems. They are not part of the proof."""
import os, sys, time, random
os.environ.setdefault("OMP_NUM_THREADS", "1")
from fractions import Fraction as Fr
import numpy as np, sympy as sp, mpmath as mp
from scipy.integrate import solve_ivp

T0 = time.time(); random.seed(20261223); mp.mp.dps = 60
RESULT = {}
def report(n, ok, text):
    RESULT[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}  [{time.time()-T0:.0f}s]", flush=True)
def info(s): print("   ", s, flush=True)

# ---------------------------------------------------------------- exact polynomial tools
# polynomials are lists of Fractions, lowest degree first
def trim(p):
    p = list(p)
    while p and p[-1] == 0: p.pop()
    return p
def ev(p, x):
    s = Fr(0)
    for c in reversed(p): s = s*x + c
    return s
def der(p): return [i*c for i, c in enumerate(p)][1:]
def mul(p, q):
    r = [Fr(0)]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q): r[i+j] += a*b
    return r
def add(p, q, s=1):
    n = max(len(p), len(q)); p = p+[Fr(0)]*(n-len(p)); q = q+[Fr(0)]*(n-len(q))
    return [a+s*b for a, b in zip(p, q)]
def divmod_(p, q):
    p = trim(p); q = trim(q); out = [Fr(0)]*max(1, len(p)-len(q)+1)
    while len(p) >= len(q) and p:
        c = p[-1]/q[-1]; d = len(p)-len(q); out[d] = c
        p = trim(add(p, [Fr(0)]*d+[c*t for t in q], -1))
    return out, p
def sturm(p):
    s = [trim(p), trim(der(p))]
    while s[-1]:
        r = divmod_(s[-2], s[-1])[1]; s.append([-c for c in r])
    s.pop(); return s
def nroots(p, lo, hi):
    """number of distinct real roots in (lo, hi], p(lo), p(hi) nonzero required"""
    assert ev(p, lo) != 0 and ev(p, hi) != 0
    s = sturm(p)
    def var(x):
        v = [t for t in (ev(q, x) for q in s) if t != 0]
        return sum((a > 0) != (b > 0) for a, b in zip(v, v[1:]))
    return var(lo)-var(hi)
def isolate(p, lo, hi, width):
    """disjoint rational intervals of length <= width, one simple root each"""
    out, st = [], [(lo, hi)]
    while st:
        u, v = st.pop(); n = nroots(p, u, v)
        if n == 0: continue
        if n == 1 and v-u <= width: out.append((u, v)); continue
        w = (u+v)/2
        while ev(p, w) == 0: w += (v-u)/97
        st += [(u, w), (w, v)]
    return sorted(out)

# ---------------------------------------------------------------- claim 1: geometry
def rational_family(a, l):
    """all triples with orbit radius r0 = 1 and given a, l > 0 (rational)"""
    Lam = (2*a*l+l*l-3)/(l*l*(1+a*a/3)); A = 1+Lam*l*l/3; m = A/(l*l)
    al = Lam*a*a/3
    mu = [a*a, -2*m, 1-al, Fr(0), -Lam/3]
    return Lam, m, A, al, mu
def claim1():
    r, a, l, Lam, q = sp.symbols('r a l Lam q')
    A = 1+Lam*l**2/3; al = Lam*a**2/3; b = 1+al; L = l+a
    m = A/l**2                                              # r0 = 1
    mu = (r**2+a**2)*(1-Lam*r**2/3)-2*m*r
    F = (r**2-a*l)**2-l**2*mu
    lam_sol = sp.solve(sp.Eq(3*A, 2*a*l+(1-al)*l**2), Lam)[0]
    ok = sp.simplify((F-A*r*(r+2)*(r-1)**2).subs(Lam, lam_sol)) == 0
    # angular factorisation: (L-aq)^2 - l^2 q (b-al q) = (1-q)(L^2-(a^2+al l^2) q)
    ok &= sp.expand((L-a*q)**2-l**2*q*(b-al*q)-(1-q)*(L**2-(a**2+al*l**2)*q)) == 0
    # vertical frequency: L^2-a^2-al l^2 = 2 a l + (1-al) l^2 (= 3 A r0^2)
    ok &= sp.expand(L**2-a**2-al*l**2-(2*a*l+(1-al)*l**2)) == 0
    # Theta = (r0^2+a^2) l^2/X0 + a l = l r0^2 L/X0
    r0 = sp.symbols('r0'); X0 = r0**2-a*l
    ok &= sp.simplify((r0**2+a**2)*l**2/X0+a*l-l*r0**2*L/X0) == 0
    info(f"symbolic identities (factorisations, frequencies): {ok}")
    # exact test of the geometric statements and of condition (C) on random rational triples
    cnt = tried = 0
    while cnt < 150:
        tried += 1
        a_ = Fr(random.randint(1, 1200), 1000)
        if random.random() < .3: a_ = Fr(random.randint(970, 1010), 1000)
        l_ = Fr(random.randint(1, 4000), 1000)
        Lam_, m_, A_, al_, mu_ = rational_family(a_, l_)
        if Lam_ <= 0 or a_*l_ >= 1 or ev(mu_, Fr(1)) <= 0: continue
        B = 2+2*max(abs(c/mu_[-1]) for c in mu_)
        if any(ev(mu_, x) == 0 for x in (-B, Fr(0), B)) or nroots(mu_, -B, B) != 4: continue
        iv = isolate(mu_, Fr(0), B, Fr(1, 10**9))
        assert len(iv) == 3
        (c1, c2), (e1, e2), (k1, k2) = iv
        if not (e2 < 1 < k1): continue
        cnt += 1
        X = [-a_*l_, Fr(0), Fr(1)]
        F_ = add(mul(X, X), [l_*l_*c for c in mu_], -1)
        ok &= trim(F_) == trim(mul([Fr(0), 2*A_, A_], [Fr(1), Fr(-2), Fr(1)]))
        ok &= ev(X, c2) < 0 < ev(X, e1)                       # X(rC) < 0 < X(re)
        N = add(mul(der(F_), mu_), mul(F_, der(mu_)), -1)     # numerator of (F/mu)'
        q2, rem = divmod_(N, [Fr(-1), Fr(1)])
        ok &= not trim(rem) and nroots(q2, e2, k1) == 0 and ev(q2, Fr(1)) > 0
        ok &= 0 < al_ < 1
        # angular (C): (L-aq)^2/(q(b-al q)) strictly decreasing on (0,1]
        L_ = a_+l_; b_ = 1+al_
        n = [L_, -a_]; d = [Fr(0), b_, -al_]
        num = add(mul([2*c for c in der(n)], d), mul(n, der(d)), -1)
        ok &= nroots(num, Fr(1, 10**12), Fr(1)) == 0 and ev(num, Fr(1)) < 0
    info(f"exact Sturm tests on {cnt} random rational subextremal triples ({tried} tried): {ok}")
    # negative control: a potential with two extra critical points must be caught by the same test
    mu_bad = mul(mul([Fr(-1, 5), Fr(1)], [Fr(3), Fr(-1)]), mul([Fr(102, 100), Fr(-2), Fr(1)], [Fr(1), Fr(0), Fr(1)]))
    mu_bad = mul(mu_bad, [Fr(401, 100), Fr(-4), Fr(1)])
    F_bad = mul([Fr(0), Fr(2), Fr(1)], [Fr(1), Fr(-2), Fr(1)])
    N = add(mul(der(F_bad), mu_bad), mul(F_bad, der(mu_bad)), -1)
    q2 = divmod_(N, [Fr(-1), Fr(1)])[0]
    bad = nroots(q2, Fr(21, 100), Fr(299, 100)) > 0
    info(f"negative control (artificial mu with a second barrier is detected): {bad}")
    return ok and bad

# ---------------------------------------------------------------- claim 2: inequality
def triple_from_roots(rC, re, rc):
    rm = -(rC+re+rc); R = [rm, rC, re, rc]
    e2 = sum(R[i]*R[j] for i in range(4) for j in range(i)); e4 = rm*rC*re*rc
    e3 = sum(e4/t for t in R)
    L3 = (-e2-mp.sqrt(e2*e2-4*e4))/(2*e4)          # positive root of e4 L^2 + e2 L + 1 = 0
    if L3 < 0: L3 = (-e2+mp.sqrt(e2*e2-4*e4))/(2*e4)
    return 3*L3, -L3*e3/2, mp.sqrt(-L3*e4)
def orbit(Lam, m, a, rC, re, rc):
    # factorised form of mu, no cancellation near the roots
    rm = -(rC+re+rc); R = (rm, rC, re, rc)
    mu = lambda r: -Lam/3*(r-rm)*(r-rC)*(r-re)*(r-rc)
    dmu = lambda r: -Lam/3*sum(mp.fprod(r-R[j] for j in range(4) if j != i) for i in range(4))
    f = lambda r: 4*mu(r)*(a+mp.sqrt(mu(r)))-r*mp.sqrt(mu(r))*dmu(r)     # sign of l'(r)
    lo, hi = re, rc
    lo += (rc-re)*mp.mpf(10)**-40; hi -= (rc-re)*mp.mpf(10)**-40
    assert f(lo) < 0 < f(hi)
    for _ in range(190):
        c = (lo+hi)/2
        if f(c) < 0: lo = c
        else: hi = c
    r0 = (lo+hi)/2; l = r0*r0/(a+mp.sqrt(mu(r0)))
    return r0, l, mu, dmu
def exponents(rC, re, rc):
    Lam, m, a = triple_from_roots(rC, re, rc)
    r0, l, mu, dmu = orbit(Lam, m, a, rC, re, rc)
    b = 1+Lam*a*a/3; L = l+a; A = 1+Lam*l*l/3
    lam = mp.sqrt(3*A)*(r0*r0-a*l)/(b*r0*l*L)
    kap = abs(dmu(rC))/(2*b*(rC*rC+a*a))
    return dict(Lam=Lam, m=m, a=a, r0=r0, l=l, L=L, A=A, b=b, lam=lam, kap=kap, mu=mu, dmu=dmu)
def claim2():
    w, v, q, x = sp.symbols('w v q x'); r3 = sp.sqrt(3)
    c = (w+1/w)/2; s = (1/w-w)/2; D = 2-c
    ok = sp.simplify(c**2-s**2-1) == 0
    # G(v) = (s/D)(W - sqrt3 (1-y) y) with y = 1 - D v, v = c - q s, x = c-1
    xx = c-1; g = (1-xx)*s; qq = (c-v)/s
    W = 2*xx*g+qq*(1-xx)*(1-2*xx-2*xx**2); y = xx**2+qq*g
    ok &= sp.simplify(y-(1-D*v)) == 0
    G = D+v*(2*c**2-2*c-1)-r3*s*v*(1-D*v)
    ok &= sp.simplify(s/D*(W-r3*(1-y)*y)-G) == 0
    E = -sp.diff(G, v).subs(v, w)
    A1 = -w**4+2*w**3+2*w-1; B1 = -w*(w-1)*(w+1)*(w**2-4*w+2)
    ok &= sp.simplify(2*w**2*E-(A1+r3*B1)) == 0
    P8 = 3*w**8-12*w**7+2*w**6+24*w**5-15*w**4-8*w**3+9*w**2-1
    ok &= sp.expand(A1**2-3*B1**2+(w**2-4*w+1)*P8) == 0
    A2 = 2*(w-2)*(w-1)*(w+1); B2 = (w-3)*(w-1)**2*(w+1)
    ok &= sp.simplify(4*G.subs(v, w)-(A2+r3*B2)) == 0
    ok &= sp.expand(A2**2-3*B2**2+(w-1)**2*(w+1)**2*(w**2-4*w+1)*(3*w**2-12*w+11)) == 0
    info(f"polynomial identities of proof Section 2: {ok}")
    P = lambda e: [Fr(int(t)) for t in reversed(sp.Poly(sp.expand(e), w).all_coeffs())]
    a1, p8 = P(A1), P(P8); lo, hi = Fr(267, 1000), Fr(1)      # 2-sqrt3 = 0.26795 > lo
    ok &= nroots(a1, lo, hi) == 1 and ev(a1, Fr(43, 100)) < 0 < ev(a1, Fr(44, 100))
    ok &= nroots(p8, lo, hi) == 1 and ev(p8, Fr(49, 100)) < 0 < ev(p8, Fr(1, 2))
    ok &= ev(a1, hi) > 0 and ev(p8, hi) > 0 and ev(a1, lo) < 0 and ev(p8, lo) < 0
    info(f"Sturm root counts for A1 and P8 on [0.267, 1]: {ok}")
    worst = mp.mpf(0); worst_bad = mp.mpf(0); N = 1500
    for i in range(N):
        e1 = mp.mpf(10)**(-random.uniform(-1.5, 9)); e2 = mp.mpf(10)**(-random.uniform(-2, 6))
        d = exponents(mp.mpf(1), 1+e1, 1+e1+e2)
        ratio = d['lam']/d['kap']; worst = max(worst, ratio)
        worst_bad = max(worst_bad, ratio/mp.mpf('0.999'))
        ok &= d['m'] > 0 and d['lam'] > 0 and ratio < 1
    info(f"{N} random triples, 60 digits: max lambda/kappa_- = 1 - {mp.nstr(1-worst, 3)}")
    bad = worst_bad > 1
    info(f"negative control (lambda < 0.999 kappa_- is violated): {bad}")
    return ok and bad

# ---------------------------------------------------------------- claim 3: separation and conjugation
def claim3():
    t, r, y, p, a, Lam, m, om, k = sp.symbols('t r y p a Lam m omega k')
    R0, R1, R2, S0, S1, S2 = sp.symbols('R0 R1 R2 S0 S1 S2')
    b = 1+Lam*a**2/3; c = 1+Lam*a**2*y**2/3; q = 1-y**2; rho2 = r**2+a**2*y**2
    mu = (r**2+a**2)*(1-Lam*r**2/3)-2*m*r
    e1 = sp.Matrix([1, 0, 0, -a*q]); e2 = sp.Matrix([-a, 0, 0, r**2+a**2])      # dt - a q dphi, ...
    gm = -mu/(b**2*rho2)*e1*e1.T+c*q/(b**2*rho2)*e2*e2.T
    gm[1, 1] += rho2/mu; gm[2, 2] += rho2/(c*q)
    # claimed inverse
    v1 = sp.Matrix([r**2+a**2, 0, 0, a]); v2 = sp.Matrix([a*q, 0, 0, 1])
    gi = -b**2/(mu*rho2)*v1*v1.T+b**2/(c*q*rho2)*v2*v2.T
    gi[1, 1] += mu/rho2; gi[2, 2] += c*q/rho2
    ok = sp.simplify(gm*gi-sp.eye(4)) == sp.zeros(4, 4)
    ok &= sp.simplify(gm.det()+rho2**2/b**4) == 0
    # rho2 Box psi / (e^{..}) for psi = exp(-i om t + i k phi) R(r) S(y), sqrt|g| = rho2/b^2
    xi = sp.Matrix([-sp.I*om, 0, 0, sp.I*k])
    ang_rad = sp.simplify(rho2*(xi.T*gi*xi)[0])
    PP = (r**2+a**2)*om-a*k
    ok &= sp.simplify(ang_rad-(b**2*PP**2/mu-b**2*(k-a*om*q)**2/(c*q))) == 0
    info(f"metric inverse, determinant and separated potentials (symbolic): {ok}")
    # conjugated equations at random points with random jets, 60 digits
    good = True; ctrl = False
    for it in range(20):
        e1_ = mp.mpf(10)**(-random.uniform(0, 3)); e2_ = mp.mpf(10)**(-random.uniform(-1, 2))
        d = exponents(mp.mpf(1), 1+e1_, 1+e1_+e2_); re, rc = 1+e1_, 1+e1_+e2_
        a_, l, L, A, b_, r0, Lm = (d[n] for n in ('a', 'l', 'L', 'A', 'b', 'r0', 'Lam')); al = Lm*a_*a_/3
        kk = mp.mpf(random.randint(1, 50)); de = mp.mpc(random.gauss(0, 1), random.gauss(0, 1)); ta = mp.mpc(random.gauss(0, 1), random.gauss(0, 1))
        om_ = kk/L+de; K = kk**2*b_**2*l**2/L**2+kk*ta
        x = re+(rc-re)*mp.mpf(random.random()); mu_, dm = d['mu'](x), d['dmu'](x)
        J = 2*(x-re)/(rc-re)-1; h2 = x*x+a_*a_; X = x*x-a_*l
        sF = (x-r0)*mp.sqrt(A*x*(x+2*r0)); F1 = A*((2*x+2*r0)*(x-r0)**2+2*x*(x+2*r0)*(x-r0)); dsF = F1/(2*sF)
        Q = kk*b_/L*sF+b_*de*h2*J; dQ = kk*b_/L*dsF+b_*de*(2*x*J+2*h2/(rc-re))
        v0, v1_, v2_ = (mp.mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(3))
        # R = e^{i psi} v, psi' = Q/mu
        ps1 = Q/mu_; ps2 = dQ/mu_-Q*dm/mu_**2
        Rr1 = v1_+1j*ps1*v0; Rr2 = v2_+2j*ps1*v1_+(1j*ps2-ps1**2)*v0
        P = h2*om_-a_*kk
        lhs = mu_*Rr2+dm*Rr1+(b_**2*P**2/mu_-K)*v0
        E = (b_/L*dsF/2-1j*b_**2*de*h2*(X-sF*J)/(L*mu_)+1j*ta/2)
        G0 = b_*de*(2*x*J+2*h2/(rc-re))/2-0.5j*b_**2*de**2*h2**2*(1-J*J)/mu_
        rhs = 2j*kk*(b_/L*sF*v1_+E*v0+(-0.5j*(mu_*v2_+dm*v1_)+b_*de*h2*J*v1_+G0*v0)/kk)
        good &= abs(lhs-rhs) < mp.mpf(10)**-35*(1+abs(lhs)+kk**2*abs(b_**2*P**2/mu_)+abs(K))
        ctrl |= abs(lhs-rhs+2j*kk*v0*0.01) > mp.mpf(10)**-35*(1+abs(lhs)+kk**2*abs(b_**2*P**2/mu_)+abs(K))
        # angular
        yy = mp.mpf(random.uniform(-1, 1)); q_ = 1-yy*yy; c_ = 1+al*yy*yy
        B2 = L*L-(a_*a_+al*l*l)*q_; Va = b_/L*yy*mp.sqrt(B2)
        dVa = b_/L*(mp.sqrt(B2)+yy*(a_*a_+al*l*l)*yy/mp.sqrt(B2)); cq = c_*q_; dcq = 2*al*yy*q_-2*yy*c_
        f1 = -kk*Va/cq; f2 = -kk*(dVa/cq-Va*dcq/cq**2)
        Sy1 = v1_+f1*v0; Sy2 = v2_+2*f1*v1_+(f2+f1*f1)*v0
        lhs = cq*Sy2+dcq*Sy1-b_**2*(kk-a_*om_*q_)**2/cq*v0+K*v0
        Ea = dVa/2-b_**2*a_*de*(1-a_*q_/L)/c_-ta/2
        rhs = -2*kk*(Va*v1_+Ea*v0+(-0.5*(cq*v2_+dcq*v1_)+0.5*b_**2*a_**2*de**2*q_/c_*v0)/kk)
        good &= abs(lhs-rhs) < mp.mpf(10)**-35*(1+abs(lhs)+kk**2*100/cq+abs(K))
        # the two symbols at the equatorial orbit vanish exactly at the predicted frequency
        la0 = b_/L*mp.sqrt(3*A)*r0; X0 = r0*r0-a_*l; mu0 = d['mu'](r0)
        for j in range(3):
            for i in range(3):
                de0 = d['lam']*((i+mp.mpf(1)/2)-1j*(j+mp.mpf(1)/2)); ta0 = la0*(1+2*i)-2*a_*b_**2*l*de0/L
                er = (la0/2-1j*b_**2*de0*(r0*r0+a_*a_)*X0/(L*mu0)+1j*ta0/2)/la0
                ea = (la0/2-b_**2*a_*de0*l/L-ta0/2)/la0
                good &= abs(er+j) < mp.mpf(10)**-30 and abs(ea+i) < mp.mpf(10)**-30
    info(f"conjugated radial and angular equations, symbols e_r, e_a (60 digits, 20 random cases): {good}")
    info(f"negative control (shifted zeroth order term is detected): {ctrl}")
    return ok and good and ctrl

# ---------------------------------------------------------------- collocation tools (numerical)
def cheb(N):
    """second kind nodes on [-1,1], differentiation matrix"""
    j = np.arange(N); x = -np.cos(np.pi*j/(N-1)); w = (-1.)**j; w[0] *= .5; w[-1] *= .5
    dX = x[:, None]-x[None, :]+np.eye(N); Dm = (w[None, :]/w[:, None])/dX
    Dm -= np.diag(np.diag(Dm)); Dm -= np.diag(Dm.sum(1)); return x, Dm
def interp_row(x, x0):
    N = len(x); w = (-1.)**np.arange(N); w[0] *= .5; w[-1] *= .5
    t = w/(x0-x); return t/t.sum()

# ---------------------------------------------------------------- claim 4: the transport theorem
def claim4_algebra():
    """symbolic check of the identities (3.1), (3.2), the energy identity with K, and the end recursion"""
    z, h, e1, e2, nn = sp.symbols('z h e1 e2 n', real=True); ok = True; ctrl = True
    f = lambda s: sp.Function(s, real=True)(z)
    w, Br, Bi, G = f('w'), f('Br'), f('Bi'), sp.Function('G')(z); v = sp.Function('v')(z); e = e1+sp.I*e2; B = Br+sp.I*Bi
    for zeta in (sp.I, sp.Integer(1)):
        # (3.1): the remainder is h times a combination of v, ..., v^(n) with coefficients free of v
        T = z*v.diff(z)+e*v+h*(-zeta/2*w*v.diff(z, 2)+B*v.diff(z)+G*v)
        for n in (2, 3, 5):
            y = v.diff(z, n)
            rest = sp.expand((T.diff(z, n)-((z+h*B)*y.diff(z)+(n+e)*y-zeta*h/2*(w*y.diff(z, 2)+n*w.diff(z)*y.diff(z)))).doit())
            ok &= rest.coeff(v.diff(z, n+1)) == 0 and rest.coeff(v.diff(z, n+2)) == 0 and sp.expand(rest.subs(h, 0)) == 0
        # energy identity as an exact pointwise statement: Re(rho y* [..]) = K rho |y|^2 + good terms + d/dz(flux)
        y1, y2, rho = f('y1'), f('y2'), f('rho'); y = y1+sp.I*y2; yc = y1-sp.I*y2; d = lambda u: sp.diff(u, z)
        lr = ((nn-1)*d(w)-(2*Bi if zeta == sp.I else 0))/w                # rho'/rho
        Bh = z+h*Br
        expr = sp.expand(yc*((z+h*B)*d(y)+(nn+e)*y-zeta*h/2*(w*d(d(y))+nn*d(w)*d(y))))
        im = y1*d(y2)-y2*d(y1); re_ = y1*d(y1)+y2*d(y2)                  # Im(y' y*), Re(y' y*)
        flux = Bh*(y1**2+y2**2)/2+(h/2*w*im if zeta == sp.I else -h/2*w*re_)
        K = (nn-1)*(2*w-Bh*d(w))/(2*w)+sp.Rational(1, 2)+e1-h*d(Br)/2+(Bh*Bi/w if zeta == sp.I else 0)
        good = 0 if zeta == sp.I else h/2*w*(d(y1)**2+d(y2)**2)-h*Bi*im
        real = sp.expand((expr+expr.subs(sp.I, -sp.I))/2)                # every symbol is real, so this is Re
        def defect(KK): return sp.simplify(sp.expand(real-KK*(y1**2+y2**2)-good-d(flux)-lr*flux))
        ok &= defect(K) == 0; ctrl &= defect(K+h*d(Br)) != 0
        # end recursion of Step 6, with t = z - zp and generic polynomial data
        t, zp = sp.symbols('t zp'); ws = sp.symbols('w1:5'); bs = sp.symbols('b0:4'); gs = sp.symbols('g0:4'); vs = sp.symbols('v0:7')
        W = sum(c*t**(i+1) for i, c in enumerate(ws)); BB = sum(c*t**i for i, c in enumerate(bs)); EE = sum(c*t**i for i, c in enumerate(gs))
        Vs = sum(c*t**i for i, c in enumerate(vs)); ser = sp.Poly(sp.expand(-zeta*h/2*W*Vs.diff(t, 2)+BB*Vs.diff(t)+EE*Vs), t)
        for i in range(5):
            a_i = bs[0]-zeta*h/2*ws[0]*i
            R = -zeta*h/2*sum(ws[s-1]*(i+2-s)*(i+1-s)*vs[i+2-s] for s in range(2, min(4, i+2)+1)) \
                + sum(bs[s]*(i+1-s)*vs[i+1-s] for s in range(1, min(3, i+1)+1))+sum(gs[s]*vs[i-s] for s in range(0, min(3, i)+1))
            ok &= sp.expand(ser.coeff_monomial(t**i)-(i+1)*a_i*vs[i+1]-R) == 0
    info(f"symbolic: (3.1), (3.2) with the energy identity for K, and the recursion of Step 6: {ok}")
    info(f"negative control (wrong K is rejected): {ctrl}")
    return ok and ctrl
def claim4_apriori():
    """numerical test of the key bound (3.4): ||v^(n)||_rho <= C h |p|, for an n with K >= 1 (40 digits)"""
    from scipy.integrate import quad
    ok = True; N = 40; z0, z1 = mp.mpf(-8)/10, mp.mpf(11)/10; old = mp.mp.dps; mp.mp.dps = 40
    w = lambda z: (z-z0)*(z1-z)*(1+z*3/10); dw = lambda z: mp.diff(w, z)
    x = [-mp.cos(mp.pi*j/(N-1)) for j in range(N)]; zz = [z0+(z1-z0)*(t+1)/2 for t in x]
    cw = [mp.mpf((-1)**j)*(mp.mpf(1)/2 if j in (0, N-1) else 1) for j in range(N)]
    D = mp.matrix(N, N)
    for i in range(N):
        for j in range(N):
            if i != j: D[i, j] = cw[j]/cw[i]/(zz[i]-zz[j])
        D[i, i] = -mp.fsum(D[i, j] for j in range(N) if j != i)
    D2 = D*D; xi, wt = np.polynomial.legendre.leggauss(60); zq = [z0+(z1-z0)*(mp.mpf(float(t))+1)/2 for t in xi]
    bary = []
    for q in zq:
        c = [cw[j]/(q-zz[j]) for j in range(N)]; s = mp.fsum(c); bary.append([t/s for t in c])
    row0 = [cw[j]/(-zz[j]) for j in range(N)]; s0 = mp.fsum(row0); row0 = mp.matrix([[t/s0 for t in row0]])
    cases = ((mp.mpc(0, 1), lambda z: mp.mpc(1.2, -1.7)*mp.cos(z)+mp.mpc(0, .4)*z), (mp.mpf(1), lambda z: .7*mp.exp(z)+mp.mpc(.5, 1)*w(z)))
    for zeta, B in cases:
        isi = zeta != 1; ee = mp.mpc(.13, -.21); hs = (mp.mpf(1)/20, mp.mpf(1)/40, mp.mpf(1)/80)
        def K(z, n, h):
            Bh = z+h*mp.re(B(z)); k_ = (n-1)*(2*w(z)-Bh*dw(z))/(2*w(z))+.5+mp.re(ee)-h*mp.diff(lambda s: mp.re(B(s)), z)/2
            return k_+(Bh*mp.im(B(z))/w(z) if isi else -h/2*w(z)*(mp.im(B(z))/w(z))**2)
        n = next(n for n in range(2, 30) if min(K(q, n, hs[0]) for q in zq) >= 1 and
                 all(n-1-(2*mp.im(B(q))/dw(q) if isi else 0) >= 2 for q in (z0, z1)))
        kmin = min(K(q, n, h) for q in zq for h in hs)
        rho = [w(q)**(n-1)*(mp.mpf(np.exp(-2*quad(lambda s: float(mp.im(B(s))/w(s)), 0, float(q))[0])) if isi else 1) for q in zq]
        Tay = [row0]
        for i in range(1, n): Tay.append(Tay[-1]*D/i)
        out = []
        for h in hs:
            M = mp.matrix(N+n, N+n)
            for i in range(N):
                for j in range(N): M[i, j] = (zz[i]+h*B(zz[i]))*D[i, j]-zeta*h/2*w(zz[i])*D2[i, j]
                M[i, i] += ee+h*mp.mpc(.3, .8)*mp.sin(2*zz[i])
                for u in range(n): M[i, N+u] = -zz[i]**u
            for u in range(n):
                for j in range(N): M[N+u, j] = Tay[u][0, j]
            r = mp.matrix(N+n, 1)
            for u in range(n): r[N+u] = 1                                  # p = 1 + z + ... + z^(n-1)
            y = mp.lu_solve(M, r)[:N]; y = mp.matrix(y)
            for _ in range(n): y = D*y
            val = [mp.fsum(b_*y[j] for j, b_ in enumerate(b)) for b in bary]
            out.append(mp.sqrt(mp.fsum(mp.mpf(float(c))*rr*abs(t)**2 for c, rr, t in zip(wt, rho, val))*(z1-z0)/2)/h)
        ok &= kmin >= 1 and abs(out[-1]/out[-2]-1) < .2
        info(f"zeta={'i' if isi else 1}: n={n}, min K = {mp.nstr(kmin, 4)}, ||v^(n)||_rho/h = {[mp.nstr(t, 5) for t in out]} for h = 1/20, 1/40, 1/80")
    mp.mp.dps = old; return ok
def claim4():
    # here m(z) is the elliptic coefficient called w(z) in proof.md, Section 3
    z0, z1, N, n = -.8, 1.1, 90, 4
    x, D = cheb(N); z = z0+(z1-z0)*(x+1)/2; D = D*2/(z1-z0); I = np.eye(N)
    m = (z-z0)*(z1-z)*(1+.3*z); dm = (z1-z)*(1+.3*z)-(z-z0)*(1+.3*z)+.3*(z-z0)*(z1-z)
    okC = np.all(2*m-z*dm > 0)
    T = [interp_row(z, 1e-9)]
    for i in range(1, n): T.append(T[-1]@D/i)               # Taylor coefficients at 0
    T = np.array(T); ok = okC; ctrl = False
    for zeta, Bf in ((1j, (1.2-1.7j)*np.cos(z)+.4j*z), (1., .7*np.exp(z)+(.5+1j)*m)):
        for e in (0., .13-.21j):
            errs = []
            for h in (1/40, 1/80, 1/160, 1/320):
                Lm = np.diag(z+h*Bf)@D+e*I+h*(-(zeta/2)*np.diag(m)@D@D+np.diag((.3+.8j)*np.sin(2*z)))
                V = np.vander(z, n, increasing=True)
                big = np.block([[Lm, -V], [T, np.zeros((n, n))]]).astype(complex)
                rhs = np.vstack([np.zeros((N, n)), np.eye(n)])
                M = np.linalg.solve(big, rhs)[N:]             # Taylor polynomial p -> q
                errs.append(np.abs(M-np.diag(e+np.arange(n))).max()/h)
                ctrl |= np.abs(M-np.diag(e+.1+np.arange(n))).max()/h > 20
            ok &= max(errs) < 20 and abs(errs[-1]/errs[-2]-1) < .2
            info(f"zeta={zeta}, e={e}: |M_h - diag(e+j)|/h = {['%.3f' % t for t in errs]} for h = 1/40 .. 1/320")
    info(f"negative control (shifted diagonal is rejected): {ctrl}")
    alg = claim4_algebra(); return claim4_apriori() and alg and ok and ctrl

# ---------------------------------------------------------------- claims 5, 6: exact modes (numerical)
def fl(d): return {k_: (float(v) if not callable(v) else v) for k_, v in d.items()}
class Modes:
    """bordered-determinant Newton for the two conjugated equations, unknowns (delta, tau)"""
    def __init__(s, rC, re, rc, N):
        d = exponents(mp.mpf(rC), mp.mpf(re), mp.mpf(rc)); f = fl({k_: v for k_, v in d.items() if k_ not in ('mu', 'dmu')})
        s.__dict__.update(f); s.rC, s.re, s.rc = map(float, (rC, re, rc)); s.al = s.Lam*s.a**2/3
        a, l, L, A, b, r0 = s.a, s.l, s.L, s.A, s.b, s.r0
        x, D = cheb(N); TT = (s.rc-s.re)/(s.rc-s.rC); t = TT*(1+x)/2      # Moebius map, resolves r = re
        r = (s.re-t*s.rC)/(1-t); s.Dr = np.diag((s.re-s.rC)/(r-s.rC)**2*2/TT)@D
        rm = -(s.rC+s.re+s.rc); s.r = r
        s.mu_ = -(s.Lam/3)*(r-rm)*(r-s.rC)*(r-s.re)*(r-s.rc)
        s.dmu_ = 2*r*(1-s.al)-4*s.Lam*r**3/3-2*s.m
        S = np.sqrt(A*r*(r+2*r0)); s.sF = (r-r0)*S; s.dsF = S+(r-r0)*A*(r+r0)/S
        s.J = 2*(r-s.re)/(s.rc-s.re)-1; s.h2 = r*r+a*a; X = r*r-a*l
        with np.errstate(all='ignore'):
            s.w1 = s.h2*(X-s.sF*s.J)/s.mu_; s.w2 = s.h2**2*(1-s.J**2)/s.mu_
        for i, rr, x_ in ((0, s.re, -1), (-1, s.rc, 1)):       # l'Hospital at the horizons
            dm = 2*rr*(1-s.al)-4*s.Lam*rr**3/3-2*s.m; H = rr*rr+a*a; dJ = 2/(s.rc-s.re)
            s.w1[i] = H*(2*rr-s.dsF[i]*s.J[i]-s.sF[i]*dJ)/dm; s.w2[i] = H*H*(-2*s.J[i]*dJ)/dm
        y, Dy = cheb(N); s.y, s.Dy = y, Dy; q = 1-y*y; c = 1+s.al*y*y; s.cq = c*q
        s.dcq = 2*s.al*y*q-2*y*c; kap = a*a+s.al*l*l; B = np.sqrt(L*L-kap*q)
        s.Va = b/L*y*B; s.dVa = b/L*(B+kap*y*y/B); s.fa = b*b*a*(1-a*q/L)/c; s.ga = .5*b*b*a*a*q/c
        s.la0 = b/L*np.sqrt(3*A)*r0; s.N = N
    def ops(s, k, de, ta):
        b, L = s.b, s.L; I = np.eye(s.N)
        Q1 = b*s.h2*s.J; dQ1 = b*(2*s.r*s.J+2*s.h2/(s.rc-s.re))
        E = .5*b/L*s.dsF-1j*b*b*de*s.w1/L+.5j*ta; G = .5*de*dQ1-.5j*b*b*de*de*s.w2
        Rm = np.diag(b/L*s.sF+de*Q1/k)@s.Dr+np.diag(E+G/k)-.5j/k*(np.diag(s.mu_)@s.Dr@s.Dr+np.diag(s.dmu_)@s.Dr)
        Am = np.diag(s.Va)@s.Dy+np.diag(.5*s.dVa-de*s.fa-ta/2+s.ga*de*de/k)-.5/k*(np.diag(s.cq)@s.Dy@s.Dy+np.diag(s.dcq)@s.Dy)
        return Rm/s.la0, Am/s.la0
    def solve(s, k, j=0, i=0):
        de = s.lam*((i+.5)-1j*(j+.5)); ta = s.la0*(1+2*i)-2*s.a*s.b**2*s.l*de/s.L
        near = lambda M: (lambda e: e[np.argmin(abs(e))])(np.linalg.eigvals(M))
        f = lambda z: np.array([near(M) for M in s.ops(k, z[0], z[1])])
        u = np.array([de, ta], complex); res = 1
        for _ in range(12):
            F0 = f(u); res = abs(F0).max()
            if res < 1e-12: break
            J = np.zeros((2, 2), complex)
            for c_ in range(2):
                st = 1e-6*(s.lam if c_ == 0 else s.la0); up = u.copy(); up[c_] += st; J[:, c_] = (f(up)-F0)/st
            du = np.linalg.solve(J, F0); u = u-du
            if abs(du).max() < 1e-13*abs(u).max(): break
        return u[0], u[1], res
def direct_mismatch(M, k, om, K):
    """independent test: integrates the ORIGINAL separated equations from Frobenius data at the four
    singular points and returns the normalised Wronskians (radial in the t_*, phi_* gauge, angular)"""
    a, b, Lam, m, re, rc = M.a, M.b, M.Lam, M.m, M.re, M.rc
    mu = lambda r: -Lam/3*(r+M.rC+re+rc)*(r-M.rC)*(r-re)*(r-rc); dmu = lambda r: 2*r*(1-M.al)-4*Lam*r**3/3-2*m
    J = lambda r: 2*(r-re)/(rc-re)-1; dJ = 2/(rc-re); P = lambda r: (r*r+a*a)*om-a*k
    Q = lambda r: b*J(r)*P(r); dQ = lambda r: b*(dJ*P(r)+J(r)*2*r*om)
    def rad(r, u):   # (mu u')' + 2iQu' + iQ'u + b^2P^2(1-J^2)/mu u - K u = 0
        return [u[1], -((dmu(r)+2j*Q(r))*u[1]+(1j*dQ(r)+b*b*P(r)**2*(1-J(r)**2)/mu(r)-K)*u[0])/mu(r)]
    def logint(f, x0, ep, x1, y0):   # variable s = log|x - x0|, removes the stiffness at the singular point
        g = lambda s, u: [np.sign(ep)*np.exp(s)*w for w in f(x0+np.sign(ep)*np.exp(s), u)]
        return solve_ivp(g, (np.log(abs(ep)), np.log(abs(x1-x0))), y0, method='DOP853', rtol=1e-10, atol=1e-9).y[:, -1]
    out = []; ends = []
    for r_, sg in ((re, 1), (rc, -1)):
        ep = sg*1e-7*(rc-re); w = -2*J(r_)*dJ/dmu(r_)
        u1 = -(1j*dQ(r_)+b*b*P(r_)**2*w-K)/(dmu(r_)+2j*Q(r_))
        ends.append(logint(rad, r_, ep, M.r0, [1+u1*ep+0j, u1+0j]))
    (p, dp), (g, dg) = ends; sc = (rc-re)/np.sqrt(k)
    out.append(abs(p*dg-g*dp)*sc/(np.hypot(abs(p), sc*abs(dp))*np.hypot(abs(g), sc*abs(dg))))
    al = M.al                                    # angular, x = 1 - y, S = (1-y^2)^{k/2} T, S even
    def ang(y, T):
        q = 1-y*y; c = 1+al*y*y; p2 = q*c; dp2 = -2*y*c+2*al*y*q
        pot = K-b*b*(k-a*om*q)**2/(c*q)
        lnp = -k*y/q; lnpp = -k*(1+y*y)/q**2+k*k*y*y/q**2     # S = q^{k/2} T
        return [T[1], -((dp2+2*p2*lnp)*T[1]+(p2*lnpp+dp2*lnp+pot)*T[0])/p2]
    ep = 1e-6; y1 = 1-ep
    # regular solution at y = 1: coefficient balance of the equation there
    q = 1-y1*y1; c = 1+al*y1*y1; p2 = q*c; dp2 = -2*y1*c+2*al*y1*q
    lnp = -k*y1/q; lnpp = -k*(1+y1*y1)/q**2+k*k*y1*y1/q**2
    T1 = -(p2*lnpp+dp2*lnp+K-b*b*(k-a*om*q)**2/(c*q))/(dp2+2*p2*lnp)
    T, dT = logint(ang, 1, -ep, 0, [1+0j, T1+0j])
    out.append(abs(dT)/np.sqrt(k)/np.hypot(abs(T), abs(dT)/np.sqrt(k)))
    return out
def claim5():
    ok = True
    for tr in ((1, 2, 6), (1, 1.2, 3), (1, 1.05, 2)):
        M = Modes(*tr, 50)
        for (j, i) in ((0, 0), (0, 1), (1, 0), (2, 1)):
            row = []
            for k in (20, 40, 80):
                de, ta, res = M.solve(k, j, i)
                row.append(k*abs(de/M.lam-((i+.5)-1j*(j+.5)))); ok &= res < 1e-7
            ok &= max(row) < 30 and row[-1] < 1.2*row[-2]
            info(f"(rC,re,rc)={tr} (j,j')=({j},{i}): k*|(sigma-k/L)/lambda - (j'+1/2) + i(j+1/2)| = {['%.3f' % t for t in row]} for k=20,40,80")
    M = Modes(1, 1.2, 3, 60); k = 6; de, ta, _ = M.solve(k); om = k/M.L+de; K = k*k*(M.b*M.l/M.L)**2+k*ta
    good = direct_mismatch(M, k, om, K); bad = direct_mismatch(M, k, om+.3*M.lam, K)
    info(f"direct integration of the original equations at k=6: Wronskians {good[0]:.1e}, {good[1]:.1e}, control at a wrong frequency {bad[0]:.1e}, {bad[1]:.1e}")
    return ok and max(good) < 1e-5 and min(bad) > 1e-3
def claim6():
    ok = True; worst = 0; rows = 0; tight = None
    lst = [(1, 1+10**random.uniform(-1.7, .8), None) for _ in range(12)]+[(1, 1.02, 30), (1, 1.01, 1.02), (1, 1.05, 40)]   # rc/rC = 200 is not resolved in double precision
    for rC, re, rc in lst:
        if rc is None: rc = re*(1+10**random.uniform(-1, 1.2))
        ex = exponents(mp.mpf(rC), mp.mpf(re), mp.mpf(rc)); gap = float(1-ex['lam']/ex['kap'])
        found = None
        for k in (40, 80, 160):
            be = []
            for N in (70, 90):
                M = Modes(rC, re, rc, N); de, ta, res = M.solve(k); be.append(-de.imag/M.kap)
            if abs(be[0]-be[1]) < .05*gap and 0 < be[1] < .5: found = (k, be); break
        rows += 1; ok &= found is not None
        if found is None: info(f"no resolved mode for {(rC, re, rc)}: {be}, gap {gap:.2e}"); continue
        if found[1][1] > worst: worst = found[1][1]; tight = (re, rc, found[0])
        info(f"re/rC={re:.4f} rc/rC={rc:.3f} Lambda m^2={float(ex['Lam']*ex['m']**2):.4f} a/m={float(ex['a']/ex['m']):.4f} k={found[0]}: "
             f"-Im sigma/kappa_- = {found[1][1]:.7f} (eikonal {float(ex['lam']/ex['kap'])/2:.7f})")
    info(f"{rows} geometries, largest ratio found {worst:.6f} < 1/2 at (re, rc, k) = {tight}")
    # negative control: the overtone j = 1 near extremality is not in the strip
    M = Modes(1, 1.05, 2, 60); de, _, _ = M.solve(40, 1, 0); bad = -de.imag/M.kap > .5
    info(f"negative control (first overtone at (1,1.05,2) lies outside the strip): {bad}")
    return ok and bad

CLAIMS = {1: (claim1, "equatorial orbit, factorised potentials, single-barrier condition (C)"),
          2: (claim2, "lambda < kappa_- on the whole subextremal region (exact identities and Sturm counts)"),
          3: (claim3, "separation, conjugated equations, symbols e_r and e_a"),
          4: (claim4, "transport theorem: symbolic check of its identities, numerical illustration on model data"),
          5: (claim5, "lattice sigma = k/L + lambda((j'+1/2) - i(j+1/2)) + O(1/k) (numerical illustration)"),
          6: (claim6, "a mode with -kappa_-/2 < Im sigma < 0 for every tested geometry (numerical illustration)")}

if __name__ == "__main__":
    # without arguments every claim is checked. "verify.py 2 5" checks only claims 2 and 5.
    which = [int(s) for s in sys.argv[1:]] or sorted(CLAIMS)
    print("python", sys.version.split()[0], "numpy", np.__version__, "sympy", sp.__version__, "mpmath", mp.__version__)
    for n in which:
        random.seed(20261223+n)
        report(n, CLAIMS[n][0](), CLAIMS[n][1])
    allok = all(RESULT.values())
    print(("ALL CLAIMS PASS" if len(which) == len(CLAIMS) else "SELECTED CLAIMS PASS") if allok else "SOME CLAIM FAILED")
    sys.exit(0 if allok else 1)
