#!/usr/bin/env python3
"""Checker for: three separated drag peaks on the bed cos 2x + c cos x + s sin x with c = -3e-6, s = 1/2.
Run from this folder: python3 -I verify.py    (needs mpmath only. Option --jobs N runs N states at a time)
All numbers used in the proof are intervals (230 bits, outward rounding). Only + - * / and sqrt are taken from mpmath.iv.
Its exp is not always an enclosure (misses up to 3e-73 in relative size at 230 bits, see src/ivexp_test.py), so exp, sin, cos and pi are built here
from Taylor polynomials with explicit remainders. Lemma numbers refer to proof.md.
"""
import json, multiprocessing, os, random, sys, time
from fractions import Fraction
import mpmath
from mpmath import iv, mp

iv.prec = 230
mp.prec = 400
HERE = os.path.dirname(os.path.abspath(__file__))
STEP = Fraction(1, 20)          # step of the trapezoidal rule
KLO, KHI = -720, 2160           # nodes u = k*STEP, that is u from -36 to 108

# ---------------------------------------------------------------- interval helpers
def I(fr):                      # exact rational -> interval
    fr = Fraction(fr)
    return iv.mpf(fr.numerator) / iv.mpf(fr.denominator)
def up(x):                      # upper end, as a point interval
    return iv.mpf(x.b)
def lo(x):
    return iv.mpf(x.a)
def mag(x):                     # upper bound of |x|
    return up(abs(x))
def hull(*xs):                  # upper bound of the maximum
    m = xs[0]
    for x in xs[1:]:
        if x.b > m.b: m = x
    return up(m)
def low(*xs):                   # lower bound of the minimum
    m = xs[0]
    for x in xs[1:]:
        if x.a < m.a: m = x
    return lo(m)
PM = iv.mpf([-1, 1])
FACT = [1]
for _n in range(1, 40): FACT.append(FACT[-1]*_n)
def reduce_(x):                 # x/2^k with |x|/2^k <= 1/256
    m, k = mag(x), 0
    while m.b*256 > 1: m, k = m/2, k + 1
    return x/iv.mpf(2**k), k
def power(x, n):               # by multiplication only
    v = x
    for _ in range(n - 1): v = v*x
    return v
def exp(x):                     # Taylor polynomial of degree 24, remainder <= 2|t|^25/25!, then k squarings
    t, k = reduce_(iv.mpf(x)); v = iv.mpf(0)
    for n in range(24, -1, -1): v = v*t + iv.mpf(1)/FACT[n]
    v += PM*(2*power(mag(t), 25)/FACT[25])
    for _ in range(k): v = v*v
    return v
def sincos(x):                  # alternating series, remainder <= first omitted term, then k angle doublings
    t, k = reduce_(iv.mpf(x)); t2 = t*t; a = iv.mpf(0); b = iv.mpf(0)
    for n in range(11, -1, -1):
        sg = 1 if n % 2 == 0 else -1
        a = a*t2 + iv.mpf(sg)/FACT[2*n + 1]; b = b*t2 + iv.mpf(sg)/FACT[2*n]
    m = power(mag(t2), 12)
    s = t*(a + PM*(m/FACT[25])); c = b + PM*(m/FACT[24])
    for _ in range(k): s, c = 2*s*c, 1 - 2*s*s
    return s, c
def sin(x): return sincos(x)[0]
def machin():                   # pi = 16 atan(1/5) - 4 atan(1/239), exact rational partial sums
    def at(n):
        s = sum(Fraction((-1)**j, (2*j + 1)*n**(2*j + 1)) for j in range(130))
        return s, Fraction(1, 261*n**261)
    (a, ea), (b, eb) = at(5), at(239)
    v, r = 16*a - 4*b, 16*ea + 4*eb
    cut = Fraction(1, 2**255); m = Fraction(int(v*2**255), 2**255)     # m <= v < m + cut
    assert r < cut
    return iv.mpf([(I(m) - I(cut)).a, (I(m) + 2*I(cut)).b])
class Z:                        # complex number with interval parts
    __slots__ = ('r', 'i')
    def __init__(self, r, i=0): self.r, self.i = iv.mpf(r), iv.mpf(i)
    def __add__(a, b): return Z(a.r + b.r, a.i + b.i)
    def __sub__(a, b): return Z(a.r - b.r, a.i - b.i)
    def __mul__(a, b): return Z(a.r*b.r - a.i*b.i, a.r*b.i + a.i*b.r)
    def conj(a): return Z(a.r, -a.i)
    def scale(a, t): return Z(a.r*t, a.i*t)
    def inv(a):
        n = a.r*a.r + a.i*a.i
        return Z(a.r/n, -a.i/n)
    def mag(a): return up(iv.sqrt(up(a.r*a.r + a.i*a.i)))
