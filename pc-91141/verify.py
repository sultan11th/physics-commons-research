#!/usr/bin/env python3
"""Checker for: d^8 <= C_4 E holds at n=4, and d^(2n) <= C_n E fails for every n>=5 (PC-91141).
Standard library only. Run: python3 -I verify.py . Exact arithmetic is used for everything
that is part of a proof. Lines marked 'test' are independent numerical tests only."""
import sys, random
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, comb
from collections import defaultdict
from decimal import Decimal as De, getcontext
random.seed(20261227)
FAILS = []
def ok(cond, msg):
    print("   [%s] %s" % ("ok" if cond else "FAILED", msg), flush=True)
    if not cond: FAILS.append(msg)
    return cond
def claim(n, start, text):
    print("CLAIM %d: %s  %s" % (n, "PASS" if len(FAILS) == start else "FAIL", text), flush=True)

# ---------- polynomials with rational coefficients: dict exponent tuple -> Fraction ----------
class P:
    def __init__(s, d): s.d = {k: Q(v) for k, v in d.items() if v != 0}
    def __add__(s, o):
        if isinstance(o, R): return NotImplemented
        o = lift(o, s); r = dict(s.d)
        for k, v in o.d.items(): r[k] = r.get(k, 0) + v
        return P(r)
    __radd__ = __add__
    def __neg__(s): return P({k: -v for k, v in s.d.items()})
    def __sub__(s, o): return NotImplemented if isinstance(o, R) else s + (-lift(o, s))
    def __rsub__(s, o): return lift(o, s) - s
    def __mul__(s, o):
        if isinstance(o, R): return NotImplemented
        o = lift(o, s); r = {}
        for k, v in s.d.items():
            for l, w in o.d.items():
                e = tuple(a + b for a, b in zip(k, l)); r[e] = r.get(e, 0) + v * w
        return P(r)
    __rmul__ = __mul__
    def __pow__(s, n):
        r = lift(1, s)
        for _ in range(n): r = r * s
        return r
    def __call__(s, *x):
        t = 0
        for k, v in s.d.items():
            for a, e in zip(x, k): v = v * a ** e
            t = t + v
        return t
    def zero(s): return not s.d
NV = [2]
def lift(o, s=None):
    if isinstance(o, P): return o
    return P({(0,) * NV[0]: o})
def gens(n):
    NV[0] = n
    return [P({tuple(int(i == j) for j in range(n)): 1}) for i in range(n)]
class R:                                   # rational function num/den (never simplified)
    def __init__(s, n, d=1): s.n, s.d = lift(n), lift(d)
    def __add__(s, o): o = rf(o); return R(s.n * o.d + o.n * s.d, s.d * o.d)
    __radd__ = __add__
    def __neg__(s): return R(-s.n, s.d)
    def __sub__(s, o): return s + (-rf(o))
    def __rsub__(s, o): return rf(o) - s
    def __mul__(s, o): o = rf(o); return R(s.n * o.n, s.d * o.d)
    __rmul__ = __mul__
    def __truediv__(s, o): o = rf(o); return R(s.n * o.d, s.d * o.n)
    def __rtruediv__(s, o): return rf(o) / s
    def __pow__(s, k): return R(s.n ** k, s.d ** k)
    def eq(s, o): o = rf(o); return (s.n * o.d - o.n * s.d).zero()
def rf(o): return o if isinstance(o, R) else R(o)

def conv(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] = r[i + j] + x * y
    return r
def autoc(u): return [sum((u[i] * u[i + k] for i in range(len(u) - k)), 0 * u[0]) for k in range(len(u))]
def moments(w, xs, J):
    return [sum(wi * x ** j for wi, x in zip(w, xs)) for j in range(J + 1)]
def central(w, xs, J):
    M = sum(w); m = sum(a * x for a, x in zip(w, xs)) / M
    return [sum(a * (x - m) ** j for a, x in zip(w, xs)) / M for j in range(J + 1)]
def k35(m):   # third and fifth cumulant from raw moments m[0]=1,m[1],...
    return (m[3] - 3 * m[2] * m[1] + 2 * m[1] ** 3,
            m[5] - 5 * m[4] * m[1] - 10 * m[3] * m[2] + 20 * m[3] * m[1] ** 2 + 30 * m[2] ** 2 * m[1]
            - 60 * m[2] * m[1] ** 3 + 24 * m[1] ** 5)
