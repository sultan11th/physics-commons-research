#!/usr/bin/env python3
"""Checks for the quartic Galileon binary result. Run: python3 -I verify.py   (needs numpy, scipy, sympy, mpmath)
Units: E0 = B = 1 (so S = 1), A = 1/r34, h = coefficient of the linear term, r3 = h^(-2/3) r34 when A = 1.
PASS means that the listed identities and numerical tests hold in floating point or, where sympy is used, exactly. It is not a proof by
interval arithmetic. The analytic statements rest on proof.md, which also says which of them are proved and which are only derived."""
import sys, math, random
import numpy as np, sympy as sp, mpmath as mp
from scipy.integrate import solve_ivp, quad
from scipy.special import gamma, j1, spherical_jn, spherical_yn
R = []
def claim(n, tests, text):
    bad = [k for k, ok in tests if not ok]; R.append(not bad)
    print(f"CLAIM {n}: {'PASS' if not bad else 'FAIL'} ({len(tests)} tests) {text}" + (f"  failed: {bad}" if bad else ""), flush=True)

# ------------------------------------------------------------------ claim 1: static two-body field, moments, dynamic identity
t1 = []
m, c0 = sp.symbols('mu c0')
P2 = (3*m**2-1)/2
quadr = sp.Rational(5, 2)*(sp.integrate((c0-m)*P2, (m, -1, c0))+sp.integrate((m-c0)*P2, (m, c0, 1)))/2   # a/2 |mu-c0|
t1.append(('quadrupole 5/16 s', sp.expand(quadr-sp.Rational(5, 16)*(1-c0**2)**2) == 0))
cap = sp.integrate(1-m**2, (m, c0, 1))*sp.Rational(3, 4)
t1.append(('cap volume', sp.expand(cap-(2-3*c0+c0**3)/4) == 0))
# dipole of max(n.z1-k1, n.z2-k2), z1=(1-f) e, z2=-f e, f=m1/M, in the centre-of-mass frame (k2=0, k1=c0)
f = cap; dip = sp.integrate(m*(m*(1-f)-c0), (m, c0, 1))+sp.integrate(m*(-f*m), (m, -1, c0))
t1.append(('dipole zero', sp.expand(dip) == 0))
mp.mp.dps = 40
def S_event(x, t, Om, f, c, v=None):
    """max over the segment of the retarded time minus the offset. Returns S and the region."""
    def zz(sg, s):   # sg in [0,1]: particle 1 at sg=0 (position (1-f)), particle 2 at sg=1 (position -f)
        r = (1-f)-sg; return [r*mp.cos(Om*s), r*mp.sin(Om*s), mp.mpf(0)]
    def ret(sg):
        s = t-mp.sqrt(sum(q*q for q in x))
        for _ in range(200):
            z = zz(sg, s); d = mp.sqrt(sum((p-q)**2 for p, q in zip(x, z)))
            r = (1-f)-sg; vel = [-r*Om*mp.sin(Om*s), r*Om*mp.cos(Om*s), 0]
            nv = sum((p-q)*w for p, q, w in zip(x, z, vel))/d
            ds = (t-s-d)/(1-nv); s += ds
            if abs(ds) < mp.mpf(10)**-38: break
        n = [(p-q)/d for p, q in zip(x, z)]
        e = [mp.cos(Om*s), mp.sin(Om*s), 0]
        ssig = -sum(a*b for a, b in zip(n, e))/(1-nv)      # d s/d sigma, since dz/dsigma = -e
        return s, ssig
    # value S(sigma) = s(sigma) - k(sigma), k = c (1-sigma)
    g = lambda sg: ret(sg)[1]+c
    if g(mp.mpf(0)) <= 0: return ret(mp.mpf(0))[0]-c, 'end1'
    if g(mp.mpf(1)) >= 0: return ret(mp.mpf(1))[0], 'end2'
    sg = mp.findroot(g, (mp.mpf(0), mp.mpf(1)), solver='anderson', tol=1e-70, maxsteps=200)
    return ret(sg)[0]-c*(1-sg), 'slab'
def e123(F, X):
    hh = mp.mpf(10)**-9; H = mp.matrix(4, 4); E4 = [[hh if i == j else mp.mpf(0) for j in range(4)] for i in range(4)]
    add = lambda *v: [X[i]+sum(w[i] for w in v) for i in range(4)]
    neg = lambda v: [-q for q in v]
    for i in range(4):
        for j in range(i, 4):
            H[i, j] = H[j, i] = (F(add(E4[i], E4[j]))-F(add(E4[i], neg(E4[j])))-F(add(neg(E4[i]), E4[j]))+F(add(neg(E4[i]), neg(E4[j]))))/(4*hh*hh)
    for j in range(4): H[0, j] = -H[0, j]           # raise the time index
    p1 = sum(H[i, i] for i in range(4)); H2 = H*H; H3 = H2*H
    p2 = sum(H2[i, i] for i in range(4)); p3 = sum(H3[i, i] for i in range(4))
    return p1, (p1**3-3*p1*p2+2*p3)/6, max(abs(H[i, j]) for i in range(4) for j in range(4))
rnd = random.Random(5); seen = {}; worst = mp.mpf(0)
for c in (0, mp.mpf('0.35')):
    ff = (2-3*mp.mpf(c)+mp.mpf(c)**3)/4; Om = mp.mpf('0.3')
    for reg in ('slab', 'end1', 'end2'):
        for _ in range(200):
            X = [mp.mpf(rnd.uniform(-5, 5)) for _ in range(4)]
            if S_event(X[1:], X[0], Om, ff, c)[1] == reg and min(abs(q) for q in X[1:]) > .2: break
        p1, e3, big = e123(lambda Y: Y[0]-S_event(Y[1:], Y[0], Om, ff, c)[0], X)
        worst = max(worst, abs(e3)/big**3); seen[(float(c), reg)] = 1
