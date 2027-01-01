# finite-pressure bounds at zero strain: lower bound of s by a policy, upper bound of s by a trial
import sys,os,math; import numpy as np; np.seterr(all='ignore'); from scipy.special import ndtr,log_ndtr
PI=math.pi
def ph(u): return np.exp(-0.5*u*u)/math.sqrt(2*PI)
def w_(x,s): return s*ph(x/s)-x*ndtr(-x/s)
def lam(z): return np.exp(-0.5*z*z-0.5*math.log(2*PI)-log_ndtr(z))
KAP=0.2
EX=0.0
def inner(rho,x,h,de,K,la,al,dt=0.15,rig=False):
    """upper bound of e(D)=M[K(X_D/sqrt D)^2] on (0,delta), X conditioned to end above 0"""
    sq=math.sqrt(de); mk=float(rho@K)+al; best=float(rho@K**2)+al+(KAP*mk*dt if rig else 0); tau=0.0; g=rho*np.exp(np.minimum(-log_ndtr(x/sq),600.0)); n=len(x)
    while mk>=min(best,1.0) and tau<6:
        tau+=dt; D=de*math.exp(-tau); sd=math.sqrt(de-D); k=int(math.ceil(10*sd/h)); kk=h*np.arange(-k,k+1); r=np.convolve(g,h/sd*ph(kk/sd),'same' if 2*k+1<=n else 'full')
        if len(r)>n: r=r[(len(r)-n)//2:][:n]
        z=x/math.sqrt(D); l=lam(z); Kz=l*(z+l); r=r*ndtr(z); mk=float(r@Kz)+al; best=max(best,float(r@Kz**2)+al+(KAP*mk*dt if rig else 0))
    return max(best,min(mk,best))
def low(pg,Dr,eta,D,b,s,A=24.,B=14.,h=None,al=0.0,detail=False):
    """D_0>..>D_{L-1}=delta, layers l<L-1 have drift b_l w_{s_l}"""
    L=len(D); de=D[-1]; sq=math.sqrt(de); h=h or min([0.25*min([sq]+[q for q,c in zip(s,b) if c>0])*2*PI/36]); n=int(round((A+B)/h))+1; x=-A+h*np.arange(n); z=x/sq; la=lam(z); K=la*(z+la)
    m=[None]*L; mp=[None]*L; Vx=[None]*L; zz=[None]*L; m[L-1]=-sq*la; mp[L-1]=K; U=m[L-1]**2
    def ker(l):
        sd=math.sqrt(D[l]-D[l+1]); k=int(math.ceil(10*sd/h)); j0=np.rint((zz[l]+A)/h).astype(int); return sd,k,j0,x[0]+j0*h-zz[l]
    for l in range(L-2,-1,-1):
        be=b[l]*w_(x,s[l]); bp=-b[l]*ndtr(-x/s[l]); zz[l]=x+be; sd,k0,j0,f0=ker(l); cols=[m[l+1],m[l+1]**2,mp[l+1],U]; out=[np.zeros(n) for _ in cols]
        for k in range(-k0,k0+1):
            i=j0+k; g=(i>=0)&(i<n); w=np.where(g,h/sd*ph((f0+k*h)/sd),0.); i=np.clip(i,0,n-1)
            for o,q in zip(out,cols): o+=w*q[i]
        e1,e2,ep,eq=out; m[l]=e1-be; mp[l]=-bp+(1+bp)*ep if False else bp*-1*0+(ep*(1+bp)-bp*1.0); Vx[l]=e2-e1*e1; U=eq-2*be*e1+be*be
    hp=x+eta-D[0]/2; rho=h*pg/2*np.exp(hp)*ndtr((hp+(2*Dr-D[0])/2)/math.sqrt(2*Dr-D[0])); tot=float(rho@U); V=[];S=[]
    for l in range(L):
        S.append(float(rho@mp[l]**2))
        if l==L-1: break
        V.append(float(rho@Vx[l])); sd,k0,j0,f0=ker(l); new=np.zeros(n)
        for k in range(-k0,k0+1):
            i=j0+k; g=(i>=0)&(i<n); new+=np.bincount(i[g],weights=(rho*h/sd*ph((f0+k*h)/sd))[g],minlength=n)
        rho=new
    J=float(rho@(-2*log_ndtr(z)-la*la))+al; eb=inner(rho,x,h,de,K,la,al)+EX
    # energy above delta: upper bound of int_delta^t e on every layer, then running infimum of Psi
    t=[de];E=[0.0]; T=0.0; lev=list(D)+[]; V2=V+[]; nodes=[(de,0.0)]
    seq=[(D[l+1],D[l],V[l]+al,S[l+1]+al) for l in range(L-2,-1,-1)]; top=tot-sum(V)-float(rho@(m[L-1]**2))*0
    # energy of N at level D_0 is tot minus what is spent below; tot here is E m_0^2 chain at level delta
    seq.append((D[0],2*Dr,top+al,S[0]+al))
    for lo,hi,v,sl in seq:
        v=max(v,0.0); c=min(lo+v/sl,hi) if sl>0 else hi
        nodes.append((c,c-de-T-v if c<hi else c-de-T-sl*(c-lo))); T+=v; nodes.append((hi,hi-de-T))
    # fine grid
    X=np.array([p[0] for p in nodes]); P=np.array([p[1] for p in nodes]); g=np.unique(np.r_[np.exp(np.linspace(math.log(de),math.log(2*Dr),4001)),X]); g=g[(g>=de)&(g<=2*Dr)]; Y=np.interp(g,X,P); Y[-1]=min(Y[-1],2*Dr-de-T); Ph=np.minimum.accumulate(Y[::-1])[::-1]
    q=max(-Ph[0],0.0)/de; r=q/(1-eb) if eb<1 else 2.0
    if r>=1: val=-99.0
    else: val=0.5*(math.log(de)-J+(1-eb)*math.log(1-r)+float((np.diff(Ph)/g[1:]).sum()))
    return (val,dict(J=J,eb=eb,V=V,S=S,tot=tot,q=q,n=n,Phi=Ph[-1])) if detail else val
def up_rs(pg,Dr,eta,D0,h=.002,A=14.):
    B=D0+6*math.sqrt(D0)+1; n=int((A+B)/h); x=-A+h*np.arange(n+1); hp=x+eta-D0/2; a=2*Dr-D0; w=np.exp(hp[:-1])*ndtr((hp[:-1]+a/2)/math.sqrt(a))
    return 0.5*(math.log(D0)+a/D0)+pg/2*h*float(w@log_ndtr(x[1:]/math.sqrt(D0)))
def up_1(pg,Dr,eta,ep,D0,x1,h=.002,A=12.):
    """upper bound of S at the trial x=1 on (0,ep), x1 on (ep,D0), 0 above"""
    B=D0+5.5*math.sqrt(D0)+.5; sd=math.sqrt(D0-ep); K=int(math.ceil(9*sd/h)); n=int(round((A+B)/h)); x=-A+h*np.arange(-K,n+1+K+1); g=np.exp(x1*log_ndtr(x/math.sqrt(ep))); k=np.arange(-K,K); p=ndtr((k+1)*h/sd)-ndtr(k*h/sd); tail=ndtr(-K*h/sd)
    E=np.convolve(g,p[::-1],'valid')[1:][:n+1]; f=np.minimum(np.log(E+tail*(1+g[:n+1]))/x1,0.); x0=-A+h*np.arange(n+1); G0=ep+x1*(D0-ep); a=2*Dr-D0; hp=x0+eta-D0/2
    w=np.exp(hp[:-1])*ndtr((hp[:-1]+a/2)/math.sqrt(a)); return .5*(math.log(ep)+math.log(G0/ep)/x1+a/G0)+pg/2*h*float(w@f[1:])
if __name__=='__main__':
    # optimise a policy: parameters log D ratios, drifts
    from scipy.optimize import minimize
    eta=float(sys.argv[1]); L=int(sys.argv[2]); pg=5.5; best=None; rng=np.random.default_rng(1)
    def un(p):
        Dr=math.exp(p[0]); r=1/(1+np.exp(-p[1:L+1])); D=2*Dr*np.cumprod(r); b=np.r_[1/(1+np.exp(-p[L+1:2*L]))]; s=np.exp(p[2*L:3*L-1]); return Dr,D,b,s
    def F(p):
        try:
            Dr,D,b,s=un(p)
            if D[0]>1.8*Dr or min(-np.diff(np.r_[2*Dr,D]))<.08*D[-1] or D[-1]<1e-3 or min(s)<.03 or max(s)>6 or Dr>2: return 9.
            v,d=low(pg,Dr,eta,D,b,s,h=max(.25*min(math.sqrt(D[-1]),min(s))*2*PI/20,.004),A=16.,B=9.,detail=True); return -v if v>-90 else 5+d['q']/max(1-d['eb'],.01)*.01+max(d['eb'],0)
        except Exception: return 9.
    import time; t0=time.time(); dl0=float(sys.argv[3]) if len(sys.argv)>3 else .15
    TL=float(sys.argv[4]) if len(sys.argv)>4 else 60; rng=np.random.default_rng(int(sys.argv[5]) if len(sys.argv)>5 else 1)
    EX=0.012; warm=None
    if len(sys.argv)>7:
        import json; c=json.load(open(sys.argv[7])); D=np.array(c['D']); r=np.r_[D[0]/2/c['Dr'],D[1:]/D[:-1]]; bb=np.clip(c['b'],.003,.97); warm=np.r_[math.log(c['Dr']),np.log(r/(1-r)),np.log(bb/(1-bb)),np.log(c['s'])]
    while time.time()-t0<TL:
        de=dl0*math.exp(rng.normal()*.4); D=np.exp(np.linspace(math.log(.58),math.log(de),L)) ; Dr=.35; r=np.r_[D[0]/2/Dr,D[1:]/D[:-1]]; p=np.r_[math.log(Dr),np.log(r/(1-r)),rng.normal(size=L-1)-2.5,np.log(np.sqrt(D[:-1]))+.3*rng.normal(size=L-1)]
        if warm is not None: p=warm*(1+.02*rng.normal(size=len(warm))); p[1]=min(p[1],2.)
        for _ in range(6):
            if time.time()-t0>TL: break
            o=minimize(F,p,method='Nelder-Mead',options=dict(maxfev=400,xatol=1e-3,fatol=1e-5,adaptive=True)); p=o.x
            if best is None or o.fun<best[0]: best=(o.fun,p)
        pass
    Dr,D,b,s=un(best[1]); v,d=low(pg,Dr,eta,D,b,s,detail=True); print('eta',eta,'L',L,'low %.4f'%v,'Dr %.3f'%Dr,'D',np.round(D,4),'b',np.round(b,3),'s',np.round(s,3),'eb %.3f q %.4f J %.3f'%(d['eb'],d['q'],d['J']),'S',np.round(d['S'],3)); import json; json.dump(dict(eta=eta,Dr=float(Dr),D=[float(q) for q in D],b=[float(q) for q in b],s=[float(q) for q in s],low=v),open(sys.argv[6],'w'))
