#!/usr/bin/env python3
"""Checks for 'Which driven emitters beat linear interferometric sensitivity'.
Run:  python3 -I verify.py      (Python 3 with numpy, scipy and sympy, one to two minutes on one core)
Prints one line per claim, 'CLAIM n: PASS' or 'CLAIM n: FAIL'. Exit code 0 only if all pass.
What PASS means. Exact parts (examples of claims 3 and 6, eigenlines in claim 5) use Gaussian rationals. All other parts are floating point
tests of the proved statements on instances. The upper bounds of claims 1, 2, 4, 5 and 6 are proved in proof.md and not by this program."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import math, sys, time
from fractions import Fraction as Fr
import numpy as np
from scipy.linalg import expm, sqrtm
from sympy import QQ_I, QQ
from sympy.polys.matrices import DomainMatrix

rng = np.random.default_rng(6934)
OK = {}
def check(n, name, cond, info=""):
    cond = bool(cond)
    OK.setdefault(n, []).append(cond)
    print(f"  [{n}] {'ok  ' if cond else 'FAIL'} {name} {info}", flush=True)

# ---------------------------------------------------------------- numerical tools
dag = lambda A: A.conj().T
def rherm(d, s=1.0):
    A = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d)); return s*(A + dag(A))/2
def rvec(d):
    v = rng.normal(size=d) + 1j*rng.normal(size=d); return v/np.linalg.norm(v)
def rstate(d, r=None):
    A = rng.normal(size=(d, r or d)) + 1j*rng.normal(size=(d, r or d)); R = A@dag(A); return R/np.trace(R).real
def liou(H, L):
    I = np.eye(len(L)); K = -1j*H - 0.5*dag(L)@L
    return np.kron(K, I) + np.kron(I, K.conj()) + np.kron(L, L.conj())
def qfi(segs, L, rho, Pf=None):
    """QFI = 8(Q2+n) of formula (0.1) for a piecewise constant drive segs=[(H,time)], final operator Pf.
    Linear system: ladder (rho x rho*, G, W), G = int E x E (L rho x (L rho)*), W = second emission."""
    d = len(L); I = np.eye(d); N = d**4
    Pf = np.eye(d) if Pf is None else Pf
    left = np.kron(L, I); right = np.kron(I, L.conj())           # X -> L X , X -> X L^dag (row major)
    IN = np.kron(left, left.conj()); OUT = np.kron(left, left.conj()) - np.kron(right, right.conj())
    x = np.zeros(3*N, complex); r = rho.reshape(-1); x[:N] = np.kron(r, r.conj())
    y = np.concatenate([r, 0*r])
    for H, t in segs:
        S = liou(H, L); I2 = np.eye(d*d); S2 = np.kron(S, I2) + np.kron(I2, S.conj())
        A = np.zeros((3*N, 3*N), complex)
        A[:N, :N] = A[N:2*N, N:2*N] = A[2*N:, 2*N:] = S2; A[N:2*N, :N] = IN; A[2*N:, N:2*N] = -OUT
        x = expm(A*t)@x
        B = np.zeros((2*d*d, 2*d*d), complex); B[:d*d, :d*d] = B[d*d:, d*d:] = S; B[d*d:, :d*d] = np.kron(L, L.conj())
        y = expm(B*t)@y
    p = Pf.T.reshape(-1); pr = (p@y[:d*d]).real; nb = (p@y[d*d:]).real/pr
    Q2 = 2*(np.kron(p, p.conj())@x[2*N:]).real/pr**2
    return 8*(Q2 + nb), nb, pr
def qfi_long(H, L, rho, T):
    """no projection, constant H, any T"""
    d = len(L); I2 = np.eye(d*d); N = d**4; S = liou(H, L); left = np.kron(L, np.eye(d)); lv = L.T.reshape(-1); lg = L.conj().reshape(-1)
    S2 = np.kron(S, I2) + np.kron(I2, S.conj()); A = np.zeros((2*N+1, 2*N+1), complex)
    A[:N, :N] = A[N:2*N, N:2*N] = S2; A[N:2*N, :N] = np.kron(left, left.conj())
    A[2*N, N:2*N] = np.kron(lg, lg.conj()) - np.kron(lv, lv.conj())
    r = rho.reshape(-1); x = np.zeros(2*N+1, complex); x[:N] = np.kron(r, r.conj())
    Q2 = 2*(expm(A*T)@x)[-1].real
    B = np.zeros((d*d+1, d*d+1), complex); B[:-1, :-1] = S; B[-1, :-1] = (dag(L)@L).T.reshape(-1)
    nb = (expm(B*T)@np.append(r, 0))[-1].real
    return 8*(Q2 + nb), nb
def fixH(L, vecs):
    """Hermitian H for which the no-jump drift keeps the span of the orthonormal vecs invariant"""
    P = sum(np.outer(v, v.conj()) for v in vecs); A = 0.5j*(np.eye(len(L)) - P)@dag(L)@L@P
    return A + dag(A)
def kap(f1, f2): return 4*(np.conj(f1)*f2).imag

def herm_basis(d):
    B = []
    for i in range(d):
        for j in range(i, d):
            M = np.zeros((d, d), complex)
            if i == j: M[i, i] = 1; B.append(M)
            else:
                M[i, j] = M[j, i] = 2**-.5; B.append(M); M = np.zeros((d, d), complex); M[i, j] = -1j*2**-.5; M[j, i] = 1j*2**-.5; B.append(M)
    return np.array(B)
def steps45(segs, L, rho, Pf=None, h=.02):
    """Integrals of Steps 4 and 5 of Theorem 1 along a trajectory, divided by nbar. z is a real antisymmetric matrix in an orthonormal basis of Hermitian matrices."""
    d = len(L); B = herm_basis(d); co = lambda X: np.einsum('aij,ji->a', B, X).real; op = lambda c: np.einsum('a,aij->ij', c, B)
    Pf = np.eye(d) if Pf is None else Pf; steps = []
    for H, t in segs:
        m = 2*max(4, int(np.ceil(t*(1 + np.linalg.norm(H, 2))/h/2))); S = liou(H, L); R = np.array([co((S@b.reshape(-1)).reshape(d, d)) for b in B]).T; steps.append((m, t/m, expm(R*t/m), expm(R*t/m/2)))
    Us = [(U, V, dt) for m, dt, U, V in steps for _ in range(m)]; P = [co(Pf)]
    for U, V, dt in reversed(Us): P.append(U.T@P[-1])
    P = P[::-1]; r = co(rho); N2 = P[0]@r; c = np.zeros((d*d, d*d))
    def src(r): M = L@op(r)/N2; A, C = co((M + dag(M))/2), co((M - dag(M))/2j); return np.outer(A, C) - np.outer(C, A)
    def look(r, c, P):
        w, U = np.linalg.eigh(op(P)); q, qi = (U*w**.5)@dag(U), (U*w**-.5)@dag(U); s = q@op(r)@q/N2; Lt = q@L@qi; Q = np.array([co(q@b@q) for b in B]).T; z = Q@c@Q.T
        ph = np.trace(Lt@s); Lt = Lt*(abs(ph)/ph if abs(ph) > 1e-14 else 1); w, U = np.linalg.eigh(s); Y = np.array([U@(2*(dag(U)@b@U)/(w[:, None] + w[None, :]))@dag(U) for b in B])
        G = np.einsum('aij,bji->ab', Y, B).real; K = [Lt@y - y@Lt for y in Y]; D = np.array([[np.trace(s@dag(x)@y).real for y in K] for x in K])
        M = Lt@s; A, C = co((M + dag(M))/2), co((M - dag(M))/2j); f = np.array([np.trace(Lt@b) for b in B]); n = np.trace(Lt@s@dag(Lt)).real; a = G@A; g1 = f.real - a; f2 = f.imag
        DD = 2*np.trace(z.T@D@z@G); nz = np.trace(z.T@G@z@G)
        return np.array([n, DD, a@z@f2, g1@z@f2, f.real@z@f2, a@z@(G@C), abs(a@z@f2), abs(g1@z@f2)]), nz, max(abs(a@z@f2)/(.5*np.sqrt(n*DD) + 1e-300), abs(a@z@(G@C))/(np.sqrt(n*DD/2) + 1e-300)) if DD > 1e-9*n else 0
    val, nz, pt = look(r, c, P[0]); I = 0*val; k = 0; mxp = pt; buf = [val]
    for i, (U, V, dt) in enumerate(Us):
        rm = V@r; r1 = U@r; c = U@c@U.T + dt/6*(U@src(r)@U.T + 4*V@src(rm)@V.T + src(r1)); r = r1
        val, nz, pt = look(r, c, P[i+1]); mxp = max(mxp, pt); buf.append(val)
        if len(buf) == 3: I += dt/3*(buf[0] + 4*buf[1] + buf[2]); buf = [val]
    n = I[0]; return dict(Q2=8*I[4]/n, energy=abs(I[1] + nz - 4*I[5])/n, D=I[1]/(8*n), first=I[6]/(2**.5*n), second=I[7]/n, point=mxp)

# ---------------------------------------------------------------- CLAIM 1
def claim1():
    worst = dict(id=0, b=-9, f2=-9, g1=-9, nA=-9)
    for _ in range(3000):
        d = int(rng.integers(2, 6)); s = rstate(d); ev = 10**rng.uniform(-6, 0, d); U = np.linalg.qr(rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d)))[0]
        if rng.random() < .5: s = U@np.diag(ev/ev.sum())@dag(U)
        a = rvec(d); b = rvec(d)*10**rng.uniform(-1, 1)
        z = b.conj()@s@a; b = b*(z/abs(z)) if abs(z) > 0 else b           # makes <b|s|a> >= 0
        L = np.outer(a, b.conj()); Y = rherm(d); X = (s@Y + Y@s)/2; C = L@Y - Y@L; D = np.trace(s@dag(C)@C).real
        y = (a.conj()@Y@a).real; c = Y@a - y*a; n = (b.conj()@s@b).real; q = np.vdot(c, c).real*n; w1 = Y@b - y*b; p = (w1.conj()@s@w1).real
        f = np.trace(L@X); g = np.trace(L@s@Y); r = np.sqrt(D)
        worst['id'] = max(worst['id'], abs(D - p - q)/D)
        worst['b'] = max(worst['b'], abs(g.imag)/r); worst['f2'] = max(worst['f2'], abs(f.imag)/r)
        worst['g1'] = max(worst['g1'], abs(f.real - g.real)/r)
        worst['nA'] = max(worst['nA'], abs(g)/np.sqrt(n*np.trace(s@Y@Y).real))
    e = 1e-9
    check(1, "rank one inequalities of Step 3 on 3000 random instances", worst['id'] < 1e-6 and worst['b'] <= 1+e and max(worst['f2'], worst['g1']) <= .5**.5+e and worst['nA'] <= 1+e, str({k: round(float(v), 4) for k, v in worst.items()}))
    mx = 0
    for i in range(60):
        d = int(rng.integers(2, 4)); L = np.zeros((d, d), complex); L[0, 1] = 1
        if i % 2: L = np.outer(rvec(d), rvec(d))
        segs = [(rherm(d, 10**rng.uniform(-1, 1)), 10**rng.uniform(-1, 1)) for _ in range(int(rng.integers(1, 5)))]
        P = None if i % 3 == 0 else (lambda v: np.outer(v, v.conj()))(rvec(d))
        F, nb, pr = qfi(segs, L, rstate(d, 1), P); mx = max(mx, F/nb)
    check(1, "QFI <= 8(9+8 sqrt2) n on 60 random drives, 40 of them with projection", mx <= 8*(9 + 8*2**.5), f"largest QFI/n = {mx:.3f}")
    # Steps 4 and 5 along trajectories. The identities fix the constants 8 and 4, the ratios compare each integral with its bound
    m = {}
    for i in range(12):
        d = 2 + i % 2; L = np.zeros((d, d), complex); L[0, 1] = 1
        if i % 3: L = np.outer(rvec(d), rvec(d))
        segs = [(rherm(d, 10**rng.uniform(-1, .6)), rng.uniform(.5, 6)) for _ in range(int(rng.integers(1, 4)))]; e = 10**rng.uniform(-3, -.5); rho = (1-e)*rstate(d, 1) + e*np.eye(d)/d; P = None
        if i % 4 > 1: w = rvec(d); P = (1-e)*np.outer(w, w.conj()) + e*np.eye(d)
        s = steps45(segs, L, rho, P); F, nb, _ = qfi(segs, L, rho, P); s['id'] = abs(s['Q2'] - (F/nb/8 - 1)); s.pop('Q2')
        for k in s: m[k] = max(m.get(k, 0), float(s[k]))
    check(1, "identity Q2 = 8 int (f1 x f2)(z) and energy balance of Step 4 along 12 trajectories, 6 with projection", m['id'] < 1e-6 and m['energy'] < 1e-5, f"errors/n {m['id']:.1e} {m['energy']:.1e}")
    check(1, "integrals of Steps 4 and 5 below their bounds 8n, sqrt2 n, n, and the pointwise bounds", max(m['D'], m['first'], m['second'], m['point']) <= 1, " ".join(f"{k}:{m[k]:.3f}" for k in ('D', 'first', 'second', 'point')))
    s = steps45([(np.zeros((2, 2)), 20.)], np.diag([1, 1j]).astype(complex), .98*np.ones((2, 2))/2 + .01*np.eye(2) + 0j, None, .1)
    check(1, "negative control, rank two L=diag(1,i): the integral of the first part of Step 5 exceeds its bound", s['first'] > 1 and s['point'] > 1, f"ratio {s['first']:.3f}")
    # negative control: rank two operator with two radiating branches breaks both the inequality and the bound
    L = np.diag([1, 1j]).astype(complex); v = np.ones(2)/2**.5; F, nb = qfi_long(np.zeros((2, 2)), L, np.outer(v, v), 200.)
    s = np.eye(2)/2; Y = np.diag([1., -1.]); C = L@Y - Y@L; m = np.trace(L@s); im = (np.conj(m)*np.trace(L@s@Y)).imag
    check(1, "negative control, rank two L=diag(1,i): D=0 but the imaginary part is not, QFI/n exceeds 163", np.abs(C).max() == 0 and abs(im) > .1 and F/nb > 163, f"QFI/n = {F/nb:.1f} at T=200")

# ---------------------------------------------------------------- CLAIM 2
def claim2():
    # rotated basis of Lemma 2.1 for M with real eigenvalues, not Hermitian
    kapp, mu, c = np.array([1., -.5]), .3, np.array([.8, .6j]); M = np.zeros((3, 3), complex)
    M[0, 0] = mu; M[1, 1], M[2, 2] = kapp; M[1:, 0] = c              # order (e0,e1,e2)
    def stat(M, eps, s=(1., .7)):
        Z = np.zeros((3, 3), complex)
        for i in range(2): be = 1j*s[i]*np.conj(c[i]); Z[0, i+1] = be; Z[i+1, 0] = -np.conj(be)
        R = expm(eps*Z); Mp = dag(R)@M@R; W = abs(Mp)**2; np.fill_diagonal(W, 0); Q = W - np.diag(W.sum(0))
        w, v = np.linalg.eig(Q); p = v[:, np.argmin(abs(w))].real; p = p/p.sum(); tau = np.diag(p)
        D = Mp@tau@dag(Mp) - .5*(dag(Mp)@Mp@tau + tau@dag(Mp)@Mp); h = np.zeros((3, 3), complex)
        for a in range(3):
            for b in range(3):
                if a != b: h[a, b] = -1j*D[a, b]/(p[b] - p[a])
        res = -1j*(h@tau - tau@h) + D
        return R@tau@dag(R), R@h@dag(R), np.trace(Mp@tau), abs(res).max() + abs(h - dag(h)).max(), p
    ims = []
    for eps in (.08, .04, .02, .01):
        tau, h, al, err, p = stat(M, eps); ims.append(al.imag/eps); good = err < 1e-9 and p.min() > 0 and al.imag > 0
        check(2, f"Lemma 2.1 state at eps={eps}: stationary with non-real amplitude", good, f"Im/eps={al.imag/eps:.4f}, p={np.round(p,5)}")
    check(2, "Im(amplitude)/eps converges to a positive limit", abs(ims[-1] - ims[-2]) < .1*ims[-1])
    # (N): L = M2 + 1 on three levels, M2 = [[1,1],[0,1/2]], extra leak impossible, QFI >= 8 J^2 T^2
    M2 = np.array([[1, 1], [0, .5]], complex); L = np.zeros((3, 3), complex); L[:2, :2] = M2; L[2, 2] = 1
    best = (0, None)
    for _ in range(400):
        h = rherm(2, 3.); w, v = np.linalg.eig(liou(h, M2)); r = v[:, np.argmin(abs(w))].reshape(2, 2); r = r/np.trace(r); im = np.trace(M2@r).imag
        if abs(im) > abs(best[0]): best = (im, h, r)
    J, h, tau = best; H = np.zeros((3, 3), complex); H[:2, :2] = h; q, V = np.linalg.eigh((tau + dag(tau))/2); rat = []
    for T in (20., 40., 80.):
        b = 0
        for m in range(2):
            for th in np.linspace(0, 2*np.pi, 8, endpoint=False):
                psi = np.append(V[:, m], np.exp(1j*th))/2**.5; b = max(b, qfi_long(H, L, np.outer(psi, psi.conj()), T)[0])
        rat.append(b/(8*J*J*T*T))
    check(2, "(N) example: QFI/(8 J^2 T^2) >= 1 at T=20,40,80", min(rat) >= 1, f"J={J:.4f} ratios={np.round(rat,3)}")
    # algebra step of (b): m commuting with Y_A,Y_B. kappa=0 in both cases, not zero for an (N) pair
    def block(ms, ys):
        n = sum(len(m) for m in ms); m = np.zeros((n, n), complex); Y = [np.zeros((n, n), complex) for _ in ys[0]]; k = 0
        for a, y in zip(ms, ys):
            l = len(a); m[k:k+l, k:k+l] = a
            for j, v in enumerate(y): Y[j][k:k+l, k:k+l] = v*np.eye(l)
            k += l
        return m, Y
    w = []
    for _ in range(200):
        t = np.exp(1j*rng.uniform(0, 7)); G = rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2))
        for ms in ([t*rherm(2), t*rherm(2), np.zeros((1, 1))], [G, np.zeros((2, 2)), np.zeros((1, 1))], [G, t*np.eye(1), np.zeros((1, 1))]):
            m, (YA, YB) = block(ms, rng.normal(size=(3, 2))); s = rstate(len(m)); A = (s@YA + YA@s)/2; B = (s@YB + YB@s)/2; w.append(abs(kap(np.trace(m@A), np.trace(m@B))))
    w = np.array(w).reshape(-1, 3)
    check(2, "lossless limit: kappa=0 for aligned blocks and for one bright block, control with (N) not zero", w[:, :2].max() < 1e-12 and np.median(w[:, 2]) > 1e-3, f"max={w[:,:2].max():.1e}, control median={np.median(w[:,2]):.3f}")

# ---------------------------------------------------------------- CLAIM 3 (exact)
def dm(rows): return DomainMatrix([[QQ_I.convert(x) for x in r] for r in rows], (len(rows), len(rows[0])), QQ_I)
def cq(a, b=0): return QQ_I(QQ(Fr(a).numerator, Fr(a).denominator), QQ(Fr(b).numerator, Fr(b).denominator))
def isz(x): return not x                      # Gaussian rationals do not compare equal to the integer 0
def ct(A):
    a = A.to_list(); return DomainMatrix([[QQ_I(a[i][j].x, -a[i][j].y) for i in range(A.shape[0])] for j in range(A.shape[1])], (A.shape[1], A.shape[0]), QQ_I)
def zero(A): return all(isz(x) for r in A.to_dense().to_list() for x in r)
def chain(k):
    n = 2*k; J = [[cq(0)]*n for _ in range(n)]; G = [[cq(int(i == j)) for j in range(n)] for i in range(n)]
    for j in range(1, k): J[j-1][j] = cq(1); J[k+j-1][k+j] = cq(1)
    for j in range(k): J[k+j][k+j] = cq(1)
    for a, b in ((1, k), (0, k+1)): G[a][b] = G[b][a] = cq(Fr(1, 2))
    return dm(J), dm(G)
def chain_exact(k, e):
    """all vectors in coordinates of the basis w0..,x0.. with Gram matrix G, adjoint A^+ = G^-1 A^* G"""
    J, G = chain(k); Gi = G.inv(); adj = lambda A: Gi*ct(A)*G; ip = lambda x, y: (ct(x)*G*y).to_list()[0][0]
    Ld = adj(J); lam = cq(0, e); pw = [cq(1)]
    for _ in range(k): pw.append(pw[-1]*lam)
    v = dm([[pw[j]] for j in range(k)] + [[cq(0)]]*k); u = dm([[cq(0)]]*k + [[pw[j]] for j in range(k)]); nu = ip(v, v)
    one = DomainMatrix.eye(2*k, QQ_I)
    ok = isz(ip(v, u)) and ip(u, u) == nu
    al = [ip(x, J*x)/nu for x in (v, u)]; r = [J*x - x*a for x, a in zip((v, u), al)]        # not normalised, factor sqrt(nu)
    h = e*(1 - Fr(e)**(2*k-2)/Fr(nu.x.numerator, nu.x.denominator)); ok &= al[0] == cq(0, h) and al[1] == cq(1, h)
    res = [ip(x, x)/nu for x in r]; ok &= all(x.y == 0 and Fr(x.x.numerator, x.x.denominator) <= Fr(e)**(2*k) for x in res)
    I = cq(0, 1); half = cq(Fr(1, 2)); conj = lambda z: QQ_I(z.x, -z.y)
    y = []
    for x, a, rr in zip((v, u), al, r):
        z = (Ld*J*x*half - rr*conj(a))*I; y.append(z - x*(ip(x, z)/nu))                       # H x up to a real multiple of x
    herm = ip(u, y[0]) == conj(ip(v, y[1])); ok &= herm
    br = lambda x: ct(x)*G                                                                     # <x|
    H = sum(((yy*br(x) + x*br(yy))*(cq(1)/nu) for x, yy in zip((v, u), y)), DomainMatrix.zeros((2*k, 2*k), QQ_I).to_dense())
    for i, xi in enumerate((v, u)):
        for j, xj in enumerate((v, u)): H = H - xi*br(xj)*(ip(xi, y[j])/(nu*nu))
    ok &= zero(H - adj(H))
    for x, a, rs in zip((v, u), al, res):                                                      # no-jump generator in the displaced frame
        kx = H*x*(-I) - Ld*J*x*half + J*x*conj(a) - x*(half*a*conj(a)); z = ip(x, kx)/nu
        ok &= zero(kx - x*z) and z.x == -rs.x/2
    return ok, H, J, G, v, u
def tonp(A): return np.array([[complex(float(x.x), float(x.y)) for x in r] for r in A.to_list()])
def sld(sig, X):
    p, U = np.linalg.eigh(sig); x = U.conj().T@X@U; return U@(2*x/(p[:, None] + p[None, :]))@U.conj().T
def pair_gen(K, L, phi):
    """Generator for Tr_light(R_phi |Omega><Omega|) on two emitters, row major. K = -i H. The jump terms are rotated by phi."""
    d = len(L); I = np.eye(d); I2 = np.eye(d*d); La, Lb = np.kron(L, I), np.kron(I, L); k = K - L.conj().T@L/2; k2 = np.kron(k, I) + np.kron(I, k); c, s = math.cos(phi), math.sin(phi)
    return np.kron(k2, I2) + np.kron(I2, k2.conj()) + np.kron(c*La + s*Lb, La.conj()) + np.kron(c*Lb - s*La, Lb.conj())
def pair_vec(x): v = np.kron(x, x); return np.kron(v, v.conj())
def claim2b():
    """Lemma 2.3 (loss identity) for random Kraus maps, Lemma 2.4 (static function) for an operator without (N) and a control with (N)."""
    G = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s); er = 0
    for _ in range(40):
        d = int(rng.integers(2, 5)); W = G(3, d, d); N = sum(w.conj().T@w for w in W); W = W@np.linalg.inv(sqrtm(N)); g = G(d, d); sig = g@g.conj().T; sig /= np.trace(sig).real; tau = sqrtm(sig)
        R = G(d, d); X = tau@(R + R.conj().T)@tau; E = lambda x: sum(w@x@w.conj().T for w in W); Y, Y1 = sld(sig, X), sld(E(sig), E(X))
        lhs = sum(np.linalg.norm(w@Y@tau - Y1@w@tau)**2 for w in W); rhs = np.trace(sig@Y@Y).real - np.trace(E(sig)@Y1@Y1).real; er = max(er, abs(lhs - rhs)/max(1, abs(rhs)))
    check(2, "Lemma 2.3: loss identity on 40 random Kraus maps", er < 1e-8, f"largest error {er:.1e}")
    def stat(L, sig, Ys):
        d = len(L); tau = sqrtm(sig); P = [np.linalg.matrix_power(L, i) for i in range(d+1)]; S = 0
        for Y in Ys:
            c = Y@tau; S += sum(np.linalg.norm((P[j]@tau).conj().T@P[i]@c - (P[j]@c).conj().T@P[i]@tau) for i in range(d+1) for j in range(d+1))
        t = [np.trace(L@(sig@Y + Y@sig)/2) for Y in Ys]; return S, 4*(np.conj(t[0])*t[1]).imag
    g = G(4, 4); sig = g@g.conj().T; sig /= np.trace(sig).real; h = lambda M: (M + M.conj().T)/2
    L = np.zeros((4, 4), complex); L[:2, :2] = [[1, .7], [0, .3+.5j]]; ds = lambda x: np.block([[x*np.eye(2), np.zeros((2, 2))], [np.zeros((2, 2)), h(G(2, 2))]])
    S1, k1 = stat(L, sig, [ds(.7), ds(-1.2)]); S2, k2 = stat(L, sig, [h(G(4, 4)), h(G(4, 4))]); L2 = L.copy(); L2[2:, 2:] = [[1j, 0], [0, 1j]]; S3, k3 = stat(L2, sig, [np.diag([1., 1, 0, 0]), np.diag([.3, .3, 1, 1])])
    check(2, "Lemma 2.4: without (N), S=0 for commuting Y and then kappa=0. Generic Y gives S>0", S1 < 1e-9 and abs(k1) < 1e-9 and S2 > .1, f"S={S1:.1e} kappa={k1:.1e}, generic S={S2:.2f}")
    check(2, "negative control: with (N) there are points with S=0 and kappa not 0", S3 < 1e-9 and abs(k3) > 1e-2, f"S={S3:.1e} kappa={k3:.3f}")

def claim3():
    for k in (2, 3, 4, 5):
        good = all(chain_exact(k, e)[0] for e in (Fr(1, 2), Fr(1, 5), Fr(3, 17)))
        check(3, f"k={k}: orthogonality, amplitudes, Hermitian H and exact no-jump eigenvectors (Gaussian rationals)", good)
    for k in (2, 3, 4, 5):
        J, G = chain(k); g = G.to_list(); one = DomainMatrix.eye(2*k, QQ_I); r0 = J.rank(); r1 = (J - one).rank()
        orth = [(i, j) for i in range(1, k+1) for j in range(1, k+1) if all(isz(g[a][k+b]) for a in range(i) for b in range(j))]
        check(3, f"k={k}: one Jordan chain per eigenvalue, only orthogonal invariant pair is (w0),(x0), so (N) fails", r0 == 2*k-1 and r1 == 2*k-1 and orth == [(1, 1)])
    out = []
    for e in (Fr(1, 11), Fr(1, 16), Fr(1, 24), Fr(1, 32)):
        ok, H, J, G, v, u = chain_exact(2, e); S = np.real(sqrtm(tonp(G))); Si = np.linalg.inv(S); L = S@tonp(J)@Si; Hn = S@tonp(H)@Si; Hn = (Hn + dag(Hn))/2
        T = float(1/e**4)/512; b = 0
        x, y = (S@tonp(v))[:, 0], (S@tonp(u))[:, 0]; x, y = x/np.linalg.norm(x), y/np.linalg.norm(y); psi = (x + y)/2**.5
        F, nb = qfi_long(Hn, L, np.outer(psi, psi.conj()), T); out.append((T, F, 4/np.pi**2*(512*T)**-.5*T*T, nb/T))
    check(3, "k=2 numerics: QFI above the proved bound, photon number above 0.2 T", all(F >= b and n >= .2 for T, F, b, n in out), " ".join(f"T={T:.0f}:QFI/T^1.5={F/T**1.5:.4f}" for T, F, b, n in out))
    out = []
    for T, e in ((250., Fr(1414, 10000)), (1000., Fr(1, 10)), (4000., Fr(707, 10000))):     # eps^4 T = 1/10
        ok, H, J, G, v, u = chain_exact(2, e); S = np.real(sqrtm(tonp(G))); Si = np.linalg.inv(S); L = S@tonp(J)@Si; Hn = S@tonp(H)@Si; Hn = (Hn + dag(Hn))/2
        x, y = (S@tonp(v))[:, 0], (S@tonp(u))[:, 0]; x, y = x/np.linalg.norm(x), y/np.linalg.norm(y); psi = (x + y)/2**.5; r = np.outer(psi, psi.conj())
        F, nb = qfi_long(Hn, L, r, T); Fp, nbp, pr = qfi([(Hn, T)], L, r, r); X = np.vdot(L@y, L@x); nu = 1 + float(e)**2; out.append((T, F/T, Fp/T, 8*nbp/T, pr**2, abs(X - float(e)**2/(2*nu))))
    check(3, "k=2, eps^4 T=1/10: QFI/T with and without projection grows by a factor above 1.9 when T grows fourfold, pair success above 0.16", all(b[1] > 1.9*a[1] and b[2] > 1.9*a[2] for a, b in zip(out, out[1:])) and min(o[4] for o in out) > .16, " ".join(f"T={o[0]:.0f}:{o[1]:.2f},{o[2]:.2f} (8n/T {o[3]:.2f}, success {o[4]:.4f})" for o in out))
    check(3, "k=2: cross term <Lu|Lv> of the photon number step equals eps^2/(2 nu)", max(o[5] for o in out) < 1e-10)
    e = .1; check(3, "negative control: lambda=i eps, mu=2i eps breaks orthogonality", abs(.5*(np.conj(1j*e) + 2j*e)) > .04)

# ---------------------------------------------------------------- CLAIM 4
def claim4():
    m = 0; tr = 0
    for i in range(30):
        d = int(rng.integers(2, 4)); L = np.exp(1j*rng.uniform(0, 7))*rherm(d); segs = [(rherm(d, 3.), rng.uniform(.2, 3)) for _ in range(3)]
        F, nb, _ = qfi(segs, L, rstate(d, 1)); m = max(m, abs(F - 8*nb)/nb)
    check(4, "phase times Hermitian: Q2=0 for random drives", m < 1e-8, f"max |QFI-8n|/n = {m:.1e}")
    for i in range(60):
        d = int(rng.integers(2, 4)); L = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d)); L /= np.linalg.norm(L, 2); segs = [(rherm(d, 3.), rng.uniform(.2, 4)) for _ in range(2)]
        psi = rstate(d, 1); f = rvec(d); F, _, _ = qfi(segs, L, psi); Fp, _, pr = qfi(segs, L, psi, np.outer(f, f.conj())); tr = max(tr, Fp*pr**2/F)
    check(4, "transfer lemma: QFI_projected * p <= QFI on 60 random cases (p = pair probability)", tr <= 1 + 1e-9, f"largest ratio {tr:.3f}")
    def contr(L, K=300):
        q = 0; d = len(L)
        for _ in range(K):
            E = np.eye(d*d)
            for _ in range(3): E = expm(liou(rherm(d, 10**rng.uniform(-1, 1.3)), L)/3)@E
            a = rvec(d); b = rvec(d); b = b - a*np.vdot(a, b); b /= np.linalg.norm(b); X = (np.outer(a, a.conj()) - np.outer(b, b.conj()))/2
            q = max(q, abs(np.linalg.eigvalsh((E@X.reshape(-1)).reshape(d, d))).sum())
        return q
    low = np.diag([1., 1.4], 1).astype(complex); q = contr(low); L = np.zeros((3, 3), complex); L[0, 1] = 1
    X = np.diag([1., 0, -1])/2; q2 = abs(np.linalg.eigvalsh((expm(liou(np.zeros((3, 3)), L))@X.reshape(-1)).reshape(3, 3))).sum()
    check(4, "one-chain L contracts in unit time under random drives, control |g><e| + dark level does not", q < 1 - 1e-6 and abs(q2 - 1) < 1e-12, f"largest factor found {q:.4f}, control {q2:.4f}")

# ---------------------------------------------------------------- CLAIM 5
def claim5():
    # exact eigenvector facts for family II
    bad = 0; tot = 0
    for a in range(-2, 3):
        for b in range(-2, 3):
            for mr in range(-2, 3):
                for mi in range(-1, 2):
                    if a == b: continue
                    tot += 1; L = dm([[cq(a), cq(0), cq(1)], [cq(0), cq(b), cq(2)], [cq(0), cq(0), cq(mr, mi)]]); I3 = DomainMatrix.eye(3, QQ_I)
                    for z in {(mr, mi), (a, 0), (b, 0)}:
                        ns = (L - I3*cq(*z)).nullspace().to_list()
                        if len(ns) != 1: bad += 1
                        elif z == (mr, mi) and z not in {(a, 0), (b, 0)}: bad += isz(ns[0][0]) + isz(ns[0][1])
    check(5, f"family II, {tot} exact cases: every eigenvalue has one eigenline, the third one meets v1 and v2", bad == 0)
    # static estimate for family II:  |Im alpha|+|Im beta| <= C e for orthonormal almost-eigenvectors, uniformly as e->0, mu=a included
    for mu in (.4 + .3j, 1., -.5):
        L = np.array([[1, 0, .7], [0, -.5, .9], [0, 0, mu]], complex); r = []
        for s in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5):
            m = 0
            for _ in range(4000):
                x = np.array([1, 0, 0]) + s*rvec(3)*np.array([1, 1, rng.choice([1, 30])]); y = np.array([0, 1, 0]) + s*rvec(3); x /= np.linalg.norm(x); y = y - x*np.vdot(x, y); y /= np.linalg.norm(y)
                al, be = np.vdot(x, L@x), np.vdot(y, L@y); e = np.linalg.norm(L@x - al*x) + np.linalg.norm(L@y - be*y); m = max(m, (abs(al.imag) + abs(be.imag))/e)
            r.append(m)
        check(5, f"family II static estimate, mu={mu}: ratio stays bounded as e->0", max(r) < 20 and r[-1] < 3*r[1] + 1, str(np.round(r, 3)))
    x = np.array([1, 1e-3j]); x /= np.linalg.norm(x); B = np.array([[1, .7], [0, 1]], complex); al = np.vdot(x, B@x)
    check(5, "negative control: a Jordan block without the second orthogonal branch has ratio of order 1/e", abs(al.imag)/np.linalg.norm(B@x - al*x) > 100)
    M = np.array([[1, .8], [0, -.6 + .2j]]); r = min(abs(np.vdot(y, M@x)) + abs(np.vdot(M@y, x)) + abs(np.vdot(M@y, M@x)) for x, y in ((rvec(2), rvec(2)) for _ in range(40000)))
    Mn = np.diag([1, -.6 + .2j]); e1, e2 = np.eye(2); r0 = abs(np.vdot(e2, Mn@e1)) + abs(np.vdot(Mn@e2, e1)) + abs(np.vdot(Mn@e2, Mn@e1))
    check(5, "family I (n=2): one-jump overlaps bounded below, control normal M gives 0", r > .02 and r0 == 0, f"smallest value found {r:.3f}")
    # growth under random time dependent drives: QFI/T does not grow
    for name, L in (("II", np.array([[1, 0, .7], [0, -.5, .9], [0, 0, .4 + .3j]], complex)), ("I", np.array([[1, .8, 0], [0, -.6 + .2j, 0], [0, 0, 0]], complex))):
        m = []
        for T in (10., 40., 160.):
            b = 0
            for _ in range(12):
                H1, H2 = rherm(3, 2.), rherm(3, 2.); b = max(b, qfi([(H1, T/4), (H2, T/4), (H1, T/4), (H2, T/4)], L, rstate(3, 1))[0]/T)
            m.append(b)
        check(5, f"family {name}: largest QFI/T over random switched drives (not optimised)", m[2] < 3*max(m[0], 8), str(np.round(m, 2)))

# ---------------------------------------------------------------- CLAIM 6
    # optimised periodic two-segment drives: L-BFGS at T=40, the same drive again at T=640 and T=10240. A search, no proof.
    from scipy.optimize import minimize
    one = np.eye(9).reshape(-1)
    def rate(z, L, T, per=2.):
        H = []
        for q in (z[:9], z[9:18]): A = q[:9].reshape(3, 3); H.append(np.triu(A) + np.triu(A, 1).T + 1j*(np.tril(A, -1) - np.tril(A, -1).T))
        x = z[18:21] + 1j*z[21:24]; r = pair_vec(x/np.linalg.norm(x)); t1 = per/(1 + np.exp(-z[24])); phi = 1e-2/T
        C = expm(pair_gen(-1j*H[1], L, phi)*(per - t1))@expm(pair_gen(-1j*H[0], L, phi)*t1)
        return 8*(1 - (one@np.linalg.matrix_power(C, int(T/per))@r).real)/phi**2/T
    fam = (("II", np.array([[1, 0, .7], [0, -.5, .9], [0, 0, .4 + .3j]], complex)), ("I", np.array([[1, .8, 0], [0, -.6 + .2j, 0], [0, 0, 0]], complex)), ("control with (N)", np.diag([1, 1j, 0.])))
    for name, L in fam:
        best = None
        for _ in range(2):
            x0 = max((rng.normal(size=25) for _ in range(60)), key=lambda z: rate(z, L, 40.)); o = minimize(lambda z: -rate(z, L, 40.), x0, method="L-BFGS-B", options=dict(maxfun=1300))
            if best is None or o.fun < best.fun: best = o
        a, b, c = -best.fun, rate(best.x, L, 640.), rate(best.x, L, 10240.); info = f"T=40:{a:.2f} T=640:{b:.2f} T=10240:{c:.2f}"
        if name[0] == "I": check(5, f"family {name}: optimised two-segment drive, QFI/T levels off, consistent with a linear law", c < 1.05*b, info)
        else: check(5, f"negative {name}: the same search finds growing QFI/T", c > 5*b > 25*a, info)

def Mex(n):
    lam = [cq(0, 1)] + [cq(x) for x in (Fr(1, 2), Fr(-1, 2), Fr(2))[:n-2]] + [cq(1)]
    return [[lam[a] if a == b else cq(1) if a == b+1 else cq(0) for b in range(n)] for a in range(n)], lam
def burstH(L):
    """Burst Hamiltonian of Section 6.3 for L in the Krylov basis (e_0 = chi, last basis vector = u), numerical version."""
    n = len(L); R = L.conj().T@L; K = np.zeros((n, n), complex)
    for a in range(n):
        for b in range(a):
            if a == n-1: K[b, a] = R[b, a]/2; K[a, b] = -K[b, a].conjugate()
            elif b == 0 or a > b+1: K[a, b] = R[a, b]/2; K[b, a] = -K[a, b].conjugate()
    return 1j*K                                                    # K = -i H
def claim6():
    for n in (4, 5):
        Mx, lam = Mex(n); M = dm(Mx); I = DomainMatrix.eye(n, QQ_I); p = n-1; e = lambda a: dm([[cq(int(i == a))] for i in range(n)])
        ip = lambda a, b: (ct(a)*b).to_list()[0][0]; chi, u = e(0), e(n-1); pw = [I]
        for _ in range(p): pw.append(pw[-1]*M)
        good = zero(M*u - u) and all(isz(ip(u, pw[i]*chi)) for i in range(p)) and not isz(ip(u, pw[p]*chi)) and ip(chi, M*chi) == cq(0, 1)
        vs = []
        for z in lam:
            ns = (M - I*z).nullspace().to_list(); good &= len(ns) == 1; vs.append(dm([[x] for x in ns[0]]))
        good &= all(not isz(ip(vs[i], vs[j])) for i in range(n) for j in range(i)) and M.rank() == n
        R = (ct(M)*M).to_list(); h = cq(Fr(1, 2)); z0 = cq(0); K = [[z0]*n for _ in range(n)]; cj = lambda x: QQ_I(x.x, -x.y)
        for a in range(n):
            for b in range(a):
                if a == p: K[b][a] = R[b][a]*h; K[a][b] = -cj(K[b][a])
                elif b == 0 or a > b+1: K[a][b] = R[a][b]*h; K[b][a] = -cj(K[a][b])
        Kd = dm(K); k = (Kd - dm([[x*h for x in r] for r in R])).to_dense().to_list()
        good &= zero(Kd + ct(Kd)) and all(isz(k[a][b]) for a in range(n) for b in range(n) if a > b+1 or (b == 0 and a > 0) or (b == p and a < p))
        good &= np.allclose(burstH(tonp(M)), 1j*tonp(Kd))
        check(6, f"exact, n={n}: M invertible, simple spectrum, no two orthogonal eigenvectors, (6.1) with J0=1, H_b Hermitian, (6.6)", good)
        idx = [(1, 0), (0, 1)] + [(i, j) for i in range(1, p) for j in range(1, p)]
        check(6, f"control for Lemma 6.1, n={n}: with powers only up to n-2 all overlaps of (chi,u) vanish exactly", all(isz(ip(pw[i]*chi, pw[j]*u)) for i, j in idx))
    from scipy.optimize import minimize
    for n in (3, 4):
        Mn = tonp(dm(Mex(n)[0])); pn = [np.linalg.matrix_power(Mn, i) for i in range(n)]; idx = [(1, 0), (0, 1)] + [(i, j) for i in range(1, n) for j in range(1, n)]
        def f(z):
            x = z[:n] + 1j*z[n:2*n]; y = z[2*n:3*n] + 1j*z[3*n:]; x = x/np.linalg.norm(x); y = y/np.linalg.norm(y); X = [q@x for q in pn]; Y = [q@y for q in pn]
            return sum(abs(np.vdot(X[i], Y[j])) for i, j in idx)
        r = min(minimize(f, rng.normal(size=4*n), method="Powell", options=dict(maxiter=60)).fun for _ in range(20))
        check(6, f"Lemma 6.1 for n={n}: minimum of the overlap sum found by search is positive", r > .005, f"min found {r:.4f}")
    # loss per burst: m^(n-1)/(n-1)!
    ms = (.1, .05, .025, .0125)
    def setup(n):
        L = np.zeros((n+1, n+1), complex); L[:n, :n] = tonp(dm(Mex(n)[0])); H = np.zeros((n+1, n+1), complex); H[:n, :n] = burstH(L[:n, :n]); e = np.eye(n+1, dtype=complex); return L, H, e[0], e[n-1]
    for n in (3, 4, 5):
        L, H, c, uu = setup(n); S = liou(H, L); q = [math.factorial(n-1)*abs((expm(S*m)@np.outer(c, c.conj()).reshape(-1)).reshape(n+1, n+1)[n-1, n-1])/m**(n-1) for m in ms]
        check(6, f"loss per burst for n={n} is m^{n-1}/{n-1}! to leading order", abs(q[-1] - 1) < .05 and abs(q[-1] - 1) < abs(q[0] - 1), "ratios " + " ".join(f"{x:.4f}" for x in q))
    # pulsed drive: exact integral of x1 conj(x2) as a bilinear form on pairs of states, summed over cycles by doubling
    for n in (4, 5):
        L, H, c, uu = setup(n); d = n+1; D = d*d; lv = L.T.reshape(-1); Q = np.outer(lv, lv.conj()); p = n-1
        def form(S, t):                                              # integral over [0,t] of E_s^T Q conj(E_s)
            Z = np.zeros((2*D, 2*D), complex); Z[:D, :D] = -S.T; Z[:D, D:] = Q; Z[D:, D:] = S.conj(); 
            k = max(1, int(np.ceil(np.linalg.norm(S, 2)*t))); X = expm(Z*t/k); E = expm(S*t/k); B1 = E.T@X[:D, D:]; B = np.zeros((D, D), complex); P = np.eye(D, dtype=complex)
            for _ in range(k): B = B + P.T@B1@P.conj(); P = E@P
            return B, P
        w = np.zeros((d, d), complex); w[:] = np.eye(d); W1 = w.copy(); W1[[n-1, n]] = W1[[n, n-1]]
        W2 = np.zeros((d, d), complex); W2[0, n-1] = W2[n-1, n] = W2[n, 0] = 1
        for a in range(1, n-1): W2[a, a] = 1
        S0 = liou(fixH(L, [uu]), L); g = np.sort(-np.linalg.eigvals(S0).real)[2]; con = lambda W: np.kron(W, W.conj()); lo = []
        for m in ((.1, .05, .025, .0125) if n == 4 else (.2, .1, .05, .025)):
            tau = (p+1)/g*np.log(1/m); B1, E1 = form(liou(H, L), m); B2, E2 = form(S0, tau); A = con(W1)@E1; Bc = B1 + A.T@B2@A.conj(); C = con(W2)@E2@A
            N = int(math.factorial(p)/2/m**p); tot = np.zeros((D, D), complex); P = np.eye(D, dtype=complex); Bk, Ck, r = Bc, C, N
            while r:
                if r & 1: tot = tot + P.T@Bk@P.conj(); P = Ck@P
                Bk = Bk + Ck.T@Bk@Ck.conj(); Ck = Ck@Ck; r >>= 1
            J = (np.outer(c, c.conj()).reshape(-1)@tot@np.outer(uu, uu.conj()).reshape(-1).conj()).imag; T = N*(m + tau); lo.append((T, 8*J*J/T, 8*J*J/(T/np.log(T))**(2 - 2/p)))
        check(6, f"pulsed drive n={n}: lower bound of Corollary 0.3 over T grows (superlinear). Second number: ratio to (T/log T)^(2-2/{p}), still falling slowly, reported only", all(lo[i+1][1] > 1.3*lo[i][1] for i in range(3)), " ".join(f"T={t:.1e}:{a:.2f},{b:.2f}" for t, a, b in lo))
    # the pair master equation against formula (0.1), with projection
    er = 0
    for _ in range(6):
        d = 3; L = rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3)); L /= np.linalg.norm(L, 2); H = rherm(3, 2.); x, f = rvec(3), rvec(3); T = rng.uniform(1, 5); phi = 1e-4
        F = [(pair_vec(f).conj()@expm(pair_gen(-1j*H, L, q)*T)@pair_vec(x)) for q in (0., phi)]; ref = qfi([(H, T)], L, np.outer(x, x.conj()), np.outer(f, f.conj()))[0]; er = max(er, abs(8*(1 - (F[1]/F[0]).real)/phi**2/ref - 1))
    check(6, "projected QFI from the overlap of the rotated pair state agrees with formula (0.1) on 6 random instances", er < 1e-3, f"largest relative error {er:.1e}")
    # Theorem 6 (b) with projection: pulsed drive, both emitters projected on f=(chi+u)/sqrt2 at the end
    for n, mm in ((4, (.1, .05, .025, .0125)), (3, (.1, .025, .00625))):
        L, H, c, uu = setup(n); d = n+1; p = n-1; f = (c + uu)/2**.5; W1 = np.eye(d); W1[[n-1, n]] = W1[[n, n-1]]; W2 = np.zeros((d, d)); W2[0, n-1] = W2[n-1, n] = W2[n, 0] = 1
        for a in range(1, n-1): W2[a, a] = 1
        lift = lambda W: np.kron(np.kron(W, W), np.kron(W, W)); H0 = fixH(L, [uu]); g = np.sort(-np.linalg.eigvals(liou(H0, L)).real)[2]; one, ff, row = np.eye(d*d).reshape(-1), pair_vec(f), []
        for m in mm:
            tau = (p+1)/g*np.log(1/m); N = int(math.factorial(p)/2/m**p); T = N*(m + tau); phi = .02/(N*m)
            C0, C1 = (np.linalg.matrix_power(lift(W2)@expm(pair_gen(-1j*H0, L, q)*tau)@lift(W1)@expm(pair_gen(-1j*H, L, q)*m), N) for q in (0., phi)); best = (0, 0, 0)
            for th in (0, np.pi/2, np.pi, 3*np.pi/2):
                r = pair_vec((c + np.exp(1j*th)*uu)/2**.5); a, b = C0@r, C1@r; best = max(best, (8*(1 - (ff@b)/(ff@a)).real/phi**2, (ff@a).real, 8*(1 - (one@b)/(one@a)).real/phi**2))
            row.append((T, best[0]/T, best[1], best[0]*m**(2*p-2), best[0]/best[2]))
        info = " ".join(f"T={t:.1e}:QFI/T={a:.2f},prob={b:.3f},QFI*m^{2*p-2}={e:.1f},proj/joint={h:.4f}" for t, a, b, e, h in row); okp = all(abs(z[2] - .25) < .005 and abs(z[4] - 1) < .01 for z in row)
        if n == 4: check(6, "projected light, n=4: pair success near 1/4, same QFI as without projection, QFI/T grows", okp and all(row[i+1][1] > 1.3*row[i][1] for i in range(3)), info)
        else: check(6, "control, projected light, n=3: the same drive gives no growth of QFI/T", okp and row[-1][1] < 1.1*row[0][1], info)
    # Lemma 6.3: trace norm of Xi against the QFI, constant drives, Xi from its definition by quadrature
    mx = 0
    for _ in range(12):
        L = rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3)); L /= np.linalg.norm(L, 2); H = rherm(3, 2.); T = rng.uniform(1, 6); S = liou(H, L); v = rng.normal(size=3) + 1j*rng.normal(size=3); v /= np.linalg.norm(v)
        r0 = np.outer(v, v.conj()); n0 = 400; E = expm(S*T/n0); Em = expm(S*T/n0/2); r = Em@r0.reshape(-1); X = np.zeros(9, complex)
        for i in range(n0):
            q = L@r.reshape(3, 3); z = np.conj(np.trace(q))*q; X = E@X + Em@((z - z.conj().T)/2j).reshape(-1)*T/n0; r = E@r      # alpha B = (conj(l) L rho)_antiherm / i, midpoint rule
        mx = max(mx, np.abs(np.linalg.eigvals(X.reshape(3, 3))).sum()/np.sqrt(qfi_long(H, L, r0, T)[0]))
    check(6, "Lemma 6.3 on 12 random instances: |Xi|_1/sqrt(QFI) is below 1/4", mx < .25, f"largest {mx:.4f}")
    # Corollary 0.3 against the full formula on random instances
    mn = np.inf
    for _ in range(25):
        d = 3; L = rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3)); L /= np.linalg.norm(L, 2); H = rherm(3, 2.); T = rng.uniform(1, 8); q = np.linalg.qr(rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3)))[0]
        S = liou(H, L); lv = L.T.reshape(-1); A = np.zeros((82, 82), complex); A[:81, :81] = np.kron(S, np.eye(9)) + np.kron(np.eye(9), S.conj()); A[81, :81] = np.kron(lv, lv.conj())
        a, b = q[:, 0], q[:, 1]; J = (expm(A*T)@np.append(np.kron(np.outer(a, a.conj()).reshape(-1), np.outer(b, b.conj()).reshape(-1).conj()), 0))[-1].imag
        best = max(qfi_long(H, L, np.outer(p, p.conj()), T)[0] for p in ((a + np.exp(1j*t)*b)/2**.5 for t in np.linspace(0, 2*np.pi, 12, endpoint=False))); mn = min(mn, best/(8*J*J))
    check(6, "Corollary 0.3 on 25 random instances", mn >= 1, f"smallest QFI/(8 J^2) = {mn:.2f}")

if __name__ == "__main__":
    t0 = time.time()
    names = {1: "rank one: QFI <= 8(9+8 sqrt2) n for every drive [tests on instances, proof in proof.md]", 2: "T^2 growth if and only if (N), otherwise at most T^(2-eta) [tests of the lemmas, proof in proof.md]",
             3: "T^(2-1/k) growth without (N) [exact algebra for k=2..5, numerics for k=2]", 4: "linear classes and transfer to projected states [tests on instances, proof in proof.md]",
             5: "at most three levels: superlinear only with (N) [exact eigenlines, searches consistent with it, proof in proof.md]",
             6: "one dark level, generic radiating block on n>=3 levels: exponent 2-2/(n-1) up to a logarithm, also with projection [exact algebra for n=4,5, numerics, proof in proof.md]"}
    want = [int(a) for a in sys.argv[1:]] or list(names)           # optional: run only some claims, e.g. verify.py 3 6
    for n, f in ((1, claim1), (2, claim2), (3, claim3), (4, claim4), (5, claim5), (6, claim6)):
        if n not in want: continue
        try:
            f()
            if n == 2: claim2b()
        except Exception as ex: check(n, "exception", False, repr(ex))
        print(f"CLAIM {n}: {'PASS' if all(OK[n]) else 'FAIL'}  {names[n]}   ({time.time()-t0:.0f} s)", flush=True)
    sys.exit(0 if all(all(v) for v in OK.values()) and len(OK) == len(want) else 1)
