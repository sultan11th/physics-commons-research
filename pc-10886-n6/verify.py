#!/usr/bin/env python3
"""Certified lower and upper bounds for the four-point function of a scalar in unitary 3D conformal field theories.

Usage: python3 -I verify.py      (numpy needed, reads certificates.json, exit status 0 only if every claim passes)

What is checked. proof.md reduces every claim to finitely many strict polynomial inequalities, one set per functional in
certificates.json. This program proves these inequalities in midpoint-radius arithmetic: every number is a pair (m,r) of doubles
that encloses the exact value, and only the IEEE-754 rules for + - * / and sqrt are used for the error bounds (numpy's log is only
used as a guess that is then verified). The functionals come from linear programs. Nothing of that search is needed here.
What rests on the written proof and is not tested here: Lemmas 1 to 7 of proof.md, that is the state expansion with nonnegative
coefficients, the duality argument, the recursion for the coefficients, the cut of the tail, and the reduction to the domain.
"""
import json,math,os,sys,time
import numpy as np
from fractions import Fraction as Fr
from math import comb, factorial
U=2.0**-53; TINY=1e-290
class Ball:
    __slots__=('m','r')
    __array_priority__=100
    def __init__(s,m,r=None):
        s.m=np.asarray(m,dtype=np.float64); s.r=np.zeros_like(s.m) if r is None else np.asarray(r,dtype=np.float64)
    @property
    def shape(s): return s.m.shape
    def __getitem__(s,i): return Ball(s.m[i],s.r[i])
    def __neg__(s): return Ball(-s.m,s.r)
    def __add__(s,o):
        o=ball(o); m=s.m+o.m
        return Ball(m,(s.r+o.r+U*np.abs(m))*(1+8*U)+TINY)
    __radd__=__add__
    def __sub__(s,o): return s+(-ball(o))
    def __rsub__(s,o): return ball(o)+(-s)
    def __mul__(s,o):
        o=ball(o); m=s.m*o.m
        return Ball(m,(np.abs(s.m)*o.r+s.r*(np.abs(o.m)+o.r)+U*np.abs(m))*(1+16*U)+TINY)
    __rmul__=__mul__
    def inv(s):
        lo=(np.abs(s.m)-s.r)*(1-4*U)
        assert (lo>0).all(),'division by a ball containing 0'
        m=1/s.m
        return Ball(m,(s.r/lo*np.abs(m)+U*np.abs(m))*(1+16*U)+TINY)
    def __truediv__(s,o): return s*ball(o).inv()
    def __rtruediv__(s,o): return ball(o)*s.inv()
    def up(s): return (s.m+s.r)+2*U*(np.abs(s.m)+s.r)+TINY      # upper bound
    def lo(s): return (s.m-s.r)-2*U*(np.abs(s.m)+s.r)-TINY      # lower bound
    def mag(s): return (np.abs(s.m)+s.r)*(1+4*U)+TINY
    def T(s,*a): return Ball(s.m.transpose(*a),s.r.transpose(*a))
    def rs(s,*a): return Ball(s.m.reshape(*a),s.r.reshape(*a))
def ball(o): return o if isinstance(o,Ball) else Ball(o)
def dot(A,B,axes):
    "tensordot of balls. Error of a floating dot product of length n is at most g_n*sum|a||b| (any order, with or without FMA)"
    A=ball(A);B=ball(B)
    if isinstance(axes,int): n=int(np.prod(A.shape[A.m.ndim-axes:]))
    else: n=int(np.prod([A.shape[i] for i in np.atleast_1d(axes[0])]))
    g=(n+3)*U*1.01; aA=np.abs(A.m); aB=np.abs(B.m)
    m=np.tensordot(A.m,B.m,axes)
    r=np.tensordot(aA*g+A.r,aB+B.r,axes)+np.tensordot(aA,B.r,axes)
    return Ball(m,r*(1+(2*n+20)*U)+n*TINY)
def bsum(A,axis):
    A=ball(A); n=A.shape[axis]
    return Ball(A.m.sum(axis),(A.r.sum(axis)+(n+2)*U*1.01*np.abs(A.m).sum(axis))*(1+(2*n+10)*U)+n*TINY)
def stack(L,axis=0): return Ball(np.stack([x.m for x in L],axis),np.stack([x.r for x in L],axis))
def concat(L,axis=0): return Ball(np.concatenate([x.m for x in L],axis),np.concatenate([x.r for x in L],axis))
def fb(q):
    "ball of an exact rational"
    m=float(q); return m,(abs(m)*U*1.0001+1e-300 if Fr(m)!=q else 0.0)
def fball(L):
    a=np.array(L,dtype=object); m=np.zeros(a.shape); r=np.zeros(a.shape)
    for i in np.ndindex(a.shape): m[i],r[i]=fb(Fr(a[i]))
    return Ball(m,r)
_s=10**50
from math import isqrt
S2LO=Fr(isqrt(2*_s*_s),_s); S2HI=S2LO+Fr(1,_s); S3LO=Fr(isqrt(3*_s*_s),_s); S3HI=S3LO+Fr(1,_s)
def hull(lo,hi):
    m=float((lo+hi)/2); r=max(hi-Fr(m),Fr(m)-lo); return m,float(r)*(1+4*U)+1e-300
def q2ball(a,b):
    v=[a+b*S2LO,a+b*S2HI]; return hull(min(v),max(v))
RS=Ball(*hull(3-2*S2HI,3-2*S2LO)); RT=Ball(*hull(2-S3HI,2-S3LO))
def bpow(b,n):
    p=Ball(np.ones_like(b.m))
    for _ in range(n): p=p*b
    return p
def bexp(x):
    "exp of a ball: exp(m)=(T(m/2^k))^(2^k), Taylor degree 18 with |m/2^k|<=1/4, remainder <= |y|^19/19!*e^|y|"
    x=ball(x); k=max(0,int(np.ceil(np.log2(max(1e-9,np.abs(x.m).max()))))+3)
    y=Ball(x.m/2.0**k); assert (np.abs(y.m)<=.25).all()
    s=Ball(np.ones_like(y.m))
    for i in range(18,0,-1): s=s*y/float(i)+1.0
    s=s+Ball(np.zeros_like(y.m),np.full_like(y.m,.25**19/factorial(19)*1.3))
    for _ in range(k): s=s*s
    # radius of the argument: |e^{m+d}-e^m| <= e^m*(e^|d|-1) <= e^m*|d|*(1+|d|) for |d|<=1
    assert (x.r<=1).all()
    return Ball(s.m,(s.r+s.mag()*x.r*(1+x.r))*(1+16*U)+TINY)
def ipow(x,n):
    "x^n for floats x>=0 as a ball, by repeated multiplication"
    p=Ball(np.ones_like(np.asarray(x,float)))
    for _ in range(n): p=p*x
    return p
def xup(z):
    "upper bound of e^z for floats z"
    return bexp(Ball(np.asarray(z,float)*1.0)).up()
