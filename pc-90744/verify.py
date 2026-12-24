"""Checks for 'Pure point spectrum at r = d = 3 excludes fractional-moment bounds of the order of the hopping'.
Run: python3 -I verify.py     Needs numpy. Exact integer/Fraction arithmetic where stated.
The theorem itself is proved in proof.md. This program tests the lemmas the proof rests on."""
import sys, math, itertools
from fractions import Fraction as Fr
import numpy as np
rng = np.random.default_rng(20261224)
ok = {}; lines = {}
def claim(n, good, text):
    ok[n] = bool(good); lines[n] = f"CLAIM {n}: {'PASS' if good else 'FAIL'}  {text}"

# CLAIM 1 (Theorem 1, Corollaries 2 and 3): the argument is in proof.md. Here only its constants are recomputed, exactly.
def final_constant(bottom, lost): return Fr(1, 4)*(bottom-lost)      # in units of kappa/(pi Y)
good = final_constant(Fr(1, 2), Fr(1, 4)) == Fr(1, 16)                 # Section 6
good &= 2*Fr(5, 4)*9 <= 40                                             # Lemma 6
good &= Fr(1, 4)/Fr(1, 4) == 1 and 4*Fr(1, 4)*9 == 9                   # Lemma 10, items 1 and 2
good &= Fr(1, 12)/4 == Fr(1, 48) and Fr(1, 48)/2 == Fr(1, 96) and 4*2**2 == 16   # Lemma 4
good &= all(Fr(R, 4)*2*R*Fr(7*R, 12) >= Fr(R**3, 4) and Fr(2*R-1, 3) >= Fr(7*R, 12) for R in (2**k for k in range(2, 40)))
ctrl = final_constant(Fr(1, 2), Fr(1, 2)) == 0                         # losing all of the bottom set would give no theorem
claim(1, good and ctrl, "constants of the final argument recomputed exactly (the theorem itself is proved in proof.md, not by this program)")

# ---------- kernel
def kernel(D, r=3):
    n2 = (D**2).sum(0).astype(float); n2[n2 == 0] = np.inf
    return (1 - 3*D[2]**2/n2)/n2**(r/2)
