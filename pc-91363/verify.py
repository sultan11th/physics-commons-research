#!/usr/bin/env python3
"""Checks for: a label survives forever with positive probability among coalescing
walkers on Z with a small density q of consumable traps.
Run: python3 -I verify.py   (numpy and mpmath needed, about one minute)

What rests on the written proof (proof.md) and what is tested here is said in each
CLAIM line.  Claim 1 uses exact rational arithmetic only.  Claim 2 is an exhaustive
finite check.  Claims 3 and 4 are high-accuracy numerical tests of the lemmas.
Claim 5 is an exact constant plus a simulation, which is evidence and not proof."""
import sys, math, random
from fractions import Fraction as F
import numpy as np
import mpmath as mp

ok_all = True
def claim(n, ok, text):
    global ok_all
    ok_all &= bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)

# ---------------------------------------------------------------- claim 1
def closing(q, k=2**25, r=243, s=9, verbose=False):
    """All numerical conditions of the induction, exact.  gamma = 3/10."""
    c = 96**3
    t = []                                   # list of (name, truth value)
    t.append(("c^5 = (k r)^3", c**5 == (k*r)**3))
    t.append(("r = 27 boxes of side s", r == 27*s))
    # sqrt(2 pi) k/sqrt(k^2-1) <= 2.508, from pi < 22/7
    b = F(2508, 1000)
    t.append(("2.508 bound", b*b >= 2*F(22, 7)*F(k*k, k*k-1)))
    # e > 2.718 = partial sum bound, so 96/e < 35.33
    e_low = sum(F(1, math.factorial(j)) for j in range(12))
    w = F(3533, 100)
    t.append(("96/e < 35.33", F(96)/e_low < w))
    # M = sum_l u(l)^(-3/5) <= w^(3/5) 2^(1/10) * 11 <= 101
    t.append(("M <= 101", F(101, 11)**10 >= w**6*2))
    # (16 log B)^(3/10) (B-1)^(-1/5) <= w^(3/10) 2^(1/5) <= 3.4
    t.append(("3.4 bound", F(34, 10)**10 >= w**3*4))
    # R <= 1/4 + y/(y-1)^2 with y = 1.648 < e^(1/2)
    y = F(1648, 1000)
    t.append(("R <= 4.2", y*y < e_low and F(1, 4) + y/(y-1)**2 <= F(42, 10)))
    # box lemma: p - 2/(s-1) - A/(B-1) >= 1/2
    A = 2*q*(F(42, 10) + c*c*(101 + F(34, 10)*F(25, 4)))
    t.append(("box lemma", 1 - q - F(2, s-1) - A >= F(1, 2)))
    # induction step
    I1 = q*c*(1 + c*c*(12 + r))
    I2 = q*(1 + c*c*(r*k + 5*96**2))
    I3 = F(1, 2**27)
    I4 = (2 + b*r)/k
    target = F(1, 2**15)                     # k^(-3/5)
    t.append(("k^3 = (2^15)^5", k**3 == (2**15)**5))
    t.append(("sum of the four terms <= 2^-15", I1+I2+I3+I4 <= target))
    # final constant: 2(R + c^2 M)/p <= 1.6e14
    t.append(("final constant", 2*(F(42, 10) + c*c*101) <= (1-q)*16*10**13))
    if verbose:
        for nme, v in t:
            print("   %-34s %s" % (nme, v))
        print("   terms I1..I4 (rounded up): " +
              ", ".join("%.3e" % (float(v)*1.0006) for v in (I1, I2, I3, I4)) +
              "   target 2^-15 = %.4e" % float(target))
    return all(v for _, v in t), [n for n, v in t if not v]

# ---------------------------------------------------------------- claim 2
SINK = -9
def fire(state, x, y, rule="coalesce"):
    """arrow x -> y"""
    s = list(state)
    if s[x] == 1:
        s[x] = 0
        if s[y] != SINK:
            if rule == "coalesce":
                s[y] = min(1, s[y]+1)
            else:                            # control: A + A -> 0
                s[y] = 0 if s[y] == 1 else s[y]+1
    return s

def monotone(rule):
    vals = [SINK, -1, 0, 1]
    bad = n = 0
    for a in vals:
        for b in vals:
            for a2 in vals:
                for b2 in vals:
                    if a <= a2 and b <= b2:
                        n += 1
                        u, v = fire([a, b], 0, 1, rule), fire([a2, b2], 0, 1, rule)
                        bad += not (u[0] <= v[0] and u[1] <= v[1])
    return n, bad

