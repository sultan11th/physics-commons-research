#!/usr/bin/env python3
"""Checks for the numbers and the computable lemmas of proof.md. Run: python3 -I verify.py   (about 10 seconds, one core).
What a PASS means is printed with each claim. The limit theorem itself rests on the written proof."""
import sys, math, itertools
from fractions import Fraction as Fr
import numpy as np
from mpmath import iv, mp, mpf
iv.dps = 40; mp.dps = 50
ok_all = True
def report(n, ok, msg):
    global ok_all
    ok_all &= bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {msg}", flush=True)
def I(x):                       # exact rational -> interval
    x = Fr(x); return iv.mpf(x.numerator) / iv.mpf(x.denominator)
def pois(c, i): return iv.exp(-c) * c**i / math.factorial(i)
def tail(c, k): return 1 - sum(pois(c, i) for i in range(k))
def inside(x, lo, hi): return I(lo).b <= x.a and x.b <= I(hi).a

# ---------------------------------------------------------------- Claim 1: constants
# printed enclosures: k -> (c bracket, a_k, p_k, Phi_k)
T = {3: (("3.38363428","3.38363429"), ("2.57470","2.57471"), ("0.65709","0.65710"), ("0.06750","0.06751")),
     4: (("4.88127749","4.88127750"), ("3.39963","3.39964"), ("0.71791","0.71792"), ("0.10039","0.10040")),
     5: (("6.32250555","6.32250556"), ("4.18267","4.18268"), ("0.75579","0.75580"), ("0.12678","0.12679"))}
def constants(k, br):
    """h(c)=P(Poi(c)>=k)-c*P(Poi(c)=k-1) is negative then positive on (k-1,inf). Its zero c_k gives a_k=min c/(2P)."""
    lo, hi = I(Fr(br[0])), I(Fr(br[1])); h = lambda c: tail(c, k) - c * pois(c, k - 1)
    sign = h(lo).b < 0 and h(hi).a > 0
    c = iv.mpf([lo.a, hi.b]); p = tail(c, k); a = c / (2 * p)
    Phi = sum(I(Fr(i, k)) * pois(c, i) for i in range(k)) + p - 2 * a * p / k + a * p * p / k
    return sign, a, p, Phi
good = True
for k, (br, A, P, F) in T.items():
    s, a, p, Phi = constants(k, br)
    e = s and inside(a, *A) and inside(p, *P) and inside(Phi, *F)
    good &= e
    print(f"   k={k}: a_k in [{A[0]},{A[1]}], p_k in [{P[0]},{P[1]}], Phi_k in [{F[0]},{F[1]}]  {'ok' if e else 'BAD'}")
neg = not constants(3, ("3.40", "3.41"))[0]     # negative control: a bracket without the zero must be refused
report(1, good and neg, "interval arithmetic proves the printed enclosures of a_k, p_k, Phi_k (k=3,4,5). Negative control refused.")

# ---------------------------------------------------------------- Claim 2: hypotheses at theta=pi/10 and the order
kap = Fr(1, 9)                                   # theta/(pi-theta) at theta=pi/10
up = {k: Fr(T[k][1][1]) for k in T}; low = {k: Fr(T[k][1][0]) for k in T}
c2 = all(2 * up[k] * kap < 1 and 4 * up[k] * kap**2 < 1 for k in T)
flat = (1 / kap) / 2                             # flat weight: trivial below (pi/theta-1)/2
c2 &= up[3] < Fr("2.5748") and low[4] > Fr("3.398") and 2 * up[5] * kap**2 < Fr("0.104")
c2 &= all(1 + 2 * up[k] <= Fr(b) for k, b in ((3, "6.1495"), (4, "7.7993"), (5, "9.3654")))   # printed bounds theta<pi/b
c2 &= 1 / (3 * Fr(T[3][2][0])) < Fr("0.52") and Fr(1, 36) < Fr("0.03")                          # constants of Lemma 7
c2 &= flat == Fr(9, 2) and up[3] < low[4] < up[4] < low[5] < up[5] < flat
a6 = constants(6, ("7.72", "7.73"))
neg2 = a6[0] and (2 * a6[1] * I(kap)).a > 1      # negative control: k=6 must violate the hypothesis at pi/10
report(2, c2 and neg2, "exact: 2a_k*theta/(pi-theta)<1 and 4a_k*(theta/(pi-theta))^2<1 at pi/10, a_3<2.5748, a_4>3.398, a_5<9/2 (flat weight bound), printed theta bounds. k=6 is refused.")

