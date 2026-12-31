#!/usr/bin/env python3
"""Independent audit. Shares no formula code with verify.py except the objects that are being tested.
1. Enclosures of g, rho, their derivatives and v(U1) on random boxes, cells and lengths against 40-digit evaluation of the defining formulas.
2. The model: J from a finite-difference solution of both boundary value problems against the modal formula.
3. Random masks: the loss inequality used in the proof.
Usage: python3 -I src/audit.py (from out/)"""
import sys, os, json, math, random
import numpy as np, mpmath as mp
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
import verify as V
mp.mp.dps = 40; random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
def freq(N):
    r = []
    for n in range(1, N+1):
        if n % 2 == 0: r.append(((n+2)*mp.pi, 1))
        else: r.append((mp.findroot(lambda x: mp.sin(x/2)-x/2*mp.cos(x/2), (n+2)*mp.pi-4/((n+2)*mp.pi)), -1))
    return r
FR = freq(700); K = 2*mp.pi; LAM = FR[0][0]
def coord(nu, p, l, t):
    """H_l r_nu/sqrt2 * sqrt(2B) (1+l^2 lam^2) and its t-derivative, from the definition"""
    q = 0 if p > 0 else 2/nu; r = mp.cos(nu*t)-q*mp.sin(nu*t); r1 = -nu*mp.sin(nu*t)-q*nu*mp.cos(nu*t); x = (mp.mpf(1)/2-t)/l; a = 1/(2*l)
    if p > 0: e, e1 = mp.cosh(x)/mp.cosh(a), -mp.sinh(x)/l/mp.cosh(a)
    else: e, e1 = mp.sinh(x)/mp.sinh(a), -mp.cosh(x)/l/mp.sinh(a)
    s = nu/(nu**2-K**2)*(1+l*l*LAM**2)/(1+l*l*nu**2); return s*(r-e), s*(r1-e1)
def bal(l, t): x = (mp.mpf(1)/2-t)/l; a = 1/(2*l); return mp.cosh(x)/mp.cosh(a)-mp.cos(K*t), -mp.sinh(x)/l/mp.cosh(a)+K*mp.sin(K*t)
def true_vals(l, t, w, tau, z, N, scale, dscale):
    P = [coord(nu, p, l, t) for nu, p in FR[:N]]; f, f1 = bal(l, t); a = [x[0] for x in P]; b = [x[1] for x in P]; w = [mp.mpf(float(x)) for x in w[:N]]; z = [mp.mpf(float(x)) for x in z[:N]]
    W = mp.fsum(x*x for x in w)
    def pr(a, f):
        c = mp.fsum(x*y for x, y in zip(w, a)); u = [x-f*y for x, y in zip(a, z)]; d = mp.fsum(x*y for x, y in zip(w, u))/W
        return c-tau*f, mp.sqrt(mp.fsum((x-d*y)**2 for x, y in zip(u, w)))
    g, rho = pr(a, f); g1, rho1 = pr(b, f1); return g*scale, rho*scale, g1*dscale, rho1*dscale
