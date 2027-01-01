# part of verify.py (needs the functions of cert.py): bounds of S at finite pressure
# ---------- finite-pressure bounds at zero strain (Section 9 of proof.md)
KAP=0.17
def rpos(z):
    """r=z+lam(z) for z<=-5 by the continued fraction 1/(t+2/(t+3/(t+...))), t=-z, no cancellation"""
    t=np.maximum(-z,5.0); c=t.copy()
    for k in range(60,1,-1): c=t+k/c
    return 1/c
def lrj(z):
    """lam=Phi'/Phi, r=z+lam and j=-2 log Phi-lam^2. For z<-5: lam=t+r, j=log(2 pi)+2 log lam-r (lam+t)"""
    z=np.asarray(z,float); L=log_ndtr(z); l0=np.exp(-0.5*z*z-0.5*math.log(2*PI)-L); t=-z; rn=rpos(z); far=z<-5; l=np.where(far,t+rn,l0); r=np.where(far,rn,z+l0)
    return l,r,np.where(far,math.log(2*PI)+2*np.log(l)-r*(l+t),-2*L-l0*l0)
def lam(z): return lrj(z)[0]
def kappa_check(h=1e-5):
    """max over [-10,4] of K'^2/K-2K(1-K), plus the Lipschitz allowance. Must be < KAP"""
    z=np.arange(-10,4+h,h); l,r,_=lrj(z); K=l*r; Kp=l-K*(r+l); return float((Kp*Kp/K-2*K*(1-K)).max())+7800*h/2
def inner(rho,x,h,de,K,al,dt=0.02):
    """upper bound of e(D)=M[K(X_D/sqrt D)^2] for all D in (0,de), X conditioned to end above 0"""
    sq=math.sqrt(de); cut=x<-30*sq; lost=float(rho[cut].sum())+al; mk=float(rho@K)+al; best=float(rho@K**2)+al+KAP*mk*dt; tau=0.0; g=np.where(cut,0.0,rho*np.exp(-np.maximum(log_ndtr(x/sq),-480.0))); n=len(x)
    while mk>=min(best,1.0):
        tau+=dt; D=de*math.exp(-tau); sd=math.sqrt(de-D); k=int(math.ceil(10*sd/h)); M=int(math.ceil(math.exp(tau/2))); e1=e2=lost
        if tau>5: return 9.0,tau
        for j in range(M):
            s=j*h/M; r=np.convolve(g,h/M/sd*ph((h*np.arange(-k,k+1)+s)/sd)); z=(x[0]+s+h*np.arange(-k,n+k))/math.sqrt(D); l,rr,_=lrj(z); Kz=l*rr; r=r*ndtr(z); e1+=float(r@Kz); e2+=float(r@Kz**2)
        mk=e1; best=max(best,e2+KAP*mk*dt)
    return best,tau