# ---------------------------------------------------------------- Claim 3: one step of the channel recursion (Lemma 6), by enumeration
def step(M, f, v, p, al, Nmax):
    """Group Z_M, kernel f (mean-one normalisation F=M f). Channel: reveal w.p. p, else a uniform shift a with posterior likelihood
    u_edge(x)=1+w(x-a), w=f*v. Returns lower bounds of p', y' (N_good<=Nmax, K<=1) and the exact part P(K>=2)."""
    F = M * f; w = np.array([sum(f[s] * v[(x + s) % M] for s in range(M)) for x in range(M)])
    U = np.array([np.roll(1 + w, a) for a in range(M)])
    y = (1 - p) * np.mean(w**2); pr = 1 - math.exp(-2*al*p) * (1 + 2*al*p); yy = 0.0
    G = np.array([[F[(x - b) % M] for x in range(M)] for b in range(M)])
    for K in (0, 1):
        wk = math.exp(-2*al*p) * (2*al*p)**K
        for N in range(Nmax + 1):
            wn = math.exp(-2*al*(1-p)) * (2*al*(1-p))**N / math.factorial(N) / M**N
            idx = np.array(list(itertools.product(range(M), repeat=N)), dtype=int).reshape(M**N, N)
            L = np.ones((len(idx), M))
            for j in range(N): L = L * U[idx[:, j]]
            if K: L = L * G[0]                    # the revealed position is fixed by rotation invariance
            Z = L.mean(1); bad = Z < .5
            pr += wk * wn * Z[bad].sum()
            fL = sum(f[s] * np.roll(L, -s, axis=1) for s in range(M))
            e = ((fL - Z[:, None])**2).mean(1)[~bad] / Z[~bad]
            yy += wk * wn * e.sum()
    lam2 = max(abs(np.fft.fft(f)[1:]))**2; ff = np.real(np.fft.ifft(np.fft.fft(f)**2)) * M
    E = math.exp(2*al*y)
    bp = (2*al*p)**2/2 + (2*al*y)**2*E + 4*al*p*(E-1); by = 2*lam2*(E-1) + 4*al*p*E*np.mean(ff**2)
    return pr, bp, yy, by
def y_wrong(by, p, al, f):        # the bound of y' without its source term (case y=0)
    return by - 4*al*p*np.mean((np.real(np.fft.ifft(np.fft.fft(np.array(f))**2))*len(f))**2)
