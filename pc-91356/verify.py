#!/usr/bin/env python3
"""Checker for: standard triple bubbles are the unique perimeter minimizers in hyperbolic three-space.
Run:  python3 -I verify.py      (about 2 minutes on one core, needs sympy, numpy, scipy)
Claims 1 to 3 are exact computations that the written proof uses.  Claims 4 and 5 are numerical tests of two
statements that are PROVED in proof.md.  They are tests, not proofs.  The theorem itself rests on proof.md."""
import sys,time
# ---------------------------------------------------------------- exact part: the ring form (Theorem R)
from fractions import Fraction as F
from sympy import field, QQ
from math import comb
SEGS=3
def ring_form(e,om,X,zero,one):
    """Exact matrix of S^2*W_0 (Section 7 of proof.md) in the basis
    n0,n1 (common part), t,Y01,Y10 (differences mod boost), e,b01,b31 (constants), boost.  Also D_k = int_1^{lambda_k} q."""
    E=[(v,1/v) for v in e]; p=tuple(sum((om[i]*E[i][c] for i in range(3)),zero) for c in (0,1))
    Zh=[(E[k][0]-p[0],E[k][1]-p[1]) for k in range(3)]
    V=[tuple(p[c]+X[k]*Zh[k][c] for c in (0,1)) for k in range(3)]
    S=sum((om[i]/X[i] for i in range(3)),zero); th=[om[i]/X[i]/S for i in range(3)]
    half=one/2; B=lambda u,v:(u[0]*v[1]+u[1]*v[0])*half-one      # q(t,x)=t^2-x^2-1 in light-cone coordinates
    add=lambda u,v,s=1:[x+s*y for x,y in zip(u,v)]; mul=lambda u,c:[x*c for x in u]
    def cd(k,i,j,Y):
        P,M=Zh[k]; g=1/(om[i]*om[j]); return [(P*Y[1][0]-M*Y[0][0])*g,(P*Y[1][1]-M*Y[0][1])*g,zero]
    basis=[]; Ys={2:[[1,0],[0,1]],3:[[0,1],[0,0]],4:[[0,0],[1,0]],8:[[1,0],[0,-1]]}
    for n in range(9):
        psi=[zero]*3; c01=[zero]*3; c31=[zero]*3
        if n<2: psi[n]=one
        elif n in Ys: c01=cd(2,0,1,Ys[n]); c31=mul(cd(0,1,2,Ys[n]),-one)
        elif n==5: psi[2]=one
        elif n==6: c01[2]=one
        else: c31[2]=one
        chi1=add(mul(c01,-th[0]),mul(c31,-th[2])); chi=[add(chi1,c01),chi1,add(chi1,c31)]
        basis.append([add(psi,mul(c,S)) for c in chi])
    ev=lambda f,z:f[0]*z[0]+f[1]*z[1]-f[2]; segs=[]; D=[]
    for i in range(3):
        j,k=[y for y in range(3) if y!=i]; segs.append((V[j],V[k],th[i],[f[i] for f in basis]))
    for k in range(3):
        i,j=[y for y in range(3) if y!=k]; ln=1/X[k]-one
        segs.append((V[k],E[k],th[i]*th[j]*ln,[add(f[i],f[j],-1) for f in basis]))
        D.append(ln*(B(V[k],V[k])+B(E[k],E[k])+B(V[k],E[k]))/3)
    R=[[zero]*9 for _ in range(9)]
    for P,Q,c,fs in segs:
        Qm=(B(P,P)+B(Q,Q)+B(P,Q))/3; vp=[ev(f,P) for f in fs]; vq=[ev(f,Q) for f in fs]
        for i in range(9):
            for j in range(i,9):
                R[i][j]+=c*((2*(vp[i]*vp[j]+vq[i]*vq[j])+vp[i]*vq[j]+vq[i]*vp[j])/3+2*Qm*(fs[i][0]*fs[j][1]+fs[i][1]*fs[j][0]))
                R[j][i]=R[i][j]
    return R,D
