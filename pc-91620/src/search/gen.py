"""3D patch generator: Q(phi; x,t,u), u = level coordinate. same phi nodes for all levels, no substeps"""
import numpy as np
from Rq import Rmat
from cert import dRq
from mcheck import MON2
CEN=.7;S2=np.sqrt(2.);J2=np.kron(np.array([[0.,-1.],[1,0]]),np.eye(2))
tr=lambda a:np.swapaxes(a,-1,-2)
def sym(a):return a+tr(a)
def absm(E):
    w,V=np.linalg.eigh(E);return (V*abs(w)[...,None,:])@tr(V)
def phidot(phi,rho):
    c,s=np.cos(phi),np.sin(phi);r=CEN+rho*c;h=-rho*s;return (-(1-r*r-h*h/2)*c-(r*h/2)*s)/rho
def rho_level(F,phi):
    """F=r^2(2-r^2-h^2) decreasing outward on the ray; bisection. F may be array (lev,1)"""
    F=np.asarray(F,float)[...,None];c,s=np.cos(phi),np.sin(phi);lo=0*F*c;b=CEN*c;hi=lo+np.minimum(-b+np.sqrt(b*b+2-CEN**2),np.where(c<0,CEN/np.maximum(-c,1e-300),np.inf))
    for _ in range(60):
        m=(lo+hi)/2;r=CEN+m*c;h=m*s;g=r*r*(2-r*r-h*h)>F;lo=np.where(g,m,lo);hi=np.where(g,hi,m)
    return (lo+hi)/2
GX,GW=np.polynomial.legendre.leggauss(6);GX=(GX+1)/2;GW=GW/2
def mknodes(F,dph,dtm):
    pc=np.arctan2(S2,-CEN);out=[]
    for lo,hi in ((0,pc),(pc,np.pi)):
        p=np.linspace(lo,hi,3001);rho=rho_level(F,p);d=1/dph+1/(dtm*phidot(p,rho))
        C=np.concatenate([[0],np.cumsum((d[1:]+d[:-1])/2*np.diff(p))]);n=int(np.ceil(C[-1]));out.append(np.interp(np.linspace(0,C[-1],n+1),C,p))
    half=np.concatenate([out[0],out[1][1:]]);return np.concatenate([half,2*np.pi-half[-2:0:-1]])
class Orb:
    """orbits at levels F (array m) on phi nodes: arrays (n+1,m)"""
    def __init__(s,F,phi):
        F=np.atleast_1d(np.asarray(F,float));p=np.append(phi,2*np.pi);s.n=len(phi);s.phi=p;s.F=F
        s.rho=rho_level(F,p).T;s.r=CEN+s.rho*np.cos(p)[:,None];s.h=-s.rho*np.sin(p)[:,None]
        dp=np.diff(p);s.dt=np.zeros((s.n,len(F)));
        q=(p[:-1,None]+dp[:,None]*GX).ravel();rq=rho_level(F,q);v=1/phidot(q,rq);s.dt=((v.reshape(len(F),s.n,6)*GW).sum(-1)*dp).T
        # half-time point by one RK4 half step from node j
        f=lambda y:(y[0]*y[1]/2,1-y[0]**2-y[1]**2/2)
        def step(y,d):
            k1=f(y);k2=f((y[0]+d/2*k1[0],y[1]+d/2*k1[1]));k3=f((y[0]+d/2*k2[0],y[1]+d/2*k2[1]));k4=f((y[0]+d*k3[0],y[1]+d*k3[1]))
            return tuple(y[i]+d/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]) for i in (0,1))
        s.rm,s.hm=step((s.r[:-1],s.h[:-1]),s.dt/2);s.pd=phidot(p[:,None],s.rho)
def Lm(R,r,h):
    r=np.asarray(r)[...,None,None];h=np.asarray(h)[...,None,None];c0=3*h*h/16-.25-.75*r*r;sh=np.broadcast_shapes(R.shape[:-2],r.shape[:-2])
    L=np.zeros(sh+(8,8));L[...,:4,:4]=-r*J2;L[...,4:,4:]=-r*J2;L[...,:4,4:]=np.eye(4);L[...,4:,:4]=R+c0*np.eye(4);return L
def trans(R,o):
    """R batch (1 or m, b,4,4); orbit quantities get shape (m,1)"""
    A=[];I=np.eye(8)
    for j in range(o.n):
        f=lambda v:v[:,None]
        L0=Lm(R,f(o.r[j]),f(o.h[j]));L1=Lm(R,f(o.r[j+1]),f(o.h[j+1]));Lh=Lm(R,f(o.rm[j]),f(o.hm[j]));d=f(o.dt[j])[...,None,None]
        # 4th order Magnus with commutator + scaled Taylor
        W=d/6*(L0+4*Lh+L1)-d*d/12*(L0@L1-L1@L0);W2=W@W;W3=W2@W;A.append(I+W+W2/2+W3/6+W2@W2/24+W2@W3/120+W3@W3/720)
    return A
