#!/usr/bin/env python3
"""Independent audit, part 2: small lengths, and random balanced masks in all three regimes.
For each random mask m the modal values are computed from exact primitives (no cell sums). Tested:
(a) small l: g, rho, xi-bound data and the loss bound Lam at random points, (b) the line bounds E<=A+Q delta for random masks."""
import sys, os, json, math, random
import numpy as np
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
import verify as V
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1); k = 2*math.pi; bad = 0; cnt = 0
n = np.arange(1, 6001); m_ = (n+2)*math.pi; x = m_-4/m_
for _ in range(80): x = m_-2*np.arctan(2/x)
nu = np.where(n % 2 == 0, m_, x); p = np.where(n % 2 == 0, 1, -1); q = np.where(p < 0, 2/nu, 0); wt = nu/(nu**2-k*k)
def hyp(t, l):
    t = np.atleast_1d(t)[:, None]; E = math.exp(-1/l); x, y = np.exp(-t/l), np.exp(-(1-t)/l); return l*(-x+y)/(1+E), l*(-x-y)/(1-E)      # primitives of e_c, e_s
def prim(t, l):
    c, s = hyp(t, l); t = np.atleast_1d(t)[:, None]; return wt/(1+l*l*nu**2)*((np.sin(nu*t)+q*np.cos(nu*t))/nu-np.where(p > 0, c, s))
def Fb(t, l): return hyp(t, l)[0][:, 0]-np.sin(k*np.atleast_1d(t))/k
def value(cuts, l): sg = np.where(np.arange(len(cuts)) % 2 == 0, -1., 1.); return sg@prim(cuts, l), float(sg@Fb(cuts, l))
def random_mask(l, base=None):
    """balanced union of 1..5 intervals: random cuts, one cut solved from the balance"""
    for _ in range(200):
        if base is not None: c = np.array(base)+np.r_[0, rng.normal(size=len(base)-1)]*10**rng.uniform(-4, -1)*min(1, .05/l**2); c = np.clip(c, 0, 1)
        else:
            j = rng.integers(1, 6); c = rng.uniform(0, 1, 2*j)
            if l > .5: c = np.where(rng.random(2*j) < .5, c*.1/l**2, 1-c*.1/l**2)
            if rng.random() < .5: c[0] = 0
            if rng.random() < .5: c[1] = 1
        c = np.sort(c); i = rng.integers(0, len(c))
        if c[i] in (0, 1): continue
        lo = c[i-1] if i else 0.; hi = c[i+1] if i+1 < len(c) else 1.; f = lambda x: value(np.r_[c[:i], x, c[i+1:]], l)[1]
        try: c[i] = brentq(f, lo, hi, xtol=1e-16)
        except ValueError: continue
        return c
    return None
cov = json.load(open(os.path.join(HERE, 'cover.json'))); lam = nu[0]; far = 0; near = 0; slack = 9
def test(l, w, p1, lines, scale, base, trials):
    """p1: true value of v(base candidate).w/|w| at this l. Orientation as in the proof is imposed by reflecting the mask"""
    global bad, cnt, slack, near, far
    N = len(w); W = w@w
    for tr in range(trials):
        c = random_mask(l, base if tr % 2 else None)
        if c is None: continue
        v = value(c, l)[0]*scale
        if (l <= .06 and v[0] < 0) or (l > .06 and (v[:N]*(p[:N] < 0))@w < 0): v = v*p
        full = np.zeros(len(v)); full[:N] = w; pr = v@full/math.sqrt(W); E = math.sqrt(max(v@v-pr*pr, 0)); d = 1-pr/p1; cnt += 1
        b = min(A+Q*d for A, Q in lines); o = E/p1 <= b+1e-9; bad += not o; slack = min(slack, b-E/p1); far += d > .3; near += d < .01
        if not o: print('LINE FAIL', l, c, d, E/p1, b)