def ring_form_direct(E,th,lam,mu):
    """Second construction of W_mu, used as a cross-check only.  It does not use ring_form.  Variables: sigma,a,b of the cells 0,1,3
    relative to the centre cell, in the coordinates (x,t).  Every mean over a segment is a Simpson sum, exact for quadratic functions."""
    E=[((u-1/u)/2,(u+1/u)/2) for u in E]; n=sum(th[k]/lam[k] for k in range(3)); p=tuple(sum(th[k]/lam[k]*E[k][c] for k in range(3))/n for c in (0,1))
    V=[tuple(p[c]+(E[k][c]-p[c])/lam[k] for c in (0,1)) for k in range(3)]; q=lambda z:z[1]*z[1]-z[0]*z[0]-1
    M=[[F(0)]*9 for _ in range(9)]; D=[]
    def simpson(P,Q,f): return (f(P)+4*f(tuple((P[c]+Q[c])/2 for c in (0,1)))+f(Q))/6
    def put(vec,A):          # vec = coefficients of the three cells, A = 3x3 form in (sigma,a,b)
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    for l in range(3): M[3*i+k][3*j+l]+=vec[i]*vec[j]*A[k][l]
    def edge(P,Q,wt,vec):
        g=lambda z:(z[0],-z[1],F(1)); A=[[2*wt*simpson(P,Q,lambda z:g(z)[k]*g(z)[l]) for l in range(3)] for k in range(3)]
        Qm=simpson(P,Q,q); A[1][1]+=wt*Qm; A[0][0]-=wt*Qm; put(vec,A); return Qm
    for i in range(3): j,k=[y for y in range(3) if y!=i]; edge(V[j],V[k],th[i],[int(c==i) for c in range(3)])
    for k in range(3):
        i,j=[y for y in range(3) if y!=k]; D.append((lam[k]-1)*edge(V[k],E[k],th[i]*th[j]*(lam[k]-1),[int(c==i)-int(c==j) for c in range(3)]))
    m=mu*min(D); put(th,[[-m,0,0],[0,m,0],[0,0,0]]); return M
class Fp:
    """Field with P=2^61-1 elements, for the identity test of Claim 2."""
    P=(1<<61)-1; __slots__=('v',)
    def __init__(s,v): s.v=(v.v if isinstance(v,Fp) else v)%Fp.P
    def __add__(s,o): return Fp(s.v+Fp(o).v)
    def __sub__(s,o): return Fp(s.v-Fp(o).v)
    def __rsub__(s,o): return Fp(Fp(o).v-s.v)
    def __mul__(s,o): return Fp(s.v*Fp(o).v)
    def __truediv__(s,o): return Fp(s.v*pow(Fp(o).v,-1,Fp.P))
    def __rtruediv__(s,o): return Fp(Fp(o).v*pow(s.v,-1,Fp.P))
    def __neg__(s): return Fp(-s.v)
    def __eq__(s,o): return s.v==Fp(o).v
    def __pow__(s,n): return Fp(pow(s.v,n,Fp.P))
    __radd__=__add__; __rmul__=__mul__
def det_field(M):
    M=[r[:] for r in M]; d=Fp(1)
    for c in range(len(M)):
        k=next((i for i in range(c,len(M)) if M[i][c].v),None)
        if k is None: return Fp(0)
        if k!=c: M[c],M[k]=M[k],M[c]; d=-d
        d=d*M[c][c]
        for i in range(c+1,len(M)):
            f=M[i][c]/M[c][c]
            for j in range(c,len(M)): M[i][j]=M[i][j]-f*M[c][j]
    return d
def inertia(M):
    M=[r[:] for r in M]; n=len(M); pos=neg=0; live=list(range(n))
    while live:
        k=next((i for i in live if M[i][i]!=0),None)
        if k is None:
            pr=next(((i,j) for i in live for j in live if i<j and M[i][j]!=0),None)
            if pr is None: break
            i,j=pr
            for c in range(n): M[i][c]+=M[j][c]
            for c in range(n): M[c][i]+=M[c][j]
            k=i
        pv=M[k][k]; pos+=pv>0; neg+=pv<0; live.remove(k)
        for i in live:
            f=M[i][k]/pv
            if f:
                for c in range(n): M[i][c]-=f*M[k][c]
    return pos,neg,n-pos-neg
# polynomials in (a,b,w0,w1) as dicts with packed exponents (12 bits each), and in x or y on top of them
SH=12
def pk(t):
    r=0
    for v in reversed(t): r=(r<<SH)|v
    return r
def pmul(p,q):
    if len(p)>len(q): p,q=q,p
    r={}; get=r.get
    for k,v in p.items():
        for l,u in q.items():
            m=k+l; r[m]=get(m,0)+v*u
    return {k:v for k,v in r.items() if v}
def padd(p,q,s=1):
    r=dict(p)
    for k,v in q.items():
        z=r.get(k,0)+s*v
        if z: r[k]=z
        else: r.pop(k,None)
    return r
