#!/usr/bin/env python3
"""Checker for the six claims in README.md. Run: python3 -I verify.py (about one minute, one core).
Exact parts use Fractions. A complex n x n matrix is stored as the real 2n x 2n matrix [[Re,-Im],[Im,Re]],
so that the transpose is the adjoint. Units: R = gamma(2 n_T+1) = 1, eps = k/R = w^2, zeta = 1/(2 n_T+1)."""
import sys, random, math
from fractions import Fraction as Fr
import numpy as np
import sympy as sp

RESULTS = {}
def report(n, ok, text):
    RESULTS[n] = bool(ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)
def note(ok, text):
    print(f"   {'ok ' if ok else 'BAD'} {text}", flush=True); return bool(ok)

# ---------- exact complex matrices ----------
F0, F1 = Fr(0), Fr(1)
def cm(re, im=None):
    re = np.array(re, dtype=object); im = re*0 if im is None else np.array(im, dtype=object)
    M = np.block([[re, -im], [im, re]]); return np.vectorize(Fr, otypes=[object])(M)
def parts(M): n = len(M)//2; return M[:n, :n], M[n:, :n]
def dg(M): return M.T
def kr(P, Q):
    a, b = parts(P); c, d = parts(Q); return cm(np.kron(a, c)-np.kron(b, d), np.kron(a, d)+np.kron(b, c))
def cid(n): return cm([[F1 if i == j else F0 for j in range(n)] for i in range(n)])
def sc(re, im, M): a, b = parts(M); return cm(re*a-im*b, re*b+im*a)      # (re + i im) M
def tr(M): a, b = parts(M); return sum(a.diagonal()), sum(b.diagonal())
def zero(M): return all(x == 0 for x in M.reshape(-1))
I2 = cid(2); X = cm([[0, 1], [1, 0]]); Y = cm([[0, 0], [0, 0]], [[0, -1], [1, 0]]); Z = cm([[1, 0], [0, -1]])
SM = cm([[0, 0], [1, 0]]); SIG = [X, Y, Z]
rnd = random.Random(3841)
def rf(s=6): return Fr(rnd.randint(-s*4, s*4), rnd.randint(3, 9))
def rherm(n, s=6):
    re = [[F0]*n for _ in range(n)]; im = [[F0]*n for _ in range(n)]
    for i in range(n):
        re[i][i] = rf(s)
        for j in range(i):
            re[i][j] = re[j][i] = rf(s); v = rf(s); im[i][j] = v; im[j][i] = -v
    return cm(re, im)
def rangle():
    t = rf(2); return (1-t*t)/(1+t*t), 2*t/(1+t*t)                       # exact (cos, sin)
def cross(a, b): return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
def dot(a, b): return sum(x*y for x, y in zip(a, b))
def vs(a): return a[0]*X+a[1]*Y+a[2]*Z
def cascade_H(L):                                                         # sum_{j>i} (L_j^+ L_i - h.c.)/(2i)
    H = 0*L[0]
    for j in range(len(L)):
        for i in range(j):
            H = H+sc(F0, Fr(-1, 2), dg(L[j]).dot(L[i])-dg(L[i]).dot(L[j]))
    return H
def lind(H, J, r):
    out = sc(F0, F1, r.dot(H)-H.dot(r))
    for g, j in J:
        q = dg(j).dot(j); out = out+g*(j.dot(r).dot(dg(j))-(q.dot(r)+r.dot(q))/2)
    return out
def instance(n):
    d = dict(n=n, w=Fr(rnd.randint(1, 9), 10), ze=Fr(rnd.randint(1, 9), 10), a=[rf(1) for _ in range(3)],
             b=[rf(1) for _ in range(3)], h=[rf(3) for _ in range(3)], cq=rherm(n), cp=rherm(n, 40), hc=rherm(n),
             N=rherm(n)+sc(F0, F1, rherm(n)))
    d['c'], d['s'] = rangle(); return d

