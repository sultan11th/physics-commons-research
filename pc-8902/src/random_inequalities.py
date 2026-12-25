# Floating point sampling of the two key inequalities with exact regions (own formulas, no intervals).
import sys, numpy as np
np.seterr(all='ignore'); rng = np.random.default_rng(int(sys.argv[1])); N = 400000
def k(u, d): s = np.sqrt(u); return np.where(u < 1e-3, 1+u/3+u*u/5+u**3/7, np.log((1+s)**2/d)/(2*np.where(s == 0, 1, s)))
def kp(u, d): return np.where(u < .02, sum((n+1)/(2*n+3)*u**n for n in range(9)), (1/d-k(u, d))/(2*np.where(u == 0, 1, u)))
def K(u, d): s = np.sqrt(u); m = d/(1+s); return (1+s)*np.log(2/(1+s))+m*np.log(2/m)
low = [9, 9]; cnt = [0, 0]
for rep in range(12):
    al = rng.random(N)**rng.choice([1, 3, .2]); be = 1-al; ej = (k(al, be)-1)/al; eta = ej*rng.random(N)**rng.choice([.3, 1, 3]); tau = al*(1-be*eta)
    lo = np.zeros(N); hi = np.ones(N); q0 = lambda R, w: (tau*k(w+R, 1-w-R)-al*k(w+al*R, 1-w-al*R))
    def rs(w):
        lo = np.zeros(N); hi = 1-w
        for _ in range(70): m = (lo+hi)/2; g = q0(m, w) < 0; lo = np.where(g, m, lo); hi = np.where(g, hi, m)
        return (lo+hi)/2
    def D(w): R = rs(w); return R, K(w, 1-w)-K(w+al*R, 1-w-al*R)-tau*(K(w, 1-w)-K(w+R, 1-w-R))
    _, D0 = D(np.zeros(N)); x = 10**(-5*rng.random(N)*rng.integers(0, 2, N))*rng.random(N); w = 1-x; Rs, Dw = D(w); eps = al-tau
    for mode in (0, 1):
        R = Rs if mode else Rs+(x-Rs)*rng.random(N)**rng.choice([1, 4]); S = w+R; P = w+al*R; T = al+be*w; dS = x-R; dP = x-al*R; dT = be*x
        reg = (eps*K(w, x) >= D0+Dw) if mode else (eps*K(S, dS) >= D0)
        reg &= (dS > 1e-9) & (D0 > 1e-9) & (R > 0)
        a = tau*kp(S, dS); b = kp(P, dP); C2w = 2*w*be**2*kp(T, dT)+tau*k(S, dS)-k(P, dP)+be*k(T, dT)
        v = ((C2w*(a-al*al*b)/(2*w*be**2*a*b)-1)/(x*al))[reg]; low[mode] = min(low[mode], v.min()); cnt[mode] += v.size
print('seed', sys.argv[1], 'minimum of (relative slack)/(alpha(1-w)): off-axis %.4f (%d points), boundary %.4f (%d points)' % (low[0], cnt[0], low[1], cnt[1]))
