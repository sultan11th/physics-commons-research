"""Independent numerical attack, sharing no code with verify.py. Usage: python3 -I independent_test.py SEED SECONDS
(1) minimise the raw site term S (before the square is dropped) over p, t, y and compare with Proposition 2.
(2) minimise the cell cost J over the widths for random balanced orderings and compare with B(R)."""
import sys, time, warnings
import numpy as np
from scipy.optimize import minimize
warnings.simplefilter("ignore")   # rejected line-search steps can overflow
rng = np.random.default_rng(int(sys.argv[1])); T = float(sys.argv[2])
def consts(b):
    if b <= .5: return 3 - 3*b*b, -1., .25, 1.5*b*b, 9/4/(1+b)**2, 16*(1-b*b)/9
    k = 3 - 3*b + 3*b*b
    return k, b**3 - k*b, (7 - 6*b)/16, 1.5*b*(1-b), 1., 4*(1+b**3)/(1+b)**3
def pot(b, x):
    if x > 1: x = 1.
    return 1.5*b*b + 4.5*x*x - 4.5*x if b <= .5 else 4.5*x*x - 3*(1+b)*x + 4.5*b - 1.5 - 1.5*b*b
def S(v, b, k, A):
    p, t, y = np.exp(v[0]), np.exp(v[1]), v[2]
    z = y + (p+t)/2 - A*(p+t)/(2*p*t)
    return (p**3+t**3)/2 + 6*p*y*y + 6*t*z*z - k*(p+t)/2 - z*pot(b, t) + y*pot(b, p)
worst = {'slow': 9., 'fast': 9.}; n1 = 0; t0 = time.time()
while time.time() - t0 < T/2:
    b = rng.choice([rng.uniform(.01, 1), .5 + rng.normal(0, .01), 1 - rng.exponential(.02)]); b = min(max(b, .01), .9999)
    k, mb, c, h1, tm, B = consts(b); th = tm*rng.uniform(.001, 1) if rng.random() < .6 else min(tm, 1 + rng.normal(0, .05)); e = th - 1
    for typ, A, low in (('slow', th, 1-k+h1*e+c*e*e), ('fast', th*b*b, mb-h1*e-c*e*e)):
        x0 = [np.log(rng.choice([1, b, .5])*np.exp(rng.normal(0, .5))) for _ in 'pt'] + [rng.normal(0, .2)]
        o = minimize(S, x0, args=(b, k, A), method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-13, maxiter=1500))
        worst[typ] = min(worst[typ], o.fun - low); n1 += 1
print('site terms: %d minimisations, least slack slow %.2e fast %.2e' % (n1, worst['slow'], worst['fast']), flush=True)
def J(x, a2):
    w = np.exp(x - x.mean()); w /= w.mean(); m = len(w); g = 1/w
    D = a2*(g + np.roll(g, 1)); D /= D.mean()
    z = np.zeros(m)
    for i in range(1, m): z[i] = z[i-1] + (w[i]+w[i-1])/2 - D[i]
    z -= (w @ z)/m
    return (w**3).mean() + 12*(w*z*z).mean()
rat = 9.; n2 = 0; t0 = time.time()
while time.time() - t0 < T/2:
    b = rng.uniform(.03, .97); B = consts(b)[5]; m = 2*rng.integers(2, 13); half = m//2
    kind = rng.integers(3); a2 = np.r_[np.ones(half), np.full(half, b*b)]
    if kind == 0: a2 = rng.permutation(a2)
    if kind == 1: i, j = rng.integers(0, m, 2); a2[i], a2[j] = a2[j], a2[i]
    o = minimize(J, rng.normal(0, .6, m), args=(a2,), method='L-BFGS-B'); n2 += 1
    rat = min(rat, o.fun/B - 1)
print('cells: %d minimisations with 4 to 24 sites, least J/B - 1 = %.2e' % (n2, rat))
