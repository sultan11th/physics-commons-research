#!/usr/bin/env python3
"""Checker for the jamming branch of strained hard-sphere glasses, d -> infinity (see proof.md for every statement used).
Run: python3 -I verify.py   (inside this folder, certificate.json next to it). Needs numpy and scipy.
Claims 1-4 rest on certificates and one-sided bounds. Claims 5-6 recompute numerical values with a code written separately."""
import numpy as np, math, json, os, sys, time
from scipy.special import ndtr, log_ndtr
np.seterr(all='ignore')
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
# densities printed in the claims
PHI=dict(w0=7.454,p0=7.73,p25=7.495,p20=7.565,w30=7.416,p30=7.442,w5=7.339,p5=7.346)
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
# ---------- error bound of the policy quadrature (Section 7 of proof.md)
def round_rel(d):
    """relative error of one energy: elementary functions 1e-13 each, kernel arguments 1.6e-14/sd each, used at most four times per layer"""
    return (4*len(d)+6)*1e-13+4*sum(1.6e-14/math.sqrt(q) for q in d)
def policy_error(c,A,B,expo):
    D=list(c['D'])+[0.0]; b,s=c['b'],c['s']; L=len(b); th=0.25; y=th*min(s); ths=math.exp(th*th/2); dm=min(D[l]-D[l+1] for l in range(L))
    C=math.exp(y*y/(2*D[L-1]))
    for l in range(L-1,-1,-1): C=b[l]*ths+(1+0.8*th*ths*b[l]+1e-8)*C
    C+=sum(b)*ths; tau=sum(b)*y*th; S2=D[0]+max(s)**2; n=2*math.pi*y*(A+B)/expo and int(round((A+B)*expo/(2*math.pi*y)))+1; Ez=2/(math.exp(0.99*expo)-1)
    I=c['pg']*math.exp(c['eta']+tau+S2+1); K0=32*(L+4)*C*C; K=L*K0
    strip=K*Ez*math.exp(y*y/(2*dm))*math.exp(y*y/(2*(2*c['Dr']-D[0])))*I
    R=c['pg']/2*math.exp(c['eta']); q=float(qgam(np.array([-A/2+c['eta']]),2*c['Dr']-D[0],c['gamma'])[0])+float(qerr(-A/2+c['eta']))
    left=K*R*(A*A+4)*(q*math.exp(-A/2)*2+float(ndtr(-A/2/math.sqrt(D[0]))))
    S3=S2+D[0]; right=K*R*S3*4*(1+S3)*math.exp(B+tau+S3-(B-tau)**2/(2*S3)) if B>tau+2*S3 else 1.0
    kern=K*R*math.exp(B)*(A+2)**2*2*float(ndtr(-10.0)); zeta=K*R*1e-13*8; rnd=n*1.2e-16*K0*I+round_rel([D[l]-D[l+1] for l in range(L)])*K0*I/20
    return strip+left+right+kern+zeta+rnd
def check_policy(c,verb=True):
    A,B,expo=24.0,16.0,44.0; err=policy_error(c,A,B,expo); V,S,tot,i=policy(c,A,B,0.25,expo); m=margins(c,V,S,tot,2e-5); w=min(v for _,v in m); ok=err<1e-5 and w>0 and max(S[-1],0)+2e-5<1
    D=c['D']; ok=ok and all(D[j]>D[j+1] for j in range(len(D)-1)) and D[-1]>0 and 2*c['Dr']>D[0] and all(0<=v<1 for v in c['b'])
    if verb: print('   policy pg=%g Dr=%g gamma=%g phi=%.5f layers %d: smallest margin %.2e, error bound %.1e -> %s'%(c['pg'],c['Dr'],c['gamma'],c['pg']*math.exp(c['eta']),len(D),w,err,'finite S' if ok else 'no certificate'))
    return ok
