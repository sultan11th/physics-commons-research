"""cone certificate generator (float) and mesh check"""
import sys;sys.path.insert(0,sys.argv[1])
import numpy as np
from Rq import Rmat
Jm=np.zeros((4,4));Jm[0,2]=Jm[1,3]=-1;Jm[2,0]=Jm[3,1]=1
CEN=0.7;S2=np.sqrt(2.)
tr=lambda a:np.swapaxes(a,-1,-2)
def Lm(R,r,h):
    """r,h broadcastable to batch"""
    r=np.asarray(r)[...,None,None];h=np.asarray(h)[...,None,None]
    c0=3*h*h/16-.25-.75*r*r;sh=np.broadcast_shapes(R.shape[:-2],r.shape[:-2])
    L=np.zeros(sh+(8,8));L[...,:4,:4]=-r*Jm;L[...,4:,4:]=-r*Jm;L[...,:4,4:]=np.eye(4);L[...,4:,:4]=R+c0*np.eye(4);return L
def nodes(N):
    """angles (decreasing motion -> use phi=-psi in [0,2pi)); clustered; includes corners"""
    pc=np.arctan2(S2,-CEN)            # corner angle
    n1=int(round(N*NF[0]/2));n2=int(round(N*NF[1]/2))
    a=np.linspace(0,1,n1+1)*pc
    b=pc+(np.pi-pc)*np.linspace(0,1,n2+1)
    half=np.concatenate([a,b[1:]]);full=np.concatenate([half,2*np.pi-half[-2:0:-1]]);return full
NF=(.62,.38);DBG=None
class Orbit:
    def __init__(s,eps2,phi,dmax=.1):
        e=np.sqrt(1-eps2);rr=np.sqrt(1+e);y=np.array([rr,0.]);f=lambda y:np.array([y[0]*y[1]/2,1-y[0]**2-y[1]**2/2])
        dt=.004;R=[y];
        while True:
            k1=f(y);k2=f(y+dt/2*k1);k3=f(y+dt/2*k2);k4=f(y+dt*k3);y=y+dt/6*(k1+2*k2+2*k3+k4);R.append(y)
            if len(R)>10 and R[-2][1]>0 and y[1]<=0:break
        R=np.array(R);tau=np.arange(len(R))*dt;ph=-np.unwrap(np.arctan2(R[:,1],R[:,0]-CEN))
        from scipy.interpolate import CubicSpline
        T=tau[-2]+dt*R[-2,1]/(R[-2,1]-R[-1,1]);s.T=T
        tn=np.interp(phi,ph,tau);cs=CubicSpline(tau,R)
        t=[];s.idx=[];ends=np.append(tn[1:],T)
        for a,b in zip(tn,ends):
            s.idx.append(len(t));n=int(np.ceil((b-a)/dmax));t+=list(a+(b-a)*np.arange(n)/n)
        s.t=np.array(t+[T]);s.dt=np.diff(s.t);s.rh=cs(s.t);s.rhm=cs((s.t[1:]+s.t[:-1])/2);s.n=len(s.dt)
