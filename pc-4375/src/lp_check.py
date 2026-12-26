"""Independent finite-gap linear programs: maximise 2c/g_{1,0} over a grid of states, all su and st constraints up to n_max.
The constraint columns come from numerical Taylor coefficients of the dispersion kernels, not from the formulas of the proof."""
import sys, numpy as np
from scipy.optimize import linprog
from numpy.polynomial import legendre as Lg, polynomial as Po
def legc(J, m):                      # Taylor coefficients of P_J(1+2X), by the three-term recurrence
    a = np.zeros(m+1); a[0] = 1; b = a.copy(); b[1:2] += 2
    if J == 0: return a
    for j in range(1, J):
        t = np.zeros(m+1); t[1:] = 2*b[:-1]
        a, b = b, ((2*j+1)*(b+t)-j*a)/(j+1)
    return b
def column(J, nmax):                 # at x=1, order by order
    c = legc(J, nmax); out = []; sg = (-1)**J
    from math import comb
    for n in range(2, nmax+1):
        for a in range(1, (n-1)//2+1): out.append((n, c[n-a]-c[a]))
        for k in range(1, n//2+1):
            lo = sum((c[n-a] if a else 1.0)*(-1)**(n-a)*comb(n-a, k-a) for a in range(k+1))
            hi = sg*(c[n-k]+sum(c[i]*(-1)**(n-i)*comb(n-i, k) for i in range(n-k+1)))
            out.append((n, lo-hi))
    return out
lim = {3: (0.75, 6.0), 4: (0.75, 6.0)}
for nmax in (3, 4):
    lam, K = lim[nmax]
    for X0 in (4., 20., 100.):
        Js = list(range(1, 40))+[int(40*1.12**k) for k in range(60)]
        Js = sorted(set(Js+[j+1 for j in Js if j >= 40])); xs = X0*np.concatenate([[1], 10**np.linspace(.02, 5, 180)])
        cols = []; cost = []
        for J in Js:
            col = column(J, nmax)
            for x in xs:
                if J*(J+1)/x > (60 if nmax % 2 else 20000) or (x > 50*X0 and J*(J+1)/x < .5): continue
                v = np.array([w/x**(n-1) for n, w in col]); s = max(1.0, np.abs(v).max()); cols.append(v/s); cost.append(1/s)
        rho = np.array([w for n, w in column(1, nmax)])
        r = linprog(cost, A_eq=np.array(cols).T, b_eq=-rho, method='highs')
        val = 2/(1+r.fun) if r.status == 0 else float('nan')
        up = 2/(1+2*(1-lam)/(1+K/X0))+2/X0**2
        print(f"n_max={nmax} M'^2={X0:g}: LP b2^2 (heavy f=0) = {val:.6f}, V^2 = {2/(3-2*lam):.6f}, proved upper bound = {up:.6f}, consistent: {val <= up+1e-6}", flush=True)