t1.append(('six regions reached', len(seen) == 6)); t1.append(('e3=0', worst < mp.mpf(10)**-8))
# negative control: linear superposition of two retarded single-body fields
def single(x, t, sg, f, Om):
    return t-S_event(x, t, Om, f if sg else f, mp.mpf(10)**6 if sg else mp.mpf(-10)**7)[0]
Xc = [mp.mpf('0.3'), mp.mpf('0.7'), mp.mpf('0.9'), mp.mpf('0.8')]
p1, e3c, big = e123(lambda Y: (single(Y[1:], Y[0], 0, mp.mpf(1)/2, mp.mpf('0.3'))+single(Y[1:], Y[0], 1, mp.mpf(1)/2, mp.mpf('0.3')))/2, Xc)
t1.append(('NEGATIVE CONTROL superposition has e3 != 0', abs(e3c)/big**3 > 1e-3))
# charge of the moving end 1 of the retarded field: flux of the quartic current through a sphere that moves with particle 1.
# The regular part uses finite differences. The fold line between the bodies carries a delta part, added from the area of the loop of gradients.
def ret_grad(t,x,Om,f,c,value=False):
    """vectorised retarded segment: returns gradient of S (t,x,y,z), or the value of S"""
    def rad(sg): return (1-f)-sg
    def ret(sg,x,t):
        s=t-np.linalg.norm(x,axis=1)
        for _ in range(60):
            r=rad(sg); cs,sn=np.cos(Om*s),np.sin(Om*s); d=x-np.stack([r*cs,r*sn,0*r],1); D=np.linalg.norm(d,axis=1); n=d/D[:,None]
            nv=r*Om*(-n[:,0]*sn+n[:,1]*cs); ds=(t-s-D)/(1-nv); s=s+ds
            if np.abs(ds).max()<4e-15*(1+np.abs(t).max()): break
        ne=n[:,0]*np.cos(Om*s)+n[:,1]*np.sin(Om*s)
        nv=r*Om*(-n[:,0]*np.sin(Om*s)+n[:,1]*np.cos(Om*s)); return n,nv,-ne/(1-nv)+c,s
    lo=np.zeros(len(x)); hi=np.ones(len(x)); g0=ret(lo,x,t)[2]; g1=ret(hi,x,t)[2]
    for _ in range(54):
        mid=(lo+hi)/2; g=ret(mid,x,t)[2]; up=g>0; lo=np.where(up,mid,lo); hi=np.where(up,hi,mid)
    sg=np.where(g0<=0,0.,np.where(g1>=0,1.,(lo+hi)/2)); n,nv,_,se=ret(sg,x,t); k=1/(1-nv)
    if value: return se+c*sg
    return np.column_stack([k,-k[:,None]*n])
def charge_regular(Om,f,c,rho=.3,nm=60,nf=48):
    m,w=np.polynomial.legendre.leggauss(nm)
    # split at the slab boundary mu=c-ish by using composite nodes, polar axis along the segment
    M=[];W=[]
    for a,b in ((-1,-.9),(-.9,-.3),(-.3,c-.15),(c-.15,c+.15),(c+.15,1)) if c else ((-1,-.9),(-.9,-.15),(-.15,.15),(.15,1)):
        M.append((a+b)/2+(b-a)/2*m);W.append((b-a)/2*w)
    M=np.concatenate(M);W=np.concatenate(W); ph=2*np.pi*(np.arange(nf)+.5)/nf
    mu=np.repeat(M,nf); ww=np.repeat(W,nf)*2*np.pi/nf; p=np.tile(ph,len(M)); st=np.sqrt(1-mu*mu)
    N=np.column_stack([mu,st*np.cos(p),st*np.sin(p)]); X=np.array([1-f,0,0])+rho*N; t=np.zeros(len(X))
    g=lambda t,X: np.array([1.,0,0,0])-ret_grad(t,X,Om,f,c)
    e=1e-5; H=np.zeros((len(X),4,4)); H[:,0]=(g(t+e,X)-g(t-e,X))/(2*e)
    for i in range(3): d=np.zeros(3); d[i]=e; H[:,i+1]=(g(t,X+d)-g(t,X-d))/(2*e)
    p0=g(t,X); H=(H+H.transpose(0,2,1))/2; eta=np.diag([-1.,1,1,1]); Hm=eta@H  # H^mu_nu
    e1=np.trace(Hm,axis1=1,axis2=2); H2=Hm@Hm; e2=(e1**2-np.trace(H2,axis1=1,axis2=2))/2
    C=e2[:,None,None]*np.eye(4)-e1[:,None,None]*Hm+H2; J=np.einsum('nij,nj->ni',C,p0@eta)/3
    V=Om*np.column_stack([-X[:,1],X[:,0],0*X[:,0]])
    return rho**2*np.sum(ww*(np.sum(J[:,1:]*N,1)-J[:,0]*np.sum(V*N,1)))/(4*np.pi/3)
