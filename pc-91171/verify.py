"""Checker for the claims of README.md. Run: python3 -I verify.py. One core, about two minutes.
Claims 1 to 4 are theorems about all devices and all n. Their proofs are in proof.md and no program can replace them.
For these claims PASS means only that every test of the lemmas, identities and of the explicit device passed.
Floating point is used for tests of the lemmas and of the explicit device,
exact rational arithmetic for Lemmas 1 and 2."""
import sys, time, scipy
import numpy as np
from fractions import Fraction as Fr
from math import isqrt
from scipy.optimize import brentq
R8=np.sqrt(8.0)
LOADS={1.0:dict(zones=((-1.056,-.956),(1.694,2.094)),Gam=956.,cd=.05),2.5:dict(zones=((-1.5306,-1.4306),(1.2194,1.6194)))}   # design constants at two other loads
GX,GW=np.polynomial.legendre.leggauss(6)
def w(E):
    t=np.exp(-np.abs(E));return t/(1+t)**2
def gl(f,a,b):
    a=np.asarray(a,float)[...,None]; b=np.asarray(b,float)[...,None]
    return (f((a+b)/2+(b-a)/2*GX)*GW).sum(-1)*(b[...,0]-a[...,0])/2
def cint(f,a,b,n=400):
    g=np.linspace(a,b,n+1); return gl(f,g[:-1],g[1:]).sum()
def opt_s(V):
    def F(s):
        l=V+(3-R8)*s;u=V+(3+R8)*s;h=lambda E:((E-V)**2-s*s)*w(E)
        return cint(h,-60,l)+cint(h,u,u+60)
    return brentq(F,.5,8,xtol=1e-13)
def Bval(V,s):
    l=V+(3-R8)*s;u=V+(3+R8)*s
    h=lambda E:(E-V+s)**2/(8*s)*w(E)
    return V*(cint(h,-60,l)+cint(h,u,u+60)+cint(lambda E:(E-V)*w(E),l,u))
