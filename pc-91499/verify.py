#!/usr/bin/env python3
"""Checker for "the regular Halbach coefficient is optimal unless sectors hide phase in thin pieces".
Run: python3 -I verify.py   (needs numpy and mpmath, one core, under one minute)
Claim 3 is a computer proof in outward rounded interval arithmetic. Claims 1, 2, 4 and 5 rest on proof.md.
For them the program only tests the statements on random and extreme instances, and the PASS lines say so."""
import sys
try:
    import mpmath as mp, numpy
except ImportError as e:
    sys.exit('verify.py needs a Python 3 with numpy and mpmath (%s). Tested with Python 3.12.9, numpy 2.3.4, mpmath 1.4.1.'%e)
# ---------- interval arithmetic and the certificate of Lemma 5.1 ----------
import numpy as np, sys, time
np.seterr(all='ignore')
INF=np.inf
def dn(a): return np.nextafter(a,-INF)
def up(a): return np.nextafter(a,INF)
class I:
    __slots__=('lo','hi'); __array_ufunc__=None
    def __init__(s,lo,hi=None): s.lo=np.asarray(lo,float); s.hi=s.lo if hi is None else np.asarray(hi,float)
    def __add__(a,b): b=J(b); return I(dn(a.lo+b.lo),up(a.hi+b.hi))
    __radd__=__add__
    def __neg__(a): return I(-a.hi,-a.lo)
    def __sub__(a,b): b=J(b); return I(dn(a.lo-b.hi),up(a.hi-b.lo))
    def __rsub__(a,b): return J(b)-a
    def __mul__(a,b):
        b=J(b); p=np.stack(np.broadcast_arrays(a.lo*b.lo,a.lo*b.hi,a.hi*b.lo,a.hi*b.hi)); p=np.where(np.isnan(p),0,p); return I(dn(p.min(0)),up(p.max(0)))
    __rmul__=__mul__
    def inv(a): # requires 0 not inside, otherwise the whole line
        bad=(a.lo<=0)&(a.hi>=0); return I(np.where(bad,-INF,dn(1/np.where(bad,1,a.hi))),np.where(bad,INF,up(1/np.where(bad,1,a.lo))))
    def __truediv__(a,b): return a*J(b).inv()
    def __rtruediv__(a,b): return J(b)*a.inv()
    def sq(a):
        l=np.where((a.lo<=0)&(a.hi>=0),0,np.minimum(a.lo**2,a.hi**2)); return I(np.maximum(dn(l),0),up(np.maximum(a.lo**2,a.hi**2)))
    def mag(a): return np.maximum(np.abs(a.lo),np.abs(a.hi))
def J(b): return b if isinstance(b,I) else I(b)
E1=2.0**-50
def _w(f,a):
    l=f(a.lo); h=f(a.hi); return I(dn(l-np.abs(l)*E1-1e-300),up(h+np.abs(h)*E1+1e-300))
def iexp(a): r=_w(np.exp,a); return I(np.maximum(r.lo,0),r.hi)
def ilog(a): # a may contain 0 from above: lower end -inf
    p=I(np.maximum(a.lo,0),np.maximum(a.hi,0)); r=_w(np.log,p); return I(np.where(p.lo<=0,-INF,r.lo),np.where(p.hi<=0,-INF,r.hi))
def iatan(a): return _w(np.arctan,a)
def pt(x): return I(x)
e1=iexp(pt(1.0)); L=-ilog(1-1/e1); c=L/(L+1/(e1-1))
KAP=['0.02','0.08','0.25','0.5','0.8','1.2','1.8','2.6','3.8','5.5','8','11','15']
DD=['0.0206','0.0617','0.0489','0.029','0.0264','0.0258','0.0292','0.0263','0.0204','0.0187','0.0172','0.0051']
def dec(s): v=float(s); return I(dn(v),up(v))
K=[dec(k) for k in KAP]; D=[dec(d) for d in DD]
_t=c/L
for k,d in zip(K,D): _t=_t-k*d
D.append(_t/K[-1])          # sum kappa_i d_i = c/L exactly
def Gval(s,x,y,A):          # enclosure of G, plus derivatives
    t1=A*x; t2=A*y; G=1+c*s; Gs=c; Gx=I(0.0); Gy=I(0.0)
    for k,d in zip(K,D):
        a=1+k*t1; b=k*t2; m=a.sq()+b.sq(); G=G+0.5*d*ilog(m); dk=d*k
        Gs=Gs+dk*((t1*a+t2*b)/m); Gx=Gx+dk*(A*a/m); Gy=Gy+dk*(A*b/m)
    return G,Gs,Gx,Gy
def T_all(r,cs,sn):         # T, dT/drho at omega=(cs,sn)
    u=iexp(-r); De=1-2*u*cs+u.sq(); p=-0.5*ilog(De); q=iatan(u*sn/(1-u*cs)); ri=1/r
    T1=p*ri; T2=q*ri; v1=(u*cs-u.sq())/De; v2=u*sn/De
    return T1,T2,-(T1+v1)*ri,-(T2+v2)*ri
CPI=dec('0.5778')            # a lower bound of pi/(2e)=0.577863...
def Pi_all(r):              # direction pi bound CPI*exp(-r)/r and its derivative
    q=CPI*iexp(-r)/r; return q,-q*(1+1/r)
