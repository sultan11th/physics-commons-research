"""Checker for: every matrix E_ij = c cos(alpha_i) cos(beta_j) + s sin(alpha_i) sin(beta_j) with c^2+s^2 <= 1 and
min(|c|,|s|) >= RHO0 max(|c|,|s|) (and the convex hull of these arcs with the points (+-1,0),(0,+-1)) is a convex combination of
sign matrices, for all finite lists of angles.  Notation and proofs: proof.md.  Data: certificates.npz.
Run: python3 -I verify.py   (numpy and mpmath, one core)"""
from fractions import Fraction
import os
for _v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_v,'1')
import sys,time,math,itertools
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));T0=time.time()
UNIT=2.0**40      # pair weights are integers in units of 2^-40
RHO0S='0.173';RHO0=Fraction(RHO0S)   # lower end in the theorem, an exact decimal fraction
E16=2.3e-16       # larger than the unit roundoff 2^-53 by a factor of two
np.seterr(divide='raise',invalid='raise',over='raise')
# ---------- interval arithmetic: every operation is rounded outward by one ulp ----------
def dn(x): return np.nextafter(x,-np.inf)
def up(x): return np.nextafter(x,np.inf)
class IV:
    __slots__=('l','h');__array_priority__=100
    def __init__(s,l,h=None): s.l=np.asarray(l,float);s.h=s.l if h is None else np.asarray(h,float)
    def __add__(a,b): b=iv(b);return IV(dn(a.l+b.l),up(a.h+b.h))
    __radd__=__add__
    def __neg__(a): return IV(-a.h,-a.l)
    def __sub__(a,b): return a+(-iv(b))
    def __rsub__(a,b): return iv(b)+(-a)
    def __mul__(a,b):
        b=iv(b);p,q,r,s=a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h
        return IV(dn(np.minimum(np.minimum(p,q),np.minimum(r,s))),up(np.maximum(np.maximum(p,q),np.maximum(r,s))))
    __rmul__=__mul__
    def inv(a):
        assert np.all((a.l>0)|(a.h<0));return IV(dn(1/a.h),up(1/a.l))
    def __truediv__(a,b): return a*iv(b).inv()
    def __rtruediv__(a,b): return iv(b)*a.inv()
    def sqrt(a): assert np.all(a.l>=0);return IV(np.maximum(dn(np.sqrt(a.l)),0),up(np.sqrt(a.h)))
    def sq(a): b=a*a;return IV(np.maximum(b.l,0),b.h)
    def __getitem__(a,k): return IV(a.l[k],a.h[k])
    def sum(a,ax):
        n=a.l.shape[ax];m=np.maximum(np.abs(a.l),np.abs(a.h)).sum(ax)*((n+4)*E16)+1e-300;return IV(dn(a.l.sum(ax)-m),up(a.h.sum(ax)+m))
    def abs(a): return np.maximum(np.abs(a.l),np.abs(a.h))
def iv(x): return x if isinstance(x,IV) else IV(x)
class J:
    """value, first and second derivative in rho, as intervals"""
    __slots__=('v','d','e');__array_priority__=200
    def __init__(s,v,d=0.,e=0.): s.v,s.d,s.e=iv(v),iv(d),iv(e)
    def __add__(a,b): b=jt(b);return J(a.v+b.v,a.d+b.d,a.e+b.e)
    __radd__=__add__
    def __neg__(a): return J(-a.v,-a.d,-a.e)
    def __sub__(a,b): return a+(-jt(b))
    def __rsub__(a,b): return jt(b)+(-a)
    def __mul__(a,b):
        if not isinstance(b,J): b=iv(b);return J(a.v*b,a.d*b,a.e*b)
        return J(a.v*b.v,a.d*b.v+a.v*b.d,a.e*b.v+2.*(a.d*b.d)+a.v*b.e)
    __rmul__=__mul__
    def inv(a): i=a.v.inv();i2=i*i;d=-(a.d*i2);return J(i,d,-(a.e*i2)+2.*(a.d.sq()*(i2*i)))
    def __truediv__(a,b): return a*(b.inv() if isinstance(b,J) else iv(b).inv())
    def __rtruediv__(a,b): return jt(b)*a.inv()
    def sqrt(a): s=a.v.sqrt();h=(2.*s).inv();d=a.d*h;return J(s,d,(a.e-2.*d.sq())*h)
    def sq(a): return J(a.v.sq(),2.*(a.v*a.d),2.*(a.d.sq()+a.v*a.e))
    def __getitem__(a,k): return J(a.v[k],a.d[k],a.e[k])
    def sum(a,ax): return J(a.v.sum(ax),a.d.sum(ax),a.e.sum(ax))
def jt(x): return x if isinstance(x,J) else J(x,np.zeros(np.shape(iv(x).l)),np.zeros(np.shape(iv(x).l)))
def full(x,shape):
    g=lambda z:np.broadcast_to(z,shape)
    return J(IV(g(x.v.l),g(x.v.h)),IV(g(x.d.l),g(x.d.h)),IV(g(x.e.l),g(x.e.h)))
class Grid:
    """cos and sin of the nodes theta_0=0<...<theta_{4N}=360 degrees from tau_i=tan(theta_i), i<N"""
    def __init__(q,tau):
        tau=np.asarray(tau,float);N=q.N=len(tau);assert tau[0]==0 and np.all(np.diff(tau)>0);q.tau=tau
        cs=(1.+IV(tau).sq()).sqrt().inv();sn=IV(tau)*cs;cs.l[0]=cs.h[0]=1.;sn.l[0]=sn.h[0]=0.
        f=lambda *z:IV(np.concatenate([w.l for w in z]),np.concatenate([w.h for w in z]))
        q.co=f(cs,-sn,-cs,sn,cs[:1]);q.si=f(sn,cs,-sn,-cs,sn[:1])
        i=np.arange(4*N);q.sd=q.sinab(i+1,i);q.cd=q.cosab(i+1,i);assert np.all(q.sd.l>0) and np.all(q.cd.l>0)
    def cosab(q,a,b): return q.co[a]*q.co[b]+q.si[a]*q.si[b]
    def sinab(q,a,b): return q.si[a]*q.co[b]-q.co[a]*q.si[b]
