#!/usr/bin/env python3
"""Checker for the late-return theorem of the two-beam matrix H_n.
Run: python3 -I verify.py      (numpy, scipy, sympy, mpmath, one core)
Optional: python3 -I verify.py 1 2 runs only the listed claims (4 and 5 run together).
CLAIM 1 is an exact symbolic check. CLAIMS 2 to 5 are numerical tests of statements whose proofs are in proof.md.
A PASS there means only that the printed numbers satisfy the printed criterion. The criteria use the exponents and
leading terms of proof.md and no fitted number. They do not prove an asymptotic statement. Exception: the enclosures of
eps_1, eps_2, K_1, K_2 used in Theorem C are proved here by interval arithmetic."""
import sys, time
import numpy as np, sympy as sp, mpmath as mp
from scipy.linalg import eigh_tridiagonal
from scipy.special import loggamma, digamma, airy, zeta
T0 = time.time(); ok = {}
def line(k, good, txt):
    ok[k] = bool(good); print(f"CLAIM {k}: {'PASS' if good else 'FAIL'} {txt}", flush=True)
b = np.euler_gamma + np.log(2); d = (7*zeta(3)/4)**(1/3); VP = 2 - np.pi
phi = lambda E: -E*np.log(2) + 2*np.imag(loggamma(.5 - .5j*E))
dphi = lambda E: -np.log(2) - np.real(digamma(.5 + .5j*E))
rho = lambda E: .5/np.cosh(np.pi*E/2)

# ---------------------------------------------------------------- claim 1, exact
def claim1():
    T, E, n = sp.symbols('T E n', real=True); I = sp.I; zero = lambda e: sp.cancel(sp.together(sp.expand(e))) == 0
    z = (1 + I*T)/(1 - I*T); f = sp.symbols('f0:3')            # f, f', f'' as independent symbols
    def d1(e): return sp.diff(e, T) + sp.diff(e, f[0])*f[1] + sp.diff(e, f[1])*f[2]
    D = lambda e: -I*(1 + T**2)/2*d1(e)
    u = f[0]; Du = D(u); DDu = D(Du)
    Hu = z*(u + Du - (Du + DDu)/n) + (Du - (DDu - Du)/n)/z - 2*DDu/n
    r = []
    r.append(zero(Hu - E*u - ((1+T**2)/n*f[2] - I*(1-T**2)*f[1] + (z-E)*f[0])))               # (1.2)
    w1 = n*(1-T**2)/(2*(1+T**2)); w2 = sp.diff(w1, T)                                        # omega', omega''
    g1 = f[1] + I*w1*f[0]; g2 = f[2] + 2*I*w1*f[1] + (I*w2 - w1**2)*f[0]                      # e^{-i om} d^k (e^{i om} f)
    Q = n**2*(1-T**2)**2/(4*(1+T**2)**2) + n*(1-T**2)/(1+T**2)**2 - n*E/(1+T**2)
    r.append(zero((1+T**2)/n*g2 - I*(1-T**2)*g1 + (z-E)*f[0] - (1+T**2)/n*(f[2] + Q*f[0])))   # (1.3)
    lF = -I/(1-I*T) + (-1+I*E)/(2*(1+T)) - (-1-I*E)/(2*(1-T))                                 # F'/F
    r.append(zero(-I*(1-T**2)*lF + z - E))                                                    # (1.4)
    # matrix entries: Hhat z^k has coefficients a_{k-1}, a_k and -2k^2/n, and a vanishes at -1 and n
    k = sp.symbols('k'); a = lambda q: (q+1)*(1-q/n)
    r.append(zero((k+1)*(1-k/n) - a(k)) and zero(k*(1-(k-1)/n) - a(k-1)) and a(-1) == 0 and a(n) == 0)
    Qbad = Q + n*E/(1+T**2)/100                                                              # negative control
    neg = not zero((1+T**2)/n*g2 - I*(1-T**2)*g1 + (z-E)*f[0] - (1+T**2)/n*(f[2] + Qbad*f[0]))
    line(1, all(r) and neg, f"exact reduction to f''+Qf=0, four symbolic identities {r}, altered potential rejected: {neg}")

