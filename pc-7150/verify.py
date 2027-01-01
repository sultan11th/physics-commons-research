#!/usr/bin/env python3
"""Checks for the smooth counterexamples on Boothby-Wang manifolds under (H2).
Run: python3 -I verify.py   (needs numpy and sympy, about one minute)

What is exact here: claim 1 (polynomial identities, sympy) and the inequalities of claim 2 (rational
arithmetic, pi enclosed in rationals). What is numerical: orbits of a Reeb field that is computed straight from
alpha and d(alpha) by automatic differentiation and a linear solve, without the formulas of proof.md.
The theorems themselves rest on the written proof in proof.md. Every CLAIM line says what was tested."""
import sys, itertools
from fractions import Fraction as Fr
import numpy as np
import sympy as sp

OK = {}
def claim(n, ok, text):
    OK[n] = bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)
def info(*a): print("   ", *a, flush=True)

PI_LO, PI_HI = Fr(314159265, 10**8), Fr(314159266, 10**8)
B = Fr(11)                     # upper bound for |b'|, proved in proof.md, Lemma 1

# ---------------------------------------------------------------- claim 1: exact identities
def identities(n):
    x = sp.symbols('x1:%d' % (n+1), real=True); y = sp.symbols('y1:%d' % (n+1), real=True)
    th = sp.Symbol('theta', real=True)
    q = [v for p in zip(x, y) for v in p] + [th]
    K = sp.Function('K')(*q)
    beta = [e for j in range(n) for e in (-y[j]/2, x[j]/2)] + [sp.Integer(1)]
    al = [c/K for c in beta]
    Kt = sp.diff(K, th); R = []; thdot = K
    for j in range(n):
        ex = sp.diff(K, x[j]) + y[j]/2*Kt; ey = sp.diff(K, y[j]) - x[j]/2*Kt
        R += [-ey, ex]
        thdot -= (x[j]*sp.diff(K, x[j]) + y[j]*sp.diff(K, y[j]))/2
    R.append(thdot)
    bad = [sp.simplify(sum(a*r for a, r in zip(al, R)) - 1)]
    for i in range(len(q)):
        bad.append(sp.simplify(sum((sp.diff(al[i], q[k]) - sp.diff(al[k], q[i]))*R[k] for k in range(len(q)))))
    for j in range(n):
        X, Y, a, c = x[j], y[j], R[2*j], R[2*j+1]
        bad.append(sp.simplify(X*c - Y*a - (X*sp.diff(K, X) + Y*sp.diff(K, Y))))
        bad.append(sp.simplify(Y*a + X*c - (X*sp.diff(K, X) - Y*sp.diff(K, Y) + X*Y*Kt)))
    return all(v == 0 for v in bad), len(bad)

def claim1():
    r = [identities(n) for n in (1, 2, 3)]
    # resonant plane in the turning frame: z = exp(i pi s tau) u, u' = i c conj(u)
    t, c = sp.symbols('tau c', real=True); good = True
    for s in (1, -1):
        rot = lambda w: sp.Matrix([[sp.cos(w), -sp.sin(w)], [sp.sin(w), sp.cos(w)]])
        M = rot(sp.pi*s*t)*sp.Matrix([[sp.cosh(c*t), sp.sinh(c*t)], [sp.sinh(c*t), sp.cosh(c*t)]])
        J = sp.Matrix([[0, -1], [1, 0]])
        co, si = sp.cos(2*sp.pi*s*t), sp.sin(2*sp.pi*s*t)
        # Hessian of pi s |z|^2/2 + (c/2) Re(exp(-2 pi i s tau) z^2)
        A = sp.pi*s*sp.eye(2) + c*sp.Matrix([[co, si], [si, -co]])
        good &= all(sp.simplify(sp.expand(v.rewrite(sp.exp))) == 0 for v in sp.diff(M, t) - J*A*M)
        P = M.subs(t, 1)
        good &= sp.simplify(P.trace() + 2*sp.cosh(c)) == 0 and sp.simplify(P.det()) == 1
    claim(1, all(a for a, _ in r) and good,
          "exact identities: Reeb field of beta/K for an arbitrary function K, n=1,2,3 (%s expressions vanish), "
          "angular speed and saddle identities, doubled return map has trace -2cosh(c)" % "+".join(str(m) for _, m in r))