rng = np.random.default_rng(7); c3 = True; worst = 0
for trial in range(60):
    M = int(rng.choice([7, 9, 11])); h = np.zeros(M); hh = rng.random((M - 1)//2) * (rng.random((M-1)//2) < .7); hh[0] = 0 if hh[1:].any() else 1
    for i, t in enumerate(hh): h[i+1] = h[-i-1] = t
    f = h / h.sum(); v = rng.normal(size=M); v -= v.mean(); v *= rng.choice([.1, .5, .95]) / max(1e-9, -v.min())
    p = float(rng.choice([0, .01, .05, .2])); al = float(rng.uniform(.3, 2.5))
    pr, bp, yy, by = step(M, f, v, p, al, 3); c3 &= pr <= bp + 1e-12 and yy <= by + 1e-12; worst = max(worst, pr/max(bp,1e-99), yy/max(by,1e-99))
# negative control: dropping the source term 4*al*p*E*Lam must be caught
pr, bp, yy, by = step(7, np.array([0,0,0,.5,.5,0,0]), np.zeros(7), .2, 2.0, 2); neg3 = pr <= bp and yy <= by and y_wrong(by, .2, 2.0, [0,0,0,.5,.5,0,0]) < yy
# contraction to zero of the recursion with the constants of theta=pi/10, from a small start (Lam=10 as an example)
al, l2, Lam, p, y = 4.19, (1/9)**2, 10., 1e-8, 1e-6
for _ in range(400): p, y = (2*al*p)**2/2+(2*al*y)**2*math.exp(2*al*y)+4*al*p*(math.exp(2*al*y)-1), 2*l2*(math.exp(2*al*y)-1)+4*al*p*math.exp(2*al*y)*Lam
report(3, c3 and neg3 and p + y < 1e-50, f"floating point: 60 random small-group cases obey the two inequalities of Lemma 6 (terms with at most 3 good children, largest ratio {worst:.3f}), and the recursion contracts to 0.")

# ---------------------------------------------------------------- Claim 4: the code properties (Lemma 1) for explicit sets
def code(Q, n, seed):
    j0 = -(-Q // 20) + 1; J = np.arange(j0, (Q - 1)//2 + 1)            # cells outside the gap, theta=pi/10
    sel = np.random.default_rng(seed).choice(J, n//2, replace=False); return np.concatenate([J, Q - J]), np.concatenate([sel, Q - sel])
def props(Q, J, S):
    a = np.zeros(Q); a[S] = 1; b = np.zeros(Q); b[J] = 1
    noise = np.fft.fft(a)/len(S) - np.fft.fft(b)/len(J)
    d = (S[:, None] - S[None, :]) % Q; r = np.bincount(d.ravel(), minlength=Q)   # exact integers
    return (np.abs(noise)**2).max() * len(S) / math.log(Q), r[1:].max() / (len(S)**2/Q + math.log(Q))
c4 = True
for k, Q in ((3, 200003), (4, 100003), (5, 50021)):
    n = 2 * int(Q**(1 - 1/k) / math.log(Q) / 2); J, S = code(Q, n, k); x, z = props(Q, J, S); c4 &= x < 20 and z < 4
    print(f"   k={k}: Q={Q}, |S|={len(S)}: max noise^2*|S|/log Q = {x:.2f} (<20), max r(h)/(|S|^2/Q+log Q) = {z:.2f} (<4)")
J, S = code(200003, 3276, 3); S = np.concatenate([J[:1638], 200003 - J[:1638]]); x, z = props(200003, J, S); neg4 = x > 20 and z > 4   # an interval is not a code
report(4, c4 and neg4, "explicit random sets have small noise (floating point) and few repeated differences (exact integers). An interval is refused.")

# ---------------------------------------------------------------- Claim 5: simulation of the decoder (Lemma 7)
def decoder(k, Q, n, T, pop, iters, al, seed):
    rng = np.random.default_rng(seed); _, S = code(Q, n, seed); S = np.sort(S); g = np.zeros(pop); alive = np.ones(pop, bool)
    cen = lambda x: (x + Q/2) % Q - Q/2
    for _ in range(iters):
        ng = np.zeros(pop); na = np.zeros(pop, bool)
        for v in range(pop):
            ch = [i for i in rng.integers(0, pop, rng.poisson(2*al)) if alive[i]][:k]
            if len(ch) < k: continue
            c = S[rng.integers(len(S), size=k)] + rng.random(k) - .5 + g[ch]; rows = [(y,) for y in (c[0] - S) % Q]
            for i in range(1, k):
                yi = np.sort((c[i] - S) % Q); ye = np.concatenate([yi - Q, yi, yi + Q]); new = []
                lo = np.searchsorted(ye, [t[0] - T for t in rows]); hi = np.searchsorted(ye, [t[0] + T for t in rows], 'right')
                for t, a, b in zip(rows, lo, hi):
                    for z in ye[a:b]:
                        if all(abs(cen(z - u)) <= T for u in t): new.append(t + (z,))
                rows = new
                if not rows: break
            if len(rows) == 1: ng[v] = cen(rows[0][0] + np.mean([cen(z - rows[0][0]) for z in rows[0]])); na[v] = True
        g, alive = ng, na
        if not alive.any(): return 0.0, 0.0
    return alive.mean(), (np.abs(g[alive]) <= T).mean()
hi = decoder(3, 1000003, 800, 2, 400, 25, 3.0, 1); lo = decoder(3, 1000003, 800, 2, 400, 60, 2.2, 1); two = decoder(2, 1000003, 800, 2, 400, 25, 3.0, 1)
c5 = hi[0] > .75 and hi[1] > .99 and lo[0] == 0 and two[0] == 0      # k=2 is the negative control: the mirror point t+s1+s2 always gives a second match
report(5, c5, f"simulation: k=3 decoder answers with rate {hi[0]:.3f} (right {hi[1]:.3f}) at alpha=3.0, dies at alpha=2.2 (a_3=2.5747). The k=2 version dies, as it must.")
print("ALL CLAIM CHECKS PASS" if ok_all else "SOME CHECK FAILED"); sys.exit(0 if ok_all else 1)