def ring_theorem(log):
    import time; t0=time.time()
    K,a,b,w0,w1,x0,x1,x3=field('a,b,w0,w1,x0,x1,x3',QQ); one=K(1); zero=K(0); w3=one
    W=w0+w1+w3; e=[one,1+a,1+a+b]; q=e[1]*e[2]; h=a*b*(a+b); Lx=x0*x1*x3
    R,D=ring_form(e,[w0/W,w1/W,w3/W],[x0,x1,x3],zero,one)
    ok=True; kern=all(R[8][j]==0 for j in range(9)); log('  boost direction is in the kernel (identity): %s'%kern); ok&=kern
    ok&=all(R[5][j]==0 for j in (6,7)) and R[5][5]==2
    # eliminate the constants e, b01, b31
    A,Bb,C=R[6][6],R[6][7],R[7][7]; dt=A*C-Bb*Bb
    mono=(dt*W**3/(4*Lx**-2*w0*w1*w3)); log('  constants block: 2, and det = 4 w0 w1 w3/(W^3 x0^2 x1^2 x3^2): %s'%(mono==1)); ok&=(mono==1)
    sc=[W,W*q,q/h,q*q/h,1/h*q]; G=[[None]*5 for _ in range(5)]
    # integer entries: 6*sc_i*sc_j*G_ij times 3h^2 w0 w1 (positive), x-exponents shifted by one
    den=3*h*h*w0*w1; Gp=[[None]*5 for _ in range(5)]
    for i in range(5):
        for j in range(i,5):
            u,v=R[i][6],R[i][7]; y,z=R[j][6],R[j][7]
            g=R[i][j]-R[i][5]*R[j][5]/2-(u*y*C-(u*z+v*y)*Bb+v*z*A)/dt
            g=6*g*sc[i]*sc[j]*Lx; r=0
            if g.denom.is_ground is False: g=g*den; r=1
            assert g.denom.is_ground, (i,j,str(g.denom)[:80])
            c0=g.denom.LC; d={}
            for m,c in g.numer.terms():
                c=c/c0; assert c.denominator==1; d[pk((m[0],m[1],m[2],m[3],m[4],m[5],m[6],r))]=int(c)
            Gp[i][j]=Gp[j][i]=d
    log('  entries: %d integer terms (%.0f s)'%(sum(len(Gp[i][j]) for i in range(5) for j in range(i,5)),time.time()-t0))
    def det(rows,cols,memo):
        key=(rows,cols)
        if key in memo: return memo[key]
        if not rows: return {0:1}
        r=Gp[rows[0]]; acc={}; s=1
        for n,c in enumerate(cols):
            if r[c]: acc=padd(acc,pmul(r[c],det(rows[1:],cols[:n]+cols[n+1:],memo)),s)
            s=-s
        memo[key]=acc; return acc
    memo={}; DA=det((2,3,4),(2,3,4),memo); DM=det((1,2,3,4),(0,2,3,4),memo); DD=det((0,1,2,3,4),(0,1,2,3,4),memo)
    log('  determinants: %d, %d, %d terms (%.0f s)'%(len(DA),len(DM),len(DD),time.time()-t0))
    mask=(1<<SH)-1; B4=(1<<(4*SH))-1
    h2={pk((4,2,0,0)):1,pk((3,3,0,0)):2,pk((2,4,0,0)):1}; dn={k+pk((0,0,1,1)):3*v for k,v in h2.items()}
    def split(d,sgn,nrow):     # -> {(x-exponents)} -> coefficient polynomial, times den^rm
        rm=max(k>>(7*SH) for k in d); q={}
        for k,v in d.items():
            x=tuple(((k>>((4+i)*SH))&mask)-nrow for i in range(3)); q.setdefault((x,k>>(7*SH)),{})[k&B4]=sgn*v
        out={}
        for (x,r),p in q.items():
            for _ in range(rm-r): p=pmul(p,dn)
            out[x]=padd(out.get(x,{}),p)
        return {k:v for k,v in out.items() if v},rm
    def to_y(q,mx):            # multiply by prod lambda_i^mx_i, x=1/lambda, lambda=1+y
        y={}
        for k,v in q.items():
            J=[mx[i]-k[i] for i in range(3)]; assert min(J)>=0
            for i in range(J[0]+1):
                for j in range(J[1]+1):
                    for l in range(J[2]+1):
                        bb=comb(J[0],i)*comb(J[1],j)*comb(J[2],l); t=y.setdefault((i,j,l),{}); get=t.get
                        for m,c in v.items(): t[m]=get(m,0)+bb*c
        y={k:{m:c for m,c in v.items() if c} for k,v in y.items()}; return {k:v for k,v in y.items() if v}
    def ymul(A,Bq):
        r={}
        for k,v in A.items():
            for l,u in Bq.items():
                m=tuple(i+j for i,j in zip(k,l)); r[m]=padd(r.get(m,{}),pmul(u,v))
        return {k:v for k,v in r.items() if v}
    def yadd(A,Bq):
        r=dict(A)
        for k,v in Bq.items(): r[k]=padd(r.get(k,{}),v)
        return {k:v for k,v in r.items() if v}
    cnt=lambda Y:(sum(map(len,Y.values())),sum(c<0 for v in Y.values() for c in v.values()))
    q0,r0=split(DD,1,5); q1,r1=split(DM,-1,4); q2,r2=split(DA,-1,3)
    mx0=[max(k[i] for k in q0) for i in range(3)]; P0=to_y(q0,mx0); n0=cnt(P0); log('  P0: %d coefficients, %d negative (%.0f s)'%(n0+(time.time()-t0,)))
    while r2<r1: q2={k:pmul(v,dn) for k,v in q2.items()}; r2+=1
    while r1<r2: q1={k:pmul(v,dn) for k,v in q1.items()}; r1+=1
    mx=[max(k[i] for k in list(q1)+list(q2)) for i in range(3)]
    P1=to_y(q1,mx); P2=to_y(q2,mx); n1=cnt(P1); n2=cnt(P2); log('  P1: %d coefficients, %d negative.  P2: %d coefficients, %d negative (%.0f s)'%(n1+n2+(time.time()-t0,)))
    ok&=n0[1]==0 and n1[1]==0 and n0[0]>0
    # D_k: 6 W^2 q lambda_k^2 D_k = y_k^2 (lambda_k(3Q+g_k)+2 g_k), g_k=-W^2 q p_k m_k, Q=W^2 q q(p)
    om=[w0/W,w1/W,w3/W]; E=[(v,1/v) for v in e]; pp=[sum((om[i]*E[i][c] for i in range(3)),zero) for c in (0,1)]
    X=[x0,x1,x3]; gk=[-W*W*q*(E[k][0]-pp[0])*(E[k][1]-pp[1]) for k in range(3)]; Qp=W*W*q*(pp[0]*pp[1]-1); good=True
    def small(f):
        assert f.denom.is_ground; c0=f.denom.LC; return {pk(m[:4]):int(c/c0) for m,c in f.numer.terms() if (c/c0).denominator==1 or 1/0}
    def T(k):
        lam=1/X[k]; y=lam-1; nonlocal good
        good&=(6*W*W*q*lam*lam*D[k]==y*y*(lam*(3*Qp+gk[k])+2*gk[k]))
        u=tuple(int(i==k) for i in range(3)); z=(0,0,0); a3=small(3*Qp+3*gk[k]); a1=small(3*Qp+gk[k])
        br={z:a3,u:a1}; y2={tuple(2*i for i in u):{0:1}}; l2={z:{0:1},u:{0:2},tuple(2*i for i in u):{0:1}}
        return yadd(ymul(l2,P1),ymul(ymul(y2,br),P2))
    def identity_test(trials,seed=5):
        """Random points of the field: 8x8 determinant of ring_form by elimination against the polynomials P0,P1,P2 and T(1)."""
        import random
        rnd=random.Random(seed); Pm=Fp.P; okk=True; T1=T(1)
        def ev(Y,ab,y):
            tp=[[pow(v,n,Pm) for n in range(120)] for v in ab]; tot=0
            for k,pol in Y.items():
                sub=0
                for m,c in pol.items(): sub+=c*(tp[0][m&mask]*tp[1][(m>>SH)&mask]%Pm)*(tp[2][(m>>2*SH)&mask]*tp[3][(m>>3*SH)&mask]%Pm)
                tot+=sub%Pm*pow(y[0],k[0],Pm)%Pm*pow(y[1],k[1],Pm)%Pm*pow(y[2],k[2],Pm)
            return Fp(tot)
        for _ in range(trials):
            ab=[rnd.randrange(2,Pm) for _ in range(4)]; y=[rnd.randrange(2,Pm) for _ in range(3)]; mu=Fp(rnd.randrange(2,Pm)); A,B,u0,u1=map(Fp,ab); I1=Fp(1)
            la=[Fp(1+v) for v in y]; Wv=u0+u1+1; ee=[I1,A+1,A+B+1]; qv=ee[1]*ee[2]; hv=A*B*(A+B); dv=3*hv*hv*u0*u1
            M,Dv=ring_form(ee,[u0/Wv,u1/Wv,I1/Wv],[1/v for v in la],Fp(0),I1); M=[r[:8] for r in M[:8]]; M[0][1]=M[0][1]+2*mu; M[1][0]=M[1][0]+2*mu
            sv=12*mu*Wv*Wv*qv; scv=Wv*(Wv*qv)*(qv/hv)*(qv*qv/hv)*(qv/hv); con=8*u0*u1*(la[0]*la[1]*la[2])**2/Wv**3/(Fp(6)**5*scv*scv)
            lp=lambda m:la[0]**m[0]*la[1]**m[1]*la[2]**m[2]
            p0,p1,p2,t1=(ev(Y,ab,y) for Y in (P0,P1,P2,T1))
            okk&=det_field(M)==con*(p0/(dv**r0*lp(mx0))+sv*(2*p1+sv*p2)/(dv**r1*lp(mx)))
            s1=12*Dv[1]*Wv*Wv*qv; okk&=2*t1==la[1]**2*(2*p1+s1*p2)
            okk&=not det_field(M)==con*(p0/(dv**r0*lp(mx0))+sv*(2*p1-sv*p2)/(dv**r1*lp(mx)))     # wrong sign must be seen
        return okk
    # det(mu)*positive = P0' + 2 s P1' + s^2 P2', s=12 mu W^2 q.  At mu=D_k: s = 2 y_k^2 [..]/lambda_k^2
    return ok,T,cnt,log,lambda:good,t0,identity_test