def W1(wu, xu, wv, xv):                      # transport distance on a line
    ev = sorted([(x, w) for x, w in zip(xu, wu)] + [(x, -w) for x, w in zip(xv, wv)])
    t = 0 * ev[0][1]; c = 0 * ev[0][1]
    for (x, w), (y, _) in zip(ev, ev[1:]):
        c = c + w; t = t + abs(c) * (y - x)
    return t

# ============ CLAIM 4: the family for every n >= 5, symbolically in m >= 2 ============
def cert_sign(poly, lo, hi, strict=True):
    """poly(m,b) > 0 for all real m>=2, lo(m)<b<hi(m), lo=ln/ld, hi=hn/hd with positive denominators.
    Put m=2+x, b=(lo+hi*y)/(1+y), y>0. All coefficients >=0 and one with x^0 positive is a proof."""
    (ln, ld), (hn, hd) = lo, hi
    x, y = gens(2); m = x + 2
    sub = lambda p: p(m, lift(0)) if isinstance(p, P) else lift(p)
    ln, ld, hn, hd = map(sub, (ln, ld, hn, hd))
    num = ln * hd + hn * ld * y; den = ld * hd * (1 + y)
    deg = max(k[1] for k in poly.d); r = lift(0)
    for (i, j), v in poly.d.items(): r = r + v * m ** i * num ** j * den ** (deg - j)
    return all(v >= 0 for v in r.d.values()) and any(k[0] == 0 and v > 0 for k, v in r.d.items())
def pos_m(poly):
    """poly(m) > 0 for all m>=2 (no b)."""
    x, y = gens(2); r = poly(x + 2, lift(0))
    return all(v >= 0 for v in r.d.values()) and r.d.get((0, 0), 0) > 0
def at(poly, frac):
    """numerator of poly(m, n/d) after multiplication by d^deg."""
    n, d = frac; deg = max(k[1] for k in poly.d); m, b = gens(2); r = lift(0)
    for (i, j), v in poly.d.items(): r = r + v * m ** i * n ** j * d ** (deg - j)
    return r
m, b = gens(2)
DATA = {
 1: dict(An=(m*m-m-1)*b+2*m*m+2*m+1, Ad=m*m+m+1-(2*m+1)*b, D2=(m*m+3*m+1)*b-1,
      U2=(6*m**2+7*m+2)*b**3-(8*m**3+22*m**2+14*m+4)*b**2-(4*m**5+26*m**4+51*m**3+45*m**2+13*m+2)*b
         +2*m**5+4*m**4+5*m**3+7*m**2+8*m+4,
      G1=2*m**3+2*m**2+m-4-(2*m**3+6*m**2-m-3)*b-(4*m+1)*b**2,
      G2=2*m**3+2*m**2+m-4-(4*m**2-m+3)*b+(4*m+1)*b**2,
      V2=(6*m**2+7*m+2)*b**3-(6*m**3-m**2-2*m)*b**2-(16*m**3+28*m**2+25*m+6)*b+2*m**4+2*m**3+3*m**2+4*m+4,
      lo=(lift(1), m*m+3*m+1), hi=(m, 2*m+5)),
 2: dict(An=(m*m-m-2)*b+2*m*m+4*m+4, Ad=m*m+3*m+4-(2*m+2)*b, D2=(m+1)*b-2,
      U2=(3*m**2+6*m+3)*b**3-(4*m**3+21*m**2+32*m+15)*b**2-(2*m**5+19*m**4+61*m**3+85*m**2+49*m+12)*b
         +m**5+8*m**4+33*m**3+80*m**2+106*m+60,
      G1=m**4+4*m**3+5*m**2+2-(m**4+5*m**3+4*m**2-3*m-1)*b-(2*m**2+3*m+1)*b**2,
      G2=m**4+4*m**3+5*m**2+2-(2*m**3+5*m**2+8*m+3)*b+(2*m**2+3*m+1)*b**2,
      V2=(3*m**2+6*m+3)*b**3-(3*m**3+6*m**2+9*m+6)*b**2-(7*m**3+25*m**2+37*m+15)*b+m**4+6*m**3+21*m**2+38*m+30,
      lo=(lift(2), m+1), hi=(m+3, 2*m+3))}
