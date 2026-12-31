import sys;sys.path.insert(0,sys.argv[1] if len(sys.argv)>1 else "code")
import numpy as np,time
from vlib import IV,DV,dn,up,K3
from Rq import Rq
# ---------- jets in l: f=f0+f1 l+f2 l^2, f2 interval over the l box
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
def raw(x,L,mk):
    """x generic (IV or DV), returns jets ta,da,tb,db,q=tr(AB)-da-db"""
    z=x*0.;X=J([x,z,z],L);T=J([z+1.,z-1.,z],L)
    o=Rq(X,T,jsqrt,J([z+K3,z,z],L));A,B=o;tr=lambda M:M[0][0]+M[1][1];de=lambda M:M[0][0]*M[1][1]-M[0][1]*M[1][0]
    da,db=de(A),de(B);ab=A[0][0]*B[0][0]+A[0][1]*B[1][0]+A[1][0]*B[0][1]+A[1][1]*B[1][1]
    return tr(A),da,tr(B),db,ab-da-db
def params(xl,xh,L):
    """arrays of boxes. Returns dict of IVs, everything divided by l where it vanishes at l=0"""
    xc=(xl+xh)/2;rx=up(np.maximum(xh-xc,xc-xl));E=IV(-rx,rx)
    P=raw(IV(xc),L,0);Q=raw(DV(IV(xl,xh),[IV(np.ones_like(xc))]),L,1)
    c=[[p.c[k]+q.c[k].g[0]*E for k in range(3)] for p,q in zip(P,Q)]
    f=lambda i:c[i][1]+c[i][2]*L            # (value - value at l=0)/l
    al,dA,be,dB=f(0),f(1),f(2),f(3);q2=c[4][2]
    ta,tb=al*L+3.,be*L+3.;sa,sb=(ta*ta-dA*L*4.).sqrt(),(tb*tb-dB*L*4.).sqrt()
    a2,b1=dA*2./(ta+sa),dB*2./(tb+sb);a1,b2=al-a2,be-b1    # over l (a1,b2 minus 3)
    s2=(q2-(a1-b2)*(b1-a2))/(sa*sb)
    # dominance of copy 2 over copy 1: (r2+g2-r1-g1)/l=tilde, first=(b2+a2-a1-b1), second b2-a2-a1+b1 ; zero at x=1/sqrt3
    return dict(a1=a1,a2=a2,b1=b1,b2=b2,s2=s2,c=c,Q=Q,L=L,sa=sa,sb=sb,c00=[c[i][0] for i in range(5)],c41=c[4][1])
# ---------- midpoint radius matrices
EP=4e-15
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
def m2(iv):
    m=(iv.lo+iv.hi)/2;return M(m,up(np.maximum(iv.hi-m,m-iv.lo)))
def mat(rows,sh):
    n=len(rows);k=len(rows[0]);m=np.zeros(sh+(n,k));r=np.zeros(sh+(n,k))
    for i in range(n):
        for j in range(k):
            e=rows[i][j]
            if isinstance(e,int):continue
            e=m2(IV.w(e));m[...,i,j]=e.m;r[...,i,j]=e.r
    return M(m,r)
class LM:
    """F0+l F1, F1 may depend on l"""
    def __init__(s,a,b,L):s.a=a;s.b=b;s.L=L
    def __add__(s,o):return LM(s.a+o.a,s.b+o.b,s.L)
    def __sub__(s,o):return LM(s.a-o.a,s.b-o.b,s.L)
    def __matmul__(s,o):return LM(s.a@o.a,s.a@o.b+s.b@o.a+(s.b@o.b).sc(s.L),s.L)
    def sc(s,k):return LM(s.a.sc(k),s.b.sc(k),s.L)
    def full(s):return s.a+s.b.sc(s.L)
def blk(a,b,c,d):
    f=lambda k:np.concatenate([np.concatenate([getattr(a,k),getattr(b,k)],-1),np.concatenate([getattr(c,k),getattr(d,k)],-1)],-2);return M(f('m'),f('r'))