def charge_fold(Om,f,c,rho=.3,n=4000):
    """current carried through the sphere along the fold line (delta part of the second derivatives)"""
    v=Om*((1-f)-rho); ga=1/np.sqrt(1-v*v); al=2*np.pi*np.arange(n)/n; ny=np.sqrt(1-c*c)*np.cos(al)
    for _ in range(100): nx=c*(1-v*ny); ny=np.sqrt(1-nx*nx)*np.cos(al)
    nz=np.sqrt(1-nx*nx)*np.sin(al); k=1/(1-v*ny); pm=ga*(v*(1-k)+k*ny); pz=k*nz
    A=abs(np.sum(pm*np.roll(pz,-1)-np.roll(pm,-1)*pz))/2
    return -A*c/(3*ga)/(4*np.pi/3)
chg = []
for c_ in (0., .35, .7):
    f_ = (2-3*c_+c_**3)/4
    for v_ in (.1, .2): reg, fo = charge_regular(v_, f_, c_), charge_fold(v_, f_, c_); chg.append((c_, v_, (reg+fo)/f_-1, reg/f_-1))
t1.append(('moving charge equals m1/M up to 2.2 v^2', all(abs(q) < 2.2*v_*v_ for _, v_, q, _ in chg)))
t1.append(('NEGATIVE CONTROL without the fold line', all(abs(q) > .25 for c_, _, _, q in chg if c_ > 0)))
claim(1, t1, f"largest |e3|/|H|^3 of the retarded segment field {mp.nstr(worst,2)}, superposition control {mp.nstr(abs(e3c)/big**3,3)}, moving charge error (c0, v, error/v^2) {[(c_, v_, round(float(q/v_**2), 2)) for c_, v_, q, _ in chg]}")

# ------------------------------------------------------------------ claim 2: exact static modes, duality, sandwich
t2 = []
x, l = sp.symbols('x l', positive=True); y, h, A, B = sp.symbols('y h A B', positive=True)
for s_, nm in ((l/3, 'decaying'), (-(l+1)/3, 'growing')):
    ph = (x/(1+x))**s_; lhs = 9*(1+x)*x**sp.Rational(2, 3)*(1+x)**sp.Rational(1, 3)*sp.diff(x**sp.Rational(4, 3)*(1+x)**sp.Rational(2, 3)*sp.diff(ph, x), x)
    t2.append((nm+' static mode', sp.simplify(lhs/ph-l*(l+1)) == 0))
ph = (x/(1+x))**(l/2); lhs = 9*(1+x)*x**sp.Rational(2, 3)*(1+x)**sp.Rational(1, 3)*sp.diff(x**sp.Rational(4, 3)*(1+x)**sp.Rational(2, 3)*sp.diff(ph, x), x)
t2.append(('NEGATIVE CONTROL exponent l/2', sp.simplify((lhs/ph-l*(l+1)).subs({l: 2, x: 1})) != 0))
# background functions from the reduced equation, and the stability polynomials
D = h*y+A*y**2+B*y**3; Kr = h+2*A*y+3*B*y**2; ry = -3*D/Kr           # r dy/dr
Ko = Kr+ry*(A+3*B*y); Kt = h+3*A*y+9*B*y**2+ry*(A+6*B*y)
t2.append(('K_O polynomial', sp.simplify(Ko*Kr-(h**2+h*A*y+(A**2-3*B*h)*y**2)) == 0))
t2.append(('K_tt polynomial', sp.simplify(Kt*Kr-(h**2+2*h*A*y+(3*A**2-6*B*h)*y**2+6*A*B*y**3+9*B**2*y**4)) == 0))
t2.append(('NEGATIVE CONTROL pure quartic: K_O<0', (Ko.subs({A: 0, B: 1, h: 1, y: 1})) < 0))
def obstacle(ga, N=240):
    """equal masses, a=1: H harmonic below the obstacle psi-u0, H=psi on the unit sphere. Projected red-black SOR."""
    M = N//2; q = np.arange(N+1)/N; mu = (np.arange(M)+.5)/M; psi = .5*np.outer(q, mu)
    with np.errstate(divide='ignore'): u0 = np.where(q > 0, -(2/q+q*q-3)/(6*ga), -1e30)
    O = psi-u0[:, None]; H = .5*psi+.125; H[N] = psi[N]; om = 2/(1+3.0/N)
    ap = (q[1:N]*N+.5)[:, None]**2; am = (q[1:N]*N-.5)[:, None]**2; e = np.arange(M+1)/M
    b = (1-e*e)*M*M; bp = np.where(np.arange(M) < M-1, b[1:], 0)[None]; bm = np.where(np.arange(M) > 0, b[:-1], 0)[None]
    col = (np.add.outer(np.arange(1, N), np.arange(M)))%2; diag = ap+am+bp+bm
    for it in range(20000):
        ch = 0
        for c in (0, 1):
            up = np.hstack([H[1:N, 1:], H[1:N, -1:]]); dn = np.hstack([H[1:N, :1], H[1:N, :-1]])
            n = H[1:N]+om*((ap*H[2:]+am*H[:N-1]+bp*up+bm*dn)/diag-H[1:N]); n = np.minimum(n, O[1:N]); n = np.where(col == c, n, H[1:N])
            ch = max(ch, abs(n-H[1:N]).max()); H[1:N] = n
        H[0] = H[1].mean()
        if ch < 1e-10: break
    i = int(.4*N); c2 = 5*np.sum(P2v(mu)*H[i])/M/q[i]**2/(5/16)
    lower = (H[1:N]-psi[1:N]).min(); return c2, lower
P2v = lambda u: (3*u*u-1)/2
slopes = []
for ga in (.04, 1/12., 1/6.):
    c2, low = obstacle(ga); slopes.append((c2-1)/(3*ga)); t2.append((f'sandwich ga={ga:.3f}', low > -1e-3))