def claim4():
    st = len(FAILS); print("Claim 4: construction for all n>=5, n=2m+d, degrees (m, m+d), d=1,2, real m>=2")
    for d, D in DATA.items():
        m, b = gens(2); M = m + d; a = R(D["An"], D["Ad"])
        c1 = m * (m + a) / (1 - a); c2 = c1 * (m - 1) * (m + a - 1) / (2 * (2 - a))
        b1 = R(M * (M + b), 1 - b); b2 = b1 * R((M - 1) * (M + b - 1), 2 * (2 - b))
        B1 = R(M * (M - b), 1 + b); B2 = B1 * R((M - 1) * (M - b - 1), 2 * (2 + b))
        ok((B1 + c1).eq(0), "d=%d: V_1 = 0 identically for a = a(m,b)" % d)
        f1, f2 = (R(m + 1), Q(1, 2)) if d == 1 else (R(1), Q(1)); D2 = D["D2"]
        # identities; every bracket below has a certified sign on the interval
        ok((c2 + c1 * b1 + b2).eq(f1 * f2 * R(D["U2"], (2 - b) * (1 + b) * D2)), "d=%d: formula for U_2" % d)
        ok((b1 + c1).eq(R(2 * b * M * (M + 1), (1 - b) * (1 + b))), "d=%d: formula for U_1" % d)
        ok((B2 + c1 * B1 + c2).eq(f1 * f2 * R((M - b) * D["V2"], (1 + b) ** 2 * (2 + b) * D2)), "d=%d: formula for V_2" % d)
        g = R(m * (m + 1) ** 2, 2) if d == 1 else R(m + 2)
        ok((c1 * b2 + c2 * b1).eq(g * R((M - b) * (M + b) * D["G1"], (2 - b) * (1 - b) * (1 + b) * D2)), "d=%d: formula for c1 b2 + c2 b1" % d)
        ok((c1 * B2 + c2 * B1).eq(g * R((M - b) ** 2 * D["G2"], (1 + b) ** 2 * (2 + b) * D2)), "d=%d: formula for c1 b2' + c2 b1'" % d)
        lo, hi = D["lo"], D["hi"]; one = lift(1)
        ok(pos_m(lo[0]) and pos_m(lo[1]) and pos_m(hi[0]) and pos_m(hi[1]) and pos_m(hi[1] - hi[0])
           and pos_m(hi[0] * lo[1] - lo[0] * hi[1]), "d=%d: 0 < lo < hi < 1" % d)
        ok(pos_m(at(D["U2"], lo)) and pos_m(-at(D["U2"], hi)), "d=%d: U_2 bracket positive at lo, negative at hi: a root b in (lo,hi)" % d)
        ok(all(cert_sign(p, lo, hi) for p in (D["Ad"], D["D2"], D["An"] - 2 * D["Ad"], 3 * D["Ad"] - D["An"])),
           "d=%d: denominators positive and 2 < a < 3 on (lo,hi)" % d)
        ok(all(cert_sign(D[k], lo, hi) for k in ("V2", "G1", "G2")), "d=%d: V_2, c1b2+c2b1, c1b2'+c2b1' positive on (lo,hi)" % d)
    m, b = gens(2)
    ok(not cert_sign(DATA[1]["U2"], DATA[1]["lo"], DATA[1]["hi"]), "negative control: the sign certificate rejects a bracket that changes sign")
    ok(not cert_sign(DATA[1]["V2"], DATA[1]["lo"], (lift(1), lift(2))), "negative control: V_2 is not certified on the too long interval (lo,1/2)")
    claim(4, st, "for every n>=5 two homometric n-atom probabilities with orders p+q=2n+2 (sign certificates, all m>=2)")

# ============ CLAIM 5: independent check on n = 5..24, and growth of d^(2n)/E ============
def weights(m, a):
    c = [Q(1)]
    for i in range(m): c.append(c[-1] * (m - i) * (m + a - i) / ((i + 1) * (i + 1 - a)))
    return c
def cs(x):                                    # (cos x, sin x), |x|<=4, in Decimal
    c = s = De(0); t = De(1); k = 0
    while abs(t) > De(10) ** (-getcontext().prec - 5) or k < 8:
        if k % 4 == 0: c += t
        elif k % 4 == 1: s += t
        elif k % 4 == 2: c -= t
        else: s -= t
        k += 1; t = t * x / k
    return c, s
