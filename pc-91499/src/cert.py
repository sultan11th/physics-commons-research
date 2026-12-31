# Interval verification of the global inequality on s in [S0,S1], |e|<=L, Im e>=0 (outside a small contact box)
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
if __name__=='__main__':
    t0=time.time(); B=(.008,.004,.004) if len(sys.argv)<2 else tuple(float(v) for v in sys.argv[1].split(','))
    print('L',L.lo,L.hi,'c',c.lo,'d13',D[-1].lo,D[-1].hi); nm=(1,1) if len(sys.argv)<3 else tuple(int(v) for v in sys.argv[2].split(','))
    r=run(-2.75,10.0,B,verbose=len(sys.argv)<3 or nm[0]==1,nm=nm); print(nm,r,round(time.time()-t0,1),'s')