def run(xl,xh,ll,lh,pl,ph,y0,N,full=False):
    sh=xl.shape;L=IV(ll,lh);P=params(xl,xh,L);p=IV(pl,ph)
    a1,a2,b1,b2=P['a1'],P['a2'],P['b1'],P['b2'];assert (P['s2'].hi>0).all()
    sg=IV(np.sqrt(np.maximum(P['s2'].lo,0))*(1-1e-15),up(np.sqrt(P['s2'].hi)));s=sg*L;cc=IV(np.sqrt(1-s.hi**2)*(1-1e-15),np.minimum(1.,np.sqrt(1-s.lo**2)*(1+1e-15)));c1=-(sg*sg*L)/(cc+1.)
    e=lambda v:M(m2(v).m[...,None,None],m2(v).r[...,None,None]);Lm=e(L);o=IV(np.ones(sh))
    H0=np.zeros(sh+(4,4));H0[...,:2,:2]=1.5;H0[...,2:,2:]=1.5;u1,w1,u2,w2=(a1+b1)*.5,(a1-b1)*.5,(b2+a2)*.5,(b2-a2)*.5
    H1=mat([[u1,w1,0,0],[w1,u1,0,0],[0,0,u2,w2],[0,0,w2,u2]],sh)
    Z0=np.zeros(sh+(4,4))+np.diag([1.,-1,1,-1]);Z1=mat([[c1,0,0,sg],[0,-c1,sg,0],[0,sg,c1,0],[sg,0,0,-c1]],sh)
    O=M(np.zeros(sh+(4,4)));I=M(O.m+np.eye(4));two=e(o*2.)
    Ao=LM(blk(O,I,O,M(2*Z0)),blk(O,O,O,Z1.sc(two)),Lm);S=LM(blk(O,O,M(H0),O),blk(O,O,H1,O),Lm);I8=LM(M(np.zeros(sh+(8,8))+np.eye(8)),M(np.zeros(sh+(8,8))),Lm)
    h=lambda v:e(o*v);A2=Ao@Ao
    Pi={2:(A2+Ao.sc(two)).sc(h(.125)),-2:(A2-Ao.sc(two)).sc(h(.125)),0:I8-A2.sc(h(.25))}
    def inv(n,X):
        r=None
        for a in Pi:
            for b in Pi:
                if a-b==n:continue
                t=(Pi[a]@X@Pi[b]).sc(e(o/float(n-a+b)));r=t if r is None else r+t
        return r
    # everything polynomial in eta=p-pc, |eta|<=rp ; PL=list of LM coefficients
    pc=(pl+ph)/2;rp=up(np.maximum(ph-pc,pc-pl));Pc=IV(pc);one=p+1.;k=[None];g=[o]          # g=1+p+..+p^(n-1)
    def padd(u,v):
        n=max(len(u),len(v));return [u[i]+v[i] if i<len(u) and i<len(v) else (u[i] if i<len(u) else v[i]) for i in range(n)]
    def pmul(u,v,f):
        r=[None]*(len(u)+len(v)-1)
        for i,a_ in enumerate(u):
            for j,b_ in enumerate(v):t=f(a_,b_);r[i+j]=t if r[i+j] is None else r[i+j]+t
        return r
    neg=lambda u:[c.sc(e(-o)) for c in u];lin=lambda f,u:[f(c) for c in u];mm_=lambda u,v:pmul(u,v,lambda a_,b_:a_@b_)
    for n in range(4):
        k.append(pmul(g,[Pc+1.,o],lambda a_,b_:a_*b_));g=padd(pmul(g,[Pc,o],lambda a_,b_:a_*b_),[o])
    ks=lambda n,Q:pmul(k[n],Q,lambda a_,b_:b_.sc(e(a_)))
    zero=M(np.zeros(sh+(8,8)));N0=lambda X:LM(zero,X.b,Lm)       # the l^0 part is exactly zero (Kepler)
    SS=[S];LS=lambda u:lin(lambda c:S@c,u)
    P1=lin(lambda c:inv(1,c),ks(1,SS));SP1=LS(P1);r2=padd(ks(2,SS),ks(1,SP1));N2=lin(lambda c:N0(Pi[2]@c@Pi[0]+Pi[0]@c@Pi[-2]),r2);P2=lin(lambda c:inv(2,c),r2);SP2=LS(P2)
    r3=padd(padd(padd(ks(3,SS),ks(2,SP1)),ks(1,SP2)),neg(mm_(P1,N2)));P3=lin(lambda c:inv(3,c),r3)
    r4=padd(padd(padd(padd(ks(4,SS),ks(3,SP1)),ks(2,SP2)),ks(1,LS(P3))),neg(mm_(P2,N2)));N4=lin(lambda c:N0(Pi[2]@c@Pi[-2]),r4)
    chk=[(Pi[2]@c@Pi[0]).a for c in r2]+[(Pi[2]@c@Pi[-2]).a for c in r4]
    L3=padd(mm_(P1,N2),neg(mm_(N2,P1)));L4=padd(padd(padd(mm_(P2,N2),N4),neg(mm_(L3,P1))),neg(mm_(N2,P2)));Lj=[[c.b for c in X] for X in (N2,L3,L4)]
    H=(M(H0)+H1.sc(Lm));Z=(M(Z0)+Z1.sc(Lm))
    ix=lambda X,i,j:M(X.m[...,4*i:4*i+4,4*j:4*j+4],X.r[...,4*i:4*i+4,4*j:4*j+4])
    def toT(X):
        l11,l12,l21,l22=[ix(X,i,j) for i in (0,1) for j in (0,1)];return [l12,-l11-(l12@Z).sc(two),l22,-l21-(l22@Z).sc(two)]
    et=[e(o)];
    for i in range(1,8):et.append(M(np.zeros(sh+(1,1)),(rp**i*(1+1e-14))[...,None,None]))
    def ev(u):
        r=u[0]
        for i in range(1,len(u)):r=r+u[i].sc(et[i])
        return r
    TP=[lin(toT,X) for X in Lj];TP=[[[c[i] for c in X] for i in range(4)] for X in TP]      # TP[j-2][block][power]
    y=IV(y0);SCP=lambda u,f:pmul(f,u,lambda a_,b_:b_.sc(e(a_)));pp=[Pc,o];p1=[Pc+1.,o];p2=padd(pmul(pp,pp,lambda a_,b_:a_*b_),p1)
    V=[ev(padd(padd(TP[0][i],TP[1][i]),TP[2][i])) for i in range(4)];W=[ev(padd(padd(SCP(TP[0][i],p2),SCP(TP[1][i],p1)),TP[2][i])) for i in range(4)]
    X=[ev(padd(padd(SCP(TP[0][i],[y*y*o]),SCP(TP[1][i],[y*y*y*o])),SCP(TP[2][i],[y*y*y*y*o]))) for i in range(4)];pm=e(p)
    yp=y*y*y*y*y;q=np.sqrt(1/y0);mx=np.zeros((4,)+sh);qj=q**5
    for j in (2,3,4):
        for i in range(4):c=ev(TP[j-2][i]);mx[i]=np.maximum(mx[i],(abs(c.m)+c.r).max((-1,-2))/q**j)
    def acc(T,j):
        nonlocal V,W,yp,qj
        ye=e(yp)
        for i in range(4):
            V[i]=V[i]+T[i];W[i]=W[i].sc(pm)+V[i];X[i]=X[i]+T[i].sc(ye);mx[i]=np.maximum(mx[i],(abs(T[i].m)+T[i].r).max((-1,-2))/qj)
        yp=yp*y;qj*=q
    zz=np.array([1.,-1,1,-1]);zi,zk=zz[:,None],zz[None,:];ce,se=e(cc),e(s);op=e(one);Zs=np.array([[0,0,0,1.],[0,0,1,0],[0,1,0,0],[1,0,0,0]]);ZS=M(np.zeros(sh+(4,4))+Zs)
    s2e,cse,cce=e(s*s),e(cc*s),e(cc*cc)
    for j in range(5,N+1):
        E=(H@W[1]+W[2]@H).sc(op);D=float(j*j-16)
        mu=M(1/j+(8/(j*D))+0*ce.m*zi*zk,EP+0*ce.m*zi*zk)+M(ce.m*(2*(zi-zk)/D),ce.r*abs(2*(zi-zk)/D)+EP)-M(cce.m*(8*zi*zk/(j*D)),cce.r*(8/(j*D))+EP)
        d=E.sc(mu)+(ZS@E-E@ZS).sc(M(se.m*(2/D),se.r*(2/D)+EP))
        EZ,ZE=E@ZS,ZS@E;d=d-(M(EZ.m*zi,EZ.r)+M(ZE.m*zk,ZE.r)).sc(M(cse.m*(8/(j*D)),cse.r*(8/(j*D))+EP))-(ZE@ZS).sc(M(s2e.m*(8/(j*D)),s2e.r*(8/(j*D))+EP))
        D2=float(j*j-4)
        def half(F,left):
            z=zi if left else -zk
            r=F.sc(M(j/D2+ce.m*(2*z/D2),ce.r*(2/D2)+EP));G=(ZS@F if left else -(F@ZS));return r+G.sc(M(se.m*(2/D2),se.r*(2/D2)+EP))
        b=half(d+(W[0]@H).sc(op),False);c=half(d+(H@W[0]).sc(op),True);bc=b+c;a=M(bc.m/j,bc.r/j*(1+EP)+EP*abs(bc.m))
        acc([a,b,c,d],j)
    # tail
    q=float(q)*(1+1e-14);wq=q/(q-1)**2*(1+1e-10);hh=(abs(H.m)+H.r).sum(-1).max(-1);z=cc.hi+s.hi;j=N+1.;Dj=1/j+4*z/(j*j-16)+8*(1+z*z)/(j*(j*j-16))
    tb=j/2;td=(1+ph)*2*hh*wq*tb*Dj*(1+1e-10);okt=((td+(1+ph)*hh*wq)*(j+2*z)/(j*j-4)*(1+1e-10)<tb).all()
    wt=np.array([np.ones(sh),tb*np.ones(sh),tb*np.ones(sh),td]);Mm=(mx/wt).max(0)*(1+1e-9);qy=q*y0*(1+1e-14);tail=Mm*qy**(N+1)/(1-qy)*(1+1e-9)
    X=[M(X[i].m,X[i].r+(tail*wt[i])[...,None,None]) for i in range(4)]
    return dict(X=X,okt=okt,tail=tail,s=s,c=cc,H=H,P=P,chk=chk)