def V(w, x, t):
    c = s = De(0)
    for a, y in zip(w, x):
        u, v = cs(t * y); c += a * u; s += a * v
    return c, s
def T(w, x, s, t):
    (a, b), (c, d), (e, f) = V(w, x, s), V(w, x, t), V(w, x, s + t); g, h = a * c - b * d, a * d + b * c
    return g * e + h * f                      # Re[(g+ih)(e-if)]
GRID = [(De(1) / 2, De(1) / 2), (De(1) / 4, De(1) / 4), (De(1) / 2, De(1) / 4), (De(3) / 4, De(1) / 4), (De(1), -De(1) / 2),
        (De(1), -De(1) / 4), (De(3) / 8, De(3) / 8), (De(7) / 10, De(3) / 10)]
def Esample(wu, xu, wv, xv): return max(abs(T(wu, xu, s, t) - T(wv, xv, s, t)) for s, t in GRID)
def todec(q): q = Q(q); return De(q.numerator) / De(q.denominator)
def claim5():
    st = len(FAILS); print("Claim 5: explicit pairs, independent of the certificates of claim 4")
    good = True
    for mm in range(1, 9):
        for _ in range(3):
            a = Q(random.randrange(-300, 300), 101)
            c = weights(mm, a)
            if sum(c) == 0: continue
            z = central(c, [Q(i) for i in range(mm + 1)], 2 * mm + 1)
            good &= all(z[j] == 0 for j in range(1, 2 * mm + 1, 2)) and z[2 * mm + 1] != 0
    ok(good, "factor lemma: odd centred moments vanish below order 2m+1 and not at 2m+1 (random rational a, m=1..8)")
    allok = True; getcontext().prec = 75; info = []
    for n in range(5, 25):
        d = 1 if n % 2 else 2; mm = (n - d) // 2; M = mm + d; D = DATA[d]
        ev = lambda p: Q(p[0](Q(mm), Q(0))) / Q(p[1](Q(mm), Q(0)))
        lo, hi = ev(D["lo"]), ev(D["hi"]); f = lambda x: D["U2"](Q(mm), x)
        for _ in range(300):
            mid = Q(round((lo + hi) / 2 * (1 << 330)), 1 << 330)
            if f(mid) > 0: lo = mid
            else: hi = mid
        assert f(lo) > 0 >= f(hi)
        x = lo; a = Q(D["An"](Q(mm), x)) / Q(D["Ad"](Q(mm), x))
        C, B = weights(mm, a), weights(M, x); U, W = conv(C, B), conv(C, B[::-1])
        S = sum(U); U = [u / S for u in U]; W = [w / S for w in W]
        W = [w / sum(W) for w in W]; eps = Q(1, 10 ** 85)
        g = abs(U[2]) < eps and W[1] == 0 and all(u > Q(1, 10 ** 40) for i, u in enumerate(U) if i != 2) and all(w > Q(1, 10 ** 40) for i, w in enumerate(W) if i != 1)
        au, aw = autoc(U), autoc(W); g &= all(p == q for p, q in zip(au, aw)) and len([u for u in U if u > eps]) == n == len([w for w in W if w > eps])
        xs = [Q(i) for i in range(n + 1)]; zu, zw = central(U, xs, 2 * M + 1), central(W, xs, 2 * M + 1)
        p = next(j for j in range(1, 2 * M + 2) if zu[j] != zw[j]); q = next(j for j in range(1, 2 * M + 2) if zu[j] != (-1) ** j * zw[j])
        g &= p + q == 2 * n + 2; allok &= g
        if n <= 8:
            mu = sum(u * y for u, y in zip(U, xs)); mw = sum(u * y for u, y in zip(W, xs))
            U[2] = Q(0); xu = [(y - mu) / n for y in xs]; xw = [(y - mw) / n for y in xs]
            d1 = min(W1(U, xu, W, xw), W1(U, xu, W[::-1], [-y for y in xw[::-1]]))
            du, dw = [todec(v) for v in U], [todec(v) for v in W]; rat = []
            for e in (0, 1, 2, 3, 4):
                h = De(1) / 2 ** e
                E = Esample(du, [todec(v) * h for v in xu], dw, [todec(v) * h for v in xw]); rat.append((h * todec(d1)) ** (2 * n) / E)
            slope = [float(r2 / r1) for r1, r2 in zip(rat, rat[1:])]
            allok &= all(3.5 < z < 4.5 for z in slope[1:])
            info.append("n=%d p=%d q=%d b=%.6f a=%.6f d(1)=%.5e growth of d^2n/E per halving of h: %s" % (n, p, q, float(x), float(a), float(d1), " ".join("%.3f" % z for z in slope)))
    for s in info: print("      test:", s)
    ok(allok, "test, n=5..24, at a 330-bit rational approximation of the root b: U_2 vanishes to 85 digits, V_1=0 exactly, the other n weights of each image are positive, equal weighted differences, p+q=2n+2, and for n=5..8 d^(2n)/E grows by about 4 per halving (the exact statement is claim 4)")
    n, mm, M = 5, 2, 3; x = Q(1, 5); a = Q(DATA[1]["An"](Q(2), x)) / Q(DATA[1]["Ad"](Q(2), x))
    U = conv(weights(2, a), weights(3, x)); ok(len([u for u in U if u != 0]) == 6, "negative control: b=1/5 instead of the root gives 6 atoms in U")
    claim(5, st, "numerical confirmation of claim 4: approximate pairs for n=5..24 and direct growth of d^(2n)/E for n=5..8")

