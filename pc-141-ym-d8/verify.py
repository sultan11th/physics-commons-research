#!/usr/bin/env python3
"""Checks for: the submitted Yang-Mills perturbative reference equals conventional Landau-gauge MS-bar (PC-141, block YM-D8).
Run: python3 -I verify.py . One line per claim. Exit code 0 only if every claim passes.
The all-order statements are proved in proof.md. The lines below say exactly what is tested here.
Units: g^2/(16 pi^2) per loop, adjoint Casimir set to 1, D=4-2e=4+2z."""
import sys, math, itertools, random, time, warnings
from fractions import Fraction as Fr
import numpy as np, sympy as sp, mpmath as mp
from scipy.special import gamma as Gf, roots_legendre
warnings.filterwarnings('ignore')
T0=time.time(); RES={}
def report(n,ok,msg):
    RES[n]=bool(ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'} - {msg}",flush=True)
def info(m): print('   '+m,flush=True)

# ---------------------------------------------------------------- claim 1: closure rule
def closure_rule(z,m,A,B,trace_yeast=True):
    """Source rule on F(q)=(delta_ij q^2 - q_i q_j)-type data, traced, times exp(-A q^2). Plane R^{4+2m} integrated, one radial variable r.
       feeD(z)*gage(m)*int r^{2z+1} ((1/r)d/dr)^{m+1} [ plane integral ] dr. B selects the scalar (0) or the traced tensor (1) integrand."""
    n=4+2*m; r=mp.mpf
    feed=(2*mp.pi)**(-4)*mp.exp(z*(mp.log(mp.pi)-2*mp.log(2*mp.pi)))/mp.gamma(z+1)
    gage=mp.pi**(-m)*2*mp.mpf(-1)/2 if m==0 else mp.pi**(-m)*2*(mp.mpf(-1)/2)**(m+1)
    # plane integral of e^{-A(k^2+u)} , u=r^2 : (pi/A)^{n/2} e^{-Au} ; with k^2+u : extra (n/(2A)+u)
    pre=(mp.pi/A)**(mp.mpf(n)/2)
    tr=n+2*(z-m)*(1 if trace_yeast else 0)      # innerTrace: plane trace + 2(z-m)*extra component
    # (1/r)d/dr = 2 d/du . derivative of order m+1 of (a+b u)e^{-Au}
    k=m+1
    def integrand(t):
        u=t*t
        if B==0: d=(-A)**k*mp.exp(-A*u)
        else:
            a=mp.mpf(n)/(2*A); f=lambda a,b:(((-A)**k)*(a+b*u)+k*b*(-A)**(k-1))*mp.exp(-A*u)
            d=f((tr-1)*a,(tr-1))
        return t**(2*z+1)*2**k*d
    val=mp.quad(integrand,[0,1,3,8,20])
    return feed*gage*pre*val
def gaussian_D(z,A,B):
    D=4+2*z; v=(2*mp.pi)**(-D)*(mp.pi/A)**(D/2)
    return v if B==0 else v*(D-1)*D/(2*A)
def claim1():
    mp.mp.dps=30; worst=mp.mpf(0); ctrl=mp.inf
    for z in (mp.mpc('0.13','0.21'),mp.mpc('-0.2','0.05'),mp.mpf('0.31')):
        for m in (0,1,2,3):
            for A in (mp.mpf('0.7'),mp.mpf('1.9')):
                for B in (0,1):
                    e=gaussian_D(z,A,B); worst=max(worst,abs(closure_rule(z,m,A,B)/e-1))
                e=gaussian_D(z,A,1); ctrl=min(ctrl,abs(closure_rule(z,m,A,1,False)/e-1))
    info(f"largest relative deviation of the split radial rule from the D-dimensional Gaussian formula: {mp.nstr(worst,3)} (48 cases)")
    info(f"negative control, tensor trace without the 2(z-m) term: smallest deviation {mp.nstr(ctrl,3)}")
    report(1,worst<mp.mpf(10)**(-15) and ctrl>mp.mpf('0.01'),"the source closure rule in sectors m=0..3 gives the D-dimensional Gaussian integral, scalar and traced tensor, at noninteger D (numerical, 30 digits, proof in Lemma 1)")

# ---------------------------------------------------------------- claim 2: Feynman rules of the source
# exact complex rationals
class C:
    __slots__=('a','b')
    def __init__(s,a,b=0): s.a=Fr(a); s.b=Fr(b)
    def __add__(s,o): o=o if isinstance(o,C) else C(o); return C(s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __neg__(s): return C(-s.a,-s.b)
    def __sub__(s,o): return s+(-o if isinstance(o,C) else C(-o))
    def __mul__(s,o):
        o=o if isinstance(o,C) else C(o); return C(s.a*o.a-s.b*o.b,s.a*o.b+s.b*o.a)
    __rmul__=__mul__
    def __eq__(s,o): o=o if isinstance(o,C) else C(o); return s.a==o.a and s.b==o.b
    def zero(s): return s.a==0 and s.b==0
    def __repr__(s): return f'({s.a}+{s.b}i)'
I=C(0,1); Z=C(0)
def eps(a,b,c): return (a-b)*(b-c)*(c-a)//2
# leg = (kind, axis, colour, momentum) kind: 'A' gauge, 'c' ghost, 'K' source of A
par=lambda l:0 if l[0]=='A' else 1
def net(w,d): return tuple(sum(l[3][a] for l in w) for a in range(d))
def scatter(w,f):   # scatter p (i::w) f = scatter w (l r -> f(i::l) r + cross(p i)(degree l) f l (i::r))
    tot=Z; n=len(w)
    def rec(k,l,r,s):
        nonlocal tot
        if k<0:
            v=f(l,r)
            tot=tot+(v if s==1 else -v); return
        i=w[k]
        rec(k-1,(i,)+l,r,s)
        sg=-1 if par(i) and sum(map(par,l))%2 else 1
        rec(k-1,l,(i,)+r,s*sg)
    # the recursion peels the head first and prepends it last, so walk from the tail
    rec(n-1,(),(),1); return tot
def prod(F,H): return lambda w: scatter(w,lambda l,r: (lambda x: Z if x.zero() else x*H(r))(F(l)))
def leaf(kind,axis,col): return lambda w: C(1) if len(w)==1 and w[0][:3]==(kind,axis,col) else Z
class Rules:
    def __init__(s,d,ghost_sign=1): s.d=d; s.gs=ghost_sign; s.memo={}
    def axisP(s,a,F): return lambda w: F(w)*I*net(w,s.d)[a]
    def add(s,*Fs): return lambda w: sum((F(w) for F in Fs),Z)
    def scal(s,c,F): return lambda w: F(w)*c
    def jaw(s,F,U,i): return s.add(*[s.scal(eps(j,k,i),prod(F(j),U(k))) for j in range(3) for k in range(3) if eps(j,k,i)])
    def A(s,a): return lambda c: leaf('A',a,c)
    def quill(s,a,b): return lambda i: s.jaw(s.A(a),s.A(b),i)
    def F0(s,a,b): return lambda i: s.add(s.axisP(a,leaf('A',b,i)),s.scal(-1,s.axisP(b,leaf('A',a,i))))
    def B1(s,w):
        if len(w)!=3: return Z
        if w not in s.memo: s.memo[w]=s.B1_(w)
        return s.memo[w]
    def B1_(s,w):
        n=sum(map(par,w)); d=s.d
        if n==0:
            t=Z
            for a in range(d):
                for b in range(d):
                    if a==b: continue
                    for i in range(3): t=t+prod(s.F0(a,b)(i),s.quill(a,b)(i))(w)+prod(s.quill(a,b)(i),s.F0(a,b)(i))(w)
            return t*Fr(-1,4)
        if sorted(l[0] for l in w)==['A','K','c']:
            if len({l[2] for l in w})<3 or {l[0]:l[1] for l in w}['A']!={l[0]:l[1] for l in w}['K']: return Z
            t=Z
            for a in range(d):
                for i in range(3): t=t+prod(leaf('K',a,i),s.jaw(s.A(a),lambda c:leaf('c',None,c),i))(w)
            return t*s.gs
        return Z
    def B2(s,w):
        if len(w)!=4 or any(map(par,w)): return Z
        t=Z
        for a in range(s.d):
            for b in range(s.d):
                if a==b: continue
                for i in range(3): t=t+prod(s.quill(a,b)(i),s.quill(a,b)(i))(w)
        return t*Fr(-1,4)
    def line(s,x,y,p):  # Tail, colour diagonal. x,y=(kind,axis,colour)
        if x[2]!=y[2]: return Z
        sq=sum(q*q for q in p)
        if x[0]=='A' and y[0]=='A': return C(((sq if x[1]==y[1] else 0)-p[x[1]]*p[y[1]])/sq**2)
        if (x[0],y[0])==('K','c'): return I*(p[x[1]]/sq)
        if (x[0],y[0])==('c','K'): return I*(p[y[1]]/sq)
        return Z
    def fields(s,kinds):
        r=[]
        if 'A' in kinds: r+=[('A',a,c) for a in range(s.d) for c in range(3)]
        if 'g' in kinds: r+=[('K',a,c) for a in range(s.d) for c in range(3)]+[('c',None,c) for c in range(3)]
        return r
    def pairs(s,kinds):
        f=s.fields(kinds)
        return [(x,y) for x in f for y in f if x[2]==y[2] and ((x[0]=='A' and y[0]=='A') or {x[0],y[0]}=={'K','c'})]
    def bridge(s,F,H,kinds='Ag'):
        P=s.pairs(kinds)
        def g(w):
            def term(l,r):
                q=tuple(-v for v in net(l,s.d)); t=Z
                if not any(q): return Z
                dl=sum(map(par,l))%2
                for x,y in P:
                    k=s.line(x,y,q)
                    if k.zero(): continue
                    f=F((x+(q,),)+l)
                    if f.zero(): continue
                    f=f*k*H((y+(tuple(-v for v in q),),)+r)
                    t=t+(-f if dl and par(y) else f)
                return t
            return scatter(w,term)
        memo={}
        def gm(w):
            if w not in memo: memo[w]=g(w)
            return memo[w]
        return gm
    def close(s,F,k,w,kinds='Ag'):  # integrand of the ordered self join
        t=Z
        for x,y in s.pairs(kinds):
            l=s.line(x,y,k)
            if not l.zero(): t=t+l*F((x+(k,),y+(tuple(-v for v in k),))+w)
        return t
def rnd(d): return tuple(Fr(random.randint(-9,9)) for _ in range(d))
def neg(p): return tuple(-x for x in p)
def add(*p): return tuple(map(sum,zip(*p)))
def ghost_loop_source(R,ext,k):
    """sum over trees of n ghost vertices, one ghost line closed: only graphs whose all lines are ghosts"""
    n=len(ext); T=R.B1
    # trees with m vertices and only ghost lines: (m-1) T_m = bridge(B1,T_{m-1}) summed over chain ends. use T_m = 1/(m-1) * 1/2 * sum bridge(T_a,T_b)
    Ts={1:R.B1}
    for m in range(2,n+1):
        parts=[R.bridge(Ts[a],Ts[m-a],'g') for a in range(1,m)]
        Ts[m]=R.scal(Fr(1,2*(m-1)),R.add(*parts))
    return lambda kk: R.close(Ts[n],kk,tuple(ext),'g')*Fr(1,2)
def ghost_feyn(ext,k,d):
    """log det(-d.D): sum over cyclic orders and over the line carrying k (both directions, halved)"""
    n=len(ext); tot=Z
    F=lambda a,i,m: eps(a,m,i)
    for per in itertools.permutations(range(1,n)):
        order=(0,)+per
        for st in range(n):
            o=order[st:]+order[:st]
            for sg in (1,-1):
                q=tuple(sg*x for x in k); amp=C((-1)**(n+1))*Fr(1,2)
                M=[[1 if i==j else 0 for j in range(3)] for i in range(3)]
                for v in o:
                    _,mu,a,p=ext[v]; sq=sum(x*x for x in q); q2=add(q,p)
                    amp=amp*C(0,-q2[mu])*Fr(1,1)*(Fr(1)/sq)
                    M=[[sum(F(a,i,m)*M[m][j] for m in range(3)) for j in range(3)] for i in range(3)]; q=q2
                tot=tot+amp*sum(M[i][i] for i in range(3))
    return tot
def legs(n,d,cols):
    ps=[rnd(d) for _ in range(n-1)]; ps.append(neg(add(*ps))); return [('A',random.randrange(d),c,p) for c,p in zip(cols,ps)]
def direct(ext,d):
    """sum over assignments: coefficient of the product of plane waves in -1/4 F.F"""
    n=len(ext); tot=Z
    def Flin(l,a,b,i): return (C(0,l[3][a])*(1 if (l[1]==b and l[2]==i) else 0))+(C(0,-l[3][b])*(1 if (l[1]==a and l[2]==i) else 0))
    def Fq(l,m,a,b,i): return C((eps(l[2],m[2],i) if (l[1]==a and m[1]==b) else 0)+(eps(m[2],l[2],i) if (m[1]==a and l[1]==b) else 0))
    for a in range(d):
        for b in range(d):
            for i in range(3):
                if n==3:
                    for u in range(3):
                        v,w=[x for x in range(3) if x!=u]; tot=tot+Flin(ext[u],a,b,i)*Fq(ext[v],ext[w],a,b,i)*2
                else:
                    for v,w,x,y in ((0,1,2,3),(0,2,1,3),(0,3,1,2)): tot=tot+Fq(ext[v],ext[w],a,b,i)*Fq(ext[x],ext[y],a,b,i)*2
    return tot*Fr(-1,4)

def quad(d):
    """quadratic log density: -(1/2)A(q^2-qq)A + K_j d_j c"""
    R=Rules(d)
    def N(w):
        if len(w)!=2: return Z
        x,y=w
        if x[2]!=y[2]: return Z
        if x[0]==y[0]=='A':
            q=x[3]; sq=sum(v*v for v in q); return C(-((sq if x[1]==y[1] else 0)-q[x[1]]*q[y[1]]))
        return sum((prod(leaf('K',a,c),R.axisP(a,leaf('c',None,c)))(w) for a in range(d) for c in range(3)),Z)
    return R,N
def claim2():
    random.seed(11)
    R,N=quad(4); p=rnd(4); bad=0; tot=0
    for x,y in R.pairs('Ag'):
        if x[2]!=0: continue
        w=(x+(p,),y+(neg(p),)); v=R.bridge(N,N)(w)*Fr(1,2); tot+=1
        if x[0]=='A': bad+= not v==-N(w)
        else: bad+= not v==-N(w)
    info(f"line = -(quadratic form)^(-1), gluon and ghost with the same sign rule: {tot-bad} of {tot} exact")
    R=Rules(3); g=nz=0
    for t in range(80):
        n=3+t%2; e=legs(n,3,[random.randrange(3) for _ in range(n)]) if n==4 else legs(3,3,(0,1,2))
        s=(R.B1 if n==3 else R.B2)(tuple(e)); g+= s==direct(e,3); nz+= not s.zero()
    info(f"three- and four-gluon vertices against -F^2/4: {g} of 80 exact, {nz} nonzero")
    ok={}; flip={}
    for n,cols in ((2,(0,0)),(3,(0,1,2))):
        ok[n]=0; flip[n]=0; tr=0
        while tr<2:
            ext=legs(n,2,cols); k=rnd(2); b=ghost_feyn(ext,k,2)
            if b.zero(): continue
            tr+=1; ok[n]+= ghost_loop_source(Rules(2),ext,k)(k)==b
            flip[n]+= ghost_loop_source(Rules(2,-1),ext,k)(k)==b
    info(f"ghost loop integrand against log det(-d.D): two legs {ok[2]} of 2, three legs {ok[3]} of 2 exact")
    info(f"negative control, ghost vertex with the wrong sign: three legs {flip[3]} of 2 agree (two legs cannot see it: {flip[2]} of 2)")
    report(2,bad==0 and g==80 and nz>=10 and ok[2]==2 and ok[3]==2 and flip[3]==0,"the transcribed source rules (SU(2), exact rationals) equal the Landau-gauge Yang-Mills and ghost Feynman rules with weight exp(-S), including the ghost loop sign")

# ---------------------------------------------------------------- claim 3: two-loop counterterm
# Two-loop ghost field renormalization in Landau gauge, exact poles. a=-Sigma/p^2 in units g^2/(16 pi^2), C_A=1.
e=sp.symbols('e'); D=4-2*e
K2,L2,X=sp.symbols('K2 L2 X')   # K2=k^2, L2=l^2, X=(k+l)^2 ; k.l=(X-K2-L2)/2
def Gm(a,b):   # int d^Dk/(pi^{D/2}) 1/(k^2)^a((k+l)^2)^b = G (l^2)^{D/2-a-b}
    if a<=0 or b<=0: return sp.Integer(0)
    g=sp.gamma
    return g(D/2-a)*g(D/2-b)*g(a+b-D/2)/(g(a)*g(b)*g(D-a-b))
# normalised with exp(gamma e) per loop (MS-bar)
def inner(expr):
    """integrate over k at l^2=1; expr Laurent polynomial in K2,X"""
    expr=sp.expand(expr.subs(L2,1)); r=0
    for t in sp.Add.make_args(expr):
        c,pw=t.as_independent(K2,X); d=pw.as_powers_dict()
        r+=c*Gm(-d.get(K2,0),-d.get(X,0))
    return r*sp.exp(sp.EulerGamma*e)
def ser(f,n):
    f=sp.simplify(sp.gammasimp(f)); return sp.series(f,e,0,n).removeO()
kl=(X-K2-L2)/2
# ghost self-energy function: Sigma1(l)= g^2 C_A l^2 * s(l), s = int (l P(k) l)/l^2/(k^2 (k+l)^2)
s=inner((L2-kl**2/K2)/(K2*X))
sA=ser(s,2)
# gluon self-energy: log density pi(l)=+l^2 * w , transverse trace /(D-1). gluon loop + ghost loop, from Feynman rules
import itertools
def dimtrace(TR=None):
    TR=D if TR is None else TR
    # 1/2 * V3 V3 P P + ghost loop, contracted with P(l)/(D-1). explicit scalar algebra by tensor contraction in symbolic D
    # use generic decomposition: vectors k,l ; metric contraction handled by small tensor engine
    vec={'k':(1,0),'l':(0,1)}
    dot={('k','k'):K2,('l','l'):L2,('k','l'):kl,('l','k'):kl}
    # tensor = dict{frozenset of pairings}: represent term as list of factors: ('g',i,j) or ('v',vecname,i)
    def contract(terms):
        tot=0
        for c,fs in terms:
            fs=list(fs); coef=c
            while fs:
                f=fs.pop()
                if f[0]=='g':
                    i,j=f[1],f[2]
                    if i==j: coef*=TR; continue
                    for q,h in enumerate(fs):
                        if j in h[1:] :
                            fs[q]=(h[0],)+tuple(i if u==j else u for u in h[1:]) if h[0]=='g' else ('v',i,h[2]); break
                    else: raise Exception
                else:
                    i,v=f[1],f[2]
                    for q,h in enumerate(fs):
                        if i in h[1:3] and h[0]=='g':
                            o=h[2] if h[1]==i else h[1]; fs[q]=('v',o,v); break
                        if h[0]=='v' and h[1]==i:
                            coef*=dot[(v,h[2])]; fs.pop(q); break
                    else: raise Exception
            tot+=coef
        return sp.expand(tot)
    def mul(*T):
        r=[(sp.Integer(1),())]
        for t in T: r=[(a*b,f+g) for a,f in r for b,g in t]
        return r
    def vecl(cf,i): return [(sp.Integer(c),(('v',i,v),)) for v,c in cf.items() if c]
    def P(i,j,cf,k2): # P_ij(cf)
        r=[(sp.Integer(1),(('g',i,j),))]
        for v,c in cf.items():
            for u,b in cf.items():
                if c*b: r.append((-sp.Integer(c*b)/k2,(('v',i,v),('v',j,u))))
        return r
    # three gluon log-density vertex /(-i g f^{123}) : V3=-g sum_sigma i r_x[y] d(x,w) f^{y w x}
    def V3(legs):  # legs [(idx,cf)]
        r=[]
        for (x,y,w) in itertools.permutations(range(3)):
            sg={ (0,1,2):1,(1,2,0):1,(2,0,1):1 }.get((y,w,x),-1)
            for c,f in vecl(legs[x][1],legs[y][0]): r.append((sg*c,f+(('g',legs[x][0],legs[w][0]),)))
        return r
    neg=lambda c:{v:-b for v,b in c.items()}
    ck={'k':1,'l':0}; cq={'k':-1,'l':-1}; cl={'k':0,'l':1}   # l+k+q=0 incoming at vertex 1
    # colour: f^{acd} f^{bcd}=C_A ; vertex2 legs incoming -l,-k,-q. (-i g)^2=-g^2
    T=mul(V3([('m1',cl),('a1',ck),('b1',cq)]),V3([('m2',neg(cl)),('a2',neg(ck)),('b2',neg(cq))]),P('a1','a2',ck,K2),P('b1','b2',cq,X),P('m1','m2',cl,L2))
    glu=sp.Rational(1,2)*(-1)*contract(T)/(K2*X)
    # ghost loop: vertex factor i g q_mu (outgoing ghost), closed loop sign -1, colour tr(F^aF^b)=-C_A
    # q1=k -> absorbs l -> q2=k+l -> emits l -> k : (ig)^2 (k+l).P(l).k * (-1)*(-C_A) = - k P k
    gho=-(K2-kl**2/L2)/(K2*X)
    return glu,gho
def exact_two_loop():
    glu,gho=dimtrace(); wg,wh=inner(glu)/(D-1),inner(gho)/(D-1)
    wA=ser(wg,2); wB=ser(wh,2)
    if False:
        print('ghost self energy s:',sp.nsimplify(sp.expand(ser(s,1))))
        print('gluon pi/l^2 gluon loop:',sp.expand(ser(wg,1)),' ghost loop:',sp.expand(ser(wh,1)))
    # one loop: a1 = -(1-1/D) int 1/k^4 -> pole; Z1=3/4
    def Kp(f):
        f=sp.expand(sp.series(f,e,0,1).removeO()); return sum(f.coeff(e,-j)*e**(-j) for j in range(1,5))
    lam=(1-1/D)
    # nested: outer log integral int d^Dl/(pi^{D/2}) (l^2)^{-2-n e}: UV pole from [1,inf): Omega/2 * int dx x^{D/2-3-n e+...}= 1/Gamma(D/2) * 1/((n+1) e)
    def outer(n): return sp.exp(sp.EulerGamma*e)/sp.gamma(D/2)/((n+1)*e)
    Z1=sp.Rational(3,4)/e
    def nested(A,sign_out):
        pole=Kp(A); return Kp(sp.expand(sp.series(sign_out*lam*A*outer(1),e,0,1).removeO()))-Kp(sp.expand(sp.series(sign_out*lam*pole*outer(0),e,0,1).removeO()))
    # D1: a=-(1-1/D) int 1/k^6 * k^2 s(k) ; D3: a=-(1-1/D) int pi(k)/k^6
    r1=nested(ser(s,2),-1); r3=nested(ser(wg+wh,2),-1)
    # D2: D=4 finite: a=-(1/2)(1/D) int int l.P(k)P(l).k /(k^2 l^2 k^2 l^2 X)
    n2=(kl - kl - kl + kl**3/(K2*L2))   # l.P(k).P(l).k = l.k - l.k -l.k + (l.k)^3/(k^2 l^2)
    c2=inner(n2/(K2**2*L2**2*X)); c2v=sp.limit(sp.simplify(sp.gammasimp(c2)),e,0)
    r2=-sp.Rational(1,2)*sp.Rational(1,4)*c2v/(2*e)
    # D4: explicit components in D=4, SU(2) colour
    def D4():
        k,l,c,sn=sp.symbols('k l c sn')
        k1=sp.Matrix([k,0]); k2=sp.Matrix([l*c,l*sn]); k3=-(k1+k2)
        # 4-dim: two transverse directions extra
        ex=lambda v: sp.Matrix([v[0],v[1],0,0]); k1,k2,k3=map(ex,(k1,k2,k3)); ks=[k1,k2,k3]
        sq=[sp.expand((v.T*v)[0]) for v in ks]
        Pm=[sp.eye(4)-v*v.T/q for v,q in zip(ks,sq)]
        eps=lambda a,b,c_: sp.LeviCivita(a,b,c_)
        F=[sp.Matrix(3,3,lambda a,c_: eps(b,c_,a)) for b in range(3)]
        col=sum((eps(a,b,c_)*F[c_]*F[b]*F[a] for a in range(3) for b in range(3) for c_ in range(3)),sp.zeros(3))[0,0]/sp.Integer(4) # /C_A^2
        r=[-v for v in ks]; tot=0
        import itertools as it
        left=Pm[0]; right=Pm[2]; mid=Pm[1]*k1   # v1: p via P(k1); v2: q2=k1+k2 -> P(k2)k1 ; v3: p via P(k3)
        for (x,y,w) in it.permutations(range(3)):
            sg=sp.LeviCivita(y,w,x)
            for m in range(4):
                for idx in range(4):
                    # tensor r_x[mu_y] delta(mu_x,mu_w): contract
                    val=[None]*3
                    # sum over p direction average -> left[m,mu1] right[m,mu3]
                    f=[lambda u:left[m,u],lambda u:mid[u],lambda u:right[m,u]]
                    tot+= sg*f[x](idx)*f[w](idx)*(sum(r[x][u]*f[y](u) for u in range(4)) )
        # factors: (ig)^3 * (-g i) = -g^4*i^4 = -g^4 ; a=-Sigma/p^2
        tot=sp.simplify(tot.subs(sn**2,1-c**2)); tot=sp.simplify(sp.expand(tot).subs(sn,sp.sqrt(1-c**2)))
        tot=tot.subs({k:sp.sqrt(K2),l:sp.sqrt(L2)}); tot=sp.simplify(tot.subs(c,kl/sp.sqrt(K2*L2)))
        # q1=k1: ghost lines 1/k1^2, 1/k3^2(q2=-k3). gluon 1/(K2 L2 X)
        return col,sp.factor(tot)
    col,n4=D4()
    ig=sp.together(-(col*(-1))*n4/4/(K2*L2*X)/(K2*X))
    c4=inner(sp.expand(sp.apart(sp.expand(ig),K2)) if False else sp.expand(ig)); c4v=sp.limit(sp.simplify(sp.gammasimp(c4)),e,0)
    r4=c4v/(2*e)
    if False:
        print('colour D4',col,'numerator D4',n4)
        for n,r in (('D1',r1),('D2',r2),('D3',r3),('D4',r4)): print(n,'R-pole of a:',sp.expand(r))
        print('Z2 = ',sp.expand(-(r1+r2+r3+r4)))

    return (wA,wB),sp.expand(r1),sp.expand(r2),sp.expand(r3),sp.expand(r4)

def moments(massless,fac=1):
    """integrand*(A K2^2)(B X^2), averaged over the Gaussian: list of (coef(e), powers of r, S^-1, x)"""
    r,x,u,w=sp.symbols('r x u w')  # u=kappa^2, w=kappa.l
    f=sp.expand(sp.expand(massless*K2**2*X**2).subs({K2:u+2*r*w+r**2*x,X:u+2*(1+r)*w+(1+r)**2*x,L2:x}))
    p=sp.Poly(sp.expand(f*x**2),u,w,r,x); out={}
    for (a,b,c,d),co in p.terms():
        if b%2: continue
        h=b//2; m=a+h
        val=co*sp.rf(sp.Rational(1,2),h)/sp.rf(D/2,h)*sp.rf(D/2,m)
        k=(m,c,d-2+h); out[k]=out.get(k,0)+val
    return [(k,sp.lambdify(e,sp.simplify(v*fac),'numpy')) for k,v in out.items() if sp.simplify(v)!=0]
def low(s,c):   # int_0^1 t^{s-1} e^{-ct} dt continued
    term=1/s; tot=np.zeros_like(c,dtype=complex)+term; k=0; t=np.full_like(tot,term)
    while True:
        k+=1; t=t*c/(s+k); tot+=t
        if k>30 and np.max(np.abs(t))<1e-17*np.max(np.abs(tot)): break
        if k>3000: break
    return np.exp(-c)*tot
def de(n,h):  # double exponential nodes on (0,1)
    j=np.arange(-n,n+1)*h; q=np.pi/2*np.sinh(j); v=1/(1+np.exp(-2*q)); return v,h*np.pi/2*np.cosh(j)/np.cosh(q)**2/2
H=lambda u:(1+u)*np.exp(-u)
def oneminusH(u): return np.where(u<1e-2,u**2/2-u**3/3+u**4/8-u**5/30,1-H(u))
def inner_cut(mom,ev,x,v,mode):
    """mode 'cum': integral over t in [0,1]; 'face': value at t=1. both orderings of A,B. returns array [x,v]"""
    tot=0; Dv=4-2*ev
    for a,b in ((1.,v),(v,1.)):
        S=a+b; r=-(b/S); c=x*(a*b/S)
        cache={}
        for (m,cc,d),f in mom:
            # t-power: A*B=t^2, S^{-D/2-m} , measure t dt -> t^{3-D/2-m} dt
            s=4-Dv/2-m
            if mode=='cum':
                if m not in cache: cache[m]=low(s,c)
                T=cache[m]
            else: T=np.exp(-c)
            tot=tot+f(ev)*a*b*r**cc*S**(-Dv/2-m)*x**d*T
    return tot
def tot(mom,ev,trace=None):
    Dv=4-2*ev; pre=-(1-1/Dv)/Gf(Dv/2)
    gx,gw=roots_legendre(60); v=(gx+1)/2; vw=gw/2
    # outer face
    xs=[];ws=[]
    for lo,hi in ((0,2),(2,6),(6,14),(14,30),(30,60)):
        xs.append(lo+(hi-lo)*(gx+1)/2); ws.append(gw*(hi-lo)/2)
    x=np.concatenate(xs)[:,None]; w=np.concatenate(ws)
    I=(inner_cut(mom,ev,x,v[None,:],'cum')*vw).sum(1); x=x[:,0]
    Fo=(w*x**(Dv/2-3)*3*oneminusH(x)**2*2*x**2*np.exp(-x)*I).sum()
    # inner face: x=u/(1-u)
    q,qw=de(70,0.05); vv,vw2=de(70,0.05); 
    j=np.arange(-160,161)*0.05; x=np.exp(np.clip(np.pi/2*np.sinh(j)*0.6,-50,50)); xw=0.05*np.pi/2*0.6*np.cosh(j)*x
    ok=(x>1e-14)&(x<1e14); x=x[ok]; xw=xw[ok]
    I=(inner_cut(mom,ev,x[:,None],vv[None,:],'face')*vw2).sum(1)*2
    Fi=(xw*x**(Dv/2-3)*oneminusH(x)**3*I).sum()
    return pre*(Fo+Fi)/(4*ev)
def one(ev):  # one-loop outer integral with a local insertion, three cut lines
    Dv=4-2*ev; gx,gw=roots_legendre(200); x=30*(gx+1); w=30*gw
    return -(1-1/Dv)/Gf(Dv/2)*(w*x**(Dv/2-3)*3*oneminusH(x)**2*2*x**2*np.exp(-x)).sum()/(2*ev)
def laurent(f,R=0.2,N=16):
    z=R*np.exp(2j*np.pi*np.arange(N)/N); y=np.array([f(q) for q in z]); return {k:(y*z**(-k)).mean() for k in (-3,-2,-1,0)}

gE=np.euler_gamma
def claim3():
    global GLU,GHO
    (wA,wB),r1,r2,r3,r4=exact_two_loop(); GLU,GHO=dimtrace()
    R=sp.Rational
    want=[R(9,32)/e**2-R(9,64)/e,-R(3,128)/e,R(13,16)/e**2-R(1,3)/e,-R(63,128)/e]
    ex=[sp.simplify(a-b)==0 for a,b in zip((r1,r2,r3,r4),want)]
    Z2=sp.expand(-(r1+r2+r3+r4)); okZ=sp.simplify(Z2-(R(95,96)/e-R(35,32)/e**2))==0
    # published Landau value: (gamma_3^c)_0=-9/4, (gamma_3^c)_1=-285/16 for SU(3), n_f=0 : loop factor times pole = -gamma_n
    pub= 3*R(3,4)==R(9,4) and 2*R(95,96)*9==R(285,16)
    info(f"massless lines, exact: rainbow, crossed, gluon insertion, three-gluon graph {ex}, Z2 = {Z2}")
    info(f"published ghost anomalous dimension reproduced at one and two loops (SU(3): 9/4, 285/16): {pub and okZ}")
    ghost=(L2-kl**2/K2)/(K2*X)/L2; dev=0; ctrl=None
    for name,ml,fac,Kc,exv in (('rainbow',ghost,1,.75,(9/32,-9/64)),('gluon insertion',(GLU+GHO)/L2,1/(D-1),13/6,(13/16,-1/3))):
        mom=moments(ml,fac)
        f=lambda ev,K1=Kc:np.exp(2*gE*ev)*tot(mom,ev)-K1/ev*np.exp(gE*ev)*one(ev)
        r=laurent(f); d=max(abs(r[-3]),abs(r[-2]-exv[0]),abs(r[-1]-exv[1])); dev=max(dev,d)
        info(f"source lines C_rho, {name}: 1/e^2 {r[-2].real:.10f}, 1/e {r[-1].real:.10f}, expected {exv[0]:.10f}, {exv[1]:.10f}")
        if ctrl is None:
            r0=laurent(lambda ev:np.exp(2*gE*ev)*tot(mom,ev)); ctrl=abs(r0[-1]-exv[1])
    info(f"negative control, no subdivergence counterterm: 1/e coefficient off by {ctrl:.3f}")
    report(3,all(ex) and okZ and pub and dev<1e-8 and ctrl>1e-2,"two-loop ghost counterterm: nested graphs with the cut-off source lines have the same MS-bar poles as massless lines, total 95/96 and -35/32 (floating point check of Theorem A at two loops, the all-order statement rests on proof.md)")

# ---------------------------------------------------------------- claim 4: infrared limit
def gl(n,a,b):
    x,w=np.polynomial.legendre.leggauss(n); return (b-a)*(x+1)/2+a,(b-a)*w/2
D34=3.4
def IT(T,n=40):
    # scale all alpha by T: a=T*u, u in[0,1]. I= T^4 T^{-D34} int (4pi)^{-D34}(b1+b2)^{-D34/2} M^{-D34/2} exp(-1/(4 T M)), M=c1+c2+b1b2/(b1+b2)
    # s=c1+c2 density w(s)=s (s<1), 2-s. b1=t, b2=t v, v in[0,1], times 2
    tot=0
    h=0.05; j=np.arange(-110,111)*h; v=1/(1+np.exp(-np.pi*np.sinh(j))); wv=h*np.pi*np.cosh(j)*v*(1-v)
    j=np.arange(-88,75)*h; q=np.pi/2*np.sinh(j); t=1/(1+np.exp(-2*q)); wt=h*np.pi/2*np.cosh(j)/np.cosh(q)**2/2
    ss=[];ws=[]
    # s from 0..1 log-scaled and 1..2
    L,wL=gl(200,math.log(1e-3/T),0); ss.append(np.exp(L)); ws.append(wL*np.exp(L)*np.exp(L))
    s2,w2=gl(60,1,2); ss.append(s2); ws.append(w2*(2-s2))
    s=np.concatenate(ss); w=np.concatenate(ws)
    for vi,wi in zip(v,wv):
        if wi<1e-18: continue
        M=s[:,None]+t[None,:]*vi/(1+vi)
        f=t[None,:]**(1-D34/2)*(1+vi)**(-D34/2)*M**(-D34/2)*np.exp(-1/(4*T*M))
        tot+=2*wi*(w@f@wt)
    return T**(4-D34)*(4*np.pi)**(-D34)*tot
# massless value: B(q)=Gf(1,1)(q^2)^{D34/2-2}/(4pi)^{D34/2}; FT of (q^2)^{-a}: Gamma(D34/2-a)/(4^a pi^{D34/2}Gamma(a)) x^{2a-D34}
g_m=Gf(D34/2-1)**2*Gf(2-D34/2)/Gf(D34-2)/(4*np.pi)**(D34/2); a_m=4-D34/2
exact_m=g_m*Gf(D34/2-a_m)/(4**a_m*np.pi**(D34/2)*Gf(a_m))

def bubble(xs,norm=None):
    """renormalized transverse one-loop polarization with cut lines (gluon plus ghost loop) + (13/6) log x"""
    glu,gho=dimtrace(); mg=moments((glu+gho)/L2,1/(D-1) if norm is None else norm); h=0.05; v,w=de(75,h); out=[]
    for x in xs:
        f=lambda ev:np.exp(gE*ev)*((inner_cut(mg,ev,np.array([[x]]),v[None,:],'cum')*w).sum()/Gf(1.0))
        r=laurent(f,R=0.2,N=16); out.append((r[-1].real,r[0].real+13/6*math.log(x)))
    return out
def separated_correlation(rhos,x=1.0,eq_shift=0.0):
    """order g^2 correction to the trace of <A_i(x) A_i(0)>/3 (gluon and ghost loop) with cut lines, minus the massless MS-bar value, mu=1.
       The value at finite rho is taken at e=0 first. kernel: (1-H)^2 R/q^2, massless: (97/36-(13/6) log q^2)/q^2."""
    from scipy.interpolate import CubicSpline
    from scipy.special import j1
    lg=np.linspace(math.log(1e-3),math.log(900.),70); dev=np.array([b-97/36 for _,b in bubble(np.exp(lg))])
    xs=np.exp(lg); sp1=CubicSpline(lg,dev*xs)          # dev(x) x is bounded
    def d(X):
        L=np.log(X); return np.where(X>900,sp1(lg[-1]),sp1(np.clip(L,lg[0],lg[-1])))/X
    out=[]
    for rho in rhos:
        # q from 0 to qmax. the difference decays like 1/(rho^2 q^4) times q^2 J1: use u=rho q up to 400 and Gauss panels
        tot=0
        ed=np.concatenate([[0],np.geomspace(1e-2,3,12),np.arange(4,400*max(1,1.0),1.5)]); g,w=roots_legendre(12)
        for a,b in zip(ed[:-1],ed[1:]):
            u=a+(b-a)*(g+1)/2; q=u/rho; X=u*u; m=97/36-13/6*np.log(q*q)
            f=oneminusH(X)**2*(m+d(X)+eq_shift)-m
            tot+=((b-a)/2/rho*w*j1(q*x)*f).sum()
        out.append(tot/(4*math.pi**2*x))
    return out
def graph_lemma(n=80):
    # Lemma 3(c) and the claim L_j<L of Lemma 4 on random connected multigraphs with k pinned points
    R=random.Random(5)
    def comp(V,ed):
        p=list(range(V))
        def f(x):
            while p[x]!=x: x=p[x]
            return x
        for a,b in ed: p[f(a)]=f(b)
        return [f(x) for x in range(V)]
    nc=lambda V,ed: len(set(comp(V,ed)))
    lo=lambda V,ed: len(ed)-V+nc(V,ed)
    good=0; bridged=0; viol=0; violb=0; Umin=Fr(10**9); spread=0.; ferr=Fr(0)
    while good<n:
        k=R.choice([2,2,3]); V=k+R.randint(0,2); E=R.randint(V-1,V+2)
        ed=[(R.randrange(V),R.randrange(V)) for _ in range(E)]
        if nc(V,ed)!=1: continue
        Vs=V-k+1; st=lambda l: [(max(a-k+1,0),max(b-k+1,0)) for a,b in l]
        br=any(nc(Vs,st(ed[:i]+ed[i+1:]))>1 for i in range(E)); es=st(ed)
        L=[lo(Vs,es[:j]) for j in range(1,E+1)]
        js=next(j for j in range(1,E+1) if len(set(comp(V,ed[:j])[:k]))<k)
        v=sum(L[j-1]>=L[-1] for j in range(js,E))
        if br: bridged+=1; violb+=v>0; continue
        good+=1; viol+=v
        x=[[Fr(R.randint(-9,9)) for _ in range(4)] for _ in range(k)]
        if any(x[i]==x[j] for i in range(k) for j in range(i)): good-=1; continue
        W=[]
        for _ in range(4):
            t=[Fr(1,R.choice([1,2,5,30,400])) for _ in range(E)]; a=[math.prod(t[i:]) for i in range(E)]
            U=sum(math.prod(a[i] for i in range(E) if i not in T) for T in itertools.combinations(range(E),Vs-1) if nc(Vs,[es[i] for i in T])==1)
            Umin=min(Umin,U/math.prod(t[j]**L[j] for j in range(E)))
            N=Fr(0)
            for T in itertools.combinations(range(E),V-k+1):
                c=comp(V,[ed[i] for i in T])
                if len(set(c))==k-1 and len(set(c[:k]))==k-1:
                    i,j=[(i,j) for i in range(k) for j in range(i) if c[i]==c[j]][0]
                    N+=math.prod(a[e] for e in range(E) if e not in T)*sum((p-q)**2 for p,q in zip(x[i],x[j]))
            S=N/(4*U)
            M=sp.zeros(V,V)
            for (u,w),ae in zip(ed,a):
                g=sp.Rational(ae.denominator,ae.numerator); M[u,u]+=g; M[w,w]+=g; M[u,w]-=g; M[w,u]-=g
            A=M[:k,:k]-(M[:k,k:]*M[k:,k:].inv()*M[k:,:k] if V>k else sp.zeros(k,k))
            X=sp.Matrix(k,4,lambda i,j:sp.Rational(int(x[i][j]))); S2=(X.T*A*X).trace()/4
            ferr=max(ferr,abs(S-Fr(int(S2.p),int(S2.q)))); W.append(S*a[js-1])
        spread=max(spread,float(max(W)/min(W)))
    return good,bridged,viol,violb,Umin,spread,ferr
def domain_lemma(n=600,seed=11):
    # explicit exponents nu = al*mean(1_{E\T}) + be*mean(1_{E\F}) of Lemma 4a, all subsets c, exact
    R=random.Random(seed)
    def comp(V,ed):
        p=list(range(V))
        def f(x):
            while p[x]!=x: x=p[x]
            return x
        for a,b in ed: p[f(a)]=f(b)
        return [f(x) for x in range(V)]
    res={}
    for case in 'MP':
        good=bad=vg=sb=0
        while good+bad<n:
            k=R.choice([2,2,3]); V=k+R.randint(0,2); E=R.randint(max(1,V-1),V+2)
            ed=[(R.randrange(V),R.randrange(V)) for _ in range(E)]
            if len(set(comp(V,ed)))!=1: continue
            Vs=V if case=='M' else V-k+1
            es=ed if case=='M' else [(max(a-k+1,0),max(b-k+1,0)) for a,b in ed]
            rk=lambda c: Vs-len(set(comp(Vs,[es[i] for i in c])))
            conn=lambda c,V=V: (lambda q: len(set(q[:k]))==1 if case=='M' else len(set(q[:k]))<k)(comp(V,[ed[i] for i in c]))
            L=lambda c: len(c)-rk(c)
            A=range(E); LL=L(A)
            Ts=[T for T in itertools.combinations(A,Vs-1) if rk(T)==Vs-1]
            if case=='M':   # 2-forests with external vertices in both parts
                Fs=[F for F in (itertools.combinations(A,V-2) if V>=2 else []) if rk(F)==V-2 and len(set(comp(V,[ed[i] for i in F])[:k]))==2]
            else:           # k-1 components, exactly two points together
                Fs=[F for F in itertools.combinations(A,V-k+1) if (lambda q: len(set(q))==k-1 and len(set(q[:k]))==k-1)(comp(V,[ed[i] for i in F]))]
            al,be=Fr(R.randint(1,5)),Fr(R.randint(1,5)); h=al+be
            nu=[al*Fr(sum(e not in T for T in Ts),len(Ts))+be*Fr(sum(e not in F for F in Fs),len(Fs)) for e in A]
            ok= sum(nu)-h*LL==(be if case=='M' else -be)
            for r in range(1,E):
                for c in itertools.combinations(A,r):
                    s=sum(nu[e] for e in c)-h*L(c); rest=sum(nu)-h*LL-s
                    if (rest>=0 if conn(c) else s<=0): ok=False
            if case=='M' and not conn(A): ok=False
            # independent criterion: every line lies on a simple path between two external vertices
            used=set()
            def walk(v,seen,path,s0):
                if v<k and v!=s0: used.update(path); return
                for i,(a,b) in enumerate(ed):
                    for x,y in ((a,b),(b,a)):
                        if x==v and y not in seen: walk(y,seen|{y},path+[i],s0)
            for s0 in range(k): walk(s0,{s0},[],s0)
            if len(used)==E: good+=1; vg+= not ok
            else: bad+=1; sb+= not ok
        res[case]=(good,vg,bad,sb)
    return res
def claim4():
    dl=domain_lemma()
    info('explicit convergence domain (Lemma 4a), exact, all subsets of lines: '+', '.join(f'case {c}: {v[0]} graphs without scaleless lines, {v[1]} violations' for c,v in dl.items()))
    info('negative control, graphs with a scaleless line: '+', '.join(f'case {c}: {v[3]} of {v[2]} violate the strict inequalities' for c,v in dl.items()))
    okd=all(v[0]>50 and v[1]==0 and v[2]>50 and v[3]==v[2] for v in dl.values())
    good,brd,viol,violb,Umin,spread,ferr=graph_lemma()
    info(f"graph lemma, {good} random graphs with 2 or 3 pinned points, exact: smallest U~ {float(Umin):.3f} (at least 1), forest formula error {ferr}, largest ratio of W values {spread:.2f}, violations of L_j<L: {viol}")
    info(f"negative control, {brd} graphs with a line of momentum zero: {violb} of them violate L_j<L, so excluding them is needed")
    okg=viol==0 and Umin>=1 and ferr==0 and spread<100 and violb>0
    Ts=np.array([10*1.7**i for i in range(9)]); y=np.array([IT(T) for T in Ts])
    ex=[0]+[0.6-k for k in range(4)]+[-0.7-k for k in range(4)]
    A=np.array([[T**s for s in ex] for T in Ts]); sc=np.abs(A).max(0); c=np.linalg.solve(A/sc,y)/sc; rel=abs(c[0]/exact_m-1)
    info(f"two-loop pinned scalar graph at D=3.4: cut integral grows from {y[0]:.4f} to {y[-1]:.4f}, constant term {c[0]:.8f}, massless value {exact_m:.8f}")
    xs=(25.,100.,400.); b=bubble(xs); dv=[r-97/36 for _,r in b]
    info("polarization with cut lines (gluon loop plus ghost loop, the seagull adds a multiple of 1/(rho^2 p^2) and is left out): "+", ".join(f"rho^2 p^2={x:.0f}: deviation from 97/36 is {d:.6f}" for x,d in zip(xs,dv)))
    rate=[d*x for d,x in zip(dv,xs)]; ctrl=bubble((400.,),sp.Rational(1,3))[0][1]-97/36-dv[2]
    info("deviation times rho^2 p^2: "+", ".join(f"{r:.4f}" for r in rate)+f", pole {b[0][0]:.10f} (13/6)")
    info(f"negative control, projector normalized by 1/3 instead of 1/(D-1): finite part shifts by {ctrl:.6f} (-13/9 expected), so the test sees order-e tensor algebra")
    rh=(4.,8.,16.,32.); sc_=separated_correlation(rh); mless=(97/36+13/6*(2*np.euler_gamma-2*math.log(2)))/(4*math.pi**2)
    bad=separated_correlation((32.,),eq_shift=1.0)[0]
    info(f"separated points, order g^2 of <A A> at |x|=1: massless value {mless:.6f}, cut minus massless at rho=4,8,16,32: "+", ".join(f"{v:.6f}" for v in sc_)+f", times rho: "+", ".join(f"{v*q:.4f}" for v,q in zip(sc_,rh)))
    info(f"negative control, finite part shifted by 1: difference {bad:.6f} at rho=32")
    okx=all(abs(sc_[i+1])<0.6*abs(sc_[i]) for i in range(3)) and abs(sc_[3])<2e-3 and abs(bad)>1e-2
    ok=okd and okg and okx and rel<1e-5 and all(abs(p-13/6)<1e-9 for p,_ in b) and abs(dv[2])<abs(dv[1])<abs(dv[0]) and abs(dv[2])<0.03 and max(map(abs,rate))<20 and abs(ctrl+13/9)<1e-6
    report(4,ok,"tests of Lemmas 3, 4 and 4a and Theorem B: convergence domain and sector factorization on random graphs, constant term of the large cut-off expansion equals the massless value, and the renormalized polarization with cut lines tends to 97/36 with error of order 1/(rho^2 p^2), and the order g^2 correlation at separated points tends to its massless value (floating point, the all-order statement and the C^X and OPE corollary rest on proof.md)")
def claim5():
    r,f,L=sp.symbols('r f L'); u=1-e/2   # lift by the factor D/4
    bare=(r/e+f)*sp.exp(-e*L); ser_=lambda h:sp.expand(sp.series(h,e,0,1).removeO())
    fin=lambda h:ser_(h).coeff(e,0)
    d=sp.simplify(fin(u*bare)-fin(bare)); ok1= d==-r/2 and not d.has(L)
    z2=sp.simplify(fin((1-e)*bare)-fin(bare))
    info(f"lift by D/4 instead of 1: finite one-loop difference {d}, independent of the scale L. Negative control, lift by (D-2)/2: {z2}, different")
    report(5,ok1 and z2!=d,"one-loop example of Theorem C: two D-dimensional lifts of one operator differ by a finite scale-independent multiple (exact, the general statement rests on proof.md)")
if __name__=='__main__':
    for f in (claim1,claim2,claim3,claim4,claim5): f()
    print(f"ALL CLAIMS {'PASS' if len(RES)==5 and all(RES.values()) else 'FAIL'}, {time.time()-T0:.0f} s, Python {sys.version.split()[0]}, numpy {np.__version__}, sympy {sp.__version__}, mpmath {mp.__version__}")
    sys.exit(0 if len(RES)==5 and all(RES.values()) else 1)