def gen(R,dRs,wt,orb,k,iters=4,wr=.3,wh=.3,loops=4):
    """returns list of Q (batch,8,8) at mesh nodes and lam at the nodes"""
    n=orb.n;sh=R.shape[:-2];I=np.eye(8);r=orb.rh[:,0];h=orb.rh[:,1];dt=orb.dt
    A=[]
    for j in range(n):
        L0=Lm(R,r[j],h[j]);L1=Lm(R,r[j+1],h[j+1]);Lh=Lm(R,*orb.rhm[j]);d=dt[j]
        k2=Lh@(I+d/2*L0);k3=Lh@(I+d/2*k2);k4=L1@(I+d*k3);A.append(I+d/6*(L0+2*k2+2*k3+k4))
    rng=np.random.default_rng(0)
    U=np.linalg.qr(rng.normal(size=sh+(8,k)))[0];S=np.linalg.qr(rng.normal(size=sh+(8,8-k)))[0]
    Ai=[np.linalg.inv(a) for a in A];Us=[0]*(n+1);Ru=[0]*n;Ss=[0]*(n+1);Rs=[0]*n
    for l in range(loops):
        for j in range(n):Us[j]=U;U,Ru[j]=np.linalg.qr(A[j]@U)
        for j in range(n-1,-1,-1):Ss[j+1]=S;S,Rs[j]=np.linalg.qr(Ai[j]@S)
        Ss[0]=S;Uend=U;Send=Ss[n]
    lg=lambda X:np.log(abs(np.diagonal(X,axis1=-2,axis2=-1)))
    mu=sum(lg(x) for x in Ru).min(-1);mu1=-sum(lg(x) for x in Rs).min(-1)
    ev=np.sort(np.linalg.eigvals(R).real,-1)[...,::-1];sg=np.sqrt(np.maximum(ev+1/8,0))
    l0=(sg[...,k-1]+(sg[...,k] if k<4 else 0))/2;l1=((mu+mu1)/2-l0*orb.T)/np.sum(dt*(r[:-1]**2+r[1:]**2)/2)
    lam=[l0+l1*x*x for x in r]
    TT=[np.concatenate([Us[j],Ss[j]],-1) for j in range(n)];Ti=[np.linalg.inv(x) for x in TT]
    Ri=[np.linalg.inv(x)*np.exp((lam[j]+lam[j+1])*dt[j]/2)[...,None,None] for j,x in enumerate(Ru)]
    Rsi=[np.linalg.inv(x)*np.exp(-(lam[j]+lam[j+1])*dt[j]/2)[...,None,None] for j,x in enumerate(Rs)]
    Wu=[np.broadcast_to(np.eye(k),sh+(k,k))]*n;Ws=[np.broadcast_to(np.eye(8-k),sh+(8-k,8-k))]*n
    Rr=np.zeros((8,8));Rr[:4,:4]=-Jm;Rr[4:,4:]=-Jm
    # directions (constant in c-space) precomputed:  Ti D TT
    Ds=[]
    for j in range(n):
        l=[Ti[j][...,:,4:]@dR@TT[j][...,:4,:]*w for dR,w in zip(dRs,wt)]
        D=Rr.copy();D[4:,:4]-=1.5*r[j]*np.eye(4);l.append(wr*Ti[j]@D@TT[j])
        l.append(wh*(3*abs(h[j])/8+.05)*Ti[j][...,:,4:]@TT[j][...,:4,:]);Ds.append(l)
    OU=tr(Us[0])@Uend;OS=tr(Send)@Ss[0]   # basis change over one period
    P=np.broadcast_to(np.eye(k),sh+(k,k))
    for j in range(n):P=P@Ri[j]            # c_0 = R0^-1 R1^-1 ... c_n
    P=P@tr(OU)                              # c_n = OU^T c_0' (c_0' coords in Us[0])
    PS=np.broadcast_to(np.eye(8-k),sh+(8-k,8-k))
    for j in range(n-1,-1,-1):PS=PS@Rsi[j]  # c_n = Rs_{n-1}^-1 ... Rs_0^-1 c_0
    PS=tr(OS)@PS
    def per(P,b):
        for _ in range(9):b=b+tr(P)@b@P;P=np.clip(P@P,-1e6,1e6)
        return b
    for it in range(iters):
        QU=[0]*n;QS=[0]*n
        Qu=np.zeros(sh+(k,k))
        for l in range(2):
            for j in range(n):QU[j]=Qu;Qu=tr(Ri[j])@(Qu+dt[j]*Wu[j])@Ri[j]
            Qu=OU@Qu@tr(OU)
            if l==0:Qu=per(P,Qu)
        Qs=np.zeros(sh+(8-k,8-k))
        for l in range(2):
            Qs=OS@Qs@tr(OS)
            for j in range(n-1,-1,-1):Qs=tr(Rsi[j])@Qs@Rsi[j]+dt[j]*Ws[j];QS[j]=Qs
            if l==0:Qs=per(PS,Qs)
        if it==iters-1:break
        mx=0;nU=[];nS=[]
        for j in range(n):
            SS=0
            for D in Ds[j]:
                E=np.concatenate([QU[j]@D[...,:k,:],-QS[j]@D[...,k:,:]],-2);E=E+tr(E);w,V=np.linalg.eigh(E)
                SS=SS+(V*abs(w)[...,None,:])@tr(V)
            nU.append(SS[...,:k,:k]);nS.append(SS[...,k:,k:]);mx=np.maximum(mx,np.trace(SS,axis1=-2,axis2=-1)/8)
        c=1/mx[...,None,None];Wu=[a*c+1e-4*np.eye(k) for a in nU];Ws=[a*c+1e-4*np.eye(8-k) for a in nS]
    out=[];ll=[]
    for j in orb.idx:
        B=np.zeros(sh+(8,8));B[...,:k,:k]=QU[j];B[...,k:,k:]=-QS[j];out.append(tr(Ti[j])@B@Ti[j]);ll.append(-lam[j])
    return np.stack(out),np.stack(ll)   # (nodes,batch,8,8)
def level_pts(eps2,phi,outer):
    """points on rays at level eps2; if outer, pushed outward so that polygon circumscribes"""
    lo=np.zeros_like(phi);hi=np.full_like(phi,3.)
    c,s=np.cos(phi),-np.sin(phi)
    if eps2==0:
        # half disk r>=0, r^2+h^2<=2
        b=CEN*c;rho=-b+np.sqrt(b*b+2-CEN**2);with_=np.where(c<0,CEN/np.maximum(-c,1e-300),np.inf);rho=np.minimum(rho,with_)
    else:
        for _ in range(80):
            m=(lo+hi)/2;r=CEN+m*c;h=m*s;ok=(r>0)&(r*r*(2-r*r-h*h)>=eps2);lo=np.where(ok,m,lo);hi=np.where(ok,hi,m)
        rho=lo
    return CEN+rho*c,rho*s,rho
