import sys;sys.path.insert(0,sys.argv[1] if len(sys.argv)>1 else "code")
import numpy as np,time
from vlib import IV,dn,up
from Rq import Rq
EP=4e-15
# ---------- Taylor models: matrices with polynomial entries (total degree DG) in (xi,lam,eta) in [-1,1]^3, remainder radius R
import os
DG=int(os.environ.get('DG','4'));MON=sorted([(i,j,k) for i in range(DG+1) for j in range(DG+1) for k in range(DG+1) if i+j+k<=DG],key=lambda m:(sum(m),tuple(-v for v in m)));KM=len(MON);DGS=[[i for i in range(KM) if sum(MON[i])==d] for d in range(DG+1)]
PAIRS=[(i,j,MON.index(tuple(a+b for a,b in zip(MON[i],MON[j])))) for i in range(KM) for j in range(KM) if sum(MON[i])+sum(MON[j])<=DG]
P1=[(i,j,k) for i,j,k in PAIRS if i<4 and j<4 and k<4]
class TM:
    __array_ufunc__=None
    def __init__(s,c,R):s.c=c;s.R=R
    def w(s,o):
        if isinstance(o,TM):return o
        c=np.zeros((len(s.c),)+s.R.shape);c[0]=o;return TM(c,np.zeros_like(s.R))
    def mag(s):return (abs(s.c).sum(0)+s.R)*(1+EP)
    def __add__(s,o):
        o=s.w(o);c=s.c+o.c;return TM(c,(s.R+o.R)*(1+EP)+EP*abs(c).sum(0))
    __radd__=__add__
    def __neg__(s):return TM(-s.c,s.R)
    def __sub__(s,o):return s+(-s.w(o))
    def __rsub__(s,o):return (-s)+o
    def op(s,o,f):
        a,b=s.c,o.c;K=len(a);c=np.zeros((K,)+f(a[0],b[0]).shape);dg=DG if K==KM else 1
        nz=(a!=0).reshape(K,-1).any(1).tolist();ny=(b!=0).reshape(K,-1).any(1).tolist()
        for i,j,k in (PAIRS if K==KM else P1):
            if nz[i] and ny[j]:c[k]+=f(a[i],b[j])
        A=[abs(a[i[0]:i[-1]+1]).sum(0) for i in DGS[:dg+1]];B=[abs(b[i[0]:i[-1]+1]).sum(0) for i in DGS[:dg+1]];sa,sb=sum(A),sum(B)
        R=f(sa,o.R+8*EP*sb)+f(s.R,sb+o.R)
        for d in range(1,dg+1):
            if any(nz[i] for i in DGS[d]) and any(any(ny[i] for i in DGS[e]) for e in range(dg+1-d,dg+1)):R=R+f(A[d],sum(B[dg+1-d:]))
        return TM(c,R*(1+8*EP)+1e-300)
    def low(s):return TM(s.c[:4],(s.R+abs(s.c[4:]).sum(0))*(1+EP))
    def ent(s,m,r):
        """entrywise product with the interval m+-r"""
        c=s.c*m;return TM(c,(s.R*(abs(m)+r)+(abs(s.c).sum(0)+s.R)*r)*(1+EP)+EP*abs(c).sum(0)+1e-300)
    def fr(s):return TM(s.c[...,::-1,:],s.R[...,::-1,:])
    def fc(s):return TM(s.c[...,::-1],s.R[...,::-1])
    def __mul__(s,o):
        if not isinstance(o,TM):c=s.c*o;return TM(c,s.R*abs(o)*(1+EP)+EP*abs(c).sum(0)+1e-300)
        return s.op(o,lambda a,b:a*b)
    __rmul__=__mul__
    def __matmul__(s,o):return s.op(o,lambda a,b:a@b)
    def inv(s):
        g=s.w(1/s.c[0])
        for _ in range(3):g=g*(2.-s*g);g=TM(g.c,0*g.R)
        e=(s*g-1.).mag();
        if not (e<.5).all():raise ZeroDivisionError
        return TM(g.c,g.mag()*e/(1-e)*(1+8*EP))
    def __truediv__(s,o):return s*(o.inv() if isinstance(o,TM) else 1./o)       # 1/o is only used for exact powers of two
    def __rtruediv__(s,o):return s.inv()*o
    def lower(s):return s.c[0]-(abs(s.c[1:]).sum(0)+s.R)*(1+EP)-EP*abs(s.c[0])
    def upper(s):return -(-s).lower()
    def sqrt(s):
        r=s.w(np.sqrt(s.c[0]))
        for _ in range(3):r=(r+s/r)*.5;r=TM(r.c,0*r.R)
        e=(s-r*r).mag();lo=s.lower();l2=r.lower()
        if not ((lo>0)&(l2>0)).all():raise ZeroDivisionError
        return TM(r.c,e/(np.sqrt(lo)+l2)*(1+8*EP))
    def sq(s):return s*s
    def rng(s):return M(s.c[0],((abs(s.c[1:]).sum(0)+s.R)*(1+EP)))
    def iv(s):return IV(s.lower()[...,0,0],s.upper()[...,0,0])
    def sc(s,o):return s*o
