# Linear program for one cell (scipy HiGHS).
import sys; sys.path.insert(0,'work')
from core import *
from scipy.optimize import linprog
import time
# cell LP: cell in (sigma,phi), sigma=log(r/r*), bilinear functional on corners; maximise t with G-bound >= t*W
def dgridc(l,lo,hi,step,gapfree):
    if l==0:
        b=[] if gapfree else [1.41205,1.4126,1.41315]
        st=.5 if gapfree else 3.
        if gapfree: b=[.5,.505,.52,.55]+list(np.arange(.6,3,step/1.5))
        b+=list(np.arange(3.,hi+step,step))
    else: b=list(l+1+np.array([0,.02,.06,.12,.2,.3,.4,.5,.6]))+list(np.arange(l+1.7,hi+step,step))
    b=np.array(b); return b[(b>=lo)&(b<=hi)]
def tail(Ms,Es,jo,nw=25,ns=22):
    s=np.concatenate([(np.arange(ns)+.5)/ns,[1.,.98,.004]]); w=np.linspace(0,1,nw)
    S,W=[a.ravel() for a in np.meshgrid(s,w)]
    E=Es/S; j=W*(E-jo); J=j*(j+1)
    return [np.einsum('cik,iz,kz->zc',M,E[None]**np.arange(M.shape[1])[:,None],J[None]**np.arange(M.shape[2])[:,None]) for M in Ms]
class CellLP:
    def __init__(s,L,xs,gapfree=True,Es=22,Ec=14,N=22,step=.12,Ms=None):
        s.L,s.xs,s.Es,s.Ec,s.N,s.gf=L,xs,Es,Ec,N,gapfree
        s.Ms=Ms or [Mfloat(L,Fr(x)) for x in xs]; s.nc=s.Ms[0].shape[0]
        s.bl=Blocks(N,Es+N); s.jo=.5 if gapfree else 1.
        s.tab=[]; s.hi=[]
        for l in range(0,Es,2):
            D=dgridc(l,0,Es,step,gapfree); s.add(l,D)
        s.T=tail(s.Ms[::2] if len(s.Ms)>2 else s.Ms,Es,s.jo,*((25,22) if L<13 else (41,40)))
    def pre(s,l,D):
        D=np.asarray(D,float)
        f=(D-.5) if (l==0 and s.gf) else np.ones_like(D)
        D2=np.where(np.abs(D-.5)<1e-9,.5+1e-9,D) if l==0 else D
        f=np.where(np.abs(D-.5)<1e-9,1e-9,f) if l==0 and s.gf else f
        B=s.bl.B(l,D2)*f; return D2,B,s.bl.V(l,D2,s.Ms,B)
    def add(s,l,D):
        D2,B,V=s.pre(l,D); lo=D2<=s.Ec+1e-9; hi=D2>=s.Ec-1e-9
        if lo.any(): s.tab.append((l,D2[lo],B[...,lo],[v[:,lo] for v in V]))
        if hi.any(): s.hi.append([v[:,hi] for v in V])
    def lp(s,cell,ng=(4,4),mu=1e-4,Abound=1e5,extra=(),err=0.,t0=None):
        s0,s1,f0,f1=cell; nc=s.nc
        cheb=lambda n:(1-np.cos(np.pi*np.arange(n)/(n-1)))/2
        P,Q=[a.ravel() for a in np.meshgrid(cheb(ng[0]),cheb(ng[1]))]
        def wts(P,Q): return np.stack([(1-P)*(1-Q),P*(1-Q),(1-P)*Q,P*Q],1) # [z,4]
        A=[];b=[]
        Wt=wts(P,Q); r=RS*np.exp(s0+(s1-s0)*P); ph=f0+(f1-f0)*Q
        def lowrows(l,D,B,V,Wt,r,ph,diag=False):
            h=s.bl.h(l,D,r,ph,B)
            for v in V:
                sc=1/np.maximum(np.abs(v).max(0)[:,None],np.abs(h))
                if diag:
                    ii=np.arange(len(D)); R=np.einsum('cd,dk,d->dkc',v,Wt,sc[ii,ii]).reshape(-1,4*nc); A.append(R); b.append(h[ii,ii]*sc[ii,ii]-mu)
                else:
                    R=np.einsum('cd,zk,dz->dzkc',v,Wt,sc).reshape(-1,4*nc); A.append(R); b.append((h*sc-mu).ravel())
        for (l,D,B,V) in s.tab: lowrows(l,D,B,V,Wt,r,ph)
        for (l,D,pp,qq) in extra:
            D2,B,V=s.pre(l,D); lowrows(l,D2,B,V,wts(pp,qq),RS*np.exp(s0+(s1-s0)*pp),f0+(f1-f0)*qq,True)
        cor=[v.T for V in s.hi for v in V]+s.T
        C=np.concatenate(cor); C=C/np.abs(C).max(1)[:,None]
        for k in range(4):
            R=np.zeros((len(C),4*nc)); R[:,k*nc:(k+1)*nc]=C; A.append(R); b.append(np.full(len(C),-mu))
        A=np.concatenate(A); b=np.concatenate(b)
        Pf,Qf=[a.ravel() for a in np.meshgrid(np.linspace(0,1,7),np.linspace(0,1,7))]; Wf=wts(Pf,Qf)
        rf=RS*np.exp(s0+(s1-s0)*Pf); pf=f0+(f1-f0)*Qf; Ar=[];br=[]
        for x,M in zip(s.xs,s.Ms):
            Ar.append(np.hstack([np.einsum('zk,c->zkc',Wf,M[:,0,0]).reshape(-1,4*nc),wick(rf,pf,float(x))[:,None]])); br.append(np.full(len(Pf),1-err))
        A=np.vstack([np.hstack([A,np.zeros((len(A),1))])]+Ar); b=np.concatenate([b]+br)
        c=np.zeros(4*nc+1); c[-1]=-1
        res=linprog(c,A_ub=A,b_ub=b,bounds=[(-Abound,Abound)]*(4*nc)+[(0,2)],method='highs')
        if res.x is None: return None,None,A.shape
        return res.x[-1],res.x[:-1].reshape(4,nc),A.shape
if __name__=='__main__':
    L=int(sys.argv[1]); X=['0.51811','0.51820']; h=float(sys.argv[2]); mu=float(sys.argv[3])
    smax=np.log((2-3**.5)/RS)
    t=time.time(); C=CellLP(L,X); print('setup',time.time()-t)
    for cell in [(smax-h,smax,np.pi/2-h,np.pi/2),(-h,0.05,0,h)]:
        t=time.time(); v,a,sh=C.lp(cell,mu=mu); print(L,h,mu,cell,v,None if a is None else abs(a).max(),sh,round(time.time()-t,1),flush=True)
