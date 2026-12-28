# Builds the design and checks it with exact integers. Usage: python3 -I design.py r K t
import sys, time
from operator import mul
from mpmath import mp, mpf, log, floor

def base(r):                       # coefficients of S = P_{4r}, exact integers
    A, B = [2], [2, 2, 2]
    for h in range(1, 2*r):
        C = [0]*(2*h+3)
        for i, v in enumerate(B):
            v *= 2
            C[i] += v; C[i+1] += v; C[i+2] += v
        for i, v in enumerate(A): C[i+2] -= v
        A, B = B, C
    return B

def design(r, K, t, shift=40, rhofac=1):
    n = 4*r; D = n+2*K; a = base(r)
    mp.dps = int(D/2*float(mp.log10(12*n/K))+D)+50
    nu = mpf(K*(D-K))/D
    kap = nu*mp.fsum(mpf((-1)**l*v)/(l+K) for l, v in enumerate(a))
    e = [mpf(0)]*(D+1)
    for l, v in enumerate(a):
        p = l+K; e[p] = mpf(v*(p-K)*(D-p-K))/(p*(D-p))
    def f(x):
        y = mpf(0)
        for v in reversed(e[K:n+K+1]): y = y*x+v
        return y*x**K-kap*(1+x**D)
    # bracket in low precision, then secant in full precision
    P = mp.prec; mp.prec = int(2*n)+100
    lo, hi = mpf(0), mpf(1)
    for _ in range(60):
        mid = (lo+hi)/2
        if f(mid) > 0: hi = mid
        else: lo = mid
    mp.prec = P; x0, x1 = lo, hi; f0, f1 = f(x0), f(x1)
    for _ in range(40):
        if f1 == f0: break
        x2 = x1-f1*(x1-x0)/(f1-f0)
        x0, f0, x1 = x1, f1, x2; f1 = f(x1)
        if abs(x1-x0) < mpf(2)**(-P+20): break
    rho = x1*rhofac; w = rho+1/rho
    half = (D-2)//2; c = [kap]
    for j in range(1, half+1):
        c.append(w*c[-1]-(c[-2] if j > 1 else 0)-e[j])
    c = c+c[:half][::-1]
    c = [int(floor(v*2**shift)) for v in c]
    for _ in range(t): c = [x+y for x, y in zip(c+[0], [0]+c)]
    return c, rho, kap, a

if __name__ == "__main__":
    r, K, t = map(int, sys.argv[1:4]); t0 = time.time()
    c, rho, kap, a = design(r, K, t); n = 4*r; N = len(c)
    lc = all(c[i]**2 >= c[i-1]*c[i+1] for i in range(1, N-1)); pos = min(c) > 0
    s = max(c).bit_length()+80; one = 1 << s
    X = [0]+[(-(-1)**(q//2)*one//q**3 if q % 2 == 0 else 0) for q in range(1, N)]
    Y = [0]+[((-1)**((q-1)//2)*one//q**2 if q % 2 else 0) for q in range(1, N)]
    mp.dps = 60; k3 = 12/mp.pi**3; k2 = 6/mp.pi**2; d = []
    W2 = X[:0:-1]+X; V2 = Y[:0:-1]+Y      # index q+N-1
    for j in range((N+1)//2):
        lo = N-1-j
        x = sum(map(mul, W2[lo:lo+N], c)); y = sum(map(mul, V2[lo:lo+N], c))
        d.append(-(k3*mpf(x)+k2*mpf(y))/one/c[j])
    ac = [sum(map(mul, c[q:], c)) for q in range(N)]
    x = sum(-(-1)**((q-1)//2)*(ac[q]*one//q**3) for q in range(1, N, 2))
    y = sum(-(-1)**(q//2)*(ac[q]*one//q**2) for q in range(2, N, 2))
    mp.dps = int(1.2*N)+60
    g = (ac[0]+2*(24/mp.pi**3*mpf(x)+12/mp.pi**2*mpf(y))/one)/ac[0]
    R1 = mpf(c[1])/c[0]; T = log(R1); aa = mp.pi/2; L = log(1+mp.sqrt(2))
    B = k3*(T**3/6+5.5*T**2+(1+aa**2/2)*T+1+5.5*aa**2)+1+mp.sqrt(2)+2*mpf('0.8082')
    im = d.index(min(d))
    print(f"r={r} K={K} t={t} N={N} beta={K/n:.4f} rho/beta={float(rho*n/K):.4f} pos={pos} logconc={lc} "
          f"spread={float(max(d)-min(d)):.4f} argmin={im} bound={float(B):.2f} rate/2L={float(-log(N*g)/N/(2*L)):.5f} "
          f"thm/2L={float(-log(518400*mpf(N)**5*mp.exp(-2*L*n))/N/(2*L)):.4f} sec={time.time()-t0:.1f}", flush=True)