# ---------------------------------------------------------------- claim 2, glued approximate modes
def cgam(E): return np.exp(loggamma(.5 + .5j*E))
def weberU(a, xi):
    """U(ia, xi e^{-i pi/4}) and its xi-derivative from the Taylor series of w''+(xi^2/4-a)w=0."""
    A = 1j*a; e = np.exp(-1j*np.pi/4)
    c = np.zeros(160, complex)
    c[0] = np.sqrt(np.pi)*np.exp(-(A/2+.25)*np.log(2) - loggamma(.75 + A/2))
    c[1] = -np.sqrt(np.pi)*np.exp(-(A/2-.25)*np.log(2) - loggamma(.25 + A/2))*e
    for k in range(158): c[k+2] = (a*c[k] - (c[k-2]/4 if k >= 2 else 0))/((k+1)*(k+2))
    return np.polynomial.polynomial.polyval(xi, c), np.polynomial.polynomial.polyval(xi, c[1:]*np.arange(1, 160))
def step(s):
    s = np.clip(s, 0, 1); return s**3*(10-15*s+6*s*s), 30*s*s*(1-s)**2, 60*s*(1-s)*(1-2*s)
def mode(n, E, gfac=1.0):
    X = n**-.4; a = E/2; al = n*(1-np.pi/2)
    gam = gfac*np.exp(-np.pi*E/4 + 1j*al + 1j*a*np.log(4*n))*np.sqrt(2*np.pi)/cgam(E)
    C = 1j*np.exp(-1j*np.pi/8 - np.pi*a/4 + 1j*(al/2 - np.pi/4))*2**(-.5+1j*a)*n**(.25+.5j*a)
    kap = lambda T: (T*T-1)/(T*T+1)
    def fs(T):
        p = (-1+1j*E)/2; q = (-1-1j*E)/2
        pre = np.where(T < 1, np.exp(np.pi*E/4), 1j*np.exp(-np.pi*E/4))/np.sqrt(2)
        G = pre*np.exp(p*np.log(1+T) + q*np.log(abs(1-T)))
        l1 = p/(1+T) - q/(1-T); l2 = -p/(1+T)**2 - q/(1-T)**2; G1 = G*l1; G2 = G*(l2+l1*l1)
        ph = np.exp(.5j*n*(T - 2*np.arctan(T)))
        F0 = (1-1j*T)*G; F1 = (1-1j*T)*G1 - 1j*G; F2 = (1-1j*T)*G2 - 2j*G1
        return ph*F0, ph*(F1 + .5j*n*kap(T)*F0), ph*F2
    def g(T):
        x = T-1; s = abs(x)/X - 1; o = fs(T); L = T < 1
        o = [np.where(L, v + gam*np.conj(v), v) for v in o]
        G = o[0].copy(); R = o[2].copy(); i = s < 1
        if i.any():
            xi = x[i]; Ti = T[i]; V, V1 = weberU(a, np.sqrt(n)*xi)
            dQ = n*n*(kap(Ti)**2 - xi**2)/4 + n*(1-Ti**2)/(1+Ti**2)**2 - n*E*(1/(1+Ti**2) - .5)
            M = [C*V, C*np.sqrt(n)*V1, C*V*dQ]; c0, c1, c2 = step(s[i]); c1 = c1*np.sign(xi)/X; c2 = c2/X**2
            fin = s[i] > 0
            df = [np.where(fin, o[j][i] - M[j], 0) for j in range(3)]
            G[i] = M[0] + c0*df[0]; R[i] = M[2] + c0*df[2] + c2*df[0] + 2*c1*df[1]
        return G, R
    xs, ws = np.polynomial.legendre.leggauss(16)
    y = np.geomspace(2*X, 1, 60)[::-1]; left = [0.0]
    for hi, lo in zip(y[:-1], y[1:]):
        k = max(1, int(np.ceil(n*(hi-lo)*hi/8))); left += list(1 - hi + (hi-lo)*np.arange(1, k+1)/k)
    grid = np.array(left + list(1 + X*np.linspace(-2, 2, 81)[1:]) + list(1 + np.geomspace(2*X, 1e6, 400)[1:]))
    hw = np.diff(grid)/2; mid = (grid[1:]+grid[:-1])/2
    T = (mid[:, None] + hw[:, None]*xs).ravel(); W = (hw[:, None]*ws).ravel()
    G, R = g(T); u = np.exp(.5j*n*(2*np.arctan(T) - T))*G
    norm2 = 2/np.pi*np.sum(W*abs(G)**2/(1+T*T)); res = np.sqrt(2/np.pi*np.sum(W*abs(R)**2*(1+T*T)))/n
    u0 = 2/np.pi*np.sum(W*u.real/(1+T*T))
    pred = (np.log(8*n) + dphi(E))/(2*np.pi*rho(E))
    return res/np.sqrt(norm2), abs(norm2/pred - 1), abs(u0 - 1), abs(gam.imag/gam)
