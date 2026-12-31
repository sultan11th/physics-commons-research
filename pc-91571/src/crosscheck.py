#!/usr/bin/env python3
"""Cross-check of the model with published numbers (floating point, not part of the proof).
Three numbers: min A_c at l=1 (issue 15857), and for l to infinity the limit of l^-8 min A_c and the ratio of the two widths (note thermal.md of the proposers).
The cuts are optimised here. The reference cuts stored in cover.json are not optimal and are shown for comparison.
Usage: python3 -I src/crosscheck.py (from out/)"""
import sys, os, json, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import verify as V
import mpmath as mp
mp.mp.dps = 50; cov = json.load(open(os.path.join(os.path.dirname(V.__file__), 'cover.json')))
def Ac(l, a, b, N=800):
    """mask [0,a]u[b,1], b corrected by balance. The tail of the mode sum is close to c1/N+c2/N^2 and is removed by extrapolation"""
    l, a, b = mp.mpf(l), mp.mpf(a), mp.mpf(b); K = 2*mp.pi
    ec = lambda x: l*(mp.sinh(mp.mpf(1)/2/l)-mp.sinh((mp.mpf(1)/2-x)/l))/mp.cosh(1/(2*l)); es = lambda x: l*(mp.cosh(mp.mpf(1)/2/l)-mp.cosh((mp.mpf(1)/2-x)/l))/mp.sinh(1/(2*l))
    bal = lambda x: ec(x)-mp.sin(K*x)/K
    c = mp.findroot(lambda c: bal(a)+bal(c), 1-b); J = mp.mpf(0); part = {}
    for n in range(1, N+1):
        nu = (n+2)*mp.pi if n % 2 == 0 else mp.findroot(lambda x: mp.sin(x/2)-x/2*mp.cos(x/2), (n+2)*mp.pi-4/((n+2)*mp.pi)); p = 1 if n % 2 == 0 else -1; q = 0 if p > 0 else 2/nu
        P = lambda x: (mp.sin(nu*x)+q*(mp.cos(nu*x)-1))/nu-(ec(x) if p > 0 else es(x))
        J += (nu/(nu**2-K**2)/(1+l*l*nu*nu)*(P(a)+p*P(c)))**2
        if n in (N//4, N//2, N): part[n] = J
    e1 = 2*part[N//2]-part[N//4]; e2 = 2*part[N]-part[N//2]; J = (4*e2-e1)/3
    return 1/mp.sqrt(J), a, c
def best(l, a, b, h=mp.mpf('1e-3'), N=800):
    """minimum of A_c over the first cut a (the other cut follows from balance): repeated parabola fit"""
    a = mp.mpf(a)
    for _ in range(4):
        y = [Ac(l, a*(1+j*h), b, N)[0] for j in (-1, 0, 1)]; a = a*(1+h*(y[0]-y[2])/(2*(y[0]-2*y[1]+y[2]))); h = h/10
    return Ac(l, a, b, N)
r = cov['mid'][-1]; A, a, c = best(1, r[3], r[4]); print('optimised cuts, l=1: A_c = %.1f (published bracket 481000 to 483000)' % float(A))
x = cov['large'][0]; l = mp.mpf(10)**4; b = 1-mp.mpf(x[3])/l**2
A, a, c = Ac(l, x[2]/l**2, b); print('reference cuts of the first large box (not optimal), l=10000: A_c/l^8 = %.2f, width ratio %.5f' % (float(A/l**8), float(a/c)))
A, a, c = best(l, x[2]/l**2, b); print('optimised cuts, l=10000: A_c/l^8 = %.2f (published bracket 326565 to 326567), width ratio %.5f (published bracket 0.5235 to 0.5236)' % (float(A/l**8), float(a/c)))