psg=np.linspace(-1,1,161)**3*np.pi
def pick(s,x,y,G):          # heuristic angle, no rigour needed
    A=np.exp(s)[:,None]; w=np.exp(-G)[:,None]*np.exp(1j*psg); z=(x+1j*y)[:,None]-A*np.log(1-w)/G[:,None]
    v1=np.where(z.real>0,np.abs(z),-9); j=v1.argmax(1); i=np.arange(len(s))
    def ref(v,j):
        j=np.clip(j,1,len(psg)-2); a,b,c_=v[i,j-1],v[i,j],v[i,j+1]; h1=psg[j]-psg[j-1]; h2=psg[j+1]-psg[j]
        s1=(b-a)/h1; s2=(c_-b)/h2; cur=(s2-s1)/((h1+h2)/2); sl=(s1*h2+s2*h1)/(h1+h2); return psg[j]+np.where(cur<-1e-12,np.clip(-sl/np.where(cur<-1e-12,cur,-1),-h1,h2),0)
    v2=z.imag; return ref(np.where(z.real>0,np.abs(z),np.abs(z)-1),j),ref(v2,v2.argmax(1))
def tests(sc,xc,yc,hs,hx,hy):
    S=I(dn(sc-hs),up(sc+hs)); X=I(dn(xc-hx),up(xc+hx)); Y=I(np.maximum(dn(yc-hy),0),up(yc+hy)); A=iexp(S)
    G,Gs,Gx,Gy=Gval(S,X,Y,A); skip=G.hi<=0; ok=skip.copy()
    Ac=iexp(pt(sc)); gc,_,_,_=Gval(pt(sc),pt(xc),pt(yc),Ac)
    wt=[np.zeros(len(sc)) for _ in range(3)]; best=np.full(len(sc),-INF)
    for mode in (0,1):      # 0: rho=G(s,e) mean value form, 1: rho=upper bound of G on the box
        r=G if mode==0 else I(np.maximum(G.hi,1e-6)); rc=gc if mode==0 else r; valid=(r.lo>0)&np.isfinite(r.lo)
        r=I(np.where(valid,r.lo,1.),np.where(valid,r.hi,1.)); rc=I(np.where(valid,rc.lo,1.),np.where(valid,rc.hi,1.))
        gs,gx,gy=(Gs,Gx,Gy) if mode==0 else (I(0.),)*3
        p1,p2=pick(sc,xc,yc,(rc.lo+rc.hi)/2)
        for typ,ps in ((1,p1),(2,p2),(3,None)):
            if typ<3:
                # exact unit vector: any cs,sn are allowed after normalisation, so use t=tan(psi/2) rational form
                tt=np.tan(ps/2); t=pt(tt); de=1+t.sq(); cs=(1-t.sq())/de; sn=2*t/de
                T1,T2,R1,R2=T_all(r,cs,sn); c1,c2,_,_=T_all(rc,cs,sn)
                z1=xc+Ac*c1; z2=yc+Ac*c2; Z1=X+A*T1; Z2=Y+A*T2
                s1=A*(T1+R1*gs); s2=A*(T2+R2*gs); x1=1+A*R1*gx; x2=A*R2*gx; y1=A*R1*gy; y2=1+A*R2*gy
                if typ==1:
                    f=z1.sq()+z2.sq()-L.sq(); d=[2*(Z1*s1+Z2*s2),2*(Z1*x1+Z2*x2),2*(Z1*y1+Z2*y2)]; side=Z1.lo>=0
                else: f=z2-L; d=[s2,x2,y2]; side=True
            else:
                q,dq=Pi_all(r); qc,_=Pi_all(rc); f=Ac*qc-xc-L; d=[A*(q+dq*gs),A*dq*gx-1,A*dq*gy]; side=True
            g=[np.where(np.isnan(v.mag()),INF,v.mag()) for v in d]; loss=up(up(up(g[0]*up(hs))+up(g[1]*up(hx)))+up(g[2]*up(hy)))
            low=dn(f.lo-up(loss*(1+1e-12))); low=np.where(valid&side,low,-INF); ok|=low>0
            b=low>best; best=np.where(b,low,best)
            ex=[np.minimum(v.mag(),1e3)*np.exp(sc)*0.8/np.maximum(rc.lo,.2) if mode else 0. for v in (Gs,Gx,Gy)]   # split heuristic only
            for q_,(gg,hh,xx) in enumerate(zip(g,(hs,hx,hy),ex)): wt[q_]=np.where(b,(gg+xx)*hh,wt[q_])
    return ok,wt,best