def var(c,r,i):
    c=np.asarray(c,float);a=np.zeros((KM,)+c.shape+(1,1));a[0]=c[...,None,None];a[1+i]=np.asarray(r)[...,None,None];return TM(a,EP*abs(a).sum(0))
class J:
    __array_ufunc__=None
    def __init__(s,c,L):s.c=c;s.L=L
    def w(s,o):
        if isinstance(o,J):return o
        z=s.c[0]*0.;return J([z+o,z,z],s.L)
    def val(s):return s.c[0]+(s.c[1]+s.c[2]*s.L)*s.L
    def __add__(s,o):o=s.w(o);return J([a+b for a,b in zip(s.c,o.c)],s.L)
    __radd__=__add__
    def __neg__(s):return J([-a for a in s.c],s.L)
    def __sub__(s,o):return s+(-s.w(o))
    def __rsub__(s,o):return s.w(o)-s
    def __mul__(s,o):
        if not isinstance(o,J):return J([a*o for a in s.c],s.L)
        a,b=s.c,o.c;return J([a[0]*b[0],a[0]*b[1]+a[1]*b[0],a[0]*b[2]+a[1]*b[1]+a[2]*b[0]+(a[1]*b[2]+a[2]*b[1]+a[2]*b[2]*s.L)*s.L],s.L)
    __rmul__=__mul__
    def inv(s):
        f=s.c;g0=1./f[0];g1=-(f[1]*g0*g0);return J([g0,g1,-(f[1]*g1+f[2]*g0+f[2]*g1*s.L)/s.val()],s.L)
    def __truediv__(s,o):
        if isinstance(o,J):return s*o.inv()
        return s*(1./o)
    def __rtruediv__(s,o):return s.inv()*o
    def sqrt(s):
        f=s.c;r=f[0].sqrt();r1=f[1]/(r*2.);return J([r,r1,(f[2]-r1*r1)/(s.val().sqrt()+r+r1*s.L)],s.L)
jsqrt=lambda a:a.sqrt()
def params(x,L):
    z=x*0.;z=TM(z.c*0,z.R*0);X=J([x,z,z],L);T=J([z+1.,z-1.,z],L);k3=TM((z+1.).c*np.sqrt(3.),z.R+4e-16)
    A,B=Rq(X,T,jsqrt,J([k3,z,z],L));tr=lambda M:M[0][0]+M[1][1];de=lambda M:M[0][0]*M[1][1]-M[0][1]*M[1][0]
    da,db=de(A),de(B);ab=A[0][0]*B[0][0]+A[0][1]*B[1][0]+A[1][0]*B[0][1]+A[1][1]*B[1][1];ta,tb,q=tr(A),tr(B),ab-da-db
    c00=[v.c[0] for v in (ta,da,tb,db,q)]+[q.c[1]]           # known exactly: 3,0,3,0,0,0
    f=lambda v:v.c[1]+v.c[2]*L;al,dA,be,dB=f(ta),f(da),f(tb),f(db);q2=q.c[2]
    ta,tb=al*L+3.,be*L+3.;sa,sb=(ta*ta-dA*L*4.).sqrt(),(tb*tb-dB*L*4.).sqrt()
    a2,b1=dA*2./(ta+sa),dB*2./(tb+sb);a1,b2=al-a2,be-b1
    s2=(q2-(a1-b2)*(b1-a2))/(sa*sb)
    return dict(a1=a1,a2=a2,b1=b1,b2=b2,s2=s2,c00=c00,dA=dA,dB=dB,al=al,be=be)