# ---------- CLAIM 1 ----------
def claim1():
    ok = True; bad = True
    for t in range(12):
        n = 2+t % 2; d = instance(n); w = d['w']; e = w*w; c, s = d['c'], d['s']; In = cid(n)
        A = kr(vs(d['a']), In); B = kr(vs(d['b']), In); Cq = kr(I2, d['cq']); Cp = kr(I2, d['cp'])
        L = [w*sc(c, s, A), w*(Cp+sc(F0, F1, Cq)), w*B]
        H = kr(vs(d['h']), In)+kr(I2, d['hc'])+cascade_H(L)
        J = [(F1, L[0]+L[1]+L[2]), ((1+d['ze'])/2, kr(SM, In)), ((1-d['ze'])/2, kr(SM.T, In)), (F1, kr(I2, d['N']))]
        G = rherm(2*n)+sc(F0, F1, rherm(2*n)); r = G.dot(dg(G)); r = r/tr(r)[0]
        dr = lind(H, J, r)
        S = [tr(kr(x, In).dot(r))[0] for x in SIG]; dS = [tr(kr(x, In).dot(dr))[0] for x in SIG]
        q = [tr(kr(x, d['cq']).dot(r))[0] for x in SIG]; a, b = d['a'], d['b']
        axb, bxq, hxs = cross(a, b), cross(b, q), cross(d['h'], S)
        def rhs(sign):
            out = []
            for i in range(3):
                th = -S[i]/2 if i < 2 else -(S[2]+d['ze'])
                loop = 2*e*(a[i]*dot(a, S)-dot(a, a)*S[i]+b[i]*dot(b, S)-dot(b, b)*S[i])
                loop += 4*e*c*(a[i]*dot(b, S)-dot(a, b)*S[i])-4*e*s*axb[i]+sign*4*e*bxq[i]
                out.append(th+2*hxs[i]+loop)
            return out
        ok &= rhs(1) == dS; bad &= rhs(-1) != dS
        # trace parts: contacts A+a0, B+b0, C_q+c0 only add a Hamiltonian G_S + G_C
        a0, b0, c0 = rf(2), rf(2), rf(2); Id = cid(2*n)
        cst = [w*a0*sc(c, s, Id), w*c0*sc(F0, F1, Id), w*b0*Id]
        L2 = [x+y for x, y in zip(L, cst)]
        J2 = [(F1, L2[0]+L2[1]+L2[2])]+J[1:]
        H2 = kr(vs(d['h']), In)+kr(I2, d['hc'])+cascade_H(L2)
        im = lambda M: sc(F0, Fr(-1, 2), M-dg(M))                         # (M - M^+)/(2i)
        extra = -1*im(dg(cst[0]+cst[1]+cst[2]).dot(L[0]+L[1]+L[2]))       # D[L+c] = D[L] - i[(i/2)(c* L - c L^+), .]
        for j in range(3):
            for i in range(j): extra = extra+im(dg(cst[j]).dot(L[i]))+im(dg(L[j]).dot(cst[i]))
        ok &= zero(lind(H2, J2, r)-lind(H+extra, J, r))
        # extra is a sum of a term on S and a term on C
        re, imx = parts(extra)
        T = lambda U: np.array([[sum(U[i*n+k, j*n+k] for k in range(n))/Fr(n) for j in range(2)] for i in range(2)], dtype=object)
        V = lambda U: np.array([[sum(U[k*n+i, k*n+j] for k in range(2))/Fr(2) for j in range(n)] for i in range(n)], dtype=object)
        full = kr(cm(T(re), T(imx)), In)+kr(I2, cm(V(re), V(imx)))-tr(extra)[0]/Fr(2*n)*Id
        ok &= zero(full-extra)
    ok = note(ok, "12 random rational instances (auxiliary dimension 2 and 3, large C'), equality is exact, trace parts included")
    bad = note(bad, "negative control: the opposite sign of the feedback term fails in all instances")
    report(1, ok and bad, "exact reduced equation of S, free of C', and trace parts only add local Hamiltonians")

