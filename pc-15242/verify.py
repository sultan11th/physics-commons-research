#!/usr/bin/env python3
"""Checker for the bulk moment constant of the Gaussian beta ensemble.
Usage: python3 -I verify.py            (all claims, one core)
       python3 -I verify.py 2 5        (selected claims only)
Claims 1 and 4 are limits. They are proved in proof.md (claim 1 given Theorem A of arXiv:2611.02205).
For them PASS means numerical evidence at finite sizes, not a proof."""
import sys, math, time
from fractions import Fraction as F
from math import comb
import numpy as np
from scipy.special import hyp1f1, gammaln, roots_genlaguerre, roots_hermitenorm
from scipy.ndimage import spline_filter1d, map_coordinates

# ---------------------------------------------------------------- constants
def log_A(beta, g):
    """log of lim N^(-r) prod_{j<N} Gamma(1+bj)Gamma(1+g+bj)/Gamma(1+g/2+bj)^2"""
    b = beta/2
    def S(n):
        j = np.arange(n)*b
        return math.fsum(gammaln(1+j)+gammaln(1+g+j)-2*gammaln(1+g/2+j))-g*g/(2*beta)*math.log(n)
    v = [S(100*2**i) for i in range(6)]
    for p in range(1, 6): v = [(2**p*v[i+1]-v[i])/(2**p-1) for i in range(len(v)-1)]
    return v[0]

def log_K(beta, g):
    r = g*g/(2*beta); c = .5-1/beta
    return (r-g/2)*math.log(math.pi)-g*c*math.log(4/math.pi)+log_A(beta, g)

def log_barnes(al, u):
    """log G_al(1+u), G_al(u+1)=Gamma(1+al u)G_al(u), G_al(1)=1, by its product limit"""
    b = 1/al
    def S(n):
        j = np.arange(n)*b
        return (math.fsum(gammaln(1+j)-gammaln(1+u+j)+u*math.log(b))+u*gammaln(n)
                + al*u*(u+1)/2*math.log(n)+gammaln(1+u)+u*math.log(al))
    v = [S(100*2**i) for i in range(6)]
    for p in range(1, 6): v = [(2**p*v[i+1]-v[i])/(2**p-1) for i in range(len(v)-1)]
    return v[0]

def normalise(beta, g, z, N, L):
    """from log E prod|z-x_j|^g to log of E|Phi_N|^g/((N rho)^r m^(g c))"""
    r = g*g/(2*beta); c = .5-1/beta; q = math.sqrt(1-z*z); rho = 2/math.pi*q; m = 2/(math.pi*q)
    L += g*(.25*math.log(2*N/math.pi)+N*math.log(2*math.sqrt(N))-N*z*z-.5*gammaln(N+1))
    return L-r*math.log(N*rho)-g*c*math.log(m)

def D3(H, g):
    """the combination that kills g and g^2"""
    return H[g]-g*(4-g)/4*H[2]-g*(g-2)/8*H[4]

# ---------------------------------------------------------------- Gaussian ensemble, real power, tridiagonal model
def absmom(mu, g):
    mu = np.abs(mu); out = np.empty_like(mu); s = mu < 12
    out[s] = 2**(g/2)*math.exp(gammaln((1+g)/2)-gammaln(.5))*hyp1f1(-g/2, .5, -mu[s]**2/2)
    t = mu[~s]; tot = np.ones_like(t); c = 1.0
    for i in range(1, 8):
        c *= (g-2*i+2)*(g-2*i+1)/(2*i); tot += c*t**(-2.0*i)
    out[~s] = t**g*tot
    return out

def gamma_rule(a, n):
    if a < 100:
        x, w = roots_genlaguerre(n, a-1); return x, w/w.sum()
    k = np.arange(n); e = np.sqrt(k[1:]*(k[1:]+a-1))
    x, v = np.linalg.eigh(np.diag(2*k+a)+np.diag(e, 1)+np.diag(e, -1)); return x, v[0]**2

