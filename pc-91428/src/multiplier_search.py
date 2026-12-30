# greedy finite multiplier lists. val vectorised over sample points (s,t1,th) for candidate p
import numpy as np, sys, warnings; warnings.filterwarnings('ignore')
from concurrent.futures import ProcessPoolExecutor
from scipy.optimize import minimize
rho,gam,Y0=1.,4.,2.5
def F(kind,D,T1,TH,p):
    s=np.sin(D);c=np.cos(D);t=s/c;a=np.pi-D
    M2=t*t*(a+t/3)/(a+t);l2=2*a*t/c+2*t**3/(3*c*(a+t))
    e1=np.maximum(M2-l2*np.cos(T1),0);z=e1/(T1+np.sqrt(T1*T1+e1));m=(rho**2+z*z)/2/rho
    b=T1-TH;C=np.cos(b);S=np.sin(b);d1=l2*np.sin(T1)-M2*T1;d=l2*np.sin(TH)-M2*TH;ep=M2-l2*np.cos(TH)
    st=np.sin(T1);ct=np.cos(T1)
    # D = Y0-Y = k0 - st*xi - ct*eta
    k0=Y0-2*np.cos(TH)+ct
    if kind[0]=='A': # C1; kind[1]='0' (Y>=Y0) or '1' (Y<=Y0); p=tau,nu,sig
        tau,nu,sg=p; g=(gam+sg) if kind[1]=='1' else -sg
        # F=Al-L2-g*D+tau*K
        ax=T1-rho-2*TH+tau; ay=T1-2*TH+tau
        n=-C*nu
        bx=-T1*z-rho*m-2*TH*S+g*st/2+tau*(S+TH*C-T1*C-n*rho)
        by=2*TH*(1-C)+g*ct/2+tau*(-(1-C)-TH*S+T1*S)
        k=d1-rho*m*m-4*TH*(1-C)-2*d-g*k0+tau*(2*(1-C)+2*TH*S-ep+C*e1-n*rho*rho)
    else: # C2; kind[1]: '0' Y>=Y0, '1' Y<=Y0; kind[2]: '0' xi<=m, '1' xi>=m ; p=tau,sig,q,w
        tau,sg,q,w=p; II=kind[1]=='1'; R=kind[2]=='1'
        g=gam-sg if II else sg    # +g*D
        ax=2*TH-T1+tau-(rho if R else 0); ay=2*TH-T1+tau
        bx=2*TH*S+T1*z+tau*(S-TH*C)-g*st/2
        by=-2*TH*(1-C)+tau*(-(1-C)+TH*S)-g*ct/2
        k=4*TH*(1-C)+2*d-2/3*z**3-d1+tau*(2*(1-C)-2*TH*S-ep+(gam*np.sin(TH) if II else 0))+g*k0
        if R: bx=bx+rho*m-w/2; k=k-rho*m*m+w*m
        else: bx=bx-rho*q+w/2; k=k-rho*(2*q*m+q*q)-w*m
    v=k-bx*bx/ax-by*by/ay
    return np.where((ax>.02)&(ay>.02),v,-1e3+np.minimum(np.minimum(ax,ay),0))
def pts(kind,n):
    D,T1,TH=np.meshgrid(np.array([0,.03,.08,.16,.3,.45,.6435]),np.linspace(1.8,np.pi,n),np.linspace(0,1,n),indexing='ij')
    a=np.pi-D; T1=1.8+(a-1.8)*(T1-1.8)/(np.pi-1.8)
    if kind[0]=='A': TH=TH*(T1-np.pi/2)
    else:
        lo=1.4 if kind[1]=='1' else 1.0; TH=lo+TH*(T1-lo)
    D,T1,TH=[q.ravel() for q in (D,T1,TH)]
    if kind[0]=='B':
        s=np.sin(D);c=np.cos(D);t=s/c;a=np.pi-D
        M2=t*t*(a+t/3)/(a+t);l2=2*a*t/c+2*t**3/(3*c*(a+t));rad=TH**2+M2-l2*np.cos(TH)
        k=rad>-.02
        if kind[1]=='1': k&=gam*np.sin(TH)<rad+.05
        else: k&=TH*np.sin(TH)+np.sqrt(np.maximum(rad,0))+np.cos(TH)>Y0-.05
        D,T1,TH=D[k],T1[k],TH[k]
    return D,T1,TH
def opt(a):
    kind,D,T1,TH=a; n=3 if kind[0]=='A' else 4
    f=lambda x:-float(F(kind,D,T1,TH,[x[0]**2,np.sin(x[1])**2,x[2]**2] if n==3 else x**2))
    best=None
    for x0 in ([1.3,.7,.3,.3],[2,1.2,.8,.7],[1.5,2,.9,.1]):
        o=minimize(f,np.array(x0[:n]),method='Nelder-Mead',options=dict(maxiter=500))
        if best is None or o.fun<best.fun: best=o
    x=best.x; p=[x[0]**2,np.sin(x[1])**2,x[2]**2] if n==3 else list(x**2)
    return np.maximum(np.round(np.array(p)*20)/20,0),-best.fun
if __name__=="__main__":
    with ProcessPoolExecutor(12) as ex:
        for kind in ['A0','A1','B00','B01','B10','B11']:
            D,T1,TH=pts(kind,9); R=list(ex.map(opt,[(kind,x,y,z) for x,y,z in zip(D,T1,TH)],chunksize=8))
            om=min(r[1] for r in R); P=sorted({tuple(r[0]) for r in R})
            fD,fT,fH=pts(kind,25); V=np.array([F(kind,fD,fT,fH,p) for p in P])
            print(kind,'pts',len(D),'opt min margin %.3f'%om,'full-set margin %.3f'%V.max(0).min())
            cur=np.full(V.shape[1],-1e9); ch=[]; cap=2*om
            for it in range(10):
                sc=np.minimum(np.maximum(cur,V),cap); sc=np.maximum(sc,-5).mean(1); i=sc.argmax(); ch.append(P[i]); cur=np.maximum(cur,V[i])
                if cur.min()>.6*om: break
            print('   ',len(ch),'margin %.3f'%cur.min(),[tuple(float(round(v,2)) for v in c) for c in ch],flush=True)