def cis(t):
    s, c = sincos(t)
    return Z(c, s)
PI = machin()

# ---------------------------------------------------------------- the explicit state (proof.md, Section 3)
class State:
    def __init__(self, c, s, e, q, w):
        self.e = I(e); e_ = self.e; self.c, self.s = I(c), I(s)
        self.q = [I(t) for t in q]; self.w = [I(t) for t in w]; self.wf = [Fraction(t) for t in w]
        q, w = self.q, self.w
        assert all(t > 0 for t in self.wf)
        self.r = [q[j] - w[j] for j in (0, 1)]; self.d = [q[j] + w[j] for j in (0, 1)]
        # cavity i runs from d[i] to the next r. Half lengths:
        self.h = [(self.r[1] - self.d[0])/2, (self.r[0] + 2*PI - self.d[1])/2]
        assert all(t.a > 0 for t in self.h)
        # Taylor coefficients of S (Lemma 3)
        k = [None]
        for n in range(1, 5):
            t = Z(0)
            for j in (0, 1): t = t + cis(-n*self.r[j]) - cis(-n*self.d[j])
            k.append(t.scale(iv.mpf(1)/(2*n)))
        T = [Z(1)]
        for n in range(1, 5):
            t = Z(0)
            for m in range(1, n + 1): t = t + (k[m]*T[n - m]).scale(iv.mpf(m))
            T.append(t.scale(iv.mpf(1)/n))
        ph = cis((w[0] + w[1] - PI)/2)
        S = [ph*t for t in T]
        # coefficients of P
        S0i = S[0].inv()
        Pm2 = Z(0, -2/e_)*S0i
        Pm1 = (Z(self.s/(2*e_), -self.c/(2*e_)) - Pm2*S[1])*S0i
        rest = Pm1*S[1] + Pm2*S[2]
        self.p0 = (1 - rest.r)/S[0].r                    # makes the mass exactly 1
        self.delta = self.p0*S[0].i + rest.i             # imaginary residual
        self.p1, self.p2 = Pm1.conj(), Pm2.conj()
        W1 = Pm2*S[3] + Pm1*S[2] + S[1].scale(self.p0) + self.p1*S[0]
        W2 = Pm2*S[4] + Pm1*S[3] + S[2].scale(self.p0) + self.p1*S[1] + self.p2*S[0]
        b1, b2 = Z(self.c/2, -self.s/2), Z(iv.mpf(1)/2)
        ie = Z(0, 1/e_)
        f1, f2 = W1 + ie*b1, W2 + (ie*b2).scale(iv.mpf(4))
        self.D = (Z(0, 1)*b1*f1.conj() + Z(0, 2)*b2*f2.conj()).r
    def P(self, x):
        Sn, C = sincos(x)
        return self.Pcs(C, Sn)
    def Pcs(self, C, Sn):
        return self.p0 + 2*(self.p1.r*C - self.p1.i*Sn) + 2*(self.p2.r*(2*C*C - 1) - self.p2.i*2*Sn*C)
    def signs(self):            # P > 0 at the four contact ends, P < 0 somewhere in each cavity
        good = all(self.P(x).a > 0 for x in self.r + self.d)
        for i in (0, 1):
            good &= any(self.P(self.d[i] + 2*self.h[i]*I(Fraction(t, 40))).b < 0 for t in range(1, 40))
        return good
    def Qstar(self, i):         # upper bound of |Q| on the closed disc (Lemma 5)
        h, wi, wn = self.h[i], self.w[i], self.w[1 - i]
        sh = (exp(h) - exp(-h))/2; ch = (exp(h/2) + exp(-h/2))/2
        s1, s2, s3 = sin(h), sin(wi), sin(h + wi)
        assert s1.a > 0 and s2.a > 0 and s3.a > 0
        return up((sh/s1)*ch/low(s2, s3))
    def cavity(self, i):        # enclosures of A_i = int g'' and B_i = int (x - mid) g''
        h, d, wi, wn = self.h[i], self.d[i], self.w[i], self.w[1 - i]
        H = I(STEP); A = iv.mpf(0); B = iv.mpf(0); e4h = 4*self.e*h*H
        (sd, cd), (swi, cwi), (swn, cwn) = sincos(d), sincos(wi), sincos(wn)
        E, fac = exp(-2*I(KLO*STEP)), exp(-2*H)
        for k in range(KLO, KHI + 1):
            t1 = 1/(1 + E); t2 = E/(1 + E)
            y1, y2 = h*t1, h*t2; (s1, c1), (s2, c2) = sincos(y1), sincos(y2)
            root = iv.sqrt(s1*(s2*cwn + c2*swn)/(s2*(s1*cwi + c1*swi)))
            co, si = 1 - 2*s1*s1, 2*s1*c1                      # cos and sin of 2 y1 = x - d
            g = e4h*self.Pcs(cd*co - sd*si, sd*co + cd*si)*root*t1*t2
            A += g; B += g*(y1 - y2); E *= fac
        Pd = mag(self.p0) + 2*self.p1.mag()*exp(h) + 2*self.p2.mag()*exp(2*h)
        C = up(self.e*h*Pd*iv.sqrt(self.Qstar(i)))
        quad = 2*C*I(Fraction(16, 3))/(exp(PI*PI/(2*H)) - 1)
        tail = 4*C*exp(-I(KHI*STEP)) + 4*C*exp(3*I(KLO*STEP))/3
        err = up(quad + tail)
        A += iv.mpf([-1, 1])*err
        B += iv.mpf([-1, 1])*up(h*err)
        return A, B
    def certify(self):          # epsilon (Lemma 6), M (Lemma 7), error of D (Theorem 1)
        ok = self.signs()
        AB = [self.cavity(0), self.cavity(1)]
        pi2 = 2*PI
        eta = up(self.e*mag(self.delta))
        A = hull(mag(AB[0][0]), mag(AB[1][0])); B = up(mag(AB[0][1]) + mag(AB[1][1]))
        tau = A + pi2*eta; tau2 = 2*tau + B/pi2; tau3 = tau2 + pi2*eta
        self.eps = up(pi2*tau2 + B + pi2*tau3)
        Pc = mag(self.p0) + 2*self.p1.mag() + 2*self.p2.mag()
        self.Lb = up(4 + mag(self.c) + mag(self.s))
        Cs = sum(self.e*Pc*iv.sqrt(self.Qstar(i))*iv.sqrt(2*self.h[i]) for i in (0, 1))
        self.M = up(2*Cs + 2*self.Lb + eta)
        self.err = self.bound(iv.mpf(0))
        return ok
    def bound(self, rho):       # bound of |D(mu) - D(nu)| when the bed coefficients move by at most rho in total
        M = self.M + 2*rho; ep = self.eps + 2*rho
        if not (3*ep).b <= M.a: return iv.mpf(10)**9
        X = up(3*M*M*ep)
        g = mp.mpf(X.b)**(mp.mpf(1)/3)*(1 + mp.mpf(10)**-20)   # a guess, then the cube is tested in interval arithmetic
        g = I(Fraction(int(mp.ceil(g*mp.mpf(10)**60)), 10**60))
        assert (g*g*g).a >= X.b
        return up(2*g + rho)