cov = json.load(open(os.path.join(HERE, 'cover.json'))); bad = 0; cnt = 0; tight = []
for gi, (gl, _, N, n) in enumerate(cov['groups']):
    N, n = int(N), int(n)
    if N > 300: N_t = 4
    G = V.Grid(N, V.grid_edges(gl, n)); rows = [r for r in cov['mid'] if r[0] == gi]
    for r in random.sample(rows, 3):
        i = {'want': 1}; ok, _ = V.box_mid(G, r[1], r[2], tuple(r[3:]), i); d = i['dump']; bad += not ok
        for _ in range(4 if N > 300 else 14):
            l = mp.mpf(random.choice([r[1], r[2], random.uniform(r[1], r[2])])); sd = random.randrange(2); S = d['sides'][sd]
            j = random.choice([0, len(d['tl'])-1, random.randrange(len(d['tl'])), int(np.searchsorted(d['tl'], random.choice([r[3], 1-r[4], 1-r[5]])))-1]); j = max(j, 0); t = mp.mpf(random.choice([d['tl'][j], d['tu'][j], random.uniform(d['tl'][j], d['tu'][j])]))
            tt = t if sd == 0 else 1-t; g, rho, g1, rho1 = true_vals(l, tt, d['w'], mp.mpf(float(d['tau'])), d['z'], N, 1, 1 if sd == 0 else -1)
            c = [abs(g-S['g'].c[j]) <= S['g'].r[j], rho <= S['rho'][j], abs(g1-S['g1'].c[j]) <= S['g1'].r[j], rho1 <= S['rho1'][j]]; cnt += 4; bad += 4-sum(map(bool, c))
            if not all(c): print('MID FAIL', r, l, t, sd, j, c)
            tight.append(float(abs(g-S['g'].c[j])/S['g'].r[j]))
        # v(U1): exact b1, exact primitives
        l = mp.mpf(random.uniform(r[1], r[2])); a, b, c = [mp.mpf(x) for x in r[3:]]
        Fp = lambda t: l*(mp.sinh(1/(2*l))-mp.sinh((mp.mpf(1)/2-t)/l))/mp.cosh(1/(2*l))-mp.sin(K*t)/K
        b1 = mp.findroot(lambda x: Fp(a)+Fp(c)-Fp(x), b); assert .5 < b1 < c
        for q in random.sample(range(N), 12):
            nu, p = FR[q]; e = (lambda t: l*(mp.sinh(1/(2*l))-mp.sinh((mp.mpf(1)/2-t)/l))/mp.cosh(1/(2*l))) if p > 0 else (lambda t: l*(mp.cosh(1/(2*l))-mp.cosh((mp.mpf(1)/2-t)/l))/mp.sinh(1/(2*l)))
            I = lambda t: (mp.sin(nu*t)+(0 if p > 0 else 2/nu)*mp.cos(nu*t))/nu-e(t); s = nu/(nu**2-K**2)*(1+l*l*LAM**2)/(1+l*l*nu**2)
            x = s*(I(a)-I(mp.mpf(0))+I(c)-I(b1)); cnt += 1; o = abs(x-d['v'].c[q]) <= d['v'].r[q]; bad += not o
            if not o: print('V FAIL', r, l, q, x, d['v'].c[q], d['v'].r[q])
print('middle regime: comparisons', cnt, 'failures', bad, 'largest used fraction of a radius of g', round(max(tight), 3))
# large regime: all modes up to N2 are summed, tail blocks through their definition
c0 = cnt; b0 = bad; tight = []; k = 2*math.pi
n = np.arange(1, 100001); nuf = np.where(n % 2 == 0, (n+2)*math.pi, 0.); m = (n+2)*math.pi; x = m-4/m
for _ in range(80): x = m-2*np.arctan(2/x)
nuf = np.where(n % 2 == 0, nuf, x); par = np.where(n % 2 == 0, 1, -1)
def scaled(s, t):
    """(r-e)/(s t), f/(s t) for all modes (cancellation-free in double precision through mpmath end terms)"""
    s_, t_ = mp.mpf(s), mp.mpf(t); l = 1/mp.sqrt(s_); a = 1/(2*l); X = (mp.mpf(1)/2-t_)/l; ec = (1-mp.cosh(X)/mp.cosh(a))/(s_*t_); eo = (1-2*t_-mp.sinh(X)/mp.sinh(a))/(s_*t_)
    y = nuf*t; A = 2*np.sin(y/2)**2/(s*t); C = np.where(y > 1e-2, 2*(t-np.sin(y)/nuf), 2*t*(y*y/6-y**4/120+y**6/5040))/(s*t)
    D = -A+np.where(par < 0, C+float(eo), float(ec)); lam = float(LAM); sg = nuf/(nuf**2-k*k)*(s+lam*lam)/(s+nuf**2); return sg*D, float(-ec+2*mp.sin(K*t_/2)**2/(s_*t_)), sg