def run(S0,S1,B,maxit=60,verbose=False,mincell=1e-7,nm=(1,1)):
    # B=half width of the contact box in (s,x,y). Boxes inside |s|<=B0,|x|<=B1,y<=B2 are left to the Hessian check.
    Lh=float(L.hi); n=[24,12,6]; g=[np.linspace(a,b,m+1) for a,b,m in ((S0,S1,n[0]),(-Lh,Lh,n[1]),(0,Lh,n[2]))]
    C=np.stack(np.meshgrid(*[(v[1:]+v[:-1])/2 for v in g],indexing='ij'),-1).reshape(-1,3); H=np.tile([np.max(v[1:]-v[:-1])/2*(1+1e-12) for v in g],(len(C),1))
    C,H=C[nm[0]-1::nm[1]],H[nm[0]-1::nm[1]]; tot=0; small=INF
    for it in range(maxit):
        ax=np.maximum(np.abs(C[:,1])-H[:,1],0); ay=np.maximum(C[:,2]-H[:,2],0); out=dn(dn(ax**2)+dn(ay**2))*(1-1e-14)>Lh**2*(1+1e-12)
        ins=(np.abs(C[:,0])+H[:,0]<=B[0]*(1-1e-12))&(np.abs(C[:,1])+H[:,1]<=B[1]*(1-1e-12))&(C[:,2]+H[:,2]<=B[2]*(1-1e-12)); k=~(out|ins); C,H=C[k],H[k]
        if not len(C): return True,tot,small,None
        ch=[tests(*C[a:a+20000].T,*H[a:a+20000].T) for a in range(0,len(C),20000)]
        ok=np.concatenate([q[0] for q in ch]); wt=np.stack([np.concatenate([q[1][j] for q in ch]) for j in range(3)],1); tot+=len(C)
        if verbose: print(it,len(C),ok.sum(),flush=True)
        C,H,wt=C[~ok],H[~ok],wt[~ok]
        if len(C) and (H.max(1).min()<mincell or tot>4e6): return False,tot,small,np.c_[C,H][:5]
        if not len(C): return True,tot,small,None
        wt=np.where(np.isfinite(wt),wt,1e3*H); wt=np.where(wt.max(1,keepdims=True)<=0,H,wt); wt=np.maximum(wt,H*1e-3)
        j=wt.argmax(1); i=np.arange(len(C)); H=H.copy(); H[i,j]*=.5*(1+1e-13); C2=C.copy(); C=C.copy(); C[i,j]-=H[i,j]; C2[i,j]+=H[i,j]; C=np.r_[C,C2]; H=np.r_[H,H]; small=min(small,H.min())
    return False,tot,small,np.c_[C,H][:5]