# ---------------------------------------------------------------- parameters
def params(n, h0=Fr(1, 10), rho=Fr(1, 200)):
    eps = min(Fr(1, 200), Fr(1, 100)/(h0 + 9*rho + 1))
    delta = min(rho/2, Fr(1, 800*n), eps*rho/(8*n*B))
    eta = eps/(4*(2 + 2*B + 2*PI_HI*rho))
    return dict(n=n, h0=h0, rho=rho, eps=eps, delta=delta, eta=eta)

def tube_bounds(p, sigma, k0):
    """Rational enclosure of every quantity of the tube lemma. sigma = sum of the signs, k0 = K_0(p)."""
    n, rho, eps, de, eta, h0 = (p[k] for k in ('n', 'rho', 'eps', 'delta', 'eta', 'h0'))
    # m = integral of b lies in [1/4, 1]. g = (pi k0 - eps)/(1 + pi delta m sigma)
    dens = [1 + a*de*m*sigma for a in (PI_LO, PI_HI) for m in (Fr(1, 4), Fr(1))]
    glo, ghi = (PI_LO*k0 - eps)/max(dens), (PI_HI*k0 - eps)/min(dens)
    err_w = ghi*n*de*B/rho                  # cross terms of the cut-offs, upper bound
    err_q = eta*(2 + 2*B)                   # resonant term, upper bound
    lo = eps - err_w - err_q; hi = eps + ghi + err_w + err_q
    devD = eps*h0 + 2*ghi*n*de + 2*rho*eta + 4*rho*(eps + err_w + err_q)
    sad = eps - err_w - 2*B*eta - 2*PI_HI*eta*rho
    return dict(glo=glo, ghi=ghi, lo=lo/(1+devD), hi=hi/(1-devD), devD=devD, sad=sad, err_w=err_w, err_q=err_q)

# ---------------------------------------------------------------- automatic differentiation (batched)
class AD:
    __slots__ = ('v', 'g')
    def __init__(s, v, g): s.v, s.g = v, g
    def _c(s, o): return o if isinstance(o, AD) else AD(np.zeros_like(s.v) + o, np.zeros_like(s.g))
    def __add__(s, o): o = s._c(o); return AD(s.v+o.v, s.g+o.g)
    __radd__ = __add__
    def __neg__(s): return AD(-s.v, -s.g)
    def __sub__(s, o): return s + (-s._c(o))
    def __rsub__(s, o): return s._c(o) + (-s)
    def __mul__(s, o): o = s._c(o); return AD(s.v*o.v, s.g*o.v[:, None] + o.g*s.v[:, None])
    __rmul__ = __mul__
    def fn(s, f, d): return AD(f, d[:, None]*s.g)
    def inv(s): return s.fn(1/s.v, -1/s.v**2)
def cosA(a): return a.fn(np.cos(a.v), -np.sin(a.v))
def sinA(a): return a.fn(np.sin(a.v), np.cos(a.v))

def b_val(s):
    """b and b' as floats. b = 1 on [0,1/4], 0 on [1,inf)."""
    u = (np.asarray(s, float) - .25)/.75
    f = np.where(u <= 0, 1., 0.); d = np.zeros_like(u); k = (u > 2e-3) & (u < 1-2e-3); w = u[k]
    h = np.clip(1/(1-w) - 1/w, -700, 700); S = 1/(1+np.exp(h)); f[k] = S
    d[k] = -(1/(1-w)**2 + 1/w**2)*S*(1-S)/.75
    f[(u > 0) & (u <= 2e-3)] = 1.
    return f, d
_gx, _gw = np.polynomial.legendre.leggauss(60)
def tail(s):
    """int_s^inf b."""
    s = np.maximum(np.asarray(s, float), 0.); a = np.clip(s, .25, 1.)
    t = a[:, None] + (1-a)[:, None]*(_gx+1)/2
    return np.maximum(.25-s, 0) + ((1-a)/2)*(b_val(t)[0] @ _gw)
M_B = float(tail(np.array([0.]))[0])
def bA(a): f, d = b_val(a.v); return a.fn(f, d)
def GA(I, de): return I.fn(-de*tail(I.v/de), b_val(I.v/de)[0])     # G_delta, derivative b(I/delta)