# ---------------------------------------------------------------- claim 3
class Box:
    """Exact Markov chain on N sites with sinks at both ends (uniformisation).
    Mass that enters a watched end is removed."""
    def __init__(self, N, left, right):
        self.N = N
        M = 3**N
        self.dig = np.array([[(i//3**j) % 3 - 1 for j in range(N)] for i in range(M)]).reshape(M, N)
        self.maps = []
        for x in range(N):
            for dx in (-1, 1):
                y = x+dx
                to = np.arange(M)
                on = self.dig[:, x] == 1
                to = np.where(on, to-3**x, to)
                dead = np.zeros(M, bool)
                if 0 <= y < N:
                    inc = on & (self.dig[:, y] < 1)
                    to = np.where(inc, to+3**y, to)
                else:
                    dead = on & (left if y < 0 else right)
                self.maps.append((to, dead))
    def start(self, q):
        v = np.ones(1)
        for _ in range(self.N):
            v = np.kron(np.array([q, 0.0, 1-q]), v)
        return v
    def run(self, v, t):
        if self.N == 0 or t == 0:
            return v
        lam = self.N*t
        out = np.zeros_like(v)
        J = int(lam+12*math.sqrt(lam)+40)
        for j in range(J):
            out += math.exp(-lam+j*math.log(lam)-math.lgamma(j+1))*v
            nv = np.zeros_like(v)
            for to, dead in self.maps:
                nv += np.bincount(to[~dead], v[~dead], len(v))
            v = nv/(2*self.N)
        return out

def h(d, t, q):
    b = Box(d-1, True, False)
    return b.run(b.start(q), t).sum()
def g(y, t, q):
    b = Box(y-1, True, True)
    return b.run(b.start(q), t).sum()

def walk_miss(z, L, t):
    """P(walk from z in (0,L) does not hit 0 by time t, walk stopped at L)"""
    Q = np.zeros((L+1, L+1))
    for i in range(1, L):
        Q[i, i-1] = Q[i, i+1] = 0.5
    Q[0, 0] = Q[L, L] = 1
    v = np.zeros(L+1); v[z] = 1
    out = np.zeros(L+1)
    for j in range(int(t+12*math.sqrt(t)+40)):
        out += math.exp(-t+j*math.log(t)-math.lgamma(j+1))*v
        v = v@Q
    return 1-out[0]

def small_systems():
    X, X1, tol = 3, 7, 1e-10
    worst = 0.0; ok = True; n = 0
    for q in (0.05, 0.3, 0.6):
        for T, T1 in ((0.5, 2.0), (2.0, 8.0), (6.0, 24.0)):
            H = [None]+[h(d, T, q) for d in range(1, X1+1)]
            G = [None]+[g(y, T, q) for y in range(1, X1)]
            H1 = h(X1, T1, q)
            ok &= all(H[d+1] <= H[d]+tol for d in range(1, X1)) and H1 <= H[X1]+tol
            ok &= all(G[y] <= H[y//2]**2+tol for y in range(2, X1))
            full = Box(X1-1, True, False)
            vT = full.run(full.start(q), T)
            trap = 0.0
            for y in range(1, X1):
                pr = vT[full.dig[:, y-1] == -1].sum()
                worst = max(worst, abs(pr-q*G[y]*H[X1-y]))     # separation identity
                if y >= X:
                    ok &= pr <= q*H[X]*(1 if y == X else H[y-X])*H[X1-y]+tol
                    trap += q*H[X]*(1 if y == X else H[y-X])*H[X1-y]
                else:
                    trap += q*G[y]*H[X1-y]
                n += 1
            box = Box(2, False, False)                          # sites 4,5, sinks 3,6
            vb = box.run(box.start(q), T)
            empty = 1-vb[(box.dig == 1).any(axis=1)].sum()
            miss = max(walk_miss(z, X1, T1-T) for z in range(X, 2*X))
            ok &= H1 <= trap+H[X]*(empty+miss)+tol              # the full step
    return ok and worst < tol, worst, n

# ---------------------------------------------------------------- claim 4
def pmf(t, x):
    return mp.exp(-t)*mp.besseli(abs(x), t)

def walks():
    mp.mp.dps = 30
    ok = True
    # (a) P(no visit to -z by t) = P(-z<=S<=z-1) <= 2 z sqrt(pi/(8t))
    for t in (0.01, 0.3, 1, 7, 50, 400):
        t = mp.mpf(t)
        ok &= pmf(t, 0) <= mp.sqrt(mp.pi/(8*t))
        for z in (1, 2, 5, 20):
            ex = mp.fsum(pmf(t, x) for x in range(-z, z))
            ok &= ex <= 2*z*mp.sqrt(mp.pi/(8*t))
            if t <= 50:
                L = 200                      # far wall, the walk does not feel it
                ok &= abs(ex-walk_miss(z, z+L, float(t))) < 1e-9
        # (b) E max = sum_i P(S>=i)+P(S>=i+1) <= sqrt(t)
        top = int(t+12*mp.sqrt(t)+40)
        up = [pmf(t, x) for x in range(0, top+2)]
        cum = [mp.mpf(0)]*(top+3)
        for x in range(top+1, -1, -1):
            cum[x] = cum[x+1]+up[x]
        ok &= mp.fsum(cum[i]+cum[i+1] for i in range(1, top)) <= mp.sqrt(t)
        # (c) P(max>=x) <= exp(-x^2/(4t)) + exp(-x/2)
        for x in range(1, min(top, 200)):
            ok &= cum[x]+cum[x+1] <= mp.exp(-x*x/(4*t))+mp.exp(-mp.mpf(x)/2)
    # (d) R = sum_l sum_{x>=l} P(max_{u(l)} >= x), exact walk law, l <= 60
    R = mp.mpf(0)
    for l in range(1, 61):
        u = mp.mpf(l*l)/(16*mp.log(l+1))
        top = l+int(8*mp.sqrt(u)+30)
        pp = [pmf(u, x) for x in range(l, top+2)]
        cum = mp.mpf(0); s = mp.mpf(0)
        for i in range(len(pp)-1, -1, -1):
            s += 2*cum+pp[i]                 # P(S>=x)+P(S>=x+1)
            cum += pp[i]
        R += s
    ok &= R <= mp.mpf('4.2')
    # (e) M: partial sum to 20000 plus an integral bound of the tail
    par = mp.mpf(math.fsum((16*math.log(l+1))**0.6*l**-1.2 for l in range(1, 20001)))
    # tail: (16 log(x+1))^0.6 x^-1.2, x = e^v, log(x+1) <= v+1e-4
    tail = mp.quad(lambda v: (16*(v+mp.mpf('1e-4')))**0.6*mp.exp(-v/5),
                   [mp.log(20000), 40, 100, 400])
    M = par+tail
    ok &= M <= 101
    return ok, R, M

def key_sums(g=0.3):
    """The two sums that carry the induction, evaluated from the envelope of Lemma 7 (c^2 taken out).
    With g = 3/10 each ratio (value / bound of proof.md) must be at most 1.
    With g = 1/5 (below 1/4) the bounds must break, this is a control."""
    mp.mp.dps = 50
    g = mp.mpf(str(g))
    k, r = 2**25, 243
    H = lambda a, m: mp.zeta(a)-mp.zeta(a, m+1) if m > 0 else mp.mpf(0)      # sum_{i<=m} i^-a
    assert abs(H(2*g, 50)-mp.fsum(mp.mpf(i)**(-2*g) for i in range(1, 51))) < mp.mpf(10)**-20
    s1 = []; s2 = []; s8 = []
    for n in range(0, 5):
        K = k**n; X = r*K; D = r*k*K-X
        # Step 1: sum_{2<=y<X} min(K, floor(y/2))^(-4g)   against 12 + r
        v = 2*H(4*g, K-1)+(X-2-2*(K-1))*mp.mpf(K)**(-4*g)
        s1.append(v/(12+r))
        # Step 2: sum_{0<i<D} min(K,i)^(-2g) min(K,D-i)^(-2g)   against 96^5 + 5*96^2
        v = 2*mp.mpf(K)**(-2*g)*H(2*g, K-1)+(D-1-2*(K-1))*mp.mpf(K)**(-4*g)
        s2.append(v/(96**5+5*96**2))
    # Lemma 8: sum_z sum_{l<d2} u^(-g) min(u, d1^2)^(-g)   against (101 + 21.25)(B-1)
    f = float(g)
    for B in (9, 90, 900, 4500):
        l = np.arange(1, B, dtype=float)
        u = l*l/(16*np.log(l+1))
        tot = 0.0
        for d1 in range(1, B):
            w = u[:B-d1-1]
            tot += float((w**-f*np.minimum(w, float(d1*d1))**-f).sum())
        s8.append(tot/(122.25*(B-1)))
    return [float(max(v)) for v in (s1, s2, s8)]

# ---------------------------------------------------------------- claim 5
def simulate(n, q, T, seed):
    """ring of n sites, clusters carry their list of labels, returns killed labels"""
    rnd = random.Random(seed)
    site = [None]*n                          # None empty, 'B', or cluster id
    pos, lab = [], []
    for x in range(n):
        if rnd.random() < q:
            site[x] = 'B'
        else:
            site[x] = len(pos); pos.append(x); lab.append([x])
    live = list(range(len(pos))); where = list(range(len(pos)))
    walkers, killed, t = len(pos), set(), 0.0
    def drop(i):
        j = where[i]; last = live.pop()
        if last != i:
            live[j] = last; where[last] = j
    while live:
        t += rnd.expovariate(len(live))
        if t > T:
            break
        i = live[rnd.randrange(len(live))]
        x = pos[i]; y = (x+(1 if rnd.random() < 0.5 else -1)) % n
        site[x] = None
        o = site[y]
        if o == 'B':
            killed.update(lab[i]); site[y] = None; drop(i)
        elif o is None:
            site[y] = i; pos[i] = y
        else:
            a, b = (i, o) if len(lab[i]) >= len(lab[o]) else (o, i)
            lab[a].extend(lab[b]); drop(b)
            site[y] = a; pos[a] = y
    return len(killed)/walkers

def main():
    q0 = F(1, 10**27)
    print("Closing inequalities of the induction at q = 1e-27 (exact rationals)")
    good, _ = closing(q0, verbose=True)
    # each wrong input must be rejected by the condition it violates
    ctrl = ["sum of the four terms <= 2^-15" in closing(F(1, 10**26))[1],
            "sum of the four terms <= 2^-15" in closing(q0, r=2430)[1],
            "box lemma" in closing(q0, s=3)[1]]
    print("   controls that must be rejected (q=1e-26, r=2430, s=3):", ctrl)
    claim(1, good and all(ctrl),
          "exact constants close the induction for every q <= 1e-27 and give P(label dies) <= 1.6e14 q."
          " The argument itself is in proof.md")
    n, bad = monotone("coalesce")
    _, bad2 = monotone("annihilate")
    claim(2, bad == 0 and bad2 > 0,
          "order preserved in all %d ordered local cases, control rule A+A->0 breaks it in %d" % (n, bad2))
    ok, worst, m = small_systems()
    claim(3, ok, "separation identity on 6 sites (max error %.1e, %d cases), g<=h^2, monotonicity of h and"
          " the full step inequality hold numerically. The bound h<=884736 t^(-3/10) rests on proof.md" % (worst, m))
    ok, R, M = walks()
    sums = key_sums(0.3); ctl = key_sums(0.2)
    print("   key sums, largest value/bound (Step 1, Step 2, Lemma 8):", ", ".join("%.4f" % (v+5e-5) for v in sums))
    print("   same with the exponent 1/5 in place of 3/10 (control, Steps 1 and 2 must exceed 1):",
          ", ".join("%.3g" % v for v in ctl))
    ok = ok and max(sums) <= 1 and ctl[0] > 1 and ctl[1] > 1
    claim(4, ok, "walk estimates hold on the tested grid, the sums of Steps 1 and 2 and Lemma 8 stay below their bounds, R (l<=60) below %.4f <= 4.2, M below %.2f <= 101."
          " Their proofs are in proof.md" % (float(R)+1e-4, float(M)+1e-2))
    low = (1-mp.exp(-1))*mp.exp(-1)/2
    ratios = []
    for q in (0.01, 0.02, 0.05):
        f = simulate(60000, q, 3000.0, 7)
        ratios.append(f/q)
        print("   ring of 60000, time 3000, q=%.2f: dead label fraction %.4f, divided by q: %.2f" % (q, f, f/q))
    claim(5, low > mp.mpf('0.116') and all(0.116 < v < 10 for v in ratios),
          "lower constant (1-1/e)/(2e) = %.5f > 0.116, simulated dead fraction is of order q"
          " (simulation, not proof)" % float(low))
    print("ALL PASS" if ok_all else "SOME CLAIM FAILED")
    sys.exit(0 if ok_all else 1)

if __name__ == "__main__":
    main()