class Quant:
    """kernel quantities; rho = jet with interval value.  M = number of pieces per cell in the triangle masses"""
    def __init__(q,g,r0,r1,M):
        N=g.N;n2=2*N;n4=4*N;rho=J(IV(r0,r1),1.,0.);c=(1.+rho.sq()).sqrt().inv();s=rho*c;c2,s2,cs=c.sq(),s.sq(),c*s
        P=(c2*g.co.sq()+s2*g.si.sq()).sqrt();idx=(np.arange(n4+1)+N)%n4;Q=P[idx];h=(c2-s2)*(g.co*g.si);gP=-h/P   # h=<Tu,Tw>, T=diag(s,c)
        i=np.arange(n4);Pi,Pj,Qi,Qj=P[i],P[i+1],Q[i],Q[i+1];PP=Pi*Pj;QQ=Qi*Qj;X=Pi*Qj-Qi*Pj
        sa=cs*g.sd/PP;da=c2*(g.co[i]*g.co[i+1])+s2*(g.si[i]*g.si[i+1]);ta=cs*g.sd/(PP+da)          # tan(half alpha gap)
        sb=(PP+QQ)*g.sd+X*g.cd;cb=(PP+QQ)*g.cd-X*g.sd;tb=sb/(1.+cb)
        a=np.arange(n2)[:,None,None,None];d=np.arange(-N,N)[None,:,None,None];e=np.arange(2)[None,None,:,None];f=np.arange(2)[None,None,None]
        A,B=np.broadcast_arrays(a+e,(a+d+f)%n4);Kh=cs/P[A]*(P[B]*g.cosab(A,B)+Q[B]*g.sinab(A,B))
        A0,B0=np.broadcast_arrays(a+0*e,(a+d)%n4+0*f);A0=np.broadcast_to(A0,Kh.v.l.shape);B0=np.broadcast_to(B0,Kh.v.l.shape)
        q.kb=.25*(ta[A0]*tb[B0]*Kh)           # s cell i+d, d=-N..N-1 stored at d+N
        q.g,q.M=g,M;i=np.arange(n2);omca,omcb=(sa*ta)[i],sb*tb;q.pre=.25*(omca*P[i+1]),.25*(omca*P[i])
        q.sg=(P[i+1],Q[i+1],h[i+1]),(P[i],Q[i],-h[i]);q.cs=cs;q.N=N
        # one-sided data for the ratios
        sd,cd=g.sd[i],g.cd[i]
        def rat(p0,q0,h0,qe,pref): return pref*(p0+h0/q0),pref*(p0+(q0*cd-qe)/sd)
        q.m=rat(P[i+1],Q[i+1],h[i+1],Q[i],q.pre[0]);q.mf=rat(P[i],Q[i],-h[i],Q[i+1],q.pre[1])
        vh=P*Q+h;bx=P*g.co-Q*g.si;by=P*g.si+Q*g.co;dv=(c2.sq()-s2.sq())*(bx*by)
        q.rows=('m','mf','n','nf');Fm=lambda a,b:P[b]*(P[a]*g.cosab(b,a)+gP[a]*g.sinab(b,a))+Q[b]*(gP[a]*g.cosab(b,a)-P[a]*g.sinab(b,a))   # F(a_a,b_b)
        q.n=.25*(omcb[i]*(Fm(i,i)-dv[i]/vh[i])),.25*(omcb[i]*(Fm(i,i)+(vh[i]*cb[i]-vh[i+1])/sb[i]))
        j=i+N;F1=-Fm(i+1,j+1);jr=np.roll(j,N);u=.25*(omcb[jr]*(F1[jr-N]+dv[jr+1]/vh[jr+1]));l=.25*(omcb[jr]*(F1[jr-N]+(vh[jr+1]*cb[jr]-vh[jr])/sb[jr]));q.nf=u,l   # stored under the s cell mod 2N
        # sign of K on the triangles
        assert np.all(up(sd.h*np.maximum(Q.v.h[i],Q.v.h[i+1]))<dn(cd.l*np.minimum(P.v.l[i],P.v.l[i+1]))),'triangle sign'
    def tri(q,k,jets):
        """triangle masses mu (k=0) or mu' (k=1). jets=False: Abel sums (value only). jets=True: interval quadrature with derivatives"""
        g,M=q.g,q.M;n2=2*q.N;p,qv,h=q.sg[k];pref=q.pre[k];i=np.arange(n2);tn=g.sd[i]/g.cd[i];z=lambda x:x[:,None]
        x=np.linspace(0,1,M+1)[None]*(tn.l*(1-1e-15))[:,None];xh=x.copy();x[:,-1]=tn.l;xh[:,-1]=tn.h
        if jets: X=IV(x[:,:-1],xh[:,1:])
        else: X=IV(x,xh)
        r1=(1.+X.sq()).sqrt().inv();sx=X*r1;p,qv,h,pref=z(p),z(qv),z(h),z(pref);q2=qv.sq()*r1.sq()-2.*(h*(sx*r1))+p.sq()*sx.sq();q1=q2.sqrt();p1=(1.-q2).sqrt()
        G=p+(2.*(h*r1)-p.sq()*sx)/(qv*r1+q1)
        if not jets:
            rho=(pref*G).v;sa=(z_(q.cs)*sx/(p*p1)).v;s2=sa.sq();C=s2/(1.+(1.-s2).sqrt());dC=C[:,1:]-C[:,:-1];dC=IV(np.maximum(dC.l,0),dC.h);tot=C[:,-1]
            return IV(((rho[:,1:]*dC).sum(1)/tot).l,((rho[:,:-1]*dC).sum(1)/tot).h)
        # density of m in t: 1/4 A sin(d) G with A=c^2 s^2/P^3 ; dt = d(tan d)/(1+tan^2 d)
        w=IV(np.maximum(dn(x[:,1:]-x[:,:-1]),0),up(xh[:,1:]-x[:,:-1]));m=.25*(z_(q.cs).sq()/(p1.sq()*p1)*G*sx*r1.sq())*w
        return m.sum(1)
