#!/usr/bin/env python3
"""Checker for: two Bell pairs attain the Bayesian Nagaoka-Hayashi bound.
Standard library, mpmath, numpy, sympy.  Run: python3 -I verify.py
Exact parts use Fractions, sympy or the field Q(sqrt5).  The enclosure of the value uses Fraction intervals."""
import sys, random, itertools
from fractions import Fraction as Fr
import numpy as np, sympy as sp, mpmath as mp

OK = {}
def claim(n, good, text):
    OK[n] = bool(good); print("CLAIM %d: %s  %s" % (n, "PASS" if good else "FAIL", text), flush=True)
def sub(good, text):
    print("   [%s] %s" % ("ok" if good else "BAD", text), flush=True); return bool(good)

R3, R4 = range(3), range(4)
eps = {(0,1,2):1,(1,2,0):1,(2,0,1):1,(0,2,1):-1,(2,1,0):-1,(1,0,2):-1}
ep = lambda i,j,k: eps.get((i,j,k),0)

# ---------- small exact matrix kit ----------
def zeros(n,m): return [[Fr(0)]*m for _ in range(n)]
def add(*Ms): return [[sum(x) for x in zip(*rows)] for rows in zip(*Ms)]
def scal(a,M): return [[a*x for x in r] for r in M]
def tr(M): return [list(c) for c in zip(*M)]
def mul(A,B):
    Bt=[[(k,x) for k,x in enumerate(r) if x] for r in B]; m=len(B[0]); out=[]
    for r in A:
        o=[Fr(0)]*m
        for k,x in enumerate(r):
            if x:
                for j,y in Bt[k]: o[j]+=x*y
        out.append(o)
    return out
def eye(n): return [[Fr(int(i==j)) for j in range(n)] for i in range(n)]
def trace(M): return sum(M[i][i] for i in range(len(M)))
def outer(u,v): return [[a*b for b in v] for a in u]
def psd(M):
    """exact test of positive semidefiniteness by symmetric elimination"""
    M=[r[:] for r in M]; n=len(M)
    for i in range(n):
        for j in range(n):
            if M[i][j]!=M[j][i]: return False
    for k in range(n):
        d=M[k][k]
        if d<0: return False
        nz=[j for j in range(k+1,n) if M[k][j]]
        if d==0:
            if nz: return False
            continue
        for i in nz:
            f=M[k][i]/d
            for j in nz: M[i][j]-=f*M[k][j]
    return True

# rational projectors on R^4 x R^4, index 4i+j
def vec(d):
    v=[Fr(0)]*16
    for (i,j),x in d.items(): v[4*i+j]=Fr(x)
    return v
