"""Floating point test of the two key inequalities, written from the definition of the action only.
It shares no formula and no code with verify.py.  Usage: python3 -I independent_test.py SEED N
For random radii (a,b) all plus contacts (y,u) of a point of radius x are found by bisection of F_+(x,y,u)=C_+ in u
(F_+ decreases in u) for a grid of y in [b,a]. Solutions with determinant D<ab are dropped: with F_+=C_+ they have
F_->C_-, so they cannot occur on a table with both circles.
Ellipse test: for each contact some later ellipse point x' violates F_-<=C_- for every offset between u and u+Delta.
Two step test: some (x1,theta) violates F_-<=C_- in both steps.  This is a test, not a proof."""
import sys
import numpy as np
np.seterr(all='ignore')
H = lambda u: np.arcsin(np.sqrt(u)/2)+np.sqrt(u*(4-u))/4
def F(x, y, u, s): e = 2*x*y*np.sin(u); q = x*x+y*y; return H(q+e)+H(np.maximum(q-e, 0))+s*x*y*np.cos(u)
def contacts(a, b, x, n=400):
    C = F(a, b, 0., 1); y = b+(a-b)*(np.linspace(0, 1, n)); y = np.unique(np.concatenate([y, b+(a-b)*np.linspace(0, 1, n)**4, a-(a-b)*np.linspace(0, 1, n)**4])); y = y[F(x, y, 0., 1) >= C]
    lo, hi = np.zeros(len(y)), np.full(len(y), np.pi/2)
    for _ in range(60): m = (lo+hi)/2; g = F(x, y, m, 1) >= C; lo = np.where(g, m, lo); hi = np.where(g, hi, m)
    m = x*y*np.cos(lo) >= a*b*(1-1e-12); return y[m], lo[m]          # F_+=C_+ and F_-<=C_- force D>=ab at a contact
def ellipse_test(a, b, x):
    y, u = contacts(a, b, x); Cm = F(a, b, 0., -1); t = np.arccos(np.clip(np.sqrt((a*a-x*x)/(a*a-b*b)), 0, 1)); th = np.arctan2(a*np.sin(t), b*np.cos(t)); best = np.full(len(y), -9.)
    for tt in t+(np.pi/2-t)*np.linspace(.01, 1, 100):
        xp = np.hypot(b*np.cos(tt), a*np.sin(tt)); De = np.arctan2(a*np.sin(tt), b*np.cos(tt))-th; v = np.min([F(xp, y, u+De*f, -1)-Cm for f in np.linspace(0, 1, 9)], axis=0); best = np.maximum(best, np.where(u+De < np.pi/2, v, -9))
    return best.min() if len(y) else np.inf, len(y)
def two_step_test(a, b):
    Cm = F(a, b, 0., -1); best = -9.; k = 2*a*b/(a*a+b*b)
    for X in (0., .25, .5, .75):
        x = np.sqrt((a*a+b*b)/2+(a*a-b*b)/2*X); y, u = contacts(a, b, x)
        for th in k*np.linspace(.15, 1.3, 60):
            s1 = F(a, x, np.linspace(0, np.pi/2-th, 9), -1).min()-Cm; v = np.min([F(a, y, u*f+th*g, -1)-Cm for f, g in ((1, 1), (1, .5), (1, 0), (.5, .5), (0, 0))], axis=0); s2 = np.where(u+th < np.pi/2, v, -9).min(); best = max(best, min(s1, s2))
    return best
def main():
    rng = np.random.default_rng(int(sys.argv[1])); N = int(sys.argv[2]); kF = lambda s: .8 if s < .15 else .74 if s < .25 else .66 if s < .4 else .62 if s < .55 else .6 if s < .75 else .56
    w1 = w2 = np.inf; n1 = n2 = c = 0; bad = []
    for _ in range(N):
        s, ka = rng.uniform(.05, .999), rng.uniform(.05, .999); K = 1-np.sqrt(1-s*s); d = ka*np.sqrt(1-s*s); a, b = np.sqrt(K*(1+d)), np.sqrt(K*(1-d))
        if ka <= kF(s):
            X = rng.uniform(-.97, .97); v, m = ellipse_test(a, b, np.sqrt(K*(1+d*X))); n1 += 1; c += m; w1 = min(w1, v)
            if v <= 0: bad.append(('ellipse', s, ka, X, v))
        else:
            v = two_step_test(a, b); n2 += 1; w2 = min(w2, v)
            if v <= 0: bad.append(('two step', s, ka, v))
    print(f"seed {sys.argv[1]}: ellipse test {n1} cases, {c} contacts, smallest excess {w1:.2e}. two step test {n2} cases, smallest excess {w2:.2e}. failures {len(bad)}", bad[:4])
main()
