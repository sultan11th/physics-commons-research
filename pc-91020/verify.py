#!/usr/bin/env python3
"""Checks for: majority recall does not force escape (counterexample array).
Run: python3 -I verify.py   (standard library and mpmath, one core, a few minutes at most)

The proof is in proof.md. Claims 1 and 2 are checked with integers and with intervals.
Claims 3 to 6 are proved in proof.md. Here their finite parts are tested on explicit data.
The last block (ILLUSTRATION) is a model at other parameters and supports no claim."""
import math, random, sys
from bisect import bisect_right
from fractions import Fraction as Fr
from mpmath import iv, mp, mpf
iv.dps = 60; mp.dps = 50
C0, A0, H0 = Fr(5001, 10000), Fr(43, 50), Fr(623, 1250)      # the pair (c,a) and the lane density h
ok_all = True
def claim(n, ok, text):
    global ok_all
    ok_all &= bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)
def info(t): print("   ", t, flush=True)

# ---------- parameters -------------------------------------------------------------------------
def I(x): return iv.mpf(x.numerator)/iv.mpf(x.denominator)
def admissible(c, a):                      # exact: 1/2<c<3/4, (1+sqrt(1-c))/2 < a < 1
    return Fr(1, 2) < c < Fr(3, 4) and a < 1 and 2*a-1 > 0 and (2*a-1)**2 > 1-c
def gap_iv(c, a, h):                       # condition (H), decided by intervals. True only if certain
    if not 0 < h < 1-c: return False
    qp = (1-h-c)/(1-h); g = a*h/c; rhs = (1-2*h)/(1-h)
    return (I(g)*iv.log(I(qp)) - iv.log(I(rhs))).a > 0
def theta(c, a, h):                        # positive root of F(x)=x by bisection (independent of (H))
    c, a, h = (mpf(x.numerator)/x.denominator for x in (c, a, h))
    bp, qp = a*(1-h)/c, (1-h-c)/(1-h)
    f = lambda x: bp*(1-qp**x)-x
    lo, hi = mpf('1e-6'), bp+1
    if f(lo) <= 0: return mpf(0)
    for _ in range(150):
        m = (lo+hi)/2
        if f(m) > 0: lo = m
        else: hi = m
    return lo

def check1():
    c, a, h = C0, A0, H0
    g = a*h/c; qp = (1-h-c)/(1-h); rhs = (1-2*h)/(1-h)
    e = [admissible(c, a), 0 < h < 1-c, qp == Fr(5, 1672), rhs == Fr(4, 627), rhs/qp == Fr(32, 15),
         g < Fr(6, 7),                                   # so 1-g > 1/7
         Fr(32, 15)**7 < 1/qp,                           # so (1/q')^(1-g) > (1/q')^(1/7) > 32/15, which is (H)
         gap_iv(c, a, h)]
    th = theta(c, a, h); gg = mpf(g.numerator)/g.denominator
    info(f"g = {float(g):.8f}, dust exponent theta = {mp.nstr(th, 10)}, g - theta = {mp.nstr(gg-th, 5)}")
    e.append(gg > th > 0.5)
    # negative controls: the test must reject these
    neg = [not admissible(c, Fr(85, 100)), not gap_iv(c, Fr(99, 100), h), not gap_iv(Fr(51, 100), a, Fr(48, 100))]
    grid = any(gap_iv(Fr(51, 100), Fr(8501, 10000), Fr(49, 100)*Fr(k, 400)) for k in range(1, 400))
    neg.append(not grid)
    claim(1, all(e) and all(neg), "c=5001/10000, a=43/50 is admissible and h=623/1250 satisfies (H) in exact arithmetic, "
          "4 wrong inputs rejected")

