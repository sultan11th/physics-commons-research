"""Explicit device of the proof: loss bounds from explicit trial drives and flows, and exact balance solution."""
import numpy as np, sys, time
from scipy.optimize import brentq
R8=np.sqrt(8.0)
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
if __name__=='__main__':
    for N in map(int,sys.argv[1:]):
        t=time.time();S=Dev(N);b=S.bound if hasattr(S,'bound') else S.bounds()
        B=Bval(S.V,S.s)
        g=B-S.solve();r=S.res;g2=B-S.solve_dense() if S.n<3000 else float('nan')
        f=S.V/4/S.s
        print(N,S.n,S.nc,'M',S.M,'ok',S.ok1,S.ok2,S.maxshare,'rng',np.round(S.rng,2).tolist(),'bal %.1e'%S.balance)
        print('  lb',*['%.2e'%(f*v) for v in S.lb],'la',*['%.2e'%(f*v) for v in S.la],'tail %.1e'%S.tail,'bound %.4e gap %.4e'%(S.bound,g),'dense solve %.4e residual %.1e'%(g2,r),'*n^4/3: %.1f %.1f'%(S.bound*S.n**(4/3),g*S.n**(4/3)),'%.1fs'%(time.time()-t),flush=True)