# ---------------------------------------------------------------- independent numerical check (not part of the proof)
def direct_check(c, s, e, q, w, n=160):
    """Nodes and weights on the contacts, used by audit() to integrate the density against 1, b, b' and the kernel G itself."""
    old = mp.dps; mp.dps = 40
    F = lambda t: mp.mpf(Fraction(t).numerator)/Fraction(t).denominator
    c, s, e = F(c), F(s), F(e); q = [F(t) for t in q]; w = [F(t) for t in w]
    r = [q[j] - w[j] for j in (0, 1)]; d = [q[j] + w[j] for j in (0, 1)]
    b = lambda x: mp.cos(2*x) + c*mp.cos(x) + s*mp.sin(x)
    db = lambda x: -2*mp.sin(2*x) - c*mp.sin(x) + s*mp.cos(x)
    # nodes x and quadrature weights of sqrt(ratio)/(2 pi) dx on both contacts (x = q - w cos th, midpoint rule)
    pts = []
    for j in (0, 1):
        o = 1 - j
        for k in range(n):
            th = mp.pi*(k + mp.mpf(1)/2)/n
            x = q[j] - w[j]*mp.cos(th)
            y1, y2 = w[j]*(1 - mp.cos(th)), w[j]*(1 + mp.cos(th))      # distances to r and d
            f = mp.sqrt((mp.sin(y2/2)/y2)/(mp.sin(y1/2)/y1)*mp.sin((x - d[o])/2)/mp.sin((x - r[o])/2))
            pts.append((x, f*w[j]*(1 + mp.cos(th))*mp.pi/n/(2*mp.pi)))
    return pts, b, db, (c, s, e, q, w, r, d, old)