def reeb(alpha_fn, q):
    """Reeb field from alpha only. alpha_fn maps a list of AD variables to the list of components of alpha."""
    N, d = q.shape
    V = [AD(q[:, i], np.tile(np.eye(d)[i], (N, 1))) for i in range(d)]
    al = alpha_fn(V)
    a = np.stack([c.v for c in al], 1); D = np.stack([c.g for c in al], 1)        # D[i,j] = d_j alpha_i
    dal = np.transpose(D, (0, 2, 1)) - D                                          # (d alpha)_ij = d_i a_j - d_j a_i
    # alpha(R) = 1 and i_R d alpha = 0. The matrix dal + a a^T is invertible and sends R to a.
    return np.linalg.solve(dal + a[:, :, None]*a[:, None, :], a[:, :, None])[:, :, 0]

def tube_alpha(p, typ, k0, mode='normal', etaf=1.0):
    """typ: list with +1, -1 (elliptic plane with sign) or 0 (saddle plane)."""
    n = len(typ); eps, de, rho, eta = (float(p[k]) for k in ('eps', 'delta', 'rho', 'eta')); eta *= etaf
    sig = sum(typ); rot = np.pi*(2.4 if mode == 'fast' else 1.0)
    g = (rot*k0 - eps)/(1 + rot*de*M_B*sig); harm = 2 if mode == 'Z2' else 1
    def al(V):
        z = [(V[2*j], V[2*j+1]) for j in range(n)]; th = V[-1]
        I = [(x*x + y*y)*.5 for x, y in z]; tot = sum(I[1:], I[0])
        K = k0 + 0.*th
        for j, t in enumerate(typ):
            if t == 0: K = K + .5*eps*(z[j][0]*z[j][0] - z[j][1]*z[j][1]); continue
            K = K + t*eps*I[j]
            G = GA(I[j], de)
            if n > 1: G = G*bA((tot - I[j])*(1/rho))
            K = K + t*g*G
            x, y = z[j]; c, s = cosA(2*np.pi*harm*t*th), sinA(2*np.pi*harm*t*th)
            K = K + eta*bA(tot*(1/rho))*(c*(x*x - y*y) + s*(2.*x*y))
        iK = K.inv()
        return [e for x, y in z for e in (-.5*y*iK, .5*x*iK)] + [iK]
    kap = k0 - g*de*M_B*sig
    return al, kap

def flow(al, q0, steps=48, turns=1):
    """RK4 with theta as time. Returns the end point, accumulated plane angles and min of d(theta)/dt."""
    q = q0.copy(); n = (q.shape[1]-1)//2; ang = np.zeros((len(q), n)); h = 1./steps; dmin = np.inf; dmax = 0.
    def f(u):
        nonlocal dmin, dmax
        R = reeb(al, u); dmin = min(dmin, R[:, -1].min()); dmax = max(dmax, R[:, -1].max()); return R/R[:, -1:]
    for _ in range(steps*turns):
        k1 = f(q); k2 = f(q+h/2*k1); k3 = f(q+h/2*k2); k4 = f(q+h*k3); new = q + h/6*(k1+2*k2+2*k3+k4)
        z0 = q[:, :-1:2] + 1j*q[:, 1::2]; z1 = new[:, :-1:2] + 1j*new[:, 1::2]
        with np.errstate(all='ignore'): ang += np.where(abs(z0) > 0, np.angle(z1/np.where(z0 == 0, 1, z0)), 0)
        q = new
    return q, ang, dmin, dmax