def outer_poly(eps2,phi):
    r,h,rho=level_pts(eps2,phi,True);n=len(phi)
    # scale factor per vertex: check edges, minimal common scaling per edge
    f=np.ones(n)
    for it in range(60):
        R=CEN+(r-CEN)*f;H=h*f;R2=np.roll(R,-1);H2=np.roll(H,-1);bad=np.zeros(n,bool)
        for s in np.linspace(0,1,41):
            a=R+(R2-R)*s;b=H+(H2-H)*s
            ins=(a>1e-12)&(a*a*(2-a*a-b*b)>eps2+1e-12) if eps2>0 else (a>1e-12)&(a*a+b*b<2-1e-12)
            bad|=ins
        if not bad.any():break
        f=np.where(bad|np.roll(bad,1),f+2e-4*(1+it//10*3),f)
    return CEN+(r-CEN)*f,h*f
def sym(a):return a+tr(a)
def meshcheck(R,dRs,hw,P,Qs,lams):
    """P=(ro,ho,ri,hi) arrays n; Qs=(Qo,Qi). Returns min over mesh of margin (normalised): lambda_min(normalised condition)"""
    n=len(P[0]);sh=R.shape[:-2];worst=np.full(sh,np.inf);wj=np.zeros(sh,int);Rr=np.zeros((8,8));Rr[:4,:4]=-Jm;Rr[4:,4:]=-Jm
    pts=[np.stack([P[0],P[1]],-1),np.stack([P[2],P[3]],-1)]
    for j in range(n):
        j1=(j+1)%n
        for tri in (((0,j),(0,j1),(1,j)),((1,j),(0,j1),(1,j1))):
            v=np.array([pts[a][b] for a,b in tri]);Q=[Qs[a][b] for a,b in tri];la=[lams[a][b] for a,b in tri]
            M=np.linalg.inv(np.array([v[1]-v[0],v[2]-v[0]]))  # grad: M @ [Q1-Q0,Q2-Q0]
            G=[M[i,0]*(Q[1]-Q[0])+M[i,1]*(Q[2]-Q[0]) for i in (0,1)]
            W=[]
            for i in range(3):
                r,h=v[i];L=Lm(R,r,h);W.append(G[0]*(r*h/2)+G[1]*(1-r*r-h*h/2)+sym(Q[i]@L)+2*la[i][...,None,None]*Q[i])
            Wm=(W[0]+W[1]+W[2])/3;nr=np.abs(np.trace(Wm,axis1=-2,axis2=-1))[...,None,None];Wm=Wm/nr
            w,V=np.linalg.eigh(Wm);T=V/np.sqrt(np.maximum(w,1e-14))[...,None,:]/np.sqrt(nr);bad=w[...,0]<=0
            N2=0
            # second-order terms: N(e)=1/2 D^2 W[e,e]
            for a,b in ((0,1),(0,2),(1,2)):
                e=v[b]-v[a];dQ=Q[b]-Q[a];rm=(v[a][0]+v[b][0])/2;hm=(v[a][1]+v[b][1])/2
                dL=np.zeros((8,8));dL+=Rr*e[0];dL[4:,:4]+=np.eye(4)*(3*hm*e[1]/8-1.5*rm*e[0])
                dl=la[b]-la[a]
                N=sym(dQ@dL)+2*dl[...,None,None]*dQ+G[0]*(e[0]*e[1]/2)+G[1]*(-e[0]**2-e[1]**2/2)
                qm=(Q[a]+Q[b])/2;N=N+sym(qm[...,:,4:]@np.eye(8)[:4,:])*(3*e[1]**2/16-.75*e[0]**2)
                N2=np.maximum(N2,np.abs(np.linalg.eigvalsh(tr(T)@N@T)).max(-1))
            for i in range(3):
                Wn=tr(T)@W[i]@T;E=[tr(T)@sym(Q[i][...,:,4:]@d@np.eye(8)[:4,:])@T for d in dRs]
                for s in (-1,1):
                    X=hw[0][...,None,None]*E[0]+s*hw[1][...,None,None]*E[1]
                    m=np.minimum(np.linalg.eigvalsh(Wn+X)[...,0],np.linalg.eigvalsh(Wn-X)[...,0])-N2/2
                    m=np.where(bad,-1,m);DBG.append((j,i,np.linalg.eigvalsh(Wn)[...,0],N2/2)) if DBG is not None else 0;wj=np.where(m<worst,j,wj);worst=np.minimum(worst,m)
    return worst,wj
def dRq(x,t,h=1e-5):return (Rmat(x+h,t)-Rmat(x-h,t))/(2*h),(Rmat(x,t+h)-Rmat(x,t-h))/(2*h)