def audit(c, s, e, q, w, P):
    """P: five floating coefficients taken from the state. Returns mass, drag, gap at contact ends, smallest cavity gap."""
    pts, b, db, (c, s, e, q, w, r, d, old) = direct_check(c, s, e, q, w)
    p0, a1, b1, a2, b2 = P
    pol = lambda x: p0 + 2*(a1*mp.cos(x) - b1*mp.sin(x) + a2*mp.cos(2*x) - b2*mp.sin(2*x))
    nu = [(x, m*pol(x)) for x, m in pts]
    mass = mp.fsum(m for _, m in nu); drag = mp.fsum(m*db(x) for x, m in nu); kap = mp.fsum(m*b(x) for x, m in nu)
    G = lambda x: 2*mp.clsin(2, x)
    gap = lambda x: kap + e*mp.fsum(m*G(x - y) for y, m in nu) - b(x)
    mp.dps = 20
    ends = max(abs(gap(x)) for x in r + d)
    cav = []
    for i in (0, 1):
        L = (r[1] if i == 0 else r[0] + 2*mp.pi) - d[i]
        cav += [gap(d[i] + L*mp.mpf(t)/10) for t in range(1, 10)]
    mp.dps = old
    return mass, drag, ends, min(cav)

# ---------------------------------------------------------------- self tests of the interval functions
def selftest(rng):
    ok = True
    def inside(X, y): return mp.mpf(X.a) <= y <= mp.mpf(X.b)
    for _ in range(1500):
        t = Fraction(rng.randrange(1, 10**60), 10**rng.randrange(52, 68)); X = I(t); y = mp.mpf(t.numerator)/t.denominator
        ok &= inside(X, y)
        a = y if y < 50 else mp.mpf(1)/y; Xa = X if y < 50 else 1/X
        ok &= inside(sin(Xa), mp.sin(a)) and inside(sincos(Xa)[1], mp.cos(a)) and inside(iv.sqrt(X), mp.sqrt(y))
        ok &= inside(exp(Xa), mp.exp(a)) and inside(exp(-4*Xa), mp.exp(-4*a))
        ok &= inside(X*Xa - X/(1 + Xa), y*a - y/(1 + a))
    return ok and inside(PI, mp.pi)
def disc_test(st, rng):         # |Q| <= Qstar at random complex points of the disc (sanity check of Lemma 5)
    ok = True
    for i in (0, 1):
        h, wi, wn = [mp.mpf(t.mid) for t in (st.h[i], st.w[i], st.w[1 - i])]; Q = mp.mpf(st.Qstar(i).b)
        for _ in range(60):
            rad = 1 if rng.random() < .5 else mp.sqrt(rng.random())
            y = h + h*rad*mp.expj(rng.uniform(0, 6.283)); v = 2*h - y          # y = x - d, v = r - x
            sc = lambda t: mp.sin(t/2)/(t/2)
            ok &= abs(sc(y)/sc(v)*mp.sin(v/2 + wn)/mp.sin(y/2 + wi)) <= Q
    return ok

# ---------------------------------------------------------------- main
LEVELS = [('>', '0.000293'), ('<', '0.000222'), ('>', '0.18115'), ('<', '0.181147'), ('>', '1.7'),   # bed 1, c = -3e-6
          ('>', '0.181396'), ('<', '0.181395'), ('>', '1.7')]                                             # bed 2, c = 0
EPSMAX, ERRMAX, RHO = Fraction(1, 10**34), Fraction(1, 10**8), Fraction(1, 10**32)
def leveltest(D, err, k):
    s, t = LEVELS[k]; t = I(Fraction(t))
    return (D - err).a > t.b if s == '>' else (D + err).b < t.a
def load(rec, bed, e=None, w=None):
    fr = lambda t: Fraction(t)
    return State(fr(bed['c']), fr(bed['s']), fr(e or rec['e']), [fr(t) for t in rec['q']], w or [fr(t) for t in rec['w']])