def z_(x): return x
# ---------- tuple versions used by class Flat ----------
def add(a,b): return dn(a[0]+b[0]),up(a[1]+b[1])
def I(x): x=np.asarray(x,float);return (x,x)
def cat(a,b): return np.concatenate([a[0],b[0]]),np.concatenate([a[1],b[1]])
# ---------- walks ----------
SEQ=['UUUUUU','UUUUUU','UUDDDD','UUDDDD'];PARTY=['tststs','ststst','tsstst','sttsts']
def walktable(kind):
    X,Y=0,0.5
    if PARTY[kind][0]=='s': Y=-0.5
    W=[]
    for d,p in zip(SEQ[kind],PARTY[kind]):
        s=1 if d=='U' else -1
        if p=='t': W.append((X if s>0 else X-1,s));X+=s
        else: W.append((int(round(Y+.5 if s>0 else Y-.5))-1,s));Y+=s
        assert abs(X-Y)==.5
    res=[]
    for a in range(6):
        for b in range(6):
            if PARTY[kind][a]=='t' and PARTY[kind][b]=='s':
                fl=(0 if b>a else -1)+W[b][0]-W[a][0];k=(fl+1)//2;res.append((a,b,W[a][0],W[b][0],fl-2*k,W[a][1]*W[b][1]*(1-2*(k%2))))
    return res   # (t index, s index, shifts, 0: region B' / -1: region B, sign)
TAB=[walktable(k) for k in range(4)]
class Flat:
    """contributions of a list of walks: kind[n], pair[n] (index of the first jump of the pair element or -1), cell[n,6], typ[n,6] (0,1 end types; pair jumps ignored), wt[n]"""
    def __init__(q,N,kind,pair,cell,typ,wt):
        n2=2*N;q.N=N
        assert np.all(np.diff(cell,axis=1)>=0) and np.all(cell[:,5]-cell[:,0]<N) and np.all(cell[:,0]>=0) and np.all(wt>=0)
        eqs=np.diff(cell,axis=1)==0;assert np.all(eqs.sum(1)==(pair>=0));pp=pair>=0;assert np.all(eqs[np.nonzero(pp)[0],pair[pp]])
        q.tri=np.zeros(2*n2);sh=(n2,N,2,2);G=2*n2
        L={k:[] for k in ('R0','R2','T','S','B0p','B2p','BT','BS')};cT=[];cS=[]
        for k in range(4):
            for (a,b,sa,sb,fl,sg) in TAB[k]:
                sel=np.nonzero(kind==k)[0]
                if len(sel)==0: continue
                c=cell[sel];p=pair[sel];w=wt[sel];ia=(c[:,a]+N*sa);jb=(c[:,b]+N*sb);d=(jb-ia)%N;i=ia%n2;j=jb%n2;lo,hi=min(a,b),max(a,b)
                own=(p==lo)&(hi==lo+1);tp=(p>=0)&((p==a)|(p+1==a))&~own;sp_=(p>=0)&((p==b)|(p+1==b))&~own;oth=~own&~tp&~sp_
                if own.any():
                    near=a<b;assert fl==0 and sg==(1 if near else -1);np.add.at(q.tri,i[own]+(0 if near else n2),w[own])
                assert np.all(d[~own]>0)
                te,se=typ[sel,a],typ[sel,b]
                # nearness of the pair element and its factor index (t cell of the pair)
                pi=np.where(p>=0,p,0);first=np.array([ch=='t' for ch in PARTY[k]])[pi];ta=np.where(first,pi,np.minimum(pi+1,5))
                shift=np.zeros(6,int)
                for (a2,b2,sa2,sb2,_,_) in TAB[k]: shift[a2]=sa2
                gi=(c[np.arange(len(sel)),ta]+N*shift[ta])%n2+np.where(first,0,n2)
                D=d if fl==0 else N-d      # B' : s=i+D ; B : s=i-D
                key='R' if fl==0 else 'B'
                m=oth&(p<0);L[key+'0'+('' if fl==0 else 'p')].append((((i*N+D)*4+2*te+se)[m],None,sg*w[m]))
                m=oth&(p>=0);L[key+'2'+('' if fl==0 else 'p')].append((((i*N+D)*4+2*te+se)[m],gi[m],sg*w[m]))
                L['T' if fl==0 else 'BT'].append((((i*N+D)*2+se)[tp],np.where(first,0,1)[tp],sg*w[tp]))
                L['S' if fl==0 else 'BS'].append((((j*N+D)*2+te)[sp_],np.where(first,0,1)[sp_],sg*w[sp_]))
        cc=lambda l:[np.concatenate([x[z] for x in l]) if l and l[0][z] is not None else None for z in range(3)]
        nr=n2*N*4
        a=cc(L['R0']);q.R0=np.bincount(a[0],a[2],nr) if a[0] is not None else np.zeros(nr)
        a=cc(L['B0p']);q.B0=np.bincount(a[0],a[2],nr) if a[0] is not None else np.zeros(nr)
        for nm,ky in (('R2','R2'),('B2','B2p')):
            a=cc(L[ky]);M_=np.zeros((nr,G)) if a[0] is None else np.bincount(a[0]*G+a[1],a[2],nr*G).reshape(nr,G);setattr(q,nm,M_)
        # t (s) in a pair: arrays [near/far][i,D,end type of the partner]
        for nm in ('T','S'):
            a=cc(L[nm]);setattr(q,nm,np.bincount(a[1]*n2*N*2+a[0],a[2],2*n2*N*2).reshape(2,n2,N,2))
            a=cc(L['B'+nm]);w=a[2];ps=lambda s:np.bincount(a[1]*n2*N*2+a[0],np.maximum(s*w,0),2*n2*N*2).reshape(2,n2,N,2);setattr(q,'B'+nm+'p',ps(1));setattr(q,'B'+nm+'m',ps(-1))
    def exact_ok(q,W1):
        return np.all(q.tri==W1) and np.all(q.T.sum(0)==0) and np.all(q.S.sum(0)==0)
    def dB(q,z):
        c=q.B0;q.B0=np.zeros_like(c);r=q.B(z);q.B0=c;return r
    def B(q,z):
        """coefficients on B, linear in z = (mu,mu',(U,L) of m,m',n,n') given as enclosures of values or of derivatives.  With values and
        the end ratios U,L this is an upper bound of the coefficients: positive terms use U, negative ones L.  Index [i,D,e,f], s cell i-D"""
        N=q.N;n2=2*N;mu,muf,m,mf,n,nf=z;fac=IV(np.concatenate([mu.l,muf.l]),np.concatenate([mu.h,muf.h]));r=(mv(q.B2,fac)+q.B0);l,h=r.l.reshape(n2,N,2,2).copy(),r.h.reshape(n2,N,2,2).copy()
        def acc(ix,t): u=IV(l[ix],h[ix])+t;l[ix],h[ix]=u.l,u.h
        for k,(b,e) in enumerate(((m,0),(mf,1))): acc((slice(None),slice(None),e),b[0][:,None,None]*q.BTp[k]-b[1][:,None,None]*q.BTm[k])
        i=np.arange(n2)[:,None];D=np.arange(N)[None];j=(i-D)%n2
        for k,(b,f) in enumerate(((n,1),(nf,0))): acc((slice(None),slice(None),slice(None),f),b[0][j][:,:,None]*q.BSp[k][j,D]-b[1][j][:,:,None]*q.BSm[k][j,D])
        return IV(l,h)