t2.append(('amplitude correction 0.115 to 0.130 times a/r34', all(.115 < s < .130 for s in slopes)))
al = 3+2*math.log(2); bulk = 5*2*(al**2+4*al+8); fold = 5*.05*(3+2*math.log(1/.15))**2
t2.append(('bound constant 460', bulk+fold < 460))
claim(2, t2, f"(c2/c2_0-1) r34/a = {[round(float(s),3) for s in slopes]}, constant of the written bound {bulk+fold:.1f} < 460 (arithmetic only, the bound itself is proved in proof.md)")

# ------------------------------------------------------------------ claim 3: transmission factor
C2 = 2*math.pi/(3*gamma(1.25)**2)*(math.sqrt(3)/2)**2.5
def bg(y, h):
    D = y*(h+y+y*y); r = D**(-1/3.); Kr = h+2*y+3*y*y
    return r, Kr, (h*h+h*y+(1-3*h)*y*y)/Kr, (h*h+2*h*y+(3-6*h)*y*y+6*y**3+9*y**4)/Kr, Kr*y/(3*D)
def yof(r, h):
    y = min(1/(h*r**3), r**-1.5, 1/r)
    for _ in range(80): y -= (h*y+y*y+y**3-r**-3.)/(h+2*y+3*y*y)
    return y
_n = 20; _x = np.cos(np.pi*np.arange(_n+1)/_n); _c = np.r_[2, np.ones(_n-1), 2]*(-1)**np.arange(_n+1); _X = np.tile(_x, (_n+1, 1)).T
DM = np.outer(_c, 1/_c)/(_X-_X.T+np.eye(_n+1)); DM -= np.diag(DM.sum(1))
Z2f = lambda y, h: (lambda r, a, b, c, g: r*r*np.sqrt(a*c))(*bg(y, h))
def T(w, h, l=2, wR=3e3, dpan=.5, ymax=1e6, robin=None):
    L = l*(l+1); Rr = robin or max(wR/w, 300*h**(-2/3.)); y = yof(Rr, h); s0 = np.log(y); s1 = np.log(ymax*max(1, w)); n = int(np.ceil((s1-s0)/dpan)); H = (s1-s0)/n
    r, Kr, Ko, Kt, g = bg(y, h); Z2 = Z2f(y, h); e = 1e-5; dZ = (Z2f(y*(1+e), h)-Z2f(y*(1-e), h))/(2*e)/(-g*r)
    if robin: u = 1+0j; v = r*r*Kr*(1j*w-1/r)-1j*w*Z2
    else: u = 1/np.sqrt(Z2)+0j; v = -.5*r*r*Kr*dZ/Z2*u
    F0 = (np.conj(u)*(v+1j*w*Z2*u)).imag; m = _n+1
    for k in range(n):
        yy = np.exp(s0+H*(k+.5*(1-_x))); r, Kr, Ko, Kt, g = bg(yy, h); rs = -g*r; P = r*r*Kr; Z2 = r*r*np.sqrt(Kr*Kt); D = -DM*2/H; dZ = D@Z2
        M = np.block([[D, -np.diag(rs/P)], [np.diag(1j*w*dZ-L*Ko*rs), D+np.diag(2j*w*Z2*rs/P)]]).astype(complex)
        b = np.zeros(2*m, complex); M[0] = 0; M[0, 0] = 1; b[0] = u; M[m] = 0; M[m, m] = 1; b[m] = v
        s = np.linalg.solve(M, b); u = s[m-1]; v = s[-1]
    return F0/(3*w*abs(u)**2)
def T_direct(w, h, l=2):   # independent: real regular solution from r=0, matched to spherical Hankel functions at large r
    R_ = 400*h**(-2/3.)
    def rhs(s, v):
        r = np.exp(s); q = bg(yof(r, h), h); return [v[1]/(r*q[1]), r*(l*(l+1)*q[2]-r*r*w*w*q[3])*v[0]]
    sol = solve_ivp(rhs, (math.log(1e-5), math.log(R_)), [1e-5/3, 1.], method='DOP853', rtol=1e-9, atol=1e-13)
    c, p = sol.y[:, -1]; z = w*R_; H = spherical_jn(l, z)+1j*spherical_yn(l, z); dH = spherical_jn(l, z, True)+1j*spherical_yn(l, z, True)
    P = R_**2*bg(yof(R_, h), h)[1]; return 1/(3*abs(w*H/math.sqrt(h)*p-P*w*w*dH/math.sqrt(h)*c)**2)
t3 = []
d1, d2 = T(.4, .1), T_direct(.4, .1); t3.append(('two methods agree', abs(d1/d2-1) < 1e-4))
t3.append(('constant 1.7792 to 1.7793', 1.7792 < C2 < 1.7793))
hi = [(Om, T(2*Om, .01)) for Om in (3, 10, 30, 100)]; t3.append(('|T-1| below 0.12/(Om r34)^2', all(abs(v-1) < .12/o**2 for o, v in hi)))
d3 = T_direct(4., .1)/T(4., .1); t3.append(('independent method at Om r34 = 2', abs(d3-1) < 1e-5))   # Om r34 = 3, h = 0.01 in runs/direct.log
lo = [(r3, Om, T(2*Om, r3**-1.5)/(C2*Om**1.5)) for r3, Om in ((1e4, 1e-2), (1e6, 1e-3), (1e6, 1e-4))]; t3.append(('T to C2 x^1.5', all(abs(q-1) < 1e-3 for *_, q in lo)))
t3.append(('NEGATIVE CONTROL wrong power 1', abs(T(2e-3, 1e-9)/(C2*1e-3)-1) > .5))
claim(3, t3, f"T(3,10,30,100)={[round(float(v),5) for _,v in hi]}, T/(C2 x^1.5)={[round(float(q),5) for *_,q in lo]}, direct/envelope={d2/d1:.7f}")

