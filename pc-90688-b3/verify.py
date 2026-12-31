"""Checks for: O(|k|^2) lattice isotropy of reflection-positive two-point functions (3D Ising spin and energy).
Run: python3 -I verify.py   (numpy, scipy; one core, a few seconds)

What a PASS means here.
  [exact]     an inequality of the proof with explicit constants, checked in rational arithmetic
  [numerical] the statement of a theorem tested in double precision on kernels that satisfy its hypotheses
  [Monte Carlo] the statement tested on simulation data of the 3D Ising model, with statistical errors
Thresholds of numerical tests are chosen test values. They are not constants from the theorems, except 0.384.
The theorems themselves are proved in proof.md. No numerical or Monte Carlo line is part of a proof.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import sys, time
from fractions import Fraction as Fr
from math import factorial
import numpy as np
from scipy.special import ive

T0 = time.time()
RES = {}
def rec(n, name, ok, info=""):
    RES.setdefault(n, []).append(bool(ok))
    print(f"  [{'ok' if ok else 'FAILED'}] ({n}) {name} {info}", flush=True)

# ------------------------------------------------------------------ kernels
def green(d, m, N):
    """massive lattice Green function on the torus (Z/N)^d, S = 1/(m^2+E)"""
    k = 2*np.pi*np.fft.fftfreq(N); e = 4*np.sin(k/2)**2
    s = m*m
    for i in range(d):
        s = s + e.reshape([-1 if j == i else 1 for j in range(d)])
    return np.fft.ifftn(1/s).real
def centred(g, L):
    x = np.arange(-L, L+1) % g.shape[0]
    return g[np.ix_(*[x]*g.ndim)]
def S2(g, a, b):
    L = g.shape[0]//2; x = np.arange(-L, L+1)
    return np.cos(a*x) @ (g @ np.cos(b*x))
def S3(g, a, b, c):
    L = g.shape[0]//2; x = np.arange(-L, L+1)
    return np.cos(a*x) @ ((g @ np.cos(c*x)) @ np.cos(b*x))
NB = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
def energy_kernel(C):
    """covariance of eps_x = sum_{y~x} :phi_x phi_y: for the Gaussian field with covariance C (C centred, two layers are lost)"""
    L = C.shape[0]//2; M = L-2
    def sh(e):
        return C[tuple(slice(L-M+e[i], L+M+1+e[i]) for i in range(3))]
    G = np.zeros((2*M+1,)*3)
    for e in NB:
        for f in NB:
            G += sh((0,0,0))*sh((f[0]-e[0], f[1]-e[1], f[2]-e[2])) + sh(f)*sh((-e[0],-e[1],-e[2]))
    return G
def green0(L):
    """massless 3D Green function on [-L,L]^3 from products of Bessel functions"""
    t0 = np.concatenate([[0], np.geomspace(1e-3, 1e7, 200)]); x, w = np.polynomial.legendre.leggauss(12)
    a, b = t0[:-1, None], t0[1:, None]
    t = ((a+b)/2+(b-a)/2*x).ravel(); wt = ((b-a)/2*w).ravel()
    I = np.array([ive(n, 2*t) for n in range(L+1)])
    Q = np.einsum('at,bt,ct->abc', I*wt, I, I, optimize=True) + 2*(4*np.pi)**-1.5*t0[-1]**-.5
    j = abs(np.arange(-L, L+1))
    return Q[np.ix_(j, j, j)]

# ------------------------------------------------------------------ claim 1
print("Claim 1: relative isotropy error at most 0.384 rho^2 on Fourier circles, C|k|^2 on spheres")
def claim1():
    # [exact] Lemma 4: e^{4Y} = 42/rho^2 is admissible for 0 < rho <= 1/2
    # need rho^2((11/120)(e^{2Y}+e^{-2Y})+1/60) < 4 e^{-2Y}, that is (11/120)(42+rho^2)+rho sqrt(42)/60 < 4
    # and rho cosh Y <= 1. Both left sides increase with rho, so rho = 1/2 is enough. sqrt(42) < 6.4808
    r = Fr(1, 2); sq = Fr(64808, 10000)
    rec(1, "[exact] sqrt(42) < 6.4808", sq*sq > 42)
    v = Fr(11, 120)*(42+r*r)+r*sq/60
    rec(1, "[exact] strip height condition at rho=1/2", v < 4, f"value {float(v):.5f} < 4")
    # e^Y = (168)^{1/4} < 3.6003 at rho=1/2, and cosh is increasing
    ey = Fr(36003, 10000)
    rec(1, "[exact] rho cosh Y <= 1 at rho=1/2", ey**4 > 168 and r*(ey+1/ey)/2 <= 1, f"value {float(r*(ey+1/ey)/2):.5f}")
    # sin x >= x exp(-x^2/5) on (0,1]: with s = x^2/6 <= 1/6, sin x/x >= 1-s and -log(1-s) <= s+s^2 <= x^2/5
    s = Fr(1, 6)
    rec(1, "[exact] s+s^2 <= (6/5)s and s^2/2+s^3/(3(1-s)) <= s^2 for s <= 1/6", s+s*s <= Fr(6, 5)*s and s*s/2+s**3/(3*(1-s)) <= s*s)
    rec(1, "[exact] (2n+1)! >= 6^n n! (n <= 60, induction in the text)", all(factorial(2*n+1) >= 6**n*factorial(n) for n in range(61)))
    q = r*r/42
    c = 16/Fr(42)/((1-q*q)*(1-q))
    rec(1, "[exact] 8 sum 1/sinh(4jY) <= 0.384 rho^2", c <= Fr(384, 1000), f"constant {float(c):.6f}")
    # [numerical] planar kernels
    N = 1024; L = 500; worst = 0; best24 = 0
    i = np.arange(-L, L+1)
    for m in (.05, .3, 1.):
        C = centred(green(2, m, N), L)
        CM = np.zeros_like(C); A, B = np.meshgrid(i, i, indexing='ij'); ok = (abs(A+B) <= L) & (abs(A-B) <= L)
        CM[ok] = C[(A+B)[ok]+L, (A-B)[ok]+L]
        for nm, g in (("C", C), ("C^2", C*C), ("exp(4C)-1", np.expm1(4*C)), ("C o M", CM), ("C (C o M)", C*CM), ("C+3 C o M", C+3*CM)):
            for rho in (.5, .3, .1):
                l = np.log([S2(g, rho*np.cos(t), rho*np.sin(t)) for t in np.linspace(0, np.pi/4, 9)])
                o = (l.max()-l.min())/rho**2; worst = max(worst, o)
    rec(1, "[numerical] 2D, 18 kernels, 3 radii: max osc/rho^2 <= 0.384", worst <= .384, f"largest {worst:.5f}")
    E = lambda a, b: 4*np.sin(a/2)**2+4*np.sin(b/2)**2
    E2 = lambda a, b: 4*np.sin(a/2)**2+4*np.sin(b/2)**2-8*np.sin(a/2)**2*np.sin(b/2)**2  # (4-4 cos a cos b)/2
    for nm, e, lim in (("nearest-neighbour", E, 1/24), ("diagonal-bond", E2, 1/12)):
        o = [abs(np.log(e(r_*np.cos(np.pi/4), r_*np.sin(np.pi/4))/e(r_, 0)))/r_**2 for r_ in (.2, .1, .05)]
        rec(1, f"[numerical] massless {nm} free field: osc/rho^2 tends to 1/{round(1/lim)}, so the power 2 is optimal in the class", abs(o[-1]-lim) < 2e-4, f"{o[-1]:.6f} vs {lim:.6f}")
    # negative control: exp(-m|x|_1) has the coordinate mirrors but not the diagonal ones
    P = lambda m, u: np.sinh(m)/(np.cosh(m)-np.cos(u))
    m = .05; r_ = .3
    l = [np.log(P(m, r_*np.cos(t))*P(m, r_*np.sin(t))) for t in (0, np.pi/4)]
    rec(1, "negative control: exp(-m|x|_1) violates the bound", abs(l[0]-l[1])/r_**2 > .384, f"{abs(l[0]-l[1])/r_**2:.2f}")

# ------------------------------------------------------------------ claim 2
print("Claim 2: derivatives of the anisotropic part of log S are O(|k|^(2-j)), without loss")
DIRS = [np.array(v)/np.linalg.norm(v) for v in ((1,0,0),(1,1,0),(1,1,1),(2,1,0),(2,2,1),(3,1,0))]
def claim2(C3):
    out = []
    for nm, g in (("C", C3), ("C^2", C3*C3), ("exp(4C)-1", np.expm1(4*C3))):
        for r in (.5, .3, .15):
            f = lambda r: np.log([S3(g, *(r*v)) for v in DIRS])
            h = .08*r; a, b, c = f(r-h), f(r), f(r+h); D = lambda l: l-l[0]
            out.append((abs(D(b)).max()/r**2, abs(D(c)-D(a)).max()/(2*h)/r, abs(D(c)-2*D(b)+D(a)).max()/h**2))
    o = np.array(out).max(0)
    rec(2, "[numerical] 3D, 3 kernels, 3 radii: |D|/r^2, |D'|/r, |D''| bounded by 0.2", (o < .2).all(), f"largest {np.round(o,4)}")
    P = lambda u: np.log(np.sinh(.2)/(np.cosh(.2)-np.cos(u)))   # exp(-m|x|_1), m=0.2, has no diagonal mirrors
    d = np.array([sum(P(.3*v)) for v in DIRS]); o = abs(d-d[0]).max()/.09
    rec(2, "negative control: exp(-0.2|x|_1) violates |D|/r^2 <= 0.2", o > .2, f"{o:.2f}")
    # mechanism: sum of J_ab^2 = l(l+1): some coordinate axis carries |m| >= l/sqrt(6) with weight >= 1/6
    rng = np.random.default_rng(1); worst = 9
    for l in (4, 6, 8, 12):
        m = np.arange(-l, l+1); Jz = np.diag(m).astype(complex)
        Jp = np.diag(np.sqrt(l*(l+1)-m[:-1]*(m[:-1]+1.)), -1); Jx = (Jp+Jp.T)/2; Jy = (Jp-Jp.T)/2j
        eig = [np.linalg.eigh(J) for J in (Jx, Jy, Jz)]
        assert abs(Jx@Jx+Jy@Jy+Jz@Jz-l*(l+1)*np.eye(2*l+1)).max() < 1e-9
        for _ in range(300):
            v = rng.normal(size=2*l+1)+1j*rng.normal(size=2*l+1); v /= np.linalg.norm(v)
            worst = min(worst, max((abs(U.conj().T@v)**2)[abs(w) >= l/6**.5-1e-9].sum() for w, U in eig))
    rec(2, "[numerical] harmonic lemma: weight of |m| >= l/sqrt(6) on the best axis >= 1/6", worst >= 1/6, f"smallest {worst:.3f}")

# ------------------------------------------------------------------ claim 2, steps of the proof
def ylm(lmax, x, y, z):
    """real solid harmonics of degree 0..lmax at complex points (x,y,z), normalised on the real unit sphere (mean square 1)"""
    x, y, z = (np.asarray(t, complex) for t in (x, y, z)); r2 = x*x+y*y+z*z; out = {}
    c, s = np.ones_like(x), np.zeros_like(x)
    for m in range(lmax+1):
        if m: c, s = x*c-y*s, x*s+y*c
        p0 = np.zeros_like(x); p1 = np.ones_like(x)*np.prod(np.arange(1, 2*m, 2, dtype=float))
        for l in range(m, lmax+1):
            if l > m: p0, p1 = p1, ((2*l-1)*z*p1-(l+m-1)*r2*p0)/(l-m)
            n = np.sqrt((2*l+1)*(2 if m else 1)*factorial(l-m)/factorial(l+m))
            out[l, m] = n*p1*c
            if m: out[l, -m] = n*p1*s
    return out
def norm_equiv(lmax, alpha):
    """smallest value of max_ab sup_W |(1-P_ab)U| / |U|_2, bounded below by the root mean square over sample points of W"""
    nt = 2*lmax+2; th = 2*np.pi*np.arange(nt)/nt; rows = []
    s = np.linspace(-.5, .5, 2*lmax+1); e = np.exp(-1j*alpha); q = np.sqrt(1-np.exp(-2j*alpha)*s*s)
    A, B, Z = (q[:, None]*np.cos(th)).ravel(), (q[:, None]*np.sin(th)).ravel(), np.repeat(e*s, nt)
    for P in ((A, B, Z), (Z, A, B), (B, Z, A)):
        Y = ylm(lmax, *P); M = np.array([Y[k] for k in sorted(Y) if k[0] > 0]).T.reshape(len(s), nt, -1)
        rows.append((M-M.mean(1, keepdims=True)).reshape(len(s)*nt, -1))
    M = np.concatenate(rows)/np.sqrt(sum(len(r) for r in rows))
    return np.linalg.svd(M, compute_uv=False)[-1]
def S3v(g, K):
    """S at many (complex) momenta K, shape (n,3), for a centred cubic kernel that is even in every coordinate"""
    x = np.arange(-(g.shape[0]//2), g.shape[0]//2+1); E = [np.cos(np.outer(K[:, j], x)) for j in range(3)]
    return np.array([(((g@E[2][i])@E[1][i])@E[0][i]) for i in range(len(K))])
def steps(C3):
    """tests of the lemmas inside the proof of Theorem B (Lemma 5 and Steps 3 to 5 of Section 6), d = 3"""
    rng = np.random.default_rng(3); n = 10**6
    t = rng.uniform(np.pi/10, 2*np.pi/5, n); y = rng.uniform(0, 6, n); al = rng.uniform(-1/40, 1/40, n)
    f = abs(np.angle(np.exp(1j*al)*np.cos(t+1j*y)))+abs(np.angle(np.exp(1j*al)*np.sin(t+1j*y)))
    o = ((np.pi/2-f)*np.exp(2*y)).min()
    rec(2, "[numerical] Lemma 5, complex radius: (pi/2-|arg k1|-|arg k2|)e^(2y) >= sin(pi/5) at 10^6 points", o >= np.sin(np.pi/5)-1e-6, f"smallest {o:.4f} vs {np.sin(np.pi/5):.4f}")
    o = [norm_equiv(20, a) for a in (0, .02, .05)]
    rec(2, "[numerical] Step 5, degrees 1 to 20 (the proof needs l < l_0 = 20): the norm N_alpha is at least 0.4 times the L^2 norm", min(o) >= .4, f"smallest {np.round(o,3)} for alpha = 0, 0.02, 0.05")
    # spherical quadrature, exact to degree 15 for functions with cubic symmetry
    x, w = np.polynomial.legendre.leggauss(16); x, w = x[8:], w[8:]; ph = (np.arange(4)+.5)*np.pi/16; q = np.sqrt(1-x*x)[:, None]
    W = np.array([(q*np.cos(ph)).ravel(), (q*np.sin(ph)).ravel(), np.repeat(x, 4)]).T; w = np.repeat(w, 4)/4
    Y = ylm(8, *W.T); dec = []; cpl = []
    a = rng.normal(size=(12, 3)); a /= np.linalg.norm(a, axis=1)[:, None]; b = rng.normal(size=(12, 3)); b *= .1/np.linalg.norm(b, axis=1)[:, None]
    om = a+1j*b; om /= np.sqrt((om*om).sum(1))[:, None]
    for g in (C3, C3*C3, np.expm1(4*C3)):
        for r in (.5, .3, .15):
            l = np.log(S3v(g, r*W)); D = l-w@l
            for L in (4, 6, 8):
                nrm = np.sqrt(sum(abs(w@(D*Y[L, m].real))**2 for m in range(0, L+1, 4))); dec.append((L, r, nrm))
            for ze in (.1, -.1, .05):
                e = r*np.exp(1j*ze); cpl.append(abs(np.log(S3v(g, e*om))-w@np.log(S3v(g, e*W))).max()/r**2)
    o = [max(n/r**(L/6**.5/2) for L, r, n in dec if L == k) for k in (4, 6, 8)]
    rec(2, "[numerical] Step 3: |D_l(r)|_2 <= (r^2)^(l/(4 sqrt 6)) for l = 4, 6, 8", max(o) <= 1, f"largest quotients {np.array(o)}")
    rec(2, "[numerical] Step 5: |D(omega,zeta)| <= 0.2 r^2 at complex angles (|Im omega| about 0.1) and complex radii (|Im zeta| <= 0.1)", max(cpl) <= .2, f"largest {max(cpl):.4f}")
def ising_sk():
    """structure factor of the 3D Ising model at beta = 0.2, a kernel that is not built from a free field (runs/ising_sk.txt, made by src/ising_sk.cpp)"""
    a = np.loadtxt(os.path.join(os.path.dirname(os.path.abspath(__file__)), "runs", "ising_sk.txt")); w = a[:, 3]; S = a[:, 5:]; n = len(w)
    def est(S, w):
        l = np.log(w@S/w.sum()).reshape(2, 3, 6); D = l-l[:, :, :1]; r = np.array([.5, .3])[:, None]; h = .08*r
        return np.array([D[:, 1]/r**2, (D[:, 2]-D[:, 0])/(2*h)/r, (D[:, 2]-2*D[:, 1]+D[:, 0])/h**2])
    v = est(S, w); J = np.array([est(np.delete(S, i, 0), np.delete(w, i)) for i in range(n)]); e = np.sqrt((n-1)/n*((J-J.mean(0))**2).sum(0))
    i = [np.unravel_index(abs(v[j]).argmax(), v[j].shape) for j in range(3)]
    rec(2, "[Monte Carlo] 3D Ising, beta=0.2: |D|/r^2, |D'|/r, |D''| bounded by 0.2 at r = 0.5, 0.3 (3 sigma)", (abs(v)+3*e).max() <= .2, " ".join(f"{abs(v[j][i[j]]):.4f}+-{e[j][i[j]]:.4f}" for j in range(3)))

# ------------------------------------------------------------------ claim 3
print("Claim 3: kernels of the class, real space: |G(x)-G(y)| <= C X_R/R^5 for |x|=|y|=R (d=3), and the smeared version")
PAIRS = [((3,0,0),(2,2,1)), ((5,0,0),(4,3,0)), ((7,0,0),(6,3,2)), ((9,0,0),(8,4,1)), ((3,3,0),(4,1,1))]
def aniso(g, L):
    o = []
    for x, y in PAIRS:
        n = 1
        while max(x)*n <= L:
            R = n*np.linalg.norm(x); B = int(R);
            if B > L: break
            X = g[L-B:L+B+1, L-B:L+B+1, L-B:L+B+1].sum()
            o.append((R, R**5*abs(g[tuple(L+n*np.array(x))]-g[tuple(L+n*np.array(y))])/X)); n += 1
    return np.array(o)
def claim3(C0, L):
    for nm, g in (("C", C0), ("C^2", C0*C0), ("C^3", C0**3)):
        o = aniso(g, L); big = o[o[:, 0] >= L/2, 1].max()
        rec(3, f"[numerical] massless {nm}: R^5|G(x)-G(y)|/X_R <= 1", o[:, 1].max() <= 1, f"largest {o[:,1].max():.3f}, largest at R >= {L/2:.0f}: {big:.3f}")
    n = L//3; r = (3*n)**2*(C0[L+3*n, L, L]/C0[L+2*n, L+2*n, L+n]-1)
    # Fourier transform of (sum k_i^4)/(12|k|^4): relative error (5 sum x_i^4/|x|^4 - 3)/(8 R^2), directions (1,0,0) and (2,2,1)/3
    lim = (5*(1-33/81))/8
    rec(3, "[numerical] optimal power: R^2(C(x)/C(y)-1) tends to 10/27", abs(r-lim) < .02 and abs(lim-10/27) < 1e-12, f"{r:.4f} vs {10/27:.4f}")
    # smeared version with a smooth compactly supported test function
    x = np.arange(-L, L+1); X, Y, Z = np.meshgrid(x, x, x, indexing='ij')
    def bump(a, b, c):
        s = ((a-.45)**2+b*b+c*c)/.25
        return np.where(s < 1, np.exp(-1/np.maximum(1-s, 1e-12)), 0)
    c, s = np.cos(.7), np.sin(.7); o = []
    for R in (8, 12, 16, 24, 32):
        if R > L: break
        a, b, z = X/R, Y/R, Z/R
        XR = C0[L-R:L+R+1, L-R:L+R+1, L-R:L+R+1].sum()
        o.append(R*R*abs((C0*(bump(c*a-s*b, s*a+c*b, z)-bump(a, b, z))).sum())/XR)
    rec(3, "[numerical] smeared error times R^2 stays bounded by 0.1", max(o) <= .1, f"{np.round(o,5)}")
    g = np.exp(-.02*(abs(X)+abs(Y)+abs(Z))); o = aniso(g, L)
    rec(3, "negative control: exp(-m|x|_1) violates it", o[:, 1].max() > 1, f"largest {o[:,1].max():.1f}")

# ------------------------------------------------------------------ claims 4 and 5
RS = (3, 5, 6, 9)
def mc():
    """Monte Carlo data of the 3D Ising model, L=48, beta=0.22165463 (runs/ising_mc.txt, made by src/ising_mc.cpp).
    Returns (value, jackknife error) of R^5|G(x)-G(y)|/X_R for spin and energy and of R|G(x)/G(y)-1| for the spin."""
    a = np.loadtxt(os.path.join(os.path.dirname(os.path.abspath(__file__)), "runs", "ising_mc.txt")); w = a[:, 3]
    def est(a, w):
        v = w@a/w.sum(); m = v[4]; G, H, X, Y = v[5:13], v[13:21], v[21:25], v[25:29]
        return np.array([[R**5*(G[2*i]-G[2*i+1])/X[i], R**5*(H[2*i]-H[2*i+1])/(Y[i]-(2*R+1)**3*m*m), R*(G[2*i]/G[2*i+1]-1)] for i, R in enumerate(RS)]).T
    n = len(w); J = np.array([est(np.delete(a, i, 0), np.delete(w, i)) for i in range(n)])
    return est(a, w), np.sqrt((n-1)/n*((J-J.mean(0))**2).sum(0))
MC = mc()
show = lambda v, e: " ".join(f"{a:.3f}+-{b:.3f}" for a, b in zip(v, e))

def strip(K1, K2, n=10, M=40):
    """two-point function of the 2D Ising model on an infinite cylinder of width n, by diagonalisation of the row transfer matrix.
    K1 couples neighbouring rows, K2 neighbours in a row. Returns G[-M..M, -n/2..n/2] and the spin energies at each momentum."""
    st = np.arange(2**n); sp = 1-2*((st[:, None] >> np.arange(n)) & 1)
    row = np.exp(K2/2*(sp*np.roll(sp, 1, 1)).sum(1)); T = row[:, None]*np.exp(K1*(sp@sp.T))*row[None, :]
    w, V = np.linalg.eigh(T); v0 = V[:, -1]*np.sign(V[:, -1].sum()); A = V.T@(v0[:, None]*sp); lam = w/w[-1]
    x = abs(np.arange(-M, M+1)); y = np.arange(-(n//2), n//2+1); wy = np.where(abs(y) == n//2, .5, 1.)
    G = (np.power(np.maximum(lam, 0)[None, :], x[:, None])*A[:, 0])@A[:, y % n]*wy
    E = []
    for a in range(n//2+1):
        amp = abs(A@np.exp(2j*np.pi*a/n*np.arange(n)))**2; E.append(-np.log(lam[amp > 1e-10*amp.sum()].max()))
    return G, np.array(E)

print("Claim 4: Ising spin, all beta <= beta_c: the bounds of claims 1 to 3 with K = 0, and |G(x)/G(y)-1| <= C/R at beta_c in d = 3")
def claim4():
    def osc(G, rho):
        x = np.arange(G.shape[0])-G.shape[0]//2; y = np.arange(G.shape[1])-G.shape[1]//2
        l = np.log([np.cos(rho*np.cos(t)*x)@G@np.cos(rho*np.sin(t)*y) for t in np.linspace(0, np.pi/2, 13)]); return (l.max()-l.min())/rho**2
    G, E = strip(.2, .2); o = [osc(G, r) for r in (.5, .4, .3)]
    rec(4, "[numerical] 2D Ising, beta=0.2, width 10: osc log S/rho^2 <= 0.384", max(o) <= .384, f"{np.round(o,4)}")
    G, _ = strip(.32, .08); o = [osc(G, r) for r in (.5, .4, .3)]
    rec(4, "negative control: 2D Ising with couplings 0.32 and 0.08 (no diagonal mirrors) violates it", min(o) > .384, f"{np.round(o,2)}")
    v, e = MC[0][0], MC[1][0]
    rec(4, "[Monte Carlo] 3D Ising at beta_c, L=48, R=3,5,6,9: R^5|G(x)-G(y)|/X_R <= 0.1 (3 sigma)", (abs(v)+3*e).max() <= .1, show(v, e))
    v, e = MC[0][2], MC[1][2]
    rec(4, "[Monte Carlo] the same data: R|G(x)/G(y)-1| <= 0.2 (3 sigma)", (abs(v)+3*e).max() <= .2, show(v, e))
    f = lambda p: 2*np.arcsinh(abs(np.sin(p/2))); E = strip(.3, .3)[1]; gap = E-f(2*np.pi*np.arange(6)/10)
    rec(4, "[numerical] known light cone (Yates) as a test of our charts: 2D Ising, beta=0.3, spin energies above 2arcsinh|sin(p/2)|", gap.min() > 0, f"smallest gap {gap.min():.4f}")

print("Claim 5: Ising energy (one-step delayed kernels): |S(k)-S(k')| <= C|k|^2 (S+K) and |G(x)-G(y)| <= C X_R/R^5")
def claim5(C0, L, C3):
    g = energy_kernel(C0); M = g.shape[0]//2; o = aniso(g, M)
    rec(5, "[numerical] energy of the massless 3D free field: R^5|G(x)-G(y)|/X_R <= 1", o[:, 1].max() <= 1, f"largest {o[:,1].max():.3f}, at R >= {M/2:.0f}: {o[o[:,0]>=M/2,1].max():.3f}")
    # hypothesis check: the undelayed form fails for a delayed kernel in general, the delayed one holds
    ge = energy_kernel(C3); M = ge.shape[0]//2; H = ge.sum((1, 2))[M:M+12]
    A = abs(np.diff(H[:4])).max(); w = 0
    for r in (.5, .3, .15):
        s = np.array([S3(ge, *(r*v)) for v in DIRS]); w = max(w, (s.max()-s.min())/r**2/(s.min()+A))
    rec(5, "[numerical] momentum space, m=0.2: |S(k)-S(k')|/(|k|^2(S+A)) <= 0.384", w <= .384, f"largest {w:.4f} (A={A:.3f})")
    han = np.array([[H[2+i+j] for j in range(4)] for i in range(4)])
    rec(5, "[numerical] delayed Hankel form of the layer sums is positive", np.linalg.eigvalsh(han).min() > -1e-10*H[2])
    # a delayed kernel for which log S alone is useless: subtract a contact term so that S(k0)=0
    h = ge.copy(); s0 = S3(ge, .5, 0, 0); h[M, M, M] -= s0
    s = np.array([S3(h, *(.5*v)) for v in DIRS])
    rec(5, "negative control: without K the relative bound fails (contact term removed)", abs(s-s[0]).max() > .384*.25*abs(s).min(), f"S on the sphere {np.round(s,5)}")
    v, e = MC[0][1], MC[1][1]
    rec(5, "[Monte Carlo] 3D Ising energy at beta_c, L=48, R=3,5,6,9: R^5|G(x)-G(y)|/X_R <= 0.3 (3 sigma)", (abs(v)+3*e).max() <= .3, show(v, e))

claim1()
C3 = centred(green(3, .2, 108), 52)
claim2(C3); steps(C3); ising_sk()
L = 34; C0 = green0(L)
rec(3, "Green function at 0 (Watson's constant 0.2527310)", abs(C0[L, L, L]-.2527310098) < 1e-7, f"{C0[L,L,L]:.9f}")
claim3(C0, L); claim4(); claim5(C0, L, C3)
print()
names = {1: "circle and sphere bound with explicit constant, optimal power", 2: "loss-free derivative bounds", 3: "real space bound R^-5 X_R for kernels of the class, optimal power",
         4: "Ising spin", 5: "Ising energy"}
for n in sorted(RES):
    print(f"CLAIM {n}: {'PASS' if all(RES[n]) else 'FAIL'} ({names[n]}. PASS means that the tests listed above passed. The theorem itself is proved in proof.md, not here)")
print(f"time {time.time()-T0:.1f} s")
sys.exit(0 if all(all(v) for v in RES.values()) else 1)