# ---------------------------------------------------------------- numerical part: independent tests in H^3
import numpy as np
def sphere(nt,nph):
    z,w=np.polynomial.legendre.leggauss(nt); ph=2*np.pi*(np.arange(nph)+.5)/nph; r=np.sqrt(1-z*z)
    U=np.stack([np.outer(r,np.cos(ph)),np.outer(r,np.sin(ph)),np.outer(z,np.ones(nph))],-1).reshape(-1,3)
    return U,np.repeat(w*2*np.pi/nph,nph)
class Score:
    """Exact radial integration of the score partition s_i=sig_i.X-a_i t-beta_i (i=1..3), s_0=0."""
    def __init__(s,nt=60,nph=120,seed=0):
        U,s.w=sphere(nt,nph); A=np.linalg.qr(np.random.default_rng(seed).normal(size=(3,3)))[0]; s.U=U@A
    def __call__(s,sig,a,be):
        sg=np.vstack([np.zeros(3),sig]); a=np.concatenate([[0],a]); be=np.concatenate([[0],be]); P=s.U@sg.T; n=len(s.U); br=[np.zeros(n)]
        for i in range(4):
            for j in range(i):      # (p-a)/2 e^r -(p+a)/2 e^-r - b = 0 ,  z=e^r
                p=P[:,i]-P[:,j]; A=(p-(a[i]-a[j]))/2; C=-(p+(a[i]-a[j]))/2; B=-(be[i]-be[j]); dd=B*B-4*A*C; sq=np.sqrt(np.maximum(dd,0))
                with np.errstate(all='ignore'):
                    for sgn in (1,-1):
                        z=(-B+sgn*sq)/(2*A); r=np.where((dd>0)&(z>1)&np.isfinite(z),np.log(np.maximum(z,1)),0.); br.append(np.minimum(r,30.))
        br=np.sort(np.array(br),0); lo,hi=br[:-1],br[1:]; m=(lo+hi)/2; sh,ch=np.sinh(m),np.cosh(m)
        val=np.stack([P[:,i]*sh-a[i]*ch-be[i] for i in range(4)]); arg=np.argmax(val,0)
        V=lambda r:np.sinh(2*r)/4-r/2; Ct=lambda r:np.sinh(r)**3/3; Sx=lambda r:np.cosh(r)**3/3-np.cosh(r)
        dV,dT,dX=V(hi)-V(lo),Ct(hi)-Ct(lo),Sx(hi)-Sx(lo); v=np.zeros(3); N=np.zeros((3,4))
        for i in (1,2,3):
            k=arg==i; v[i-1]=(s.w*(dV*k).sum(0)).sum(); N[i-1,3]=3*(s.w*(dT*k).sum(0)).sum(); N[i-1,:3]=3*((s.w*(dX*k).sum(0))[:,None]*s.U).sum(0)
        phi=(sig*N[:,:3]).sum()-(a[1:]*N[:,3]).sum()-3*(be[1:]*v).sum(); return phi,v,N
