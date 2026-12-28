# Floating point sanity test of the rigidity lemma (not part of the proof).
# A balanced star at p in an open off-diagonal cell. Unknown: Z at p, at the neighbours and on small rings round p.
# All pair inequalities are imposed, the rods are tight, and the largest possible |Z(p)-Z(q)| is computed.
import sys, numpy as np
from scipy.optimize import linprog
S = np.array([[16,1,4],[4,16,1],[1,4,16]], float)
def L(a, t): return S[a,0]*min(t,1)+S[a,1]*max(0,min(t-1,1))+S[a,2]*max(0,t-2)
def U(a, X): return np.array([L(a,X[0]), L(a,X[1])])
rng = np.random.default_rng(int(sys.argv[1])); s = 4.5
def star(cell, mats):
    while True:
        lo = np.array(cell, float); p = lo+rng.uniform(.3,.7,2); q = [lo+rng.uniform(0,1,2) for _ in mats[:-1]]; g = rng.uniform(.3,1,len(q))
        need = sum(gi*(U(a,p)-U(a,x)) for gi,a,x in zip(g,mats,q)); a = mats[-1]; K = np.array([S[a,cell[0]],S[a,cell[1]]])
        last = p+need/(3*K)
        if all(lo <= last) and all(last <= lo+1): return p, q+[last]
def spread(cell, mats, eps, p, q):
    pts = [p]+q+[np.array([3.,0]), np.array([0,3.])]
    for e in ([eps] if eps else []):
        for k in range(24): pts.append(p+e*np.array([np.cos(np.pi*k/12), np.sin(np.pi*k/12)]))
    n = len(pts); H, D = len(q)+1, len(q)+2; A = []; Ae = []
    for i in range(n):
        for j in range(i):
            for a in range(3):
                d = U(a,pts[i])-U(a,pts[j]); r = np.zeros(2*n); r[2*i:2*i+2] = d; r[2*j:2*j+2] = -d; A.append(r/np.abs(d).max())
    for k, a in enumerate(mats):
        d = U(a,p)-U(a,q[k]); r = np.zeros(2*n); r[0:2] = d; r[2*k+2:2*k+4] = -d; Ae.append(r/np.abs(d).max())
    b = [(0,1),(0,s)]*n; b[2*H], b[2*H+1], b[2*D], b[2*D+1] = (1,1), (s,s), (0,0), (0,0); best = 0
    for k in range(len(q)):
        for c in range(2):
            for sg in (1,-1):
                o = np.zeros(2*n); o[c] = sg; o[2*k+2+c] = -sg
                r = linprog(o, A_ub=np.array(A), b_ub=np.zeros(len(A)), A_eq=np.array(Ae), b_eq=np.zeros(len(Ae)), bounds=b, method='highs')
                if r.status == 0: best = max(best, -r.fun)
                else: return None
    return best
cases = [((0,2),(0,1,2,0)), ((0,2),(0,2,2,2)), ((0,1),(0,1,2,2)), ((1,2),(1,0,2,1)), ((2,0),(0,2,1,2)), ((1,0),(0,0,1,2)), ((2,1),(1,1,0,2))]
for cell, mats in cases:
    p, q = star(cell, mats)
    print(cell, ''.join('ABC'[m] for m in mats), *('eps=%g: %s' % (e, v if v is None else '%.5f' % v) for e in (0,.1,.03,.01,.003) for v in [spread(cell,mats,e,p,q)]), flush=True)
p, q = star((1,1), (0,1,2,1)); print('control, diagonal cell (one class, no rigidity)', *('eps=%g: %.5f' % (e, spread((1,1),(0,1,2,1),e,p,q)) for e in (0,.1,.03,.01,.003)))