def solve_cut(l, a, c): return brentq(lambda x: value(np.array([0, a, x, c]), l)[1], .5, c-1e-9, xtol=1e-16)
def p_ref(l, w, a, c, scale):
    v = value(np.array([0, a, solve_cut(l, a, c), c]), l)[0]*scale; return float(v[:len(w)]@w)/math.sqrt(w@w)
T = 60
for r in [cov['mid'][i] for i in rng.integers(0, len(cov['mid']), 14)]:
    g = cov['groups'][r[0]]; G = V.Grid(int(g[2]), V.grid_edges(g[0], int(g[3]))); i = {'want': 1}; ok, _ = V.box_mid(G, r[1], r[2], tuple(r[3:]), i); d = i['dump']; bad += not ok; l = rng.uniform(r[1], r[2]); a, b, c = r[3:]
    P1 = p_ref(l, d['w'], a, c, 1+l*l*lam*lam); o = d['p1'].lo <= P1 <= d['p1'].hi; cnt += 1; bad += not o; test(l, d['w'], P1, i['lines'], 1+l*l*lam*lam, [0, a, b, c], T)
print('middle: masks', cnt, 'failures', bad, 'smallest slack %.2e' % slack, 'near', near, 'far', far)
# small l
i = {'want': 1}; ok, _ = V.box_small(cov['small'][0], cov['small'][1], info=i); d = i['dump']; bad += not ok; N = d['N']; w = d['w']; c1 = cnt; slack = 9
sx = (np.arange(400000)+.5)/400000
for l in (.002, .0011, .0004):
    ec = np.exp(-sx/l)+np.exp(-(1-sx)/l); C = np.cos(k*sx)*(1-ec)/len(sx); cum = np.cumsum(C[200000:int(round((1-d['a'])*4e5))]); left = C[sx < d['a']].sum(); j1 = 200000+int(np.argmin(np.abs(left+cum[-1]-cum))); on = (sx < d['a']) | ((sx > sx[j1]) & (sx < 1-d['a'])); y = np.where(on, 1-ec, 0)/len(sx)
    M = 80; P1 = sum(w[r]*wt[r]*float((np.cos(nu[r]*sx)-q[r]*np.sin(nu[r]*sx))@y) for r in range(M))/math.sqrt(w@w); o = d['p1'].lo <= P1 <= d['p1'].hi; cnt += 1; bad += not o; test(l, w, P1, i['lines'], 1., [0, d['a'], 1-d['rb'], 1-d['a']], T)
print('small: masks', cnt-c1, 'failures', bad, 'smallest slack %.2e' % slack)
z, tau = d['z'], d['tau']; full = lambda x: np.r_[x, np.zeros(len(nu)-N)]; W = w@w
for _ in range(4000):
    j = rng.integers(0, len(d['tl'])); t = rng.uniform(d['tl'][j], d['tu'][j]); sd = rng.integers(0, 2); P = np.where(p < 0, 1-2*sd, 1); ph = wt*P*(np.cos(nu*t)-q*np.sin(nu*t)); f = -math.cos(k*t); S = d['sides'][sd]
    g = ph@full(w)-tau*f; u = ph-f*full(z); u = u-full(w)*(u@full(w))/W; o = S['g'].lo[j]-1e-13 <= g <= S['g'].hi[j]+1e-13 and math.sqrt(u@u) <= S['rho'][j]; cnt += 1; bad += not o
    if not o: print('SMALL CELL FAIL', j, t, sd)