J4=np.diag([1.,1,1,-1]); SST=np.linalg.cholesky((np.eye(3)+np.ones((3,3)))/2)
def standard(v,sc):
    from scipy.optimize import brentq
    k=np.array([1/np.tanh(brentq(lambda r:np.pi*(np.sinh(2*r)-2*r)-x,1e-6,20)) for x in v])
    def L_of(k):       # N=L c for the standard bubble
        L=sc(SST,k,-k)[2][:,:3]@np.linalg.inv(SST); return (L+L.T)/2
    for _ in range(60):
        f=sc(SST,k,-k)[1]-v
        if np.abs(f/v).max()<1e-7: break
        d=np.linalg.solve(L_of(k)*(k-1),f); k=1+(k-1)*np.exp(d*min(1,.4/np.abs(d).max()))
    L=L_of(k); g=(np.eye(3)+np.ones((3,3)))/2-np.outer(k,k); return k,L,-np.trace(L@g)
def mi_test(log,seed=1,n=24):
    rng=np.random.default_rng(seed); sc=Score(); U,wu=sphere(36,72); nr=500; worst=-9; eq=0
    for it in range(n):
        R=rng.uniform(.8,3.); r=(np.arange(nr)+.5)*(R+1.5)/nr; wr=np.sinh(r)**2*(R+1.5)/nr; X=np.sinh(r)[:,None,None]*U[None]; t=np.cosh(r)[:,None]*np.ones(len(U))
        lab=np.zeros(t.shape,int)
        for j in range(3+3*(it%3)):     # one, two or three balls per cell, later balls cut earlier ones
            d=rng.uniform(0,R); u=rng.normal(size=3); u/=np.linalg.norm(u); rad=rng.uniform(.3,1.4); cd=np.cosh(d)*t-np.sinh(d)*(X@u); lab[cd<np.cosh(rad)]=j%3+1
        W=wr[:,None]*wu; v=np.array([W[lab==i].sum() for i in (1,2,3)])
        if v.min()<1e-2: continue
        N=np.array([np.concatenate([3*(W[lab==i][:,None]*X[lab==i]).sum(0),[3*(W*t)[lab==i].sum()]]) for i in (1,2,3)])
        k,L,I=standard(v,sc); M=np.trace(np.linalg.solve(L,N@J4@N.T)); worst=max(worst,(M+I)/I)
        Ns=sc(SST,k,-k)[2]; eq=max(eq,abs(np.trace(np.linalg.solve(L,Ns@J4@Ns.T))+I)/I)
    log('  %d random clusters with up to three balls per cell: largest (M(E)+I(v))/I(v) = %.4f (must be <0), equality error for standard bubbles %.1e'%(n,worst,eq)); return worst<-1e-3 and eq<2e-3