# ------------------------------------------------------------------ claim 4: luminosity coefficients
t4 = []
Y = lambda l, m: float(abs(mp.spherharm(l, m, mp.pi/2, 0)))
def Pl(l, c): return sum(2*m*m*(c*4*math.pi/(2*l+1)*Y(l, m))**2 for m in range(2, l+1, 2))/4      # int dOmega <phi_u^2> / (E0 a Om)^2 for |n.a|/2
def co(l): return (2*l+1)*quad(lambda u: u*float(mp.legendre(l, u)), 0, 1)[0]
p2 = Pl(2, co(2)); tot = math.pi/3; t4.append(('15 pi/64', abs(p2-15*math.pi/64) < 1e-10)); t4.append(('quadrupole share 45/64', abs(p2/tot-45/64) < 1e-10))
part = sum(Pl(l, co(l)) for l in range(2, 42, 2)); t4.append(('multipole sum converges to pi/3', .97*tot < part < tot))
# Action -(3/4) sum c_i L_i + pi T/(2 M_Pl), L2 = (d pi)^2 (eq. 4 of 1212.5212): flux (3/2) r^2 K_rr <phi_u^2>, r^2 K_rr = 3 B E0^2, B = 2/(9 L4^6).
# So P = (E0^2/L4^6) p2 (E0 a Om)^2, with r4^2 = B E0^2, S = B E0^3.  Free field: (2 pi/5) S^2 a^4 Om^6
L4, E0, a, Om = .7, 1.3, .01, .2; Bq = 2/(9*L4**6); S = Bq*E0**3; r42 = Bq*E0**2
t4.append(('ratio 675/256', abs((1.5*3*Bq*E0**2*p2*(E0*a*Om)**2)/(2*math.pi/5*S*S*a**4*Om**6)/(675/256*a*a/r42*(a*Om)**-4)-1) < 1e-10))
M_, MP = 3.7, 1.9; S = M_/(12*math.pi*MP); E0 = (S/Bq)**(1/3.)
t4.append(('P2 = 15 pi/64 E0^4 v^2/L4^6', abs(1.5*3*Bq*E0**2*p2*(E0*a*Om)**2/(15*math.pi/64*E0**4*(a*Om)**2/L4**6)-1) < 1e-10))
t4.append(('E0', abs(E0**3-3*M_*L4**6/(8*math.pi*MP)) < 1e-9))
Mk = 8*math.pi*MP**2*a**3*Om**2; Sk = Mk/(12*math.pi*MP); t4.append(('KG 1/45, eq. 5 of 2402.05898', abs(2*math.pi/5*Sk**2*a**4*Om**6/(1/45*Mk/a*(a*Om)**8)-1) < 1e-10))
# P2 from the field itself: E0(t - S) on a sphere at r = 10^4 a, projected on Y22. Nothing of Section 1 or 4 is used (no |n.a|, no Legendre series).
def far_power(f, c, v, r=1e4, nm=40, nf=160):   # returns P2 in units E0^4 v^2/L4^6
    x_, w_ = np.polynomial.legendre.leggauss(nm); ph = 2*np.pi*(np.arange(nf)+.5)/nf; MU, PH = np.repeat(x_, nf), np.tile(ph, nm); WW = np.repeat(w_, nf)*2*np.pi/nf; st = np.sqrt(1-MU**2)
    fld = r-ret_grad(np.full(len(MU), r), r*np.column_stack([st*np.cos(PH), st*np.sin(PH), MU]), v, f, c, value=True)
    a22 = np.sum(WW*(fld-r)*math.sqrt(15/(32*math.pi))*st**2*np.exp(-2j*PH)); return 2*(2*abs(a22))**2
fp = []
for c_ in (0., .35, .7): fp.append((c_, [far_power((2-3*c_+c_**3)/4, c_, v_)/(15*math.pi/64*(1-c_*c_)**4) for v_ in (.01, .1)]))
t4.append(('P2 from the retarded field, error below 1e-3 at v=0.01 and below 3e-3 at v=0.1', all(abs(q[0]-1) < 1e-3 and abs(q[1]-1) < 3e-3 for _, q in fp)))
t4.append(('NEGATIVE CONTROL s=1 for unequal masses', abs(fp[2][1][0]*(1-.49)**4-1) > .5))
# free-field quadrupole from scratch: phi = S_i/|x| for each half with retardation, flux factor 3/2
mu_, W_ = np.polynomial.legendre.leggauss(24); MU = mu_; W_ = W_*2*math.pi
q_ = (1-MU**2); kg = 1.5*np.sum(W_*q_**2)*(S*a*a/4*(2*Om)**2/4)**2*(2*Om)**2/2    # phi = S (a/2)^2 (n.e)^2_tt/2 for two equal halves
t4.append(('free field (2 pi/5) S^2 a^4 Om^6 for two equal halves', abs(kg/(2*math.pi/5*S*S*a**4*Om**6)-1) < 1e-10))
# comparison with 1212.5212, small mass ratio, one source of strength mu. Their cubic-in-E coefficient is 2/L4p^6, so L4p^6 = 9 L4^6.
def scales(L3, L4p, M, MP):
    A, B, S = 2/(3*L3**3), 2/L4p**6, M/(12*math.pi*MP); E = (S/B)**(1/3.); q = (M/(16*MP))**(1/3.)
    return dict(r34=B*E/A, r3=(A*S)**(1/3.), r42=B*E*E, s3=q/L3, s4=q*L3**3/L4p**4)