def check_wall(w,phi,h=0.0003):
    u=trial2_upper(w['pg'],w['Dr'],w['gamma'],math.log(phi/w['pg']),w['D0'],w['D1'],w['x1'],w['x2'],h); print('   wall pg=%g Dr=%g gamma=%g phi=%.4f: upper bound of H / entropic term = %.2e -> %s'%(w['pg'],w['Dr'],w['gamma'],phi,u,'S=-infinity' if u<-1e-6 else 'no certificate')); return u<-1e-6
# ---------- separate numerical code for claims 5 and 6
X=np.arange(-16.0,24.0,0.01); HX=0.01
def layer(f,d,m,ql):
    """(1/m) log E exp(m f(x+sqrt(d) Z)), trapezoid rule, sums in the log domain, left padding by the quadratic law"""
    sd=math.sqrt(d); K=int(math.ceil((8.0*sd-X[0])/HX)); st=max(1,int(sd/HX/12)); ks=np.arange(-st*int(8.0*sd/HX/st),K+1,st); left=f[0]*((X[0]-HX*np.arange(K,0,-1))/X[0])**2; F=np.concatenate([left,f,np.full(K,f[-1])]); acc=np.full(len(X),-np.inf); pos=np.zeros(len(X)); E1=np.expm1(m*F)
    for k in ks:
        acc=np.logaddexp(acc,m*F[K+k:K+k+len(X)]-0.5*(k*HX/sd)**2+math.log(st*HX/sd/math.sqrt(2*PI)))
        pos+=st*HX/sd*ph(k*HX/sd)*E1[K+k:K+k+len(X)]
    return np.where(X<0,acc,np.log1p(np.maximum(pos,-0.999)))/m           # the second form keeps full relative accuracy where f is tiny
def ftop(D,x,finite=False):
    """D0>D1>..: jamming: closed form for the innermost plateau. finite: log Phi(h/sqrt(D_k)) for the part with x=1"""
    k=len(D)
    if finite: f=log_ndtr(X/math.sqrt(D[-1])); G=D[-1]; ent=math.log(D[-1]); 
    else: f=f1(X,D[-1],x[-1]); G=1+x[-1]*D[-1]; ent=math.log(G)/x[-1]
    for l in range(k-2,-1,-1):
        d=D[l]-D[l+1]; f=layer(f,d,x[l],None); g2=G+x[l]*d; ent+=math.log(g2/G)/x[l]; G=g2
    return f,G,ent
def Sval(F,D,Dr,g,pg,eta):
    f,G,ent=F; hp=X+eta-D[0]/2; return 0.5*(ent+(2*Dr-D[0])/G)+pg/2*HX*float((np.exp(hp)*qgam(hp,2*Dr-D[0],g))@f)
def etaroot(F,D,Dr,g,pg,e0=0.29):
    a,b=e0-0.02,e0+0.02; fa,fb=Sval(F,D,Dr,g,pg,a),Sval(F,D,Dr,g,pg,b)
    for _ in range(30):
        c=b-fb*(b-a)/(fb-fa); a,fa=b,fb; b=c; fb=Sval(F,D,Dr,g,pg,b)
        if abs(b-a)<1e-13 or fb==fa: break
    return b