def mv(M,v,Ma=None):
    """enclosure of M v for an exact float matrix M and an interval vector v"""
    mid=(v.l+v.h)/2;rad=up(np.maximum(v.h-mid,mid-v.l));Ma=np.abs(M) if Ma is None else Ma;y=M@mid;e=(M.shape[1]+8)*E16;r=(Ma@(rad+np.abs(mid)*e))*(1+4*e)*(1+1e-12)+1e-300;return IV(dn(y-r),up(y+r))
class Window:
    def __init__(w,ce):
        """ce: N,tau,r1,r2, P=(kind,pair,cell,typ,W1,W2) integers in units 2^-40, S=(kind,pair,cell,typ,y1,y2)"""
        w.ce=ce;N=w.N=ce['N'];assert 0<ce['r1']<ce['r2']<=1;n2=2*N;w.g=Grid(ce['tau']);P,S=ce['P'],ce['S'];w.F=[];U=2.0**40
        for a in (4,5):
            W=P[a];assert W.dtype==np.int64 and W.min()>=0 and W.max()<2**44
            assert 9*sum(int(x) for x in W)<2**53   # a walk has 9 jump pairs: every partial sum in Flat is a multiple of the unit below 2^53 units, so R2,T,S,B2,BT,BS,tri are exact
            f=Flat(N,*P[:4],W.astype(float));assert f.exact_ok(U),'integer constraints';assert not f.R0.any() and not f.B0.any();w.F.append(Flat(N,*P[:4],W/U))
        i=np.arange(n2)[:,None,None,None];d=np.arange(1,N)[None,:,None,None];w.sel=((i*N+d)*4+2*np.arange(2)[None,None,:,None]+np.arange(2)[None,None,None]).ravel();E=len(w.sel);w.E=E
        ii,dd,ee,ff=[z.ravel() for z in np.broadcast_arrays(i,d,np.arange(2)[None,None,:,None],np.arange(2)[None,None,None])];jj=(ii+dd)%n2
        tk=ii*2+ee;sk=jj*2+ff;Kt=np.zeros((2*n2,E));Kt[tk,np.arange(E)]=1;Ks=np.zeros((2*n2,E));Ks[sk,np.arange(E)]=1;w.V=np.r_[Kt,Ks];Kf=Kt[0::2]+Kt[1::2]
        w.L=[];w.M=[]
        for f in w.F:
            R2=f.R2[w.sel];L=np.eye(E)-R2[:,n2:]@Kf-f.T[1][ii,dd,ff][:,None]*Kt[tk]-f.S[1][jj,dd,ee][:,None]*Ks[sk];w.L.append(L);w.M.append(R2[:,:n2]+R2[:,n2:])
            assert 1.+(np.abs(R2).sum(1)).max()+np.abs(f.T).max()+np.abs(f.S).max()<2.**12   # all partial sums in L and M are multiples of 2^-40 below 2^13, so L and M are exact
        kind,pair,cell,typ=S[:4];assert np.all(pair==-1);w.y=S[4],S[5];n=len(kind);nr=n2*N*4;A=np.zeros((nr,n));B=np.zeros((nr,n))
        for k in range(4):
            s=np.nonzero(kind==k)[0]
            if len(s)==0: continue
            assert np.all(np.diff(cell[s],axis=1)>0) and np.all(cell[s,5]-cell[s,0]<N)
            for (a,b,sa,sb,fl,sg) in TAB[k]:
                ia=cell[s,a]+N*sa;jb=cell[s,b]+N*sb;d=(jb-ia)%N;D=d if fl==0 else N-d;np.add.at(A if fl==0 else B,(((ia%n2)*N+D)*4+2*typ[s,a]+typ[s,b],s),float(sg))
        w.A=A[w.sel];w.B=B[w.sel]
        wt=np.minimum(*w.y);wt=np.where(wt>1e-3*np.median(wt[wt>0]),wt,0);w.act=wt>0;D=wt**2;sc=1/np.sqrt((w.A**2)@D);G=(w.A*D)@w.A.T*sc[:,None]*sc[None];lam,Uu=np.linalg.eigh(G);k=lam>1e-10*lam[-1];w.rank=int(k.sum())
        w.C=(D[:,None]*w.A.T)*sc[None]@(Uu[:,k]/lam[k])@Uu[:,k].T*sc[None]
        Y=np.linalg.pinv(w.V@w.V.T);X=np.eye(E)-w.V.T@(Y@w.V);AC=w.A@w.C;Z=AC@X-X
        aX=1.+w.V.T@(np.abs(Y)@(w.V@np.ones(E)));err=(2*E+n+20)*E16*4   # row sums of |X| <= aX, forward error of the products
        w.del_=float((np.abs(Z).sum(1)).max()+err*((np.abs(w.A)@(np.abs(w.C)@aX)).max()+aX.max())*1.001);assert w.del_<.01,('neumann',w.del_)
        w.Cs=np.abs(w.C).sum(1)*(1+1e-10);w.CL=[w.C@L for L in w.L];w.CM=[w.C@M for M in w.M];w.aC=np.abs(w.C);w.aCL=[np.abs(z) for z in w.CL];w.aCM=[np.abs(z) for z in w.CM];w.aA=np.abs(w.A);w.aB=np.abs(w.B)
        w.BC=w.B@w.C;w.aBC=w.aB@w.aC;w.BCL=[w.BC@L for L in w.L];w.BCM=[w.BC@M for M in w.M];w.aBCL=[np.abs(z) for z in w.BCL];w.aBCM=[np.abs(z) for z in w.BCM];w.As=[mv(w.A,IV(y),w.aA) for y in w.y];w.Cy=[mv(w.C,z,w.aC) for z in w.As];eb=(2*w.E+n+20)*E16*2;w.BCy=[]
        for z in w.As: t=mv(w.BC,z,w.aBC);e=eb*(w.aBC@z.abs())*1.001;w.BCy.append(IV(dn(t.l-e),up(t.h+e)))
        w.By=[mv(w.B,IV(y),w.aB) for y in w.y]
    def u(w,a,k,m):
        """C (L_a k - M_a m)"""
        x=mv(w.CL[a],k,w.aCL[a])-mv(w.CM[a],m,w.aCM[a]);e=(2*w.E+20)*E16*2*(w.aC@(np.abs(w.L[a])@k.abs()+np.abs(w.M[a])@m.abs()))*(1+1e-10);return IV(dn(x.l-e),up(x.h+e))
    def ub(w,a,k,m):
        """B C (L_a k - M_a m), with the rounding errors of the matrix products"""
        x=mv(w.BCL[a],k,w.aBCL[a])-mv(w.BCM[a],m,w.aBCM[a]);e=(3*w.E+w.A.shape[1]+30)*E16*2*(w.aBC@(np.abs(w.L[a])@k.abs()+np.abs(w.M[a])@m.abs()))*(1+1e-10);return IV(dn(x.l-e),up(x.h+e))
    def test(w,ra,rb,Mv=800,Mj=300,Mw=40):
        r1,r2=w.ce['r1'],w.ce['r2'];N=w.N;n2=2*N;r0=(ra+rb)/2;H=up(max(rb-r0,r0-ra));fl=lambda z:IV(z.l[:,N+1:].ravel(),z.h[:,N+1:].ravel());Dl=IV(r2)-IV(r1)
        q=Quant(w.g,r0,r0,Mv);mu=q.tri(0,False);q.M=Mj;mj=q.tri(0,True);qw=Quant(w.g,ra,rb,Mw);mw=qw.tri(0,True)
        clip=lambda z:IV(np.clip(z.l,0,1),np.clip(z.h,0,1));assert r1<=ra<=rb<=r2;th=clip((IV(r0)-IV(r1))/Dl);om=clip(1.-th)
        v=[w.u(a,fl(q.kb.v),mu)-w.Cy[a] for a in (0,1)];v1=[w.u(a,fl(q.kb.d),mj.d) for a in (0,1)];v2=[w.u(a,fl(qw.kb.e),mw.e) for a in (0,1)]
        hI=IV(-H,H);w1=[v1[a]+hI*v2[a] for a in (0,1)];thw=clip((IV(ra,rb)-IV(r1))/Dl);omw=clip(1.-thw)
        c0=om*v[0]+th*v[1];c1=om*v1[0]+th*v1[1]+(v[1]-v[0])/Dl;c2=omw*v2[0]+thw*v2[1]+2.*((w1[1]-w1[0])/Dl);c=c0+hI*c1+IV(0.,up(H*H/2))*c2
        # Neumann remainder: |r|_inf bounded by |L||k|+|M||m|+|A y|
        kw=fl(qw.kb.v).abs();mm=up(mw.v.abs());rn=max((np.abs(w.L[a])@kw+np.abs(w.M[a])@mm+w.As[a].abs()).max() for a in (0,1));rn=float(up(rn*(1+(w.E+2*n2+10)*2*E16)))   # outward: sums of at most E+2*n2+1 nonnegative products
        e=w.Cs*(rn*w.del_*1.02);c=IV(np.where(w.act,dn(c.l-e),0.),np.where(w.act,up(c.h+e),0.))
        tx=[clip((IV(x)-IV(r1))/Dl) for x in (ra,rb)];ya=[clip(1.-t)*w.y[0]+t*w.y[1] for t in tx];ymin=np.minimum(ya[0].l,ya[1].l);ac=w.act;w.neg=float(dn(dn(dn(c.l+ymin)[ac])/ymin[ac]).min());w.parts=[float((np.abs(z)[ac]/ymin[ac]).max()) for z in (c0.abs(),H*c1.abs(),H*H/2*c2.abs())]
        ok1=bool(np.all(dn(ymin+c.l)[ac]>=0)) and bool(np.all(w.y[0]>=0) and np.all(w.y[1]>=0))
        # capacities: T(rho) = (use of B by all walks) - k as one function of rho, second order Taylor enclosure on the sub-window
        capix=lambda z:IV(z.l[ii,N-dd].ravel(),z.h[ii,N-dd].ravel());ii=np.arange(n2)[:,None];dd=np.arange(1,N)[None]
        def zz(Q,mjet,part,val=None):
            m=getattr(mjet,part) if val is None else val;kap=getattr(Q.kb,part)[:,N+1:].sum(3).sum(1);return (m,m+kap.sum(1))+tuple((getattr(x[0],part),getattr(x[1],part)) for x in (q_row(Q,nm) for nm in Q.rows))
        q_row=getattr;Z0,Z1,Z2=zz(q,mj,'v',mu),zz(q,mj,'d'),zz(qw,mw,'e');sl=lambda z:IV(z.l.ravel()[w.sel],z.h.ravel()[w.sel])
        t0=[sl(w.F[a].B(Z0))+w.By[a]+w.ub(a,fl(q.kb.v),mu)-w.BCy[a] for a in (0,1)];t1=[sl(w.F[a].dB(Z1))+w.ub(a,fl(q.kb.d),mj.d) for a in (0,1)];t2=[sl(w.F[a].dB(Z2))+w.ub(a,fl(qw.kb.e),mw.e) for a in (0,1)]
        s1=[t1[a]+hI*t2[a] for a in (0,1)];T0=om*t0[0]+th*t0[1]-capix(q.kb.v);T1=om*t1[0]+th*t1[1]+(t0[1]-t0[0])/Dl-capix(q.kb.d);T2=omw*t2[0]+thw*t2[1]+2.*((s1[1]-s1[0])/Dl)-capix(qw.kb.e)
        T=T0+hI*T1+IV(0.,up(H*H/2))*T2;eB=up((w.aB@e)*(1+1e-10));top=up(T.h+eB);cap=capix(q.kb.v+hI*q.kb.d+IV(0.,up(H*H/2))*qw.kb.e);assert np.all(cap.l>0);w.lam=float(up(1+up(top/cap.h).max()))
        return ok1 and bool(np.all(top<=0))