class Dev:
    def __init__(S,N,V=1.8654,c1=(10.8,.05),c2=(.335,.02),L0=(8.,8.),Gam=478.,zones=((-1.26,-1.16),(1.64,2.14)),cd=0.1,c3=1.58):
        S.N=N;S.V=V;S.s=s=opt_s(V);S.z=V+s;S.b1=(2-R8)*s;S.b2=(2+R8)*s
        S.M=[int(np.ceil(np.log2(2*np.log(N)/L+1))) for L in L0];S.X=[L*(2**M-1) for L,M in zip(L0,S.M)];S.NA=int(np.ceil(c3*N));S.delta=cd*N**(-4/3);S.Lam=Gam*N**(1/3)
        S.wb=lambda b:w(b+S.z)
        h=[];k=[];D=[];m_=[];sg=[];cls=[];tau=[]
        for side in (-1,1):
            c_1,c_2,L_0=[c[(side+1)//2] for c in (c1,c2,L0)]
            for m in range(S.M[(side+1)//2]):
                L=L_0*2**m;r=int(np.ceil(c_1*N**(1/3)/2**m)); q=int(np.ceil(c_2*N**(2/3)*np.exp(-2.0**m/4)))
                T=L/(2*q*r); lo=S.b2+L-L_0 if side>0 else S.b1-(2*L-L_0)
                blk=np.repeat(np.arange(r),q); l=np.tile(np.arange(q),r)
                u=lo+(2*q*blk+l+.5)*T; v=u+q*T
                for sgn,(hh,kk) in ((1,(v,u)),(-1,(u,v))):
                    h.append(hh);k.append(kk);D.append(np.full(r*q,sgn*q*T));tau.append(np.full(r*q,T))
                    m_.append(np.full(r*q,2.0**m));cls.append(np.full(r*q,(m*2+(side>0))*2+(sgn>0)))
        S.h,S.k,S.D,S.m,S.cls,S.tau=map(np.concatenate,(h,k,D,m_,cls,tau))
        S.nc=len(S.h);S.n=S.nc+2*S.NA;S.p=S.h/S.D
        (a0,a1),(c0,c1_)=zones;g=(np.arange(S.NA)+.5)/S.NA
        S.kA=a0+(a1-a0)*g;S.kB=c0+(c1_-c0)*g
        i=S.p[:,None];K=S.k[:,None]
        S.eA=(S.Lam*S.kA+(-i*K))/(S.Lam-i); S.eB=(S.Lam*S.kB+i*K)/(S.Lam+i)
        S.eAB=(S.kA[:,None]+S.kB)/2
        S.UA=S.windows(S.eA);S.UB=S.windows(S.eB)
        S.rng=[(S.eA.min(),S.eA.max()),(S.eAB.min(),S.eAB.max()),(S.eB.min(),S.eB.max())]
        S.sepAB=(S.kA[1]-S.kA[0])/2
    def windows(S,e):
        """cell of length delta is shared among the probes that meet the same anchor in it, weights exp(-m/4)"""
        cell=np.floor(e/S.delta).astype(np.int64);nc,NA=e.shape
        # each contact probe meets at most one anchor per cell
        S.ok1=getattr(S,'ok1',True) and bool((np.abs(np.diff(cell,axis=1))>0).all())
        lo=np.empty_like(e);hi=np.empty_like(e);W=np.exp(-S.m/4);mx=1;ok=True
        for j in range(NA):
            o=np.lexsort((S.cls,cell[:,j]));c=cell[o,j];wt=W[o];cs=S.cls[o]
            st=np.r_[True,c[1:]!=c[:-1]];gid=np.cumsum(st)-1
            tot=np.bincount(gid,wt);cum=np.cumsum(wt);base=(cum-wt)[st][gid]
            f0=(cum-wt-base)/tot[gid];f1=(cum-base)/tot[gid]
            lo[o,j]=(c+f0)*S.delta;hi[o,j]=(c+f1)*S.delta
            ok&=not bool(((c[1:]==c[:-1])&(cs[1:]==cs[:-1])).any());mx=max(mx,np.bincount(gid).max())
        S.ok2=getattr(S,'ok2',True) and ok;S.maxshare=max(getattr(S,'maxshare',1),mx)
        return lo,hi
    def bounds(S):
        """explicit upper bounds for the three losses"""
        V,s,z=S.V,S.s,S.z;wb=S.wb;h,k,D,p,t=S.h,S.k,S.D,S.p,S.tau
        X=lambda f:gl(f,h-t/2,h+t/2);Y=lambda f:gl(f,k-t/2,k+t/2)
        P,Hh,Kk=p[:,None],h[:,None],k[:,None];Wi=lambda b:P*(b-Kk)
        contact=(X(lambda b:(b-Wi(b))**2*wb(b))+Y(lambda b:Wi(b)**2*wb(b))).sum()
        d=S.delta
        def link(e,U,dp):
            c=(U[0]+U[1])/2-e;L=U[1]-U[0]
            return (dp**2*L*(c*c+L*L/12)*S.wb(e)*(1+2*d)).sum()   # |w'|<=w, so w<=w(e)(1+2d) for small d
        lb=[contact,link(S.eA,S.UA,S.Lam-p[:,None]),link(S.eB,S.UB,S.Lam+p[:,None]),
            ((2*S.Lam)**2*d**3/12*S.wb(S.eAB)*(1+2*d)).sum()]
        a=lambda b:b+2*s
        T0=(X(lambda b:a(b)/2*Wi(b)*wb(b))-Y(lambda b:a(b)/2*Wi(b)*wb(b))).sum()
        T1=(X(lambda b:b*Wi(b)*wb(b))-Y(lambda b:b*Wi(b)*wb(b))).sum()
        th=S.theta=-T0/T1;psi=lambda b:(a(b)/2+th*b)*wb(b)
        r0=X(psi)-Y(psi);r1=X(lambda b:b*psi(b))-Y(lambda b:b*psi(b));S.rho=(r0,r1)
        eta=2*th**2*X(lambda b:b*b*wb(b)).sum()
        NA=S.NA;xb=np.zeros((S.nc,NA));yb=np.zeros((S.nc,NA));zz=np.zeros((NA,NA))
        q=np.empty((NA,NA))
        for i in range(S.nc):                       # x=r0+c_j q_jk and y=r0-x with q_jk=1/(e'_ik-e_ij), c_j=r0 e_ij-r1
            np.subtract(S.eB[i][None,:],S.eA[i][:,None],out=q);np.divide(1.,q,out=q);c=r0[i]*S.eA[i]-r1[i]
            xb[i]=(r0[i]+c*q.mean(1))/NA;q*=c[:,None];yb[i]=-q.mean(0)/NA;zz+=q
        zz+=r0.sum()
        zz/=NA*NA;S.flow=(xb,yb,zz)
        # exact balance of the averaged flow at every node (round-off only)
        ba=[np.abs(xb.sum(1)+yb.sum(1)-r0).max()/np.abs(r0).max(),np.abs((xb*S.eA+yb*S.eB).sum(1)-r1).max()/np.abs(r1).max(),
            np.abs(xb.sum(0)-zz.sum(1)).max()/np.abs(zz).sum(1).max(),np.abs((xb*S.eA).sum(0)-(zz*S.eAB).sum(1)).max()/np.abs(zz).sum(1).max(),
            np.abs(yb.sum(0)+zz.sum(0)).max()/np.abs(zz).sum(0).max(),np.abs((yb*S.eB).sum(0)+(zz*S.eAB).sum(0)).max()/np.abs(zz).sum(0).max()]
        S.balance=max(ba)
        def fc(ph,e,U):
            c=(U[0]+U[1])/2-e;L=U[1]-U[0]
            return (ph**2/L*(1+12*c*c/L**2)/S.wb(e)*(1+2*d)).sum()
        la=[eta,fc(xb,S.eA,S.UA),fc(yb,S.eB,S.UB),(zz**2/(d*S.wb(S.eAB))*(1+2*d)).sum()]
        g=lambda b:((b+2*s)**2/(8*s)-(b+s))*wb(b)
        tail=V*(cint(g,S.b1-S.X[0]-60,S.b1-S.X[0])+cint(g,S.b2+S.X[1],S.b2+S.X[1]+60))
        S.lb,S.la,S.tail=lb,la,tail
        S.bound=V/(4*s)*(sum(lb)+sum(la))+tail
        return S.bound
    def solve_dense(S):
        """the same balances as one dense system for all 2n unknowns, used as a cross-check at small sizes"""
        n,nc,NA=S.n,S.nc,S.NA;A=np.zeros((2*n,2*n));B=np.zeros(2*n);wb=S.wb
        def mom(lo,hi): return [gl(lambda b:b**q*wb(b),lo,hi) for q in (0,1,2)]
        def put(i,j,M,):
            for a in (0,1):
                for b in (0,1): np.add.at(A,(2*i+a,2*j+b),M[a+b])
        I=np.arange(nc);t=S.tau
        H=mom(S.h-t/2,S.h+t/2);C=mom(S.k-t/2,S.k+t/2)
        put(I,I,[x+y for x,y in zip(H,C)])
        B[0:2*nc:2]=H[1]+S.s*H[0];B[1:2*nc:2]=H[2]+S.s*H[1]
        d=S.delta
        def link(i,j,lo,hi):
            M=mom(lo,hi)
            put(i,i,M);put(j,j,M);put(i,j,[-x for x in M]);put(j,i,[-x for x in M])
        ii,jj=np.meshgrid(I,np.arange(NA),indexing='ij');ii=ii.ravel();jj=jj.ravel()
        link(ii,nc+jj,S.UA[0].ravel(),S.UA[1].ravel());link(ii,nc+NA+jj,S.UB[0].ravel(),S.UB[1].ravel())
        jj,kk=np.meshgrid(np.arange(NA),np.arange(NA),indexing='ij');e=S.eAB.ravel()
        link(nc+jj.ravel(),nc+NA+kk.ravel(),e-d/2,e+d/2)
        m=np.zeros(2*n);m[0:2*nc:2]=H[0];m[1:2*nc:2]=H[1]          # hot current as a functional of the probe drives
        u,v=np.linalg.solve(A,np.stack([B,m],1)).T;S.res=np.abs(A@u-B).max()
        S.rnd=S.V*float(abs(v)@(2.2e-16*(abs(A)@abs(u))))           # first-order bound for the rounding error of the power
        f0=u[0:2*nc:2];f1=u[1:2*nc:2]
        jh=(H[1]+S.s*H[0]-f0*H[0]-f1*H[1]).sum()
        x=lambda b:(b+S.s)*wb(b)
        jh+=cint(x,S.b1,S.b2)+cint(x,S.b1-S.X[0]-60,S.b1-S.X[0])+cint(x,S.b2+S.X[1],S.b2+S.X[1]+60)
        return S.V*jh
    def solve(S):
        """solve all probe balances for hot drive x=b+s. Contact probes meet only leads and anchors, so they are eliminated
        first (2x2 blocks) and a system for the anchors remains. Returns the power, S.res is the residual of all original balances"""
        nc,NA=S.nc,S.NA;wb=S.wb;d=S.delta;t=S.tau
        def mom(lo,hi): return [gl(lambda b:b**q*wb(b),lo,hi) for q in (0,1,2)]
        H=mom(S.h-t/2,S.h+t/2);C=mom(S.k-t/2,S.k+t/2);r=np.stack([H[1]+S.s*H[0],H[2]+S.s*H[1]],1)      # source from the hot lead
        A=mom(*S.UA);B=mom(*S.UB);Z=mom(S.eAB-d/2,S.eAB+d/2)
        L=np.empty((2*nc,4*NA))                                   # couplings contact-anchor, anchors ordered A then B
        for off,Q in ((0,A),(2*NA,B)):
            for a in (0,1):
                for b in (0,1): L[a::2,off+b:off+2*NA:2]=Q[a+b]
        blk=lambda q:np.stack([np.stack([q[0],q[1]],-1),np.stack([q[1],q[2]],-1)],-2)
        DC=blk([H[q]+C[q]+A[q].sum(1)+B[q].sum(1) for q in (0,1,2)])
        ch=np.linalg.inv(np.linalg.cholesky(DC))
        W=np.empty_like(L);W[0::2]=ch[:,0,0,None]*L[0::2];W[1::2]=ch[:,1,0,None]*L[0::2]+ch[:,1,1,None]*L[1::2]
        rr=np.einsum('iab,ib->ia',ch,r).ravel()
        K=np.zeros((4*NA,4*NA));I=np.arange(NA)
        for off,ax,Q in ((0,1,A),(2*NA,0,B)):
            Dg=[Q[q].sum(0)+Z[q].sum(ax) for q in (0,1,2)]
            for a in (0,1):
                for b in (0,1): K[off+2*I+a,off+2*I+b]=Dg[a+b]
        for a in (0,1):
            for b in (0,1): K[a:2*NA:2,2*NA+b::2]=-Z[a+b];K[2*NA+b::2,a:2*NA:2]=-Z[a+b].T
        g=np.linalg.solve(K-W.T@W,W.T@rr)
        f=np.einsum('iab,ib->ia',np.linalg.inv(DC),r+(L@g).reshape(nc,2))
        S.res=max(abs(np.einsum('iab,ib->ia',DC,f)-r-(L@g).reshape(nc,2)).max(),abs(K@g-L.T@f.ravel()).max())
        jh=(H[1]+S.s*H[0]-f[:,0]*H[0]-f[:,1]*H[1]).sum()
        x=lambda b:(b+S.s)*wb(b)
        jh+=cint(x,S.b1,S.b2)+cint(x,S.b1-S.X[0]-60,S.b1-S.X[0])+cint(x,S.b2+S.X[1],S.b2+S.X[1]+60)
        return S.V*jh

# ---------------------------------------------------------------- exact rational intervals (Lemma 1)
class Iv:
    """closed interval with rational end points, all operations exact"""
    def __init__(s,a,b=None): s.a=Fr(a);s.b=Fr(a if b is None else b);assert s.a<=s.b
    def __add__(s,o): o=o if isinstance(o,Iv) else Iv(o);return Iv(s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __neg__(s): return Iv(-s.b,-s.a)
    def __sub__(s,o): return s+(-(o if isinstance(o,Iv) else Iv(o)))
    def __rsub__(s,o): return Iv(o)-s
    def __mul__(s,o):
        o=o if isinstance(o,Iv) else Iv(o);p=[s.a*o.a,s.a*o.b,s.b*o.a,s.b*o.b];return Iv(min(p),max(p))
    __rmul__=__mul__
def alt(q,power,n=60):
    """sum_{k>=1} (-1)^(k+1) q^k/k^power for 0<q<1, enclosed by two consecutive partial sums"""
    t=Fr(0);q=Fr(q)
    for k in range(1,n+1): prev=t;t+=(-1)**(k+1)*q**k/Fr(k)**power
    return Iv(min(t,prev),max(t,prev))
def atanh2(y,n=60):
    """log((1+y)/(1-y)) for 0<y<1, series with geometric remainder"""
    y=Fr(y);t=2*sum(y**(2*k+1)/(2*k+1) for k in range(n));return Iv(t,t+2*y**(2*n+1)/((2*n+1)*(1-y*y)))
def arctan_inv(m,n=40):
    t=Fr(0)
    for k in range(n): prev=t;t+=Fr((-1)**k,(2*k+1)*m**(2*k+1))
    return Iv(min(t,prev),max(t,prev))
def sqrt_iv(x,scale=10**20):
    f=lambda r,up:(lambda k:Fr(k+up,scale))(isqrt((r.numerator*scale*scale)//r.denominator))
    return Iv(f(x.a,0),f(x.b,1))
def lemma1(V):
    ln2=atanh2(Fr(1,3));ln10=3*ln2+atanh2(Fr(1,9));u=ln10;l11=alt(Fr(1,10),1);li=alt(Fr(1,10),2)   # li = -Li2(-1/10)
    pi=16*arctan_inv(5)-4*arctan_inv(239);q=pi*pi*Fr(1,3)
    F=Fr(1,11);M1=u*F+l11;M2=u*u*F+2*u*l11+2*li
    up=M1-V*F;m0=1-F;m1=-M1-V*m0;m2=q-M2+2*V*M1+V*V*m0
    return V*(up+Fr(1,4)*m1+Fr(1,4)*sqrt_iv(m0*m2)),q*Fr(1,8)
# ---------------------------------------------------------------- Lemma 2, exact
def lemma2(rng,trials=60,spoil=False):
    ok=True
    for _ in range(trials):
        R=lambda lo=-50,hi=50:Fr(int(rng.integers(lo,hi)),int(rng.integers(1,12)))
        n=int(rng.integers(3,9));ka,kb=R(),R()
        if ka==kb: kb+=1
        La,Lb=Fr(200),Fr(-170);W=[(R(),R()) for _ in range(n)]          # (intercept, slope)
        A=(-La*ka,La);B=(-Lb*kb,Lb);cross=lambda p,q:-(p[0]-q[0])/(p[1]-q[1])
        ea=[cross(w_,A) for w_ in W];eb=[cross(w_,B) for w_ in W];es=cross(A,B)
        if any(x==y for x,y in zip(ea,eb)): continue
        # random loads, the last two probes restore force and torque
        rho=[[R(),R()] for _ in range(n)]
        P,Q=W[-2],W[-1];det=(P[0]-Q[0])**2+(P[1]-Q[1])**2
        if det==0: continue
        s0=sum(r[0] for r in rho[:-1]);s1=sum(r[1] for r in rho[:-1]);rho[-1]=[-s0,-s1]
        tq=sum(r[0]*w_[0]+r[1]*w_[1] for r,w_ in zip(rho,W));f=-tq/det
        if spoil: f+=1
        dx,dy=f*(P[0]-Q[0]),f*(P[1]-Q[1]);rho[-2][0]+=dx;rho[-2][1]+=dy;rho[-1][0]-=dx;rho[-1][1]-=dy
        x=[(r[0]*b-r[1])/(b-a) for r,a,b in zip(rho,ea,eb)];y=[(r[1]-r[0]*a)/(b-a) for r,a,b in zip(rho,ea,eb)]
        z=sum(x)
        ok&=all(xx+yy==r[0] and xx*a+yy*b==r[1] for xx,yy,a,b,r in zip(x,y,ea,eb,rho))
        ok&=sum(xx*a for xx,a in zip(x,ea))==z*es and sum(y)==-z and sum(yy*b for yy,b in zip(y,eb))==-z*es
    return ok
# ---------------------------------------------------------------- Lemma 4
def gtest(beta,gam,d0,B):
    """intercept and slope in b of the test function g, and of g0"""
    beta=np.asarray(beta,float);gam=np.asarray(gam,float);D=np.maximum(abs(beta),abs(1-beta));mu=abs(gam)/D
    psi=np.clip(mu/d0-1,0,1);th=np.clip(2*beta-.5,0,1);chi=np.clip(2-abs(beta)/B,0,1)
    gs=np.where(psi>0,gam,1.);c=psi*(1-beta)+(1-psi)*th;s=psi*beta*(1-beta)/gs
    return chi*c,chi*s,c,s
def lemma4(rng,B,d0,n=400000,cut=True):
    """largest observed constants in (i), (ii), (iii). Here d0 is varrho and B is the slope cutoff S of proof.md"""
    sg=lambda:rng.choice([-1,1],n)
    be=sg()*10**rng.uniform(-3,np.log10((4 if cut else 1e4)*B),n);be=np.where(rng.random(n)<.3,rng.uniform(-2,3,n),be)
    D=np.maximum(abs(be),abs(1-be));ga=sg()*D*d0*10**rng.uniform(-2,2,n)
    near=10**rng.uniform(-9,0,n);b2=be+sg()*near*D;g2=ga+sg()*near*10**rng.uniform(-3,3,n)*D
    far=rng.random(n)<.3;b2=np.where(far,rng.permutation(be),b2);g2=np.where(far,rng.permutation(ga),g2)
    b=sg()*10**rng.uniform(-3,2,n)
    # half of the pairs are compared close to their crossing energy
    with np.errstate(all='ignore'): e=-(ga-g2)/(be-b2)
    b=np.where((rng.random(n)<.5)&np.isfinite(e)&(abs(e)<100),e*(1+1e-3*rng.normal(size=n)),b)
    BB=B if cut else 1e300
    p,q,p0,q0=gtest(be,ga,d0,BB);p2,q2,_,_=gtest(b2,g2,d0,BB)
    W=ga+be*b;dW=(ga-g2)+(be-b2)*b;g=p+q*b;dg=(p-p2)+(q-q2)*b
    den=abs(be-b2)+abs(dW);K=den>1e-7*D
    c1=(abs(g)*d0/(B*(1+abs(b)))).max();c2=(abs(dg[K])*d0**2/((1+abs(b[K]))**2*den[K])).max()
    # the identity 1-h1=-beta(b-W)/gamma avoids cancellation in 1-g0
    psi=np.clip(abs(ga)/D/d0-1,0,1);th=np.clip(2*be-.5,0,1);bw=(1-be)*b-ga
    one=psi*(-be*bw/ga)+(1-psi)*(1-th);g0=psi*(1-be)*W/ga+(1-psi)*th;st=(abs(b)<8*d0)*1.
    v3=max((abs(one)-4/d0*abs(bw)-st).max(),(abs(g0)-4/d0*abs(W)-st).max())
    return c1,c2,v3
def pair_count(rng,B,Dl,d0=.05,n=4000):
    """section 4.5 for one probe pair: int (g-g')^2 dnu over |b|<Delta^(-1/2), divided by B^2 Delta + Delta^(-2) int (W-W')^2 dnu"""
    sg=lambda:rng.choice([-1,1],n);sc=10**rng.uniform(-1,np.log10(2*B),n)
    be=sg()*sc;b2=np.where(rng.random(n)<.5,sg()*sc*rng.uniform(.3,3,n),be*(1+10**rng.uniform(-6,-1,n)))
    ga=sg()*np.maximum(abs(be),abs(1-be))*10**rng.uniform(-2.5,1,n);e=rng.normal(0,2,n);g2=ga+(be-b2)*e
    R=min(Dl**-.5,40.);u=np.r_[-np.logspace(1.95,-9,500),np.logspace(-9,1.95,500)];uu=(u[1:]+u[:-1])/2;du=np.diff(u)
    b=e[:,None]+uu;wt=du*w(b+4.5)*(abs(b)<R)
    p,q,_,_=gtest(be,ga,d0,B);p2,q2,_,_=gtest(b2,g2,d0,B)
    num=(((p-p2)[:,None]+(q-q2)[:,None]*b)**2*wt).sum(1);den=B*B*Dl+(((be-b2)[:,None]*uu)**2*wt).sum(1)/Dl**2
    return (num/den).max()*d0**4
# ---------------------------------------------------------------- random small devices, original equations
def random_device(rng,n,kind):
    """energy cuts and T matrices, terminals 0=H, 1=C, 2.. = probes"""
    cuts=np.r_[-40,np.sort(rng.uniform(-5,8,11)),40];T=[]
    for _ in range(12):
        N=n+2
        if kind=='unitary':
            Q=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0];S=Q@Q.T        # symmetric unitary
            assert abs(S-S.T).max()<1e-12 and abs(S@S.conj().T-np.eye(N)).max()<1e-12;T.append(abs(S)**2)
        elif kind=='perm':
            p=rng.permutation(N);S=np.eye(N)
            for i in range(0,N-1,2):
                a,b=p[i],p[i+1];S[[a,b]]=S[[b,a]]
            T.append(S)
        else:
            A=rng.random((N,N))**4;A=A+A.T;T.append(A/A.sum(1).max()*rng.uniform(.5,1))
    return cuts,np.array(T)
def device_tests(rng,kind,V,s,d0=.05,B=20.):
    n=int(rng.integers(3,9));cuts,T=random_device(rng,n,kind);N=n+2;z=V+s
    mom=lambda q:np.array([cint(lambda E:(E-z)**q*w(E),a,b,60) for a,b in zip(cuts[:-1],cuts[1:])])
    m=[mom(q) for q in (0,1,2)];G=[np.tensordot(m[q],T,1) for q in (0,1,2)]
    def form(u,v,res=True):
        """sum over unordered pairs of int T (u_i-u_j)(v_i-v_j), without HC if res"""
        t=0.
        for i in range(N):
            for j in range(i):
                if res and (i,j)==(1,0): continue
                a=u[i]-u[j];c=v[i]-v[j];t+=G[0][i,j]*a[0]*c[0]+G[1][i,j]*(a[0]*c[1]+a[1]*c[0])+G[2][i,j]*a[1]*c[1]
        return t
    def solve(f):
        A=np.zeros((2*n,2*n));r=np.zeros(2*n)
        for i in range(n):
            for j in range(N):
                if j==i+2: continue
                M=np.array([[G[0][i+2,j],G[1][i+2,j]],[G[1][i+2,j],G[2][i+2,j]]]);A[2*i:2*i+2,2*i:2*i+2]+=M
                if j>=2: A[2*i:2*i+2,2*j-4:2*j-2]-=M
                elif j==0: r[2*i:2*i+2]+=M@f
        u=np.linalg.lstsq(A,r,rcond=1e-12)[0];return np.vstack([f,[0,0],u.reshape(n,2)]),abs(A@u-r).max()
    fa,fb,fx=np.array([2*s,1.]),np.array([0,1.]),np.array([s,1.])
    U,r1=solve(fa);W,r2=solve(fb);X,r3=solve(fx);ok=max(r1,r2,r3)<1e-9
    P=V*sum(G[0][0,j]*(X[0]-X[j])[0]+G[1][0,j]*(X[0]-X[j])[1] for j in range(1,N))
    d=T[:,0,1]
    M=lambda f:sum((m[q]*(1-d)).sum()*c for q,c in enumerate((f[0]**2,2*f[0]*f[1],f[1]**2)))
    la=M(fa)/2-form(U,U);lb=form(W,W);ok&=la>-1e-10 and lb>-1e-10
    # loss formula (1), first integral by quadrature on the cuts and on the band edges
    b1,b2=(2-R8)*s,(2+R8)*s;t=0.
    for a,b,dd in zip(cuts[:-1],cuts[1:],d):
        ed=np.unique(np.clip([a,b1+z,b2+z,b],a,b))
        for x0,x1 in zip(ed[:-1],ed[1:]):
            t+=cint(lambda E:(np.maximum(E-V,(E-V+s)**2/8/s)-dd*(E-V)-(1-dd)*(E-V+s)**2/8/s)*w(E),x0,x1,60)
    e1=abs(Bval(V,s)-P-V*t-V/4/s*(la+lb));ok&=e1<1e-8 and P<=Bval(V,s)+1e-10
    # J=<U,g> and inequality (11)
    gi=np.vstack([[1,0],[0,0],np.c_[gtest(W[2:,1],W[2:,0],d0,B)[:2]]]);one=np.array([1.,0])
    J=(form(U+np.outer(np.r_[1.,np.zeros(N-1)],one)*0,gi));Jd=sum(G[0][0,j]*(U[0]-U[j])[0]+G[1][0,j]*(U[0]-U[j])[1] for j in range(2,N))
    e2=abs(J-Jd);rhs=0.
    for c,(x0,x1) in enumerate(zip(cuts[:-1],cuts[1:])):
        for i in range(2,N):
            f=lambda E:abs(E-z+2*s)*w(E)*(T[c,0,i]*abs(1-gi[i,0]-gi[i,1]*(E-z))+T[c,1,i]*abs(gi[i,0]+gi[i,1]*(E-z)))
            rhs+=.5*cint(f,x0,x1,60)
    rhs+=np.sqrt(max(la,0)*form(gi,gi))
    ok&=e2<1e-7*(1+form(gi,gi)) and abs(J)<=rhs*(1+1e-3)+1e-8
    return ok,max(e1,e2)
# ---------------------------------------------------------------- the scattering matrix of the device, looked up at given energies
def smatrix(S,b):
    """permutation of the terminals 0=H,1=C,2..: every active exchange at coordinate b is applied, a conflict returns None"""
    pair=[];nc,NA=S.nc,S.NA
    if S.b1<b<S.b2 or b<S.b1-S.X[0] or b>S.b2+S.X[1]: pair.append((0,1))
    else:
        for i in np.flatnonzero(abs(b-S.h)<S.tau/2): pair.append((0,2+i))
        for i in np.flatnonzero(abs(b-S.k)<S.tau/2): pair.append((1,2+i))
        if len(pair)!=2: return None
    for U,off in ((S.UA,0),(S.UB,NA)):
        for i,j in zip(*np.nonzero((U[0]<b)&(b<U[1]))): pair.append((2+i,2+nc+off+j))
    for j,k in zip(*np.nonzero(abs(b-S.eAB)<S.delta/2)): pair.append((2+nc+j,2+nc+NA+k))
    p=np.arange(S.n+2);used=set()
    for a,c in pair:
        if a in used or c in used: return None
        used|={a,c};p[a],p[c]=c,a
    return p,len(pair)
def matching(S,rng,num=60):
    ok=True;mx=0
    pts=list(rng.uniform(S.b1-S.X[0]-3,S.b2+S.X[1]+3,num))
    for U in (S.UA,S.UB):
        i=rng.integers(S.nc,size=num);j=rng.integers(S.NA,size=num);t=rng.uniform(.01,.99,num);pts+=list(U[0][i,j]*(1-t)+U[1][i,j]*t)
    j,k=rng.integers(S.NA,size=(2,num));pts+=list(S.eAB[j,k]+S.delta*rng.uniform(-.49,.49,num))
    for b in pts:
        r=smatrix(S,b)
        if r is None: return False,0
        p,c=r;mx=max(mx,c);ok&=bool((p[p]==np.arange(S.n+2)).all())
    return ok,mx
def device_run(a):
    N,V,kw,solve,sd=a
    t=time.time();S=Dev(N,V=V,**kw);bd=S.bounds();B=Bval(S.V,S.s);r=S.rng
    zones=S.b1<r[0][0]-S.delta and r[0][1]+S.delta<r[1][0]-S.delta and r[1][1]+S.delta<r[2][0]-S.delta and r[2][1]+S.delta<S.b2
    share=min(((U[1]-U[0])/(S.delta*np.exp(-S.m/4)/8)[:,None]).min() for U in (S.UA,S.UB))>=1
    near=max(max(abs(U[0]-e).max(),abs(U[1]-e).max()) for U,e in ((S.UA,S.eA),(S.UB,S.eB)))<=S.delta*(1+1e-6)
    mt,mx=matching(S,np.random.default_rng(sd))
    gap=B-S.solve();dense=abs(B-S.solve_dense()-gap)<=3*S.rnd<1e-6*bd if solve else True
    good=dict(zones=zones,one_anchor=S.ok1,classes=S.ok2,ab=S.sepAB>S.delta,share=bool(share),near=bool(near),involution=mt,balance=S.balance<1e-9,
              gap=0<gap<=bd,residual=S.res<1e-11,dense=dense)
    return dict(N=N,V=V,n=S.n,bound=bd,gap=gap,good=good,links=mx,theta=S.theta,time=time.time()-t)
if __name__=='__main__':
    t0=time.time();rng=np.random.default_rng(12345);allok=True
    def claim(k,ok,txt):
        global allok
        allok&=bool(ok);print('CLAIM %d: %s  %s'%(k,'PASS' if ok else 'FAIL',txt),flush=True)
    print('python',sys.version.split()[0],'numpy',np.__version__,'scipy',scipy.__version__)
    # --- lower bound ingredients
    print('Lemma 4, largest observed constants (i), (ii) and worst excess in (iii):');c1=[];c2=[];c3=[]
    for d0 in (1/16,.01):
        for B in (3.,30.,1e3,1e5,1e7):
            r=lemma4(rng,B,d0);c1.append(r[0]);c2.append(r[1]);c3.append(r[2]);print('  varrho=%.4f S=%.0e  %.3f %.3f %.1e'%(d0,B,*r))
    okL4=max(c1)<=4 and max(c2)<=20 and max(c3)<=1e-9
    nc1=lemma4(rng,1e5,.01,cut=False)[0]
    print('  negative control, no slope cutoff: constant (i) becomes %.1f (must exceed 4)'%nc1);okL4&=nc1>4
    pc=[pair_count(rng,B,Dl) for B in (10.,1e3,1e5) for Dl in (1e-2,1e-4,1e-6)];okP=max(pc)<=1
    print('  one-crossing estimate (14) for single pairs, varrho^4 * largest ratio: %.3f, uniform in S and Delta (must be at most 1)'%max(pc));okL4&=okP
    res={}
    for kind in ('unitary','perm','substochastic'):
        r=[device_tests(rng,kind,float(rng.uniform(.8,3)),float(rng.uniform(1.5,3.5))) for _ in range(12)]
        res[kind]=all(x[0] for x in r);print('random %s devices: identities (1), (11) and P<=B(V,s): %s, largest identity error %.1e'%(kind,res[kind],max(x[1] for x in r)))
    # --- device
    runs=[(N,1.8654,{},N<=200,N) for N in (100,200,400,800)]+[(N,V,LOADS[V],False,N) for V in LOADS for N in ((150,250,400) if V<2 else (150,400,800))]
    R=[device_run(a) for a in runs];okD=True
    print('explicit device: load, N, probes n, bound on gap, n^(4/3)*bound, gap from solved balances, n^(4/3)*gap')
    for r in R:
        bad=[k for k,v in r['good'].items() if not v];okD&=not bad
        print('  V=%.4f N=%d n=%d bound %.4e scaled %.0f gap %.4e scaled %.1f  %s %.0fs'%(r['V'],r['N'],r['n'],r['bound'],r['bound']*r['n']**(4/3),r['gap'],r['gap']*r['n']**(4/3),'ok' if not bad else 'FAILED '+str(bad),r['time']))
    for V in [1.8654]+list(LOADS):
        t=[r['bound']*r['n']**(4/3) for r in R if r['V']==V];flat=max(t)<=1.1*t[0];okD&=flat
        print('  V=%.4f: n^(4/3) times the loss bound never exceeds 1.1 times its value at the smallest size: %s'%(V,flat))
    S=Dev(100);S.UB=(S.UB[0],S.UB[1]+3*S.delta);neg=matching(S,rng,200)[0]
    print('  negative control, windows widened by 3 delta: consistent =',neg,'(must be False)');okD&=not neg
    l1,q8=lemma1(Fr(15,8));okI=l1.a>Fr(45,100)>q8.b
    print('Lemma 1: lower bound for sup B_* in [%.8f, %.8f], pi^2/24 in [%.8f, %.8f]'%(l1.a,l1.b,q8.a,q8.b))
    okH=lemma2(rng) and not lemma2(rng,20,True)
    print('Lemma 2 in exact rational arithmetic, and it fails for loads with nonzero torque:',okH)
    print('For claims 1 to 4 PASS means: all tests of the ingredients passed. The theorems themselves rest on the written proof.')
    claim(1,okL4 and res['unitary'],'(tests only) Lemma 4, estimate (14) and identities (1), (11). Theorem gap >= c n^(-4/3): proof.md section 4')
    claim(2,okD,'(tests only) explicit device, all balances, loss bounds. Theorem gap <= C n^(-4/3): proof.md section 3')
    claim(3,okL4 and okD and okI and res['unitary'],'(tests only) follows from claims 1 and 2. Theorem limit = 4/3, also at fixed load: proof.md sections 3 and 4')
    claim(4,okD and res['perm'] and res['substochastic'],'(tests only) permutation and substochastic devices. Theorem same order for both classes: proof.md section 4.6')
    claim(5,okH,'(exact rational tests) two hubs resolve every balanced load system. Proof: proof.md Lemma 2')
    claim(6,okI,'(rigorous, exact rational intervals) sup B_* > 0.45 > pi^2/24, the one computed step of the proof, Lemma 1')
    print('time %.0f s'%(time.time()-t0));sys.exit(0 if allok else 1)