# loss of the comparison temperature: L(T1)=int g(Ut-T1) by quadrature, against Lam
for l in (.002, .001, .0003):
    a = d['a']; Lb = lambda x: value(np.array([0, a, x, 1-a]), l)[1]; b2 = brentq(Lb, .5, .5+1.01*l); s = np.linspace(0, 1, 400001); ec = np.exp(-s/l)+np.exp(-(1-s)/l); H = lambda x0, x1: (lambda P: P)(0)
    def T_of(cuts):
        # free-space formula minus homogeneous solutions
        y = np.zeros_like(s)
        for x0, x1 in cuts: y += .5*(np.sign(s-x0)*(1-np.exp(-abs(s-x0)/l))-np.sign(s-x1)*(1-np.exp(-abs(s-x1)/l)))
        return y-y[0]*np.exp(-s/l)-y[-1]*np.exp(-(1-s)/l)
    T1 = T_of([(0, a), (b2, 1-a)]); trap = lambda y: float(np.sum(y[1:]+y[:-1])*(s[1]-s[0])/2); C = np.cos(k*s); fb = lambda x: trap(np.where((s < a) | ((s > x) & (s < 1-a)), 1-ec, 0)*C)
    grid = np.linspace(.5, .5+1.01*l, 400); b1 = grid[int(np.argmin([abs(fb(x)) for x in grid]))]; g = np.zeros_like(s); M = 120
    for v_, wv, pp, qq, ww in zip(nu[:M], wt[:M], p[:M], q[:M], w[:M]): g += ww*wv*(np.cos(v_*s)-qq*np.sin(v_*s))
    g += tau*np.cos(k*s); Ut = np.where((s < a) | ((s > b1) & (s < 1-a)), 1-ec, 0); L = trap(g*(Ut-T1)); cnt += 1; o = L <= d['Lam'] and .5 < b1 < .5+1.01*l and abs(b2-b1) <= 19*l*l+1.01*l/399+3e-6; bad += not o
    print('small: l=%g loss of comparison temperature %.3e, bound %.3e, b1-1/2=%.4f l, |b1-b2|/l^2=%.1f' % (l, L, d['Lam'], (b1-.5)/l, abs(b2-b1)/l**2))
# large l with extended reference vectors (blocks), masks near and far
for r in [cov['large'][i] for i in rng.integers(0, len(cov['large']), 3)]+[cov['large'][-1]]:
    i = {'want': 1}; ok, _ = V.box_large(*r, info=i); d = i['dump']; bad += not ok; s = rng.uniform(max(r[0], .02), max(r[1], .021)); 
    if not r[0] <= s <= r[1]: continue
    l = 1/math.sqrt(s); w = np.zeros(len(nu)); w[:d['N']] = d['w'][:d['N']]; aa = wt*(s+lam*lam)/(s+nu**2)*nu**2/2; keep = True
    for qn, bl in enumerate(d['BL']):
        sel = (np.abs(nu-bl[0]) <= bl[1]) & (p == bl[2]) & (n > d['N']); 
        if sel.any(): e = np.where(sel, aa, 0); w += d['w'][d['N']+qn]*e/float(V.block_alpha(bl, s, V.modes(1)[0][0]*V.modes(1)[0][0]).c)
    W = w@w; wn = math.sqrt(d['w']@d['w']); sc = (1+l*l*lam*lam)/s**3; c2 = cnt; xa, xb = r[2], r[3]
    b1 = brentq(lambda x: value(np.array([0, s*xa, 1-s*x, 1]), l)[1], xb*.9, xb*1.1, xtol=1e-16); P1 = float(value(np.array([0, s*xa, 1-s*b1, 1]), l)[0]@w)*sc/wn; o = d['p1'].lo*(1-1e-6) <= P1 <= d['p1'].hi*(1+1e-6); cnt += 1; bad += not o
    if not o: print('LARGE P1', r, l, P1, d['p1'].lo, d['p1'].hi)
    for tr in range(T):
        c = random_mask(l, [0, s*xa, 1-s*xb, 1] if tr % 2 else None)
        if c is None: continue
        v = value(c, l)[0]*sc
        if (v*(p < 0))@w < 0: v = v*p
        pr = v@w/wn; E = math.sqrt(max(v@v-(v@w)**2/W, 0)); dl = 1-pr/P1; cnt += 1; bb = min(A+Q*dl for A, Q in i['lines'] if math.isfinite(A)); o = E/P1 <= bb+1e-6; bad += not o
        if not o: print('LARGE LINE FAIL', r, l, c, dl, E/P1, bb)
    print('large: box', r[:2], 'masks', cnt-c2-1)
print('AUDIT 2', 'PASS' if bad == 0 else 'FAIL', 'comparisons', cnt)