if __name__=="__main__":
    from edgeT import gen,seriesT
    x=np.array([.4,.55,.7]);l=np.array([.05,.03,.001]);p=np.array([.4,.7,.99]);y0=.9;w=float(sys.argv[2]);wx=float(sys.argv[3]);wl=float(sys.argv[4])
    t0=time.time();r=run(x-wx,x+wx,l*(1-wl),l*(1+wl),p-w,np.minimum(p+w,1),y0,250);r['X']=r['X'];print("time",time.time()-t0,r['okt'],r['tail'])
    for i in range(3):
        H,Z=gen(x[i],1-l[i]);T=sum(L*y0**j for j,L in enumerate(seriesT(H,Z,p[i],250)))/l[i]
        Tb=[T[:4,:4],T[:4,4:],T[4:,:4],T[4:,4:]]
        for k in range(4):
            mm,rr=r['X'][k].m[i],r['X'][k].r[i]
            # sign gauge of the second copy may differ
            G=np.array([1,1,-1,-1.]);e1=abs(mm-Tb[k]).max();e2=abs(mm-Tb[k]*np.outer(G,G)).max();print(i,k,"size %.3g diff %.2g/%.2g rad %.2g"%(abs(Tb[k]).max(),e1,e2,rr.max()))
    print("Kepler l0 parts:",[ (abs(c.m).max(),c.r.max()) for c in r['chk']]);P=r['P'];print("l0:",[ (c.lo.min(),c.hi.max()) for c in P['c00']],"c41",P['c41'].lo.min(),P['c41'].hi.max())