vA=vec({(0,0):1}); vB=vec({(1,1):1,(2,2):1,(3,3):1})                       # b = vB/sqrt3
vS=[vec({(0,i):1,(i,0):1}) for i in (1,2,3)]; vO=[vec({(0,i):1,(i,0):-1}) for i in (1,2,3)]   # /sqrt2
vV=[vec({(2,3):1,(3,2):-1}),vec({(3,1):1,(1,3):-1}),vec({(1,2):1,(2,1):-1})]                  # /sqrt2
Pa=outer(vA,vA); Pb=scal(Fr(1,3),outer(vB,vB)); P0=add(Pa,Pb)
pr=lambda L: scal(Fr(1,2),add(*[outer(x,x) for x in L]))
Ps,Po,Pv=pr(vS),pr(vO),pr(vV)
SW=[[Fr(int(i//4==j%4 and i%4==j//4)) for j in range(16)] for i in range(16)]
Pq=add(scal(Fr(1,2),add(eye(16),SW)),scal(-1,Ps),scal(-1,P0))
SEC={'0':P0,'s':Ps,'q':Pq,'o':Po,'v':Pv}
def gen(k):   # rotation generator J_k on R^4 x R^4 (e_k x .)
    E=zeros(4,4)
    for i in R3:
        for j in R3: E[i+1][j+1]=Fr(ep(k,j,i))
    G=zeros(16,16)
    for i,j,l in itertools.product(R4,R4,R4):
        G[4*i+l][4*j+l]+=E[i][j]; G[4*l+i][4*l+j]+=E[i][j]
    return G
J=[gen(k) for k in R3]

# ---------- CLAIM 1: model and structure ----------
def smom(a):   # mean of n1^a1 n2^a2 n3^a3 over the unit sphere
    if any(x%2 for x in a): return Fr(0)
    df=lambda m: 1 if m<=0 else m*df(m-2)
    N=sum(a); return Fr(df(a[0]-1)*df(a[1]-1)*df(a[2]-1), df(N+1))
def poly_AB(c,s,r,h,l4,one):
    """A and B_i of one shell |theta|=r from the definition. h=1-lam, l4=lam/4. Works for symbols and Fractions."""
    A=[[0]*16 for _ in range(16)]; B=[[[0]*16 for _ in range(16)] for _ in R3]
    def uu(idx,extra=None):
        co=one; a=[0,0,0]
        for i in idx:
            if i==0: co=co*c
            else: co=co*s; a[i-1]+=1
        if extra is not None: a[extra]+=1
        m=smom(a)
        return 0 if m==0 else co*(sp.Rational(m.numerator,m.denominator) if isinstance(one,sp.Basic) else m)
    for i,j,k,l in itertools.product(R4,repeat=4):
        for t in (None,0,1,2):
            x=h*h*uu((i,k,j,l),t)
            if j==l: x=x+h*l4*uu((i,k),t)
            if i==k: x=x+h*l4*uu((j,l),t)
            if i==k and j==l and t is None: x=x+l4*l4
            if t is None: A[4*i+j][4*k+l]=x
            else: B[t][4*i+j][4*k+l]=r*x
    return A,B
def scalars(m,h,l4):
    """closed forms from moments m=(C2,C4,T1,T3). beta=(sqrt2/3)(p1,p2/sqrt3), b2=(sqrt2/3)p3, Aab off-diagonal X/sqrt3"""
    C2,C4,T1,T3=m; S2=1-C2; X=C2-C4; S4=1-2*C2+C4; H=h*h; k=h*l4; w=l4*l4; th=Fr(1,3) if not isinstance(h,sp.Basic) else sp.Rational(1,3)
    return dict(Aaa=H*C4+2*k*C2+w, Abb=H*S4*th+2*k*S2*th+w, X=H*X, As=2*H*X*th+k*(C2+S2*th)+w,
        A2=2*H*S4*th/5+2*k*S2*th+w, Ao=k*(C2+S2*th)+w, Ae=2*k*S2*th+w,
        p1=H*T3+k*T1, p2=H*(T1-T3)+k*T1, p3=2*H*(T1-T3)/5+k*T1, bt=k*T1*th)
def structured(d):
    """A and B_i rebuilt from the scalars, all entries rational in them"""
    add2=lambda *M:[[sum(x) for x in zip(*r)] for r in zip(*M)]
    sc=lambda a,M:[[a*x for x in r] for r in M]
    q=lambda n,m: (sp.Rational(n,m) if isinstance(d['As'],sp.Basic) else Fr(n,m))
    con=(lambda M:[[sp.Rational(x.numerator,x.denominator) for x in r] for r in M]) if isinstance(d['As'],sp.Basic) else (lambda M:M)
    out=lambda u,v: con(outer(u,v))
    A=add2(sc(d['Aaa'],con(Pa)),sc(d['Abb'],con(Pb)),sc(d['X']*q(1,3),add2(out(vA,vB),out(vB,vA))),
        sc(d['As'],con(Ps)),sc(d['A2'],con(Pq)),sc(d['Ao'],con(Po)),sc(d['Ae'],con(Pv)))
    B=[]
    for i in R3:
        # <a|B_i|s_i>=sqrt2 p1/3 , s_i=vS/sqrt2 ; <b|B_i|s_i>=sqrt2 p2/(3 sqrt3)
        G=add2(sc(d['p1']*q(1,3),out(vA,vS[i])),sc(d['p2']*q(1,9),out(vB,vS[i])))
        # <T|B_i|s_j>=b2 T_ij with b2=sqrt2 p3/3 : sum_j b2 proj(e_i o e_j) s_j^T
        for j in R3:
            t=vec({(i+1,j+1):Fr(1,2)}); t2=vec({(j+1,i+1):Fr(1,2)}); t=[x+y for x,y in zip(t,t2)]
            if i==j: t=[x-y/3 for x,y in zip(t,vB)]
            G=add2(G,sc(d['p3']*q(1,3),out(t,vS[j])))
        for j in R3:
            for k in R3:
                if ep(i,j,k): G=add2(G,sc(d['bt']*q(1,2)*ep(i,j,k)*SGN,out(vO[j],vV[k])))
        B.append(add2(G,[list(x) for x in zip(*G)]))
    return A,B
SGN=1
def check1():
    good=True
    # Bell basis f_0=|Phi>, f_j=-i(1 x sigma_j)|Phi>, exact in Gaussian integers (vectors times sqrt2)
    sig=[np.array([[0,1],[1,0]],object),np.array([[0,-1j],[1j,0]],object),np.array([[1,0],[0,-1]],object)]
    Phi=np.array([1,0,0,1],object); I2=np.array([[1,0],[0,1]],object)
    F=[Phi]+[-1j*np.kron(I2,s).dot(Phi) for s in sig]
    gram=[[sum(complex(x).conjugate()*y for x,y in zip(f,g)) for g in F] for f in F]
    good&=sub(all(gram[i][j]==2*(i==j) for i in R4 for j in R4),"Bell vectors f_0..f_3 orthonormal, so (1 x U)|Phi> = cos r f_0 + sin r sum n_j f_j")
    # the channel itself, with a matrix exponential, for random theta
    rng=np.random.default_rng(3); err=0
    from numpy.linalg import eigh
    Fm=np.array([[complex(x) for x in f] for f in F]).T/2**.5; Pd=np.outer(Phi.astype(float),Phi.astype(float))/2
    for _ in range(20):
        th=rng.normal(size=3); lam=rng.uniform(); r=np.linalg.norm(th); H=sum(t*np.array(s,complex) for t,s in zip(th,sig))
        w,V=eigh(H); U=(V*np.exp(-1j*w))@V.conj().T; rho=np.zeros((4,4),complex)
        for i in range(2):
            for j in range(2):
                T=Pd[2*i:2*i+2,2*j:2*j+2]; rho[2*i:2*i+2,2*j:2*j+2]=(1-lam)*U@T@U.conj().T+lam*np.trace(T)*np.eye(2)/2
        u=np.r_[np.cos(r),np.sin(r)*th/r]; err=max(err,abs(Fm.conj().T@rho@Fm-((1-lam)*np.outer(u,u)+lam*np.eye(4)/4)).max())
    good&=sub(err<1e-13,"one-pair state equals (1-lam) u u^T + lam/4 in that basis, 20 random channels, error %.1e"%err)
    c,s,r,h=sp.symbols('c s r h'); l4=(1-h)/4
    A,B=poly_AB(c,s,r,h,l4,sp.Integer(1))
    d=scalars((c**2,c**4,r*s*c,r*s*c**3),h,l4); red=lambda e: sp.rem(sp.expand(e),s**2+c**2-1,s)
    A2,B2=structured(d)
    bad=sum(red(A[i][j]-A2[i][j])!=0 for i in range(16) for j in range(16))
    badB=sum(red(B[t][i][j]-B2[t][i][j])!=0 for t in R3 for i in range(16) for j in range(16))
    good&=sub(bad==0 and badB==0,"block structure and closed forms of A, B_i: 1024 exact polynomial identities in (c,s,r,lam)")
    d['p3']=d['p2']; _,B3=structured(d)
    good&=sub(any(red(B[t][i][j]-B3[t][i][j])!=0 for t in R3 for i in range(16) for j in range(16)),"negative control: a wrong closed form for b2 is detected")
    return good

# ---------- CLAIM 2: completeness ----------
class Q5:
    __slots__=('a','b')
    def __init__(s,a,b=0): s.a=Fr(a); s.b=Fr(b)
    def __add__(s,o): o=o if isinstance(o,Q5) else Q5(o); return Q5(s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __mul__(s,o): o=o if isinstance(o,Q5) else Q5(o); return Q5(s.a*o.a+5*s.b*o.b,s.a*o.b+s.b*o.a)
    __rmul__=__mul__
    def __eq__(s,o): o=o if isinstance(o,Q5) else Q5(o); return s.a==o.a and s.b==o.b
def ico():   # 12 vertices times sqrt(1+phi^2), and 1/(1+phi^2)=(5-sqrt5)/10
    g=Q5(Fr(1,2),Fr(1,2)); V=[]
    for x in (1,-1):
        for y in (1,-1):
            a,b,z=Q5(x),y*g,Q5(0); V+=[(z,a,b),(a,b,z),(b,z,a)]
    return V,Q5(Fr(1,2),Fr(-1,10))
def fullsum(V,nn):
    """exact sum of the 25 elements, block by block, as 16x16 matrices over Q(sqrt5). The parameters c, alpha, gamma and the
    signs only multiply whole blocks, so the result holds for all of them."""
    o16=lambda u,v:[[x*y for y in v] for x in u]; Z=lambda:[[Q5(0)]*16 for _ in range(16)]
    ad=lambda A,B:[[x+y for x,y in zip(r,s)] for r,s in zip(A,B)]; eq=lambda A,B:all(x==y for r,s in zip(A,B) for x,y in zip(r,s))
    lin=lambda m,F:[sum((m[i]*F[i][k] for i in R3),Q5(0)) for k in range(16)]
    S=dict(ss=Z(),qq=Z(),oo=Z(),vv=Z(),as_=Z(),bs=Z(),aq=Z(),bq=Z(),sq=Z(),ov=Z())
    for n in V:
        s=lin(n,vS); q=[Q5(0)]*16                      # s(n) times sqrt2/sqrt(nn), q = nn^T/|n|^2 - 1/3
        for i in R3:
            for j in R3: q[4*i+j+5]=nn*n[i]*n[j]+(Fr(-1,3) if i==j else 0)
        S['ss']=ad(S['ss'],o16(s,s)); S['qq']=ad(S['qq'],o16(q,q)); S['sq']=ad(S['sq'],o16(s,q))
        for key,u,w in (('as_',vA,s),('bs',vB,s),('aq',vA,q),('bq',vB,q)): S[key]=ad(S[key],o16(u,w))
        # sum over an orthonormal basis e of the plane orthogonal to n of o(e)o(e)^T, v(nxe)v(nxe)^T, o(e)v(nxe)^T
        for i in R3:
            for j in R3:
                P=(-1)*nn*n[i]*n[j]+int(i==j); C=sum((ep(j,k,i)*n[k] for k in R3),Q5(0))   # sum_e e_i (n x e)_j
                S['oo']=ad(S['oo'],[[P*x for x in r] for r in o16(vO[i],vO[j])]); S['vv']=ad(S['vv'],[[P*x for x in r] for r in o16(vV[i],vV[j])])
                S['ov']=ad(S['ov'],[[C*x for x in r] for r in o16(vO[i],vV[j])])
    sc=lambda a,M:[[a*x for x in r] for r in M]
    return (eq(sc(Fr(3,24)*nn,S['ss']),Ps) and eq(sc(Fr(3,2)*5*Fr(1,12),S['qq']),Pq) and eq(sc(Fr(1,16),S['oo']),Po) and eq(sc(Fr(1,16),S['vv']),Pv)
            and all(eq(S[k],Z()) for k in ('as_','bs','aq','bq','sq','ov')))
def check2(corrupt=False):
    V,nn=ico(); good=True; w=[1]*12
    if corrupt: w[0]=2
    mean=lambda f: Fr(1,12)*sum((wi*f(v) for wi,v in zip(w,V)),Q5(0))
    d=lambda i,j:int(i==j); I=list(itertools.product(R3,repeat=2))
    e0=all(mean(lambda v:v[i]*v[i2]*v[j])==0 and mean(lambda v:v[i])==0 for i in R3 for i2 in R3 for j in R3)
    e2=all(nn*mean(lambda v:v[i]*v[j])==Fr(d(i,j),3) for i,j in I)
    e4=all(nn*nn*mean(lambda v:v[i]*v[j]*v[k]*v[l])==Fr(d(i,j)*d(k,l)+d(i,k)*d(j,l)+d(i,l)*d(j,k),15) for i,j in I for k,l in I)
    if corrupt: return e0 and e2 and e4
    good&=sub(e0 and e2 and e4,"icosahedron means of n, n n, n n n, n n n n equal the sphere means, exact in Q(sqrt5)")
    # with these means: 5*(3/2)*mean (nn-1/3)(nn-1/3)^T = P_q, 3 mean s(n)s(n)^T = P_s, (3/2) mean (1-nn) = 1
    T=zeros(16,16)
    for i,j in I:
        for k,l in I: T[4*i+j+5][4*k+l+5]=Fr(15,2)*(Fr(d(i,j)*d(k,l)+d(i,k)*d(j,l)+d(i,l)*d(j,k),15)-Fr(d(i,j)*d(k,l),9))
    good&=sub(T==Pq,"averaged spin-2 part of the seed is the projector P_q, exact")
    good&=sub(add(P0,Ps,Pq,Po,Pv)==eye(16) and all(mul(SEC[x],SEC[y])==(SEC[x] if x==y else zeros(16,16)) for x in SEC for y in SEC),"five sector projectors are orthogonal and sum to 1, exact")
    good&=sub(fullsum(V,nn),"all blocks of the sum of the 25 elements: P_s, (gamma/5)P_q, P_o, P_v and zero cross blocks, exact, so the sum is 1 for all c, alpha, gamma, signs")
    good&=sub(not fullsum(V[1:]+V[1:2],nn),"negative control: replacing one vertex by a copy of another breaks the sum")
    good&=sub(not check2(True),"negative control: a corrupted weight breaks the moment identities")
    return good

# ---------- CLAIM 3: dual point ----------
def moments(shells):
    return tuple(sum(w*f(r,c,s) for w,r,c,s in shells) for f in (lambda r,c,s:c*c,lambda r,c,s:c**4,lambda r,c,s:r*s*c,lambda r,c,s:r*s*c**3))
def gfun(d,mu):
    """g(mu), rational in the scalars: beta^T(A+mu)^-1 beta = (2/9)(D p1^2 -2 X p1 p2/3 + Aa p2^2/3)/det"""
    a,b=d['Aaa']+mu,d['Abb']+mu; det=a*b-d['X']*d['X']/3
    q=Fr(2,9)*(b*d['p1']*d['p1']-Fr(2,3)*d['X']*d['p1']*d['p2']+a*d['p2']*d['p2']/3)/det
    return 4*q+Fr(40,3)*Fr(2,9)*d['p3']*d['p3']/(5*d['A2']+3*d['As']-mu)+4*d['bt']*d['bt']/(d['Ao']+d['Ae'])
def dual(d,A,B,mu,useC=True):
    """rational 64x64 slack S and Y"""
    As,A2,Ao,Ae=(d[k] for k in ('As','A2','Ao','Ae')); nu=(1-mu/As)/2
    Kop=add(scal(As*nu/3,Ps),scal(-A2/6,Pq),scal(-Ao/3,Po),scal(-Ae/3,Pv)); JK=[mul(J[k],Kop) for k in R3]
    K=[[add(*[scal(Fr(ep(k,i,j)),JK[k]) for k in R3]) for j in R3] for i in R3]
    a,b,X=d['Aaa']+mu,d['Abb']+mu,d['X']; det=a*b-X*X/3
    # N=(A+mu)^{-1} on span(a,b): off-diagonal -X/sqrt3/det
    ab=add(outer(vA,vB),outer(vB,vA)); N=scal(1/det,add(scal(b,Pa),scal(a,Pb),scal(-X/3,ab)))
    A0=mul(P0,mul(A,P0)); p,w=Fr(3,2)*A2,Fr(3,5)*As*(1+nu)
    Xd=[]; okC=True
    for i in R3:
        BP=mul(P0,mul(B[i],Ps))
        x=scal(2,mul(A0,mul(N,BP))); y=tr(scal(2*mu,mul(N,BP)))
        if not useC: x,y=BP,tr(BP)
        sq=mul(Pq,mul(B[i],Ps)); ov=mul(Pv,mul(B[i],Po))
        m=add(x,y,scal(2*p/(p+w),sq),scal(2*w/(p+w),tr(sq)),scal(2*Ae/(Ao+Ae),ov),scal(2*Ao/(Ao+Ae),tr(ov)))
        okC&=scal(Fr(1,2),add(m,tr(m)))==B[i]; Xd.append(scal(Fr(1,3),m))
    okK=all(K[i][j]==scal(-1,K[j][i]) and K[i][j]==scal(-1,tr(K[i][j])) for i in R3 for j in R3)
    # explicit Y
    z=scal(Fr(1,1),mul(N,mul(P0,mul(B[0],Ps)))); zz=mul(z,tr(z))          # y y^T with y=(A+mu)^{-1} beta
    b22=Fr(2,9)*d['p3']**2; bt2=d['bt']**2
    ayy=trace(mul(A0,zz))
    Y=add(scal(-4*mu,zz),scal(-(4*ayy+4*p*b22/(p+w)**2)/3,Ps),scal(-4*w*b22/(p+w)**2/5,Pq),
          scal(-4*Ae*bt2/(Ao+Ae)**2/3,Po),scal(-4*Ao*bt2/(Ao+Ae)**2/3,Pv))
    S=zeros(64,64)
    for i in R3:
        for j in R3:
            for r in range(16):
                for c in range(16): S[16*i+r][16*j+c]=K[i][j][r][c]+(A[r][c]/3 if i==j else 0)
        for r in range(16):
            for c in range(16): S[16*i+r][48+c]=-Xd[i][r][c]; S[48+c][16*i+r]=-Xd[i][r][c]
    for r in range(16):
        for c in range(16): S[48+r][48+c]=-Y[r][c]
    return S,Y,okC,okK
def rshell(rng):
    a,b=rng.randint(1,9),rng.randint(1,9); n=a*a+b*b
    return Fr(rng.randint(1,30),10),Fr(a*a-b*b,n),Fr(2*a*b,n)
def LS():
    """L.S on R^3 x R^16 is -sum_k J3_k x J_k. exact annihilating polynomials give its eigenvalues on each sector"""
    M=zeros(48,48)
    for k in R3:
        for i in R3:
            for j in R3:
                if ep(k,i,j):
                    for r in range(16):
                        for c in range(16): M[16*i+r][16*j+c]+=ep(k,i,j)*J[k][r][c]
    ok=True
    for name,ev in (('0',(0,)),('s',(1,-1,-2)),('o',(1,-1,-2)),('v',(1,-1,-2)),('q',(2,-1,-3))):
        E=zeros(48,48)
        for i in R3:
            for r in range(16):
                for c in range(16): E[16*i+r][16*i+c]=SEC[name][r][c]
        W=E
        for e in ev: W=mul(add(M,scal(Fr(-e),eye(48))),W)
        ok&=W==zeros(48,48)
    return ok
def lemma4():
    """Items 1 to 5 of Lemma 4 as exact matrix identities that do not contain the data (noise, prior, mu).
    Together with the signs of the eigenvalues they give S>=0 and Tr Y=-g(mu) for all data."""
    Om=zeros(48,48)
    for k in R3:
        for i in R3:
            for j in R3:
                if ep(k,i,j):
                    for r in range(16):
                        for c in range(16): Om[16*i+r][16*j+c]+=ep(k,i,j)*J[k][r][c]
    I3=lambda M:[[M[r%16][c%16] if r//16==c//16 else Fr(0) for c in range(48)] for r in range(48)]
    ev={'s':{2:1,1:-1,0:-2},'o':{2:1,1:-1,0:-2},'v':{2:1,1:-1,0:-2},'q':{3:2,2:-1,1:-3}}; E={}; ok1=True
    for x,d in ev.items():
        for j,e in d.items():
            W=I3(SEC[x])
            for j2,e2 in d.items():
                if j2!=j: W=scal(Fr(1,e-e2),mul(add(Om,scal(Fr(-e2),eye(48))),W))
            E[x,j]=W; ok1&=W==tr(W) and mul(W,W)==W and trace(W)==2*j+1
        ok1&=add(*[E[x,j] for j in d])==I3(SEC[x]) and mul(Om,I3(SEC[x]))==add(*[scal(Fr(e),E[x,j]) for j,e in d.items()])
    base=dict.fromkeys(('Aaa','Abb','X','As','A2','Ao','Ae','p1','p2','p3','bt'),Fr(0))
    unit=lambda k: structured({**base,k:Fr(1)})[1]
    col=lambda L,B,R:[row for i in R3 for row in mul(L,mul(B[i],R))]            # stacked blocks L B_i R, 48 x 16
    B1,B2,B3,Bt=(unit(k) for k in ('p1','p2','p3','bt')); sq=lambda T:mul(tr(T),T); ok2=True
    # item 1: image of a, b in j=0. item 2: s_j -> e_j x (a,b). beta=(sqrt2/3)(p1,p2/sqrt3)
    for Bx,Px,n2 in ((B1,Pa,Fr(2,9)),(B2,Pb,Fr(2,27))):
        T=col(Ps,Bx,P0); ok2&=mul(E['s',0],T)==T and sq(T)==scal(3*n2,Px)
        T=col(P0,Bx,Ps); ok2&=sq(T)==scal(n2,Ps) and mul(I3(Px),T)==T
    a_,b_=col(Ps,B1,P0),col(Ps,B2,P0); ok2&=mul(tr(a_),b_)==scal(3*Fr(2,27),outer(vA,vB))
    a_,b_=col(P0,B1,Ps),col(P0,B2,Ps); ok2&=mul(tr(a_),mul(I3(outer(vA,vB)),b_))==scal(Fr(2,9),Ps)
    # items 3, 4: b_2^2=2/9 for p3=1. item 5: b_t=1
    for L,Bx,R,key,n2 in ((Pq,B3,Ps,('q',1),Fr(5,3)*Fr(2,9)),(Ps,B3,Pq,('s',2),Fr(2,9)),(Pv,Bt,Po,('v',1),Fr(2)),(Po,Bt,Pv,('o',1),Fr(2))):
        T=col(L,Bx,R); ok2&=mul(E[key],T)==T and sq(T)==scal(n2,R)
    # scalar part: eigenvalues of M and the sum of the five contributions
    As,A2,Ao,Ae,mu,ba,bb,b2,bt,u,v,x=sp.symbols('As A2 Ao Ae mu ba bb b2 bt u v x'); H=sp.Rational; nu=(1-mu/As)/2
    m=lambda c,strength,e: sp.simplify(c/3+strength*e); z=lambda e: sp.simplify(e)==0
    p,w=H(3,2)*A2,H(3,5)*As*(1+nu); Q=5*A2+3*As-mu; A=sp.Matrix([[u,x],[x,v]]); be=sp.Matrix([ba,bb]); y=(A+mu*sp.eye(2)).inv()*be
    ok3=z(m(As,As*nu/3,-2)-mu/3) and z(m(As,As*nu/3,1)-H(5,9)*w) and z(m(A2,-A2/6,-3)-H(5,9)*p) and z(m(A2,-A2/6,2)) and z(m(A2,-A2/6,-1)-A2/2)
    ok3&=all(z(m(Ax,-Ax/3,1)) and z(m(Ax,-Ax/3,-1)-H(2,3)*Ax) and z(m(Ax,-Ax/3,-2)-Ax) for Ax in (Ao,Ae)) and z(p+w-H(3,10)*Q)
    tot=4*mu*(y.T*y)[0]+4*(y.T*A*y)[0]+4*p*b2**2/(p+w)**2+4*w*b2**2/(p+w)**2+4*Ae*bt**2/(Ao+Ae)**2+4*Ao*bt**2/(Ao+Ae)**2
    ok3&=z(tot-4*(be.T*y)[0]-H(40,3)*b2**2/Q-4*bt**2/(Ao+Ae))
    good=sub(ok1,"spin projectors in R^3 x R^16 are exact, with ranks 2j+1, and diagonalize L.S")
    good&=sub(ok2,"Lemma 4, items 1 to 5: images of Z lie in the stated eigenspaces with the stated norms, exact and free of the data")
    return good&sub(ok3,"Lemma 4, scalars: eigenvalue table of M, p+w=3Q/10, and the five contributions add to g(mu), symbolic")
def check3():
    good=lemma4(); good&=sub(LS(),"L.S has eigenvalues 1,-1,-2 on spin 1 and 2,-1,-3 on spin 2, exact annihilating polynomials"); rng=random.Random(5)
    n=0; allok=True; ctrl=True
    for it in range(8):
        lam=Fr(rng.randint(1,19),20); m=rng.randint(1,3); ws=[Fr(rng.randint(1,5)) for _ in range(m)]
        sh=[(w/sum(ws),)+rshell(rng) for w in ws]; h,l4=1-lam,lam/4
        AB=[poly_AB(c,s,r,h,l4,Fr(1)) for _,r,c,s in sh]
        A=[[sum(w*ab[0][i][j] for (w,_,_,_),ab in zip(sh,AB)) for j in range(16)] for i in range(16)]
        B=[[[sum(w*ab[1][t][i][j] for (w,_,_,_),ab in zip(sh,AB)) for j in range(16)] for i in range(16)] for t in R3]
        d=scalars(moments(sh),h,l4)
        for mu in ((Fr(0),3*d['As']) if it<2 else (3*d['As']*Fr(rng.randint(1,19),20),)):
            S,Y,oC,oK=dual(d,A,B,mu); ok=oC and oK and psd(S) and trace(Y)==-gfun(d,mu); allok&=ok; n+=1
            if it in (1,2):
                for i in range(48,64): S[i][i]-=Fr(1,10**6)
                S2=dual(d,A,B,mu,False)[0]; ctrl&=(not psd(S)) and (not psd(S2))
    good&=sub(allok,"%d random exact instances (noise, prior, mu, with both ends mu=0 and mu=3A_s): constraints, S>=0, Tr Y=-g(mu)"%n)
    good&=sub(ctrl,"negative controls: Y raised by 1e-6, or the antisymmetric multiplier dropped on spin 0, makes S indefinite")
    return good

# ---------- CLAIM 4: equality for every isotropic prior ----------
def mpdata(sh,lam):
    h,l4=1-lam,lam/4; m=[mp.mpf(0)]*4; r2=mp.mpf(0)
    for w,r in sh:
        c,s=mp.cos(r),mp.sin(r); r2+=w*r*r
        for i,x in enumerate((c*c,c**4,r*s*c,r*s*c**3)): m[i]+=w*x
    return {k:mp.mpf(1)*v for k,v in scal_mp(m,h,l4).items()},r2
def scal_mp(m,h,l4):
    C2,C4,T1,T3=m; S2=1-C2; X=C2-C4; S4=1-2*C2+C4; H=h*h; k=h*l4; w=l4*l4
    return dict(Aaa=H*C4+2*k*C2+w,Abb=H*S4/3+2*k*S2/3+w,X=H*X,As=2*H*X/3+k*(C2+S2/3)+w,A2=2*H*S4/15+2*k*S2/3+w,
        Ao=k*(C2+S2/3)+w,Ae=2*k*S2/3+w,p1=H*T3+k*T1,p2=H*(T1-T3)+k*T1,p3=2*H*(T1-T3)/5+k*T1,bt=k*T1/3)
def solve(d):
    """returns case, mu, c, |y|, b2, F"""
    be=(mp.sqrt(2)/3*d['p1'],mp.sqrt(2)/3/mp.sqrt(3)*d['p2']); b2=mp.sqrt(2)/3*d['p3']; X=d['X']/mp.sqrt(3)
    def y(mu):
        a,b=d['Aaa']+mu,d['Abb']+mu; D=a*b-X*X; return (b*be[0]-X*be[1])/D,(a*be[1]-X*be[0])/D
    F=lambda mu:(lambda v:v[0]**2+v[1]**2)(y(mu))-mp.mpf(10)/3*b2**2/(5*d['A2']+3*d['As']-mu)**2
    lo,hi=mp.mpf(0),3*d['As']
    if F(lo)<=0: case,mu='mu=0',lo
    elif F(hi)>=0: case,mu='mu=3As',hi
    else:
        case='interior'
        for _ in range(200):
            mid=(lo+hi)/2
            if F(mid)>0: lo=mid
            else: hi=mid
        mu=(lo+hi)/2
    v=y(mu); ny=mp.sqrt(v[0]**2+v[1]**2); return case,mu,(v[0]/ny,v[1]/ny),ny,b2,F
def povm(d,sol):
    """explicit list of (t, matrix) in R^4 x R^4, 25 outcomes"""
    case,mu,c,ny,b2,F=sol; r2,r3=mp.sqrt(2),mp.sqrt(3); sg=1 if b2>=0 else -1; Q=5*d['A2']+3*d['As']-mu
    sal=mp.mpf(1); sbq=mp.sqrt(5)
    if case=='mu=0': sal=r3*ny*Q/(mp.sqrt(10)*abs(b2))
    if case=='mu=3As': sbq=mp.sqrt(mp.mpf(2)/3)*abs(b2)/(d['A2']*ny)
    X=d['X']/r3; be=(r2/3*d['p1'],r2/3/r3*d['p2'])
    cAc=c[0]**2*d['Aaa']+2*c[0]*c[1]*X+c[1]**2*d['Abb']; cb=c[0]*be[0]+c[1]*be[1]
    rs=2*(sal*r3*cb+sbq*mp.sqrt(2)*abs(b2))/(sal**2*cAc+3*d['As']+sbq**2*d['A2'])
    ra=2*abs(d['bt'])/(d['Ao']+d['Ae']); g=(1 if d['bt']>=0 else -1)*SGN
    fv=lambda L:[mp.mpf(x.numerator)/x.denominator for x in L]
    a=fv(vA); b=[x/r3 for x in fv(vB)]; s=[[x/r2 for x in fv(v)] for v in vS]; o=[[x/r2 for x in fv(v)] for v in vO]; vv=[[x/r2 for x in fv(v)] for v in vV]
    ph=(1+mp.sqrt(5))/2; nn=mp.sqrt(1+ph*ph); outs=[]
    for x in (1,-1):
        for yy in (ph,-ph):
            for n in ((0,x,yy),(x,yy,0),(yy,0,x)):
                n=[mp.mpf(t)/nn for t in n]
                q=[mp.mpf(0)]*16
                for i in R3:
                    for j in R3: q[4*(i+1)+j+1]=mp.sqrt(mp.mpf(3)/2)*(n[i]*n[j]-(mp.mpf(1)/3 if i==j else 0))
                psi=[sal*(c[0]*a[k]+c[1]*b[k])+r3*sum(n[i]*s[i][k] for i in R3)+sg*sbq*q[k] for k in range(16)]
                outs.append(([rs*t for t in n],[[u*v/12 for v in psi] for u in psi]))
                # p(e)=o(e)+g v(n x e) for e orthogonal to n
                M=[[mp.mpf(0)]*16 for _ in range(16)]
                for l in R3:
                    e=[(1 if l==i else 0)-n[l]*n[i] for i in R3]; ne=[sum(ep(i,j,k)*n[j]*e[k] for j in R3 for k in R3) for i in R3]
                    p=[sum(e[i]*o[i][k]+g*ne[i]*vv[i][k] for i in R3) for k in range(16)]
                    for u in range(16):
                        if p[u]:
                            for v in range(16): M[u][v]+=p[u]*p[v]/8
                outs.append(([ra*t for t in n],M))
    dd=[-c[1]*a[k]+c[0]*b[k] for k in range(16)]; cc=[c[0]*a[k]+c[1]*b[k] for k in range(16)]
    outs.append(([mp.mpf(0)]*3,[[dd[i]*dd[j]+(1-sal**2)*cc[i]*cc[j]+(1-sbq**2/5)*mp.mpf(Pq[i][j].numerator)/Pq[i][j].denominator for j in range(16)] for i in range(16)]))
    return outs,rs,ra,sal,sbq
def artificial(rng):
    """covariant data (A,B) that need not come from a prior, used to reach the case mu=0"""
    f=lambda lo,hi: Fr(rng.randint(int(lo*1000),int(hi*1000)),1000)
    d=dict(Aaa=f(1,2),Abb=f(1,2),X=f(-1,1),As=f(.1,.5),A2=f(.1,.5),Ao=f(.1,1),Ae=f(.1,1),p1=f(-.3,.3),p2=f(-.3,.3),p3=f(-1,1),bt=f(-1,1))
    A,B=structured(d); m=lambda M:[[mp.mpf(x.numerator)/x.denominator for x in r] for r in M]
    return {k:mp.mpf(v.numerator)/v.denominator for k,v in d.items()},(m(A),[m(b) for b in B],mp.mpf(1))
def risk(outs,sh,lam,data=None):
    """cost straight from the definition: shells integrated with exact sphere means, no block structure"""
    A=[[mp.mpf(0)]*16 for _ in range(16)]; B=[[[mp.mpf(0)]*16 for _ in range(16)] for _ in R3]; r2=mp.mpf(0)
    toF=lambda x: mp.mpf(x.numerator)/x.denominator
    if data: A,B,r2=data
    for w,r in ([] if data else sh):
        a,b=poly_AB_mp(mp.cos(r),mp.sin(r),r,1-lam,lam/4); r2+=w*r*r
        for i in range(16):
            for j in range(16):
                A[i][j]+=w*a[i][j]
                for t in R3: B[t][i][j]+=w*b[t][i][j]
    tot=r2
    for t,M in outs:
        tt=sum(x*x for x in t)
        tot+=sum(M[i][j]*(tt*A[i][j]-2*sum(t[k]*B[k][i][j] for k in R3)) for i in range(16) for j in range(16) if M[i][j])
    comp=max(abs(sum(M[i][j] for _,M in outs)-(i==j)) for i in range(16) for j in range(16))
    return tot/3,comp
SM={}
def poly_AB_mp(c,s,r,h,l4):
    A=[[mp.mpf(0)]*16 for _ in range(16)]; B=[[[mp.mpf(0)]*16 for _ in range(16)] for _ in R3]
    def uu(idx,e):
        key=(idx,e)
        if key not in SM:
            a=[0,0,0]
            for i in idx:
                if i: a[i-1]+=1
            if e is not None: a[e]+=1
            SM[key]=(smom(a),sum(i==0 for i in idx))
        m,z=SM[key]
        return 0 if m==0 else mp.mpf(m.numerator)/m.denominator*c**z*s**(len(idx)-z)
    for i,j,k,l in itertools.product(R4,repeat=4):
        for t in (None,0,1,2):
            x=h*h*uu((i,k,j,l),t)
            if j==l: x+=h*l4*uu((i,k),t)
            if i==k: x+=h*l4*uu((j,l),t)
            if t is None: A[4*i+j][4*k+l]=x+(l4*l4 if i==k and j==l else 0)
            else: B[t][4*i+j][4*k+l]=r*x
    return A,B
def gmp(d,mu):
    a,b=d['Aaa']+mu,d['Abb']+mu; X=d['X']; det=a*b-X*X/3
    q=mp.mpf(2)/9*(b*d['p1']**2-2*X*d['p1']*d['p2']/3+a*d['p2']**2/3)/det
    return 4*q+mp.mpf(80)/27*d['p3']**2/(5*d['A2']+3*d['As']-mu)+4*d['bt']**2/(d['Ao']+d['Ae'])
def check4():
    mp.mp.dps=50; rng=random.Random(11); cases={}; worst=[mp.mpf(0)]*3; rad=True; amp=True; ctrl=True; done=0
    want={'interior':8,'mu=3As':5}
    while any(cases.get(k,0)<v for k,v in want.items()) and done<20000:
        done+=1; m=rng.randint(1,3); ws=[rng.uniform(.05,1) for _ in range(m)]
        sh=[(mp.mpf(w)/mp.fsum(ws),mp.mpf(rng.uniform(.05,3.1))) for w in ws]; lam=mp.mpf(rng.choice([.001,.01,.1,.3,.5,.7,.9,.99]))
        d,r2=mpdata(sh,lam); sol=solve(d)
        if cases.get(sol[0],0)>=want[sol[0]]: continue
        cases[sol[0]]=cases.get(sol[0],0)+1
        outs,rs,ra,sal,sbq=povm(d,sol); R,comp=risk(outs,sh,lam); D=r2/3-gmp(d,sol[1])
        worst=[max(worst[0],abs(R-D)),max(worst[1],comp),0]; Rm=max(r for _,r in sh)
        rad&=0<=rs<=Rm and 0<=ra<=Rm; amp&=sal<=1 and sbq<=mp.sqrt(5)
        if cases[sol[0]]==1:
            mu=sol[1]; other=mu+d['As']/10 if mu<d['As'] else mu-d['As']/10; ctrl&=r2/3-gmp(d,other)<D-mp.mpf(10)**-12
    art={}
    while any(art.get(k,0)<3 for k in ('interior','mu=0','mu=3As')):
        d,data=artificial(rng); sol=solve(d)
        if art.get(sol[0],0)>=3: continue
        art[sol[0]]=art.get(sol[0],0)+1; outs,rs,ra,sal,sbq=povm(d,sol); R,comp=risk(outs,None,None,data)
        worst=[max(worst[0],abs(R-(data[2]/3-gmp(d,sol[1])))),max(worst[1],comp),0]; amp&=sal<=1 and sbq<=mp.sqrt(5)
    sub(True,"cases met: priors %s, artificial covariant data %s"%(cases,art))
    good=sub(all(cases.get(k,0)>=v for k,v in want.items()),"random isotropic priors with 1 to 3 shells, noise .001 to .99, and artificial covariant data for the case mu=0")
    good&=sub(worst[0]<mp.mpf(10)**-40 and worst[1]<mp.mpf(10)**-40,"measurement risk minus dual value <= %s, completeness error <= %s (50 digits)"%(mp.nstr(worst[0],2),mp.nstr(worst[1],2)))
    good&=sub(rad and amp,"estimates stay inside the support radius, leftover weights are nonnegative")
    good&=sub(ctrl,"negative control: a shifted mu gives a strictly smaller dual value")
    return good

# ---------- CLAIM 5: the stated experiment, rational interval arithmetic ----------
class Iv:
    """closed interval with Fraction ends, outward rounded to 2^-400"""
    G=1<<400
    __slots__=('l','u')
    def __init__(s,l,u=None):
        l=Fr(l); u=l if u is None else Fr(u); assert l<=u
        s.l=Fr((l*Iv.G).__floor__(),Iv.G); s.u=Fr((u*Iv.G).__ceil__(),Iv.G)
    @staticmethod
    def of(x): return x if isinstance(x,Iv) else Iv(x)
    def __add__(s,o): o=Iv.of(o); return Iv(s.l+o.l,s.u+o.u)
    __radd__=__add__
    def __neg__(s): return Iv(-s.u,-s.l)
    def __sub__(s,o): return s+(-Iv.of(o))
    def __rsub__(s,o): return Iv.of(o)-s
    def __mul__(s,o):
        o=Iv.of(o); p=(s.l*o.l,s.l*o.u,s.u*o.l,s.u*o.u); return Iv(min(p),max(p))
    __rmul__=__mul__
    def __truediv__(s,o):
        o=Iv.of(o); assert o.l>0 or o.u<0; return s*Iv(1/o.u,1/o.l)
    def __rtruediv__(s,o): return Iv.of(o)/s
    def __pow__(s,n):
        r=Iv(1)
        for _ in range(n): r=r*s
        return r
def isqrt_iv(n):
    from math import isqrt
    k=isqrt(n<<600); return Iv(Fr(k,1<<300),Fr(k+1,1<<300))
def pi_iv():     # Machin formula with alternating series remainder
    def at(q):
        s=Fr(0); k=0
        while True:
            t=Fr((-1)**k,(2*k+1)*q**(2*k+1)); 
            if abs(t)<Fr(1,10**100): return Iv(min(s,s+t),max(s,s+t))
            s+=t; k+=1
    return 16*at(5)-4*at(239)
def stated_dual(dm,sol):
    """the full 64x64 slack at the stated data rounded to 40 digits. An illustration. The certificate at the exact data is Lemma 4 with certified signs"""
    f=lambda x: Fr(int(x*mp.mpf(10)**40),10**40); d={k:f(v) for k,v in dm.items()}; mu=f(sol[1]); A,B=structured(d)
    S,Y,okC,okK=dual(d,A,B,mu); ev=lambda M: np.linalg.eigvalsh(np.array([[float(x) for x in r] for r in M]))[0]
    e=ev(S); ex=psd(S); gap=trace(Y)+gfun(d,mu); S2=dual(d,A,B,mu,False)[0]
    good=sub(okC and okK and ex and gap==0 and abs(e)<1e-14,"slack S at the stated data rounded to 40 digits: S>=0 and Tr Y=-g(mu) exactly, least eigenvalue %.0e in floats (exact value 0)"%e)
    return good&sub(ev(S2)<-1e-6 and not psd(S2),"negative control: without the antisymmetric multiplier on spin 0 the least eigenvalue is %.1e"%ev(S2))
def check5():
    mp.mp.dps=50; pi=pi_iv(); R=pi/4
    good=sub(pi.l<=Fr(int(mp.floor(mp.pi*mp.mpf(10)**45))+1,10**45) and pi.u>=Fr(int(mp.floor(mp.pi*mp.mpf(10)**45)),10**45) and pi.u-pi.l<Fr(1,10**90),"pi enclosed to 90 digits")
    k=3/R**3; c2=R*R/2-Fr(1,4); s2=3*R*R/4-Fr(3,8)
    C2=Fr(1,2)+k*c2/2; C4=Fr(3,8)+k*(c2/2-R/64); T1=k*s2/2; T3=k*(s2/4+(R**3/4-3*R/32)/8)
    q=lambda f: 3/(mp.pi/4)**3*mp.quad(lambda r:r*r*f(r),[0,mp.pi/4])
    num=[q(f) for f in (lambda r:mp.cos(r)**2,lambda r:mp.cos(r)**4,lambda r:r*mp.sin(r)*mp.cos(r),lambda r:r*mp.sin(r)*mp.cos(r)**3)]
    tm=lambda x:(mp.mpf(x.l.numerator)/x.l.denominator+mp.mpf(x.u.numerator)/x.u.denominator)/2
    good&=sub(max(abs(tm(a)-b) for a,b in zip((C2,C4,T1,T3),num))<mp.mpf(10)**-45,"closed forms of the four radial moments agree with quadrature to 45 digits")
    h,l4=Fr(1,2),Fr(1,8); d=scalars((C2,C4,T1,T3),h,l4); dm=scal_mp(num,mp.mpf(1)/2,mp.mpf(1)/8); sol=solve(dm)
    good&=sub(sol[0]=='interior',"stationary point is interior: mu = %s, 3A_s = %s"%(mp.nstr(sol[1],16),mp.nstr(3*dm['As'],12)))
    mu=Fr(int(sol[1]*mp.mpf(10)**35),10**35); good&=sub(0<mu<(3*d['As']).l,"rational mu lies in (0, 3A_s)")
    # signs that Lemma 4 needs for S>=0, certified at the true data (they contain pi)
    As=d['As']; sg=[As+(As-mu)/2, As-(As-mu)/2, d['A2'], d['Ao'], d['Ae'], d['Aaa'], d['Abb'], d['Aaa']*d['Abb']-d['X']*d['X']/3]
    good&=sub(mu>0 and all(Iv.of(x).l>0 for x in sg),"S>=0 at the exact data: all eigenvalues of M in Lemma 4 have certified signs (intervals), with the identities of claim 3")
    # lower bound: dual value at the rational mu
    low=(pi*pi/80-gfun(d,mu)).l
    # upper bound: measurement with a rational unit vector c, gain 4(sqrt3 c.beta+sqrt10 b2)^2/(3(c^T A c+3As+5A2))
    t=sol[2][1]/(1+sol[2][0]); t=Fr(int(t*mp.mpf(10)**35),10**35); c1,c2_=(1-t*t)/(1+t*t),2*t/(1+t*t); assert c1*c1+c2_*c2_==1
    r3,r10=isqrt_iv(3),isqrt_iv(10)
    n=r3*c1*d['p1']+c2_*d['p2']+r10*d['p3']; den=c1*c1*d['Aaa']+c2_*c2_*d['Abb']+2*c1*c2_*d['X']/r3+3*d['As']+5*d['A2']
    up=(pi*pi/80-Fr(4,3)*Fr(2,9)*n*n/den-4*d['bt']**2/(d['Ao']+d['Ae'])).u
    fl=lambda x,e: mp.nstr(mp.mpf(int((x*10**e).__floor__()))/mp.mpf(10)**e,e)
    good&=sub(low<=up and up-low<Fr(1,10**60),"certified: %s <= R_NH <= R_phys <= that + 1e-30, certified width %.1e"%(fl(low,30),float(up-low)))
    L=Fr('0.10476410769506'); good&=sub(L<low and up<L+Fr(1,10**14),"0.10476410769506 < R_NH <= R_phys < 0.10476410769507")
    rs=n*r3*0+2*(Fr(1,1)*n)/den*(isqrt_iv(2)/3); ra=2*d['bt']/(d['Ao']+d['Ae'])
    good&=sub(rs.u<R.l and ra.u<R.l,"estimate radii %.10f and %.10f are below pi/4"%(float(rs.l),float(ra.l)))
    good&=stated_dual(dm,sol)
    # 25 outcomes in the original qubit basis, NH primal feasibility of its moments, floating point
    outs,rsm,ram,_,_=povm(dm,sol); mp.mp.dps=20
    N=[(np.array([float(x) for x in t]),np.array([[float(x) for x in r] for r in M])) for t,M in outs]
    sig=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1,-1]).astype(complex)]; Phi=np.array([1,0,0,1])/2**.5
    V=np.array([Phi]+[-1j*np.kron(np.eye(2),s)@Phi for s in sig]).T; W=np.kron(V,V); N=[(t,W@M@W.conj().T) for t,M in N]
    from numpy.polynomial.legendre import leggauss
    x,wx=leggauss(24); ct,wc=leggauss(8); Rf=np.pi/4; A=np.zeros((16,16),complex); B=np.zeros((3,16,16),complex); Pd=np.outer(Phi,Phi)
    for xi,wi in zip(x,wx):
        r=(xi+1)*Rf/2; wr=wi*Rf/2*3*r*r/Rf**3
        for c,wcc in zip(ct,wc):
            for f in range(12):
                n_=np.array([np.sqrt(1-c*c)*np.cos(f*np.pi/6),np.sqrt(1-c*c)*np.sin(f*np.pi/6),c])
                U=np.kron(np.eye(2),np.cos(r)*np.eye(2)-1j*np.sin(r)*sum(a*s for a,s in zip(n_,sig)))
                q1=.5*U@Pd@U.conj().T+np.eye(4)/8; kk=np.kron(q1,q1)*wr*wcc/24; A+=kk
                for i in R3: B[i]+=r*n_[i]*kk
    X=[sum(t[i]*M for t,M in N) for i in R3]; Lb=[[sum(t[i]*t[j]*M for t,M in N) for j in R3] for i in R3]
    comp=abs(sum(M for _,M in N)-np.eye(16)).max(); mine=min(np.linalg.eigvalsh(M)[0] for _,M in N)
    val=np.pi**2/80+sum(np.trace(A@Lb[i][i]-2*B[i]@X[i]).real for i in R3)/3
    G=np.block([[Lb[i][j] for j in R3]+[X[i]] for i in R3]+[[X[j].conj().T for j in R3]+[np.eye(16)]]); ge=np.linalg.eigvalsh(G)[0]
    good&=sub(len(N)==25 and comp<1e-13 and mine>-1e-14 and ge>-1e-13 and abs(val-float(low))<1e-13,"25 outcomes in the qubit basis: risk %.16f, completeness %.0e, least eigenvalues %.0e (measurement), %.0e (moment block)"%(val,comp,mine,ge))
    return good

if __name__=='__main__':
    # orientation sign of the o-v coupling: fixed once from the definition
    A,B=poly_AB(Fr(3,5),Fr(4,5),Fr(1),Fr(1,2),Fr(1,8),Fr(1))
    val=sum(vO[0][i]*B[2][i][j]*vV[1][j] for i in range(16) for j in range(16)); SGN=1 if val*ep(2,0,1)>0 else -1
    T={1:(check1,"structure of A and B_i for every isotropic prior and noise level"),
       2:(check2,"the covariant measurement has 25 outcomes and is normalized"),
       3:(check3,"dual point feasible for every mu in [0,3A_s], value (1/3)E|theta|^2 - g(mu)"),
       4:(check4,"R_phys = R_NH = (1/3)E|theta|^2 - min g for isotropic priors, all cases"),
       5:(check5,"stated experiment: R_phys = R_NH, value enclosed")}
    todo=[int(x) for x in sys.argv[1:]] or sorted(T)      # optional: verify.py 3 runs claim 3 only
    for n in todo: claim(n,T[n][0](),T[n][1])
    sys.exit(0 if len(OK)==len(todo) and all(OK.values()) else 1)