def check2():
    rng = random.Random(1); good = True; cnt = [0, 0]
    # (H) <=> theta < g, against an independent root search
    for _ in range(1500):
        c = Fr(1, 2)+Fr(rng.randrange(1, 1000), 10**rng.choice([5, 6, 7]))
        lo = (1+math.sqrt(1-float(c)))/2
        a = Fr(lo+(1-lo)*rng.random()).limit_denominator(10**6)
        if not admissible(c, a): continue
        h = 1-c-Fr(rng.randrange(1, 1000), 10**rng.choice([5, 6, 7]))
        g = a*h/c; t = theta(c, a, h); d = mpf(g.numerator)/g.denominator-t
        if abs(d) < mpf(10)**-20: continue
        good &= (gap_iv(c, a, h) == (d > 0)); cnt[d > 0] += 1
    info(f"(H) agrees with theta < g on {sum(cnt)} random triples ({cnt[1]} true, {cnt[0]} false)")
    good &= min(cnt) > 50
    # explicit corollary: 0 < c-1/2 <= 4^(-m)/2 with m = 1/(1-a) and h = 1/2-2(c-1/2)
    inside = lambda e, m: (2*e)**m.denominator*4**m.numerator <= 1            # exact form of the hypothesis
    ext = 0
    for a in (Fr(854, 1000), Fr(86, 100), Fr(7, 8), Fr(9, 10), Fr(95, 100), Fr(98, 100)):
        m = 1/(1-a)
        if m.denominator == 1: e0 = Fr(1, 2*4**m.numerator); ext += 1; good &= (2*e0)*4**m.numerator == 1   # the extreme point itself
        else:                                                                  # extreme point rounded down, relative error 1e-25
            t = mpf(4)**(-mpf(m.numerator)/m.denominator)/2; e0 = Fr(int(t*mpf(10)**32), 10**32)
            good &= not inside(e0*(1+Fr(1, 10**25)), m)
        for e in (e0, e0/7):
            c = Fr(1, 2)+e
            good &= inside(e, m) and admissible(c, a) and gap_iv(c, a, Fr(1, 2)-2*e)
    good &= ext == 4
    info("explicit corollary certified at the extreme value of c-1/2: exactly for a = 7/8, 9/10, 19/20, 49/50, rounded down for a = 0.854, 0.86")
    # points near the end of the region, and h values that certify them
    for c, a, h in ((C0, A0, H0), (Fr(5003, 10000), Fr(8535, 10000), 1-Fr(5003, 10000)-Fr(2, 1000)),
                    (Fr(5002, 10000), Fr(862, 1000), 1-Fr(5002, 10000)-Fr(14, 10000)),
                    (Fr(5001, 10000), Fr(875, 1000), 1-Fr(5001, 10000)-Fr(75, 100000))):
        good &= admissible(c, a) and gap_iv(c, a, h)
        # no conflict with the published escape condition -log(1-c) > log(a/c)-1+2c/a
        m = -iv.log(I(1-c))-(iv.log(I(a/c))-1+2*I(c/a)); good &= m.b < 0
    claim(2, good, "(H) is the condition a < A(c,h), the explicit corollary and four pairs up to c=0.5003 are certified by intervals, none meets the published escape condition")