def split(A,k,U,S,loops):
    n=len(A);Ai=[np.linalg.inv(a) for a in A];Us=[0]*(n+1);Ru=[0]*n;Ss=[0]*(n+1);Rs=[0]*n;sh=A[0].shape[:-2]
    U=np.broadcast_to(U,sh+U.shape[-2:]);S=np.broadcast_to(S,sh+S.shape[-2:])
    for l in range(loops):
        for j in range(n):Us[j]=U;U,Ru[j]=np.linalg.qr(A[j]@U)
        for j in range(n-1,-1,-1):Ss[j+1]=S;S,Rs[j]=np.linalg.qr(Ai[j]@S)
        Ss[0]=S;Us[n]=U
    return Us,Ru,Ss,Rs
class Lyap:
    """prepared periodic Lyapunov solver in the split frames"""
    def __init__(s,o,k,sp,lam):
        s.o=o;n=o.n;s.n=n;s.k=k;Us,Ru,Ss,Rs=sp;s.lam=lam;sh=Us[0].shape[:-2];s.sh=sh
        s.TT=[np.concatenate([Us[j],Ss[j]],-1) for j in range(n)];s.Ti=[np.linalg.inv(x) for x in s.TT]
        s.dt=[o.dt[j][:,None,None,None] for j in range(n)]
        ex=[np.exp((lam[j]+lam[j+1])*s.dt[j]/2) for j in range(n)]
        s.Ri=[np.linalg.inv(x)*ex[j] for j,x in enumerate(Ru)];s.Rsi=[np.linalg.inv(x)/ex[j] for j,x in enumerate(Rs)]
        s.OU=tr(Us[0])@Us[n];s.OS=tr(Ss[n])@Ss[0]
        P=np.broadcast_to(np.eye(k),sh+(k,k));PS=np.broadcast_to(np.eye(8-k),sh+(8-k,8-k))
        for j in range(n):P=P@s.Ri[j]
        s.P=P@tr(s.OU)
        for j in range(n-1,-1,-1):PS=PS@s.Rsi[j]
        s.PS=tr(s.OS)@PS
    def solve(s,Wu,Ws):
        n,k,sh,dt=s.n,s.k,s.sh,s.dt
        def per(P,b):
            for _ in range(9):b=b+tr(P)@b@P;P=np.clip(P@P,-1e6,1e6)
            return b
        QU=[0]*n;QS=[0]*n;Qu=np.zeros(sh+(k,k));Qs=np.zeros(sh+(8-k,8-k));Wue=tr(s.OU)@Wu[0]@s.OU;Wse=s.OS@Ws[0]@tr(s.OS)
        for l in range(2):
            for j in range(n):
                QU[j]=Qu;Qu=tr(s.Ri[j])@(Qu+dt[j]/2*Wu[j])@s.Ri[j]+dt[j]/2*(Wu[j+1] if j<n-1 else Wue)
            Qu=s.OU@Qu@tr(s.OU)
            if l==0:Qu=per(s.P,Qu)
        for l in range(2):
            Qs=s.OS@Qs@tr(s.OS)
            for j in range(n-1,-1,-1):Qs=tr(s.Rsi[j])@(Qs+dt[j]/2*(Ws[j+1] if j<n-1 else Wse))@s.Rsi[j]+dt[j]/2*Ws[j];QS[j]=Qs
            if l==0:Qs=per(s.PS,Qs)
        return QU,QS
    def out(s,R,Wu,Ws):
        QU,QS=s.solve(Wu,Ws);k,sh,o=s.k,s.sh,s.o;Q=[];QP=[]
        for j in range(s.n):
            B=np.zeros(sh+(8,8));B[...,:k,:k]=QU[j];B[...,k:,k:]=-QS[j];W=np.zeros(sh+(8,8));W[...,:k,:k]=Wu[j];W[...,k:,k:]=Ws[j];t_=s.Ti[j]
            q=tr(t_)@B@t_;Q.append(q);QP.append((tr(t_)@W@t_-sym(q@Lm(R,o.r[j][:,None],o.h[j][:,None]))-2*s.lam[j]*q)/o.pd[j][:,None,None,None])
        return np.stack(Q),np.stack(QP)