def sqrtm(S): w,Q=np.linalg.eigh(S); return (Q*np.sqrt(w))@Q.T
def concavity_test(log,seed=2,n=12):
    from scipy.optimize import minimize
    rng=np.random.default_rng(seed); sc=Score(40,80); worst=-9; cnt=0
    while cnt<n:
        sig=rng.normal(size=(3,3))*rng.uniform(.3,1.5); S0=sig@sig.T
        if np.linalg.eigvalsh(S0)[0]<.02: continue
        s0=sqrtm(S0); nn=np.linalg.norm(s0,axis=1); a0=nn*rng.uniform(1.05,2.,3); b0=-np.sqrt(np.maximum(a0**2-nn**2,0))*rng.uniform(1.1,2.5,3); f0,v,N=sc(s0,a0,b0)
        if v.min()<.02*v.sum(): continue
        T=N[:,3]; R=rng.normal(size=(3,3)); Sd=R+R.T; Sd*=np.linalg.eigvalsh(S0)[0]/np.abs(np.linalg.eigvalsh(Sd)).max()
        def H(S):
            s=sqrtm(S); sl=np.linalg.norm(s,axis=1)
            def fun(z):
                a,b=sl+np.exp(z[:3]),z[3:]; p,vv,NN=sc(s,a,b); return p+a@T+3*b@v,np.concatenate([(T-NN[:,3])*np.exp(z[:3]),3*(v-vv)])
            return minimize(fun,np.concatenate([np.log(a0-nn),b0]),jac=True,method='BFGS',options=dict(gtol=1e-7*v.sum(),maxiter=300)).fun
        eps=.3; h0=f0+a0@T+3*b0@v; d=(H(S0+eps*Sd)+H(S0-eps*Sd)-2*h0)/(eps**2*abs(h0)); worst=max(worst,d); cnt+=1
    log('  %d random second differences of S -> H(S,T): largest relative value %.2e (must be <0)'%(n,worst)); return worst<0
def axis_rule(sg,a,be):
    """Angular rule for partitions symmetric about the z axis.  Panels are graded towards every angle where the radial
    integral is not smooth: directions tangent to an interface, triple points and the two poles."""
    from itertools import combinations
    S=np.append(0,sg[:,2]); A=np.append(0,a); B=np.append(0,be); brk=[0.,np.pi]
    for i,j in combinations(range(4),2):
        d=(A[i]-A[j])**2-(B[i]-B[j])**2; s=S[i]-S[j]
        if d>=0 and s!=0 and np.sqrt(d)<abs(s): c=np.sqrt(d)/abs(s); brk+=[np.arccos(c),np.arccos(-c)]
    for i,j,k in combinations(range(4),3):
        M=np.array([[S[i]-S[j],-(A[i]-A[j])],[S[i]-S[k],-(A[i]-A[k])]])
        if abs(np.linalg.det(M))>1e-12:
            x,t=np.linalg.solve(M,[B[i]-B[j],B[i]-B[k]]); q=t*t-x*x-1
            if t>0 and q>=0: brk.append(np.arctan2(np.sqrt(q),x))
    brk=np.unique(brk); g,w=np.polynomial.legendre.leggauss(10); grade=np.concatenate([[0],.5*.2**np.arange(11,-1,-1.)]); grade=np.concatenate([grade,1-grade[-2::-1]]); th=[]; W=[]
    for lo,hi in zip(brk[:-1],brk[1:]):
        e=lo+(hi-lo)*grade; m=np.diff(e)[:,None]; t=e[:-1,None]+m*(g+1)/2; th.append(t.ravel()); W.append((w/2*m*np.sin(t)).ravel())
    th=np.concatenate(th); W=np.pi*np.concatenate(W); z=0*th
    return np.concatenate([np.stack([c*np.sin(th),z,np.cos(th)],-1) for c in (1,-1)]),np.concatenate([W,W])