z_ = scales(1.3, 2.1, 3.7, 1.9); k34, k3 = z_['r34']/z_['s4'], z_['s3']/z_['r3']
t4.append(('r34 = (18/pi)^(1/3) r*4', abs(k34-(18/math.pi)**(1/3.)) < 1e-12)); t4.append(('r* of the cubic term = (9 pi/8)^(1/3) r3', abs(k3-(9*math.pi/8)**(1/3.)) < 1e-12))
M_, MP, mu, v_ = 3.7, 1.9, .001, .01; L4_ = 2.1/9**(1/6.); E_0 = (3*M_*L4_**6/(8*math.pi*MP))**(1/3.)
sm = 15*math.pi/64*(16*mu/(3*M_))**2*E_0**4*v_**2/L4_**6; t4.append(('small ratio: 5/(24 pi) (mu/M_Pl)^2 v^2/r4^2', abs(sm/(5/(24*math.pi)*(mu/MP)**2*v_**2/z_['r42'])-1) < 1e-12))
Y22 = 15/(32*math.pi); b2 = 1.25*(3**.5/4)**1.25*(9*math.pi/128)**.25/gamma(2.25)
e102 = math.pi/3*b2**2*2**3.5*Y22; mine = 5*C2/(24*math.pi)*k34*k3**1.5; t4.append(('eq. 102 gives 0.1248, here 0.3969', abs(e102-.1248) < 5e-5 and abs(mine-.3969) < 5e-5))
t4.append(('their ratio is (16/9) r34/r*4 = 3.181', abs(mine/e102-16/9*k34) < 1e-9 and abs(mine/e102-3.181) < 5e-4))
eq_ = scales(1., 1., 3.7, 1.9); own = 5/(24*math.pi)*eq_['s3']**2/eq_['r42']; e57 = 16/3*Y22
t4.append(('eq. 57 at equal scales 0.7958, here 0.0932', abs(e57-.7958) < 5e-5 and abs(own-.0932) < 5e-5)); t4.append(('equal scales are unstable', (2/3.)**2 < 3*2))
claim(4, t4, f"P2 of the retarded field / formula at v=0.01, 0.1 {[(c_, round(float(q[0]), 5), round(float(q[1]), 4)) for c_, q in fp]}, small mass ratio against 1212.5212: {mine:.4f}/{e102:.4f} (eq. 102) and {own:.4f}/{e57:.4f} (eq. 57), int<phi_u^2>/(E0 a Om)^2 = {p2:.6f} = 15 pi/64, share of l=2 = {p2/tot:.6f} = 45/64, partial sum to l=40 {part/tot:.4f}")

# ------------------------------------------------------------------ claim 5: nonlinear propagation
t5 = []
c2i = (Kt/Kr).subs({A: 1, B: 1}); ry1 = ry.subs({A: 1, B: 1}); lcs = -ry1*sp.diff(sp.log(c2i), y)/2    # d ln c / d ln r
Gcr = -2*(c2i-1)-lcs+3*(-2*y*(c2i-1)-2*y*lcs+2*(y+ry1))                                          # c r G
num, den = sp.fraction(sp.factor(Gcr)); K1 = (h+2*y+3*y**2); Kq = sp.expand(sp.cancel(Kt*Kr).subs({A: 1, B: 1}))
Npoly = (-12*h**4+7*h**3+(36*h**3+10*h**2)*y+(324*h**3-3*h**2+13*h)*y**2+(144*h**2+30*h+6)*y**3+(-756*h**2+81*h+39)*y**4+(144-756*h)*y**5+(27-324*h)*y**6)
t5.append(('closed form of G', sp.simplify(Gcr-y*Npoly/(K1**2*Kq)) == 0))
ok = True
for cf in sp.Poly(Npoly, y).all_coeffs():      # every coefficient >= 0 on 0 < h <= 1/12, exact: no root inside, positive at 1/24
    ok &= cf.subs(h, sp.Rational(1, 24)) > 0 and cf.subs(h, sp.Rational(1, 12)) >= 0 and sp.Poly(cf, h).count_roots(sp.Rational(1, 10**9), sp.Rational(1, 12)-sp.Rational(1, 10**9)) == 0
t5.append(('beta >= 0 for h <= 1/12', bool(ok)))
def tau_range(h_):     # accumulated coefficient for h > 1/12, where beta is negative close to the source
    yy = np.exp(np.linspace(math.log(1e6), math.log(1e-9), 100001)); r, Kr_, _, Kt_, _ = bg(yy, h_); Ny = np.polyval([float(q.subs(h, sp.Rational(h_).limit_denominator(1000))) for q in sp.Poly(Npoly, y).all_coeffs()], yy)
    b = yy*Ny/(Kr_**2*Kr_*Kt_)/r/(2*Kr_*r*(Kr_*Kt_)**.25); tt = np.concatenate([[0], np.cumsum((b[1:]+b[:-1])/2*np.diff(r))]); return tt.min()/tt[-1], r[b < 0].max()
