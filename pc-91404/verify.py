#!/usr/bin/env python3
"""Checker for the limit rate of reversing a fermionic domain wall. Run: python3 -I verify.py
Claims 1, 2, 3 use exact or outward rounded integer arithmetic. Claims 4 and 5 are numerical consistency tests of
statements that are proved in proof.md. Negative controls must fail."""
import sys, random
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp

ok_all = True
def claim(n, ok, text):
    global ok_all
    ok_all &= bool(ok)
    print("CLAIM %s: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)

# ---------------------------------------------------------------- claim 1: Hankel form (1.1), exact rationals
def det(A):
    A = [r[:] for r in A]; n = len(A); d = Fr(1)
    for c in range(n):
        p = next((r for r in range(c, n) if A[r][c] != 0), None)
        if p is None: return Fr(0)
        if p != c: A[c], A[p] = A[p], A[c]; d = -d
        d *= A[c][c]
        for r in range(c+1, n):
            f = A[r][c]/A[c][c]
            if f: A[r] = [x-f*y for x, y in zip(A[r], A[c])]
    return d
def krylov(N, m):                      # H^j e_1 for j<m
    v = [Fr(0)]*N; v[0] = Fr(1); out = [v]
    for _ in range(m-1):
        v = [((v[i-1] if i else 0)+(v[i+1] if i < N-1 else 0))/2 for i in range(N)]; out.append(v)
    return out
def hankel_sides(n, coef, shift=0):    # |det p(H)_{R,L}| and 2^{n(n-1)}|det <e_2n,H^{i+j}p(H)e_1>|
    N = 2*n; deg = len(coef)
    H = [[Fr(1, 2) if abs(i-j) == 1 else Fr(0) for j in range(N)] for i in range(N)]
    P = [[Fr(0)]*N for _ in range(N)]
    for c in reversed(coef):           # Horner
        P = [[sum(P[i][l]*H[l][j] for l in (j-1, j+1) if 0 <= l < N) for j in range(N)] for i in range(N)]
        for i in range(N): P[i][i] += c
    lhs = abs(det([[P[n+i][j] for j in range(n)] for i in range(n)]))
    kr = krylov(N, 2*n+deg+2)
    mu = [sum(c*kr[m+d][N-1] for d, c in enumerate(coef)) for m in range(2*n+1)]
    return lhs, 2**(n*(n-1))*abs(det([[mu[i+j+shift] for j in range(n)] for i in range(n)]))
def claim1():
    rnd = random.Random(1); good = True; bad = 0
    for n in range(1, 7):
        for _ in range(3):
            coef = [Fr(rnd.randint(-9, 9), rnd.randint(1, 9)) for _ in range(2*n+3)]
            a, b = hankel_sides(n, coef); good &= (a == b and a != 0)
            a, b = hankel_sides(n, coef, 1); bad += (a != b)
        # leading coefficient: det[1/(2n-1-i-j)!] = prod j!/(n+j)!
        f = [Fr(1)]
        for j in range(1, 2*n+1): f.append(f[-1]*j)
        d = abs(det([[1/f[2*n-1-i-j] for j in range(n)] for i in range(n)])); pr = Fr(1)
        for j in range(n): pr *= f[j]/f[n+j]
        good &= (d == pr)
    return good, bad == 18

# ---------------------------------------------------------------- outward rounded fixed point intervals
P = 300; ONE = 1 << P
class I:
    def __init__(s, lo, hi): s.lo, s.hi = lo, hi; assert lo <= hi
    def __add__(s, o): o = iv(o); return I(s.lo+o.lo, s.hi+o.hi)
    __radd__ = __add__
    def __neg__(s): return I(-s.hi, -s.lo)
    def __sub__(s, o): return s+(-iv(o))
    def __rsub__(s, o): return iv(o)-s
    def __mul__(s, o):
        o = iv(o); c = [s.lo*o.lo, s.lo*o.hi, s.hi*o.lo, s.hi*o.hi]; return I(min(c) >> P, -((-max(c)) >> P))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = iv(o); assert o.lo > 0
        c = [(x, y) for x in (s.lo, s.hi) for y in (o.lo, o.hi)]
        return I(min((x << P)//y for x, y in c), max(-((-x << P)//y) for x, y in c))
    def inside(s, a, b): return Fr(a) <= Fr(s.lo, ONE) and Fr(s.hi, ONE) <= Fr(b)
def iv(x):
    if isinstance(x, I): return x
    x = Fr(x); n = x.numerator << P; return I(n//x.denominator, -((-n)//x.denominator))
def ilog(x):                           # log of a positive interval, via 2 atanh((x-1)/(x+1)), increasing in x
    def one(v):
        w = (iv(v)-1)/(iv(v)+1); r = max(abs(Fr(w.lo, ONE)), abs(Fr(w.hi, ONE))); assert r < Fr(2, 5)
        w2 = w*w; t = w; s = iv(0); n = 260
        for j in range(n): s = s+t/iv(2*j+1); t = t*w2
        tail = iv(r**(2*n+1)/(1-r*r)); return 2*(s+I(-tail.hi, tail.hi))
    return I(one(Fr(x.lo, ONE)).lo, one(Fr(x.hi, ONE)).hi)
N = 1400
CC = [iv(1)]                           # c_j^2
for j in range(1, N+1): CC.append(CC[-1]*iv(Fr((2*j-1)**2, (2*j)**2)))
def series(k):                         # hatK, hatE, sum c_j^2 m^j/(2j), hatK^2-1 integrated: sum e_j m^j/(2j)
    m = k*k; pw = [iv(1)]
    for j in range(N): pw.append(pw[-1]*m)
    tail = pw[N]*m/(1-m); T = I(0, tail.hi)      # all four tails lie in [0, m^(N+1)/(1-m)]
    K = sum((CC[j]*pw[j] for j in range(N+1)), iv(0))+T
    E = 1-(sum((CC[j]*pw[j]/iv(2*j-1) for j in range(1, N+1)), iv(0))+T)
    S = sum((CC[j]*pw[j]/iv(2*j) for j in range(1, N+1)), iv(0))+T
    return K, E, S, pw, T
EJ = None
def ej():
    global EJ
    if EJ is None:
        lo = [c.lo for c in CC]; hi = [c.hi for c in CC]
        EJ = [I(sum(map(int.__mul__, lo[:j+1], lo[j::-1])) >> P, -((-sum(map(int.__mul__, hi[:j+1], hi[j::-1]))) >> P)) for j in range(N+1)]
    return EJ
LOG2 = ilog(iv(Fr(4, 3)))+ilog(iv(Fr(3, 2)))
def F(k):
    K, E, S, pw, T = series(k); e = ej()
    return 2*K*E-K*K/iv(2)+ilog(k)-2*LOG2+sum((e[j]*pw[j]/iv(2*j) for j in range(1, N+1)), iv(0))+T
def B(k): K, E, S, pw, T = series(k); return ilog(k)-2*LOG2+K+S
def bracket(g, a, b, w=Fr(1, 10**40)): # g increasing. returns interval with certified signs g(a)<0<g(b)
    a, b = Fr(a), Fr(b); assert g(iv(a)).hi < 0 < g(iv(b)).lo
    while b-a > w:
        c = (a+b)/2; c = Fr(round(c*10**45), 10**45); v = g(iv(c))
        if v.hi < 0: a = c
        elif v.lo > 0: b = c
        else: break
    return I(iv(a).lo, iv(b).hi)
def show(x, d=24):                     # decimal digits rounded outward
    a = (x.lo*10**d) >> P; b = -((-x.hi*10**d) >> P)
    return "[%s, %s]" % tuple(("-" if v < 0 else "")+"%d.%0*d" % (abs(v)//10**d, d, abs(v) % 10**d) for v in (a, b))

# ---------------------------------------------------------------- claim 4: flow, floating point
th = (np.arange(200)+.5)*np.pi/200-np.pi/2; SN = np.sin(th)
def kof(t):
    k = complex(t)/(1+abs(t)**2/4)
    for _ in range(60):
        K = complex(mp.ellipk(k*k)); E = complex(mp.ellipe(k*k)); k -= (2/np.pi*k*K-t)/(2/np.pi*E/(1-k*k))
    return k
def afun(t): return 1+0j if abs(t) < 1e-14 else t/kof(t)
def J(t, a, y): return np.pi/200*np.sum(1/(np.sqrt(a*a-t*t*SN*SN)[None, :]*(y[:, None]**2-(t*SN)[None, :]**2)), axis=1)
def X(t, y): return 0*y if abs(t) < 1e-14 else (y-np.pi/(y*J(t, afun(t), y)))/t
def flow(y, t0, t1, steps=24, sgn=1):
    h = (t1-t0)/steps; t = t0
    for _ in range(steps):
        k1 = X(t, y); k2 = X(t+h/2, y+sgn*h*k1/2); k3 = X(t+h/2, y+sgn*h*k2/2); k4 = X(t+h, y+sgn*h*k3)
        y = y+sgn*h*(k1+2*k2+2*k3+k4)/6; t += h
    return y
def start(M):                          # points of Sigma_0 at masses (i+1/2)/M
    from scipy.optimize import brentq
    f = lambda b: np.sinh(2*b)/b-np.cosh(2*b)
    xi = lambda al: al+1j*brentq(lambda b: f(b)-np.cos(2*al), 1e-9, 1.3)
    g = lambda al, m: (np.tan(xi(al))-xi(al)).real+np.pi*m
    return np.array([1/np.cos(xi(brentq(g, 1e-4, np.pi-1e-4, args=((i+.5)/M,)))) for i in range(M)])
def V(t, y): return 2j*y+2*np.log(y+y*np.sqrt(1-t*t/(y*y)+0j))
def energy(t, y):                      # midpoint rule in the mass, self cells by log(cell/(2 pi))
    n = len(y); d = np.abs(y[:, None]-y[None, :]); np.fill_diagonal(d, 1)
    return (np.sum(np.log(d))+np.sum(np.log(np.abs(np.gradient(y))/(2*np.pi))))/n**2-np.mean(V(t, y).real)
def Phi(t):
    if abs(t) < 1e-14: return 1.5-3*np.log(2)
    k = kof(t); K = complex(mp.ellipk(k*k)); E = complex(mp.ellipe(k*k)); c = np.cumprod([1.]+[((2*j-1)/(2*j))**2 for j in range(1, 400)])
    e = np.convolve(c, c)[:400]; j = np.arange(1, 400)
    return 4/np.pi**2*(2*K*E-K*K/2)+np.log(k)-2*np.log(2)+np.sum(e[1:]*(k*k)**j/(2*j))-np.log(2*t)
def resolvent(t, a, p):
    R = np.sqrt(p-a)*np.sqrt(p+a); return 1j+1/(p*np.sqrt(1-t*t/(p*p)+0j))-R*1j/np.pi*p*J(t, a, p)
def claim4():
    y0 = start(300); p = np.array([-2j, 1-1.7j, -3-.5j]); worst = [0, 0]; hs = []; y1 = None
    for t in (0.3, 0.6, 1.0, 1+.12j, .97-.1j):
        z = flow(y0, 0, t) if np.isreal(t) else flow(y1, 1.0, t)
        if t == 1.0: y1 = z
        om = resolvent(t, afun(t), p)
        worst[0] = max(worst[0], max(abs(np.mean(1/(q-z))-o) for q, o in zip(p, om)))
        worst[1] = max(worst[1], abs(energy(t, z)-Phi(t).real))
        if np.isreal(t):               # h_tau(0) from the measure against B(tau) of (0.2)
            k = kof(t).real; c = np.cumprod([1.]+[((2*j-1)/(2*j))**2 for j in range(1, 400)]); j = np.arange(1, 400)
            hs.append(abs(np.log(t)-np.mean(np.log(np.abs(z)))-np.log(2)-(np.log(k)-2*np.log(2)+t/k+np.sum(c[1:]*k**(2*j)/(2*j)))))
    zb = flow(y0, 0, 1.0, sgn=-1); neg = max(abs(np.mean(1/(q-zb))-o) for q, o in zip(p, resolvent(1.0, afun(1.0), p)))
    return worst[0], worst[1], max(hs), neg

# ---------------------------------------------------------------- claim 5: exact finite chains (sine modes)
def logdet(n, tau):                    # n^-2 log |D_n(2 n tau)|
    mp.mp.dps = int(0.21*n*n+45+n); M = 2*n+1
    C = [mp.cos(mp.pi*j/M) for j in range(2*M)]; t = 2*n*mp.mpmathify(tau); ph = [mp.exp(-1j*t*C[l]) for l in range(1, 2*n+1)]
    c = [mp.fsum(ph[l-1]*C[(d*l) % (2*M)] for l in range(1, 2*n+1))/M for d in range(3*n+1)]
    A = mp.matrix(n, n)
    for i in range(n):
        for j in range(n): A[i, j] = c[n+i-j]-c[n+i+j+2]
    return float(mp.log(abs(mp.det(A)))/n**2)
def Freal(t): return (Phi(t)+np.log(2*t)).real

def main():
    g, neg = claim1()
    claim(1, g and neg, "Hankel form (1.1) and the constant c_n hold exactly for n=1..6 on 18 random rational polynomials. Control with shifted moments fails: %s" % neg)
    k1 = bracket(lambda k: k*series(k)[0]-1, Fr(79, 100), Fr(80, 100)); f1 = F(k1); lim = -2*f1
    a = k1.inside(Fr("0.7927262347097804443"), Fr("0.7927262347097804444")) and lim.inside(Fr("0.28812401713852986365"), Fr("0.28812401713852986366"))
    inf = lim.inside(Fr("0.2568"), Fr("0.2569"))
    claim(2, a and not inf, "k(1) in [0.7927262347097804443, 0.7927262347097804444] and I* = -2F(1) in [0.28812401713852986365, 0.28812401713852986366]. Control with the infinite chain value 0.2568 fails: %s" % (not inf))
    print("    enclosures:", show(k1), show(lim))
    b1 = B(k1); kc = bracket(B, Fr(87, 100), Fr(88, 100)); K, E, *_ = series(kc); Tc = kc*K; mono = 2*E-K; ctrl = B(iv(Fr(9, 10))).lo > 0
    a = b1.inside(Fr("-0.2580748071"), Fr("-0.2580748069")) and Tc.inside(Fr("1.2156411370"), Fr("1.2156411371")) and kc.inside(Fr("0.8744570070"), Fr("0.8744570071")) and Fr(mono.lo, ONE) > Fr("0.139")
    claim(3, a and ctrl, "B(1) in [-0.2580748071, -0.2580748069] is negative, T_c in [1.2156411370, 1.2156411371], k(T_c) in [0.8744570070, 0.8744570071], (2/pi)(2E-K) > 0.139 at k(T_c). Control B > 0 at k=0.9: %s" % ctrl)
    print("    enclosures:", show(b1, 14), show(Tc, 14), show(kc, 14), show(mono, 10))
    mp.mp.dps = 20; r, e, h, neg = claim4()
    claim(4, r < 2e-5 and e < 2e-5 and h < 2e-5 and neg > 1e-3, "(floating point test of Lemmas 3, 4, 6) flowed arcs at 3 real and 2 complex times: resolvent error %.1e, energy error %.1e, h(0)-B error %.1e, all < 2e-5. Control with reversed flow has error %.1e > 1e-3" % (r, e, h, neg))
    I0 = float(Fr(lim.lo, ONE)); d = {n: n*(-2*logdet(n, 1)-I0) for n in (8, 16, 32, 48, 64)}
    seq = [d[n] for n in (8, 16, 32, 64)]; okd = all(-0.26 < x < -0.15 for x in seq)
    def fit(ns):                       # rate = I + a/n + b log(n)/n^2 + c/n^2, an ansatz, solved for I from four sizes
        A = np.array([[1, 1/n, np.log(n)/n**2, 1/n**2] for n in ns]); s = np.linalg.solve(A, [I0+d[n]/n for n in ns])
        return s[0], s @ np.array([1, 1/256, np.log(256)/256**2, 1/256**2])
    f1, f2 = fit((8, 16, 32, 64)), fit((16, 32, 48, 64)); PUB = 0.2871417711842   # proposers' interval at n=256, lower end
    okr = max(abs(f1[0]-I0), abs(f2[0]-I0)) < 3e-6 and max(abs(f1[1]-PUB), abs(f2[1]-PUB)) < 3e-6; ctrl = abs(f2[0]-0.256805) > 3e-6
    grid = [j/20 for j in range(1, 21)]; l1 = {}; mx = True
    for n in (8, 16, 24):
        v = [logdet(n, t) for t in grid]; l1[n] = n*float(np.mean([abs(2*x-2*Freal(t)) for x, t in zip(v, grid)])); mx &= max(v) == v[-1]
    cx = max(abs(n*(logdet(n, mp.mpc(t))-np.log(abs(2*t))-Phi(t).real)) for n in (8, 16) for t in (1+.1j, .5+.15j, .1j))
    claim(5, okd and okr and ctrl and max(l1.values()) < 0.3 and cx < 0.3 and mx, "(finite size test of the Theorem) n(rate at t=2n minus I*) = %s for n=8,16,32,64, all in (-0.26,-0.15). Fits I + a/n + b log(n)/n^2 + c/n^2 (assumed form) on n=8,16,32,64 and n=16,32,48,64 give I = %.7f and %.7f, within 3e-6 of I*, and predict the published n=256 rate within 3e-6. Control with 0.256805 fails: %s. n times mean deviation over the window %s < 0.3. Complex times: n times deviation %.3f < 0.3. Largest grid value at t=2n for n=8,16,24: %s" % (", ".join("%.4f" % x for x in seq), f1[0], f2[0], ctrl, ", ".join("%.3f" % x for x in l1.values()), cx, mx))
    print("The existence of the limit itself rests on the written proof in proof.md."); print("ALL PASS" if ok_all else "SOME FAIL")
    sys.exit(0 if ok_all else 1)
if __name__ == "__main__": main()