def main():
    T0=time.time(); C=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'certificate.json'))); P=C['policies']; W=C['walls']; ok={}
    say=lambda n,t,s: (ok.__setitem__(n,bool(t)),print('CLAIM %d: %s  %s'%(n,'PASS' if t else 'FAIL',s),flush=True))
    cp=lambda k,phi: dict(P[k],eta=math.log(phi/P[k]['pg']))
    # 1
    t=check_wall(W['g0'],PHI['w0'])&check_policy(cp('g0',PHI['p0']))
    say(1,t,'phi_g=5.5, zero strain: for %.3f <= phi <= %.3f S is finite at Dr=0.35 and -infinity at Dr=3'%(PHI['w0'],PHI['p0']))
    # 2
    t=True
    for k,phi in (('g25',PHI['p25']),('g20',PHI['p20'])): t&=check_policy(cp(k,phi))
    for c in C['covers']:
        r=no_state(5.5,c['phi'],c['gamma'],c['tab'],h=0.001); print('   phi=%g gamma=%g: H<0 for every Dr in (0,3]: %s, %d intervals, largest bound %.1e, constant trial below Dr=%.3f'%(c['phi'],c['gamma'],r[0],r[1],r[2],r[4]),flush=True); t&=r[0]
    say(2,t,'jamming strain: phi=7.49 in [0.25,0.34], phi=7.56 in [0.20,0.28], phi=7.68 in [0,0.17]')
    # 3
    Q=C['compression']; kp=kappa_check(); t=kp<KAP; gap=9.0; e=0.0; print('   rate constant: %.4f < %.2f'%(kp,KAP))
    for q in Q['steps']:
        t&=q['eta0']==e and q['policy']['eta']==q['eta1']>e and 0<q['policy']['Dr']<3; l=low(q['policy']); u=up_1(5.5,3.0,q['eta0'],*q['trial']); gap=min(gap,l[0]-u); e=q['eta1']
        print('   phi in [%.4f,%.4f]: S(Dr=%.3f) > %.4f, S(Dr=3) < %.4f, quadrature error %.0e'%(5.5*math.exp(q['eta0']),5.5*math.exp(e),q['policy']['Dr'],l[0]-1e-4,u+1e-4,l[3]),flush=True)
    l=low(Q['start']); u=up_1(5.5,0.419,0.0,0.2,0.419,1.0); print('   prepared glass, Dr=0.419: %.4f < S < %.4f'%(l[0]-1e-4,u+1e-4)); t&=gap>0.018 and 5.5*math.exp(e)>7.4549 and l[0]<u+1e-6
    say(3,t,'phi_g=5.5, zero strain: for every phi in [5.5,7.4549] the maximum of S over Dr<3 exceeds S(Dr=3) by more than 0.018')
    # 4
    t=check_wall(W['g30'],PHI['w30'])&check_policy(cp('g30',PHI['p30'])); t&=check_wall(W['pg5'],PHI['w5'])&check_policy(cp('pg5',PHI['p5']))
    say(4,t,'S finite behind an infinite wall: phi_g=5.5, strain 0.30, %.3f <= phi <= %.3f (Dr=0.72 and 2.6), phi_g=5.0, zero strain, %.3f <= phi <= %.3f (Dr=0.5 and 2.1)'%(PHI['w30'],PHI['p30'],PHI['w5'],PHI['p5']))
    # 5
    t=True; J=C['join']
    for gs,pat in (('0.4195','++++--+++++'),('0.4245','+'*11)):
        got='';mx=0
        for o in J[gs]:
            D,x=o['D'],o['x']; F=ftop(D,x); e=etaroot(F,D,o['Dr'],o['gamma'],5.5,o['eta']); mx=max(mx,abs(e-o['eta'])); d=1e-3
            s=(etaroot(F,D,o['Dr']*(1+d),o['gamma'],5.5,e)-etaroot(F,D,o['Dr']*(1-d),o['gamma'],5.5,e))/2/d; got+='+' if s>0 else '-'
        print('   gamma=%s: signs of d eta*/d Dr on 11 values of Dr in [1.01,2.75]: %s, largest difference to the stored eta %.1e'%(gs,got,mx),flush=True); t&=(got==pat and mx<2e-7)
    o=[q for q in J['0.4221'] if abs(q['Dr']-1.666)<1e-9][0]; D,x=list(o['D']),list(o['x']); e0=etaroot(ftop(D,x),D,o['Dr'],o['gamma'],5.5,o['eta']); r=0
    for v in (D,x):
        for i in range(4):
            z=v[i]; v[i]=z*1.002; a=etaroot(ftop(D,x),D,o['Dr'],o['gamma'],5.5,e0); v[i]=z*0.998; b=etaroot(ftop(D,x),D,o['Dr'],o['gamma'],5.5,e0); v[i]=z; r=max(r,abs(a-b)/0.004); t&=(a>e0-1e-10 and b>e0-1e-10)
    ph=5.5*math.exp(e0); print('   gamma=0.4221, Dr=1.666: phi=%.5f, largest derivative of eta* in the 8 plateau parameters %.1e'%(ph,r)); t&=(7.3586<ph<7.3590 and r<1e-6)
    say(5,t,'numerical, four-step solution: local maximum of eta* present at strain 0.4195 and absent at 0.4245, inflection at Dr=1.666, phi=7.3588')
    # 6
    t=True; pr=[]
    for y in C['yield1']:
        D,x,Dr,g,eta=y['D'],y['x'],y['Dr'],y['gamma'],math.log(y['phi']/5.5)
        S=lambda D,x,Dr,eta=eta: Sval(ftop(D,x,True),D,Dr,g,5.5,eta)
        v0=[D[0],D[1],x[0]]; u=lambda v,Dr: S([v[0],v[1]],[v[2]],Dr)
        def slope(DrN,v):                                 # re-minimise the three parameters by Newton steps, then d S/d log Dr
            for it in range(4):
                n=3; h=2e-3; E=np.eye(n)*h; w=lambda e: u([v[i]*math.exp(e[i]) for i in range(n)],DrN); z=w(np.zeros(n)); gr=np.array([(w(E[i])-w(-E[i]))/2/h for i in range(n)]); H=np.zeros((n,n))
                for i in range(n):
                    for j in range(i+1): H[i,j]=H[j,i]=(w(E[i]+E[j])-w(E[i]-E[j])-w(E[j]-E[i])+w(-E[i]-E[j]))/4/h/h
                st=-np.linalg.solve(H,gr); v=[v[i]*math.exp(st[i]) for i in range(n)]
                if np.abs(st).max()<1e-6: break
            d=1e-3; return (u(v,DrN*(1+d))-u(v,DrN*(1-d)))/2/d,v
        s0,v=slope(Dr,v0); sp,_=slope(Dr*math.exp(0.06),v); sm,_=slope(Dr*math.exp(-0.06),v); d=1e-4; F=ftop([v[0],v[1]],[v[2]],True); p=-(Sval(F,[v[0],v[1]],Dr,g,5.5,eta+d)-Sval(F,[v[0],v[1]],Dr,g,5.5,eta-d))/2/d
        cur=(sp-2*s0+sm)/0.06**2; sl=(sp-sm)/0.12; print('   one-step, phi=%.2f, strain %.5f: dS/dlnDr=%.1e, its slope %.1e, its curvature %.2f, pressure %.2f'%(y['phi'],g,s0,sl,cur,p),flush=True); pr.append(p*(C['join1_phi']-y['phi'])); t&=(abs(s0)<2e-3*abs(cur) and abs(sl)<3e-2*abs(cur) and abs(p-y['p'])<0.01*y['p'])
    print('   pressure times (7.40019-phi):',['%.2f'%q for q in pr]); t&=all(7<q<9.5 for q in pr)
    say(6,t,'numerical, one-step solution: yielding points at phi=7.30 and 7.35, reduced pressure grows like 1/(phi_c-phi)')
    # negative controls
    print('NEGATIVE CONTROLS (each must fail)'); n1=check_policy(cp('g0',7.80)); n2=check_wall(W['g0'],7.44); c=C['covers'][0]; n3=no_state(5.5,c['phi'],0.24,c['tab'],h=0.001)[0]; print('   cover of (0,3] at phi=7.49, strain 0.24:','found' if n3 else 'not found')
    q=C['compression']['steps']; n4=low(q[3]['policy'])[0]>up_1(5.5,3.0,q[1]['eta0'],*q[1]['trial']); print('   compression step from phi=%.3f to %.3f in one piece:'%(5.5*math.exp(q[1]['eta0']),5.5*math.exp(q[3]['eta1'])),'certified' if n4 else 'not certified')
    neg=not(n1 or n2 or n3 or n4); print('NEGATIVE CONTROLS:','all fail as they must' if neg else 'ERROR'); good=all(ok.values()) and neg; print('ALL CLAIMS PASS' if good else 'SOME CLAIM FAILED','(%.0f s)'%(time.time()-T0)); sys.exit(0 if good else 1)
if __name__=='__main__': main()