# ---------- CLAIM 2 ----------
def claim2():
    ok = True; bad = True
    for t in range(12):
        n = 2+t % 2; d = instance(n); w = d['w']; e = w*w; c, s = d['c'], d['s']; In = cid(n)
        A = kr(vs(d['a']), In); B = kr(vs(d['b']), In); Cq = kr(I2, d['cq']); Cp = kr(I2, d['cp'])
        L = [w*sc(c, s, A), w*(Cp+sc(F0, F1, Cq)), w*B]; Lt = L[0]+L[1]+L[2]
        drift = -sc(F0, F1, cascade_H(L))-dg(Lt).dot(Lt)/2
        ell = w*(sc(c, s, A)+B+sc(F0, F1, Cq))
        K = e*(-c*A.dot(Cq)+c*kr(vs(cross(d['b'], d['a'])), In)+B.dot(Cq))
        def other(sg):
            HC = -sg*e/2*(Cp.dot(Cq)+Cq.dot(Cp))
            return -e/2*Cp.dot(Cp)-w*Cp.dot(ell)-sc(F0, F1, K+HC)-dg(ell).dot(ell)/2
        D = drift-other(1); x, y = tr(D); D = D-sc(x/(2*n), y/(2*n), cid(2*n))
        ok &= zero(D) and x == 0
        D = drift-other(-1); x, y = tr(D); D = D-sc(x/(2*n), y/(2*n), cid(2*n)); bad &= not zero(D)
    ok = note(ok, "drift identity exact on 12 random rational instances (up to an imaginary constant)")
    bad = note(bad, "negative control: the opposite sign of the induced auxiliary Hamiltonian fails")
    report(2, ok and bad, "the unconstrained C' is removed by a record-dependent unitary on the auxiliary")