def solve(L, al, j):
    E = (2*np.pi*j - al)/L
    tol = 1e-13 + 1e-15*np.max(np.abs(2*np.pi*j) + abs(al))/L            # rounding level of the residual
    for _ in range(80):
        st = (E*L + phi(E) + al - 2*np.pi*j)/(L + dphi(E)); E = E - st
        if np.max(np.abs(st)) < tol: return E
    raise RuntimeError("Newton iteration did not converge")
def claim2():
    """Lemma 6 bounds three errors by const(E)*n^(-1/5). Criterion: the largest n^(1/5)-scaled error over the energies does
    not increase from the first to the last n. Control: with a coefficient wrong by 10 percent the scaled residual increases."""
    ns = (1000, 8000, 64000, 512000); es = (-3, -2, -1, 0, .5, 1, 2, 3); sup = []; bad = []; real = True
    for n in ns:
        L = np.log(8*n); al = n*VP; row = []
        for E0 in es:
            E = solve(L, al, np.round((E0*L + phi(E0) + al)/(2*np.pi))); q = mode(n, E); row.append([x*n**.2 for x in q[:3]])
            real &= q[3] < 1e-7
            if E0 == .5: bad.append(mode(n, E, 1.1)[0]*n**.2)
        sup.append(np.max(row, axis=0))
        print(f"   n={n:6d}, largest value over 8 energies, times n^0.2: residual/norm {sup[-1][0]:.3f}, |norm ratio-1| {sup[-1][1]:.3f}, |u_0-1| {sup[-1][2]:.3f}; wrong coefficient, residual {bad[-1]:.3f}")
    good = real and all(sup[-1] <= sup[0]); neg = bad[-1] > bad[0]
    line(2, good and neg, f"numerical test of the glued modes: the three errors times n^0.2 do not increase from n=1000 to 512000, |E|<3.5; coefficient wrong by 10 percent fails this test: {neg}")

# ---------------------------------------------------------------- claim 3, exact spectrum
def rulesum(L, al, t, W=14.0):
    j = np.arange(np.ceil((-W*L+phi(-W)+al)/(2*np.pi)), np.floor((W*L+phi(W)+al)/(2*np.pi))+1)
    E = solve(L, al, j); w = 2*np.pi*rho(E)/(L+dphi(E))
    # t is a uniform grid: t = t0 + (K*i1 + i2)*dt, so the sum is one matrix product
    K = int(np.ceil(np.sqrt(len(t)))); dt = (t[-1]-t[0])/(len(t)-1); i = np.arange(K)
    c = w*np.exp(-1j*np.mod(t[0]*E, 2*np.pi))
    A = ((np.exp(-1j*np.outer(i*K*dt, E))*c)@np.exp(-1j*np.outer(E, i*dt))).ravel()[:len(t)]
    return E, w, A
def claim3():
    """Criterion: location, weight and scaled return errors decrease at every step and fall at least like n^(-1/10), the
    exponent of Section 5, from n=1000 to 64000. Control: the rule with log(4n) fails this."""
    good = True; rows = []; bads = []; s = np.linspace(-3, 2, 201)
    for n in (1000, 4000, 16000, 64000):
        k = np.arange(n+1.); m = int(np.floor(np.log(n))); L = np.log(8*n); t = m*(L+b) + d*m**(1/3)*s
        lam, v = eigh_tridiagonal(-2*k*k/n, (k[:-1]+1)*(1-k[:-1]/n), select='v', select_range=(-9, 9))
        w = v[0]**2; A = np.exp(-1j*np.outer(t, lam))@w; E, wr, B = rulesum(L, n*VP, t)
        i = abs(E) < 4; near = np.array([np.argmin(abs(lam-e)) for e in E[i]])
        eE = max(abs(lam[near]-E[i])); eW = max(abs(w[near]/wr[i]-1)); one = abs(near.size - np.sum(abs(lam) < 4))
        q = m**(2/3)*max(abs(abs(A)**2-abs(B)**2)); miss = 1-w.sum()
        print(f"   n={n:6d} |E|<4: max location error {eE:.2e}, max relative weight error {eW:.2e}; missing weight {miss:.1e}; scaled p error {q:.2e}")
        good &= one <= 1 and miss < 1e-5; rows.append((eE, eW, q))
        Bn = rulesum(np.log(4*n), n*VP, t)[2]; bads.append(m**(2/3)*max(abs(abs(A)**2-abs(Bn)**2)))
    fall = 64**-.1; rows = np.array(rows)
    good &= bool(np.all(np.diff(rows, axis=0) < 0) and np.all(rows[-1] <= fall*rows[0]))
    neg = not (np.all(np.diff(bads) < 0) and bads[-1] <= fall*bads[0])
    print("   scaled p error of the rule with log(4n):", " ".join(f"{x:.2f}" for x in bads))
    line(3, good and neg, f"numerical test of the explicit spectral measure against exact spectra: all errors decrease and fall at least like n^-0.1; rule with log(4n) rejected: {neg}")

