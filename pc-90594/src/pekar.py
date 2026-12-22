# Validated radial shooting for the Pekar (Choquard) ground state. Ball arithmetic on Python integers.
from fractions import Fraction as F
import sys, time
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