def ring_model_test(log,seed=3,n=40):
    """second derivative of Phi in H^3 along planar directions against the exact planar form; also N=L_E c"""
    rng=np.random.default_rng(seed); sc=Score(8,8); worst=0; wn=0
    for it in range(n):
        e=[1.,1+rng.uniform(.5,2)]; e.append(e[1]+rng.uniform(.5,2)); om=rng.dirichlet([3,3,3]); X=rng.uniform(.3,.8,3); cen=rng.uniform(.3,.8)/e[1]; e=[z*cen for z in e]
        R,D=ring_form(e,list(om),list(X),0.,1.); z=rng.normal(size=9); S=sum(om/X); th=om/X/S
        E=[(q,1/q) for q in e]; p=[sum(om[i]*E[i][c] for i in range(3)) for c in (0,1)]; V=[[p[c]+X[k]*(E[k][c]-p[c]) for c in (0,1)] for k in range(3)]
        ell=[]                      # ell_i=s_i-s_m, zero on V_jV_k, -1 at p, light-cone coefficients (c0,c1,b)
        for i in range(3): j,k=[y for y in range(3) if y!=i]; ell.append(np.linalg.solve(np.array([[*V[j],-1.],[*V[k],-1.],[*p,-1.]]),[0,0,-1.]))
        f=[]                        # first variation of the same four scores, d_i=(psi+S chi_i)/S
        Zh=[(E[k][0]-p[0],E[k][1]-p[1]) for k in range(3)]; g=lambda k,i,j,Y:np.array([Zh[k][0]*Y[1][0]-Zh[k][1]*Y[0][0],Zh[k][0]*Y[1][1]-Zh[k][1]*Y[0][1]])/(om[i]*om[j])
        Y=np.array([[z[2]+z[8],z[3]],[z[4],z[2]-z[8]]]); c01=np.append(g(2,0,1,Y),z[6]); c31=np.append(-g(0,1,2,Y),z[7]); psi=np.array([z[0],z[1],z[5]]); ch1=-th[0]*c01-th[2]*c31
        f=[psi/S+c for c in (ch1+c01,ch1,ch1+c31)]
        conv=lambda c:(-(c[0]-c[1]),-(c[0]+c[1]),c[2])   # c0(t+x)+c1(t-x)-b = sigma x - a t - b  with sigma=c0-c1, a=-(c0+c1)
        sc4=lambda ep:[ell[i]+ep*f[i] for i in range(3)]
        def Phi(ep):
            l=sc4(ep); rel=[l[0]-l[1],l[2]-l[1],-l[1]]; sg=np.zeros((3,3)); a=np.zeros(3); b=np.zeros(3)
            for q in range(3): sg[q,2]=rel[q][0]-rel[q][1]; a[q]=-(rel[q][0]+rel[q][1]); b[q]=rel[q][2]
            sc.U,sc.w=axis_rule(sg,a,b); return sc(sg,a,b),sg,a
        rd=[f[0]-f[1],f[2]-f[1],-f[1]]
        def dPhi(ep): _,vv,NN=Phi(ep)[0]; return sum((rd[g][0]-rd[g][1])*NN[g,2]+(rd[g][0]+rd[g][1])*NN[g,3]-3*rd[g][2]*vv[g] for g in range(3))
        (P0,v,N),sg,a=Phi(0); h=1e-3*min(1,1/np.abs(np.array(f)).max()); d2=(8*(dPhi(h)-dPhi(-h))-(dPhi(2*h)-dPhi(-2*h)))/(12*h)
        q=lambda u,w:(u[0]*w[1]+u[1]*w[0])/2-1; Fu=3*v[2]; tot=0; LE=np.zeros((4,4)); gam=f+[np.zeros(3)]     # the unbounded cell is the one opposite to the middle point
        for i in range(3):
            j,k=[y for y in range(3) if y!=i]; w=Fu*th[i]*(q(V[j],V[j])+q(V[k],V[k])+q(V[j],V[k]))/3; c=f[i]; tot+=w*4*c[0]*c[1]; LE[i,3]=LE[3,i]=w; c=f[j]-f[k]; w=Fu*th[j]*th[k]*D[i]; tot+=w*4*c[0]*c[1]; LE[j,k]=LE[k,j]=w
        W=z@np.array(R)@z/S**2; worst=max(worst,abs((d2+tot)/Fu-W)/(abs(d2/Fu)+abs(W)))
        L=np.diag(LE.sum(1))-LE; c=np.column_stack([sg,a]); wn=max(wn,np.abs(L[np.ix_([0,2,3],[0,2,3])]@c-N).max()/np.abs(N).max())
    log('  %d random rings in H^3: planar form against the derivative of the exact gradient of Phi, relative error %.1e.  N=L_E c, relative error %.1e'%(n,worst,wn)); return worst<1e-6 and wn<1e-9

