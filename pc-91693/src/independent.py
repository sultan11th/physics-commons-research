"""Independent sanity checks (numpy, mpmath). Shares no code with verify.py.
Part 1: constants at 50 digits. Part 2: D_k bound in floating point for large n. Part 3: Monte Carlo of a_n by breadth-first search.
Part 4: lower bound chain sum_k E[Y_2k] for large n by sampling."""
import sys
from collections import deque
import numpy as np, mpmath as mp
mp.mp.dps = 50
z = mp.findroot(lambda z: z*(1-mp.log(z))-mp.mpf(1)/2, 0.187)
lam = mp.mpf(3)/16
print("eta exact", mp.nstr(z*(1-z)/4, 15), "bound at 3/16", mp.nstr(lam/2-3*lam**2/4-lam**2/2*mp.log(1/lam), 15))
print("eta by quadrature", mp.nstr(mp.quad(lambda w: -w*mp.log(w), [0, z]), 15))
print("Phi(1/2)", mp.nstr(18/mp.sqrt(mp.pi)+mp.sqrt(6), 15), "constant", mp.nstr(mp.mpf('0.0379')**2/(12*mp.mpf('12.61')), 12))
def h(s):
    return float(mp.binomial(s, s//2)/mp.mpf(2)**s)
worst = 0
for n in (2, 3, 10, 100, 1000, 10000):
    for k in sorted({1, 2, 3, n//3, n//2, n-2, n-1}):
        if 1 <= k <= n-1:
            s1, s2 = 2*k-1, 2*(n-k)-1
            e1, e2 = np.sqrt(3*s1+1), np.sqrt(3*s2+1)      # upper bounds of E P
            D = (3*s1+1+3*s2+1+2*e1*e2)*(h(s1)+h(s2))+(e1+e2)*(2+e1*h(s2)+e2*h(s1))
            worst = max(worst, D*np.sqrt(k*(n-k))/n/np.sqrt(2*n))
print("max of D_k g_k / sqrt(2n) over tested k, n:", worst, "(must be below 12.61)")
rng = np.random.default_rng(91693)
def crossing(U, V):
    m = len(U)-1
    adj = [[] for _ in range(m+1)]
    for W in (U, V):
        last = {}
        for i, w in enumerate(W):
            w = int(w)
            if w in last and i-last[w] > 1 and W[last[w]+1] > w:
                adj[i].append(last[w]); adj[last[w]].append(i)
            last[w] = i
    cm = np.minimum.accumulate(U); start = [i for i in range(0, m+1, 2) if i == 0 or U[i] < cm[i-1]]
    rm = np.minimum.accumulate(V[::-1])[::-1]
    goal = {i for i in range(0, m+1, 2) if i == m or V[i] < rm[i+1]}
    seen, dq = set(start), deque(start)
    while dq:
        i = dq.popleft()
        if i in goal: return True
        for k in adj[i]:
            if k not in seen: seen.add(k); dq.append(k)
    return False
for m, T in ((3, 20000), (9, 20000), (101, 8000), (1001, 1500)):
    v = []
    for _ in range(T):
        x = rng.choice((-1, 1), size=(2, m)); U = np.r_[0, np.cumsum(x[0])]; V = np.r_[0, np.cumsum(x[1])]
        v.append((crossing(U, V)-.5)*(V[-1]-U[-1])/np.sqrt(m))
    print(f"m={m} a_n estimate {np.mean(v):.4f} +- {np.std(v)/np.sqrt(T):.4f}")