def blog(v):
    "log of a positive ball: y=fl(log m), then exp(y)=e, log v = y+log(v/e), |log(1+d)|<=|d|/(1-|d|)"
    v=ball(v); y=np.log(v.m); d=v/bexp(Ball(y))-1.0; dm=d.mag(); assert (dm<.5).all()
    return Ball(y,dm/(1-dm)*(1+16*U)+TINY)
def bcossin(x):
    "cos and sin of a ball with |x|<=4 by Taylor of x/8 (remainder < 2^-22/22!) and three doublings"
    x=ball(x); assert (np.abs(x.m)<=4).all()
    y=Ball(x.m/8.0); c=Ball(np.ones_like(y.m)); y2=y*y; 
    C=Ball(np.ones_like(y.m)); S=Ball(np.ones_like(y.m))
    for i in range(10,0,-1):
        C=1.0-C*y2/float((2*i-1)*2*i); S=1.0-S*y2/float(2*i*(2*i+1))
    S=S*y; e=Ball(np.zeros_like(y.m),np.full_like(y.m,1e-25)); C=C+e; S=S+e   # |y|<=1/2: remainder <2^-22/22!
    for _ in range(3): C,S=C*C-S*S,2.0*C*S
    return Ball(C.m,(C.r+x.r)*(1+8*U)),Ball(S.m,(S.r+x.r)*(1+8*U))
PI2=Ball(np.float64(1.5707963267948966),np.float64(7e-17))   # pi/2 = 1.57079632679489661923...
# ---------------------------------------------------------------- exact derivative tables
def comps(L): return [(m,n) for m in range(L+1) for n in range(m) if (m+n)%2==1 and m+n<=L]
def cpoly(K):
    "P_j(cosh s)=sum_k c_k(J)s^(2k), J=j(j+1), from w''+coth(s)w'=Jw"
    ch=[Fr(1,factorial(2*i)) for i in range(K+1)]; sh=[Fr(1,factorial(2*i+1)) for i in range(K+1)]; h=[]
    for i in range(K+1): h.append(ch[i]-sum(h[q]*sh[i-q] for q in range(i)))
    c=[[Fr(1)]]
    for k in range(1,K+1):
        r=[Fr(0)]*(k+1)
        for q,v in enumerate(c[k-1]): r[q+1]+=v
        for i in range(1,k):
            for q,v in enumerate(c[k-i]): r[q]-=h[i]*2*(k-i)*v
        c.append([v/(4*k*k) for v in r])
    return c
