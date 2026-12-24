# Small semidefinite program for s = (1,a,c,ac), threshold t = ac: can ss^T be split into pieces, each compared by a sign pair (Lemma 12)
# with a multiple of single off-diagonal blocks at every level? delta < 0 (up to about 1e-7) means no such split was found. An observation, not a proof.
# Usage: python3 -I pair_certificate_sdp.py
import numpy as np, sys
def solve(s,t,shapes,LEV,gapend=1e-7):
    s=np.array(s,float); m=len(s); off=[(i,j) for i in range(m) for j in range(i+1,m)]; no=len(off); sym=[(i,j) for i in range(m) for j in range(i,m)]; ns=len(sym)
    nl=len(LEV); per=ns+2+nl*(1+no); nv=len(shapes); nx=nv*per+1; exc=np.clip(np.outer(s,s)-t,0,None)
    V=lambda v,k:v*per+k; CC=[];FF=[]
    for v,B in enumerate(shapes):
        b=np.diag((np.abs(B).sum(0)>0).astype(float)); wm=min(1.,1e9)*np.linalg.eigvalsh(B)[-1] if not (B>0).sum(0).max()==(B>0).sum()//2 else B.max()
        for li,w0 in enumerate(LEV):
            w=w0*wm; kv=V(v,ns+2+li*(1+no))
            for sg in(1,-1):
                F=np.zeros((nx,m,m))
                for k,(i,j) in enumerate(sym): F[V(v,k),i,j]=F[V(v,k),j,i]=-sg
                F[V(v,ns)]+=t*np.eye(m); F[V(v,ns+1)]+=w*np.eye(m); F[kv]+=sg*B-w*b
                for k,(i,j) in enumerate(off): F[kv+1+k,i,j]=F[kv+1+k,j,i]=1
                F[-1]=-np.eye(m); CC.append(np.zeros((m,m)));FF.append(F)
    CC=np.array(CC);FF=np.array(FF); lin=[];linc=[]
    def add(r,c): lin.append(r);linc.append(c)
    for i in range(m):
        r=np.zeros(nx); r[-1]=-1
        for v in range(nv): r[V(v,sym.index((i,i)))]=-1
        add(r,s[i]**2)
    r=np.zeros(nx); r[-1]=-1
    for v in range(nv): r[V(v,ns)]=-1
    add(r,1.)
    for (i,j) in off:
        if any(B[i,j]>0 for B in shapes):
            r=np.zeros(nx); r[-1]=-1
            for v,B in enumerate(shapes): r[V(v,ns+1)]=-B[i,j]
            add(r,exc[i,j])
    for v in range(nv): r=np.zeros(nx); r[-1]=-1; r[V(v,ns+1)]=1; add(r,0.)
    for k in range(nx-1):
        for sg in(1,-1): r=np.zeros(nx); r[k]=sg; add(r,8.)
    lin=np.array(lin);linc=np.array(linc)
    A=np.zeros((no,nx)); be=np.array([s[i]*s[j] for i,j in off])
    for k,ij in enumerate(off):
        for v in range(nv): A[k,V(v,sym.index(ij))]=1
    x=np.linalg.lstsq(A,be,rcond=None)[0]; Z=np.linalg.svd(A)[2][no:].T; x[-1]=0; ev=lambda y:np.linalg.eigvalsh(CC+np.tensordot(FF,y,axes=([1],[0]))).min()
    x[-1]=min(ev(x),(lin@x+linc).min())-1; mu=1.; N=len(CC)*m+len(lin)
    while mu*N>gapend:
        for _ in range(12):
            B=CC+np.tensordot(FF,x,axes=([1],[0])); L=np.linalg.inv(np.linalg.cholesky(B)); l=lin@x+linc
            Y=np.einsum('bij,bkjl,bnl->bkin',L,FF,L,optimize=True); g=-mu*(np.einsum('bkii->k',Y)+lin.T@(1/l)); g[-1]-=1
            Yr=Y.transpose(0,2,3,1).reshape(-1,nx); H=mu*(Yr.T@Yr+(lin.T/l**2)@lin)
            gz=Z.T@g;Hz=Z.T@H@Z; dz=-np.linalg.solve(Hz,gz); dx=Z@dz; dec=-gz@dz; st=1.
            while st>1e-10 and not((lin@(x+st*dx)+linc).min()>0 and ev(x+st*dx)>0): st*=.5
            if st<=1e-10: break
            x=x+(st if st==1 else .9*st)*dx
            if dec/mu<1e-3: break
        mu*=.3
    return x[-1],[(round(x[V(v,ns)],4),round(x[V(v,ns+1)],4)) for v in range(nv)],x
def E(m,ps,ws=None):
    B=np.zeros((m,m))
    for q,(i,j) in enumerate(ps): B[i,j]=B[j,i]=1 if ws is None else ws[q]
    return B
if __name__=='__main__':
    LEV=[0,.1,.25,.5,.75,.9,1.]
    for a,c in [(.5,.5),(.8,.8),(.5,.8),(.1,.5)]:
        for nm,sh in [('pairs',[E(4,[(0,1)]),E(4,[(0,2)])]),('pairs+star',[E(4,[(0,1)]),E(4,[(0,2)]),E(4,[(0,1),(0,2)])]),('+w',[E(4,[(0,1)]),E(4,[(0,2)]),E(4,[(0,1),(0,2)]),E(4,[(0,1),(0,2)],[1,.5]),E(4,[(0,1),(0,2)],[.5,1])])]:
            d,p,x=solve([1,a,c,a*c],a*c,sh,LEV); print(a,c,nm,'delta %.2e'%d,[tuple(map(float,q)) for q in p],flush=True)