# ============ CLAIM 1: homometric pairs with at most 4 atoms ============
def primit(X, Y):
    g = 0
    for z in X + Y: g = gcd(g, z)
    return tuple(x // g for x in X), tuple(y // g for y in Y)
def claim1():
    st = len(FAILS); print("Claim 1: classification for at most four atoms")
    allow = set()
    def add(X, Y):
        rX, rY = tuple(max(X) - x for x in X[::-1]), tuple(max(Y) - y for y in Y[::-1])
        for A in (X, rX):
            for B_ in (Y, rY): allow.add((A, B_)); allow.add((B_, A))
    add((0, 1, 2, 4), (0, 1, 3, 4)); add((0, 1, 2, 5), (0, 1, 3, 5)); add((0, 1, 3), (0, 1, 2, 3))
    good, cnt, seen = True, 0, set()
    for N in range(2, 81):
        d = defaultdict(list)
        for r in (0, 1, 2):
            for I in combinations(range(1, N), r):
                X = (0,) + I + (N,); d[frozenset(b - a for a, b in combinations(X, 2))].append(X)
        for L in d.values():
            for X, Y in combinations(L, 2):
                if tuple(N - x for x in X[::-1]) == Y: continue
                cnt += 1; k = primit(X, Y); seen.add(k); good &= k in allow
    ok(good and cnt > 0, "supports in {0..N}, N<=80: all %d pairs with equal difference sets that are not mirror images are the three listed types" % cnt)
    # families, symbolically
    t, be = gens(2); one = lift(1)
    C, B = [one, t], [one, -t, one, be]; U, W = conv(C, B), conv(C, B[::-1])
    ok(all((x - y).zero() for x, y in zip(U, [one, 0 * t, 1 - t * t, be + t, t * be])) and all((x - y).zero() for x, y in zip(W, [be, 1 + t * be, 0 * t, 1 - t * t, t]))
       and all((x - y).zero() for x, y in zip(autoc(U), autoc(W))), "family F1: product form, zeros and equal autocorrelation")
    k, bb, c = gens(3); C, B = [lift(1), k, c], [lift(1), -k, bb]; U, W = conv(C, B), conv(C, B[::-1]); rel = 1 + bb * c - k * k
    ok(U[1].zero() and (W[2] - rel).zero() and (U[2] - rel - (bb - 1) * (1 - c)).zero() and (U[3] - k * (bb - c)).zero() and (W[1] - k * (bb - 1)).zero()
       and (W[3] - k * (1 - c)).zero(), "family F2: zeros modulo k^2=1+bc and the other weights")
    s, = gens(1); C, B = [s, -s * s, s ** 3 - s], [s, s * s, s, lift(1)]; U, W = conv(C, B), conv(C, B[::-1])
    ok(U[1].zero() and U[2].zero() and W[1].zero() and W[3].zero(), "family F3: C=(1,-s,s^2-1), B=(1,s,1,1/s), zeros")
    # exhaustive integer weights
    good = True; cnt = defaultdict(int); WMAX = 8
    def match(U, W, N):
        for u, w in ((U, W), (U, W[::-1]), (U[::-1], W), (U[::-1], W[::-1]), (W, U), (W[::-1], U), (W, U[::-1]), (W[::-1], U[::-1])):
            if N == 3 or N == 2:                       # U divisible by 1+tz with t=w[N]/u[0]>0
                t = w[N] / u[0]
                if sum(u[i] * (-1 / t) ** i for i in range(N + 1)) == 0: return "grid"
            sup = [i for i, z in enumerate(u) if z]; suw = [i for i, z in enumerate(w) if z]
            if len(sup) == 4 and sup == suw and sup[1] + sup[2] == N:
                u0, u1, u2, u3 = (u[i] for i in sup)
                if u0 * u3 == u1 * u2 and [w[i] for i in sup] == [u1, u0, u3, u2]: return "2x2"
            if N == 4 and u[1] == 0 and w[2] == 0:
                r = u[0]; x = [z / r for z in u]; y = [z / r for z in w]
                t, be = y[4], y[0]
                if x == [1, 0, 1 - t * t, be + t, t * be] and y == [be, 1 + t * be, 0, 1 - t * t, t]: return "F1"
                bb, c = y[0], y[4]
                if c < 1 < bb:
                    kk = x[3] / (bb - c)
                    if kk > 0 and kk * kk == 1 + bb * c and x[4] == bb * c and x[2] == (bb - 1) * (1 - c) and y[1] == kk * (bb - 1) and y[3] == kk * (1 - c): return "F2"
            if N == 5 and u[1] == 0 == u[2] and w[1] == 0 == w[3]:
                r = u[0]; x = [z / r for z in u]; y = [z / r for z in w]; s = 1 / y[0]
                if x == [1, 0, 0, 1 / s + s * (s * s - 2), s * s - 2, (s * s - 1) / s] and y == [1 / s, 0, (s * s - 1) / s, 0, s * (s * s - 2), s * s - 1]: return "F3"
        return None
    for N in range(2, 9):
        h = defaultdict(list)
        for r in (0, 1, 2):
            for I in combinations(range(1, N), r):
                for w in product(range(1, WMAX + 1), repeat=r + 2):
                    g = 0
                    for z in w: g = gcd(g, z)
                    if g > 1: continue
                    U = [0] * (N + 1)
                    for i, z in zip((0,) + I + (N,), w): U[i] = z
                    if U > U[::-1]: continue
                    S = sum(w); h[(N,) + tuple(Q(z, S * S) for z in autoc(U)[1:])].append(U)
        for L in h.values():
            for U, W in combinations(L, 2):
                U1, W1_ = [Q(z, sum(U)) for z in U], [Q(z, sum(W)) for z in W]
                g = 0
                for i in range(N + 1):
                    if U[i] or W[i]: g = gcd(g, i)
                ty = match(U1[::g], W1_[::g], N // g); good &= ty is not None; cnt[ty] += 1
    ok(good, "all homometric pairs with span <=8 and integer weights 1..%d are in the families: %s" % (WMAX, dict(cnt)))
    U, W = [Q(z, 12) for z in (4, 0, 3, 4, 1)], [Q(z, 12) for z in (2, 5, 0, 3, 2)]
    ok(autoc(U) == autoc(W) and match(U, W, 4) == "F1" and U[4] / U[0] == Q(1, 4) and W[4] / U[0] == Q(1, 2), "the example (1,4,3,0,4)/12, (2,5,0,3,2)/12 of the proposers' note is F1 with t=beta=1/2, after a reflection of the first image")
    s = Q(3); U = [Q(1), Q(0), Q(0), 1 / s + s * 7, Q(7), 8 / s]; W = [1 / s, Q(0), 8 / s, Q(0), 21 + 0 * s, Q(8)]
    ok(autoc(U) == autoc(W) and match(U, W, 5) == "F3", "F3 at s=3 is a homometric pair and is recognized")
    W[2] += Q(1, 100); ok(autoc(U) != autoc(W) and match(U, W, 5) is None, "negative control: a changed weight is rejected")
    claim(1, st, "homometric pairs with at most 4 atoms: 2x2 products, four-site grids, F1, F2, F3 (not a machine proof, the proof is in proof.md, exhaustive finite tests here)")

# ============ CLAIM 2: the algebra behind the bound for n=4 ============
def claim2():
    st = len(FAILS); print("Claim 2: d^8 <= C E at n=4, algebraic inputs of the proof and a direct test")
    sg, dl = gens(2)
    k3, k5 = k35([lift(1), dl, sg, dl, sg, dl]); g3 = 1 - 3 * sg + 2 * dl ** 2; g5 = 1 - 15 * sg + 30 * sg ** 2 + 20 * dl ** 2 - 60 * sg * dl ** 2 + 24 * dl ** 4
    ok((k3 - dl * g3).zero() and (k5 - dl * g5).zero(), "three-site factor: kappa_3 = delta g3, kappa_5 = delta g5")
    r = lift(0)
    for (i, j), v in g5.d.items(): r = r + v * sg ** i * ((3 * sg - 1) * Q(1, 2)) ** (j // 2)
    ok((r + 3 * (2 * sg - 1) * (sg - 1)).zero(), "on g3=0: g5 = -3(2 sigma-1)(sigma-1)")
    J = (-3) * (40 * dl - 120 * sg * dl + 96 * dl ** 3) - 4 * dl * (-15 + 60 * sg - 60 * dl ** 2)
    ok(all(g3(s, d) == 0 == g5(s, d) and J(s, d) != 0 for s in (Q(1, 2), Q(1)) for d in (s, -s)), "Jacobian of (g3,g5) is nonzero at the four common zeros")
    q, be = gens(2); M = q + be
    mom = [R(1)] + [R((-1) ** j + 1 + be * 2 ** j, M) for j in range(1, 6)]; k3, k5 = k35(mom)
    N5 = 8*q**4-45*q**3+60*q**2+(120*q+105*q**2-88*q**3)*be+(60+105*q+88*q**2)*be**2-(45+8*q)*be**3
    ok(k3.eq(R(4 * be * (q * (2 * q - 3) - be * (2 * q + 3)), M ** 3)) and k5.eq(R(4 * be * N5, M ** 5)), "F1, factor B: formulas for kappa_3 and kappa_5")
    r = lift(0)
    for (i, j), v in N5.d.items(): r = r + v * q ** i * (q * (2 * q - 3)) ** j * (2 * q + 3) ** (3 - j)
    ok((r - 192 * q ** 4 * (3 - q) * (3 * q - 1)).zero(), "F1: on the zero curve of kappa_3 the kappa_5 bracket is a positive multiple of (3-q)(3q-1), q in [3/2,2]")
    k, z = gens(2)
    ok((k * (k - 1) * k * (k + 1) - (k * k - 1) * (64 - k * k) - (k * k - 1) * (2 * k * k - 64)).zero(), "F2: elimination, both kappa_3 zero forces k=1 or k^2=32")
    ok(Q(32) > (2 + 2) ** 2 and (lambda x: x * x - 2 * x - 8)(Q(4)) == 0, "F2: c<=1 forces k<=4, so k^2=32 is excluded")
    s, = gens(1)
    m1 = [R(1)] + [R((-1) ** j + (s * s - 1), s * s - s) for j in range(1, 6)]; k3C, _ = k35(m1)
    ok(k3C.eq(R((s + 1) * (s * s - 2) * (s * s - 8 * s + 8), (s * (s - 1)) ** 3)), "F3, factor C: kappa_3")
    m1 = [R(1)] + [R(s * ((-1) ** j + 1) + 2 ** j, (s + 1) ** 2) for j in range(1, 6)]; k3B, _ = k35(m1)
    ok(k3B.eq(R(4 * s * (s - 1) * (2 * s * s + 7 * s + 7), (s + 1) ** 6)), "F3, factor B: kappa_3 is positive for s>1")
    # direct test: E/d^8 over random and degenerate members, both orientations, all scales
    getcontext().prec = 60; mn = {}; N = 0
    def rnd(): return De(10) ** De(random.uniform(-4, 4))
    for it in range(2000):
        ty = it % 5; tuned = (it // 5) % 2     # tuned members have a vanishing third cumulant in one factor
        if ty == 0:
            y = De(random.uniform(0.001, 0.5)); p, r = rnd(), rnd(); xu = [De(0), y, 1 - y, De(1)]
            U = [De(1), p, r, p * r]; W = [r, p * r, De(1), p]; xs = [xu, xu]
        else:
            if ty == 1:
                t = rnd(); b2 = rnd(); b1 = De(random.uniform(-1, 1)) * b2.sqrt() if it % 2 else rnd() * b2.sqrt(); C, B = [De(1), t], [De(1), b1, b2]
                if tuned: B = [todec(z) for z in weights(2, Q(random.randrange(-999, 999), 1000))]
            elif ty == 2:
                t = De(1) / (1 + rnd()); C, B = [De(1), t], [De(1), -t, De(1), rnd()]
                if tuned: t = De(random.uniform(0.001, 0.499)); q = 2 - t; C, B = [De(1), t], [De(1), -t, De(1), q * (2 * q - 3) / (2 * q + 3)]
            elif ty == 3:
                bb, c = 1 + rnd(), 1 / (1 + rnd()); k = (1 + bb * c).sqrt()
                if tuned and it % 4 < 2: k = De(random.uniform(1.001, 3.999)); c = k * (k - 1) / (k + 8); bb = (k * k - 1) / c
                elif tuned: k = De(random.uniform(6.83, 7.999)); bb = k * (k + 1) / (8 - k); c = (k * k - 1) / bb
                C, B = [De(1), k, c], [De(1), -k, bb]
            else:
                s = 4 + 2 * De(2).sqrt() if tuned else De(2).sqrt() + rnd(); C, B = [De(1), -s, s * s - 1], [De(1), s, De(1), 1 / s]
            U, W = conv(C, B), conv(C, B[::-1])
            if min(U) < -De(10) ** -40 or min(W) < -De(10) ** -40: continue
            xs = [[De(i) / (len(U) - 1) for i in range(len(U))]] * 2
        S = sum(U); U = [abs(u) / S for u in U]; W = [abs(w) / S for w in W]
        mu, mw = sum(a * x for a, x in zip(U, xs[0])), sum(a * x for a, x in zip(W, xs[1]))
        L = De(1) / 10 ** random.randrange(0, 4); xu = [(x - mu) * L for x in xs[0]]; xw = [(x - mw) * L for x in xs[1]]
        d = min(W1(U, xu, W, xw), W1(U, xu, W[::-1], [-x for x in xw[::-1]]))
        if d < De(10) ** -12: continue
        N += 1; v = Esample(U, xu, W, xw) / d ** 8; mn[ty] = min(v, mn.get(ty, v))
    lo = min(mn.values())
    print("      test: smallest E/d^8 in %d members (2x2, grid, F1, F2, F3): %s" % (N, " ".join("%.2e" % mn[i] for i in range(5))))
    ok(lo > De(10) ** -6, "test: E/d^8 stays above 1e-6 in the sample")
    claim(2, st, "algebra of the proof that d^8 <= C_4 E at n=4, checked exactly, and a sampling test (not a machine proof, the compactness steps are only in proof.md)")

# ============ CLAIM 3: exponent 8 is sharp at n=4 ============
def claim3():
    st = len(FAILS); print("Claim 3: exponent 8 cannot be lowered at n=4")
    a = Q(1, 3); C, B = weights(1, a), weights(2, a); U, W = conv(C, B), conv(C, B[::-1]); S = sum(U)
    U = [u / S for u in U]; W = [w / S for w in W]; xs = [Q(i) for i in range(4)]
    zu, zw = central(U, xs, 6), central(W, xs, 6); p = next(j for j in range(1, 7) if zu[j] != zw[j]); q = next(j for j in range(1, 7) if zu[j] != (-1) ** j * zw[j])
    print("      U =", " ".join(map(str, U)), "  V =", " ".join(map(str, W)))
    ok(min(U) > 0 and min(W) > 0 and autoc(U) == autoc(W) and (p, q) == (5, 3), "rational positive pair with 4 atoms, equal weighted differences, orders 5 and 3")
    ok(p + q != 10, "negative control: the pair does not reach p+q=10")
    claim(3, st, "a 4-atom pair with p+q=8, so d^8 is the best power at n=4")

if __name__ == '__main__':
    todo = [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5]     # optional: python3 -I verify.py 3 runs claim 3 only
    for i in todo: (claim1, claim2, claim3, claim4, claim5)[i - 1]()
    print("ALL %d CLAIMS PASS" % len(todo) if not FAILS else "FAILED CHECKS: %s" % FAILS)
    sys.exit(0 if not FAILS else 1)
