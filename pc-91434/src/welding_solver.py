"""Independent numerical solver for K (integral equation of the welding problem, spectral accuracy, floating point, not a proof).
Every normal angle is stored as (chart centre, local offset), every s,h as (0 or pi, local part).
Keeps relative accuracy at offsets far below 1e-10. Bumps: (axis k in 0..3 for k*pi/2, offset, eta, weight); closure bump has its own chart."""
import numpy as np
PI=np.pi; GX,GW=np.polynomial.legendre.leggauss(12)
def solve(axb,off,eta,w,eh,N=600,ext=.3,free=(),dens=None,full=False):
    axb=np.asarray(axb); off=np.asarray(off,float); eta=np.asarray(eta,float); w=np.asarray(w,float)
    unit=np.array([1,1j,-1,-1j])
    m=np.sum(w*(1-eta)*unit[axb]*np.exp(1j*off))+sum(l*(1-e)*np.exp(1j*p) for p,e,l in free)
    cen=[0,PI/2,PI,3*PI/2]; B=[(k,o,e,l) for k,o,e,l in zip(axb,off,eta,w)]
    for p,e,l in list(free)+[(np.angle(-m),eh,abs(m)/(1-eh))]:
        cen.append(np.mod(p,2*PI)); B.append((len(cen)-1,0.,e,l))
    cen=np.array(cen); nc=len(cen); od=np.argsort(cen); 
    lo=np.zeros(nc); hi=np.zeros(nc)
    for i,c in enumerate(od):
        n=od[(i+1)%nc]; g=np.mod(cen[n]-cen[c],2*PI); hi[c]=g/2; lo[n]=-g/2
    def diff(c,x,k,o):          # angle of (chart c, x) minus (chart k, o)
        return x-o if c==k else (cen[c]-cen[k])+(x-o)
    def r(c,x):
        t=0.
        for k,o,e,l in B: rho=1-e; t=t+l*e*(2-e)/(e*e+4*rho*np.sin(diff(c,x,k,o)/2)**2)
        return t
    mc=[(k,o,e) for k,o,e,l in B]
    for k in range(4):
        q=[abs(o) for kk,o,e,l in B if kk==k]; mc.append((k,0.,ext*min(q) if q else ext*min(1e-2,np.sqrt(off.__abs__().min()))))
    def mon(c,x): return .5+sum(1/np.sqrt(e*e+4*np.sin(diff(c,x,k,o)/2)**2) for k,o,e in mc)
    # equidistribute
    fx=[];fc=[];
    for c in od:
        p=[np.array([lo[c],hi[c],0.]),np.linspace(lo[c],hi[c],60)]
        for k,o,e in mc:
            if k==c:
                q=e*np.sinh(np.linspace(0,np.arcsinh(PI/e),260)); p+=[o+q,o-q]
        p=np.unique(np.concatenate(p)); p=p[(p>=lo[c])&(p<=hi[c])]; fx.append(p)
    T0=0.; tabs=[]
    for c,p in zip(od,fx):
        d=np.diff(p); seg=d/2*sum(g*mon(c,p[:-1]+d/2*(1+x)) for x,g in zip(GX,GW)); T=np.concatenate([[0],np.cumsum(seg)]); tabs.append((c,p,T,T0)); T0+=T[-1]
    t=(np.arange(N)+.5)*T0/N; C=[];X=[];PT=[]
    for c,p,T,st in tabs:
        u=t[(t>=st)&(t<st+T[-1])]-st; k=np.clip(np.searchsorted(T,u,side='right')-1,0,len(p)-2); x=p[k]+(u-T[k])/(T[k+1]-T[k])*(p[k+1]-p[k])
        for _ in range(5):
            dd=x-p[k]; val=T[k]+dd/2*sum(g*mon(c,p[k]+dd/2*(1+y)) for y,g in zip(GX,GW)); x=x-(val-u)/mon(c,x)
        C.append(np.full(len(u),c)); X.append(x); PT.append(T0/(2*PI)/mon(c,x))
    C=np.concatenate(C);X=np.concatenate(X);PT=np.concatenate(PT)
    # merged breakpoints per chart, integrals of r|sin| relative to axis k0
    def ang(k0):
        def sn(c,x):
            if c<4: j=(c-k0)%4; return [np.sin(x),np.cos(x),-np.sin(x),-np.cos(x)][j]
            return np.sin(cen[c]-cen[k0]+x)
        A=[];nodeid=[];P0=[]
        for c in od:
            xs=X[C==c]; ids=np.where(C==c)[0]
            bp=np.concatenate([[lo[c]],xs,[0.,hi[c]]]); idd=np.concatenate([[-1],ids,[-10-c,-1]]); o=np.argsort(bp,kind='stable'); bp=bp[o];idd=idd[o]
            d=np.diff(bp); seg=d/2*sum(g*r(c,bp[:-1]+d/2*(1+y))*np.abs(sn(c,bp[:-1]+d/2*(1+y))) for y,g in zip(GX,GW))
            A.append(seg); nodeid.append(idd[1:])
        A=np.concatenate(A); ide=np.concatenate(nodeid); n=len(A)      # ide[i] = id of the right end of interval i
        z0=np.where(ide==-10-k0)[0][0]; z1=np.where(ide==-10-(k0+2)%4)[0][0]
        d=np.zeros(N); base=np.zeros(N); sgn=np.zeros(N); H=[]
        for sg in (1,-1):
            if sg==1: idx=np.mod(z0+1+np.arange(np.mod(z1-z0,n)),n); seg=A[idx]; ends=ide[idx]
            else:     idx=np.mod(z0-np.arange(np.mod(z0-z1,n)),n); seg=A[idx]; ends=ide[np.mod(idx-1,n)]
            I=np.cumsum(seg); J=np.concatenate([np.cumsum(seg[::-1])[::-1][1:],[0.]]); H.append(I[-1]/2); ok=ends>=0; e=ends[ok]; I=I[ok];J=J[ok]
            near=I<=J; d[e]=np.where(near,sg*2*np.arctan2(np.sqrt(I),np.sqrt(J)),-sg*2*np.arctan2(np.sqrt(J),np.sqrt(I))); base[e]=np.where(near,0,1); sgn[e]=sg
        Am=(H[0]+H[1])/2; ss=np.sin(d)*np.where(base==0,1,-1)
        S=np.array([sn(c,x) for c,x in zip(C,X)]); R=np.array([r(c,x) for c,x in zip(C,X)])
        return base,d,R*S/(Am*ss)*PT,Am,abs(H[0]-H[1])/Am
    bs,ds_,st,A_,e1=ang(0); bh,dh_,ht,B_,e2=ang(1)
    Dl=(bs-bh)*PI+(ds_-dh_); D=np.where(Dl<-1e-300,Dl+2*PI,Dl); D=np.where(D>PI*1.5,D-2*PI,D)
    I=np.eye(N,dtype=bool); dt=2*PI/N
    q=lambda b,d:((b[:,None]-b[None])*PI+(d[:,None]-d[None]))/2
    with np.errstate(all='ignore'): cs=.5/np.tan(q(bs,ds_))*st[None]; ch=.5/np.tan(q(bh,dh_))*ht[None]
    n=np.fft.fftfreq(N,1/N); n[N//2]=0; der=lambda u:np.fft.ifft(1j*n*np.fft.fft(u)).real
    M=cs-ch; M[I]=-.5*der(np.log(st/ht)); R=ch*(D[None]-D[:,None]); R[I]=-der(D)
    Am=np.zeros((N+1,N+1),complex); Am[:N,:N]=-M*dt/PI; Am[np.arange(N),np.arange(N)]+=2j; Am[:N,N]=-1j; Am[N,:N]=st*dt/(2*PI)
    x=np.linalg.solve(Am,np.append(-R.sum(1)*dt/PI-1j*D,0)); f,K=x[:N],x[N]; g=D+f-K; k=np.arange(0,9)[:,None]
    s=bs*PI+ds_; h=bh*PI+dh_
    res=max(np.abs(np.exp(-1j*k*s)@(f*st)).max(),np.abs(np.exp(1j*k*h)@(g*ht)).max())*dt/(2*PI)
    out=(K,res,np.sum(D*st)*dt/(2*PI),D.min(),PI-D.max(),max(e1,e2),abs(st.sum()*dt/(2*PI)-1)+abs(ht.sum()*dt/(2*PI)-1))
    return out+((C,X,cen,s,h,st,ht,f,D,A_,B_),) if full else out
if __name__=='__main__':
    import warnings; warnings.filterwarnings('ignore')
    for al in (1e-14,3.65e-13,3.6970650525e-13,3.75e-13,1e-12):
        for N in (1300,1700):          # x=tan(phi/2) converts (alpha,beta,gamma) to offset 2 alpha and width 2 beta, 2 gamma up to relative 1e-9
            r=solve([0,3],[-2*al,2*al],[.2*al]*2,[1,1.],2e-10,N); print('alpha=%.10e N=%d K=%.9f%+.9fi residual %.0e'%(al,N,r[0].real,r[0].imag,r[1]),flush=True)