tr = [tau_range(q) for q in (1/3., .2, .12)]; t5.append(('1/12 < h <= 1/3: negative part below 4 percent of tau, only for r < 1.1 r34', all(-.04 < q[0] < 0 and q[1] < 1.1 for q in tr)))
t5.append(('G c r / y to 0 in the quartic zone at A->0', sp.limit(y*Npoly/(K1**2*Kq)/y, y, sp.oo) == 0))
def harmonic(w, h, dpan=.15):
    """l=0 wave: exact second-order equation for the 2w part against the transport equation W_r = beta W W_u."""
    s1 = math.log(yof(max(3e3/w, 300*h**(-2/3.)), h)); s0 = math.log(1e4); n = int(np.ceil((s0-s1)/dpan)); H = (s0-s1)/n; m = _n+1
    u = 1/math.sqrt(Z2f(1e4, h))+0j; v = u2 = v2 = 0j; tau = 0.; tmin = 0.
    for k in range(n):
        yy = np.exp(s0-H*(k+.5*(1-_x))); r, Kr, _, Kt, g = bg(yy, h); rs = -g*r; P = r*r*Kr; Z2 = r*r*np.sqrt(Kr*Kt); D = DM*2/H; dZ = D@Z2
        def solve(w, b, a0, b0):
            Q = np.block([[D, -np.diag(rs/P)], [np.diag(1j*w*dZ), D+np.diag(2j*w*Z2*rs/P)]]).astype(complex)
            Q[0] = 0; Q[0, 0] = 1; b[0] = a0; Q[m] = 0; Q[m, m] = 1; b[m] = b0; s = np.linalg.solve(Q, b); return s[:m], s[m:]
        U, V = solve(w, np.zeros(2*m, complex), u, v); th = Z2/P; F1 = V/P+1j*w*th*U; F2 = (D@F1)/rs+1j*w*th*F1
        Ep = yy+r*yy/rs; q = F1/r; d = w*w*(U*F2-F1**2); bx = F2+w*w*U
        Q2 = q*q+2*q*bx+d+3*(q*q*Ep+2*yy*q*bx+2*yy*d+2*q*w*w*U*Ep)
        b = np.zeros(2*m, complex); b[m:] = -.5*r*r*Q2*rs; U2, V2 = solve(2*w, b, u2, v2); u, v, u2, v2 = U[-1], V[-1], U2[-1], V2[-1]
        c = np.sqrt(Kr/Kt); cp = (D@c)/rs; k2 = 1/c**2-1
        G = -2*k2/(c*r)-cp/c**2+3*(-2*yy*k2/(c*r)-2*yy*cp/c**2+2*Ep/(c*r)); DD = D.copy(); DD[0] = 0; DD[0, 0] = 1; rh = c*G/(2*Kr*np.sqrt(Z2))*rs; rh[0] = 0
        tt = np.linalg.solve(DD, rh); tmin = min(tmin, tau+tt.min()); tau += tt[-1]
    Z = math.sqrt(Z2[-1]); return abs(u2)*Z/(.25*w*w*tau*abs(u*Z)**2), tau, tmin
hr = [(h_, w, harmonic(w, h_)) for h_ in (1/12., 1e-3) for w in (10, 100)]
t5.append(('second harmonic', all(abs(q[0]-1) < 3e-3 for *_, q in hr) and all(abs(q[0]-1) < 1e-5 for _, w, q in hr if w == 100)))
t5.append(('accumulated coefficient non-negative', all(q[2] > -1e-12 for *_, q in hr)))
tau6 = harmonic(3, 1e-6)[1]; nc = tau6*math.sqrt(3)/2/1e4**1.25; t5.append(('N coefficient 0.182', .182 < nc < .183)); n2 = tau6*15*math.sqrt(3)/16/1e4**1.25; t5.append(('second N coefficient 0.3419', .3419 < n2 < .3420)); t5.append(('integral 2.217', 2.217 < tau6*8*3**.25/1e4**1.25 < 2.218))
Cn = lambda N: quad(lambda al: math.cos(2*al-2*N*math.sin(al))*math.cos(al), -math.pi/2, math.pi/2)[0]+(math.sin(2*N)/N if N else 2.)
R1 = lambda N: (quad(lambda t: math.sin(t)**4*Cn(N*math.sin(t)), 0, math.pi)[0]/(math.pi))**2
t5.append(('R1(0)=1', abs(R1(0)-1) < 1e-10)); t5.append(('R1 slope 16/15', abs((R1(1e-4)-1)/1e-4-16/15) < 1e-2))
F1 = lambda N: (quad(lambda t: math.sin(t)**5*2*j1(N*math.sin(t)**2)/(N*math.sin(t)**2), 0, math.pi)[0]*15/16)**2
t5.append(('F1 slope 4/21', abs((1-F1(.01))/1e-4-4/21) < 1e-3))
# full nonlinear profile of the transport equation by characteristics against the Fourier formula at N=0.6
N = .6; al = np.linspace(-np.pi/2, np.pi/2, 200001); th = al-N*np.sin(al); fan = np.linspace(1, -1, 200001)
trap = lambda f, x: np.sum((f[1:]+f[:-1])*np.diff(x))/2
num = 2*(trap(np.sin(al)*np.sin(2*th), th)+trap(fan*np.sin(2*(np.pi/2-N*fan)), np.pi/2-N*fan)); t5.append(('characteristics', abs(num/Cn(N)-1) < 1e-6))
en = trap(np.sin(al)**2, th)+trap(fan**2, np.pi/2-N*fan); t5.append(('power conserved', abs(en-np.pi/2) < 1e-6))
claim(5, t5, f"second harmonic exact/transport {[round(float(q[0]),7) for *_,q in hr]}, N coefficient {nc:.4f}, R1(0.1,0.5)=({R1(.1):.4f},{R1(.5):.4f})")