def Mpoly(L):
    """M[comp][(i,k,b)]=p: the coefficient of E^i J^k x^b is p*sqrt(2)^i in the y^m yb^n Taylor coefficient of
       ((1-y)(1-yb))^x (r/r*)^E P_j(cos phi), rho=r e^{i phi}, z=(1+y)/2"""
    a=[Fr(comb(2*k,k),4**k) for k in range(L+1)]
    tau=[Fr(0)]+[sum(a[k]*(-1)**(m-k) for k in range(m+1))/(m+1) for m in range(L)]   # times sqrt2
    e=[{(0,0):Fr(1)}]      # coefficient of E^i x^b is value*sqrt2^i : store the rational part only
    for m in range(1,L+1):
        c={}
        for k in range(1,m+1):
            for (i,b),v in e[m-k].items():
                c[(i+1,b)]=c.get((i+1,b),0)+v*tau[k]*Fr(k,2*m); c[(i,b+1)]=c.get((i,b+1),0)-v*Fr(1,m)
        e.append(c)
    def dE(p,t):
        for _ in range(t): p={(i-1,b):v*i for (i,b),v in p.items() if i>0}
        return p
    c=cpoly(L//2); out=[]
    de=[[dE(p,t) for t in range(m+1)] for m,p in enumerate(e)]
    for (m,n) in comps(L):
        T={}
        for k in range((m+n)//2+1):
            S={}
            for t in range(max(0,2*k-n),min(m,2*k)+1):
                f=comb(2*k,t)*(-1)**t
                for (i,b),u in de[m][t].items():
                    for (i2,b2),w in de[n][2*k-t].items():
                        S[(i+i2,b+b2)]=S.get((i+i2,b+b2),0)+f*u*w
            for (i,b),v in S.items():
                for kk,cc in enumerate(c[k]):
                    if cc: T[(i,kk,b)]=T.get((i,kk,b),0)+v*cc*2**k   # sqrt2^(i+2k)
        out.append(T)
    return out
def Mcontrols(MP,L,x0,x1):
    """tables [0..2]: Bernstein controls in x on [x0,x1] of the quadratic interpolant at x0,(x0+x1)/2,x1.
       table [3]: enclosure of w^3/124*d^3/dx^3 for all x in [x0,x1] (interpolation error <= w^3/(72 sqrt3)*max|third derivative|)"""
    x0=Fr(x0);x1=Fr(x1);xm=(x0+x1)/2;w=x1-x0; nc=len(MP)
    m=np.zeros((4,nc,L+1,L//2+1)); r=np.zeros_like(m)
    for c,T in enumerate(MP):
        co={}
        for (i,k,b),v in T.items(): co.setdefault((i,k),{})[b]=v
        for (i,k),pb in co.items():
            f=[sum(v*x**b for b,v in pb.items()) for x in (x0,xm,x1)]
            d3=w**3/124*sum(v*b*(b-1)*(b-2)*xm**(b-3) for b,v in pb.items() if b>=3)
            d4=w**4/248*sum(abs(v)*b*(b-1)*(b-2)*(b-3)*x1**(b-4) for b,v in pb.items() if b>=4)
            s=Fr(2)**(i//2)
            for q,val in enumerate((f[0],2*f[1]-(f[0]+f[2])/2,f[2],d3)):
                val=val*s
                m[q,c,i,k],r[q,c,i,k]=q2ball(0,val) if i%2 else fb(val)
            r[3,c,i,k]+=float(d4*s)*1.5
    return Ball(m,r)
def xmerge(C,ax):
    "apply the x-interpolation allowance: index 3 of axis ax goes, in absolute value and coefficient by coefficient, into the radii of 0..2"
    t=lambda i:(slice(None),)*ax+(i,)
    A=C[t(slice(0,3))]; D=C[t(slice(3,4))]
    return Ball(A.m,(A.r+D.mag())*(1+8*U)+TINY)
def angular(kmax,J):
    """exact matrices: CE[k]: 2cos(2k phi)+1, CC[k]: 2 sin(2k phi) d/dphi, acting on P_j(cos phi), columns j<=J"""
    n=J+2*kmax+3
    def mulT(col):
        o={}
        for j,v in col.items():
            o[j+1]=o.get(j+1,0)+v*Fr(j+1,2*j+1)
            if j: o[j-1]=o.get(j-1,0)+v*Fr(j,2*j+1)
        return o
    CE=np.zeros((kmax+1,J+1,J+1)); CEr=np.zeros_like(CE); CC=np.zeros_like(CE); CCr=np.zeros_like(CE)
    for j in range(J+1):
        T=[{j:Fr(1)}]; T.append(mulT(T[0]))
        g=Fr(j*(j+1),2*j+1); S={}
        if j: S={j+1:g,j-1:-g}
        W=[S,{a:2*v for a,v in mulT(S).items()}]
        for A in (T,W):
            for i in range(2,2*kmax+1):
                q={a:2*v for a,v in mulT(A[-1]).items()}
                for a,v in A[-2].items(): q[a]=q.get(a,0)-v
                A.append(q)
        for k in range(1,kmax+1):
            for a,v in T[2*k].items():
                v=2*v+(1 if a==j else 0)
                if a<=J and v: CE[k,a,j],CEr[k,a,j]=fb(v)
            for a,v in W[2*k-1].items():
                if a<=J and v: CC[k,a,j],CCr[k,a,j]=fb(2*v)
    return Ball(CE,CEr),Ball(CC,CCr)
def sadd(x): return (x)*(1+8*U)+TINY
class Tables:
    """Taylor tables in t=D-c, |t|<=dl, order K, of the block coefficients B_nj (n<=N) for spin l. For l=0 everything is multiplied by D-1/2."""
    def __init__(s,N,Jmax,K): s.N,s.J,s.K=N,Jmax,K; s.CE,s.CC=angular(N//2,Jmax)
    def B(s,l,c,R):
        """c: array of centres. Returns list over n=0,2,..N of (js, Ball[j,iv,K+1], majorant[j,iv] on |t|<=R)"""
        c=np.asarray(c,float); I=len(c); K=s.K; out=[]
        b=Ball(np.zeros((1,I,K+1)))
        if l==0: b=concat([(Ball(c)-.5).rs(1,I,1),Ball(np.ones((1,I,1))),Ball(np.zeros((1,I,K-1)))],2); mj=np.abs(c-.5)[None]+R
        else: b.m[0,:,0]=1; mj=np.ones((1,I))
        out.append((np.array([l]),b,sadd(mj)))
        for q in range(1,s.N//2+1):
            n=2*q; js=np.arange(max(l-n,l%2),l+n+1,2); js=js[js>=0]
            rhs=Ball(np.zeros((len(js),I,K+1))); rm=np.zeros((len(js),I))
            for k in range(1,q+1):
                jp,b,mj=out[q-k]; nn=n-2*k
                ce=s.CE[k][np.ix_(js,jp)]; cc=s.CC[k][np.ix_(js,jp)]
                x=dot(ce,b,1); y=dot(cc,b,1)
                E=(Ball(c)+float(nn)).rs(1,I,1)
                rhs=rhs+x*E+y
                rhs=rhs+concat([Ball(np.zeros((len(js),I,1))),x[:,:,:-1]],2)
                rm=sadd(rm+sadd(sadd((ce.mag()@mj)*(1+60*U))*sadd(np.abs(c)+nn+R)[None]+(cc.mag()@mj)*(1+60*U)))
            bn=[];bm=[]
            for a,j in enumerate(js):
                if l==0 and n==2 and j==0:
                    # denominator 2(D-1/2): rhs came from B_00=(D-1/2), so B_20*(D-1/2) = (D-1/2)*rho/2 with rho=rhs/(D-1/2)
                    jp,b0,_=out[0]; e=s.CE[1][0,0]; k0=s.CC[1][0,0]   # rho=e*D+k0
                    # B_20 (times D-1/2) = rhs/(2(D-1/2)) where rhs=(D-1/2)*(e*D+k0)
                    v=[ (Ball(c)*e+k0)*.5, Ball(np.ones(I))*e*.5 ]+[Ball(np.zeros(I))]*(K-1)
                    bn.append(stack(v,1)); bm.append(sadd(sadd((np.abs(c)+R)*e.mag()+k0.mag())*.5)); continue
                al=(Ball(c)*2.0+float(n-3))*float(n)*.5+float((j-l)*(j+l+1)/2)
                lo=al.lo()-n*R*(1+4*U); assert (lo>0).all(),(l,n,j)
                ai=al.inv(); v=[rhs[a,:,0]*ai]
                for kk in range(1,K+1): v.append((rhs[a,:,kk]-v[-1]*float(n))*ai)
                bn.append(stack(v,1)); bm.append(sadd(rm[a]/lo))
            out.append((js,stack(bn,0),np.stack(bm,0)))
        return out
def polyconv(A,B,K):
    "product of truncated series in the last axis (balls, broadcasting)"
    out=[]
    for k in range(K+1): out.append(bsum(A[...,:k+1]*B[...,k::-1],-1))
    return stack(out,-1)
def cont(A,ax):  # move helper
    return Ball(np.moveaxis(A.m,ax,-1),np.moveaxis(A.r,ax,-1))
def Vtab(Bt,M,c,dl,R,K):
    """V[xc,comp,iv,k] Taylor coefficients in t of sum_{n<=N,j} B_nj(t) r*^n M(E=c+n+t,J), and the remainder bound rem[xc,comp,iv]"""
    X,nc,di,dk=M.shape; I=len(c); tot=None; mt=np.zeros((X,nc,I))
    p=Ball(np.float64(1.0))
    for q,(js,b,mj) in enumerate(Bt):
        n=2*q; E0=Ball(c)+float(n)
        pw=[Ball(np.ones(I))]
        for i in range(di): pw.append(pw[-1]*E0)
        S=Ball(np.zeros((di,di,I)))
        for i in range(di):
            for m in range(i+1):
                v=pw[i-m]*float(comb(i,m)); S.m[i,m]=v.m; S.r[i,m]=v.r
        MS=dot(M.T(0,1,3,2),S,1)            # [x,c,k,m,I]
        JJ=(js*(js+1)).astype(float); JP=stack([ipow(JJ,k) for k in range(dk)],0)
        mom=dot(JP,b,1)                      # [k,I,K+1]
        Rp=np.stack([float(ipow(R,m).up()) for m in range(di)])
        MSR=np.einsum('xckmi,m->xcki',MS.mag(),Rp)*(1+40*U)
        momm=np.einsum('kj,ji->ki',JP.mag(),mj)*(1+100*U)
        mt+=np.einsum('xcki,ki->xci',MSR,momm)*p.mag()*(1+60*U)
        acc=[]
        for kk in range(K+1):
            mm=min(kk,di-1)
            a=MS[:,:,:,:mm+1]; z=Ball(np.stack([mom.m[:,:,kk-m] for m in range(mm+1)],1),np.stack([mom.r[:,:,kk-m] for m in range(mm+1)],1)) # [k,m,I]
            t=a*z[None,None]; acc.append(bsum(t.rs(X,nc,dk*(mm+1),I),2))
        v=stack(acc,3)*p; tot=v if tot is None else tot+v
        p=p*RS*RS
    rr=dl/R*(1+4*U); rem=mt*(1+100*U)*float(ipow(rr,K+1).up())/(1-rr)*(1+1e-13)
    return tot,rem
# ---------------------------------------------------------------- positivity by Bernstein subdivision
def bernmat(d,k0=None):
    "tau^k on [-1,1] in Bernstein basis of degree d: matrix [i,k]"
    k0=d if k0 is None else k0
    return fball([[sum(Fr(comb(i,m),comb(d,m))*comb(k,m)*2**m*(-1)**(k-m) for m in range(min(i,k)+1)) for k in range(k0+1)] for i in range(d+1)])
def bernmat01(d):
    "u^k on [0,1]"
    return fball([[Fr(comb(i,k),comb(d,k)) if k<=i else Fr(0) for k in range(d+1)] for i in range(d+1)])
def split(C,ax):
    "de Casteljau at 1/2 along axis ax (>=1): returns left and right halves"
    m=np.moveaxis(C.m,ax,0); r=np.moveaxis(C.r,ax,0); d=m.shape[0]; Lm=np.empty_like(m);Lr=np.empty_like(m);Rm=np.empty_like(m);Rr=np.empty_like(m)
    for i in range(d):
        Lm[i]=m[0];Lr[i]=r[0];Rm[d-1-i]=m[-1];Rr[d-1-i]=r[-1]
        if i<d-1:
            m2=.5*(m[1:]+m[:-1]); r=(.5*(r[1:]+r[:-1])+U*np.abs(m2))*(1+8*U)+TINY; m=m2
    f=lambda a:np.moveaxis(a,0,ax)
    return Ball(f(Lm),f(Lr)),Ball(f(Rm),f(Rr))
def positive(C,rem,depth=14,maxbox=60000):
    """C: ball array [batch,d1+1,..] of Bernstein coefficients, rem [batch]: allowance. Proves poly-rem>0 on the unit box for every batch item.
       returns (ok, number of boxes, failing list (batch index, lo[], size[]))"""
    nd=C.m.ndim-1; idx=np.arange(C.shape[0]); lo=np.zeros((len(idx),nd)); sz=np.ones((len(idx),nd)); tot=0; bad=[]
    ax=tuple(range(1,nd+1)); dep=np.zeros(len(idx),int)
    while len(idx):
        tot+=len(idx); low=(C.m-C.r)*(1-0.0); low=low-4*U*(np.abs(C.m)+C.r)
        ok=low.min(axis=ax)>rem[idx]*(1+4*U)+TINY
        # certain failure: a corner value (vertex coefficient) not above rem
        k=~ok
        if not k.any(): break
        C=C[k];idx=idx[k];lo=lo[k];sz=sz[k];dep=dep[k]
        cm=C.m
        for a in range(nd): cm=np.take(cm,[0,-1],axis=a+1)
        cf=(cm.reshape(len(idx),-1).min(1)<=rem[idx])|(dep>=depth)
        if cf.any() or len(idx)>maxbox:
            sel=np.where(cf)[0] if cf.any() else np.arange(len(idx))
            for i in sel[:4000]:
                w=np.unravel_index(cm[i].argmin(),cm[i].shape); bad.append((int(idx[i]),lo[i]+sz[i]*np.array(w),sz[i]*(1-2*np.array(w))))   # worst vertex
            if len(idx)>maxbox: return False,tot,bad
            k=~cf; C=C[k];idx=idx[k];lo=lo[k];sz=sz[k];dep=dep[k]
            if not len(idx): break
        # axis with the largest second difference
        v=np.stack([np.abs(np.diff(C.m,n=2,axis=a+1)).max(axis=ax)*(C.m.shape[a+1]-1)**2 if C.m.shape[a+1]>2 else np.abs(np.diff(C.m,axis=a+1)).max(axis=ax)*(C.m.shape[a+1]-1)*.5 for a in range(nd)],1)
        w=v.argmax(1); nC=[];ni=[];nl=[];ns=[];ndp=[]
        for a in range(nd):
            s=np.where(w==a)[0]
            if not len(s): continue
            A,B=split(C[s],a+1); z=sz[s].copy(); z[:,a]*=.5; l2=lo[s].copy(); l2[:,a]+=z[:,a]
            nC+= [A,B]; ni+=[idx[s]]*2; nl+=[lo[s],l2]; ns+=[z,z]; ndp+=[dep[s]+1]*2
        C=concat(nC,0);idx=np.concatenate(ni);lo=np.concatenate(nl);sz=np.concatenate(ns);dep=np.concatenate(ndp)
    return len(bad)==0,tot,bad
class Window:
    """all tables for one interval [x0,x1] of Delta_sigma. gap: None (no assumption on scalars) or a list [(lo,hi),lowest continuum]"""
    def __init__(s,L,x0,x1,gap=None,Es=22,Ec=14,N=22,K=16,dl=.125,R=.75,MP=None,T=None,lmax=None):
        s.L,s.Es,s.Ec,s.N,s.K=L,Es,Ec,N,K; s.x0,s.x1=Fr(x0),Fr(x1); s.gapfree=gap is None
        s.jo=Fr(1,2) if gap is None else Fr(1)
        s.M=Mcontrols(MP or Mpoly(L),L,x0,x1); T=T or Tables(N,Es+N,K); s.T=T
        s.sets=[]    # (l, centres, half width, Bt, V, rem)
        for l in range(0,Es,2):
            if l==0:
                if gap is None: st=.5
                else:
                    (a,b),st=gap; a=Fr(a);b=Fr(b); c=float((a+b)/2); d=float(max(b-Fr(c),Fr(c)-a))*(1+4*U)
                    s.addset(T,l,np.array([c]),d,R)
            else: st=l+1
            c=np.arange(st+dl,Es,2*dl)
            if len(c): s.addset(T,l,c,dl,R)
        s.I=s.M[:,:,0,0]         # functional on the identity, controls [x,comp]
        s.tb=s.tailbasis(); s.BK=bernmat(K)
    def addset(s,T,l,c,d,R):
        Bt=T.B(l,c,R); V,rem=Vtab(Bt,s.M,c,d,R,s.K); s.sets.append((l,c,d,R,Bt,V,rem))
    def tailbasis(s):
        L=s.L; Es=Fr(s.Es); jo=s.jo; dk=L//2+1; dw=2*(dk-1)
        out=np.zeros((L+1,dk,L+1,dw+1)); outr=np.zeros_like(out)
        for k in range(dk):
            # q=[w(Es-jo s)(w(Es-jo s)+s)]^k as polynomial {(a,b)} in s^a w^b
            q={(0,0):Fr(1)}
            f={(0,2):Es*Es,(1,2):-2*jo*Es,(2,2):jo*jo,(1,1):Es,(2,1):-jo}
            for _ in range(k):
                n={}
                for (a,b),v in q.items():
                    for (a2,b2),v2 in f.items(): n[(a+a2,b+b2)]=n.get((a+a2,b+b2),0)+v*v2
                q=n
            for i in range(L-2*k+1):
                for (a,b),v in q.items(): out[i,k,a+L-i-2*k,b],outr[i,k,a+L-i-2*k,b]=fb(v*Es**i)
        X=dot(Ball(out,outr),bernmat01(L).T(1,0),([2],[0]))     # [i,k,b,sB]
        X=dot(X,bernmat01(dw).T(1,0),([2],[0]))                 # [i,k,sB,wB]
        s.id01=bernmat01(L)
        return X
    def check_tail(s,al,sense=1,half=False):
        """al [corner,comp]. half: sense*(1-P)>0, else -sense*P>0 for E>=Es, 0<=j<=E-jo (all x controls)"""
        P=dot(Ball(-sense*al),s.M,([1],[1]))     # [corner,x,i,k]
        C=dot(P.rs(-1,(s.L+1)*(s.L//2+1)),s.tb.rs((s.L+1)*(s.L//2+1),s.L+1,-1),1); sh=C.shape
        C=xmerge(C.rs(al.shape[0],4,sh[1],sh[2]),1).rs(-1,sh[1],sh[2])
        if half: # 1*s^L : Bernstein coefficients are 0,..,0,1
            C.m[:,-1,:]+=sense; C.r[:,-1,:]=C.r[:,-1,:]+U*np.abs(C.m[:,-1,:])+TINY
        ok,n,bad=positive(C,np.zeros(C.shape[0]),depth=40)
        return ok,n,[(i//3,i%3,lo+sz/2) for i,lo,sz in bad]
    def check_mid(s,al,sense=1,dmin=None):
        "-sense*al.V>0 for Ec<=D<=Es (corners only: the condition is affine in each cell coordinate)"
        dmin=s.Ec if dmin is None else dmin; ok=True; tot=0; bad=[]
        for (l,c,d,R,Bt,V,rem) in s.sets:
            k=c+d>dmin+1e-9
            if not k.any(): continue
            a=Ball(-sense*al); v=dot(a,V[:,:,k],([1],[1]))          # [corner,x,iv,k]
            v=v*dpow(d,s.K); C=xmerge(dot(v,s.BK,([3],[1])),1); sh=C.shape
            rr=np.einsum('ac,xci->axi',np.abs(al),rem[:3][:,:,k]+rem[3:][:,:,k])*(1+1e-13)
            o,n,b=positive(C.rs(-1,s.K+1),rr.ravel()); ok&=o; tot+=n
            for i,lo,sz in b:
                aa,xx,ii=np.unravel_index(i,sh[:3]); bad.append((l,c[k][ii]+d*(2*lo[0]-1),int(aa)))
        return ok,tot,bad
    def H(s,st,cell,dp,dq,upto=None,leg=None):
        """Taylor tensor [iv,a,b,k] of the block (in units (4r*)^D) in p,q in [-1,1], tau=t/d in [-1,1]; and remainder [iv]"""
        l,c,d,R,Bt,V,rem=st; k=np.ones(len(c),bool) if upto is None else c-d<upto-1e-9
        c=c[k]; I=len(c); K=s.K
        sc,hs,fc,hf=cell                          # balls (sc,fc), floats (hs,hf)
        tot=None; e=np.zeros(I); ah=hs; scm=float(sc.mag())
        # e^{sc t} series
        es=[Ball(np.float64(1.))]
        for m in range(1,K+1): es.append(es[-1]*sc/float(m))
        ES=stack(es,0)
        rr=d/R*(1+4*U); trunc=float(ipow(rr,K+1).up())/(1-rr)*(1+1e-13)
        p=bexp(sc*2.0)*RS*RS                      # (r/r*)^2 r*^2 per level
        eD=bexp(Ball(c)*sc)                       # e^{sc c}
        pn=Ball(np.float64(1.))
        if leg is None: leg=legtaylor(s.Es+s.N,fc,hf,dq)
        for q,(js,b,mj) in enumerate(Bt):
            n=2*q; b=b[:,k]; mj=mj[:,k]
            E0=c+float(n)                         # exact in floating point up to one rounding, used as a ball
            E0b=Ball(c)+float(n)
            # P_j(cos(fc+hf q)) = sum_b Phi[j,b] q^b
            Ph,Pe,Pm=leg[0][js],leg[1][js],leg[2][js]
            BP=dot(b.T(1,2,0),Ph,1)               # [I,K+1,b]
            # U[a,k]: hs^a/a! (E0+t)^a e^{sc t}
            u=ES; Ua=[Ball(np.broadcast_to(ES.m,(I,K+1)).copy(),np.broadcast_to(ES.r,(I,K+1)).copy())]
            for a in range(1,dp+1):
                w=Ua[-1]; w2=w*E0b.rs(I,1)+concat([Ball(np.zeros((I,1))),w[:,:-1]],1)
                Ua.append(w2*Ball(hs)/float(a))
            UU=stack(Ua,1)                        # [I,a,K+1]
            # convolution in t
            acc=[]
            for kk in range(K+1):
                x=UU[:,:,:kk+1]; y=BP[:,kk::-1,:]
                g=(kk+4)*U*1.01; ax=np.abs(x.m); ay=np.abs(y.m)
                mm=np.matmul(x.m,y.m); rrr=(np.matmul(ax*g+x.r,ay+y.r)+np.matmul(ax,y.r))*(1+100*U)+TINY
                acc.append(Ball(mm,rrr))
            w=(eD*pn).rs(I,1,1,1)
            H=stack(acc,3)*w; tot=H if tot is None else tot+H
            # remainders
            wm=(eD*pn).mag()
            Em=(np.abs(E0)+d)*(1+4*U); z=hs*Em
            e1=expm_tail(z,dp)*xup(scm*d)
            e2=xup(scm*d+z)
            mb=mj*wm[None]*(1+1e-13)
            e+=(mb.sum(0)*e1+(mb*Pe[:,None]).sum(0)*e2+(mb*Pm[:,None]).sum(0)*xup(scm*R+hs*(np.abs(E0)+R)*(1+4*U))*trunc)*(1+1e-12)
            pn=pn*p
        tot=tot*dpow(d,K)
        return k,tot,e
def dpow(d,K):
    p=[Ball(np.float64(1.))]
    for _ in range(K): p.append(p[-1]*float(d))
    return stack(p,0)
def expm_tail(z,d):
    "upper bound of sum_{i>d} z^i/i! for z>=0"
    return ipow(z,d+1).up()/float(factorial(d+1))*xup(z)*(1+1e-12)
_WT={}
def legweights(J):
    "P_j(cos f)=sum_k W[j,k] cos(k f), k=|j-2m|, weights a_m a_(j-m)>=0 with a_m=C(2m,m)/4^m, sum 1"
    if J not in _WT:
        T=[[Fr(0)]*(J+1) for _ in range(J+1)]
        for j in range(J+1):
            for m in range(j+1): T[j][abs(j-2*m)]+=Fr(comb(2*m,m)*comb(2*(j-m),j-m),4**j)
        _WT[J]=fball(T)
    return _WT[J]
def legtaylor(J,fc,hf,dq):
    """Taylor polynomials in q of P_j(cos(fc+hf q)), j=0..J, |q|<=1. Returns coefficients [j,b], remainder bounds [j],
       bounds [j] of the sum of the absolute values of the coefficients"""
    c1,s1=bcossin(fc); C=[Ball(np.float64(1.))]; S=[Ball(np.float64(0.))]
    for _ in range(J): a,b=C[-1],S[-1]; C.append(a*c1-b*s1); S.append(b*c1+a*s1)
    C=stack(C); S=stack(S); fr=np.arange(J+1.); W=legweights(J); x=(hf*fr)*(1+2*U); X=[]; pw=Ball(np.ones(J+1))
    for b in range(dq+1):
        if b: pw=pw*Ball(fr)*float(hf)/float(b)
        X.append([C,-S,-C,S][b%4]*pw)
    e=xup(x)
    pe=(W.mag()@ipow(x,dq+1).up())/factorial(dq+1)*(1+1e-12); pm=(W.mag()@e)*(1+1e-12)
    return dot(W,stack(X,1),1),pe,pm
def bil(al):
    "corner values (00,10,01,11) -> coefficients of 1,p,q,pq for p,q in [-1,1]"
    A=Ball(np.array([[1,1,1,1],[-1,1,-1,1],[-1,-1,1,1],[1,-1,-1,1]])*.25); return dot(A,Ball(al),1)
def check_low(s,al,cell,sense=1,dp=9,dq=9,upto=None,depth=14):
    """sense*(h-al(p,q).V)>0 on the cell for all D<=Ec (all D<=Es when upto is given). al [4,comp] or [1,comp] for a point (dp=dq=0)."""
    upto=s.Ec if upto is None else upto; ok=True; tot=0; bad=[]; mn=0.
    al=np.asarray(al); pt=al.shape[0]==1; co=Ball(al) if pt else bil(al)
    if not pt: BP,BQ=bernmat(dp),bernmat(dq)
    leg=legtaylor(s.Es+s.N,cell[2],cell[3],dq)
    for st in s.sets:
        l,c,d,R,Bt,V,rem=st
        if not (c-d<upto-1e-9).any(): continue
        k,H,e=s.H(st,cell,dp,dq,upto=upto,leg=leg)
        v=dot(co,V[:,:,k],([1],[1]))*dpow(d,s.K)        # [4 or 1, x, iv, k]
        X=3; I=v.shape[2]
        F=Ball(np.broadcast_to(H.m,(X,)+H.shape).copy(),np.broadcast_to(H.r,(X,)+H.shape).copy())  # [x,iv,a,b,k]
        for i,(a,b) in enumerate([(0,0)] if pt else [(0,0),(1,0),(0,1),(1,1)]):
            w=F[:,:,a,b]-v[i,:3]; F.m[:,:,a,b]=w.m; F.r[:,:,a,b]=w.r
        F=dot(F,s.BK.T(1,0),([4],[0]))                  # [x,iv,a,b,kB]
        # x allowance: |al(p,q).V3(t)| <= sum over 1,p,q,pq of the Bernstein form in t (coefficientwise)
        v3=dot(v[:,3],s.BK,([2],[1])).mag().sum(0)*(1+1e-14)   # [iv,kB]
        if pt: F=F.rs(X*I,s.K+1)
        else:
            F=dot(F,BP.T(1,0),([2],[0])); F=dot(F,BQ.T(1,0),([2],[0]))   # [x,iv,kB,aB,bB]
            F=F.rs(X*I,s.K+1,dp+1,dq+1)
        if sense<0: F=-F
        F=Ball(F.m,(F.r+np.tile(v3,(X,1)).reshape((X*I,s.K+1)+(1,)*(F.m.ndim-2)))*(1+8*U))
        am=np.abs(al).max(0)
        rr=(e[None]+np.einsum('c,xci->xi',am,rem[:3][:,:,k]+rem[3:][:,:,k]))*(1+1e-13)
        o,n,b=positive(F,rr.ravel(),depth=depth); ok&=o; tot+=n
        for i,lo,sz in b:
            xx,ii=np.unravel_index(i,(X,I)); mid=lo+sz/2
            bad.append((l,c[k][ii]+d*(2*mid[0]-1))+tuple(mid[1:]))
    return ok,tot,bad
def ucos(f):
    c,_=bcossin(Ball(f)); return c
F1MAX=101/64
def check_final(s,al,cell4,t,eps,ng=64):
    """1-al(p,q).I-eps-t*W>0 on the cell, W=1+A+B, A=u^x=(4/(Y+2c))^(2x), B=(u/v)^x=(4/(Y-2c))^(2x), Y=r+1/r, c=cos(phi).
       The left part is bilinear in the cell coordinates. On each mesh of the grid W is at most its bilinear interpolant plus
       hS^2/8*max|W_SS|+hF^2/8*max|W_FF|, S=log r, F=phi. With g=Y+-2c, a=2x: |A_SS|<=A*(a(a+1)Y^2/g^2+aY/g), |A_FF|<=A*(4a(a+1)/g^2+2a/g).
       In x: W is convex, so it lies below its chord, whose quadratic Bernstein controls are w0,(w0+w1)/2,w1."""
    s0,s1,f0,f1=cell4
    g=np.arange(ng+1)/ng; S=s0+(s1-s0)*g; F=f0+(f1-f0)*g            # exact: the cell corners are multiples of 1/64
    assert all((64*v)==round(64*v) for v in cell4)
    assert 0<=f0<f1<=F1MAX and s0<s1                                  # cos is monotone on [0,F1MAX], see below
    r=bexp(Ball(S))*RS; c=ucos(F).rs(1,-1); Y=(r+1.0/r).rs(-1,1); gp=Y+2.0*c; gm=Y-2.0*c
    la=blog(4.0/gp); lb=blog(4.0/gm); Ym=Y.mag().max(); w=[]; e=0.
    am=float(Ball(*fb(2*s.x1)).mag()); zA=zB=0.
    for x in (s.x0,s.x1):
        a=Ball(*fb(2*x)); A=bexp(la*a); B=bexp(lb*a); w.append((A+B+1.0).up()); zA=max(zA,A.up().max()); zB=max(zB,B.up().max())
    # extreme values of A, B, 1/g over the cell are taken at grid nodes (monotone in S, in F because 0<=F<=101/64<pi, and in x)
    for zm,gg in ((zA,gp),(zB,gm)):
        q=1/gg.lo().min()*(1+4*U)
        e+=zm*(((s1-s0)/ng)**2/8*(am*(am+1)*(Ym*q)**2+am*Ym*q)+((f1-f0)/ng)**2/8*(4*am*(am+1)*q*q+2*am*q))*(1+1e-12)
    W=np.stack([w[0],(w[0]+w[1])*.5*(1+4*U),w[1]],2)+e*(1+4*U)
    I=xmerge(dot(Ball(al),s.I,([1],[1])),1)                          # [corner,x]
    lam=np.stack([np.outer(1-g,1-g),np.outer(g,1-g),np.outer(1-g,g),np.outer(g,g)],0)
    m=dot(Ball(lam),I,([0],[0])).up()
    val=(1-m)-eps-t*W
    return bool((val>1e-9).all()),float((((1-m)-eps)/W).min())
def cut_error(s,cell4_s1,Gh,Rn=(57,64)):
    "(r/R)^Ec * (z/(1-z))^(2x) * G(1/2), z/(1-z)=4R/(1-R)^2"
    R=Fr(*Rn); q=bexp(Ball(cell4_s1))*RS/Ball(float(R)); y=4*R/(1-R)**2; assert q.up()<1
    return float((bpow(q,s.Ec)*bexp(blog(Ball(*fb(y)))*Ball(*fb(2*s.x1)))*Ball(Gh)).up()*(1+1e-12))
def mkcell(c4): 
    s0,s1,f0,f1=c4; return (Ball((s0+s1)/2),(s1-s0)/2,Ball((f0+f1)/2),(f1-f0)/2)
GAP=[('1.41205','1.41315'),3]
HALF=(Ball(np.float64(0.)),0.,Ball(np.float64(0.)),0.)
TET=(blog(RT/RS),0.,PI2,0.)
# ================================================================ the claims
HERE=os.path.dirname(os.path.abspath(__file__))
F1=Fr(101,64)      # > pi/2
def load():
    with open(os.path.join(HERE,'certificates.json')) as f: return json.load(f)
def fr(s): return Fr(s)
_MP={}; _TB={}
def window(L,x0,x1,gap,Ec):
    if L not in _MP: _MP[L]=Mpoly(L)
    if 'T' not in _TB: _TB['T']=Tables(22,44,16)
    return Window(L,x0,x1,gap,Es=22,Ec=Ec,MP=_MP[L],T=_TB['T'])
def alpha(ints,bits): return np.array(ints,dtype=np.float64)/2.0**bits     # exact: |ints| < 2^53
def check_point(c,Ghalf=None):
    """a functional for the square ('half') or the regular tetrahedron ('tet'). sense=+1: lower bound on G, -1: upper bound.
       returns the certified bound (rounded in the safe direction) or None"""
    assert max(abs(v) for v in c['a'])<2**53
    W=window(c['L'],c['x'][0],c['x'][1],GAP if c['gap'] else None,c['Ec']); a=alpha(c['a'],c['bits'])[None]; sg=c['sense']; half=c['where']=='half'
    if not W.check_tail(a,sg,half)[0]: return None
    if half: ok=check_low(W,a,HALF,sg,0,0,upto=W.Es,depth=22)[0]; eps=0.
    else:
        ok=W.check_mid(a,sg)[0] and check_low(W,a,TET,sg,0,0,depth=22)[0]; eps=cut_error(W,float(TET[0].up()),Ghalf)
    if not ok: return None
    v=1.0-xmerge(dot(Ball(a),W.I,([1],[1])),1)
    return float((v.lo()-eps*(1+4*U)).min()*(1-4*U)) if sg>0 else float((v.up()+eps*(1+4*U)).max()*(1+4*U))
def check_cell(W,c,t,Ghalf):
    a=alpha(c['a'],c['bits']); c4=[v/64 for v in c['cell']]
    if not W.check_tail(a)[0]: return False,'tail'
    if not W.check_mid(a)[0]: return False,'mid'
    eps=cut_error(W,c4[1],Ghalf); ok,q=check_final(W,a,c4,t,eps)
    if not ok: return False,'final'
    if not check_low(W,a,mkcell(c4),dp=11,dq=11)[0]: return False,'low'
    return True,q
def outside(i,j):
    "sigma>=i/64 and phi<=j/64 lies outside the domain 16r^2<=|1-rho|^4, that is r^2-2(2+cos phi)r+1<0"
    r=bexp(Ball(np.float64(i/64)))*RS; v=r*r-2.0*(2.0+ucos(np.float64(j/64)))*r+1.0
    return bool(v.up()<0)
def coverage(cells):
    "the cells cover {phi in [0,pi/2], sigma>=s0, domain}. All corners are multiples of 1/64. returns s0 (in 1/64)"
    if any(not (0<=c['cell'][2]<c['cell'][3]<=101 and c['cell'][0]<c['cell'][1]) for c in cells): return None   # phi>=0 is needed in check_final
    s0=min(c['cell'][0] for c in cells); top=max(c['cell'][1] for c in cells); fm=int(F1*64)
    G=np.zeros((top-s0,fm),bool)
    for c in cells: a,b,p,q=c['cell']; G[a-s0:b-s0,p:q]=True
    for j in range(fm):
        if not outside(top,j+1): return None
        for i in range(top-s0):
            if not G[i,j] and not outside(i+s0,j+1): return None
    return s0
def small_r(s0,x0,x1,t,Ghalf,n=101):
    "Q>=(1-(1/2)e^(5 sigma/2)(G(1/2)-1))/W for sigma<=s0/64: lower bound of the right side at sigma=s0/64 (it decreases in sigma)"
    s=Ball(np.float64(s0/64)); r=bexp(s)*RS; low=(1.0-.5*bexp(s*2.5)*(Ghalf-1.0)*(1+4*U)).lo(); worst=9.
    c=ucos(np.arange(n+1)/64.0); Y=r+1.0/r; a=blog(4.0/(Y+2.0*c[1:])); b=blog(4.0/(Y-2.0*c[:-1])); assert a.up().max()<0 and b.up().max()<0
    x=Ball(*fb(2*Fr(x0)))                                  # u,u/v<1: the powers decrease with Delta_sigma
    W=(1.0+bexp(a*x)+bexp(b*x)).up().max(); return low/W*(1-8*U)
def square_W(x): return 2.0+bexp(blog(Ball(np.float64(4.)))*(-Ball(*fb(Fr(x)))))
def selftest():
    """consistency tests, not part of the proof: free scalar block sum, and crossing of the free correlator under all functional components"""
    T=Tables(22,44,16); M=Mcontrols(Mpoly(9),9,Fr(1,2),Fr(1,2)); st=np.array([.3,-.25]); ph=np.array([.4,1.2]); tot=np.ones(2); V=M.m[0,:,0,0].copy()
    for l in range(0,24,2):
        D=l+1.; B=T.B(l,np.array([D]),.5 if l==0 else .75); p=(2. if l==0 else 4*16.**(-l/2))*(4*RS.m)**D/(D-.5 if l==0 else 1.)
        tot+=p*np.array([sum((b.m[:,0,0]*np.array([np.polynomial.legendre.legval(math.cos(f),np.eye(60)[j]) for j in js])).sum()*math.exp(s*(D+2*q))*RS.m**(2*q) for q,(js,b,_) in enumerate(B)) for s,f in zip(st,ph)])
        V+=p*Vtab(B,M,np.array([D]),.1,.5,16)[0].m[0,:,0,0]
    r=RS.m*np.exp(st); Y=r+1/r; ex=1+4/(Y+2*np.cos(ph))+4/(Y-2*np.cos(ph))
    return abs(tot-ex).max(),abs(V).max()
def main():
    t0=time.time(); C=load(); res={}; say=lambda *a: print(*a,flush=True)
    e1,e2=selftest(); say('self test: free-scalar block sum error %.1e, crossing error %.1e'%(e1,e2)); st=e1<1e-7 and e2<1e-7
    P=C['points']; R=('0.51811','0.51820')
    for p in P: 
        if p['gap']: assert p['x']==list(R)
    # claim 1
    lo=check_point(P[0]); up=check_point(P[1]); ok=lo is not None and up is not None and P[0]['where']==P[1]['where']=='half' and (P[0]['sense'],P[1]['sense'])==(1,-1)
    if ok:
        w0,w1=square_W(R[0]),square_W(R[1]); ql=(Ball(lo)/w0).lo(); qu=(Ball(up)/w1).up()
        say('square: %.7f < G < %.7f, %.7f < Q < %.7f'%(lo-1e-7,up+1e-7,ql-1e-7,qu+1e-7)); ok=lo>1.76801 and up<1.76926 and ql>.71072 and qu<.71126
    res[1]=ok; say('CLAIM 1: %s  square, island R: 1.76801 < G < 1.76926 and 0.71072 < Q < 0.71126   [%.0f s]'%('PASS' if ok else 'FAIL',time.time()-t0))
    GR=1.76926
    # claim 2
    lo=check_point(P[2],GR); up=check_point(P[3],GR); ok=res[1] and lo is not None and up is not None and P[2]['where']==P[3]['where']=='tet' and (P[2]['sense'],P[3]['sense'])==(1,-1)
    if ok: say('tetrahedron: %.7f < G < %.7f'%(lo-1e-7,up+1e-7)); ok=lo>2.04730 and up<2.04912 and lo/3*(1-4*U)>.68243 and up/3*(1+4*U)<.68304
    res[2]=ok; say('CLAIM 2: %s  regular tetrahedron, island R: 2.04730 < G < 2.04912 and 0.68243 < Q < 0.68304   [%.0f s]'%('PASS' if ok else 'FAIL',time.time()-t0))
    # cells
    done={}; ctrl=None
    for tl in C['tiles']:
        gap=tl['gap']; gh=GR if gap else check_point(tl['upper']); ok=gh is not None; t=float(Fr(tl['t'])); t=t*(1+2*U)
        if not gap: ok=ok and tl['upper']['where']=='half' and tl['upper']['sense']==-1 and not tl['upper']['gap'] and Fr(tl['upper']['x'][0])<=Fr(tl['x'][0]) and Fr(tl['upper']['x'][1])>=Fr(tl['x'][1])
        n=0; q=9.; Ws={}
        if ok:
            s0=coverage(tl['cells']); ok=s0 is not None
            if not ok: say('   coverage fails',tl['name'])
        if ok: sr=small_r(s0,tl['x'][0],tl['x'][1],t,gh); ok=sr>t
        for c in sorted(tl['cells'],key=lambda c:c['L']):
            if not ok: break
            if c['L'] not in Ws: Ws={c['L']:window(c['L'],tl['x'][0],tl['x'][1],GAP if gap else None,14)}
            o,v=check_cell(Ws[c['L']],c,t,gh); ok=ok and o; n+=1
            if o: q=min(q,v)
            else: say('   cell fails',tl['name'],c['cell'],c['L'],v)
            if o and ctrl is None: ctrl=(Ws[c['L']],c,t,gh)
        done[tl['name']]=ok and res[1] if gap else ok
        say('  Delta_sigma in [%s, %s]%s: Q > %s on %d cells%s: %s   [%.0f s]'%(tl['x'][0],tl['x'][1],' (island R)' if gap else '',tl['t'],n,', r small gives Q > %.4f, G(1/2) < %.5f'%(sr-5e-5,gh+1e-5) if ok else '','ok' if ok else 'FAIL',time.time()-t0))
    def chain(top,t):
        "the tiles without spectrum assumption with bound at least t cover [1/2,top]"
        x=Fr(1,2)
        for a,b,n in sorted((Fr(z['x'][0]),Fr(z['x'][1]),z['name']) for z in C['tiles'] if not z['gap'] and Fr(z['t'])>=Fr(t) and done[z['name']]):
            if a<=x: x=max(x,b)
        return x>=Fr(top)
    isl=[z for z in C['tiles'] if z['gap'] and z['x']==list(R) and Fr(z['t'])>=Fr('0.682') and done[z['name']]]
    res[3]=bool(isl) and res[2]; say('CLAIM 3: %s  island R: Q > 0.682 for all configurations, so the minimum of Q is in (0.682, 0.68304)'%('PASS' if res[3] else 'FAIL'))
    c4=[('0.5182','0.68'),('0.5205','0.675'),('0.5405','0.65')]; res[4]=all(chain(*z) for z in c4)
    say('CLAIM 4: %s  no spectrum assumption, all configurations: '%('PASS' if res[4] else 'FAIL')+', '.join('Q > %s for Delta_sigma in [1/2, %s]'%(b,a) for a,b in c4))
    c5=[('0.50002','0.98'),('0.5002','0.95'),('0.501','0.86'),('0.502','0.80'),('0.505','0.75'),('0.51','0.70')]; res[5]=all(chain(*z) for z in c5)
    say('CLAIM 5: %s  no spectrum assumption, all configurations: '%('PASS' if res[5] else 'FAIL')+', '.join('Q > %s for Delta_sigma in [1/2, %s]'%(b,a) for a,b in c5))
    # negative controls: each must be rejected
    neg=[]
    if ctrl:
        W,c,t,gh=ctrl
        d=json.loads(json.dumps(c)); d['a']=[[-v for v in r] for r in c['a']]; neg.append(('sign of a cell functional flipped',not check_cell(W,d,t,gh)[0]))
        neg.append(('bound raised by 0.02',not check_cell(W,c,t+.02,gh)[0]))
        d=json.loads(json.dumps(C['tiles'][-1]['cells'])); d.pop(0); neg.append(('one cell removed from a tile',coverage(d) is None or coverage(d)!=coverage(C['tiles'][-1]['cells'])))
    p=json.loads(json.dumps(P[0])); k=max(range(len(p['a'])),key=lambda i:abs(p['a'][i])); p['a'][k]=int(p['a'][k]*1.001); neg.append(('largest coefficient of the square functional changed by 0.1 percent',check_point(p) is None))
    p=json.loads(json.dumps(P[1])); p['sense']=1; neg.append(('upper functional offered as a lower one',check_point(p) is None))
    for n,o in neg: say('negative control: %s: %s'%(n,'rejected' if o else 'NOT REJECTED'))
    good=st and all(res.values()) and all(o for _,o in neg) and len(neg)==5
    say('ALL CLAIMS PASS' if good else 'SOME CHECK FAILED','[%.0f s]'%(time.time()-t0)); return 0 if good else 1
if __name__=='__main__': sys.exit(main())
