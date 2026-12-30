"""search for certificates: python3 find.py KIND EXP  [J_exponent K width]
sqrt: n=m^2, r=m=10^EXP. half: n=2*10^EXP, r=n/2. fifth: n=5*10^EXP, r=n/5. low: n=10^EXP, r=n^0.3"""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bracket import *
from math import isqrt
import time
kind, e = sys.argv[1], int(sys.argv[2])
if kind == 'sqrt': m = 10**e; n = m*m; r = m
elif kind == 'half': n = 2*10**e; r = n//2
elif kind == 'fifth': n = 5*10**e; r = 10**e
else: n = 10**e; r = 10**(3*e//10)     # kind 'low'
v = Fr(r)*(1-Fr(r, n))
Lam = mp.log(mpf(n)**2/r)
sv = mp.sqrt(mpf(v.numerator)/v.denominator)
ths = 1 - mp.log(2*mp.pi)/2 + mp.log(1-mpf(r)/n)/2
def pth(th):
    lam = sv*(mp.sqrt(Lam)+mpf(th)/mp.sqrt(Lam)); D = 10**(len(str(n))+12)
    return Fr(int((mpf(r)-lam)/n*D), D) if len(str(n)) < 40 else Fr(r*D//n - int(lam*(D//n)), D)
h = sv/mp.sqrt(Lam)
W = float(sys.argv[5]) if len(sys.argv) > 5 else 0.05
Jx = float(sys.argv[3]) if len(sys.argv) > 3 else 0.75
J = int(h**mpf(Jx)); eta = Fr(1, max(200, min(10**6, int(mp.sqrt(J)/ (1000 if e<40 else 10**5)))))
K0 = int(sys.argv[4]) if len(sys.argv) > 4 else 200
q = 4*int(min(J, 10**9)//4)
t0 = time.time()
l = 2*K0+5
while (l*mp.log(mpf(n-r-l)) - mp.loggamma(l+1) - (2*K0+4.01)*mp.log(mpf(n+1))) < 1: l += 1
def up(th):
    p = pth(th); return upper_ok(n, r, p, K0, J, q, eta, l)
ell = 2
while True:
    d = int(h*mpf(5)/10**4/ell) if e >= 40 else int(h/200/ell)
    if d > 2*ell and (ell-1)*mp.log(mpf(d-ell)/ell) > 5.01*mp.log(n): break
    ell += 1
    assert ell < 400
s = int(min(h/10**4, mp.sqrt(h)*1000))
def low(th):
    p = pth(th)
    x = mpf(1); g1 = int(h)           # refine g1 around h (mean-field minimum)
    return any(lower_ok(n, r, p, int(h*mpf(c)/100), d, ell, s) for c in (100, 103, 106, 97, 109))
def bis(f, a, b, tol):   # f(a) true, f(b) false
    assert f(a) and not f(b), (f(a), f(b))
    while abs(b-a) > tol:
        c = (a+b)/2
        if f(c): a = c
        else: b = c
    return a
print(kind, e, 'h', mp.nstr(h, 5), 'J', mp.nstr(mpf(J), 4), 'q', q, 'eta', eta, 'ell', ell, 'd', mp.nstr(mpf(d),4), 's', s, 'theta*', mp.nstr(ths, 8), flush=True)
a = bis(low, float(ths)+W, float(ths)-W, 2e-4); print('low side ok at theta', a, time.time()-t0, flush=True)
b = bis(up, float(ths)-W, float(a), 2e-4); print('up side ok at theta', b, time.time()-t0, flush=True)
g = [int(h*mpf(c)/100) for c in (100, 103, 106, 97, 109) if lower_ok(n, r, pth(a), int(h*mpf(c)/100), d, ell, s)][0]
pm, pp = pth(a), pth(b)
fmt = lambda x: '%d/%d' % (x.numerator, x.denominator)
json.dump(dict(name='%s_1e%d' % (kind, e), n=str(n), r=str(r), p_minus=fmt(pm), p_plus=fmt(pp),
  lower=dict(g1=str(g), d=str(d), ell=ell, s=str(s)), upper=dict(K=K0, J=str(J), q=str(q), eta=fmt(eta), l=l)),
  open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../runs/cert_%s_%d.json' % (kind, e)), 'w'))