P=[(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]
class Q:                      # value, gradient, Hessian (all intervals)
    def __init__(s,v,g=None,h=None): s.v=J(v); s.g=g or [I(0.)]*3; s.h=h or [I(0.)]*6
    def __add__(a,b): b=q(b); return Q(a.v+b.v,[x+y for x,y in zip(a.g,b.g)],[x+y for x,y in zip(a.h,b.h)])
    __radd__=__add__
    def __neg__(a): return a*(-1.0)
    def __sub__(a,b): return a+(-q(b))
    def __rsub__(a,b): return q(b)-a
    def __mul__(a,b):
        b=q(b); return Q(a.v*b.v,[a.v*y+b.v*x for x,y in zip(a.g,b.g)],[a.v*b.h[k]+b.v*a.h[k]+a.g[i]*b.g[j]+a.g[j]*b.g[i] for k,(i,j) in enumerate(P)])
    __rmul__=__mul__
    def f(a,v,d,dd): return Q(v,[d*x for x in a.g],[d*a.h[k]+dd*(a.g[i]*a.g[j]) for k,(i,j) in enumerate(P)])
    def inv(a): r=1/a.v; return a.f(r,-r.sq(),2*r*r.sq())
def q(b): return b if isinstance(b,Q) else Q(b)
def qexp(a): e=iexp(a.v); return a.f(e,e,e)
def qlog(a): r=1/a.v; return a.f(ilog(a.v),r,-r.sq())
def qatan(a): r=1/(1+a.v.sq()); return a.f(iatan(a.v),r,-2*a.v*r.sq())
def Fz(S,X,Y,lam):             # |z|^2 - L^2 with omega=exp(i psi), tan(psi/2)=lam*y
    v=[Q(S,[I(1.),I(0.),I(0.)]),Q(X,[I(0.),I(1.),I(0.)]),Q(Y,[I(0.),I(0.),I(1.)])]; s,x,y=v; A=qexp(s); t1=A*x; t2=A*y; G=1+s*c
    for k,d in zip(K,D): a=1+t1*k; b=t2*k; G=G+qlog(a*a+b*b)*(0.5*d)
    t=lam*y; de=(1+t*t).inv(); cs=(1-t*t)*de; sn=(2.*t)*de; u=qexp(-G); ri=G.inv()
    p=-0.5*qlog(1-2.*u*cs+u*u); r=qatan(u*sn*(1-u*cs).inv()); z1=x+A*p*ri; z2=y+A*r*ri; return z1*z1+z2*z2-L.sq(),z1
def contact(B,lam,N=(8,8,6)):
    e=[np.linspace(-B[0],B[0],N[0]+1),np.linspace(-B[1],B[1],N[1]+1),np.linspace(0,B[2],N[2]+1)]
    lo=np.stack(np.meshgrid(*[v[:-1] for v in e],indexing='ij'),-1).reshape(-1,3); hi=np.stack(np.meshgrid(*[v[1:] for v in e],indexing='ij'),-1).reshape(-1,3)
    f,z=Fz(*[I(lo[:,i],hi[:,i]) for i in range(3)],lam); a,b,c,d,ee,g=f.h
    m2=a*d-b.sq(); m3=a*(d*g-ee.sq())-b*(b*g-c*ee)+c*(b*ee-c*d); return a.lo.min(),m2.lo.min(),m3.lo.min(),z.v.lo.min()

# ---------- tests ----------
rng=np.random.default_rng(91499); mp.mp.dps=50; RES={}
def say(k,ok,txt): RES[k]=bool(ok); print('CLAIM %d: %s  %s'%(k,'PASS' if ok else 'FAIL',txt),flush=True)
def info(t): print('   ',t,flush=True)
def enclosures():
    bad=0; cnt=0
    def chk(iv,f,xs):
        nonlocal bad,cnt
        for i,x in enumerate(xs): v=f(mp.mpf(float(x))); cnt+=1; bad+=not(mp.mpf(float(iv.lo[i]))<=v<=mp.mpf(float(iv.hi[i])))
    x=np.r_[rng.uniform(-30,12,1500),rng.normal(size=300)*1e-9,0.,-40.,12.,700.,-740.]; chk(iexp(I(x)),mp.exp,x)
    x=np.r_[np.exp(rng.uniform(-60,40,1500)),1+rng.normal(size=1500)*10.0**rng.uniform(-15,-1,1500),1.,5e-324,1e300]; x=x[x>0]; chk(ilog(I(x)),mp.log,x)
    x=np.r_[rng.normal(size=1500)*10.0**rng.uniform(-12,12,1500),0.,1e300]; chk(iatan(I(x)),mp.atan,x)
    for _ in range(3000):     # random products, quotients, squares of intervals at random inner points
        a=np.sort(rng.normal(size=2)*10.0**rng.integers(-3,4)); b=np.sort(rng.normal(size=2)*10.0**rng.integers(-3,4)); p=min(max(a[0]+(a[1]-a[0])*rng.random(),a[0]),a[1]); q_=min(max(b[0]+(b[1]-b[0])*rng.random(),b[0]),b[1])
        A,Bi=I(a[0],a[1]),I(b[0],b[1]); P_,Q_=mp.mpf(float(p)),mp.mpf(float(q_))
        for iv,v in ((A*Bi,P_*Q_),(A+Bi,P_+Q_),(A-Bi,P_-Q_),(A.sq(),P_*P_),(A/Bi,P_/Q_ if Q_!=0 else mp.mpf(0))): cnt+=1; bad+=not(mp.mpf(float(iv.lo))<=v<=mp.mpf(float(iv.hi)))
    # composite functions G and T against mpmath
    Lm=-mp.log(1-mp.exp(-1)); cm=Lm/(Lm+1/(mp.e-1)); km=[mp.mpf(k) for k in KAP]; dm=[mp.mpf(d) for d in DD]; dm.append((cm/Lm-sum(k*d for k,d in zip(km,dm)))/km[-1])
    for iv,v in ((L,Lm),(c,cm),(D[-1],dm[-1])): cnt+=1; bad+=not(mp.mpf(float(iv.lo))<=v<=mp.mpf(float(iv.hi)))
    for _ in range(400):
        s_,x_,y_=rng.uniform(-2.75,10),rng.uniform(-.45,.45),rng.uniform(0,.45); G=Gval(pt(s_),pt(x_),pt(y_),iexp(pt(s_)))[0]
        z=mp.mpc(x_,y_)*mp.exp(mp.mpf(s_)); v=1+cm*mp.mpf(s_)+sum(d*mp.log(abs(1+k*z)) for k,d in zip(km,dm)); cnt+=1; bad+=not(mp.mpf(float(G.lo))<=v<=mp.mpf(float(G.hi)))
        r_=rng.uniform(.05,9); t_=rng.normal(); tt=pt(t_); de=1+tt.sq(); T=T_all(pt(r_),(1-tt.sq())/de,2*tt/de); w=mp.mpc(1,t_)/mp.mpc(1,-t_); v=-mp.log(1-mp.exp(-mp.mpf(r_))*w)/mp.mpf(r_)
        for iv,vv in ((T[0],v.real),(T[1],v.imag)): cnt+=1; bad+=not(mp.mpf(float(iv.lo))<=vv<=mp.mpf(float(iv.hi)))
    return bad,cnt,sum(dm)+cm,Lm,cm,dm[-1]
def certificate():
    bad,cnt,mu,Lm,cm,d13=enclosures(); ok=bad==0; info('enclosures against 50 digit mpmath: %d tests, %d failures'%(cnt,bad))
    muI=c
    for d in D: muI=muI+d
    a1=muI.hi<0.796 and 0.796*1.2<1 and D[-1].lo>0; ok&=bool(a1); info('mu = c + sum d_i = %s < 0.796, mu*6/5 < 1: %s'%(mp.nstr(mu,8),bool(a1)))
    a2=0.5778<mp.pi/(2*mp.e); ok&=bool(a2)
    lowI=1+c*(-2.75); A=iexp(pt(-2.75))
    for k,d in zip(K,D): lowI=lowI+d*ilog(1+k*L*A)
    g1=I(1.0)
    for k,d in zip(K,D): g1=g1+d*ilog(k*L+iexp(pt(-10.0)))
    den=g1+10*muI; val=iexp((1-muI)*10-g1)/den; mono=(1-muI)*den-muI
    info('small A: G upper bound at s=-2.75 is %.4f < 0. Large A: value at least %.4f > L, monotone margin at least %.4f'%(np.ceil(lowI.hi*1e4)/1e4,np.floor(val.lo*1e4)/1e4,np.floor(mono.lo*1e4)/1e4)); ok&=bool(lowI.hi<0 and (val-L).lo>0 and mono.lo>0)
    B=(.002,.001,.001); h=contact(B,3.5,(10,12,10)); info('contact box Hessian minors lower bounds %.4f %.4f %.4f, Re z > %.3f'%tuple(np.floor(np.array(h)*1e4)/1e4)); ok&=min(h)>0
    r=run(-2.75,10.0,(B[0]*.999,B[1]*.999,B[2]*.999)); info('boxes checked %d, all verified: %s'%(r[1],r[0])); ok&=bool(r[0])
    # negative controls
    sv=D[:]; D[4]=D[4]+0.02; r1=run(-2.75,10.0,B,mincell=1e-3); D[:]=sv
    h2=contact(B,0.0,(4,4,4)); info('negative controls: a larger d_5 is rejected: %s. The Hessian test with the wrong angle is rejected: %s'%(not r1[0],not min(h2)>0)); ok&=(not r1[0]) and not min(h2)>0
    return ok
def hmax(rho,al):
    t=np.linspace(-np.pi,np.pi,4001); f=lambda t:np.real(-np.exp(1j*al)*np.log(1-np.exp(-rho+1j*t))); j=f(t).argmax(); a=t[j]
    for w in (2e-3,2e-5,2e-7): g=a+np.linspace(-w,w,201); a=g[f(g).argmax()]
    return f(np.array([a]))[0]
def pot(x,y,m,al,sig): return np.real(-np.exp(1j*al)*np.log(1-np.exp(1j*(y[None]-np.asarray(x)[:,None])-sig)))@m
def potmax(y,m,al,sig):
    x=np.linspace(0,2*np.pi,max(1200,int(24/sig)),endpoint=False); v=pot(x,y,m,al,sig); a=x[v.argmax()]; h=x[1]-x[0]
    for w in (h,h/40,h/1600): g=a+np.linspace(-w,w,81); u=pot(g,y,m,al,sig); a=g[u.argmax()]
    return u.max()
def lemmas21_23():
    w1=w3=1e9
    for it in range(1500):
        N=int(rng.integers(1,9)); rho=np.exp(rng.uniform(np.log(.05),np.log(5))); sig=rho/N
        if it%2: y=2*np.pi*(np.arange(N)+rng.normal(size=N)*rng.choice([0,.01,.1]))/N; m=np.exp(rng.normal(size=N)*rng.choice([0,.05,.3]))
        else: y=rng.uniform(0,2*np.pi,N); m=rng.dirichlet(np.ones(N))
        m=m/m.sum(); al=[0.,np.pi/2,-np.pi/2,rng.uniform(-np.pi/2,np.pi/2)][it%4]
        w1=min(w1,N*potmax(y,m,al,sig)/hmax(rho,al)); w3=min(w3,N*potmax(y,m,np.pi,sig)/(np.pi/2/np.e*np.exp(-rho)))
    # identity behind Lemma 2.1 and the two sign claims, along the path w=log(1+e^{i al}tau)
    idb=0; neg=0
    for _ in range(300):
        al=rng.uniform(0,np.pi/2); rho=np.exp(rng.uniform(-3,1.6)); t=np.linspace(0,np.pi,200001); f=np.real(-np.exp(1j*al)*np.log(1-np.exp(-rho-1j*t))); th=t[f.argmax()]; t0=np.real((np.exp(rho+1j*th)-1)*np.exp(-1j*al))
        tau=t0*np.exp(np.linspace(0,34,30001)); w=np.log(1+np.exp(1j*al)*tau); dl=np.log(tau); q=2/tau; tr=lambda v:np.sum((v[1:]+v[:-1])/2*np.diff(dl))
        em=np.exp(-w); chm1=(1-em)**2/(2*em)
        idb=max(idb,abs(tr(0.5*np.real(((1+em)/(1-em)-1)*chm1)*q)-f.max())/f.max())
        for eta in rng.uniform(0,1,3): neg=min(neg,tr(np.real(np.sinh(eta*w)-eta*w)*q))
        for tt in np.exp(rng.uniform(-3,4,3)): neg=min(neg,tr(np.real(w**3/(tt**2+w**2))*q))
    # transform pair f_w, F_w
    trb=0
    for _ in range(40):
        w=complex(rng.uniform(.2,3),rng.uniform(-1.5,1.5)); t=rng.uniform(.1,12); xi=np.linspace(0,1,20001); Dw=(np.sinh(w*(1-xi))-w*(1-xi))/(np.cosh(w)-1); g=Dw*np.cos(xi*t); J1=(g[0]+g[-1]+4*g[1:-1:2].sum()+2*g[2:-1:2].sum())/60000
        trb=max(trb,abs(2*w/(w*w+t*t)-2*J1-2*w**3*(1-np.cos(t))/((np.cosh(w)-1)*t*t*(w*w+t*t))))
    return w1,w3,idb,neg,trb
def lemma22(cases=40):
    bad=0; ex=0.; sols=[]
    def FJ(p,X,al,sig):
        N=len(X); y,m,V=p[:N],p[N:2*N],p[-1]; d=np.exp(1j*(y[None]-X[:,None])-sig); e=np.exp(1j*al); k0=-np.log(1-d); k1=1j*d/(1-d); k2=-d/(1-d)**2
        f=np.real(e*k0)@m-V; g=np.real(e*k1)@m; Jm=np.zeros((2*N+1,2*N+1)); Jm[:N,:N]=np.real(e*k1)*m; Jm[:N,N:2*N]=np.real(e*k0); Jm[:N,-1]=-1; Jm[N:2*N,:N]=np.real(e*k2)*m; Jm[N:2*N,N:2*N]=np.real(e*k1); Jm[-1,N:2*N]=1
        return np.r_[f,g,m.sum()-1],Jm
    for it in range(cases):
        N=int(rng.integers(1,8)); X1=np.cumsum(rng.dirichlet(np.ones(N)*2.5))*2*np.pi; X0=2*np.pi*np.arange(1,N+1)/N; al1=np.pi if it%5==0 else rng.uniform(-np.pi,np.pi); sig=rng.uniform(.3,1.6)/N
        p=np.r_[X0,np.ones(N)/N,hmax(sig*N,0)/N]; s=0.; h=.01; ok=True
        while s<1:
            s1=min(1.,s+h); q_=p.copy(); con=False
            for _ in range(8):
                f,Jm=FJ(q_,X0+(X1-X0)*s1,al1*s1,sig); st=np.linalg.solve(Jm,-f); q_=q_+st
                if np.abs(st).max()<1e-12: con=True;break
            if con and np.abs(q_-p).max()<.2 and q_[N:2*N].min()>0: p=q_; s=s1; h=min(h*1.5,.05)
            else: h/=2
            if h<1e-7: ok=False;break
        if not ok: bad+=1; continue
        over=potmax(p[:N],p[N:2*N],al1,sig)-p[-1]; ex=max(ex,over); bad+=over>1e-9 or p[N:2*N].min()<=0; sols.append((p[:N],p[N:2*N],p[-1],al1,sig))
    return bad,cases,ex,sols
def base_jacobian():
    """Linearisation at the base point of Lemma 2.2, from finite differences, against a_p, b_p, e_p."""
    err=0; low=1e9
    for N in range(1,9):
        for rho in (.05,.5,1.,3.):
            sig=rho/N; x=2*np.pi*np.arange(N)/N; kk=np.arange(1,int(45/sig)+1); g=np.exp(-kk*sig)/(2*kk); h=1e-4*sig
            chi=lambda t:-np.log(np.abs(1-np.exp(1j*t-sig))); dchi=lambda t:-(np.exp(1j*t-sig)*-1j/(1-np.exp(1j*t-sig))).real
            phi=lambda y,m,z:chi(y[None]-z[:,None])@m; dphi=lambda y,m,z:-dchi(y[None]-z[:,None])@m
            for p in range(N):
                s1=((kk-p)%N==0); s2=((kk+p)%N==0); a=N*(g[s1].sum()+g[s2].sum()); b=N*((kk*g)[s1].sum()-(kk*g)[s2].sum()); e=N*((kk**2*g)[s1].sum()+(kk**2*g)[s2].sum()); m=np.ones(N)/N; E=np.exp(1j*p*x)
                lin=lambda F,re:(F(x+h*re*N,m,x)-F(x-h*re*N,m,x))/(2*h)     # v = eta/N
                A=phi(x,E.real,x)+1j*phi(x,E.imag,x); Bv=lin(phi,E.real)+1j*lin(phi,E.imag); C_=dphi(x,E.real,x)+1j*dphi(x,E.imag,x); Dv=lin(dphi,E.real)+1j*lin(dphi,E.imag)
                sc=(abs(a)*e)**.5+1e-300; err=max(err,np.abs(A-a*E).max()/a,np.abs(Bv+1j*b*E).max()/sc,np.abs(C_-1j*b*E).max()/sc,np.abs(Dv-e*E).max()/e)
                if p: low=min(low,1-b*b/(a*e))
    return err,low
def typical(sols):
    """(E1): length of {sup_s |V-Phi(x-is)|>2 beta^2} is at most 6 V^(1/2)/(2 beta) of the period. (V): covering bound for atoms."""
    w1=w2=0; x=np.linspace(0,2*np.pi,3000,endpoint=False)
    for y,m,V,al,sig in sols:
        sup=np.zeros(len(x))
        for s in np.r_[0,sig*np.exp(np.linspace(-3,6,40))]: sup=np.maximum(sup,np.abs(V+np.exp(1j*al)*(np.log(1-np.exp(1j*(y[None]-x[:,None])-sig-s))@m)))
        for lam in np.quantile(sup,[.01,.3,.6,.9,.99])*(1-1e-9): w1=max(w1,np.mean(sup>lam)/(3*(2*V/lam)**.5))
    for _ in range(60):
        n=int(rng.integers(1,40)); t=np.sort(rng.random(n)**rng.choice([1,3])); m=rng.dirichlet(np.ones(n)*.5); z=np.linspace(-1,2,6001); D=np.abs(z[:,None]-t[None]); o=D.argsort(1); q=(np.cumsum(m[o],1)/np.maximum(np.take_along_axis(D,o,1),1e-12)).max(1)
        for B in (3.,10.,40.,200.): w2=max(w2,(q>B).mean()*3/(6/B))
    return w1,w2
def local():
    """Periodic limit objects: G = Gamma + u sum b_j kappa(zeta-t_j), A = sum b_j/P. Here (4.1) must hold without error terms."""
    w=1e9; ctl=1e9
    for it in range(4000):
        N=int(rng.integers(1,8)); rho=np.exp(rng.uniform(-1.5,1.2)); P=N/rho; t=2*np.pi*P*(np.arange(N)+rng.normal(size=N)*rng.choice([0,.03,.3]))/N; b=np.exp(rng.normal(size=N)*rng.choice([0,.1,.6]))
        if it%4==0: b=b*rng.choice([1,1,1,-1],N)
        if b.sum()<0: b=-b
        A=b.sum()/P; u=np.exp(1j*rng.uniform(0,2*np.pi)); e=(rng.normal()+1j*rng.normal())*rng.choice([0,.05,.3])*b.sum()/N
        x=np.linspace(0,2*np.pi*P,max(1500,int(120*P)),endpoint=False); G=u*e-u*(np.log(1-np.exp(1j*(x[:,None]-t[None]+1j)/P))@b); S=np.abs(G).max()*(1+2e-5)
        lhs=max(max(np.real(np.exp(1j*a)*e)+A*hmax(rho,a)/rho for a in np.linspace(-np.pi/2,np.pi/2,9)),-e.real+A*np.pi/2/np.e*np.exp(-rho)/rho); w=min(w,S/lhs); ctl=min(ctl,S/(lhs*1.02))
    return w,ctl
def design(th,M):
    """cuts th (increasing), M[j] on the sector that starts at th[j]"""
    J_=np.exp(-2j*th)*(M-np.roll(M,1)); return J_
def Lam(th,M,r=None,Kf=60,ng=None):
    n=len(th); r=np.exp(-1/n) if r is None else r; J_=design(th,M); C=J_.sum(); k=np.arange(1,int(Kf*n)+1); m=(np.exp(-1j*np.outer(k,th))@J_)/C
    ng=ng or 16*n*8; co=np.zeros(ng,complex); np.add.at(co,k%ng,(k+1)*(1-0.5**k)/(k*(k+2))*m*r**k); return n*np.abs(np.fft.ifft(co)*ng).max(),abs(C)
def finite():
    # formula (1.1) against direct quadrature of the field integral
    fb=0
    for _ in range(5):
        n=5; th=np.sort(rng.uniform(0,2*np.pi,n)); M=np.exp(1j*rng.uniform(0,2*np.pi,n)); z=.6*np.exp(1j*rng.uniform(0,6)); gx,gw=np.polynomial.legendre.leggauss(60); s=0;s0=0
        for j in range(n):
            a,b=th[j],th[(j+1)%n]+(2*np.pi if j==n-1 else 0); T=(a+b)/2+(b-a)/2*gx; Rr=1.5+.5*gx; w=Rr[:,None]*np.exp(1j*T)[None]; W=np.outer(gw*.5*Rr,gw*(b-a)/2); s+=M[j]*(W/(z-w)**2).sum(); s0+=M[j]*(W/w**2).sum()
        J_=design(th,M); C=J_.sum(); k=np.arange(1,200); m=(np.exp(-1j*np.outer(k,th))@J_)/C; e=2/np.log(2)*((k+1)*(1-.5**k)/(k*(k+2))*m*z**k).sum(); fb=max(fb,abs((s-s0)/s0-e),abs(s0-C*np.log(2)/2j*1))
    # regular design
    reg=[]
    for n in (8,32,128,512,4096,65536):
        k=np.arange(n,60*n+1,n).astype(float); reg.append(n*float(((k+1)*(1-0.5**np.minimum(k,1000))/(k*(k+2))*np.exp(-k/n)).sum()))
    # reflection identity (3.3) and residue bound of Section 7
    rf=0
    for _ in range(20):
        n=9; th=np.sort(rng.uniform(0,2*np.pi,n)); b=rng.normal(size=n); z=1.1*np.exp(1j*rng.uniform(0,6)); Q=lambda z:((np.roll(b,1)-b)*1/(1-z*np.exp(-1j*th))).sum(); rf=max(rf,abs(np.conj(Q(1/np.conj(z)))+Q(z)))
    # random search near and far from the regular design for n = 6, 10, 16
    best=9; val=[]
    for n in (6,10,16):
        th0=2*np.pi*np.arange(n)/n; M0=np.exp(2j*(th0+np.pi/n)); L0=Lam(th0,M0,Kf=20)[0]; lo=9.
        for tr in range(6):
            sc=[.0,.02,.1,.3,.3,.6][tr]; x=np.r_[th0,2*(th0+np.pi/n)]+rng.normal(size=2*n)*np.r_[np.ones(n)/n*2,np.ones(n)]*sc; f=lambda x:(9. if np.any(np.diff(np.r_[x[:n],x[0]+2*np.pi])<=0) else (lambda v:v[0] if v[1]>=n*np.sin(2*np.pi/n) else 9.)(Lam(x[:n],np.exp(1j*x[n:]),Kf=20))); 
            cur=f(x); h=.3*max(sc,.02)
            for it in range(250):
                y=x+rng.normal(size=2*n)*h*(rng.random(2*n)<.3); v=f(y)
                if v<cur: cur,x=v,y; h*=1.3
                else: h*=.96
            lo=min(lo,cur/L0)
        val.append(lo)
    return fb,reg,rf,val
def sec7():
    """The residue bound of Section 7(a) on clustered cuts, and estimate (7.1) for Def."""
    w=0; dd=[]; bd=True
    for n in (400,4000,40000):
        t=np.sort(np.r_[np.arange(-12,12)*2.*np.pi+rng.normal(size=24)*.5,rng.uniform(-8,8,2)]); 
        t=np.sort(np.r_[t,t[10]+n**-.2,t[14]+n**-.3]); cj=(rng.normal(size=len(t))+1j*rng.normal(size=len(t)))/n; X=9.; sel=np.abs(t)<=X
        z=X*np.exp(1j*np.linspace(0,2*np.pi,20001)); R_=lambda z:(1j*n*cj/(z[:,None]-t[None])).sum(1)
        S=np.abs(R_(z)*np.prod(z[:,None]-t[sel][None],1)).max()
        for j in np.where(sel)[0]: q=n*abs(cj[j])*np.prod([abs(t[i]-t[j]) for i in np.where(sel)[0] if i!=j]); w=max(w,q/S)
    for n in (10**3,10**4,10**5,10**6):
        for phi in (n**-.5/np.log(n),n**-.9):
            X=5.; k0=6; cut=np.sort(rng.uniform(-X,X,k0)); g=np.linspace(-X,X,20001); ph=np.zeros_like(g)
            for q in cut: ph+=np.where(g>q,rng.uniform(-1,1)*phi,0)
            p=np.exp(1j*ph-2j*g/n); u=p.mean(); u/=abs(u); De=n*np.mean(np.abs(p-u)**2)*2*X; bd&=De<=n**2*2*X/n*(k0*phi+2*X/n)**2
            dd+=[De] if phi>n**-.8 else []
    # control: two thin sectors of width n^-2 with a jump of size 1 keep the defect
    n=10**6; ctl=n**2*n**-2.*abs(np.exp(1j)-1)**2
    return w,dd,bd,ctl
def limits(n=30000):
    """Lemma 3.1 item 4 on finite designs with bounded n*D: conj(Blaschke factor) modulation, uneven cuts, jump phases of order 1/n."""
    w=0; signs=set()
    for S in (20,200):
        th=2*np.pi*(np.arange(n)+rng.uniform(-.3,.3,n))/n; th.sort(); mid=(th+np.r_[th[1:],th[0]+2*np.pi])/2; e=np.exp(1j*mid); M=np.exp(2j*mid)*np.conj((e-.6)/(1-.6*e))*np.exp(.5j*rng.normal(size=n)/n)
        J_=design(th,M); C=J_.sum(); c_=J_/C; R=lambda z:(c_/(1-z*np.exp(-1j*th))).sum()
        for t0 in rng.uniform(.01,6.2,8):
            j=np.searchsorted(th,t0)-1; up=M[j]*np.exp(-2j*t0); u=1j*up*abs(C)/C; a=(1-R(np.exp(1j*t0+S/n)))/u; w=max(w,abs(a.imag)); signs.add(a.real>0)
            for y in rng.uniform(-9,9,5):
                if np.abs(n*np.angle(np.exp(1j*(th-t0-y/n)))).min()>.1: w=max(w,abs((np.conj(u)*1j*(R(np.exp(1j*(t0+y/n)))-1)).imag+a.real/2))
    return w,len(signs)
if __name__=='__main__':
    t0=time.time(); print('L in [%.17g, %.17g], 2L/log 2 = %s'%(L.lo,L.hi,mp.nstr(2*-mp.log(1-mp.exp(-1))/mp.log(2),12)))
    fb,reg,rf,val=finite(); Lm=-mp.log(1-mp.exp(-1)); dg=mp.mpf('1.32345')<2*Lm/mp.log(2)<mp.mpf('1.32346') and mp.mpf('0.458675')<Lm<mp.mpf('0.458676') and mp.mpf('1.1136')<2*mp.atanh(mp.exp(-1))/mp.log(2)<mp.mpf('1.1137'); info('printed digits 1.32345, 0.458675 and 1.1136 are the true values rounded down: %s'%dg); ok=dg and fb<1e-8 and rf<1e-9 and all(abs(v-float(L.lo))<3/n for v,n in zip(reg,(8,32,128,512,4096,65536))) and min(val)>=1-1e-6
    info('field formula error %.1e, reflection identity error %.1e'%(fb,rf)); info('regular design, n*D*log(2)/2 for n=8,...,65536: '+' '.join('%.6f'%v for v in reg)); info('best ratio to the regular design in a small search, n=6,10,16: '+' '.join('%.6f'%v for v in val))
    say(1,ok,'Theorem 1 rests on proof.md. Tested here: field formulas, the regular limit, small designs.')
    w,dd,bd,ctl=sec7(); info('residue bound ratio %.3f (at most 1), defects for jumps n^(-1/2)/log n, n=10^3..10^6: %s, control defect with thin sectors %.2f'%(w,' '.join('%.3f'%v for v in dd),ctl))
    say(2,w<=1+1e-9 and bd and len(dd)==4 and max(dd)<.5 and ctl>.5,'Theorem 2 rests on proof.md. Tested here: the residue bound and estimate (7.1).')
    say(3,certificate(),'Lemma 5.1 is proved here in interval arithmetic (with the reductions stated in proof.md).')
    w1,w3,idb,neg,trb=lemmas21_23(); b22,n22,ex,sols=lemma22(); je,jl=base_jacobian(); t1,t2=typical(sols); info('Lemma 2.1 least ratio %.9f, Lemma 2.3 least ratio %.4f, identity error %.1e, least sign integral %.1e, transform error %.1e'%(w1,w3,idb,neg,trb)); info('Lemma 2.2: %d of %d cases failed, largest excess over V %.1e'%(b22,n22,ex))
    info('base point of Lemma 2.2, N=1 to 8: linearisation error %.1e, least value of 1-b_p^2/(a_p e_p) %.1e'%(je,jl)); info('(E1) and (V): largest ratio of the measured length to the bound %.3f and %.3f (at most 1)'%(t1,t2))
    say(4,je<1e-5 and jl>0 and w1>1-1e-7 and w3>1 and idb<1e-4 and neg>-1e-6 and trb<1e-9 and b22==0,'Lemmas 2.1, 2.2 and 2.3 rest on proof.md. Tested here on random and extreme instances.')
    w,ctl=local(); info('local inequality on periodic limit objects: least ratio %.6f, control with a 2 percent stronger inequality %.6f'%(w,ctl))
    e34,sg=limits(); info('Lemma 3.1 item 4 on designs with n=30000: largest deviation %.4f, both signs of A occur: %s'%(e34,sg==2))
    say(5,t1<=1 and t2<=1 and w>=1 and ctl<1 and e34<.05,'Proposition 4.1 rests on proof.md. Tested here in the periodic case, where it holds without error terms.')
    print('time %.0f s'%(time.time()-t0)); sys.exit(0 if len(RES)==5 and all(RES.values()) else 1)