def gbe_log_moment(beta, g, z, N, M=1024, nb=16, na=16):
    lam = z*math.sqrt(2*beta*N); ph = np.arange(M)*math.pi/M; c, s = np.cos(ph), np.sin(ph); logs = 0.0
    xb, wb = roots_hermitenorm(nb); wb = wb/wb.sum(); G = lambda k: beta*k/2
    xa, wa = gamma_rule(G(N-1), na); f = np.zeros(M); cc = np.where(np.abs(c) < 1e-9, 1e-9, c)
    for x, w in zip(xa, wa):
        f += w*np.abs(cc)**g*absmom(lam-x/math.sqrt(G(N-1))*s/cc, g)
    for k in range(N-2, -1, -1):
        cf = spline_filter1d(f, order=5, mode='grid-wrap'); r2 = math.sqrt(G(k+1))
        if k == 0:
            A = (lam-xb)[None, :, None]; B = np.full_like(A, r2); W = wb[None, :, None]
        else:
            xa, wa = gamma_rule(G(k), na)
            A = (lam*c)[:, None, None]-c[:, None, None]*xb[None, :, None]-s[:, None, None]*xa[None, None, :]/math.sqrt(G(k))
            B = np.broadcast_to((r2*c)[:, None, None], A.shape); W = wb[None, :, None]*wa[None, None, :]
        q = np.arctan2(B, A) % math.pi
        val = map_coordinates(cf, [q.ravel()*M/math.pi], order=5, mode='grid-wrap', prefilter=False).reshape(q.shape)
        f = (((A*A+B*B)/r2**2)**(g/2)*val*W).reshape(q.shape[0], -1).sum(1)
        mx = f.max(); f = f/mx; logs += g/2*math.log(G(k+1))+math.log(mx)
    return logs+math.log(f[0])-N*g/2*math.log(2*beta*N)

def gbe_even(beta, P, z, N):
    """log E prod(z-x_j)^P, P even, linear recursion for the moments of (D_n, D_{n-1})"""
    lam = z*math.sqrt(2*beta*N); gm = [1, 0, 1, 0, 3, 0, 15]
    mu = [sum(comb(i, l)*lam**(i-l)*(-1)**l*gm[l] for l in range(i+1)) for i in range(P+1)]
    m = np.zeros(P+1); m[P] = 1; ls = 0.0
    for n in range(1, N+1):
        k = beta*(n-1)/2; ga = [1.0]
        for i in range(P): ga.append(ga[-1]*(k+i))
        new = np.array([sum(comb(i, l)*mu[l]*(-1)**(i-l)*ga[i-l]*m[l+P-i] for l in range(i+1)) for i in range(P+1)])
        sc = np.abs(new).max(); m = new/sc; ls += math.log(sc)
    return ls+math.log(m[P])-N*P/2*math.log(2*beta*N)

# ---------------------------------------------------------------- circular Jacobi chain, exact
def poch(a, k):
    r = F(1)
    for i in range(k): r *= a+i
    return r