# ---------------------------------------------------------------- claims 4 and 5, large m
def constants():
    """Interval enclosures of eps_q and K_q for q=1,2 from the series (0.1) and its derivative. For a decreasing f the tail
    sum over k>=N of f(k+1/2) lies between the integrals of f from N+1/2 and from N-1/2 to infinity."""
    iv = mp.iv; iv.dps = 40; mp.mp.dps = 40; N = 1500; us = [iv.mpf(2*k+1)/2 for k in range(N)]
    hull = lambda lo, hi: iv.mpf([lo.a, hi.b])
    def psi(E):
        y2 = (E/2)**2; S = iv.mpf(0)
        for u in us: S += y2/(u*(u*u+y2))
        tail = lambda c: iv.log(1 + y2/(c*c))/2
        return S + hull(tail(iv.mpf(2*N+1)/2), tail(iv.mpf(2*N-1)/2))
    def dpsi(E):
        y = E/2; S = iv.mpf(0)
        for u in us: S += y*u/(u*u+y*y)**2
        tail = lambda c: y/(2*(c*c+y*y))
        return S + hull(tail(iv.mpf(2*N+1)/2), tail(iv.mpf(2*N-1)/2))
    f = lambda E: mp.euler + 2*mp.log(2) + mp.re(mp.digamma(mp.mpc(.5, E/2)))
    out = []
    for q, x in ((1, .92), (2, 2.17)):
        e = mp.findroot(lambda E: f(E)-q, x); w = mp.mpf(10)**-8; lo, hi = iv.mpf(e-w), iv.mpf(e+w)
        assert psi(lo).b < q < psi(hi).a                                  # psi increases, so eps_q lies in [e-w, e+w]
        E = iv.mpf([e-w, e+w]); c = iv.exp(iv.pi*E/2); out.append((E, 1/(c + 1/c)**2/dpsi(E)))
    return out