def claim2(rng):
    exact = True; lo = hi = None; dv = Fr(0); sd = None
    for n in range(1, 9):
        p = params(n)
        for sigma in range(-n, n+1):
            for k0 in (1 - p['eps']*p['h0'], Fr(1), 1 + p['eps']*p['h0']):
                t = tube_bounds(p, sigma, k0)
                exact &= t['ghi'] <= 4 and t['err_w'] <= p['eps']/2 and t['err_q'] <= p['eps']/4 and t['devD'] <= Fr(1, 50)
                exact &= t['lo'] >= p['eps']/5 and t['hi'] <= Fr(17, 5) and t['hi'] < 2*PI_LO and t['sad'] >= p['eps']/4
                lo = min(lo or 9, t['lo']/p['eps']); hi = max(hi or 0, t['hi']); dv = max(dv, t['devD'])
                sd = min(sd or 9, t['sad']/p['eps'])
    info("rational bounds, n=1..8: angle per fibre turn in [%.3f eps, %.3f], |theta'-1| <= %.4f, saddle rate >= %.3f eps (tested: [eps/5, 3.4], 1/50, eps/4)"
         % (float(lo)-5e-4, float(hi)+5e-4, float(dv)+5e-5, float(sd)-5e-4))
    num = True; cnt = 0; amin, amax = 9, 0
    pats = [(1,), (-1,), (1, 1), (1, -1), (-1, -1), (0, 1), (0, -1), (1, 1, -1), (0, 1, 1), (0, 0, -1), (-1, -1, -1)]
    for typ in pats:
        n = len(typ); p = params(n); de, rho, eps = float(p['delta']), float(p['rho']), float(p['eps'])
        k0 = 1 + eps*.1*rng.uniform(-1, 1); al, _ = tube_alpha(p, typ, k0)
        m = 160; I = np.exp(rng.uniform(np.log(1e-3*de), np.log(1.2*rho), (m, n)))
        I[:40] = de*rng.uniform(0, 1.3, (40, n)); I[rng.random((m, n)) < .25] = 0
        I[I.sum(1) == 0] = de/3; ph = rng.uniform(0, 2*np.pi, (m, n)); r = np.sqrt(2*I)
        q0 = np.zeros((m, 2*n+1)); q0[:, :-1:2] = r*np.cos(ph); q0[:, 1:-1:2] = r*np.sin(ph)
        q, ang, dmin, dmax = flow(al, q0); num &= dmin > .97 and dmax < 1.03
        for j, t in enumerate(typ):
            k = I[:, j] > 0
            if t:
                a = t*ang[k, j]; num &= a.min() > eps/5 and a.max() < 3.4; amin = min(amin, a.min()/eps); amax = max(amax, a.max())
            else:
                inc = (q[k, 2*j]*q[k, 2*j+1] - q0[k, 2*j]*q0[k, 2*j+1])/(2*I[k, j]); num &= inc.min() > .2*eps
            num &= np.abs(q[~k, 2*j:2*j+2]).max(initial=0) == 0
        cnt += m
    info("numerical orbits over one fibre turn: %d starts, %d sign patterns, observed angle in [%.3f eps, %.3f]" % (cnt, len(pats), amin, amax))
    s = np.linspace(0, 1.1, 200001); num &= np.abs(b_val(s)[1]).max() < 11
    # negative control: centre turned by more than 2 pi. Then a circle of fixed points appears.
    p = params(1); de = float(p['delta']); al, _ = tube_alpha(p, (1,), 1., 'fast', 0.)
    rr = np.sqrt(2*de*np.linspace(.02, 1, 200)); q0 = np.stack([rr, 0*rr, 0*rr], 1)
    a = flow(al, q0)[1][:, 0]; neg = a.max() > 2*np.pi > a.min()
    info("negative control (centre turned by 2.4 pi): extra closed orbits found =", bool(neg))
    claim(2, exact and num and neg, "tube lemma: all inequalities hold in rational arithmetic for n=1..8 with explicit parameters, "
          "numerical orbits agree, the control with too much rotation fails as it must")

# ---------------------------------------------------------------- claim 3: multipliers and index
def centre(typ, mode='normal', etaf=1.0, k0=1.0003):
    """Return map derivative and index at the centre. Both come from the numerical Reeb field only."""
    n = len(typ); p = params(n); al, kap = tube_alpha(p, typ, k0, mode, etaf); h = 1e-3*np.sqrt(float(p['delta'])); d = 2*n
    q0 = np.zeros((2*d, d+1)); q0[range(d), range(d)] = h; q0[range(d, 2*d), range(d)] = -h
    q = flow(al, q0, 200)[0]; P = ((q[:d] - q[d:])/(2*h))[:, :d].T
    J = np.kron(np.eye(n), np.array([[0., -1.], [1., 0.]])); Nf, Nt = 3, 24
    L = np.zeros(((2*Nf+1)*d,)*2, complex)
    for t in np.arange(Nt)/Nt:
        w = q0.copy(); w[:, -1] = t; R = reeb(al, w); DX = ((R[:d] - R[d:])/(2*h))[:, :d].T/kap
        A = -J @ DX; A = (A + A.T)/2
        e = np.exp(2j*np.pi*t*np.arange(-Nf, Nf+1)); L -= np.kron(np.outer(e.conj(), e), A)/Nt
    for a, k in enumerate(range(-Nf, Nf+1)): L[a*d:(a+1)*d, a*d:(a+1)*d] += -J*(2j*np.pi*k)
    ev = np.linalg.eigvalsh(L); gap = np.abs(ev).min(); cz = ((ev < 0).sum() - (ev > 0).sum())/2
    return P, cz, gap, kap, float(p['eta'])*etaf, float(p['eps'])

