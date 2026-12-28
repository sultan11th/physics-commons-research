"""Exact test of the algebra in proof.md (Lemma 5, Lemma 8 rescaled, Section 6) and of the formulas in verify.py.

The formula functions of verify.py (base, sbase, prep, phi, tail, step1, step2, ellipse) are called with elements of the prime field
F_p, p=2^61-1, in place of intervals. All free variables are random elements. A square root is an exact square root in F_p with a
random sign (a point where one does not exist is drawn again). Every identity is compared exactly, without rounding. A false
rational identity of degree n between these quantities survives one random point with probability of order n/p, about 1e-15.
A wrong variant of each group is tested too and must fail.
Run:  python3 -I src/identities.py     (needs numpy and mpmath, because verify.py imports them)"""
import importlib.util, os, random, sys
from fractions import Fraction
import numpy as np
sys.dont_write_bytecode = True; here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('verify', os.path.join(here, '..', 'verify.py')); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
p = 2**61-1; rng = random.Random(20261228)
class Redraw(Exception): pass
ROOTS = {}                                          # value -> chosen root, for the current point
class E:
    __array_ufunc__ = None
    def __init__(s, n): s.n = n % p
    @staticmethod
    def of(o):
        if isinstance(o, E): return o
        f = Fraction(o) if isinstance(o, int) else Fraction(float(o)).limit_denominator(1000); return E(f.numerator*pow(f.denominator, -1, p))
    def __add__(s, o): return E(s.n+E.of(o).n)
    __radd__ = __add__
    def __mul__(s, o): return E(s.n*E.of(o).n)
    __rmul__ = __mul__
    def __sub__(s, o): return E(s.n-E.of(o).n)
    def __rsub__(s, o): return E(E.of(o).n-s.n)
    def __truediv__(s, o):
        d = E.of(o).n
        if d == 0: raise Redraw
        return E(s.n*pow(d, -1, p))
    def __rtruediv__(s, o): return E.of(o)/s
    def __neg__(s): return E(-s.n)
    def __pow__(s, k): return E(pow(s.n, k, p))
    def __eq__(s, o): return s.n == E.of(o).n
    def sq(s): return s*s
    def sqrt(s):
        if s.n not in ROOTS:
            r = pow(s.n, (p+1)//4, p)
            if r*r % p != s.n: raise Redraw
            ROOTS[s.n] = r if rng.random() < .5 else p-r
        return E(ROOTS[s.n])
    def pos(s): return s                            # the case T>=0
    def const(s, x): return E.of(x)
    l = h = property(lambda s: [np.array([np.nan])]) # only the separate remainder bound cub of ellipse() reads these
def rnd(n): return [E(rng.randrange(2, p-1)) for _ in range(n)]
V.ONE = E(1); res = {}
def check(name, *pairs): res.setdefault(name, []).append([a == b for a, b in pairs])
def points(f, n):
    k = 0
    while k < n:
        ROOTS.clear(); keep = {a: list(v) for a, v in res.items()}
        try: f(); k += 1
        except Redraw: res.clear(); res.update(keep)
def par(b): return b.c, b.ka, b.K, b.d, b.sg
def abstract(scaled):
    """parameters from s, s_n/s, kappa. sqrt(c) is a free variable, so s_n^2=1-c^2 is a root"""
    s = rnd(1)[0] if scaled else E(1); sc, ka = rnd(2); c = sc*sc; sn = (1-c*c).sqrt(); d = ka*c; k = (1-d*d).sqrt(); K = 1-c
    return V.NS(sg=s, sg2=s*s, snh=sn/s, snh2=sn*sn/(s*s), sn2=sn*sn, c=c, sc=sc, Kh=K/(s*s), K=K, lamh=(1-ka)/(s*s), lam=1-ka, ka=ka, d=d, omh=(1-d)/(s*s), kh=k/s, k2h=k*k/(s*s), fr=sn/s*(1+ka)/(k/s+sn/s))
def parameters(ch):
    def f():
        b = V.base(rnd(2), ch) if ch in 'ABP' else V.sbase(*rnd(3)); c, ka, K, d, s = par(b)
        check('parameters in chart '+ch, (K, 1-c), (d, ka*c), (s*s*b.lamh, 1-ka), (s*s*b.omh, 1-d), ((s*b.kh)**2, 1-d*d), (s*s*b.k2h, 1-d*d), ((s*b.snh)**2, 1-c*c), (b.sn2, 1-c*c), (b.sc**2, c), (s*s*b.Kh, K), (b.fr*(b.kh+b.snh), b.snh*(1+ka)))
    return f
def contact():
    b = abstract(True); c, ka, K, d, s = par(b); X, a2, Mh, C1, S1, C2, S2 = rnd(7); w = (1-s*s*a2)/2; seq = [(C1, S1), (C2, S2)]; old = V.cossinc; V.cossinc = lambda m: seq.pop(0)
    try: P = V.prep(b, X, w, a2); val, f = V.phi(Mh, b, P)
    finally: V.cossinc = old
    q = 1-X*X; eps = ka*d*q; N = w/(1-ka*X); M = s*s*Mh; g = 1-K*ka*ka*c*q*N; rho = eps*M/(1+c); sn = s*b.snh; k = s*b.kh
    DD = (C2+c*rho/2*S2)*S2; DS = (c*C2-sn*sn*rho/2*S2)*S2; Sig = c*N+g*M*DD; Q = N-M*DD; T = c-2*Q+2*d*X*Sig-eps*(Sig*Sig-Q*Q); smr = C1+c*rho*S1
    check('Lemma 5 against prep and phi', (P.g, g), (f.Sig, Sig), (f.GK, 1-eps*Q), (s*s*f.T, T), (f.smr, smr), ((s*f.D)**2, k*k+eps*T), (s*s*val*(1+DS), N*sn*sn*smr-sn*T/(s*f.D+k)))
    x2, sig, G = K*(1+d*X), K*eps*Sig, K*(1-eps*Q); e = x2-K-sig; check('Lemma 5: D^2=G^2-e^2 and y^2', (G*G-e*e, K*K*(k*k+eps*T)), (2*(K+sig)-x2, K*(1+d*(-X+2*ka*q*Sig))))
    check('WRONG: T with +2Q', (s*s*f.T, T+4*Q))
def pair8(nm, b, eta, out, order):
    """omega=s^order w. Gamma and g' are determined by their quadratic equations up to the sign of the roots, which are looked up"""
    c, ka, K, d, s = par(b); r0, r1, r2, Dh, wh = out; de = s*Dh; om = s**order*wh; sn = s*b.snh; k = s*b.kh; lam = 1-ka
    look = lambda v: E(ROOTS[v.n]) if v.n in ROOTS else None
    G2 = d*d*(1-eta)**2+de*de; Gam = look(G2) if order == 2 else look(G2/(s*s)); check(nm+': Gamma found', (Gam is not None, 1)) if Gam is None else None; Gam = Gam*(1 if order == 2 else s)
    g = (K*Gam+look(K*K*Gam*Gam+4*c*(1-K*ka*eta)))/2; om0 = (1+(1-K*ka*eta)/g)*(de*de-(1-d-ka*eta*K)*(d*(1-eta)+1-ka*eta))/((Gam+1-ka*eta)*(1+c/g)*g)
    cm = c*(1-K*ka*eta)/g; rad = lambda t: look((1-K*om*t)/(1+c*c/(1+c)*om*t)); sm = sn*look(1+c*c*om/(1+c)); Qc = (2*(1-ka*eta)-lam+c*om)/(de+Gam*sm); A = (rad(E(1)/4)+rad(E(1)/2)+rad(E(3)/4)+rad(E(1)))/4
    B1, B2 = sn*(1+ka)/(k+sn)-sn*Qc, A-sn*Qc
    check(nm+' against the program', (om, om0), (sm*sm, sn*sn+c*c*K*om), (r0, B1), (r1, B2*om/s**order), (s**order*r2, lam+c*om), (s**order*V.val(b, out, order == 1), lam*B1+c*om*B2))
    y2 = K*(1-d+2*d*eta); a2 = K*(1+d); e = (a2-y2)/2; check(nm+': Lemma 8 relations', (g-cm, K*Gam), (g*cm, 1-(a2+y2)/2), (1-cm*cm, sm*sm), (sm*sm-a2, K*c*(lam+c*om)), (sm*sm-y2, K*c*(2*(1-ka*eta)-lam+c*om)), (e*e+(K*de)**2, (K*Gam)**2), ((K*de)**2-(K*Gam*sm)**2, (sm*sm-a2)*(sm*sm-y2)), (K*K*(k*k-sn*sn), K*K*c*c*lam*(1+ka)))
    check('WRONG: omega with 1-d+kappa eta K', (om, (1+(1-K*ka*eta)/g)*(de*de-(1-d+ka*eta*K)*(d*(1-eta)+1-ka*eta))/((Gam+1-ka*eta)*(1+c/g)*g)))
def cond1():
    b = abstract(True); X1, s1 = rnd(2); out = V.step1(b, None, X1, s1); c, ka, K, d, s = par(b)
    check('condition 1: determinant', ((s*out[3])**2, (1+d)*(1+d*X1)*(s*s1)**2)); pair8('condition 1', b, (1+X1)/2, out, 2)
def cond2():
    b = abstract(True); c, ka, K, d, s = par(b); X, sw, Mh, DD, smr, c0, s1, Dc = rnd(8); w = sw*sw; a2 = (1-2*w)/(s*s); q = 1-X*X; N = w/(1-ka*X); g = 1-K*ka*ka*c*q*N; Sig = c*N+g*s*s*Mh*DD
    f = V.NS(X=X, q=q, Sig=Sig, N=N, g=g, MD=Mh*DD, iX=1/(1-ka*X), a2h=a2, smr=smr, D=Dc); out = V.step2(b, None, f, None, sw, (c0, s1)); look = lambda v: E(ROOTS[v.n])
    ph = ka*look(q)*smr*sw*b.sc*look((1+c)*(1+g)/(1-ka*X)); check('condition 2: A.B/K and determinant', (ph*ph, ka*ka*q*smr*smr*N*c*(1+c)*(1+g)), (s*out[3], look((1+d)/(1+d*X))*(s*Dc*c0-ph*s*s1)))
    pair8('condition 2', b, (1-X)/2+ka*q*Sig, out, 1)
def face():
    """Lemma 7: T/c on the curve S=S_0. the root condition is linear in sin(mu)/mu and is solved for it"""
    ka, X, W, R, S2 = rnd(5); sc = rnd(1)[0]; c = sc*sc; sn = (1-c*c).sqrt(); K = 1-c; b, P = V.setW(c, ka, X, W); q = 1-X*X; d = ka*c; eps = ka*d*q; N = W/(1-ka*X); g = 1-K*ka*ka*c*q*N; M = N*R; rho = eps*M/(1+c); mu = sn*rho; h = S2*S2/2
    C1 = 1-mu*mu*h; S1 = (N*sn*sn*C1-M*(1+sn*(C1-1)/mu))/(M*c-N*sn*sn*c*rho); s3 = (1-S1)/(mu*mu); seq = [(C1, S1), (None, S2)]; old = V.cossinc, V.s3f; V.cossinc, V.s3f = (lambda z: seq.pop(0)), (lambda z: s3)
    try: val, f = V.phiW(R, b, P)
    finally: V.cossinc, V.s3f = old
    DD, DS, smr = (c*(1-C1)+sn*mu*S1)/(K*eps*M), (sn*(C1-1)+c*mu*S1)/mu, C1+c*rho*S1; Sig = c*N+g*M*DD; Q = N-M*DD; T = c-2*Q+2*d*X*Sig-eps*(Sig*Sig-Q*Q)
    check('Lemma 7: T/c on the face against phiW', (val, R), (M*(1+DS), N*sn*sn*smr), (f.smr, smr), (c*f.T, T), (f.GK, 1-eps*Q)); check('WRONG: T/c with T', (f.T, T))
def geometry():
    t, ka, c, H, Sig, chi = rnd(6); X = (1-t*t)/(1+t*t); sq = 2*t/(1+t*t); q = 1-X*X; K = 1-c; d = ka*c; eps = ka*d*q; Y = -X+2*ka*q*Sig; k = (1-d*d).sqrt(); D = ((1+d*X)*(1+d*Y)-ka*ka*q*chi*chi).sqrt()
    th = ka*sq*H; ct2 = 1/(1+th*th); x2 = K*(1+d*X); y2 = K*(1+d*Y); P0 = K*ka*sq*chi; h1 = H*(1-X*ka*H)*ct2; sb, rb = h1+Sig, h1-Sig; P = (chi+H*(eps*chi+k*D)/(1+d*X))**2*ct2; eb = 2*X*ka*rb+ka*ka*q*rb*rb-1
    A2 = (x2+2*th*K*d*sq+th*th*K*(1-d*X))*ct2; check('Section 6: conjugate vector and |A\'|^2', (((K*d*sq)**2+(K*k)**2)/x2, K*(1-d*X)), (A2, K*(1+d*(X+2*ka*q*h1))))
    check('Section 6: sigma\' and e\'', ((A2+y2)/2-K, K*eps*sb), ((A2-y2)/2, K*d*(X+ka*q*rb)), ((X+ka*q*rb)**2, 1+q*eb))
    dot, cr = P0+th*(K*d*sq*P0+K*k*K*D)/x2, K*D+th*(K*d*sq*K*D-K*k*P0)/x2; check('Section 6: A\'.B and A\'xB', (dot*dot*ct2, K*K*ka*ka*q*P), (cr/K, D*(1+eps*H/(1+d*X))-ka*ka*q*H*k*chi/(1+d*X)))
    G2 = (1+eps*sb)**2-ka*ka*q*P; check('Section 6: Dbar and Gbar', (cr*cr*ct2, K*K*(G2-d*d*(1+q*eb))), (cr*cr*ct2+((A2-y2)/2)**2, K*K*G2))
    check('WRONG: h1 with +X kappa h', (A2, K*(1+d*(X+2*ka*q*H*(1+X*ka*H)*ct2))))
def algebra():
    ka, sn, q, sb, eb, P, mu, tt = rnd(8); c = (1-sn*sn).sqrt(); K = 1-c; d = ka*c; eps = ka*d*q; k = (1-d*d).sqrt(); G = ((1+eps*sb)**2-ka*ka*q*P).sqrt(); D = (G*G-d*d*(1+q*eb)).sqrt()
    gam = (2*c*sb+ka*ka*c*c*q*sb*sb-P)/(G+1); check('Section 6: gamma and Dbar-k', (G, 1+ka*ka*q*gam), (D-k, ka*ka*q*(gam*(G+1)-c*c*eb)/(D+k)))
    R = (gam*(D+k-G-1)+c*c*eb)/(c*c*(D+k)); R2 = (eb*(1+k)-ka*ka*gam-ka*ka*(gam*(G+1)-c*c*eb)/(D+k))/((G+D)*(1+k)); check('Section 6: two forms of Rbar', (R, R2))
    j = (K*K*G*G+4*c*(1-K*ka*ka*q*sb)).sqrt(); g = (K*G+j)/2; nb = -(gam+(K*gam*(G+1)-4*c*sb)/(j+1+c))/2; L = (sb-nb)/g; cm = c*(1-K*ka*ka*q*sb)/g
    check('Section 6: g\', nbar, L, sin^2 m\'', (g-cm, K*G), (1-g, K*ka*ka*q*nb), (c-cm, c*K*ka*ka*q*L), (1-cm*cm, sn*sn*(1+c*ka*ka*q*L*(c+cm)/(1+c))))
    check('Section 6: main terms', (((K*G-K)+c*K*eps*sb-sn*K*(D-k))/(K*c*c*ka*ka*q), gam/(1+sn)+sn*R+sb))
    cu, su = (1-tt*tt)/(1+tt*tt), 2*tt/(1+tt*tt); g0 = rnd(1)[0]; cmu, smu = c*cu-sn*su, sn*cu+c*su; check('Section 6: identity (8)', (mu+g0*smu-sn, (g0-cmu-1+c+c*(c-g0*cmu))/sn-(1-cu)*(g0+c)/sn+mu-su))
    check('WRONG: Rbar without the factor 1+k', (R, (eb-ka*ka*gam-ka*ka*(gam*(G+1)-c*c*eb)/(D+k))/((G+D)*(1+k))))
def program_ellipse():
    b = abstract(False); c, ka, K, d, _ = par(b); sn, k = b.snh, b.kh; X, Sig, g, smr, D, om, z = rnd(7); q = 1-X*X; eps = ka*d*q; H = 1/(ka*(1+X)+om)
    f = V.NS(X=X, q=q, iX=1/(1-ka*X), kdq=eps, Sig=Sig, g=g, smr=smr, D=D); v, _, side, u1, u2 = V.ellipse(b, f, z, om); look = lambda a: E(ROOTS[a.n]); chi = smr*z*b.sc*look((1+c)*(1+g)/(1-ka*X)); ct2 = 1/(1+ka*ka*H*H*q)
    h1 = H*(1-X*ka*H)*ct2; sb, rb = h1+Sig, h1-Sig; eb = 2*X*ka*rb+ka*ka*q*rb*rb-1; P = (chi+H*(eps*chi+k*D)/(1+d*X))**2*ct2; G = look((1+eps*sb)**2-ka*ka*q*P); gam = (2*c*sb+ka*ka*c*c*q*sb*sb-P)/(G+1); Db = look(G*G-d*d*(1+q*eb))
    R = (gam*(Db+k-G-1)+c*c*eb)/(c*c*(Db+k)); j = look(K*K*G*G+4*c*(1-K*ka*ka*q*sb)); gp = (K*G+j)/2; nb = (1-gp)/(K*ka*ka*q); L = (sb-nb)/gp; cm = c*(1-K*ka*ka*q*sb)/gp; vs = look((1-cm*cm)/(sn*sn)); Ls = 2*L/(1+vs)
    check('Section 6 against ellipse', (chi*chi, smr*smr*z*z/(1-ka*X)*c*(1+c)*(1+g)), (v, gam/(1+sn)+sn*R+sb-(gp+c)*ka*ka*q*Ls*Ls/(2*(1+c))), (side, D*(1+eps*H/(1+d*X))-ka*ka*q*H*k*chi/(1+d*X)), (u1, 1-ka*(X+2*ka*q*h1)+ka*ka*q*L*(c+cm)), (u2, 1-ka*(2*ka*q*Sig-X)+ka*ka*q*L*(c+cm)))
    x2 = K*(1+d*(X+2*ka*q*h1)); y2 = K*(1+d*(2*ka*q*Sig-X)); s2 = 1-cm*cm; check('Section 6: side conditions are (sin^2 m\'-x\'^2)/(Kc), (sin^2 m\'-y^2)/(Kc)', (K*c*u1, s2-x2), (K*c*u2, s2-y2))
    check('WRONG: ellipse with 1/(1-s_n)', (v, gam/(1-sn)+sn*R+sb-(gp+c)*ka*ka*q*Ls*Ls/(2*(1+c))))
for ch in ('A', 'B', 'P', 'C'): points(parameters(ch), 20)
for f, n in ((contact, 20), (face, 20), (cond1, 5), (cond2, 5), (geometry, 20), (algebra, 20), (program_ellipse, 10)): points(f, n)
bad = cnt = 0
for nm, r in res.items():
    wrong = nm.startswith('WRONG'); ok = not any(all(x) for x in r) if wrong else all(all(x) for x in r); bad += not ok; cnt += 0 if wrong else len(r[0])
    print(('rejected' if ok else 'ACCEPTED') if wrong else ('ok      ' if ok else 'FAILED  '), nm, f'({len(r[0])} identities, {len(r)} points)' if not wrong else '', '' if ok else [[i for i, a in enumerate(x) if not a] for x in r][:2])
print(f'{cnt} identities checked in F_p, {bad} unexpected results'); sys.exit(bad != 0)