# ---------- data ----------
def load(fn):
    z=np.load(fn,allow_pickle=False);W=[]
    for k in range(int(z['count'])):
        g=lambda s:z['%s%03d'%(s,k)]
        P=(g('Pk').astype(int),g('Pp').astype(int),g('Pc').astype(int),g('Pt').astype(int),g('PV').astype(np.int64),g('PW').astype(np.int64))
        n=len(g('Sk'));S=(g('Sk').astype(int),-np.ones(n,int),g('Sc').astype(int),g('St').astype(int),g('SV').astype(float),g('SW').astype(float))
        r=g('r');tau=g('tau');W.append(dict(N=len(tau),tau=tau,r1=float(r[0]),r2=float(r[1]),P=P,S=S))
    return W
def cover(w,r1,r2,h=1e-2,hmin=1e-4):
    """cover [r1,r2] by sub-windows on which Window.test succeeds"""
    x=r1;n=0;lam=0.;neg=9.
    while x<r2:
        y=min(x*(1+2*h),r2);ok=False
        try: ok=w.test(x,y)
        except AssertionError: pass
        if ok: lam=max(lam,w.lam);neg=min(neg,w.neg);x=y;n+=1;h=min(1.3*h,1.5e-2)
        else:
            h/=2
            if h<hmin: return False,n,lam,neg,x
    return True,n,lam,neg,x