def claim3():
    ok = True; worst = 0
    for n in (1, 2, 3):
        for typ in itertools.combinations_with_replacement((1, -1, 0), n):
            P, cz, gap, kap, eta, eps = centre(typ); mu = np.sort(np.linalg.eigvals(P).real)
            want = np.sort([v for t in typ for v in ((-np.exp(2*eta/kap), -np.exp(-2*eta/kap)) if t else (np.exp(eps/kap), np.exp(-eps/kap)))])
            # double eigenvalues lose half of the digits, so compare characteristic polynomials and the modulus
            worst = max(worst, np.abs(np.poly(P) - np.poly(want)).max())
            ok &= cz == sum(typ) and abs(cz) <= n and gap > 1e-4
            ok &= np.abs(np.linalg.det(P) - 1) < 1e-8
            if n == 1: ok &= abs(mu[0]*mu[1]-1) < 1e-8 and min(abs(abs(mu)-1)) > 5e-5
    ok &= worst < 1e-7
    info("19 sign patterns: index = sum of signs, characteristic polynomial error <= %.1e" % worst)
    unit = lambda P: bool(np.abs(np.abs(np.linalg.eigvals(P)) - 1).max() < 1e-6)
    c0 = unit(centre((1,), etaf=0.)[0]); P2 = centre((1,), mode='Z2')[0]; c2 = abs(np.trace(P2)) <= 2 + 1e-9
    c1 = np.trace(centre((1,))[0]) < -2 - 5e-9
    info("n=1 centre is hyperbolic:", bool(c1), "| controls: without resonant term elliptic:", c0, "| with a Z_2-invariant term elliptic:", bool(c2))
    claim(3, ok and c0 and c1 and c2, "return map at each centre has multipliers -exp(+-2 eta/kappa) in elliptic planes and exp(+-eps/kappa) in "
          "saddle planes, index in [-n,n] by a spectral count, both controls (eta=0, symmetric term) come out elliptic")

# ---------------------------------------------------------------- claim 4: bounded primitive
def claim4():
    ok = True
    for n in range(1, 13):
        for k in range(2*n+1):
            s = min(k, 2*n-k); e = n - s; sign = 1 if k <= n else -1
            ok &= s + (2*e if sign < 0 else 0) == k and e >= 0 and (s > 0 or k in (0, 2*n)) and abs(sign*e) <= n and sign*e == n-k
    x, y = sp.symbols('x y', positive=True)
    ok &= sp.simplify(sp.diff(0, x) - sp.diff(1/y, y) - 1/y**2) == 0            # d(dx/y) = dx^dy/y^2
    ok &= sp.simplify(sp.sqrt(y**2*(1/y)**2)) == 1                              # |dx/y| = 1
    # T <= 2 from 1 >= (3/4) T - C mu T with C mu <= 1/4
    ok &= 1/(Fr(3, 4) - Fr(1, 4)) == 2
    claim(4, ok, "finite checks only, not a machine proof of Theorem 1 (bounded primitive, all orbits hyperbolic, proved in proof.md): normal forms of all Morse "
          "indices for n<=12 (index of the fibre orbit = n-k), bounded primitive of the hyperbolic area form, the constant in T<=2")

# ---------------------------------------------------------------- claim 5: torus, global simulation
def h_torus(x, y):
    """(cos 2 pi x + cos 2 pi y)/(4 pi^2), replaced near its two extrema by const -+ I. AD input, centred representatives."""
    w = 4*np.pi**2; h = (cosA(2*np.pi*x) + cosA(2*np.pi*y))*(1/w); rho = .005
    for c, s in ((0., -1.), (.5, 1.)):
        X, Y = x - c, y - c; I = (X*X + Y*Y)*.5
        h = h + bA(I*(1/(8*rho)))*((-s*2/w + s*I) - h)   # equals const + s I for I <= 2 rho
    return h