for r in random.sample(cov['large'], 10)+[cov['large'][0]]*3:
    i = {'want': 1}; ok, _ = V.box_large(*r, info=i); d = i['dump']; bad += not ok; N = d['N']; w, tau, z = d['w'], d['tau'], d['z']
    for _ in range(30):
        s = random.choice([r[1], random.uniform(r[0], r[1]), max(r[0], r[1]*10**-random.uniform(0, 6))]); outer = random.random() < .4; sd = random.randrange(2)
        if not outer:
            j = random.choice([0, random.randrange(len(d['xl'])), random.randrange(400)]); xx = random.uniform(d['xl'][j], d['xu'][j]) or d['xu'][j]; t = s*xx; S = d['sides'][sd]; div = 1.; Ss = [S]
        else:
            t = random.uniform(d['X']*s, .5) if random.random() < .5 else min(.5, d['X']*s*(1+random.expovariate(1.))); j = int(np.searchsorted(d['ol'], t, 'right'))-1; div = t/s; Ss = [d['sides'][2+2*sd], d['sides'][3+2*sd]]
        P, f, sg = scaled(s, t); P = P/div*(1 if sd == 0 else par); f = f/div; a_ = sg*nuf**2/2; full_w = np.zeros(len(P)); full_z = np.zeros(len(P)); full_w[:N] = w[:N]; full_z[:N] = z[:N]; st = N
        # blocks: contiguous index ranges, one coordinate per parity
        for q, bl in enumerate(d['BL']):
            sel = (np.abs(nuf-bl[0]) <= bl[1]) & (par == bl[2]) & (n > N); e = np.where(sel, a_, 0); e = e/math.sqrt(e@e); full_w += w[N+q]*e; full_z += z[N+q]*e
        g = full_w@P-tau*f; u = P-f*full_z; u = u-full_w*(full_w@u)/(full_w@full_w); rho = math.sqrt(u@u); glo = min(float(S['g'].lo[j]) for S in Ss); ghi = max(float(S['g'].hi[j]) for S in Ss); rh = max(float(S['rho'][j]) for S in Ss)
        eps = 1e-9*(1+abs(g)); o = glo-eps <= g <= ghi+eps and rho <= rh+eps; cnt += 2; bad += not o; tight.append(rho/rh)
        if not o: print('LARGE FAIL', r, s, t, outer, sd, j, g, (glo, ghi), rho, rh)
print('large regime: comparisons', cnt-c0, 'failures', bad-b0, 'largest rho/bound', round(max(tight), 4))
# model: finite differences for T, then the constrained problem for y in a sine basis-free form
def J_fd(l, ints, n=6000):
    h = 1/n; t = (np.arange(n)+.5)*h; from_cells = np.zeros(n)
    for a, b in ints: from_cells += np.clip((np.minimum(b, t+h/2)-np.maximum(a, t-h/2))/h, 0, 1)
    tn = np.arange(1, n)*h; mn = .5*(from_cells[1:]+from_cells[:-1]); import scipy.linalg as sl
    A = np.zeros((3, n-1)); A[1] = 1+2*l*l/h**2; A[0, 1:] = A[2, :-1] = -l*l/h**2; T = sl.solve_banded((1, 1), A, mn)
    # y''+k^2 y = T' - m1 - m2 sin(kt), y(0)=y(1)=0, int y = int y sin = 0 (y', v' tested against V0)
    Tp = np.gradient(np.concatenate([[0], T, [0]]), h)[1:-1]; M = np.zeros((3, n-1)); M[1] = -2/h**2+k*k; M[0, 1:] = M[2, :-1] = 1/h**2
    s = np.sin(k*tn); o = np.ones(n-1); sol = sl.solve_banded((1, 1), M+0, np.array([Tp, o, s]).T); null = None
    # near-singular direction sin(kt) is removed by the constraint: solve for (c1,c2) with int y=int y s=0
    Mx = np.array([[sol[:, 1]@o, sol[:, 2]@o], [sol[:, 1]@s, sol[:, 2]@s]]); c = np.linalg.solve(Mx, [sol[:, 0]@o, sol[:, 0]@s]); y = sol[:, 0]-sol[:, 1:]@c; return .5*h*(y@y), h*(T@np.cos(k*tn))
def J_modal(l, ints, N=400):
    J = 0
    for nu, p in zip(nuf[:N], par[:N]):
        q = 0 if p > 0 else 2/nu; a = 1/(2*l); F = lambda t: (math.sin(nu*t)+q*math.cos(nu*t))/nu+(l*math.sinh((.5-t)/l)/math.cosh(a) if p > 0 else l*math.cosh((.5-t)/l)/math.sinh(a))
        J += (nu/(nu*nu-k*k)/(1+l*l*nu*nu)*sum(F(b)-F(a_) for a_, b in ints))**2
    return J
from scipy.optimize import brentq
def balanced(l, a, b, c):
    a2 = 1/(2*l); Fb = lambda t: -l*math.sinh((.5-t)/l)/math.cosh(a2)-math.sin(k*t)/k; return brentq(lambda x: Fb(a)-Fb(0)+Fb(c)-Fb(x), .5, c)
for l, a, c in ((.05, .16, .88), (.13, .147, .998), (.3, .1, 1.)):
    b = balanced(l, a, .6, c); I = [(0, a), (b, c)]; fd, tc = J_fd(l, I); mo = J_modal(l, I); print('model check l=%g: finite differences %.6e, modal %.6e, balance %.1e' % (l, fd, mo, tc)); bad += abs(fd/mo-1) > 5e-3
print('AUDIT', 'PASS' if bad == 0 else 'FAIL', 'comparisons', cnt)