def low(c,al=5e-5,A=24.0,B=14.0,expo=36.0):
    """lower bound of s(Dr,eta,0) from a discrete policy above delta=D[-1] and the conditioned policy below"""
    pg,Dr,eta,D,b,s=c['pg'],c['Dr'],c['eta'],c['D'],c['b'],c['s']; L=len(D); de=D[-1]; sq=math.sqrt(de); th=0.25; act=[q for q,v in zip(s,b) if v>0]; y=th*min([sq]+act); h=2*PI*y/expo; n=int(round((A+B)/h))+1; x=-A+h*np.arange(n); z=x/sq; la,rz,jz=lrj(z); K=la*rz
    m=[None]*L; mp=[None]*L; Vx=[None]*L; zz=[None]*L; m[L-1]=-sq*la; mp[L-1]=K; U=m[L-1]**2
    def ker(l): sd=math.sqrt(D[l]-D[l+1]); j0=np.rint((zz[l]+A)/h).astype(int); return sd,int(math.ceil(10*sd/h)),j0,x[0]+j0*h-zz[l]
    for l in range(L-2,-1,-1):
        be=b[l]*w_(x,s[l]); bp=-b[l]*ndtr(-x/s[l]); zz[l]=x+be; sd,k0,j0,f0=ker(l); cols=[m[l+1],m[l+1]**2,mp[l+1],U]; out=[np.zeros(n) for _ in cols]
        for k in range(-k0,k0+1):
            i=j0+k; g=(i>=0)&(i<n); w=np.where(g,h/sd*ph((f0+k*h)/sd),0.0); i=np.clip(i,0,n-1)
            for o,q in zip(out,cols): o+=w*q[i]
        e1,e2,ep,eq=out; m[l]=e1-be; mp[l]=ep*(1+bp)-bp; Vx[l]=e2-e1*e1; U=eq-2*be*e1+be*be
    a=2*Dr-D[0]; hp=x+eta-D[0]/2; rho=h*pg/2*np.exp(hp)*ndtr((hp+a/2)/math.sqrt(a)); tot=float(rho@U); V=[]; S=[]
    for l in range(L):
        S.append(float(rho@mp[l]**2))
        if l==L-1: break
        V.append(float(rho@Vx[l])); sd,k0,j0,f0=ker(l); new=np.zeros(n)
        for k in range(-k0,k0+1):
            i=j0+k; g=(i>=0)&(i<n); new+=np.bincount(i[g],weights=(rho*h/sd*ph((f0+k*h)/sd))[g],minlength=n)
        rho=new
    J=float(rho@jz)+al; eb,tau=inner(rho,x,h,de,K,al)
    T=0.0; X=[de]; P=[0.0]                              # lower bound of Psi(t)-Psi(delta), piecewise linear
    for lo,hi,v,sl in [(D[l+1],D[l],V[l]+al,S[l+1]+al) for l in range(L-2,-1,-1)]+[(D[0],2*Dr,tot-sum(V)+al,S[0]+al)]:
        v=min(max(v,0.0),sl*(hi-lo)); cc=lo+v/sl; X+=[cc]; P+=[cc-de-T-v]; T+=v
        if hi>cc: X+=[hi]; P+=[hi-de-T]
    g=np.unique(np.r_[np.exp(np.linspace(math.log(de),math.log(2*Dr),4001)),X]); g=g[(g>=de)&(g<=2*Dr)]; Y=np.interp(g,X,P); end=2*Dr-de-tot-al; Ph=np.minimum(np.minimum.accumulate(Y[::-1])[::-1],end)
    q=max(-float(Ph[0]),0.0)/de; r=q/(1-eb) if eb<1 else (0.0 if q==0 and eb<=1 else 2.0)
    val=-math.inf if r>=1 else 0.5*(math.log(de)-J+(1-eb)*math.log(1-r)+float((np.diff(Ph)/g[1:]).sum()))
    # error bound of all quadratures (Lemma 15)
    ths=math.exp(th*th/2); dm=min([D[l]-D[l+1] for l in range(L-1)]+[0.0198*de]); C=5.4
    for l in range(L-2,-1,-1): C=b[l]*ths+(1+0.8*th*ths*b[l]+1e-8)*C
    C+=sum(b)*ths; t_=sum(b)*y*th; S2=D[0]+max([2*de]+[q*q for q in act]); KK=32*(L+4)*C*C; I=pg*math.exp(eta+t_+S2+1); R=pg/2*math.exp(eta); S3=S2+D[0]
    err=L*KK*(2/(math.exp(0.99*expo)-1)*math.exp(y*y/2*(1/dm+1/a))*I*2+R*(A*A+4)*(float(ndtr((-A/2+eta+a/2)/math.sqrt(a)))*math.exp(-A/2)*2+float(ndtr(-A/2/math.sqrt(D[0]))))+R*math.exp(B)*(A+2)**2*2*float(ndtr(-10.0))+(R*S3*4*(1+S3)*math.exp(B+t_+S3-(B-t_)**2/(2*S3)) if B>t_+2*S3 else 1.0))+n*1.2e-16*KK*I+round_rel([D[l]-D[l+1] for l in range(L-1)]+[0.0198*de])*KK*I/20
    ok=err<al and all(D[j]>D[j+1] for j in range(L-1)) and de>0 and a>y*y and all(0<=v<1 for v in b)
    return val if ok else -math.inf,eb,q,err,tau,n
def up_1(pg,Dr,eta,ep,D0,x1,h=0.002,A=12.0):
    """upper bound of S at the trial x=1 on (0,ep), x1 on (ep,D0), 0 above"""
    assert 0<ep<D0<2*Dr and 0<x1<=1
    B=D0+5.5*math.sqrt(D0)+0.5; sd=math.sqrt(D0-ep); K=int(math.ceil(9*sd/h)); n=int(round((A+B)/h)); x=-A+h*np.arange(-K,n+K+2); x0=-A+h*np.arange(n+1); f=np.log1p(-cell_deficit(-np.expm1(x1*log_ndtr(x/math.sqrt(ep))),n,K,h,sd))/x1
    G0=ep+x1*(D0-ep); a=2*Dr-D0; hp=x0+eta-D0/2
    w=np.exp(hp[:-1])*ndtr((hp[:-1]+a/2)/math.sqrt(a)); return 0.5*(math.log(ep)+math.log(G0/ep)/x1+a/G0)+pg/2*h*float(w@f[1:])+RND