E44=np.zeros((8,8));E44[4:,:4]=np.eye(4);RR=np.zeros((8,8));RR[:4,:4]=-J2;RR[4:,4:]=-J2
def centre(R5,h5,dRs,wt,o,o2,k,iters,wr,wid,wph,cA=1.,cS=1.,cZ=1.,loops=4,reg=1e-5):
    """R5 (P,1,5,4,4): centre, +-xi, +-tau at half box steps. o centre orbit, o2 the two outer levels (or None).
    returns source W0[j], lam[j], U0,Sn, gap"""
    rng=np.random.default_rng(0);A=trans(R5,o);n=o.n
    U=np.linalg.qr(rng.normal(size=(8,k)))[0];S=np.linalg.qr(rng.normal(size=(8,8-k)))[0]
    sp=split(A,k,U,S,loops);lg=lambda X:np.log(abs(np.diagonal(X,axis1=-2,axis2=-1)))
    mu=sum(lg(x) for x in sp[1]).min(-1);mu1=-sum(lg(x) for x in sp[3]).min(-1);gap=mu-mu1
    U5,S5=sp[0],sp[2];sp=tuple([x[:,:,:1] for x in q] for q in sp);R=R5[:,:,:1];mu,mu1=mu[...,:1],mu1[...,:1]
    ev=np.sort(np.linalg.eigvals(R[:,0,0]).real,axis=-1)[:,::-1];sg=np.sqrt(np.maximum(ev+1/8,0));T=o.dt.sum()
    l0=(sg[:,k-1]+(sg[:,k] if k<4 else L4*sg[:,k-1]))/2;r=o.r[:,0];l1=((mu+mu1)[:,0,0]/2-l0*T)/np.sum(o.dt[:,0]*(r[:-1]**2+r[1:]**2)/2)
    lam=[-(l0+l1*x*x)[:,None,None,None,None] for x in r]
    ly=Lyap(o,k,sp,[-x for x in lam]);ly.lam=lam;TT,Ti=ly.TT,ly.Ti
    NP=len(R5);sh=(NP,1,1);J=np.diag([1.]*k+[-1.]*(8-k))
    def proj(Us,Ss):
        t=np.concatenate([Us,Ss],-1);ti=np.linalg.inv(t);return t[...,:k]@ti[...,:k,:]
    if o2 is not None:
        sz=split(trans(R,o2),k,U5[0][:,:,:1],S5[n][:,:,:1],3);PZ=[proj(sz[0][j],sz[2][j]) for j in range(n)]
    dirs=[]
    for j in range(n):
        P=proj(U5[j],S5[j]);l=[cA*(P[:,:,1:2]-P[:,:,2:3]),cA*(P[:,:,3:4]-P[:,:,4:5])]
        if o2 is not None:l.append(cZ*(PZ[j][:,1:2]-PZ[j][:,0:1])/1.74)
        dirs.append([Ti[j]@d@TT[j] for d in l])
    # frame change from node j to its neighbours, for the variation of W inside a cell (half cell steps)
    nxt=[Ti[j]@(TT[j+1] if j<n-1 else TT[0]) for j in range(n)];prv=[Ti[(j+1)%n]@TT[j] for j in range(n)]
    Wu=[np.broadcast_to(np.eye(k),sh+(k,k))]*n;Ws=[np.broadcast_to(np.eye(8-k),sh+(8-k,8-k))]*n;Ds=[]
    for j in range(n):
        l=[Ti[j][...,:,4:]@dR@TT[j][...,:4,:]*w for dR,w in zip(dRs,wt)];c,s=np.cos(o.phi[j]),-np.sin(o.phi[j]);w=wr[j]
        D=RR*(w*c)+E44*(3*2*o.h[j,0]*w*s/16-.75*2*r[j]*w*c);l.append(Ti[j]@D@TT[j]);l.append(np.broadcast_to(np.eye(8)*wid/2,sh+(8,8)));Ds.append(l)
    gp=[(phidot(o.phi[j],o.rho[j,0]+wr[j])-phidot(o.phi[j],o.rho[j,0]-wr[j]))/2/o.pd[j,0] for j in range(n)]
    Lc=[Ti[j]@Lm(R,o.r[j],o.h[j])@TT[j] for j in range(n)]
    def bd(u,s):
        W=np.zeros(sh+(8,8));W[...,:k,:k]=u;W[...,k:,k:]=s;return W
    for it in range(iters):
        QU,QS=ly.solve(Wu,Ws);nU=[];nS=[];mx=0;Wc=[bd(Wu[j],Ws[j]) for j in range(n)]
        for j in range(n):
            B=bd(QU[j],-QS[j]);W=Wc[j];Qt=W-sym(B@Lc[j])-2*lam[j]*B
            E=[sym(B@D) for D in Ds[j]];E[-2]=E[-2]+gp[j]*Qt;E[-1]=absm(B)*wid;E.append(Qt*wph)
            WJ=W@J;E+=[sym(tr(d)@WJ) for d in dirs[j]]
            if cS:
                a_=tr(prv[j])@Wc[(j+1)%n]@prv[j] if j<n-1 or True else 0;b_=tr(nxt[j-1])@Wc[j-1]@nxt[j-1];E.append(cS*(a_-b_)/4)
            SS=sum(absm(e) for e in E);nU.append(SS[...,:k,:k]);nS.append(SS[...,k:,k:]);mx=np.maximum(mx,np.trace(SS,axis1=-2,axis2=-1)[...,None,None]/8)
        Wu=[a/mx+reg*np.eye(k) for a in nU];Ws=[a/mx+reg*np.eye(8-k) for a in nS]
    W0=[]
    for j in range(n):W0.append(tr(Ti[j])@bd(Wu[j],Ws[j])@Ti[j])
    return W0,lam,sp[0][0],sp[2][n],gap.min((1,2))