# ---------- the array ---------------------------------------------------------------------------
class Array:
    """The deterministic array. Phase ends are given as a list of times (any increasing list is allowed for the sizes)."""
    def __init__(s, c, h, N, ends):
        s.c, s.h, s.N, s.ends = c, h, N, ends
    def k(s, n): return max(1, (s.c.numerator*n)//s.c.denominator)
    def heavy(s, i): return (s.h*i).__floor__() > (s.h*(i-1)).__floor__()
    def phase(s, i):                       # phase of time i: 0 = C_0, 1 = B_1, 2 = C_1, 3 = B_2, ...
        return 0 if i <= s.N else sum(1 for e in s.ends if i > e)
    def lane(s, i):
        if not s.heavy(i): return 'D'
        p = s.phase(i)
        return 'H' if p % 2 == 0 else f'P{(p+1)//2}'
    def build(s, M):
        """Yields (n, own-lane part, dust part) of A_n for N <= n < M."""
        lanes = {'D': []}
        for i in range(1, M):
            lanes.setdefault(s.lane(i), []).append(i)
            n = i
            if n < s.N: continue
            L = s.lane(n+1); own = [] if L == 'D' else lanes.get(L, [])
            f = s.k(n)-len(own); D = lanes['D']
            yield n, L, own, D, f          # A_n = own  union  last f elements of D

def check3():
    good = True
    arr = Array(C0, H0, 3000, [4000, 9000, 14000, 24000])
    seen = set(); minf = 1; minroom = 10**9
    for n, L, own, D, f in arr.build(30000):
        seen.add(L)
        good &= 0 <= f <= len(D)
        minroom = min(minroom, len(D)-f)
        minf = min(minf, f/n)
        if n % 997 == 0 or n < 3003:       # full set check
            A = set(own) | set(D[len(D)-f:])
            good &= len(A) == max(1, 5001*n//10000) and min(A) >= 1 and max(A) <= n
    good &= seen == {'D', 'H', 'P1', 'P2'} and minf > 0.0016
    # negative control: a dust density below c leaves too few dust elements
    bad = Array(C0, Fr(51, 100), 3000, [4000]); fail = any(f > len(D) for n, L, own, D, f in bad.build(4000) if L == 'D')
    info(f"lanes seen {sorted(seen)}, smallest filler fraction {minf:.6f}, smallest unused dust count {minroom}")
    claim(3, good and fail, "every mask is a subset of {1..n} with exactly max(1,floor(cn)) elements, n = 3000 to 29999, control with h=0.51 fails")

# ---------- dust lane ---------------------------------------------------------------------------
def dust(c, a, h, Nt, Lmax, prefix, noise):
    """Dust lane in its own ordinals. Returns lists D, Z (index = ordinal) and window sizes."""
    hn, hd = h.numerator, h.denominator; hv = lambda i: hn*i//hd > hn*(i-1)//hd
    D, Z, K = [0], [0], [0]; i = 0
    while len(D) <= Lmax:
        i += 1
        if hv(i): continue
        l = len(D)-1
        if i <= Nt: K.append(0); D.append(D[-1]+prefix(l+1, D[-1])); Z.append(Z[-1]+1); continue
        k = max(1, (c.numerator*(i-1))//c.denominator); K.append(k)
        m = a*(D[l]-D[l-k])/k; z = a*(Z[l]-Z[l-k])/k
        D.append(D[l]+m+noise(m)); Z.append(Z[l]+z)
    return D, Z, K
def dev_ok(D, Z, L, Lm, eps): return all(abs(D[l]/Z[l]-eps) < eps for l in range(L, Lm))
def check4():
    good = True; rng = random.Random(5)
    # exact identity  M_{l+1}-M_l = rho_l (M_l - M_{l-k}) + xi/Z_{l+1}
    c, a, h = Fr(3, 5), Fr(9, 10), Fr(3, 10)
    xi = {}
    def ns(m, st=[0]): st[0] += 1; v = Fr(rng.randrange(-9, 10), 7); xi[st[0]] = v; return v
    D, Z, K = dust(c, a, h, 12, 60, lambda l, d: Fr(rng.choice([-1, 1])), ns)
    M = [0]+[Fr(D[l])/Z[l] for l in range(1, 61)]; q = 0
    for l in range(1, 60):
        if K[l+1] == 0: continue
        q += 1; k = K[l+1]; rho = a*Z[l-k]/(k*Z[l+1])
        good &= M[l+1]-M[l] == rho*(M[l]-(M[l-k] if l > k else 0))+xi[q]/Z[l+1]
    # true parameters: rates, kernel column sums, forgetting
    af = float(A0); Lm = 400000
    eps = 0.05
    D, Z, K = dust(C0, af, H0, 20000, Lm, lambda l, d: 1 if d <= eps*l else -1,
                   lambda m: (1 if rng.random() < (1+m)/2 else -1)-m)
    th = float(theta(C0, A0, H0)); L = max(l for l in range(1, Lm) if K[l] == 0)
    rate = [l*(Z[l+1]/Z[l]-1) for l in range(L, Lm)]
    d = 0.8; good &= min(rate) > d and max(rate) <= 1.0
    late = [(l*(Z[l+1]/Z[l]-1)) for l in range(Lm-1000, Lm)]
    good &= dev_ok(D, Z, L, Lm, eps)
    # full kernel columns sum_l rho_l 1{l-k<=j<l}. A column j ends near l = j/q' = 334 j, so a short prefix is used here
    L2max = 1000000; _, Z2, K2 = dust(C0, af, H0, 5000, L2max, lambda l, d: 1, lambda m: 0.0)
    L2 = max(l for l in range(1, L2max) if K2[l] == 0); csum = [0.0]; lo = []
    for l in range(L2, L2max):
        k = K2[l+1]; csum.append(csum[-1]+af*Z2[l-k]/(k*Z2[l+1])); lo.append(l-k)
    kmax = 0.0; jm = lo[-1]-1; good &= jm > L2+300
    for j in range(L2, jm):
        r = bisect_right(lo, j); good &= r < len(lo); kmax = max(kmax, csum[r]-csum[j+1-L2])
    good &= kmax < 1
    g = float(A0*H0/C0); above = [l for l in range(L2, L2max) if l*(Z2[l+1]/Z2[l]-1) > g]
    info(f"transient: the dust rate exceeds g = {g:.6f} up to ordinal {above[-1]} = {above[-1]/L2:.0f} L, at ordinal {L2max} it is {(L2max-1)*(Z2[L2max]/Z2[L2max-1]-1):.6f}")
    tail = [l*(Z2[l+1]/Z2[l]-1) for l in range(3*L2max//4, L2max)]; good &= th < min(tail) and max(tail) < g   # after the transient
    dev = max(abs(D[l]/Z[l]-eps) for l in range(L, Lm))
    info(f"dust: rate in [{min(rate):.5f},{max(rate):.5f}], last rate {sum(late)/1000:.5f}, theta {th:.5f}, largest of {jm-L2} full kernel columns {kmax:.4f}, "
         f"max |D/Z-0.05| = {dev:.4f} up to ordinal {Lm}")
    # F'(theta) < 1 in intervals: the reason for column sums below one
    qp, bp = Fr(5, 1672), A0*(1-H0)/C0
    x = iv.mpf([th-1e-9, th+1e-9]); f = lambda y: I(bp)*(1-iv.exp(iv.mpf(y)*iv.log(I(qp))))-iv.mpf(y)
    good &= f(th-1e-9).a > 0 and f(th+1e-9).b < 0      # the root is enclosed
    s = I(bp)*iv.exp(x*iv.log(I(qp)))*(-iv.log(I(qp))); good &= s.b < 1
    claim(4, good, "dust lane: exact ratio identity, growth rates and kernel column sums below 1 on the integer recursion, one sample path")

# ---------- lanes H and P ------------------------------------------------------------------------
def check5():
    good = True; rng = random.Random(9)
    c, a, h = Fr(3, 5), Fr(9, 10), Fr(3, 10)
    arr = Array(c, h, 12, [20, 45, 70]); X = {}
    for i in range(1, 13): X[i] = -1 if arr.heavy(i) else rng.choice([-1, 1])
    lanes = {}; W = Fr(sum(1 for i in range(1, 13) if arr.heavy(i))); S = {}; V = {}; pred = {'H': -W}; WW = {'H': W}
    for n, L, own, D, f in arr.build(100):
        A = list(own)+D[len(D)-f:]; k = arr.k(n); m = a*sum(X[i] for i in A)/k
        X[n+1] = 1 if rng.random() < (1+m)/2 else -1
        if L == 'D': continue
        WW.setdefault(L, Fr(1)); pred.setdefault(L, Fr(0))
        F = sum(X[i] for i in D[len(D)-f:])
        W2 = WW[L]*(1+a/k)                 # variation of constants: lane/W changes by (a/k)F/W + xi/W
        pred[L] = W2*(pred[L]/WW[L]+a*F/k/W2+(X[n+1]-m)/W2); WW[L] = W2
        good &= pred[L] == sum(X[i] for i in own)+X[n+1]
    good &= set(WW) == {'H', 'P1', 'P2'}
    # power law of the lane normalizer at the true parameters: V/(n/s)^g bounded
    g = float(A0*H0/C0); lo = hi = 0.0
    for s in (2000, 20000):
        lv = 0.0
        for i in range(s+1, 60*s if s < 9999 else 20*s):
            if 623*i//1250 > 623*(i-1)//1250: lv += math.log1p(float(A0)/((5001*(i-1))//10000))
            r = lv-g*math.log(i/s); lo = min(lo, r); hi = max(hi, r)
    good &= -0.01 < lo and hi < 0.01
    # the schedule in log time at the true parameters. x = log W/Z. Constants of the proof replaced by logT = 20
    th = float(theta(C0, A0, H0)); u = 0.0; lnT = 20.0; tot = 0.0; ratio0 = 0.0
    for k in range(1, 9):
        R = (th*lnT/g+k*math.log(2)+1)*g/(g-th)      # log R_k
        u += (R-ratio0)/(g-th); b = (lnT+R)/g; u += b; ratio0 = R-th*b
        good &= ratio0 >= k*math.log(2); tot += math.exp(-ratio0)
    info(f"lane normalizer: |log V - g log(n/s)| < {max(-lo, hi):.4f}. Eight cycles end near log n = {u:.3g}, sum of Z/W at the ends of B = {tot:.4f}")
    claim(5, good and tot < 1, "lanes H and P: exact variation of constants on a sample path of the array, power law and summable contamination in log time")

# ---------- both behaviours -----------------------------------------------------------------------
def blocks(sign, seed, c=0.2, a=0.95, h=0.19, du=0.004, eps=0.02, umax=690.0, T=2000.0, R=math.exp(28), coup=True):
    """Block model of the three lanes (time blocks of ratio e^du, Gaussian noise of the right variance).
    c=0.2 is outside the range of the question. There the gap g-theta is large enough to see cycles."""
    rng = random.Random(seed); r = 1-h; n = 1e7; u = math.log(n); D = []; Z = []
    past = 3000
    for j in range(-past, 1): m = r*n*math.exp(j*du); D.append(eps*m); Z.append(m)
    H = sign*h*n; W = h*n; P = 0.0; V = 1.0; old = 0.0; nH = h*n; nP = 0.0; ph = 'C'; Zs = Ws = 0; st = 0; out = []; mn = 1e9; hr = []; zw = []
    def back(A, frac):                    # value of A at the ordinal (1-frac) of the present one
        x = -math.log(1-frac)/du; i = int(x); t = x-i
        return A[-1-i]*(1-t)+A[-2-i]*t
    while u < umax:
        dn = n*(math.exp(du)-1); sd = math.sqrt(dn); fr = c/r
        z = a/c/n*(Z[-1]-back(Z, fr)); d = a/c/n*(D[-1]-back(D, fr))
        own = nH if ph == 'C' else nP; f = max(1e-9, (c-own/n)/r)
        F = (D[-1]-back(D, f))*(1 if coup else 0)
        nh = h*dn
        if ph == 'C': H += nh*a/c/n*(H+F)+rng.gauss(0, 1)*sd*math.sqrt(h); W *= 1+nh*a/c/n; nH += nh
        else: P += nh*a/c/n*(P+F)+rng.gauss(0, 1)*sd*math.sqrt(h); V *= 1+nh*a/c/n; nP += nh
        D.append(D[-1]+r*dn*d+rng.gauss(0, 1)*sd*math.sqrt(r)); Z.append(Z[-1]+r*dn*z)
        n *= math.exp(du); u += du
        S = D[-1]+H+P+old; mn = min(mn, S/math.sqrt(n)); hr.append(H/W)
        if ph == 'C' and W > R*Z[-1] and W > 8*st:
            out.append(('C', S)); ph = 'B'; P = 0.0; V = 1.0; Zs = Z[-1]; Ws = W; nP = 0.0; un = u
        elif ph == 'B' and u > un+math.log(2) and V*Zs > T*Ws:
            out.append(('B', S)); zw.append(Z[-1]/W); ph = 'C'; old += P; st += nP; P = 0.0
    return out, mn, (min(hr), max(hr)), max(zw, default=0.0)
def pattern(o): return ''.join('+' if x > 0 else '-' for _, x in o)
def right(o): return all((x > 0) == (p == 'B') for p, x in o)
# ---------- signs at the phase ends ------------------------------------------------------------------
def sign_margins(q=Fr(1, 4), eps=Fr(1, 8), Tc=Fr(4), Rmin=Fr(8), Ec=Fr(8)):
    """Worst case values of S/W on the event E, from the bounds of proof.md, in units of W at the time considered.
    q bounds contamination (one sided) and noise (two sided) of H/W, T = Tc/(c_4 eps), W >= Rmin Z and W >= Ec sum e_i at s_k."""
    Hneg = (-1-q, -1+2*q); Hpos_min = 1-q
    endB = Hneg[0]+Tc/2                    # lower bound of S at e_k: H + P, with P >= (1/2) c_4 eps T W
    endC = Hneg[1]+2*eps/Rmin+1/Ec         # upper bound of S at s_k: H + dust + finished lanes
    esc = Hpos_min-Fr(1, 2)                # lower bound of S for the positive prefix, running lane >= -W/2
    return endB, endC, esc
def true_walk(sign, seed, N=50000, M=400000, eps=0.05):
    """The walk of the question at the pair of claim 1, true integer masks, first phase C_0. Lane sums replace explicit sets."""
    rng = random.Random(seed); a = float(A0); D = [0]; Z = [0.0]; H = 0; nH = 0
    for i in range(1, N+1):
        if 623*i//1250 > 623*(i-1)//1250: H += sign; nH += 1
        else: D.append(D[-1]+(1 if D[-1] <= eps*len(D) else -1)); Z.append(Z[-1]+1)
    W = float(nH); lo, hi = 9.0, -9.0; slo, shi = 1e18, -1e18
    for n in range(N, M):
        k = 5001*n//10000; l = len(D)-1
        if 623*(n+1)//1250 > 623*n//1250:
            m = a*(H+D[l]-D[l-(k-nH)])/k; H += 1 if rng.random() < (1+m)/2 else -1; nH += 1; W *= 1+a/k
        else:
            m = a*(D[l]-D[l-k])/k; D.append(D[l]+(1 if rng.random() < (1+m)/2 else -1))
        x = H/W; lo = min(lo, x); hi = max(hi, x); S = H+D[-1]; slo = min(slo, S); shi = max(shi, S)
    return lo, hi, slo, shi
def check6():
    b, c_, e = sign_margins(); good = b > 0 and c_ < 0 and e > 0
    info(f"worst case on E: S/W >= {b} at the ends of B, S/W <= {c_} at the ends of C, S/W >= {e} always for the positive prefix")
    # negative controls: T halved, no wait for the finished lanes, contamination bound doubled
    good &= sign_margins(Tc=Fr(2))[0] <= 0 and sign_margins(Ec=Fr(1))[1] >= 0 and sign_margins(q=Fr(1, 2))[1] >= 0
    for seed in (1, 2):
        lo, hi, slo, shi = true_walk(-1, seed); good &= -1.25 <= lo and hi <= -0.5 and shi < 0
        lo2, hi2, slo2, shi2 = true_walk(+1, seed); good &= 0.75 <= lo2 and slo2 > 0
        if seed == 1: info(f"true walk at c=0.5001, a=0.86, first phase, n = 50000 to 400000: H/W in [{lo:.3f},{hi:.3f}] for the negative prefix, [{lo2:.3f},{hi2:.3f}] for the positive one")
    claim(6, good, "signs of S on the event E for both prefixes: exact worst-case margins, 3 controls fail, first phase simulated at the pair of claim 1")

# ---------- illustration, not a claim -------------------------------------------------------------
def illustration():
    global ok_all
    # T and R follow the proof: T large enough for P to beat H, R large enough that Z/W < 1/2 at the end of every phase B
    good = True
    for seed in range(5):
        o, _, hr, zw = blocks(-1, seed); good &= len(o) >= 6 and right(o) and hr[1] < -0.5 and hr[0] > -1.5 and zw < 0.5
        o2, mn, hr2, zw2 = blocks(+1, seed); good &= len(o2) >= 6 and mn > 0 and all(x > 0 for _, x in o2)
        if seed == 0:
            info(f"block model, heavy prefix negative: signs of S at phase ends {pattern(o)}, H/W in [{hr[0]:.3f},{hr[1]:.3f}], max Z/W at ends of B {zw:.3f}")
            info(f"block model, heavy prefix positive: signs {pattern(o2)}, min S/sqrt(n) = {mn:.3g}")
    # negative controls: no dust filler in the heavy masks, and T below the size the proof asks for
    c1 = [blocks(-1, s, coup=False)[0] for s in range(5)]; c2 = [blocks(-1, s, T=100.0)[0] for s in range(5)]
    w1, w2 = sum(not right(o) for o in c1), sum(not right(o) for o in c2); good &= w1 == 5 and w2 == 5
    info(f"controls: wrong sign pattern in {w1} of 5 runs without filler ({pattern(c1[0])}), in {w2} of 5 runs with T too small ({pattern(c2[0])})")
    ok_all &= good
    print(f"ILLUSTRATION: {'as expected' if good else 'NOT AS EXPECTED'}  block model at c=0.2, outside the range of the question, not part of any claim", flush=True)

if __name__ == "__main__":
    for f in (check1, check2, check3, check4, check5, check6, illustration): f()
    print("ALL CLAIMS PASS" if ok_all else "SOME CLAIM FAILS")
    sys.exit(0 if ok_all else 1)
