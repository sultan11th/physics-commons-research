#!/usr/bin/env python3
"""Certified binding of the Pekar-Tomasevich bipolaron at nu_0 = 2.3354 (PC-90594).
Run: python3 -I verify.py   (from inside out/, standard library only, reads certificate.json)
All arithmetic is on Python integers. A ball (m, e) means the real interval [(m-e)/2^P, (m+e)/2^P].
Part A: validated shooting for the Pekar ground state (proof.md, Sections 2 to 4).
Part B: upper bound on the energy of a correlated-Gaussian trial function (proof.md, Section 5)."""
import json, os, sys, time
from fractions import Fraction as F
from math import isqrt
P = 220; ONE = 1 << P
def ball(q):
    q = F(q); return ((q.numerator << P)//q.denominator, 1 if (q.numerator << P) % q.denominator else 0)
def add(a,b): return (a[0]+b[0], a[1]+b[1])
def sub(a,b): return (a[0]-b[0], a[1]+b[1])
def neg(a): return (-a[0], a[1])
def mul(a,b): return ((a[0]*b[0])>>P, ((abs(a[0])*b[1]+abs(b[0])*a[1]+a[1]*b[1])>>P)+2)
def inv(b):  # 1/b, b must exclude 0
    lo, hi = b[0]-b[1], b[0]+b[1]
    if lo <= 0 <= hi: raise ZeroDivisionError
    x, y = (ONE*ONE)//hi, -((-ONE*ONE)//lo)
    m = (x+y)//2; return (m, max(m-x, y-m)+1)
def div(a,b): return mul(a, inv(b))
def lo(a): return F(a[0]-a[1], ONE)
def hi(a): return F(a[0]+a[1], ONE)
def mag(a): return F(abs(a[0])+a[1], ONE)
def conv(x,y,k):
    m = e = 0
    for i in range(k+1):
        a, b = x[i], y[k-i]
        m += a[0]*b[0]; e += abs(a[0])*b[1]+abs(b[0])*a[1]+a[1]*b[1]
    return (m>>P, (e>>P)+2)
def scale(a, q):  # times rational q
    q = F(q); n, d = q.numerator, q.denominator
    return ((a[0]*n)//d, -((-a[1]*abs(n))//d)+1)
def horner(c, t):  # t ball
    s = (0,0)
    for a in reversed(c): s = add(mul(s,t), a)
    return s
def widen(a, q):  # add radius q (rational >= 0)
    return (a[0], a[1] + (q.numerator<<P)//q.denominator + 1)
def dcoef(c): return [scale(c[k], k) for k in range(1, len(c))]

def start(s, r0, N=90):
    """p=r u, q=r V and derivatives at r0 from the power series at 0: |a_k|,|b_k| <= A (A/6)^k, A=max(1,s)."""
    a, b = [ball(s)], [ball(1)]
    for k in range(N-1):
        d = F(-1, (2*k+2)*(2*k+3))
        x, y = scale(conv(a,b,k), d), scale(conv(a,a,k), d)
        a.append(x); b.append(y)
    A = max(F(1), F(s)); th = A/6*r0*r0
    assert th <= F(1,2)
    # tails of sum a_k r^{2k+1} and of its derivative sum (2k+1) a_k r^{2k}
    t0 = A*th**N*r0/(1-th)
    t1 = A*th**N*((2*N+1)/(1-th) + 2*th/(1-th)**2)
    z = ball(r0*r0)
    out = []
    for c in (a, b):
        out.append(widen(mul(ball(r0), horner(c, z)), t0))
        out.append(widen(horner([scale(c[k],2*k+1) for k in range(N)], z), t1))
    # positivity of u on [0,r0]: u >= s - A*sum_{k>=1} th^k
    pos = F(s) - A*th/(1-th) > 0
    return out, pos

def step(st, r0, h, N=70):
    """One Taylor step. Returns the new state and a lower bound of p on [r0,r0+h]."""
    p, q = [st[0], st[1]], [st[2], st[3]]
    B = max(mag(st[0]), mag(st[2]), F(1,10**6)); D = max(mag(st[1]), mag(st[3]))
    th = max(F(1,4), D/B)
    th = F(int(th*1024)+1, 1024)
    while F(1)/(r0*th) + B/(2*r0*th*th) > 1: th *= F(17,16)
    ir = inv(ball(r0))
    for k in range(N-2):
        for (c, w) in ((p, conv(p,q,k)), (q, conv(p,p,k))):
            t = add(w, scale(c[k+1], (k+1)*k))
            c.append(scale(mul(neg(t), ir), F(1,(k+1)*(k+2))))
    x = th*h
    assert x <= F(1,2), (float(x), float(r0))
    t0 = B*x**N/(1-x); t1 = B*th*x**(N-1)*(N/(1-x) + x/(1-x)**2)
    H = ball(h)
    new = [widen(horner(p,H),t0), widen(horner(dcoef(p),H),t1), widen(horner(q,H),t0), widen(horner(dcoef(q),H),t1)]
    n = 8; low = None
    for j in range(n):  # range of p over subintervals: value at the midpoint plus a derivative ball
        mid, rad = h*F(2*j+1,2*n), h*F(1,2*n)
        v = lo(horner(p, ball(mid)))
        dd = mag(horner(dcoef(p), widen(ball(mid), rad)))
        w = v - rad*dd - t0 - rad*t1
        low = w if low is None else min(low, w)
    return new, low

def shoot(s, R, r0=F(3,2)):
    """Integrate until p<0 is certified ('cross'), or r p'-p>=0 with p>0 certified ('turn'), or R is reached ('none').
    path holds (r, state) for grid radii such that p>0 is certified on (0,r]."""
    st, pos = start(s, r0); assert pos
    r = r0; path = [(r, st)]; positive = True
    while r < R:
        B = float(max(mag(st[0]), mag(st[2]))); D = float(max(mag(st[1]), mag(st[3])))
        th = max(D/B, .25, (1/float(r)+(1/float(r)**2+2*B/float(r))**.5)/2)*1.08
        h = max(F(1,256), min(F(int(.42/th*256), 256), R-r))
        st, low = step(st, r, h); r += h
        if low <= 0: positive = False
        if hi(st[0]) < 0: return path, 'cross', r
        if positive:
            path.append((r, st))
            if lo(sub(mul(ball(r), st[1]), st[0])) >= 0: return path, 'turn', r
    return path, 'none', r

# ---------------------------------------------------------------- Part A
def pekar(s1, s2):
    """Enclosure of e_P from a crossing shot s1 and a turning shot s2. Raises ValueError if a shot has the wrong type."""
    p1, k1, r1 = shoot(s1, F(40)); p2, k2, r2 = shoot(s2, F(40))
    if k1 != 'cross' or k2 != 'turn': raise ValueError('shots are %s, %s' % (k1, k2))
    R1, a = p1[-1]; R2, b = p2[-1]           # p>0 certified on (0,R1] for s1 and on (0,R2] for s2
    if R2 < R1: raise ValueError('grid')
    m1 = sub(a[2], mul(ball(R1), a[3])); m2 = sub(b[2], mul(ball(R2), b[3]))   # m = q - r q' = int_0^r u^2 t^2 dt
    k2low = -hi(div(a[2], ball(R1)))         # kappa^2 = -V_1(R1) (rounded down)
    if k2low <= 0: raise ValueError('kappa')
    kap = F(isqrt(int(k2low*10**20)), 10**10)
    pb = hi(b[0])
    M = (lo(m1), hi(m2) + pb*pb/(2*kap))
    V = (lo(b[3]) - pb*pb/(2*kap*R2), hi(a[3]))
    if not (M[0] > 0 and V[1] < 0): raise ValueError('signs')
    return (F(4,3)*V[0]/M[0]**2, F(4,3)*V[1]/M[1]**2), dict(R1=R1, R2=R2, M=M, V=V)

# ---------------------------------------------------------------- Part B
def atan_inv(n):  # arctan(1/n) as a ball
    s, t, k = 0, ONE//n, 0
    while t: s += (-t if k & 1 else t)//(2*k+1); t //= n*n; k += 1
    return (s, 3*k+5)
PI = sub(scale(atan_inv(5), 16), scale(atan_inv(239), 4))
def bsqrt(a):
    l, h = isqrt((a[0]-a[1]) << P), isqrt((a[0]+a[1]) << P)+1
    return ((l+h)//2, (h-l)//2+1)
C2 = inv(bsqrt(PI)); C2 = (2*C2[0], 2*C2[1])        # 2/sqrt(pi)
def rat(n, d): return ((n << P)//d, 1)              # n/d for integers
def rsqrt(n, d): return (isqrt((n << 2*P)//d), 2)   # sqrt(n/d) for integers n>=0, d>0

def energy(cert):
    """Balls (K, R): the normalized trial function satisfies P_nu[psi] <= K + nu R for every nu."""
    S0, A, c, b, w = cert['scale'], cert['A'], cert['c'], cert['b'], cert['w']
    if len(A) != len(c) or len(b) != len(w): raise ValueError('lengths')
    if not all(type(v) is int for v in [S0]+[v for L in A for v in L]+c+b+w): raise ValueError('not integers')
    if not all(a > 0 and a*d - g*g > 0 for a, g, d in A) or min(b) <= 0 or S0 <= 0: raise ValueError('not positive definite')
    d0 = min(4*(a*d-g*g) for a, g, d in A)       # any positive integer works, it fixes the common scale of the overlaps
    d3 = d0**3
    Nm = Ne = Km = Ke = Rm = Re = 0
    for i, (a1, a2, a3) in enumerate(A):
        for j in range(i+1):
            cc = c[i]*c[j]*(1 if i == j else 2); ac = abs(cc)
            for (e1, e2, e3) in (A[j], A[j][::-1]):
                c1, c2, c3 = a1+e1, a2+e2, a3+e3; d = c1*c3-c2*c2
                s = rsqrt(d3, d**3)
                # tr(A C^-1 B) = t/(d S0)
                t = a1*(c3*e1-c2*e2) + a2*(c3*e2-c2*e3) + a2*(c1*e2-c2*e1) + a3*(c1*e3-c2*e2)
                kin = rat(6*t, d*S0)
                rep = rsqrt(d, (c1+c3+2*c2)*S0)
                vm = ve = 0
                for bk, wk in zip(b, w):
                    x = rsqrt(d*bk, (c3*bk+d)*S0); y = rsqrt(d*bk, (c1*bk+d)*S0)
                    vm += wk*(x[0]+y[0]); ve += abs(wk)*(x[1]+y[1])
                v = (-2*vm//S0, 2*ve//S0+2)      # -2 sum_k w_k (...) without the factor 2/sqrt(pi)
                k = mul(s, add(kin, mul(C2, v))); r = mul(s, mul(C2, rep))
                Nm += cc*s[0]; Ne += ac*s[1]; Km += cc*k[0]; Ke += ac*k[1]; Rm += cc*r[0]; Re += ac*r[1]
    g = (0, 0)                                   # D(sigma, sigma)
    for bk, wk in zip(b, w):
        for bl, wl in zip(b, w):
            g = add(g, scale(rsqrt(bk*bl, (bk+bl)*S0), F(wk*wl, S0*S0)))
    g = mul(C2, g)
    q = sum(v*v for v in c)                      # rescale the sums before dividing
    f = lambda m, e: (m//q, e//q+2)
    n = inv(f(Nm, Ne))
    return add(mul(f(Km, Ke), n), g), mul(f(Rm, Re), n)

def dec(x, n, up):  # decimal string of a Fraction rounded down or up
    v = x*10**n; k = v.numerator//v.denominator
    if up and k != v: k += 1
    s = '-' if k < 0 else ''; k = abs(k); return '%s%d.%0*d' % (s, k//10**n, n, k % 10**n)

def main():
    t0 = time.time(); ok = True
    cert = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'certificate.json')))
    def claim(n, good, text):
        nonlocal ok; ok = ok and bool(good); print('CLAIM %d: %s  %s' % (n, 'PASS' if good else 'FAIL', text), flush=True)
    s1, s2 = F(cert['s_cross']), F(cert['s_turn'])
    e, info = pekar(s1, s2)
    claim(1, s1 == F('1.088637079429044995767') and s2 == F('1.088637079429044995773'), 'ground-state shooting parameter: %s < s* <= %s (first shot crosses zero, second turns up)' % (cert['s_cross'], cert['s_turn']))
    print('   R1 = %s, R2 = %s, M in [%s, %s], V_inf in [%s, %s]' % (float(info['R1']), float(info['R2']), dec(info['M'][0],16,0), dec(info['M'][1],16,1), dec(info['V'][0],16,0), dec(info['V'][1],16,1)))
    claim(2, F('-0.108512805228097327') <= e[0] <= e[1] <= F('-0.108512805228097326'), 'e_P in [%s, %s]' % (dec(e[0],18,0), dec(e[1],18,1)))
    K, R = energy(cert); up = lambda nu: hi(add(K, scale(R, nu)))
    nu0 = F(*cert['nu0']); U = up(nu0)
    print('   trial function: %d symmetrized Gaussians, <1/|x1-x2|> <= %s' % (len(cert['A']), dec(hi(R),10,1)))
    claim(3, nu0 == F(23354,10000) and U <= F('-0.217027940894'), 'f(%s) <= %s' % (float(nu0), dec(U,12,1)))
    claim(4, 2*e[0] - U >= F('0.0000023304'), 'f(2.3354) < 2 e_P with margin >= %s, so nu_PT > 2.3354 and C* >= 1.1677' % dec(2*e[0]-U,12,0))
    m1, m2 = 2*e[0]-up(F(23,10)), 2*e[0]-up(F(233,100))
    claim(5, m1 >= F('0.0054') and m2 >= F('0.00082'), 'binding energies 2 e_P - f(nu) >= %s at nu = 2.3 and >= %s at nu = 2.33' % (dec(m1,10,0), dec(m2,10,0)))
    # controls: wrong inputs must be rejected, and a closed form must be reproduced
    def rejected(fn):
        try: fn()
        except ValueError: return True
        return False
    bad = json.loads(json.dumps(cert)); bad['A'][0][1] = 10*max(bad['A'][0])
    one = dict(scale=10**6, A=[[70000, 0, 70000]], c=[1], b=[140000], w=[2*10**6])
    k, r = energy(one); a = F(7, 100); sa = bsqrt(ball(a))
    # psi = exp(-a x1^2 - a x2^2): kinetic 6a, repulsion 2 sqrt(a/pi), D(rho,rho) = 8 sqrt(a/pi)
    x = sub(k, sub(ball(6*a), scale(mul(C2, sa), 4))); y = sub(r, mul(C2, sa))
    ctl = [('swapped shots rejected', rejected(lambda: pekar(s2, s1))),
           ('two crossing shots rejected', rejected(lambda: pekar(s1, s1 - F(1, 10**3)))),
           ('indefinite Gaussian rejected', rejected(lambda: energy(bad))),
           ('nu = 2.34 not certified by this trial function', not up(F(234,100)) < 2*e[0]),
           ('one-term closed form reproduced', mag(x) < F(1, 10**50) and mag(y) < F(1, 10**50))]
    for name, good in ctl: ok = ok and good; print('CONTROL %s: %s' % ('PASS' if good else 'FAIL', name))
    print('ALL PASS' if ok else 'FAILED'); print('time %.1f s' % (time.time()-t0), file=sys.stderr)
    return 0 if ok else 1
if __name__ == '__main__': sys.exit(main())