def inside(x, lo, hi): return mp.iv.mpf(lo).b < x.a and x.b < mp.iv.mpf(hi).a
def claims45():
    """Two leading orders of (6.6) with (7.2): err = m^(-1/6) X + m^(-1/3) |W|^2, X = 2(pi/d)Ai(s) sum_q cos(q al) R_q and
    W = sum_q e^{iq al} R_q, |R_q| <= A_q = 2 sqrt(2 pi K_q). q=1,2,3 are kept.
    Claim 4: m^(1/6) sup|err| <= 2(pi/d)max|Ai| sum|cos(q al)|A_q + m^(-1/6)(sum A_q)^2, for every m and phase al.
    Claim 5: (a) the relative mean-square distance of err from these two orders is at most m^(-1/6),
    (b) |mean square - limit| <= m^(-1/3)|I|(sum A_q)^4, the a priori size of the square of the second order."""
    (e1, k1), (e2, k2) = constants()
    enc = inside(e1, '0.9211', '0.9212') and inside(e2, '2.1658', '2.1659') and inside(k1, '0.0399', '0.0400') and inside(k2, '0.00218', '0.00219')
    pos = (k1 - 4*k2).a > 0                                                 # then K_1 x + K_2 (2x-1)^2 >= K_2 on [0,1]
    def outw(x, k):                                                        # rounded outward to k decimals
        lo = int(mp.floor(mp.mpf(x.a)*10**k)); hi = int(mp.ceil(mp.mpf(x.b)*10**k)); f = lambda v: f"{v//10**k}.{v%10**k:0{k}d}"
        return f"[{f(lo)}, {f(hi)}]"
    print("   interval enclosures: eps_1", outw(e1, 6), "eps_2", outw(e2, 6), "K_1", outw(k1, 7), "K_2", outw(k2, 7))
    u = np.arange(100000) + .5
    dpsi = lambda E: np.sum(E/2*u/(u*u+E*E/4)**2) + E/4/len(u)**2
    def inv(Y, x):
        for _ in range(60): x = x - (b - dphi(x) - Y)/dpsi(x)
        return x
    ep = [inv(q, x) for q, x in ((1, .92), (2, 2.17), (3, 5.67))]
    Kf = [rho(e)**2/dpsi(e) for e in ep]; Aq = [2*np.sqrt(2*np.pi*k) for k in Kf]
    s = np.linspace(-2, 1, 1501); w = np.full(1501, s[1]-s[0]); w[[0, -1]] /= 2; Ai = airy(s)[0]; Ai2 = Ai**2
    maxAi = airy(-1.018792971647471)[0]; g4 = g5 = True; negs = []
    def R(q, m, L):                                                        # leading term of (7.2) at the true stationary point
        Y = (q*(L+b) - d*m**(1/3)*s)/(m+q); x = np.full(len(s), ep[q-1])
        for _ in range(12): x = x - (b - dphi(x) - Y)/dps(x)
        return 2*rho(x)*np.sqrt(2*np.pi*m/((m+q)*dps(x)))*np.cos((m+q)*(Y*x - (b*x - phi(x))) - np.pi/4)
    def dps(x):                                                            # psi'(E) = -Im(trigamma((1+iE)/2))/2 by recurrence and asymptotics
        z = .5 + .5j*x; S = 0
        for _ in range(12): S = S + 1/z**2; z = z + 1
        return -np.imag(S + 1/z + 1/(2*z**2) + 1/(6*z**3) - 1/(30*z**5) + 1/(42*z**7) - 1/(30*z**9))/2
    g5 &= max(abs(dps(np.array(ep)) - [dpsi(e) for e in ep])) < 1e-9
    for lam in (1e2, 1e3, 1e4, 1e5):
        m = int(lam); L = lam + np.log(8); t = m*(L+b) + d*m**(1/3)*s; Rs = [R(q, m, L) for q in (1, 2, 3)]
        for al in (0.3, np.pi/2, 2.5, 4.0):
            A = rulesum(L, al, t, 9.0)[2]; err = m**(2/3)*abs(A)**2 - (np.pi/d)**2*Ai2
            sup = m**(1/6)*abs(err).max(); D = m**(1/3)*np.sum(w*err**2)
            cs = [np.cos((q+1)*al) for q in range(3)]
            top = 2*np.pi/d*maxAi*sum(abs(c)*a for c, a in zip(cs, Aq)) + m**(-1/6)*sum(Aq)**2
            pr = 16*np.pi**3/d**2*sum(c*c*k for c, k in zip(cs, Kf))*np.sum(w*Ai2); tol = m**(-1/3)*3*sum(Aq)**4
            two = 2*m**(-1/6)*np.pi/d*Ai*sum(c*x for c, x in zip(cs, Rs)) + m**(-1/3)*abs(sum(np.exp(1j*(q+1)*al)*x for q, x in enumerate(Rs)))**2
            rel = np.sqrt(np.sum(w*(err-two)**2)/np.sum(w*err**2))
            print(f"   log n={lam:.0f} phase {al:.2f}: m^(1/6)*sup error {sup:.3f} (at most {top:.3f}), mean square {D:.4f} (limit {pr:.4f}, allowed distance {tol:.4f}), relative distance from two orders {rel:.4f} (allowed {m**(-1/6):.4f})")
            g4 &= sup <= top
            g5 &= abs(D-pr) <= tol and rel <= m**(-1/6)
            if lam == 1e5:
                Ab = rulesum(L, al, t + 0.1*m, 9.0)[2]                      # centre with b+0.1
                negs.append((m**(1/6)*abs(m**(2/3)*abs(Ab)**2 - (np.pi/d)**2*Ai2).max() > top, abs(D - 2*pr) > tol))
    n4 = all(x[0] for x in negs); n5 = all(x[1] for x in negs)
    line(4, g4 and n4, f"numerical test on the explicit measure: m^(1/6)*sup error on [-2,1] stays below the two-order bound computed from (6.6), log n = 1e2 to 1e5; centre with b+0.1 rejected: {n4}")
    line(5, g5 and enc and pos and n5, f"constants of Theorem C proved by interval arithmetic: {enc and pos}; numerical test of the two-order formula and of the mean-square law; doubled limit rejected: {n5}")
want = set(map(int, sys.argv[1:])) or {1, 2, 3, 4, 5}
for ks, fn in (({1}, claim1), ({2}, claim2), ({3}, claim3), ({4, 5}, claims45)):
    if ks & want:
        t1 = time.time(); fn(); print(f"seconds for claims {sorted(ks)}: {time.time()-t1:.0f}", file=sys.stderr)
need = len(want | {4, 5}) if want & {4, 5} else len(want)
print("python", sys.version.split()[0], "numpy", np.__version__, "sympy", sp.__version__, "mpmath", mp.__version__)
good = all(ok.values()) and len(ok) == need
print(("ALL PASS" if need == 5 else f"PASS for the selected claims {sorted(ok)}") if good else "SOME CLAIM FAILED"); print(f"seconds: {time.time()-T0:.0f}", file=sys.stderr)
sys.exit(0 if good else 1)