class M:
    __array_ufunc__=None
    def __init__(s,m,r=None):s.m=m;s.r=np.zeros_like(m) if r is None else r
    def __add__(s,o):
        m=s.m+o.m;return M(m,(s.r+o.r)*(1+EP)+EP*abs(m))
    def __neg__(s):return M(-s.m,s.r)
    def __sub__(s,o):return s+(-o)
    def __matmul__(s,o):
        a,b=abs(s.m),abs(o.m);return M(s.m@o.m,((s.r@(b+o.r)+a@o.r)+EP*(a@b))*(1+EP)+1e-300)
    def sc(s,o):
        """entrywise product (broadcast)"""
        a,b=abs(s.m),abs(o.m);return M(s.m*o.m,(s.r*(b+o.r)+a*o.r+EP*a*b)*(1+EP)+1e-300)
    def lo(s):return dn(s.m-s.r*(1+EP))
    def hi(s):return up(s.m+s.r*(1+EP))
class LM:
    """F0+l F1, F1 may depend on l"""
    def __init__(s,a,b,L):s.a=a;s.b=b;s.L=L
    def __add__(s,o):return LM(s.a+o.a,s.b+o.b,s.L)
    def __sub__(s,o):return LM(s.a-o.a,s.b-o.b,s.L)
    def __matmul__(s,o):return LM(s.a@o.a,s.a@o.b+s.b@o.a+(s.b@o.b)*s.L,s.L)
    def sc(s,k):return LM(s.a.sc(k),s.b.sc(k),s.L)
    def full(s):return s.a+s.b*s.L
def e(iv):
    m=(iv.lo+iv.hi)/2;return M(m[...,None,None],up(np.maximum(iv.hi-m,m-iv.lo))[...,None,None])