def chain_exact(n, b, delta, ch, sh, P, wrong=False):
    """E(2p_n)^P for x_{j+1}=Rot(h)B_j x_j, x_0=(1/2,0), exact rationals"""
    st = [F(0)]*(P+1); st[P] = F(1, 2**P)
    for j in range(n):
        m = b*j; nu = 2*m+2*delta+(2 if wrong else 0); A = m+2*delta+1
        def EU(i, l):
            if j == 0: return F(int(l == 0))
            return poch(F(A), i)*poch(F(m), l)/poch(F(A+m), i+l)
        def ET(i, l):
            return poch(F(nu+1, 2), i//2)*poch(F(1, 2), l//2)/poch(F(nu, 2)+1, (i+l)//2)
        new = [sum((comb(P-i, l)*F(2)**P*ET(P-l, l)*EU(i, P-i-l)*st[i+l] for l in range(0, P-i+1, 2)), F(0)) for i in range(P+1)]
        st = [sum((comb(i, a)*ch**a*(-sh)**(i-a)*comb(P-i, d)*sh**d*ch**(P-i-d)*new[a+d]
                   for a in range(i+1) for d in range(P-i+1)), F(0)) for i in range(P+1)]
    return st[P]*2**P

def direct_exact(n, beta, delta, ch, sh, P):
    """the same moment from the definition of the ensemble, as a constant term with Gaussian rationals"""
    wr, wi = ch*ch-sh*sh, 2*ch*sh
    def mul(a, b):
        r = {}
        for e, (x, y) in a.items():
            for f, (u, v) in b.items():
                g = tuple(i+j for i, j in zip(e, f)); X, Y = r.get(g, (F(0), F(0)))
                r[g] = (X+x*u-y*v, Y+x*v+y*u)
        return r
    def e(*idx):
        v = [0]*n
        for i, s in idx: v[i] += s
        return tuple(v)
    W = {e(): (F(1), F(0))}; two = (F(2), F(0)); neg = (F(-1), F(0))
    for i in range(n):
        for _ in range(delta): W = mul(W, {e(): two, e((i, 1)): neg, e((i, -1)): neg})
        for k in range(i):
            for _ in range(beta//2): W = mul(W, {e(): two, e((i, 1), (k, -1)): neg, e((i, -1), (k, 1)): neg})
    Z = W[e()][0]
    for i in range(n):
        for _ in range(P//2): W = mul(W, {e(): two, e((i, 1)): (-wr, wi), e((i, -1)): (-wr, -wi)})
    assert W[e()][1] == 0
    return W[e()][0]/Z

# ---------------------------------------------------------------- one step of the chain in the elliptic frame
def jac_rule(A, B, n):
    """nodes 1-U and weights for U ~ Beta(A,B)"""
    a, b = B-1, A-1; k = np.arange(n, dtype=float); s = 2*k+a+b
    with np.errstate(all='ignore'): omd = 1-(b*b-a*a)/(s*(s+2))
    omd[0] = 2*(a+1)/(a+b+2); k = k[1:]; s = 2*k+a+b
    if n > 1:
        omd[1:] = (2*(a+1)*(a+b)+4*k*(k+a+b+1))/(s*(s+2))   # 1-d without cancellation
        e = 4*k*(k+a)*(k+b)*(k+a+b)/(s*s*(s+1)*(s-1)) if n > 2 or a+b > 0 else np.array([0.])
        e[0] = 4*(1+a)*(1+b)/((2+a+b)**2*(3+a+b))
    y, v = np.linalg.eigh(np.diag(omd)-np.diag(np.sqrt(e), 1)-np.diag(np.sqrt(e), -1)); return y/2, v[0]**2

def psi_rule(nu, n):
    """nodes sin(psi) and weights for the density cos^nu"""
    l = nu/2; k = np.arange(1, n, dtype=float); e = k*(k+2*l-1)/(4*(k+l)*(k+l-1))
    y, v = np.linalg.eigh(np.diag(np.sqrt(e), 1)+np.diag(np.sqrt(e), -1)); return y, v[0]**2

def frame(m, delta, ch):
    sh = math.sqrt(1-ch*ch); X = 2*m+2*delta+1; sig = 2*math.sqrt(m*(m+2*delta+1))/X; tau = math.sqrt(1+(2*delta+1)/m)
    ct = ch/sig; st = math.sqrt(1-ct*ct); return sh, sig, tau, ct, st, (ch/tau-complex(ct, st))/sh

def step_data(b, j, delta, ch):
    """mu, nu as arrays over quadrature nodes, with weights: y' = sig e^{i th}(y+mu y+nu conj y)"""
    m = b*j; sh, sig, tau, ct, st, a = frame(m, delta, ch); _, _, tau1, _, _, a1 = frame(m+b, delta, ch)
    T, wu = jac_rule(m+2*delta+1, m, 14); S, wp = psi_rule(2*m+2*delta, 14)
    U = 1-T[None, :]; T = T[None, :]; S = S[:, None]; C = np.sqrt(1-S*S)
    # xhat' = diag(1,1/tau1) Rot(h) B diag(1,tau) xhat ; images of the two basis vectors
    def img(p, q):
        x, y = p, tau*q; X = 2*C*U*x; Y = -2*S*x+2*C*T*y
        return a1*(ch*X-sh*Y)+(sh*X+ch*Y)/tau1
    e1, e2 = img(1., 0.), img(0., 1.)                 # y' as a function of (p,qhat)
    # p = (y-conj y)/(2i Im a), qhat = y-a p
    k = 1/(2j*a.imag); rot = sig*complex(ct, st)
    mu = ((e1-a*e2)*k+e2)/rot-1; nu = -(e1-a*e2)*k/rot
    return mu, nu, wp[:, None]*wu[None, :], sh, st

def one_step(b, j, delta, ch, g, k, l):
    """coefficient of e^{-2il phi} in E[(1+w)^{g/2+k}(1+conj w)^{g/2-k}], w = mu+nu e^{-2i phi}"""
    mu, nu, W, _, _ = step_data(b, j, delta, ch); n = 32; tot = 0
    for q in range(n):
        x = 2*math.pi*q/n; w = 1+mu+nu*np.exp(-1j*x)
        tot += np.exp(1j*l*x)*np.sum(W*np.abs(w)**g*(w/np.abs(w))**(2*k))/n
    return tot

def ab_v(b, j, delta, ch):
    mu, nu, W, sh, st = step_data(b, j, delta, ch); E = lambda f: np.sum(W*f)
    a = E(mu.real)-.5*E((mu*mu).real); bb = .25*E((mu*mu).real+abs(mu)**2+abs(nu)**2); v = E(2*mu.imag**2+abs(nu)**2)
    return a, bb, v, sh, st

# ---------------------------------------------------------------- circular Jacobi moments, floating point
def cj_even(b, delta, ch, P, ns):
    """log E|Phi_n|^P for n in ns, P even, float recursion in the scaled frame"""
    sh = math.sqrt(1-ch*ch); m0 = np.zeros(P+1); m0[P] = 2.0**-P; st = m0; ls = 0.0; out = {}; tau = 1.0
    cb = [[comb(i, a) for a in range(P+1)] for i in range(P+1)]
    I = np.arange(P+1)
    for j in range(max(ns)):
        m = b*j; A = m+2*delta+1; tau1 = math.sqrt(1+(2*delta+1)/(m+b)); hn = m+delta
        u = [1.0]; t = [1.0]; tt = A+m
        def EU(i, l):
            if j == 0: return float(l == 0)
            r = 1.0
            for q in range(i): r *= (A+q)/(tt+q)
            for q in range(l): r *= (m+q)/(tt+i+q)
            return r
        def ET(i, l):
            r = 1.0
            for q in range(l//2): r *= (.5+q)/(hn+1+q)
            for q in range(i//2): r *= (hn+.5+q)/(hn+1+l//2+q)
            return r
        et = {l: ET(P-l, l) for l in range(0, P+1, 2)}
        new = [sum(cb[P-i][l]*2.0**P*et[l]*EU(i, P-i-l)*tau**(P-i-l)*st[i+l] for l in range(0, P-i+1, 2)) for i in range(P+1)]
        # rotation, then qhat = q/tau1
        R = [0.0]*(P+1)
        for i in range(P+1):
            for a in range(i+1):
                x = cb[i][a]*ch**a*(-sh)**(i-a)
                for d in range(P-i+1): R[i] += x*cb[P-i][d]*sh**d*ch**(P-i-d)*new[a+d]
            R[i] /= tau1**(P-i)
        sc = max(map(abs, R)); st = [x/sc for x in R]; ls += math.log(sc); tau = tau1
        if j+1 in ns: out[j+1] = ls+math.log(st[P])+P*math.log(2)
    return out

def cj_real(b, delta, ch, g, n, M=1024, q1=14):
    """log E|Phi_n|^g, any real g>0, backward transfer operator on the phase"""
    sh = math.sqrt(1-ch*ch); ph = np.arange(M)*math.pi/M; c, s = np.cos(ph), np.sin(ph); logs = 0.0; cf = None
    tau = lambda j: math.sqrt(1+(2*delta+1)/(b*j)) if j else 1.0
    for j in range(n-1, -1, -1):
        m = b*j; last = j == n-1
        S, wp = psi_rule(2*m+2*delta, 300 if last else q1); C = np.sqrt(1-S*S)
        T, wu = jac_rule(m+2*delta+1, m, 24 if last else q1) if j else (np.array([0.]), np.array([1.]))
        p, q = (c, s) if j else (np.array([1.]), np.array([0.]))
        sc = 2*math.sqrt(m*(m+2*delta+1))/(2*m+2*delta+1) if j else 1.0
        X = 2*p[:, None, None]*C[None, :, None]*(1-T)[None, None, :]/sc
        Y = (-2*S[None, :, None]*p[:, None, None]+2*C[None, :, None]*T[None, None, :]*tau(j)*q[:, None, None])/sc
        A = ch*X-sh*Y; B = (sh*X+ch*Y)/tau(j+1)
        if last: val = np.abs(A)**g
        else:
            an = np.arctan2(B, A) % math.pi
            val = (A*A+B*B)**(g/2)*map_coordinates(cf, [an.ravel()*M/math.pi], order=5, mode='grid-wrap', prefilter=False).reshape(an.shape)
        f = np.einsum('ijk,j,k->i', val, wp, wu); mx = f.max(); f = f/mx; logs += g*math.log(sc)+math.log(mx)
        if j: cf = spline_filter1d(f, order=5, mode='grid-wrap')
    return logs+math.log(f[0])

# ================================================================ claims
def claim1():
    """non-even powers in the Gaussian ensemble against K, by the tridiagonal model"""
    ok = True
    for beta, g, z in [(1, 1, .5), (1, 3, .5), (4, 1, .5), (1.4, 2.5, .8), (3, .5, .3)]:
        v = [normalise(beta, g, z, N, gbe_log_moment(beta, g, z, N))-log_K(beta, g) for N in (50, 100, 200, 400)]
        good = abs(v[-1]) < .035 and max(abs(v[2]), abs(v[3])) < .75*max(abs(v[0]), abs(v[1]))
        # negative control: the constant with Gamma(1+g)/Gamma(1+g/2)^2 left out
        bad = abs(v[-1]+gammaln(1+g)-2*gammaln(1+g/2)) > 3*abs(v[-1]); ok &= good and bad
        print('   beta=%g gamma=%g z=%g  log(ratio/K) at N=50,100,200,400:' % (beta, g, z), ' '.join('%+.5f' % x for x in v), good, 'control', bad)
    x = gbe_log_moment(3, 2, .4, 60); y = gbe_even(3, 2, .4, 60); ok &= abs(x-y) < 1e-6
    print('   transfer operator against exact recursion at gamma=2: %.1e' % abs(x-y)); return ok

def claim2():
    ok = True
    for n, beta, delta, P in [(1, 2, 1, 2), (2, 2, 1, 2), (2, 4, 2, 4), (3, 2, 1, 4), (3, 4, 1, 2), (3, 2, 3, 2)]:
        for ch, sh in [(F(3, 5), F(4, 5)), (F(5, 13), F(12, 13))]:
            d = direct_exact(n, beta, delta, ch, sh, P); ok &= chain_exact(n, beta//2, delta, ch, sh, P) == d
            ok &= chain_exact(n, beta//2, delta, ch, sh, P, wrong=True) != d
    print('   12 exact equalities and 12 negative controls (wrong angle law):', ok); return ok

def claim3():
    ok = True; worst = 0; wv = 99; wc = 0; ctl = 0
    for b in (.5, 1., 2.):
        for N, delta in [(100, 1e3), (100, 1e6), (100, 1e9)]:
            z = .6; ch = math.sin(z*math.sqrt(8*b*N/delta)/2)
            for j in (60, 100, 1000, 10**4, 10**5, 10**6, 10**7):
                a, bb, v, sh, st = ab_v(b, j, delta, ch)
                for g in (.5, 1., 3.):
                    l0 = one_step(b, j, delta, ch, g, 0, 0)-1; worst = max(worst, abs(l0-g*a-g*g*bb)*j**1.5)
                    for k in (1, 2, 3):
                        lk = one_step(b, j, delta, ch, g, k, 0)-1; worst = max(worst, abs((lk-l0).real+k*k*v)*j**1.5/(1+k)**4)
                        ctl = max(ctl, abs((lk-l0).real+k*k*v/2)*j**1.5/(1+k)**4)
                wv = min(wv, v*8*(2*b)*j*st*st/3)
                wc = max(wc, abs(one_step(b, j, delta, ch, 1., 0, 2))*j, abs(one_step(b, j, delta, ch, 1., 0, 1))*j)
    print('   max |remainder| j^1.5/(1+k)^4 = %.3f (control with v/2: %.0f), min v_j/(3/(8 beta j sin^2 theta)) = %.3f, max |coupling| j = %.3f' % (worst, ctl, wv, wc))
    ok &= worst < 6 and ctl > 60 and wv > 1 and wc < 20
    # exact second moments used in the proof
    for m, dl in [(F(3), F(7)), (F(1, 2), F(40)), (F(9), F(1, 3))]:
        A = m+2*dl+1; EU, EU2 = A/(A+m), A*(A+1)/((A+m)*(A+m+1)); z1 = EU2/EU**2-1
        ET2 = m*(m+1)/((A+m)*(A+m+1)); z2 = ET2/(1-EU)**2-1
        ok &= z1 == m/(A*(A+m+1)) and z2 == A/(m*(A+m+1)) and (EU-EU2)/(EU*(1-EU))-1 == -1/(A+m+1)
    return ok

def claim4():
    ok = True
    print('   power 6 combined with powers 2 and 4, difference between size n and size N, max over n up to 20000:')
    for beta, z in [(1, .5), (2, .7), (4, .5)]:
        res = []
        for N in (50, 200):
            for delta in (N**2//2, N**3//10):
                ch = math.sin(z*math.sqrt(4*beta*N/delta)/2); ns = [N, 2*N, 5*N, 20*N, 5000, 20000] if N == 200 else [N, 2*N, 5*N, 20*N, 5000]
                L = {P: cj_even(beta/2, delta, ch, P, ns) for P in (2, 4, 6)}
                d = [D3({P: L[P][n] for P in L}, 6) for n in ns]; res.append(max(abs(x-d[0]) for x in d))
        good = max(res[2:]) < .7*max(res[:2]); ok &= good
        print('   beta=%g z=%g  N=50: %.4f %.4f  N=200: %.4f %.4f' % (beta, z, *res), good)
    v = []
    for N in (20, 80):
        delta = 10*N; ch = math.sin(.6*math.sqrt(8*N/delta)/2)
        L = {g: [cj_real(1., delta, ch, g, n) for n in (N, 4*N)] for g in (1, 2, 4)}
        v.append(D3({g: L[g][1]-L[g][0] for g in L}, 1))
    ref = cj_even(1., 200, .3, 4, [40])[40]; ok &= abs(ref-cj_real(1., 200, .3, 4, 40)) < 1e-6
    ok &= abs(v[1]) < .5*abs(v[0]); print('   power 1, beta=2, n=4N: N=20 %.5f, N=80 %.5f' % tuple(v)); return ok

def claim5():
    ok = True
    for beta in (.7, 1, 2, 3, 4, 7.3):
        for p in (1, 2, 3):
            t = math.log(comb(2*p, p))+sum(gammaln(1+2*i/beta)-gammaln(1+2*(i+p)/beta) for i in range(1, p+1))
            ok &= abs(t-log_A(beta, 2*p)) < 1e-8
        for g in (.5, 1, 2, 3.7):
            al = 2/beta; t = gammaln(1+g)-2*gammaln(1+g/2)+2*log_barnes(al, g/2)-log_barnes(al, g); ok &= abs(t-log_A(beta, g)) < 1e-7
            ok &= abs(log_barnes(al, g+1)-log_barnes(al, g)-gammaln(1+al*(1+g))) < 1e-7
    print('   closed product at even powers and Barnes form of A:', ok)
    for beta in (1, 2, 4):
        for P in (2, 4):
            v = [normalise(beta, P, .3, N, gbe_even(beta, P, .3, N))-log_K(beta, P) for N in (100, 400, 1600)]
            good = abs(v[2]) < .12 and abs(v[2]) < .7*abs(v[0]); ok &= good
            print('   beta=%g gamma=%d z=0.3 log(ratio/K):' % (beta, P), ' '.join('%+.5f' % x for x in v), good)
    pr = 2*log_barnes(1, 1)-math.log(math.pi)-log_barnes(1, 2)
    print('   beta=2, gamma=2: K = %.10f, formula (10) as we read it gives %.10f = 1/(2 pi)' % (math.exp(log_K(2, 2)), math.exp(pr)))
    ok &= abs(log_K(2, 2)) < 1e-9 and abs(pr+math.log(2*math.pi)) < 1e-9; return ok

if __name__ == '__main__':
    note = {1: ' numerical evidence for the limit, proof in proof.md', 4: ' numerical evidence for the limit, proof in proof.md'}
    sel = [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5]; allok = True
    for i in sel:
        t = time.time(); r = bool(globals()['claim%d' % i]()); allok &= r
        print('CLAIM %d: %s' % (i, 'PASS' if r else 'FAIL'), '(%.0f s)' % (time.time()-t)+note.get(i, ''), flush=True)
    sys.exit(0 if allok else 1)