def box(R):
    return [(a, b, c) for a in range(R, 5*R//4+1) for b in range(-R, R+1) for c in range(-(R//3), R//3+1)]

# CLAIM 2, first part (Lemma 1, exact integers): size of A_R, R<=|y|<=2R, K(y)>=1/(12 R^3), zero sums on spheres, |K|<=2|n|^-3
good = True
for R in (4, 8, 16, 32):
    A = box(R); good &= 4*len(A) >= R**3
    for y in A:
        n2 = sum(t*t for t in y); p = n2-3*y[2]**2
        good &= R*R <= n2 <= 4*R*R and p > 0 and (12*R**3*p)**2 >= n2**5
S = {}
for n in itertools.product(range(-12, 13), repeat=3):
    n2 = sum(t*t for t in n)
    if 0 < n2 <= 144:
        S[n2] = S.get(n2, 0)+n2-3*n[2]**2; good &= abs(n2-3*n[2]**2) <= 2*n2
good &= all(v == 0 for v in S.values())
# negative control: an anisotropic change of the coefficient 3 destroys the zero sums
bad = sum(1-2*n[2]**2 for n in itertools.product(range(-1, 2), repeat=3) if sum(t*t for t in n) == 1)
kernel_ok = good and bad != 0

# ---------- CLAIM 3 (Lemma 5): one-site identities in exact complex rational arithmetic
class C:
    __slots__ = ("a", "b")
    def __init__(s, a, b=0): s.a = Fr(a); s.b = Fr(b)
    def __add__(s, o): return C(s.a+o.a, s.b+o.b)
    def __sub__(s, o): return C(s.a-o.a, s.b-o.b)
    def __mul__(s, o): return C(s.a*o.a-s.b*o.b, s.a*o.b+s.b*o.a)
    def inv(s): d = s.a**2+s.b**2; return C(s.a/d, -s.b/d)
    def n2(s): return s.a**2+s.b**2
    def __eq__(s, o): return s.a == o.a and s.b == o.b
def inverse(M):
    n = len(M); A = [r[:]+[C(int(i == j)) for j in range(n)] for i, r in enumerate(M)]
    for i in range(n):
        p = next(r for r in range(i, n) if A[r][i].n2() != 0); A[i], A[p] = A[p], A[i]
        q = A[i][i].inv(); A[i] = [x*q for x in A[i]]
        for r in range(n):
            if r != i and A[r][i].n2() != 0:
                f = A[r][i]; A[r] = [x-f*y for x, y in zip(A[r], A[i])]
    return [r[n:] for r in A]
def one_site(T, V, E, eta, y):
    n = len(V); G = inverse([[C(T[i][j]+(V[i]-E if i == j else 0), -eta if i == j else 0) for j in range(n)] for i in range(n)])
    gi = G[y][y].inv(); w = [G[y][j]*gi for j in range(n)]; c = C(V[y])-gi
    uy = [G[0][j]-G[0][y]*w[j] for j in range(n)]
    return c, w, sum((t.n2() for t in w), Fr(0)), G[0][y]*gi, uy, G
good = True; control = False
for t in range(12):
    n = 6; q = lambda: Fr(int(rng.integers(-60, 61)), 60)
    T = [[Fr(0)]*n for _ in range(n)]
    for i in range(n):
        for j in range(i): T[i][j] = T[j][i] = q()/2
    V = [q() for _ in range(n)]; E = q(); eta = Fr(1, int(rng.integers(5, 200))); y = int(rng.integers(1, n))
    r1 = one_site(T, V, E, eta, y); V2 = V[:]; V2[y] = V[y]+Fr(3, 7); r2 = one_site(T, V2, E, eta, y)
    good &= r1[0] == r2[0] and r1[2] == r2[2] and r1[3] == r2[3] and all(a == b for a, b in zip(r1[1]+r1[4], r2[1]+r2[4]))
    good &= r1[0].b == eta*r1[2] and r1[5][0][y]*(C(V[y])-r1[0]) == r1[3]
    good &= one_site(T, V, E, eta/3, y)[2] >= r1[2]
    control |= not (r1[5][0][y] == r2[5][0][y])       # u(y) itself must change
claim(3, good and control, "c_y, w, W_y, b_y, u^(y) do not depend on V_y, Im c_y = eta W_y, W_y monotone (exact), u(y) itself does")

# ---------- CLAIM 4 (Lemma 6): resonance window and the counting bound, dipolar boxes
def dip(L, lam):
    g = np.arange(L); X = np.array(np.meshgrid(g, g, g, indexing='ij')).reshape(3, -1)
    return X, lam*kernel(X[:, :, None]-X[:, None, :])
def sites(H, V, z, o):
    G = np.linalg.inv(H+np.diag(V)-z*np.eye(len(V))); d = np.diag(G)
    W = (abs(G)**2).sum(1)/abs(d)**2; b = G[o]/d; u = G[o]
    U = u[None, :]-b[:, None]*G                        # rows u^(y), since w = G(y,.)/G(y,y)
    return G, V-1/d, W, b, np.sqrt((abs(U)**2).sum(1))
X, H = dip(7, 0.03); N = X.shape[1]; o = N//2; M, dl, eta = 8.0, 0.1, 1e-6
tested = 0; good = True; tot = []
for t in range(30):
    V = rng.uniform(-1, 1, N); E = rng.uniform(-.8, .8)
    G, c, W, b, nu = sites(H, V, E+1j*eta, o)
    ev = (W <= M) & (abs(c.real) <= 1-dl) & (nu <= M) & (abs(b) >= 2*eta*M) & (abs(b) <= dl); ev[o] = False
    tot.append(abs(b[ev]).sum())
    for y in rng.permutation(np.where(ev)[0])[:6]:
        V2 = V.copy(); V2[y] = c[y].real+rng.choice([-1, 1])*abs(b[y])*rng.uniform(.5, 1)
        u = np.linalg.solve(H+np.diag(V2)-(E+1j*eta)*np.eye(N), np.eye(N)[o])
        good &= abs(V2[y]) <= 1 and .8-1e-6 <= abs(u[y])**2 <= 4+1e-6 and np.linalg.norm(u) <= 3*M+1e-6; tested += 1
V2 = V.copy(); V2[y] = c[y].real+20*abs(b[y]); u = np.linalg.solve(H+np.diag(V2)-(E+1j*eta)*np.eye(N), np.eye(N)[o])
ctrl = abs(u[y])**2 < .8                               # outside the window there is no resonance
claim(4, good and tested >= 30 and np.mean(tot) <= 40*M*M and ctrl,
      f"{tested} resampled resonances have 4/5<=|u(y)|^2<=4 and ||u||<=3M, mean sum {np.mean(tot):.2f} <= {40*M*M:.0f}, control outside window rejected")

# ---------- CLAIM 2, second part (Lemmas 2-4): size of the remainder high above the axis, boxes of side 48 by FFT
def top(r, lam, Y, L=48, reps=6):
    g = np.fft.fftfreq(2*L, 1/(2*L)).astype(int); D = np.array(np.meshgrid(g, g, g, indexing='ij'))
    k = kernel(D, r); k[abs(D).max(0) >= L] = 0; kh = np.fft.rfftn(k)
    T = lambda u: np.fft.irfftn(np.fft.rfftn(u, (2*L,)*3, axes=(0, 1, 2))*kh, (2*L,)*3, axes=(0, 1, 2))[:L, :L, :L]
    out = {R: [[], []] for R in (4, 8, 16)}; o = (L//2-10, L//2, L//2)
    for _ in range(reps):
        V = rng.uniform(-1, 1, (L,)*3); v = np.zeros((L,)*3); v[o] = 1; G = np.zeros((L,)*3, complex); z = 1j*Y
        for n in range(40): G -= v*z**(-n-1); v = V*v+lam*T(v)
        for R in out:
            A = np.array(box(R)).T; g0 = G[o[0]+A[0], o[1]+A[1], o[2]+A[2]]; m = -lam*kernel(A, r)/z**2
            out[R][0].append(np.mean(abs(R**3*(g0-m))**2)*Y**6); out[R][1].append(np.mean(R**3*abs(g0) >= lam/(96*Y*Y)))
    return {R: (np.mean(a), np.mean(b)) for R, (a, b) in out.items()}
lam, Y = 1.0, 30.0
a = top(3, lam, Y); b4 = top(6, lam, Y, reps=2)
rem = [a[R][0] for R in (4, 8, 16)]
good = max(rem) <= 4*rem[0] and all(a[R][1] >= .99 for R in a)
ctrl = b4[16][1] < .5                                  # for r=6 the rescaled Green function is too small at R=16
claim(2, kernel_ok and good and ctrl, "kernel facts on A_R (exact, R=4..32), Y^6 Av R^6|remainder|^2 at R=4,8,16: "+", ".join(f"{x:.1f}" for x in rem)+
      f", lower bound holds for {min(a[R][1] for R in a):.3f} of pairs, control r=6 rejected ({b4[16][1]:.2f})")

# ---------- CLAIM 5 (Section 6 and Remark 12): Poisson inequality (1) and the square-root bound
def poisson(f, Y, n=400000):
    ph = (np.arange(n)+.5)/n*math.pi-math.pi/2; E = Y*np.tan(ph); s = 0.
    return np.mean(f(E))
X, H = dip(4, .5); N = X.shape[1]; good = True; gap = []
for t in range(6):
    V = rng.uniform(-1, 1, N); e, P = np.linalg.eigh(H+np.diag(V)); i, j = rng.choice(N, 2, replace=False)
    wt = P[i]*P[j]; eta = .02; Y = 3.
    F = lambda E: sum(w/(x-E-1j*eta) for w, x in zip(wt, e))
    lhs = math.log(abs((wt/(e-1j*(Y+eta))).sum())); rhs = poisson(lambda E: np.log(abs(F(E))), Y)
    gap.append(rhs-lhs); good &= rhs >= lhs-1e-3
    good &= poisson(lambda E: abs(F(E))**.5, Y) <= 2*math.sqrt(2)*math.sqrt(abs(wt).sum()/Y)*(1+1e-6)
# control: a function with a pole in the upper half-plane violates (1)
h = lambda z: 1/(z-1j)
ctrl = poisson(lambda E: np.log(abs(h(E))), 1.5) < math.log(abs(h(1.5j)))-1e-3
claim(5, good and ctrl, f"log|F(i(Y+eta))| <= Poisson mean (gaps {min(gap):.3f} to {max(gap):.3f}) and square-root bound, control with a pole rejected")

# ---------- CLAIM 6 (Lemma 11): isolated pair. The total variation has a logarithm, moments with s < 1 do not
def tv(t, n=200000):                                   # mean of 2t/sqrt(D^2+4t^2), D = 2t sinh(x), density (2-D)/2
    X = math.asinh(1/t); x = (np.arange(n)+.5)/n*X
    return np.mean((2-2*t*np.sinh(x))/2)*2*t*X
def tvf(t): return t*(2*math.asinh(1/t)-math.sqrt(4+4*t*t)+2*t)
def half(E, n=1500):                                   # nodes v-E with weights for the uniform law, v-E = +-w^2
    a = []; q = []
    for sg, top_ in ((1, 1-E), (-1, 1+E)):
        w = (np.arange(n)+.5)/n*math.sqrt(top_); a.append(sg*w*w); q.append(w*math.sqrt(top_)/n)
    return np.concatenate(a), np.concatenate(q)
def pair(f, t, E, eta):                                # mean of f(|g_z|/t)
    a, q = half(E); return q@f(1/abs((a[:, None]-1j*eta)*(a[None, :]-1j*eta)-t*t))@q
ts = (1e-1, 1e-2, 1e-3, 1e-4)
good = all(abs(tv(t)/tvf(t)-1) < 1e-6 for t in ts)
lead = [tvf(t)/t for t in ts]; good &= all(y-x > 4 for x, y in zip(lead, lead[1:]))     # grows by 2 log 10 = 4.6 per decade
mom = [pair(np.sqrt, t, E, 1e-7) for t in ts for E in (0., .4, .9)]
lg = [pair(lambda x: np.maximum(np.log(x), 0), t, E, 1e-7) for t in ts for E in (0., .4, .9)]
good &= max(mom) <= 4*(1+1e-3) and max(lg) <= 8
one = [pair(lambda x: x, 1e-4, 0., e) for e in (1e-1, 1e-2, 1e-3)]
ctrl = one[1] > 1.5*one[0] and one[2] > 1.5*one[1] and one[2] > 4      # s = 1 is not bounded
# chains of three sites: the sum of R^3 |K(w) K(y-w)| over the box [-2R,3R] x [-2R,2R]^2, y = (R,0,0), grows like log R
def chain(R):
    g = [np.arange(-2*R, 3*R+1.)]+[np.arange(-2*R, 2*R+1.)]*2; x, y, z = np.meshgrid(*g, indexing='ij'); s = 0
    def k(x):
        n2 = x*x+y*y+z*z; o = n2 == 0; n2[o] = 1
        return np.where(o, 0, abs(n2-3*z*z)/n2**2.5)
    return R**3*float((k(x)*k(x-R)).sum())
ch = [chain(R) for R in (4, 8, 16, 32)]
good &= all(11 < q-p < 15 for p, q in zip(ch, ch[1:]))              # about 19 log 2 = 13.4 per doubling
claim(6, good and ctrl, "isolated pair: E||nu||/t = "+", ".join(f"{x:.2f}" for x in lead)+f" for t=1e-1..1e-4 (grows), half moment <= {max(mom):.3f} (bound 4), log mean <= {max(lg):.3f} (bound 8), control s=1 rejected. Chains of three sites: kernel sums "+", ".join(f"{x:.1f}" for x in ch)+" for R=4,8,16,32")

for n in sorted(lines): print(lines[n])
if len(ok) == 6 and all(ok.values()): print("ALL CLAIMS PASS"); sys.exit(0)
print("SOME CLAIM FAILED"); sys.exit(1)