# ---------- claim 1: the walks, by direct construction of the sign functions ----------
def signs(kind,cell,n2):
    """f and g at the nodes 0..n2-1 (n2=2N, node i+n2 has the opposite sign).  X and Y are followed step by step"""
    N=n2//2;X,Y=0.,(.5 if PARTY[kind][0]=='t' else -.5);st=[(X,Y)]
    for d,p in zip(SEQ[kind],PARTY[kind]):
        s=1. if d=='U' else -1.
        if p=='t': X+=s
        else: Y+=s
        st.append((X,Y))
    f=np.zeros(n2,int);g=np.zeros(n2,int);c0=int(cell[0])
    for i in range(c0,c0+n2):
        k=(i-c0)//N;m=sum(1 for c in cell if c+1<=i-k*N);x,y=st[m][0]-k,st[m][1]-k
        a=1 if (x%4) in (0.,3.) else -1;b=1 if (y%4) in (.5,3.5) else -1;q=-1 if i>=n2 else 1;f[i%n2]=q*a;g[i%n2]=q*b
    return f,g,st
def claim1():
    ok=True
    # (a) CHSH expression equals 2 at all eight states, (b) net winding -1 mod 4 per 90 degrees
    F=lambda x:1 if (x%4) in (0.,3.) else -1
    G=lambda y:1 if (y%4) in (.5,3.5) else -1
    for x in range(4):
        for y in (x+.5,x-.5): ok&=F(x)*(G(y)-G(y-1))+F(x-1)*(G(y)+G(y-1))==2
    # (c) jump table against jumps read off from f and g on random cells, N=9
    rng=np.random.default_rng(1);N=9;n2=2*N
    for k in range(4):
        X=Y=0
        for d,p in zip(SEQ[k],PARTY[k]):
            if p=='t': X+=1 if d=='U' else -1
            else: Y+=1 if d=='U' else -1
        ok&=(X+1)%4==0 and (Y+1)%4==0
        for _ in range(40):
            c=np.sort(rng.choice(N,6,replace=False))+int(rng.integers(0,n2));f,g,st=signs(k,c,n2);ok&=all(abs(x-y)==.5 for x,y in st)
            df=np.array([(f[(i+1)%n2]*(-1 if i==n2-1 else 1)-f[i])//2 for i in range(n2)]);dg=np.array([(g[(i+1)%n2]*(-1 if i==n2-1 else 1)-g[i])//2 for i in range(n2)])
            E=lambda v,i:v[i%n2]*(-1 if (i//n2)%2 else 1)
            Bp={};B={}
            for i in range(n2):
                for d in range(1,N):
                    v=E(df,i)*E(dg,i+d)
                    if v: Bp[i,d]=v
                    v=E(df,i)*E(dg,i-d)
                    if v: B[i,d]=v
            Tp={};Tb={}
            for (a,b,sa,sb,fl,sg) in TAB[k]:
                i=c[a]+N*sa;d=(c[b]+N*sb-i)%N;key=(int(i%n2),int(d if fl==0 else N-d));dd=Tp if fl==0 else Tb;ok&=key not in dd;dd[key]=sg
            ok&=Tp==Bp and Tb==B
            for a in range(6):   # every jump has zero net weight in B'
                ok&=sum(sg for (x,y,_,_,fl,sg) in TAB[k] if fl==0 and a in (x,y))==0
    return ok
# ---------- enclosures against 50 digit values ----------
def mptest(tau,rho,seed):
    import mpmath as mp
    mp.mp.dps=50;rng=np.random.default_rng(seed);N=len(tau);g=Grid(tau);q=Quant(g,rho,rho,400);q2=Quant(g,rho,rho,60);mu=[q.tri(k,False) for k in (0,1)];mj=[q2.tri(k,True) for k in (0,1)]
    th=[mp.atan(mp.mpf(float(t))) for t in tau];node=lambda i:th[i%N]+(i//N)*mp.pi/2
    def geo(r):
        c=1/mp.sqrt(1+r*r);s=r*c
        P=lambda t:mp.sqrt(c*c*mp.cos(t)**2+s*s*mp.sin(t)**2)
        Q=lambda t:mp.sqrt(s*s*mp.cos(t)**2+c*c*mp.sin(t)**2)
        a=lambda t:(c*mp.cos(t)/P(t),s*mp.sin(t)/P(t))
        b=lambda t:(P(t)*mp.cos(t)-Q(t)*mp.sin(t),P(t)*mp.sin(t)+Q(t)*mp.cos(t))
        return c,s,P,Q,a,b
    def gap(u,v): return mp.atan2(u[0]*v[1]-u[1]*v[0],u[0]*v[0]+u[1]*v[1])
    def kij(r,i,j,e,f):
        c,s,P,Q,a,b=geo(r);da=gap(a(node(i)),a(node(i+1)));db=gap(b(node(j)),b(node(j+1)));A,B=a(node(i+e)),b(node(j+f))
        return mp.tan(da/2)*mp.tan(db/2)*(s*A[0]*B[0]+c*A[1]*B[1])/4
    def mt(r,k,i,t):   # t marginal density of |K|/4 on the near (k=0) or far (k=1) triangle of cell i
        c,s,P,Q,a,b=geo(r);A=c*c*s*s/P(t)**3
        if k==0: n=node(i+1);d=n-t;return A*(P(n)*mp.sin(d)+Q(n)*mp.cos(d)-Q(t))/4
        n=node(i);d=t-n;return A*(Q(n)*mp.cos(d)+P(n)*mp.sin(d)-Q(t))/4
    def pt(r,k,i,t):
        c,s,P,Q,a,b=geo(r);A0,A1,x=a(node(i)),a(node(i+1)),a(t);D=gap(A0,A1);z=gap(x,A1) if k==0 else gap(A0,x);return mp.sin(z)/(1-mp.cos(D))*c*s/P(t)**2
    def ms(r,k,i,s0): # s marginal: near s in cell i, far s=s0+90 with s0 in cell i, stored under the s cell i+N
        c,s,P,Q,a,b=geo(r);S=s0 if k==0 else s0+mp.pi/2;dbt=1+(c*c-s*s)*mp.sin(S)*mp.cos(S)/(P(S)*Q(S));B=b(S);bp=(-B[1],B[0]);H=lambda t:c*a(t)[0]*bp[0]+s*a(t)[1]*bp[1]
        return dbt*((H(s0)-H(node(i))) if k==0 else -(H(node(i+1))-H(s0)))/4
    def qs(r,k,i,s0):
        c,s,P,Q,a,b=geo(r);sh=0 if k==0 else mp.pi/2;S=s0+sh;B0,B1,x=b(node(i)+sh),b(node(i+1)+sh),b(S);D=gap(B0,B1);dbt=1+(c*c-s*s)*mp.sin(S)*mp.cos(S)/(P(S)*Q(S));z=gap(B0,x) if k==0 else gap(x,B1);return mp.sin(z)/(1-mp.cos(D))*dbt
    R=mp.mpf(float(rho));bad=0;n=0
    def chk(iv_,x): 
        nonlocal bad,n;n+=1;bad+=not (mp.mpf(float(iv_.l))<=x<=mp.mpf(float(iv_.h)))
    for _ in range(12):
        i=int(rng.integers(0,2*N));d=int(rng.integers(-N,N));e,f=[int(z) for z in rng.integers(0,2,2)];fn=lambda r:kij(r,i,i+d,e,f);ix=(i,d+N,e,f)
        chk(q.kb.v[ix],fn(R));chk(q.kb.d[ix],mp.diff(fn,R));chk(q.kb.e[ix],mp.diff(fn,R,2))
    for _ in range(3):
        for k in (0,1):
            i=int(rng.integers(0,2*N));fn=lambda r:mp.quad(lambda t:mt(r,k,i,t),[node(i),(node(i)+node(i+1))/2,node(i+1)]);chk(mu[k][i],fn(R));chk(mj[k].v[i],fn(R));h=mp.mpf(10)**-12;a0,a1,a2=fn(R-h),fn(R),fn(R+h);chk(mj[k].d[i],(a2-a0)/(2*h));chk(mj[k].e[i],(a2-2*a1+a0)/h**2)
    for _ in range(12):
        for k,(A_,B_) in enumerate(((q.m,q.n),(q.mf,q.nf))):
            i=int(rng.integers(0,2*N));u=mp.mpf(float(rng.choice([1e-9,1e-4,.5,.9999,1-1e-9]) if rng.random()<.5 else rng.random()));t=node(i)+u*(node(i+1)-node(i))
            chk(IV(A_[1].v.l[i],A_[0].v.h[i]),mt(R,k,i,t)/pt(R,k,i,t));js=(i+k*N)%(2*N);chk(IV(B_[1].v.l[js],B_[0].v.h[js]),ms(R,k,i,t)/qs(R,k,i,t))
    return bad,n
# ---------- the resulting decomposition at the grid nodes, built from sign vectors ----------
def direct(w,rho):
    """explicit convex combination of f g^T for the 2N x 2N list of nodes; compares with c cos cos + s sin sin (floating point)"""
    N=w.N;n2=2*N;ce=w.ce;t=(rho-ce['r1'])/(ce['r2']-ce['r1']);g=w.g;q=Quant(g,rho,rho,2000);mid=lambda z:(z.l+z.h)/2;mu=mid(q.tri(0,False));muf=mid(q.tri(1,False));k=mid(q.kb.v)
    kk=k[:,N+1:].ravel();v=[w.CL[a]@kk-w.CM[a]@mu-w.C@(w.A@w.y[a]) for a in (0,1)];y=(1-t)*(w.y[0]+v[0])+t*(w.y[1]+v[1])
    P,S=ce['P'],ce['S'];W=((1-t)*P[4]+t*P[5])/UNIT;kd=np.r_[P[0],S[0]];ce_=np.r_[P[2],S[2]];pr=np.r_[P[1],S[1]];n=len(kd);wt=np.r_[W,y];fs=np.zeros((n,n2));gs=np.zeros((n,n2));used=np.zeros((n2,N))
    for z in range(n): fs[z],gs[z],_=signs(kd[z],ce_[z],n2)
    m=len(W)
    for z in range(m):
        p=P[1][z];cl=int(P[2][z,p]);tfirst=PARTY[P[0][z]][p]=='t'
        # t jump of the pair in cell cl mod N; near element if t comes first. which half turn the f jump sits in is read off from f
        fz=fs[z];i=next(i for i in (cl%n2,(cl+N)%n2) if fz[(i+1)%n2]*(-1 if i==n2-1 else 1)!=fz[i]);wt[z]*=mu[i] if tfirst else muf[i]
    df=(np.c_[fs[:,1:],-fs[:,:1]]-fs)/2;dg=(np.c_[gs[:,1:],-gs[:,:1]]-gs)/2;J=(df*wt[:,None]).T@dg     # signed jump mass per cell pair (s index mod 2N)
    F=(fs*wt[:,None]).T@gs;tot=wt.sum();mn=wt.min()
    co,si=mid(g.co)[:n2+1],mid(g.si)[:n2+1];c=1/np.sqrt(1+rho*rho);s=rho*c;Pn=np.sqrt(c*c*co**2+s*s*si**2);Qn=np.sqrt(s*s*co**2+c*c*si**2)
    a=np.c_[c*co/Pn,s*si/Pn];b=np.c_[Pn*co-Qn*si,Pn*si+Qn*co];E=c*np.outer(a[:,0],b[:,0])+s*np.outer(a[:,1],b[:,1]);M=(E[1:,1:]-E[:-1,1:]-E[1:,:-1]+E[:-1,:-1])/4   # K/4 mass of the cell pairs
    err=0.
    for i in range(n2):
        for j in range(n2):
            D=(j-i)%n2                     # s cell i+D, D<N: region B' (D>0); D>N: region B
            r=M[i,j]-J[i,j]
            if 0<D<N: err=max(err,abs(r));continue
            # single jump pairs: f changes sign at t (cell i), g at s (cell j)
            q_=-1. if (D>=N and j>i) else 1.;r*=q_       # then s = theta_j - 180 lies before t, both g and K change sign
            mn=min(mn,r);tot+=r;f=np.array([1. if x<=i else -1. for x in range(n2)]);h=np.array([1. if x<=j else -1. for x in range(n2)])
            F+=r*np.outer(f,q_*h)
    return err,float(np.abs(F-E[:-1,:-1]).max()),float(mn),float(tot)
# ---------- main ----------
def up2(x):
    """x rounded up to two significant digits"""
    u=10.**(math.floor(math.log10(x))-1);return (math.floor(x/u)+1)*u
def main():
    fn=os.path.join(HERE,'certificates.npz');CE=load(fn);CE.sort(key=lambda z:z['r1']);allok=True
    def claim(n,ok,txt):
        nonlocal allok;allok&=bool(ok);print('CLAIM %d: %s  %s'%(n,'PASS' if ok else 'FAIL',txt),flush=True)
    claim(1,claim1(),'jump table of the four walk types agrees with directly built sign functions, CHSH expression is 2 at all states, zero net of every jump in B\'')
    bad=n=0
    for k in sorted({0,len(CE)//2,len(CE)-1}):
        b,m=mptest(CE[k]['tau'],(CE[k]['r1']*CE[k]['r2'])**.5,k);bad+=b;n+=m
    claim(2,bad==0,'interval enclosures of k, mu, mu\', their first two derivatives and the end ratios contain the 50 digit values (%d of %d tests)'%(n-bad,n))
    ok=CE[-1]['r2']==1. and Fraction(CE[0]['r1'])<=RHO0 and all(CE[k]['r2']==CE[k+1]['r1'] for k in range(len(CE)-1));lam=0.;neg=9.;dl=0.;ns=0;keep=[];rng=np.random.default_rng(5);res=[]
    for k,ce in enumerate(CE):
        try: w=Window(ce);o,m,l,g,x=cover(w,ce['r1'],ce['r2'])
        except AssertionError as e: o,m,l,g,x=False,0,0,0,str(e)
        ok&=o;lam=max(lam,l);neg=min(neg,g);ns+=m;dl=max(dl,w.del_) if o else 9.
        if not o: print('  window',k,ce['r1'],ce['r2'],'failed at',x,flush=True)
        elif k%6==0 or k==len(CE)-1: res.append((ce['N'],)+direct(w,ce['r1']+(ce['r2']-ce['r1'])*float(rng.random())))
        if k%10==0: print('  window %d of %d: s/c in [%.6g, %.6g], N=%d, %d sub-windows, %.0f s'%(k+1,len(CE),ce['r1'],ce['r2'],ce['N'],m,time.time()-T0),flush=True)
        if k==len(CE)-1: keep=[w]
    claim(3,ok,'certificate conditions (C1)-(C5) hold for every s/c in [%s, 1]: %d windows, %d sub-windows, largest use of capacity <= %.4f, every corrected single walk weight >= %.4f times its uncorrected value, Neumann constant d <= %.1e'%(RHO0S,len(CE),ns,np.ceil(lam*1e4)/1e4,np.floor(neg*1e4)/1e4,up2(dl)))
    e1=max(r[1] for r in res);e2=max(r[2] for r in res);mn=min(r[3] for r in res);e3=max(abs(r[4]-1) for r in res)
    claim(4,e1<1e-6 and e2<1e-6 and mn>-1e-9 and e3<1e-6,'floating point rebuild at the grid nodes for %d values of s/c: max |E - sum w f g^T| = %.1e, smallest weight %.1e, |sum of weights - 1| = %.1e'%(len(res),e2,mn,e3))
    # negative controls
    w=keep[0];ce=dict(CE[-1]);ctl=[]
    P=list(ce['P']);W=P[4].copy();W[np.argmax(W)]+=1;P[4]=W;c2=dict(ce);c2['P']=tuple(P)
    try: Window(c2);ctl.append(False)
    except AssertionError as e: ctl.append('integer' in str(e))
    c3=dict(ce);c3['r1'],c3['r2']=ce['r1']*.7,ce['r2']*.7
    try: w3=Window(c3);ctl.append(not w3.test(c3['r1']*1.001,c3['r1']*1.002))
    except AssertionError: ctl.append(True)
    c4=dict(ce);S=list(ce['S']);S[4]=S[4]*40.;S[5]=S[5]*40.;c4['S']=tuple(S);x=.5*(ce['r1']+ce['r2'])
    try: w4=Window(c4);ctl.append(not w4.test(x,x*1.0001))
    except AssertionError: ctl.append(True)
    claim(5,all(ctl),'negative controls rejected: one pair weight changed by 2^-40, certificate used for s/c too small by 30 percent, single walk weights multiplied by 40: %s'%ctl)
    print('time %.0f s'%(time.time()-T0));return 0 if allok else 1
if __name__=='__main__': sys.exit(main())
