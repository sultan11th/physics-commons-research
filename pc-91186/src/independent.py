# Independent test of the final statement. Shares no code and no formula for the coefficients with verify.py.
# kappa by quadrature, S from its zeros, P by dividing out the two zeros, linewidth from the physical matrix H by inverse iteration.
import sys, random
import mpmath as m
seed = int(sys.argv[1]); R = random.Random(seed); mp = m.mp
r = R.randrange(10, 26); K = R.choice([k for k in (1, 3, 5) if 20*k <= 4*r]); t = R.randrange(4); n = 4*r
mp.dps = 160
S = [m.mpf(4)**r]
for i in range(1, r+1):
    s = m.sin((2*i-1)*m.pi/(4*r))**2; q = [1, 2, 2+s, 2, 1]; T = [m.mpf(0)]*(len(S)+4)
    for x, a in enumerate(S):
        for y, b in enumerate(q): T[x+y] += a*b
    S = T
F = lambda z: (1+z+m.sqrt(1+z*z))/m.sqrt(2)
Sm = lambda x: F(-x)**n+(x/F(-x))**n
D = n+2*K; nu = K-m.mpf(K*K)/D
kap = nu*m.quad(lambda x: x**(K-1)*Sm(x), [0, .05, .1, .2, .4, .7, 1])
E = [m.mpf(0)]*(D+1); E[0] = E[D] = kap
for l in range(n+1): E[l+K] -= S[l]*(1-m.mpf(K)/(l+K))*(1-m.mpf(K)/(n-l+K))
f = lambda x: m.polyval(E[::-1], x)
x0, x1 = m.mpf(0), m.mpf(9)/10                # f > 0 at 0, f < 0 at 0.9, plain bisection
assert f(x0) > 0 > f(x1)
for _ in range(560):
    xm = (x0+x1)/2
    if f(xm) > 0: x0 = xm
    else: x1 = xm
rho = x0; assert abs(f(rho)) < m.mpf(10)**-100*kap
A = E[::-1]                                   # synthetic division, highest power first
for root in (rho, 1/rho):
    B = [A[0]]
    for x in A[1:-1]: B.append(x+root*B[-1])
    rem = A[-1]+root*B[-1]; A = B
c = [abs(x) for x in A]; h = len(c); c = [c[min(i, h-1-i)] for i in range(h)]
for _ in range(t): c = [x+y for x, y in zip(c+[0], [0]+c)]
N = len(c); v = m.matrix([(-1)**j*c[j] for j in range(N)])
off = lambda q: -3*m.expj(m.pi*q/2)/(2*(m.pi*q/2)**3)*(1-1j*m.pi*q/2)
o = [0]+[off(q) for q in range(1, N)]
# the detuning cancels the coherent part. In the alternating basis this is Re(i^q-conjugated coupling).
co = [0]+[(o[q]).real for q in range(1, N)]
d = [-sum(co[abs(j-k)]*v[k] for k in range(N) if k != j)/v[j] for j in range(N)]
H = m.matrix(N, N)
for j in range(N):
    for k in range(N): H[j, k] = m.mpc(d[j], -.5) if j == k else o[abs(j-k)]
lam = m.mpf(0); w = v/max(abs(x) for x in v)
for _ in range(3):
    y = m.lu_solve(H-lam*m.eye(N), w); i = max(range(N), key=lambda i: abs(y[i])); lam += w[i]/y[i]; w = y/y[i]
res = max(abs(x) for x in H*w-lam*w); width = -2*lam.imag; L = m.log(1+m.sqrt(2)); T = m.log(c[1]/c[0])
sp = max(d)-min(d); bd = 2/m.pi**3*T**3+2.13*T**2+.87*T+9.7; wb = 518400*m.mpf(N)**5*m.exp(-2*L*n)
print(f"seed={seed} n={n} K={K} t={t} N={N} rho*n/K={m.nstr(rho*n/K,5)} spread={m.nstr(sp,6)} <= {m.nstr(bd,4)} width={m.nstr(width,5)} <= {m.nstr(wb,3)} res={m.nstr(res,2)} OK={bool(0<width<=wb and sp<=bd and res<width/1000)}", flush=True)