# ---------------------------------------------------------------- exact part: kernels of the wave comparison
def wave_identities(log):
    import sympy as sp
    eta,x1,x2,x3=sp.symbols('eta x1 x2 x3',positive=True); ph=sp.Function('phi')(eta,x1,x2,x3); r2=x1**2+x2**2+x3**2
    box=lambda f:-eta**2*sp.diff(f,eta,2)+2*eta*sp.diff(f,eta)+eta**2*sum(sp.diff(f,x,2) for x in (x1,x2,x3))
    u=2*eta/(r2-eta**2); z=lambda f:sp.simplify(sp.together(f))==0
    a=z(box(u**3)); b=z(box(u**2)-2*u**2)
    c=sp.expand(box(eta*ph)-2*eta*ph+eta**3*(sp.diff(ph,eta,2)-sum(sp.diff(ph,x,2) for x in (x1,x2,x3))))==0
    bad=z(box(u**2)-3*u**2)
    log('  Box u^3=0: %s, Box u^2=2u^2: %s, Box(eta phi)-2 eta phi=-eta^3(phi_tt-Lap phi): %s, wrong identity Box u^2=3u^2 rejected: %s'%(a,b,c,not bad))
    return a and b and c and not bad
def main():
    log=lambda s:print(s,flush=True); res=[]; t=time.time()
    def claim(n,ok,txt): res.append(bool(ok)); log('CLAIM %d: %s  %s  [%.0f s]'%(n,'PASS' if ok else 'FAIL',txt,time.time()-t))
    claim(1,wave_identities(log),'exact kernel identities behind Box V=0, Box P=2P and the flat wave equation')
    ok,T,cnt,log_,good,t0,idt=ring_theorem(log); n1=cnt(T(1)); g1=good(); n0=cnt(T(0))
    log('  combination at mu=D_1 (middle index): %d coefficients, %d negative.  Formula for D_k: %s'%(n1+(g1,)))
    log('  negative control, same combination at mu=D_0: %d negative coefficients (must be >0)'%n0[1])
    idok=idt(3); log('  identity test of the polynomials against elimination at 3 random points of the field with 2^61-1 elements: %s'%idok)
    claim(2,ok and idok and g1 and n1[1]==0 and n1[0]>0 and n0[1]>0,'exact: ring determinant >0 for all rings and 0<=mu<=min D_k (coefficients of one sign)')
    e=[F(1),F(2),F(7,2)]; om=[F(1,5),F(1,2),F(3,10)]; X=[F(1,2),F(2,3),F(1,3)]; R,D=ring_form(e,om,X,F(0),F(1)); I=[]
    for mu in (F(0),min(D)/2):
        M=[r[:] for r in R]; M[0][1]+=2*mu; M[1][0]+=2*mu; I.append(inertia(M))
    Rt,Dt=ring_form(e,om,[F(99,100)]*3,F(0),F(1)); ctl=[]
    for mu in (min(Dt)/2,F(10**6)):       # thin ring: inside the allowed range of mu, then far outside of it
        M=[r[:] for r in Rt]; M[0][1]+=2*mu; M[1][0]+=2*mu; ctl.append(inertia(M))
    I.append(ctl[0]); far=ctl[1]
    log('  inertia (pos,neg,zero) at one rational ring: mu=0 %s, mu=min D/2 %s, thin ring mu=min D/2 %s, negative control thin ring mu=10^6 %s'%(I[0],I[1],I[2],far))
    import random
    rnd=random.Random(7); tot=0; good3=0
    for it in range(120):
        big=10**(it%4+1); pr=lambda:F(rnd.randint(1,big),rnd.randint(1,big)); e0=pr(); e1=e0+pr(); E3=[e0,e1,e1+pr()]; th=[pr() for _ in range(3)]; th=[v/sum(th) for v in th]; lam=[1+pr() for _ in range(3)]
        for m in (F(0),F(1,2),F(1)): tot+=1; good3+=inertia(ring_form_direct(E3,th,lam,m))==(6,2,1)
    log('  cross-check with a second construction of the form: inertia (6,2,1) in %d of %d exact cases (mu=0, min D/2, min D)'%(good3,tot))
    claim(3,good3==tot and I==[(6,2,1)]*3 and far!=(6,2,1),'exact: inertia (6,2,1) at one ring, so by Claim 2 and connectedness at every ring')
    claim(4,ring_model_test(log),'numerical test: planar ring form and N=L_E c agree with integration in H^3')
    a=concavity_test(log); b=mi_test(log)
    claim(5,a and b,'numerical test: concavity of H(.,T) and the moment inequality M(E)<=-I(v) on random clusters')
    log('The theorem is proved in proof.md. This program checks Claims 1 to 5 only.'); sys.exit(0 if all(res) else 1)
if __name__=='__main__': main()