def task(k):
    """k = 0..7: the eight states. k = 8, 9: negative controls made from state 2 (e3)."""
    cert = json.load(open(os.path.join(HERE, 'certificate.json'))); rng = random.Random(14177 + k)
    allr = [(b, r) for b in cert for r in b['states']]
    if k >= 8:
        bed, r = allr[2]; w = [Fraction(t) for t in r['w']]
        a = load(r, bed, w=[w[0]*(1 + Fraction(1, 10**6)), w[1]]) if k == 8 else load(r, bed, e=allr[3][1]['e'])
        sg = a.certify()
        return not (sg and a.eps.b <= I(EPSMAX).a)          # True when the wrong input is rejected
    bed, r = allr[k]; st = load(r, bed); sg = st.certify(); dt = disc_test(st, rng)
    fl = lambda t: mp.mpf(t.mid)
    c1 = sg and dt and st.eps.b <= I(EPSMAX).a
    c2 = st.err.b <= I(ERRMAX).a
    c3 = leveltest(st.D, st.err, k)
    c4 = leveltest(st.D, st.bound(I(RHO)), k)
    m, D, ends, cav = audit(Fraction(bed['c']), Fraction(bed['s']), Fraction(r['e']), r['q'], r['w'],
                            [fl(st.p0), fl(st.p1.r), fl(st.p1.i), fl(st.p2.r), fl(st.p2.i)])
    c6 = abs(m - 1) < 1e-25 and abs(D - fl(st.D)) < 1e-25 and ends < 1e-6*float(r['e']) and cav > 0
    exchanged = leveltest(st.D, st.err, {2: 3, 3: 2}[k]) if k in (2, 3) else False
    f = lambda t, n: mp.nstr(mp.mpf(t.b)*(1 + mp.mpf(10)**(1 - n)), n)          # rounded up for printing
    line = ('c = %-9s e = %-10s signs %s  eps <= %s  M <= %s  error of D <= %s  D(nu) = %s..  level D %s %s\n'
            '    direct integration: |mass-1| %s  |drag difference| %s  |gap at contact ends| %s  smallest sampled cavity gap %s') % (
            bed['c'], r['e'], sg, f(st.eps, 3), f(st.M, 4), f(st.err, 3), str(mp.nstr(fl(st.D), 20))[:14], *LEVELS[k],
            mp.nstr(abs(m - 1), 2), mp.nstr(abs(D - fl(st.D)), 2), mp.nstr(ends, 2), mp.nstr(cav, 4))
    return [bool(t) for t in (c1, c2, c3, c4, c6)], exchanged, line

def main():
    t0 = time.time()
    jobs = int(sys.argv[sys.argv.index('--jobs') + 1]) if '--jobs' in sys.argv else 1
    cert = json.load(open(os.path.join(HERE, 'certificate.json')))
    beds = [(Fraction(b['c']), Fraction(b['s'])) for b in cert]
    es = [[Fraction(r['e']) for r in b['states']] for b in cert]
    form = beds == [(Fraction(-3, 10**6), Fraction(1, 2)), (Fraction(0), Fraction(1, 2))] and [len(t) for t in es] == [5, 3]
    order = [0 < t[0] and all(x < y for x, y in zip(t, t[1:])) for t in es]
    base = selftest(random.Random(14177)) and form
    print('interval self test against 400-bit values, and format of the certificate:', 'ok' if base else 'FAILED')
    if jobs > 1:
        with multiprocessing.Pool(jobs) as pool: res = pool.map(task, range(10), chunksize=1)
    else: res = [task(k) for k in range(10)]
    for k in range(8): print(res[k][2])
    col = lambda j, ks: base and all(res[k][0][j] for k in ks)
    b1, b2 = range(5), range(5, 8)
    claims = [
        (col(0, range(8)), 'the eight explicit measures satisfy the sign test, and eps of Lemma 6 is at most 1e-34'),
        (col(1, range(8)), 'the bound of Theorem 1 for |D(true pressure) - D(explicit measure)| is at most 1e-8 for all eight'),
        (col(2, b1) and order[0], 'c=-3e-6, s=1/2: e1<...<e5, D(e1)>0.000293, D(e2)<0.000222, D(e3)>0.18115, D(e4)<0.181147, D(e5)>1.7'),
        (col(3, b1) and order[0], 'the levels of claim 3 hold for all beds with |c+3e-6|+|s-1/2| <= 1e-32'),
        (col(2, b2) and order[1], 'c=0, s=1/2: D(0.01495)>0.181396, D(0.01502)<0.181395, D(1.4)>1.7 (the computed premise of Theorem 3)'),
        (col(4, range(8)), "numerical cross-check, not used in the proof: direct integration against 1, b' and G agrees with the states")]
    for n, (ok, text) in enumerate(claims, 1): print('CLAIM %d: %s  %s' % (n, 'PASS' if ok else 'FAIL', text))
    neg = [res[8], res[9], not (res[2][1] or res[3][1])]
    print('negative controls rejected (contact width off by 1e-6 relative, wrong speed, peak and dip levels exchanged):', neg)
    allok = all(ok for ok, _ in claims) and all(neg)
    print('mpmath %s, python %s' % (mpmath.__version__, sys.version.split()[0]))
    print('ALL PASS' if allok else 'NOT ALL PASS')
    print('seconds: %.0f' % (time.time() - t0), file=sys.stderr)
    return 0 if allok else 1
if __name__ == '__main__':
    sys.exit(main())
