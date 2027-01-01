import numpy as np, math
from scipy.special import ndtr
PI=math.pi
def ph(u): return np.exp(-0.5*u*u)/math.sqrt(2*PI)
def w_(x,s): return s*ph(x/s)-x*ndtr(-x/s)          # E (x+s Z)_-
def qgam(hp,a,g,nz=221,Z=9.0):
    """E_zeta Phi((hp+v/2)/sqrt v), v=a+g^2 zeta^2, trapezoid rule in zeta"""
    if g==0: return ndtr((hp+a/2)/math.sqrt(a))
    if a<=0.19*g*g: raise ValueError('strip too narrow')
    z=np.linspace(-Z,Z,nz); dz=z[1]-z[0]; r=np.zeros_like(hp)
    for t in z: v=a+g*g*t*t; r+=dz*ph(t)*ndtr((hp+v/2)/math.sqrt(v))
    return r
def qerr(hp): return 1e-13*(1+0.5*np.exp(np.abs(hp)/2))      # error bound of qgam (Lemma 12 of proof.md)
def policy(c,A=14.0,B=8.0,th=0.25,expo=28.0):
    """energies of the discrete policy, returns slacks and the a-priori error bound"""
    pg,Dr,g,eta=c['pg'],c['Dr'],c['gamma'],c['eta']; D=list(c['D'])+[0.0]; b,s=c['b'],c['s']; L=len(b)
    y=th*min(s); h=2*PI*y/expo; n=int(round((A+B)/h))+1; x=-A+h*np.arange(n)
    m=[None]*L; mp=[None]*L; Vx=[None]*L; zz=[None]*L; U=None
    def conv(l,cols):                                 # sum_j h phi_d(x_j-z_i) col_j
        d=D[l]-D[l+1]; sd=math.sqrt(d); z=zz[l]; K=int(math.ceil(10.0*sd/h)); j0=np.rint((z+A)/h).astype(int)
        out=[np.zeros(n) for _ in cols]; pad=[np.pad(q,(K+1,K+1)) for q in cols]; f0=(x[0]+j0*h)-z
        ok=(j0>=-K)&(j0<=n-1+K); jj=np.clip(j0,-1,n)
        for k in range(-K,K+1):
            i=j0+k; good=(i>=0)&(i<n); w=np.where(good,h/sd*ph((f0+k*h)/sd),0.0); i=np.clip(i,0,n-1)
            for o,q in zip(out,cols): o+=w*q[i]
        return out
    for l in range(L-1,-1,-1):
        be=b[l]*w_(x,s[l]); bp=-b[l]*ndtr(-x/s[l]); z=x+be; zz[l]=z
        if l==L-1:
            sd=math.sqrt(D[l]); t=z/sd; e1=z*ndtr(-t)-sd*ph(t); e2=(z*z+D[l])*ndtr(-t)-z*sd*ph(t); ep=ndtr(-t); eq=e2
        else: e1,e2,ep,eq=conv(l,[m[l+1],m[l+1]**2,mp[l+1],U])
        m[l]=e1-be; mp[l]=-bp+(1+bp)*ep; Vx[l]=e2-e1*e1; U=eq-2*be*e1+be*be
    hp=x+eta-D[0]/2; a=2*Dr-D[0]; rho=h*pg/2*np.exp(hp)*qgam(hp,a,g); tot=float(rho@U); V=[];S=[]
    for l in range(L):
        V.append(float(rho@Vx[l])); S.append(float(rho@mp[l]**2))
        if l==L-1: S.append(float(rho@ndtr(-zz[l]/math.sqrt(D[l])))); break
        d=D[l]-D[l+1]; sd=math.sqrt(d); K=int(math.ceil(10.0*sd/h)); j0=np.rint((zz[l]+A)/h).astype(int); f0=(x[0]+j0*h)-zz[l]; new=np.zeros(n)
        for k in range(-K,K+1):
            i=j0+k; good=(i>=0)&(i<n); new+=np.bincount(i[good],weights=(rho*h/sd*ph((f0+k*h)/sd))[good],minlength=n)
        rho=new
    return V,S,tot,dict(h=h,n=n,y=y)
def margins(c,V,S,tot,al):
    """every entry must be > 0. T_l is the energy spent below level D_{l+1}"""
    D=list(c['D'])+[0.0]; L=len(V); out=[]; T=0.0
    for l in range(L-1,-1,-1):
        s=max(S[l+1]+al,1.0); out.append(('layer %d'%l,D[l+1]-T+V[l]/s-V[l]-al if l<L-1 or s>1 else 1-(S[L]+al))); T+=V[l]
    top=tot-T; s=max(S[0]+al,1.0); out.append(('top',D[0]-T+top/s-top-al)); out.append(('end',2*c['Dr']-tot-al)); return out