def patchQ(Rn,o,k,src,loops=2):
    """Rn (1,b,4,4); levels in o; returns Q,QP (n,m,b,8,8)"""
    W0,lam,U,S=src[:4];A=trans(Rn,o);sp=split(A,k,U,S,loops);ly=Lyap(o,k,sp,[-x for x in lam]);ly.lam=lam;n=o.n
    Wu=[tr(sp[0][j])@W0[j]@sp[0][j] for j in range(n)];Ws=[tr(sp[2][j])@W0[j]@sp[2][j] for j in range(n)]
    return ly.out(np.broadcast_to(Rn,(len(Rn),len(o.F))+Rn.shape[2:]),Wu,Ws)

NORM=False;L4=-1.
def buildB(ring,boxes,k,par):
    """batched build: boxes (P,4). returns Q,QP (P,n+1,6,nz,8,8), lam (P,n+1), gap (P,)"""
    it,fr,wid,wph,fw,loops,cA,cS,cZ=par;b=np.asarray(boxes,float);x0,x1,t0,t1=b.T;xc,hx,tc,ht=(x0+x1)/2,(x1-x0)/2,(t0+t1)/2,(t1-t0)/2;P=len(b)
    a=lambda v:v[:,None,None];f5=lambda v,w,e:a(v)+a(w)*np.array(e);D=[dRq(np.array([[xc[i]]]),np.array([[tc[i]]])) for i in range(P)];D=[np.stack([d[q] for d in D]) for q in (0,1)]
    src=centre(Rmat(f5(xc,hx,(0,.5,-.5,0,0)),f5(tc,ht,(0,0,0,.5,-.5))),None,D,((hx*fw)[:,None,None,None,None],(ht*fw)[:,None,None,None,None]),ring.oc,ring.o2,k,it,ring.wr*fr*2,wid,wph,cA,cS,cZ)
    g=np.array([-.87,0,.87]);X,T=[v.ravel() for v in np.meshgrid(g,g,indexing='ij')];V=np.stack([X**p*T**q for p,q in MON2],-1)
    Q,QP=patchQ(Rmat(a(xc)+a(hx)*X,a(tc)+a(ht)*T),ring.on,k,src,loops=loops)     # (n,P,m,9,8,8)
    if NORM:
        nr=np.sqrt((Q*Q).sum((0,-1,-2)));mid=nr[:,nr.shape[1]//2:nr.shape[1]//2+1,4:5];c=(mid/nr)[None,...,None,None];Q=Q*c;QP=QP*c
    Pi=np.linalg.pinv(V);Z=np.linalg.inv(np.vander(ring.zn,increasing=True)) if len(ring.zn)>1 else np.ones((1,1));PZ=np.einsum('ab,cm->acmb',Pi,Z).reshape(6*len(Z),-1)
    f=lambda Q:(PZ@np.moveaxis(Q,0,1).reshape(P,Q.shape[0],PZ.shape[1],64)).reshape(P,Q.shape[0],6,len(Z),8,8);Q,QP=f(Q),f(QP);sy=lambda q:(q+tr(q))/2
    Q,QP=sy(Q),sy(QP);lam=np.concatenate([np.broadcast_to(v,(P,1,1,1,1)).reshape(P,1) for v in src[1]],1)[:,:ring.n+1];return np.concatenate([Q,Q[:,:1]],1),np.concatenate([QP,QP[:,:1]],1),lam,src[4]