def run(xl,xh,ll,lh,pl,ph,y0,N,full=False):
    sh=xl.shape;hw=lambda a,b:up(np.maximum(b-(a+b)/2,(a+b)/2-a));x=var((xl+xh)/2,hw(xl,xh),0);Lm=var((ll+lh)/2,hw(ll,lh),1);p=var((pl+ph)/2,hw(pl,ph),2)
    P=params(x,Lm);a1,a2,b1,b2=P['a1'],P['a2'],P['b1'],P['b2'];sg=P['s2'].sqrt();s_=sg*Lm;cT=(1.-s_*s_).sqrt();c1=-(sg*sg*Lm)/(cT+1.)
    s=s_.iv();cc=cT.iv();cc=IV(cc.lo,np.minimum(cc.hi,1.))
    const=lambda A:TM(np.concatenate([(np.zeros(sh+A.shape)+A)[None],np.zeros((KM-1,)+sh+A.shape)]),np.zeros(sh+A.shape))
    def put(items,n):
        r=const(np.zeros((n,n)))
        for v,E in items:
            E=np.array(E,float);r=r+v*const(E)
        return r
    E_=lambda *ij:np.array([[1. if (i,j) in ij else 0. for j in range(4)] for i in range(4)])
    H0=np.kron(np.eye(2),1.5*np.ones((2,2)));Z0=np.diag([1.,-1,1,-1]);Zs=np.array([[0,0,0,1.],[0,0,1,0],[0,1,0,0],[1,0,0,0]])
    H1=put([((a1+b1)*.5,E_((0,0),(1,1))),((a1-b1)*.5,E_((0,1),(1,0))),((b2+a2)*.5,E_((2,2),(3,3))),((b2-a2)*.5,E_((2,3),(3,2)))],4);Z1=put([(c1,Z0),(sg,Zs)],4)
    K8=lambda ij,A:np.kron(np.array([[1. if (i,j)==ij else 0. for j in (0,1)] for i in (0,1)]),A)
    def emb(ij,X,f=1.):
        c=np.zeros((KM,)+sh+(8,8));R=np.zeros(sh+(8,8));i,j=ij;c[...,4*i:4*i+4,4*j:4*j+4]=f*X.c;R[...,4*i:4*i+4,4*j:4*j+4]=f*X.R;return TM(c,R)
    Ao=LM(const(K8((0,1),np.eye(4))+K8((1,1),2*Z0)),emb((1,1),Z1,2.),Lm);S=LM(const(K8((1,0),H0)),emb((1,0),H1),Lm);zero=const(np.zeros((8,8)));I8=LM(const(np.eye(8)),zero,Lm)
    A2=Ao@Ao;Pi={2:(A2+Ao.sc(2.)).sc(.125),-2:(A2-Ao.sc(2.)).sc(.125),0:I8-A2.sc(.25)}
    def inv(n,X):
        r=None
        for a in Pi:
            l_=Pi[a]@X
            for b in Pi:
                if a-b==n:continue
                t=(l_@Pi[b]).sc(1./(n-a+b));r=t if r is None else r+t
        return r
    k=[None];g=p*0.+1.
    for n in range(4):k.append((p+1.)*g);g=g*p+1.
    N0=lambda X:LM(zero,X.b,Lm)       # the l^0 part is exactly zero (Kepler)
    P1=inv(1,S.sc(k[1]));SP1=S@P1;r2=S.sc(k[2])+SP1.sc(k[1]);N2=N0(Pi[2]@r2@Pi[0]+Pi[0]@r2@Pi[-2]);P2=inv(2,r2);SP2=S@P2
    r3=S.sc(k[3])+SP1.sc(k[2])+SP2.sc(k[1])-P1@N2;P3=inv(3,r3)
    r4=S.sc(k[4])+SP1.sc(k[3])+SP2.sc(k[2])+(S@P3).sc(k[1])-P2@N2;N4=N0(Pi[2]@r4@Pi[-2])
    L3=P1@N2-N2@P1;L4=P2@N2+N4-L3@P1-N2@P2;Lj=[X.b for X in (N2,L3,L4)]
    HT=const(H0)+H1*Lm;ZT=const(Z0)+Z1*Lm;H=HT.rng();o=IV(np.ones(sh))
    ix=lambda X,i,j:TM(X.c[...,4*i:4*i+4,4*j:4*j+4],X.R[...,4*i:4*i+4,4*j:4*j+4])
    def toT(X):
        l11,l12,l21,l22=[ix(X,i,j) for i in (0,1) for j in (0,1)];return [l12,-l11-(l12@ZT)*2.,l22,-l21-(l22@ZT)*2.]
    TP=[toT(X) for X in Lj];q=y0**-.35;y02=y0*y0
    V=[(TP[0][i]+TP[1][i]+TP[2][i]).low() for i in range(4)];W=[(TP[0][i]*(p*p+p+1.)+TP[1][i]*(p+1.)+TP[2][i]).low() for i in range(4)]
    X=[((TP[0][i]+(TP[1][i]+TP[2][i]*y0)*y0)*y0*y0).low() for i in range(4)]
    top=lambda T:T.mag().max((-1,-2))
    mx=np.array([np.maximum(np.maximum(top(TP[0][i])/q**2,top(TP[1][i])/q**3),top(TP[2][i])/q**4) for i in range(4)])
    yp=y0**5;qj=q**5;Hl=HT.low();pl_=p.low();op=(p+1.).low();Hp=(HT*(p+1.)).low()
    zz=np.array([1.,-1,1,-1]);zi,zk=zz[:,None],zz[None,:];q_=lambda iv:(((iv.lo+iv.hi)/2)[...,None,None],up((iv.hi-iv.lo)/2*(1+EP)+EP*abs(iv.hi))[...,None,None])
    (cm,cr),(sm,sr),(csm,csr),(s2m,s2r),(ccm,ccr)=[q_(v) for v in (cc,s,cc*s,s*s,cc*cc)]
    for j in range(5,N+1):
        D=float(j*j-16);D2=float(j*j-4);E=Hp@W[1]+W[2]@Hp;Zr,Zc=E.fr(),E.fc();f=8/(j*D);g=2/D;h=2/D2
        d=E.ent(1/j+f+cm*(zi-zk)*g-ccm*(zi*zk)*f,cr*abs(zi-zk)*g+ccr*f+4*EP)+(Zr-Zc).ent(sm*g,sr*g+EP)-(Zr.ent(csm*f*zk,csr*f+EP)+Zc.ent(csm*f*zi,csr*f+EP))-Zr.fc().ent(s2m*f,s2r*f+EP)
        F=d+W[0]@Hp;b=F.ent(j/D2-cm*zk*h,cr*h+EP)-F.fc().ent(sm*h,sr*h+EP)
        F=d+Hp@W[0];c=F.ent(j/D2+cm*zi*h,cr*h+EP)+F.fr().ent(sm*h,sr*h+EP)
        a=(b+c).ent(1/j,EP);T=[a,b,c,d]
        for i in range(4):
            V[i]=V[i]+T[i];W[i]=W[i]*pl_+V[i];X[i]=X[i]+T[i].ent(yp,yp*(j+2)*EP);mx[i]=np.maximum(mx[i],top(T[i])/qj)
        yp*=y0;qj*=q
    # tail
    q=float(q)*(1+1e-14);wq=q/(q-1)**2*(1+1e-10);hh=(abs(H.m)+H.r).sum(-1).max(-1);z=cc.hi+s.hi;j=N+1.;Dj=1/j+4*z/(j*j-16)+8*(1+z*z)/(j*(j*j-16))
    tb=j/2;td=(1+ph)*2*hh*wq*tb*Dj*(1+1e-10);okt=((td+(1+ph)*hh*wq)*(j+2*z)/(j*j-4)*(1+1e-10)<tb).all()
    wt=np.array([np.ones(sh),tb*np.ones(sh),tb*np.ones(sh),td]);Mm=(mx/wt).max(0)*(1+1e-9);qy=q*y0*(1+1e-14);tail=Mm*qy**(N+1)/(1-qy)*(1+1e-9)
    X=[TM(X[i].c,X[i].R+(tail*wt[i])[...,None,None]) for i in range(4)]
    return dict(X=X,okt=okt,tail=tail,s=s,c=cc,H=H,HT=HT,P=P)