from scipy.special import log_ndtr
def f1(x,D0,x1):                                      # one-step solution (1/x1) log E exp(-x1 (x+sqrt(D0) Z)_-^2/2), increasing and <=0
    g=1+x1*D0; z=x/math.sqrt(D0); a=log_ndtr(z); b=-x1*x*x/(2*g)-0.5*math.log(g)+log_ndtr(-z/math.sqrt(g)); return np.minimum(np.logaddexp(a,b)/x1,0.0)
RND=1e-7                                              # allowance for rounding in every one-sided sum (Section 8 of proof.md)
def cell_deficit(u,n,K,h,sd):
    """lower bound of E[u(x+sd Z)] for a decreasing u>=0 on a grid: Gaussian cell masses times the value at the right end, plus the left tail. All terms are >=0"""
    a=h/sd*np.arange(0,K+1); q=ndtr(-a); half=q[:-1]-q[1:]; p=np.r_[half[::-1],half]      # masses of the cells -K..K-1, computed in the tail for both signs
    return np.convolve(u,p[::-1],'valid')[1:][:n+1]+q[-1]*u[:n+1]
def trial_upper(pg,DrR,DrL,g,eta,D0,x1,h=0.002,A=12.0):
    """upper bound, divided by the positive entropic term, of H at the one-step trial for every Dr in [DrL,DrR]"""
    B=D0+5.5*math.sqrt(D0)+0.5; gg=1+x1*D0; T=0.5*(math.log(gg)/x1+(2*DrR-D0)/gg); n=int(round((A+B)/h)); x=-A+h*np.arange(n+1); hp=x+eta-D0/2
    w=np.exp(hp[:-1])*np.maximum(qgam(hp[:-1],2*DrL-D0,g)-qerr(hp[:-1]),0.0); return 1-pg/2*h*float(w@(-f1(x[1:],D0,x1)))/T+RND
def small_dr(pg,g,eta,h=0.002,A=12.0):
    """Dr below this number has H<0 (constant trial x=0, strain g>0)"""
    n=int(round(A/h)); x=-A+h*np.arange(n+1); hp=x+eta; v=hp[:-1]; z=np.arange(0.05,9,0.1); q=np.zeros(n)
    for t in z: s=g*(t-0.05) if t>0.05 else 0.0; q+=0.1*ph(t+0.05)*np.where(v<0,ndtr((v+s*s/2)/max(s,1e-300)),0.0)*2
    return pg/4*h*float((np.exp(v)*q)@(x[1:]**2))-RND
def no_state(pg,phi,g,tab,top=3.0,h=0.002,ql=1.05):
    """cover (0,top] : returns (ok, number of intervals, worst bound)"""
    eta=math.log(phi/pg); R0=small_dr(pg,g,eta); R=top; st=0.01; n=0; worst=-9.0; lt=np.array([math.log(t[0]) for t in tab]); d=np.array([t[1]/t[0] for t in tab]); xx=np.array([math.log(t[2]) for t in tab])
    while R>R0 and n<4000:
        st=min(st*1.6,0.04)
        while True:
            L=R*(1-st); l=math.log(L); D0=float(np.interp(l,lt,d))*L; x1=math.exp(float(np.interp(l,lt,xx))); u=trial_upper(pg,R,L,g,eta,D0,x1,h)
            if u<-1e-6: break
            st/=2
            if st<2e-4: return False,n,u,R,R0
        worst=max(worst,u); R=L; n+=1
    return R<=R0,n,worst,R,R0
def trial2_upper(pg,Dr,g,eta,D0,D1,x1,x2,h=0.001,A=12.0,hz=9.0):
    """two-step trial: f0(x)=(1/x1) log E exp(x1 f1(x+sqrt(D0-D1) Z)), inner average by an upper sum"""
    d=D0-D1; sd=math.sqrt(d); K=int(math.ceil(hz*sd/h)); B=D0+5.5*math.sqrt(D0)+0.5; n=int(round((A+B)/h)); x=-A+h*np.arange(-K,n+K+2)
    x0=-A+h*np.arange(n+1); f0=np.log1p(-cell_deficit(-np.expm1(x1*f1(x,D1,x2)),n,K,h,sd))/x1     # 1-E is summed, so small values keep their digits
    G1=1+x2*D1; G0=G1+x1*d; T=0.5*(math.log(G1)/x2+math.log(G0/G1)/x1+(2*Dr-D0)/G0); hp=x0+eta-D0/2
    w=np.exp(hp[:-1])*np.maximum(qgam(hp[:-1],2*Dr-D0,g)-qerr(hp[:-1]),0.0); return 1-pg/2*h*float(w@(-f0[1:]))/T+RND