def torus_alpha(p):
    eps, de, rho, eta = (float(p[k]) for k in ('eps', 'delta', 'rho', 'eta'))
    def al(V):
        x, y, th = V; K = 1 + eps*h_torus(x, y)
        for c, s in ((0., -1), (.5, 1)):
            k0 = 1 - s*eps*2/(4*np.pi**2); g = (np.pi*k0 - eps)/(1 + np.pi*de*M_B*s)
            X, Y = x - c, y - c; I = (X*X + Y*Y)*.5; tl = th + .5*X*Y + c*Y        # dth + x dy = dtl + (X dY - Y dX)/2
            K = K + s*g*GA(I, de) + eta*bA(I*(1/rho))*(cosA(2*np.pi*s*tl)*(X*X-Y*Y) + sinA(2*np.pi*s*tl)*(2.*X*Y))
        iK = K.inv(); return [0.*iK, x*iK, iK]                                    # alpha = (dth + x dy)/K
    return al

def claim5(rng):
    p = params(1); eps, de = float(p['eps']), float(p['delta']); al = torus_alpha(p)
    crit = np.array([(0, 0), (.5, .5), (0, .5), (.5, 0)])
    g = (np.arange(60)+.37)/60 - .25; X, Y = np.meshgrid(g, g); pts = [np.stack([X.ravel(), Y.ravel()], 1)]
    for c in crit:
        r = np.sqrt(2*de)*np.exp(rng.uniform(-4, np.log(.15/np.sqrt(2*de)), 250)); a = rng.uniform(0, 2*np.pi, 250)
        pts.append(c + np.stack([r*np.cos(a), r*np.sin(a)], 1))
    z = np.concatenate(pts); q0 = np.concatenate([z, rng.uniform(0, 1, (len(z), 1))], 1)
    q = flow(al, q0, 40)[0]; dist = np.min(np.linalg.norm(z[:, None] - crit[None], axis=2), 1)
    ratio = (np.linalg.norm(q[:, :2] - z, axis=1)/dist).min()
    info("M over T^2, %d starts: displacement over one turn / distance to the critical points >= %.2f eps" % (len(z), ratio/eps - .005))
    ok = ratio > .2*eps
    # long orbits on invariant level curves: action K T - A must exceed 1
    m = 40; s = np.linspace(.03, .47, m); z0 = np.concatenate([np.stack([s, s*0], 1), np.stack([.5+s, .5+0*s], 1)])
    def vf(u):
        V = [AD(u[:, i], np.tile(np.eye(2)[i], (len(u), 1))) for i in (0, 1)]; h = h_torus(*V); return np.stack([-h.g[:, 1], h.g[:, 0]], 1), h.v
    z0 = z0[np.abs(vf(z0)[1]) > 2e-3]; u = z0.copy(); c0 = np.repeat([[0., 0.], [.5, .5]], [(z0[:, 0] < .5).sum(), (z0[:, 0] >= .5).sum()], 0)
    ang = np.zeros(len(u)); area = np.zeros(len(u)); per = np.full(len(u), np.nan); ar = per.copy(); dt = .02
    for i in range(3000):
        k1 = vf(u)[0]; k2 = vf(u+dt/2*k1)[0]; k3 = vf(u+dt/2*k2)[0]; k4 = vf(u+dt*k3)[0]; nu = u + dt/6*(k1+2*k2+2*k3+k4)
        a, c = u - c0, nu - c0; cr = a[:, 0]*c[:, 1] - a[:, 1]*c[:, 0]; da = np.arctan2(cr, (a*c).sum(1))
        hit = np.isnan(per) & (np.abs(ang+da) >= 2*np.pi); fr = (2*np.pi-np.abs(ang[hit]))/np.abs(da[hit])
        per[hit] = (i+fr)*dt; ar[hit] = np.abs(area[hit]+fr*cr[hit]/2); ang += da; area += cr/2; u = nu
    done = ~np.isnan(per); act = (1-.06*eps)*per/eps - ar
    info("level curves: %d of %d closed, areas in [%.3f, %.3f], least period %.2f/eps, least action %.0f (must exceed 1)"
         % (done.sum(), len(per), ar.min(), ar.max(), per.min()-.005, act.min()-1))
    ok &= done.all() and act.min() > 100 and ar.max() < 1
    claim(5, ok, "numerical checks only, not a machine proof of Theorem 2 (linear tori, no elliptic orbit, proved in proof.md): a global simulation over T^2 finds no further "
          "orbit in the fibre class, long level orbits have action far above 1")

if __name__ == "__main__":
    rng = np.random.default_rng(7150)
    claim1(); claim2(rng); claim3(); claim4(); claim5(rng)
    good = len(OK) == 5 and all(OK.values())
    print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED"); sys.exit(0 if good else 1)
