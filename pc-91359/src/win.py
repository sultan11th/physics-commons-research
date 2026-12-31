"""Checker for: every matrix E_ij = c cos(alpha_i) cos(beta_j) + s sin(alpha_i) sin(beta_j) with c^2+s^2 <= 1 and
min(|c|,|s|) >= RHO0 max(|c|,|s|) (and the convex hull of these arcs with the points (+-1,0),(0,+-1)) is a convex combination of
sign matrices, for all finite lists of angles.  Notation and proofs: proof.md.  Data: certificates.npz.
Run: python3 -I verify.py   (numpy and mpmath, one core)"""
import os
for _v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_v,'1')
import sys,time,itertools
import numpy as np
T0=time.time()
UNIT=2.0**40      # pair weights are integers in units of 2^-40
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
            f=Flat(N,*P[:4],W.astype(float));assert f.exact_ok(U),'integer constraints';assert not f.R0.any() and not f.B0.any();w.F.append(Flat(N,*P[:4],W/U))
        i=np.arange(n2)[:,None,None,None];d=np.arange(1,N)[None,:,None,None];w.sel=((i*N+d)*4+2*np.arange(2)[None,None,:,None]+np.arange(2)[None,None,None]).ravel();E=len(w.sel);w.E=E
        ii,dd,ee,ff=[z.ravel() for z in np.broadcast_arrays(i,d,np.arange(2)[None,None,:,None],np.arange(2)[None,None,None])];jj=(ii+dd)%n2
        tk=ii*2+ee;sk=jj*2+ff;Kt=np.zeros((2*n2,E));Kt[tk,np.arange(E)]=1;Ks=np.zeros((2*n2,E));Ks[sk,np.arange(E)]=1;w.V=np.r_[Kt,Ks];Kf=Kt[0::2]+Kt[1::2]
        w.L=[];w.M=[]
        for f in w.F:
            R2=f.R2[w.sel];L=np.eye(E)-R2[:,n2:]@Kf-f.T[1][ii,dd,ff][:,None]*Kt[tk]-f.S[1][jj,dd,ee][:,None]*Ks[sk];w.L.append(L);w.M.append(R2[:,:n2]+R2[:,n2:])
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
        kw=fl(qw.kb.v).abs();mm=up(mw.v.abs());rn=max((np.abs(w.L[a])@kw+np.abs(w.M[a])@mm+w.As[a].abs()).max() for a in (0,1))*2
        e=w.Cs*(rn*w.del_*1.02);c=IV(np.where(w.act,dn(c.l-e),0.),np.where(w.act,up(c.h+e),0.))
        tx=[clip((IV(x)-IV(r1))/Dl) for x in (ra,rb)];ya=[clip(1.-t)*w.y[0]+t*w.y[1] for t in tx];ymin=np.minimum(ya[0].l,ya[1].l);ac=w.act;w.neg=((c.l+ymin)[ac]/ymin[ac]).min();w.parts=[float((np.abs(z)[ac]/ymin[ac]).max()) for z in (c0.abs(),H*c1.abs(),H*H/2*c2.abs())]
        ok1=bool(np.all(dn(ymin+c.l)[ac]>=0)) and bool(np.all(w.y[0]>=0) and np.all(w.y[1]>=0))
        # capacities: T(rho) = (use of B by all walks) - k as one function of rho, second order Taylor enclosure on the sub-window
        capix=lambda z:IV(z.l[ii,N-dd].ravel(),z.h[ii,N-dd].ravel());ii=np.arange(n2)[:,None];dd=np.arange(1,N)[None]
        def zz(Q,mjet,part,val=None):
            m=getattr(mjet,part) if val is None else val;kap=getattr(Q.kb,part)[:,N+1:].sum(3).sum(1);return (m,m+kap.sum(1))+tuple((getattr(x[0],part),getattr(x[1],part)) for x in (q_row(Q,nm) for nm in Q.rows))
        q_row=getattr;Z0,Z1,Z2=zz(q,mj,'v',mu),zz(q,mj,'d'),zz(qw,mw,'e');sl=lambda z:IV(z.l.ravel()[w.sel],z.h.ravel()[w.sel])
        t0=[sl(w.F[a].B(Z0))+w.By[a]+w.ub(a,fl(q.kb.v),mu)-w.BCy[a] for a in (0,1)];t1=[sl(w.F[a].dB(Z1))+w.ub(a,fl(q.kb.d),mj.d) for a in (0,1)];t2=[sl(w.F[a].dB(Z2))+w.ub(a,fl(qw.kb.e),mw.e) for a in (0,1)]
        s1=[t1[a]+hI*t2[a] for a in (0,1)];T0=om*t0[0]+th*t0[1]-capix(q.kb.v);T1=om*t1[0]+th*t1[1]+(t0[1]-t0[0])/Dl-capix(q.kb.d);T2=omw*t2[0]+thw*t2[1]+2.*((s1[1]-s1[0])/Dl)-capix(qw.kb.e)
        T=T0+hI*T1+IV(0.,up(H*H/2))*T2;eB=up((w.aB@e)*(1+1e-10));top=up(T.h+eB);cap=capix(q.kb.v+hI*q.kb.d+IV(0.,up(H*H/2))*qw.kb.e);assert np.all(cap.l>0);w.lam=float(1+(top/cap.h).max())
        return ok1 and bool(np.all(top<=0))