# ------------------------------------------------------------------ claim 6: comparison with the simulations
t6 = []
PWS = ((-1.60, -2.38), (-2.12, -1.80), (-2.37, -2.08), (-2.54, -2.58))
k3, k4, v0 = 1.70e5, 1.35e9, .2; A_, B_, S_ = 2*k3, 2*k4, v0*math.sqrt(2)/3/math.sqrt(math.pi); E_ = (S_/B_)**(1/3.)
r34, r3 = B_*E_/A_/2, (A_*S_)**(1/3.)/2; hs = (r3/r34)**-1.5; rv = r3*(18*math.pi/16)**(1/3.)
t6.append(('couplings reproduce r_v = 20 a', abs(rv-20) < .1))
Rq = lambda v, rob=None: 675/256/(r3**1.5*r34**.5)*v**-4*T(2*v*r34, hs, robin=rob and rob/r34)
fit = lambda g, vs: np.polyfit(np.log(vs), np.log([g(v) for v in vs]), 1)[0]
win = [(lo, hi, fit(Rq, np.geomspace(lo, hi, 7)), fit(lambda v: Rq(v, 25.), np.geomspace(lo, hi, 7))) for lo, hi in ((.1, .2), (.1, .3), (.143, .286))]
pw_ = [(lo, hi, fit(Rq, [lo, hi]), fit(lambda v: Rq(v, 25.), [lo, hi])) for lo, hi in ((.10, .14), (.14, .15), (.15, .20), (.20, .30))]
t6.append(('piecewise slopes', all(abs(q-e) <= .0051 for w, ex in zip(pw_, PWS) for q, e in zip(w[2:], ex))))
tau_sim = harmonic(2*v0*r34, hs)[1]
Nsim = (.1823*v0**2*r3*(r3/r34)**.25, tau_sim*math.sqrt(3)/2*v0**2*r34); t6.append(('N at the simulation 0.17 to 0.18', all(.17 < q < .18 for q in Nsim)))
t6.append(('R1 correction 17 to 18 percent', all(.17 < R1(q)-1 < .18 for q in Nsim))); t6.append(('r_v = 1.523 r3', abs(rv/r3-1.523) < 5e-4))
t6.append(('table of Section 7', all(abs(q-e) <= .0051 for w, ex in zip(win, ((-1.99, -2.18), (-2.22, -2.30), (-2.45, -2.39))) for q, e in zip(w[2:], ex))))
def Rk(v, pw):   # r34 and r3 scale as v^pw: pw=1/3 fixed kappas, 2/3 fixed Lambdas
    z = (v/v0)**pw; return v**-4*T(2*v*r34*z, hs)/z**2
r34b = 1.67*2**(1/3.); hb = (r3/r34b)**-1.5; Rb = lambda v: v**-4*T(2*v*r34b, hb)      # if the quoted 1.67 is the radius in units of a
alt = [fit(Rb, np.geomspace(lo, hi, 7)) for lo, hi in ((.1, .2), (.1, .3), (.143, .286))]; t6.append(('literal reading of 1.67', all(abs(q-e) <= .0051 for q, e in zip(alt, (-2.01, -2.36, -2.67)))))
t6.append(('other readings', all(abs(fit(lambda v: Rk(v, pw), np.geomspace(.1, .3, 7))-e) <= .0051 for pw, e in ((1/3, -2.10), (2/3, -1.90)))))
c4 = 675/256*C2; t6.append(('coefficient 4.69', 4.69 < c4 < 4.70))
pl = lambda l: sum(2*m*m*(co(l)*4*math.pi/(2*l+1)*Y(l, m))**2*T(m*v0*r34, hs, l=l) for m in range(2, l+1, 2)); t6.append(('P4/P2 0.044', .044 < pl(4)/pl(2) < .045))
def Rc(v, rv):  # cubic only: r34 -> 0 in the same formula, normalised by eq. 7 of 1808.02165
    r3 = rv/(18*math.pi/16)**(1/3.); q = 1e-4; return v**-4*T(2*v*q, (r3/q)**-1.5)/q**1.5/r3**1.5
vs = 2*np.pi/np.array([22, 25, 30, 33, 38, 44]); ca = fit(lambda v: Rc(v, 25.), vs); cb = fit(lambda q: Rc(2*math.pi/22, q/2), np.array([50, 44, 39, 34, 31, 27.]))
t6.append(('computed cubic exponents are -2.44 and -1.445', abs(ca+2.44) < .0051 and abs(cb+1.445) < .00051)); t6.append(('distance to the measured -2.49 and -1.44 below 0.06 and 0.006', abs(ca+2.49) < .06 and abs(cb+1.44) < .006))
far = [fit(lambda v: v**-4*T(2*v, 1e-9), [x/1.05, x*1.05]) for x in (30., 1e-3)]; t6.append(('asymptotic exponents -4 and -5/2', abs(far[0]+4) < .01 and abs(far[1]+2.5) < .01))
claim(6, t6, f"r34={r34:.3f}a r3={r3:.2f}a, fitted exponents (v window, outgoing, box boundary) {[(a_,b_,round(float(c_),2),round(float(d_),2)) for a_,b_,c_,d_ in win]} measured -2.07, piecewise slopes {[(a_,b_,round(float(c_),2),round(float(d_),2)) for a_,b_,c_,d_ in pw_]}, with the crossover at 1.67a {[round(float(q), 2) for q in alt]}, N={Nsim[0]:.3f}; cubic {ca:.2f} (measured -2.49), {cb:.3f} (measured -1.44)")
print('ALL PASS' if all(R) and len(R) == 6 else 'SOME CLAIM FAILED'); sys.exit(0 if all(R) and len(R) == 6 else 1)