# ---------- CLAIM 3 ----------
def claim3():
    ax, ay, az, bx, by, C, S, z = sp.symbols('ax ay az bx by C S zeta', real=True)
    al2, be2 = ax**2+ay**2, bx**2+by**2; ab = ax*bx+ay*by; cr = ax*by-ay*bx
    Q = z*(al2+be2)/2+z*C*ab-S*cr+1-z
    cx = S*ax-z*C*ay-z*by; cy = S*ay+z*C*ax+z*bx
    red = lambda ex: sp.expand(sp.expand(ex).subs(C**2, 1-S**2))
    ok = note(red(cx**2+cy**2-((1-z)**2+2*z*Q-(1-z**2)*(1-al2*S**2))) == 0, "identity |c_perp|^2 = (1-zeta)^2+2 zeta Q-(1-zeta^2)(1-|a_perp|^2 sin^2 Theta)")
    ok &= note(sp.expand(ab**2+cr**2-al2*be2) == 0, "Lagrange identity used for Q >= 0")
    rng = np.random.default_rng(5); N = 400000
    v = rng.normal(size=(2, N, 3)); v /= np.linalg.norm(v, axis=2)[:, :, None]; v *= (rng.random((2, N))**.2)[:, :, None]
    v[:, :N//2, 2] *= .05; T = rng.uniform(0, 2*np.pi, N); zz = rng.random(N)
    f = sp.lambdify((ax, ay, bx, by, C, S, z), [Q, cx, cy], 'numpy')
    q, x, y = f(v[0, :, 0], v[0, :, 1], v[1, :, 0], v[1, :, 1], np.cos(T), np.sin(T), zz)
    cz = (1-zz**2)*np.sin(T)*v[0, :, 2]; m = (x*x+y*y+cz*cz-(1-zz)**2-2*zz*q).max()
    ok &= note(q.min() >= -1e-12 and m <= 1e-12, f"{N} random settings: min Q = {q.min():.2e}, max(|c|^2-bound) = {m:.2e}")
    # first-order response: 2 Re Tr[(v.sigma+v0)(-i)(e^{i Theta}A+B) rho] in exact arithmetic
    good = True
    for t in range(20):
        a, b, v, r = ([rf(1) for _ in range(3)] for _ in range(4)); v0 = rf(1); c, s = rangle()
        lhs = 2*tr((vs(v)+v0*I2).dot(sc(F0, -F1, sc(c, s, vs(a))+vs(b))).dot((I2+vs(r))/2))[0]
        good &= lhs == 2*(s*dot(v, a)+c*dot(cross(v, a), r)+dot(cross(v, b), r)+v0*s*dot(a, r))
    ok &= note(good, "first-order response g(r) of the record, exact on 20 random instances")
    bad = note((x*x+y*y+cz*cz-(1-zz)**2-zz*q).max() > 1e-3, "negative control: the bound with zeta Q instead of 2 zeta Q fails")
    report(3, ok and bad, "Q >= 0 and |c|^2 <= (1-zeta)^2 + 2 zeta Q for all contacts and phases")

# ---------- rational bounds of constants ----------
def atan_inv(n, terms=40):                                               # bracket of arctan(1/n)
    s = F0; lo = hi = None
    for j in range(terms):
        s += Fr((-1)**j, (2*j+1)*n**(2*j+1))
        if j % 2: lo = s
        else: hi = s
    return lo, hi
p5, p239 = atan_inv(5), atan_inv(239)
PI_LO = 4*(4*p5[0]-p239[1]); PI_HI = 4*(4*p5[1]-p239[0])
def sqrt_up(q, D=10**20):
    v = Fr(math.isqrt(q.numerator*D*D//q.denominator)+1, D); assert v*v >= q; return v
def sqrt_dn(q, D=10**20):
    v = Fr(math.isqrt(q.numerator*D*D//q.denominator), D); assert v*v <= q; return v
S2PI = sqrt_up(2/PI_LO)                                                  # >= sqrt(2/pi)
def exp_lo(x, terms=60):                                                 # partial sum, a lower bound for x >= 0
    s = t = F1
    for j in range(1, terms): t = t*x/j; s += t
    return s
LN10 = Fr(2302586, 10**6); assert exp_lo(LN10) >= 10                     # hence ln 10 <= LN10
C_LOG, C_N, C_0 = 516, 49, 142
def lower_a(p, e, L):                                                    # certified lower bound of P_a, L >= ln(1/e)
    n2 = 1/(1-2*p)                                                       # 2 n_T + 1
    assert 2*e*L <= Fr(1, 10**4)
    r = sqrt_up(e); return p-4*p*e-8*S2PI*p*e*r-e*e*(C_LOG*L+C_N*n2+C_0)

# ---------- numerical steady states ----------
s0 = np.eye(2); sX = np.array([[0, 1], [1, 0]], complex); sY = np.array([[0, -1j], [1j, 0]]); sZ = np.diag([1., -1]).astype(complex)
sM = np.array([[0, 0], [1, 0]], complex); K_ = np.kron; ct = lambda M: M.conj().T
def steady(e, z, Cq, Cp, Hc, Ns, M=None, a=(1, 0, 0), b=(0, 1, 0), T=np.pi/2, h=(0, 0, 0), full=False):
    n = len(Cq); I = np.eye(n); w = np.sqrt(e); v = lambda x: x[0]*sX+x[1]*sY+x[2]*sZ
    L = [w*np.exp(1j*T)*K_(v(a), I), K_(s0, Cp+1j*w*Cq), w*K_(v(b), I)]+([K_(s0, M)] if M is not None else [])
    H = K_(v(h), I)+K_(s0, Hc)+sum((ct(L[j])@L[i]-ct(L[i])@L[j])/2j for j in range(len(L)) for i in range(j))
    J = [sum(L), np.sqrt((1+z)/2)*K_(sM, I), np.sqrt((1-z)/2)*K_(sM.T, I)]+[K_(s0, N) for N in Ns]
    D = 2*n; E = np.eye(D); R = -1j*(K_(H, E)-K_(E, H.T))
    for j in J: q = ct(j)@j; R = R+K_(j, j.conj())-.5*(K_(q, E)+K_(E, q.T))
    R[0] = E.reshape(-1); y = np.zeros(D*D, complex); y[0] = 1
    r = np.linalg.solve(R, y).reshape(D, D); return r if full else np.trace(r[:n, :n]).real
def gain(P, e, z): p = (1-z)/2; return (p-4*p*e-P)/(8*p*e**1.5)

# ---------- CLAIM 4 ----------
def claim4():
    ok = True; x = Fr(1, 100); D = Fr  # x bounds sqrt(eps tau)
    r2, r3 = sqrt_dn(Fr(2)), sqrt_dn(Fr(3))
    ok &= note(4*(2+sqrt_up(Fr(2))) <= 14, "|F| <= 14 eps")
    ok &= note(Fr(15, 2)+9/r2+Fr(45, 2)/r3*x <= 14, "|phi2| <= 14 x^2")
    ok &= note(9+28+84*x+196*x*x <= 38, "second-order remainder of q <= 38 x^2")
    ok &= note(2*(3+Fr(15, 2)*x) <= Fr(615, 100) and 2*Fr(615, 100)+14*x <= Fr(25, 2), "distance to a product state <= 12.5 x + 6 e^{-tau/2} + |delta|")
    e0 = Fr(4, 10**6); L0 = Fr(1243, 100); ok &= note(exp_lo(L0) >= 1/e0 and 2*e0*L0 <= Fr(1, 10**4), "2 eps ln(1/eps) <= 1e-4 at eps = 4e-6")
    import mpmath as mp; mp.mp.dps = 50; good = 0 <= mp.mpf(S2PI.numerator)/S2PI.denominator-mp.sqrt(2/mp.pi) < 1e-15
    good &= 0 <= mp.mpf(LN10.numerator)/LN10.denominator-mp.log(10) < 1e-6
    for t in range(300):
        q = Fr(rnd.randint(1, 10**6), 10**rnd.randint(0, 14)); m = mp.sqrt(mp.mpf(q.numerator)/q.denominator); u, l = sqrt_up(q), sqrt_dn(q)
        good &= mp.mpf(l.numerator)/l.denominator <= m*(1+mp.mpf(10)**-45) and m*(1-mp.mpf(10)**-45) <= mp.mpf(u.numerator)/u.denominator
        v = Fr(rnd.randint(0, 25000), 1000); f = exp_lo(v); good &= mp.mpf(f.numerator)/f.denominator <= mp.exp(mp.mpf(v.numerator)/v.denominator)*(1+mp.mpf(10)**-45)
    ok &= note(good, "rational enclosures of sqrt(2/pi), ln 10, sqrt and exp agree with 50-digit values")
    kap = Fr(8, 5); ok &= note(2*S2PI <= kap, "2 sqrt(2/pi) <= 8/5")
    cD = kap*10+4+6; cx3 = kap*70+28; cx2 = 75+14+38
    ok &= note(1+cD*x <= Fr(126, 100) and cx2+cx3*x <= 129 and 2+36*x <= Fr(24, 10), "averaged errors: 1.26 D + 129 x^2 + 2.4 e^{-tau/2}")
    # <P> loses eps^2/(2 zeta) * [ (14+8z+4z*1.26)^2/2 + (16/pi) z^2 + 4z(129 tau + 2.4) ], tau = 2 ln(1/eps)
    z = sp.symbols('z', positive=True); R = sp.Rational
    loss = sp.expand(((14+8*z+4*z*R(126, 100))**2/2+R(16)/R(314, 100)*z**2+4*z*R(24, 10))/(2*z))
    c_inv, c0, c1 = loss.coeff(z, -1), loss.coeff(z, 0), loss.coeff(z, 1)
    ok &= note(c_inv <= C_N and c0+c1 <= C_0 and 4*129*2/2 <= C_LOG, f"final constants: {c_inv}/zeta + {float(c0+c1):.2f} and {4*129} ln(1/eps)")
    # independent test of the first-order lemma: q/sqrt(eps) from the full master equation against
    # E[x_t Tr(C_q eta_t)], which solves a linear equation on C alone (c = sqrt(eps) C' held fixed)
    rng = np.random.default_rng(7); herm = lambda n: (lambda M: (M+ct(M))/2)(rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)))
    dev = []; wrong = []
    for t in range(12):
        n = 2+t % 3; zz = rng.uniform(.1, .9); Cq = herm(n); Cq /= np.linalg.norm(Cq, 2); c = herm(n); Hc = herm(n); N = herm(n)+1j*herm(n)
        E = np.eye(n); R = -1j*(K_(Hc, E)-K_(E, Hc.T))
        for j in (c, N): q = ct(j)@j; R = R+K_(j, j.conj())-.5*(K_(q, E)+K_(E, q.T))
        R1 = R.copy(); R1[0] = E.reshape(-1); y = np.zeros(n*n, complex); y[0] = 1; eta = np.linalg.solve(R1, y).reshape(n, n)
        src = 2*(1-zz)*(-1j)*(c@eta-eta@c); q1 = np.trace(Cq@np.linalg.solve(.5*np.eye(n*n)-R, src.reshape(-1)).reshape(n, n)).real
        d = []
        for e in (1e-6, 1e-8):
            r = steady(e, zz, Cq, c, Hc, [N], full=True); d.append(np.trace(K_(sX, Cq)@r).real/e**.5-q1)
        dev.append(max(abs(d[1]), abs(d[1]/d[0])/1e3 if abs(d[0]) > 1e-6 else 0)); wrong.append(abs(q1))
    ok &= note(max(dev) < 2e-3 and max(wrong) > .05, f"first-order lemma against the full master equation, 12 random auxiliaries: deviation {max(dev):.1e} at eps = 1e-8, signal up to {max(wrong):.2f}")
    # sanity test, not part of the proof: no sampled auxiliary passes the leading bound
    rng = np.random.default_rng(11); worst = -9
    herm = lambda n: (lambda M: (M+ct(M))/2)(rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)))
    ball = lambda: (lambda v: v/np.linalg.norm(v)*rng.random()**(1/3))(rng.normal(size=3))
    for t in range(600):
        n = 2+t % 3; e = 10**rng.uniform(-4, -1); zz = rng.uniform(.05, .95); Cq = herm(n); Cq /= np.linalg.norm(Cq, 2)
        kw = {} if t % 2 else dict(a=ball(), b=ball(), T=rng.uniform(0, 2*np.pi), h=rng.normal(size=3)*10**rng.uniform(-3, 1))
        worst = max(worst, gain(steady(e, zz, Cq, herm(n)*10**rng.uniform(-1, .7), herm(n), [herm(n)+1j*herm(n)], **kw), e, zz))
    N = 18; A = np.diag(np.sqrt(np.arange(1, N)), 1).astype(complex); qd, pd = (A+ct(A))/2**.5, (A-ct(A))/(1j*2**.5); wq, V = np.linalg.eigh(qd)
    Cs = (V*np.sign(wq))@ct(V); g = max(gain(steady(1e-3, 1/3, s*Cs, 1.0*pd, np.zeros((N, N)), [A]), 1e-3, 1/3) for s in (1, -1))
    ok &= note(worst < math.sqrt(2/math.pi) and g < math.sqrt(2/math.pi), f"sanity: scaled gain at most {worst:.3f} (600 random auxiliaries), {g:.3f} (record filter), ceiling 0.798")
    Mq = sM; gb = gain(steady(1e-3, 1/3, sY, np.zeros((2, 2)), np.zeros((2, 2)), [], M=Mq), 1e-3, 1/3)
    bad = note(gb > math.sqrt(2/math.pi), f"negative control: with the extra contact M the ceiling is passed ({gb:.3f})")
    report(4, ok and bad, "constants of the lower bound on P_a (proof in proof.md)")

# ---------- CLAIM 5 ----------
def closed(w, z):
    num = (128*w**10+64*w**9-16*w**8*z+304*w**8+56*w**7*z-344*w**7-92*w**6*z+364*w**6-8*w**5*z**2+88*w**5*z-160*w**5+12*w**4*z**2
           - 100*w**4*z+104*w**4-8*w**3*z**2+52*w**3*z-44*w**3+4*w**2*z**2-27*w**2*z+23*w**2+5*w*z-5*w-z+1)
    den = (192*w**10+96*w**9+480*w**8+96*w**7*z-536*w**7-80*w**6*z+524*w**6+40*w**5*z-216*w**5-28*w**4*z+156*w**4+8*w**3*z-56*w**3
           - 4*w**2*z+27*w**2-5*w+1)
    return num, den
def rows_b(w, z, mu=F1, phase=(F1, F0)):
    L = [w*sc(F0, F1, kr(X, I2)), w*sc(F0, F1, kr(I2, Y)), w*kr(Y, I2), mu*sc(phase[0], phase[1], kr(I2, SM))]
    H = cascade_H(L); J = [(F1, L[0]+L[1]+L[2]+L[3]), ((1+z)/2, kr(SM, I2)), ((1-z)/2, kr(SM.T, I2))]
    Bs = [kr(p, q) for p in (I2, X, Y, Z) for q in (I2, X, Y, Z)]; rows = []
    for O in Bs[1:]:                                                     # Heisenberg equations, 15 unknowns
        D = sc(F0, F1, H.dot(O)-O.dot(H))
        for g, j in J: q = dg(j).dot(j); D = D+g*(dg(j).dot(O).dot(j)-(q.dot(O)+O.dot(q))/2)
        c = [tr(b.dot(D))[0]/4 for b in Bs]; rows.append(c[1:]+[-c[0]])
    return rows
def exact_b(w, z, mu=F1, phase=(F1, F0)):
    rows = rows_b(w, z, mu, phase); n = 15
    for i in range(n):
        p = next(r for r in range(i, n) if rows[r][i] != 0); rows[i], rows[p] = rows[p], rows[i]
        rows[i] = [v/rows[i][i] for v in rows[i]]
        for r in range(n):
            if r != i and rows[r][i] != 0: f = rows[r][i]; rows[r] = [u-f*v for u, v in zip(rows[r], rows[i])]
    return (1+rows[11][n])/2
def claim5():
    ok = True
    for w, z in ((Fr(1, 100), Fr(1, 3)), (Fr(1, 10), Fr(1, 3)), (Fr(1, 7), Fr(4, 5)), (Fr(1, 10**5), Fr(1, 3)), (Fr(2, 5), Fr(1, 11))):
        n, d = closed(w, z); ok &= exact_b(w, z) == n/(2*d)
    ok = note(ok, "closed form equals the exact 15-variable steady state (unique) at 5 rational points")
    W, Zt = sp.symbols('w z', positive=True); n, d = closed(W, Zt)
    # the same closed form from the five coupled Heisenberg equations, symbolically
    A = sp.Matrix([[-2*W**2+2*W-1, 2*W, -2*W, 0, 0], [-2*W, -2*W**2-1, 0, 4*W**2, -2*W], [2*W, 0, -4*W**2+2*W-1, 0, -4*W**2+2*W],
                   [0, -4*W**2, 0, -4*W**2-1, 0], [-4*W**2-Zt, -2*W, -4*W**2+2*W, 2*W-1, -6*W**2+2*W-2]])
    # entries have degree <= 2 in w and <= 1 in zeta, so equality on a 3 x 2 grid proves the matrix
    sel = [2, 5, 8, 11, 14]; same = True; fs = sp.Matrix([2*W-1, 0, 0, -4*W**2-Zt, 0])
    for w0 in (0, 1, 2):
        for z0 in (0, 1):
            rw = rows_b(Fr(w0), Fr(z0)); N = A.subs({W: w0, Zt: z0}); fv = fs.subs({W: w0, Zt: z0})
            for i, r in enumerate(sel):
                same &= all(rw[r][c] == 0 for c in range(15) if c not in sel) and all(rw[r][c] == Fr(int(N[i, j])) for j, c in enumerate(sel))
                same &= -rw[r][15] == Fr(int(fv[i]))
    ok &= note(same, "the five expectation equations are closed and equal the matrix in the proof (exact, polynomial identity)")
    v = sp.Matrix([2*W-1, 0, 0, -4*W**2-Zt, 0]); A2 = A.copy(); A2[:, 3] = -v
    D0 = sp.expand(A.det(method='berkowitz')); D1 = sp.expand(A2.det(method='berkowitz'))
    ok &= note(sp.expand((D0+D1)*d-n*D0) == 0, "closed form derived symbolically for all w and zeta")
    ok &= note(sp.expand(D0+2*d) == 0, "determinant of the five equations is -2 d(w,zeta)")
    # remainder: P_b - p + 4 p w^2 + 8 p w^3 = w^4 * rem, and rem <= 12 for 0 <= w <= 1/100, 0 <= zeta <= 1
    T = sp.Poly(sp.expand(n-(1-Zt)*(1-4*W**2-8*W**3)*d), W, Zt); D = sp.Poly(24*W**4*d, W, Zt)
    G = D-T; low = min(m[0] for m in G.monoms()); ok &= note(low == 4, "the first four orders in w cancel")
    lead = sum(c for m, c in G.terms() if m == (4, 0)); neg = sum(abs(c)*sp.Rational(1, 100)**(m[0]-4) for m, c in G.terms() if m != (4, 0))
    ok &= note(lead > neg and all(m != (4, 1) and m != (4, 2) for m in G.monoms()), f"12 w^4 minus remainder is positive: {lead} > {float(neg):.3f}")
    Dp = sp.Poly(d, W, Zt); ok &= note(Dp.coeff_monomial(1) > sum(abs(c)*sp.Rational(1, 100)**m[0] for m, c in Dp.terms() if m != (0, 0)), "denominator positive")
    w, z = Fr(1, 100), Fr(1, 3); p = (1-z)/2; up = p-4*p*w**2-8*p*w**3+12*w**4
    ok &= note(exact_b(w, z) <= up, "bound holds at w = 1/100, zeta = 1/3")
    bad = note(exact_b(w, z, phase=(-F1, F0)) > up, "negative control: the opposite phase of M violates the bound")
    report(5, ok and bad, "one-qubit circuit with M: P_b <= p - 4p eps - 8p eps^(3/2) + 12 eps^2 for eps <= 10^-4")

# ---------- CLAIM 6 ----------
def claim6():
    p, z = Fr(1, 3), Fr(1, 3); w = Fr(1, 10**5); e = w*w
    lo = lower_a(p, e, 10*LN10); pb = exact_b(w, z); gap = lo-pb
    ok = note(gap > 0, f"n_T=1, gamma=1, k=3e-10: every circuit without M has P >= bound > P_b, certified gap {float(gap):.3e}")
    def thr(nT, e, L):                                                   # sufficient condition, L >= ln(1/e)
        pt = nT/(2*nT+1); return sqrt_up(e)*(C_LOG*L+C_N*(2*nT+1)+C_0+12) < 8*(1-S2PI)*pt and 2*e*L <= Fr(1, 10**4)
    for nT, m in ((Fr(1, 10), 11), (Fr(1, 2), 10), (Fr(1), 9), (Fr(5), 9), (Fr(100), 11)):
        ok &= note(thr(nT, Fr(1, 10**m), m*LN10), f"n_T={nT}: strict for all k/R <= 1e-{m}")
    q0 = steady(1e-3, 1/3, sY, np.zeros((2, 2)), np.zeros((2, 2)), [sM]); g0 = gain(q0, 1e-3, 1/3)
    bad = note(g0 < math.sqrt(2/math.pi), f"negative control: the same qubit with M turned into a private loss channel has scaled gain {g0:.3f}")
    bad &= note(not thr(Fr(1), Fr(1, 10**6), 6*LN10), "negative control: the certificate does not fire at k/R = 1e-6")
    report(6, ok and bad, "strict inequality P_b < P_a, certified at explicit parameters")

if __name__ == "__main__":
    for f in (claim1, claim2, claim3, claim4, claim5, claim6): f()
    good = len(RESULTS) == 6 and all(RESULTS.values()); print("ALL PASS" if good else "SOME CLAIM FAILED"); sys.exit(0 if good else 1)