if __name__=="__main__":
    from edgeT import gen,seriesT
    x=np.array([.4,.55,.7]);l=np.array([.05,.03,.001]);p=np.array([.4,.7,.99]);y0=.9;w=float(sys.argv[2]);wx=float(sys.argv[3]);wl=float(sys.argv[4])
    t0=time.time();r=run(x-wx,x+wx,l*(1-wl),l*(1+wl),p-w,np.minimum(p+w,1),y0,250);r['X']=r['X'];print("time",time.time()-t0,r['okt'],r['tail'])
    for i in range(3):
        H,Z=gen(x[i],1-l[i]);T=sum(L*y0**j for j,L in enumerate(seriesT(H,Z,p[i],250)))/l[i]
        Tb=[T[:4,:4],T[:4,4:],T[4:,:4],T[4:,4:]]
        for k in range(4):
            mm,rr=r['X'][k].c[0][i],r['X'][k].rng().r[i]
            # sign gauge of the second copy may differ
            G=np.array([1,1,-1,-1.]);e1=abs(mm-Tb[k]).max();e2=abs(mm-Tb[k]*np.outer(G,G)).max();print(i,k,"size %.3g diff %.2g/%.2g rad %.2g R %.2g"%(abs(Tb[k]).max(),e1,e2,rr.max(),r['X'][k].R[i].max()))
