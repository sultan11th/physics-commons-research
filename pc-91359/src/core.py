import numpy as np
# ---------- interval arrays: tuples (lo,hi) ----------
dn=lambda x:np.nextafter(x,-np.inf);up=lambda x:np.nextafter(x,np.inf)
def I(x): x=np.asarray(x,float);return (x,x)
def add(a,b): return dn(a[0]+b[0]),up(a[1]+b[1])
def neg(a): return -a[1],-a[0]
def sub(a,b): return add(a,neg(b))
def mul(a,b):
    p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return dn(np.minimum(np.minimum(p[0],p[1]),np.minimum(p[2],p[3]))),up(np.maximum(np.maximum(p[0],p[1]),np.maximum(p[2],p[3])))
def inv(a):
    assert np.all(a[0]>0);return dn(1/a[1]),up(1/a[0])
def div(a,b): return mul(a,inv(b))
def sqrt(a):
    assert np.all(a[0]>=0);return dn(np.sqrt(a[0])),up(np.sqrt(a[1]))
def ix(a,k): return a[0][k],a[1][k]
def cat(a,b): return np.concatenate([a[0],b[0]]),np.concatenate([a[1],b[1]])
def scal(a,x): return mul(a,I(x))
def isum(a,axis):
    # rigorous sum: float sum plus n*eps*sum|.|
    n=a[0].shape[axis];e=(n+2)*2.3e-16;l,h=a[0].sum(axis),a[1].sum(axis);m=np.maximum(np.abs(a[0]),np.abs(a[1])).sum(axis)*e*1.01+1e-300;return l-m,h+m
class Quant:
    """all kernel quantities on a theta grid tau[0]=0<tau[1]<..<tau[N-1] (tan of the nodes), rho in [ra,rb]"""
    def __init__(q,tau,ra,rb,M=200):
        N=len(tau);q.N=N;t=I(np.asarray(tau,float));one=I(np.ones(N));cs=inv(sqrt(add(one,mul(t,t))));sn=mul(t,cs)
        # nodes 0..4N-1 over 360 degrees plus one extra
        co=cat(cat(cat(cs,neg(sn)),neg(cs)),sn);si=cat(cat(cat(sn,cs),neg(sn)),neg(cs));co=cat(co,ix(co,slice(0,1)));si=cat(si,ix(si,slice(0,1)))
        # exact zeros/ones at the axis nodes
        for k,(x,y) in enumerate([(1,0),(0,1),(-1,0),(0,-1),(1,0)]):
            for v,z in ((co,x),(si,y)): v[0][k*N]=z;v[1][k*N]=z
        r=(np.float64(ra),np.float64(rb));c=inv(sqrt(add(I(1.),mul(r,r))));s=mul(r,c)
        c2,s2=mul(c,c),mul(s,s);csx=mul(c,s);C=sub(c2,s2);q.c,q.s=c,s
        x2,y2=mul(co,co),mul(si,si);x2=(np.maximum(x2[0],0),x2[1]);y2=(np.maximum(y2[0],0),y2[1])
        P=sqrt(add(mul(c2,x2),mul(s2,y2)));Q=np.roll(P[0][:-1],-N),np.roll(P[1][:-1],-N);Q=cat(Q,ix(Q,slice(0,1)));q.P,q.Q,q.co,q.si=P,Q,co,si
        n4=4*N;i=np.arange(n4)
        cd=lambda a,b:add(mul(ix(co,a),ix(co,b)),mul(ix(si,a),ix(si,b)));sd=lambda a,b:sub(mul(ix(si,a),ix(co,b)),mul(ix(co,a),ix(si,b)))  # cos,sin(th_a-th_b)
        Cd,Sd=cd(i+1,i),sd(i+1,i);q.Cd,q.Sd=Cd,Sd
        Pi,Pj,Qi,Qj=ix(P,i),ix(P,i+1),ix(Q,i),ix(Q,i+1);PP=mul(Pi,Pj)
        # alpha increments: sin = cs*sin(dth)/(PP'), cos = (c^2 co co' + s^2 si si')/(PP')
        dota=add(mul(c2,mul(ix(co,i),ix(co,i+1))),mul(s2,mul(ix(si,i),ix(si,i+1))));q.ta=div(mul(csx,Sd),add(PP,dota));q.omca=div(sub(PP,dota),PP)
        dotb=add(add(PP,mul(Qi,Qj)),I(np.zeros(n4)));dotb=mul(dotb,Cd);x=mul(sub(mul(Qi,Pj),mul(Pi,Qj)),Sd);dotb=add(dotb,x)
        crb=add(mul(add(PP,mul(Qi,Qj)),Sd),mul(sub(mul(Pi,Qj),mul(Qi,Pj)),Cd));q.tb=div(crb,add(I(np.ones(n4)),dotb));q.omcb=mul(crb,q.tb)
        # omca more stably: sin*tan(half)
        q.omca=mul(div(mul(csx,Sd),PP),q.ta)
        # node kernel Kh[i,j], i in 0..2N, j=i+d-(N), stored by j index mod 4N with sign from lift (exact since 360 periodic)
        a=np.arange(4*N+1)[:,None];b=np.arange(4*N+1)[None]
        cD=add(mul(ix(co,a),ix(co,b)),mul(ix(si,a),ix(si,b)));sD=sub(mul(ix(si,a),ix(co,b)),mul(ix(co,a),ix(si,b)))
        q.Kh=mul(mul(csx,inv(ix(P,a))),add(mul(ix(P,b),cD),mul(ix(Q,b),sD)))
        # F(a_i,b_j)= <T'a_i,b_j>, T'a=P u+(g/P) w, g=-C sin cos
        g=neg(mul(C,mul(co,si)));q.g=g;gP=div(g,P)
        Fm=lambda a,b:add(mul(ix(P,b),add(mul(ix(P,a),cd(b,a)),mul(ix(gP,a),sd(b,a)))),mul(ix(Q,b),sub(mul(ix(gP,a),cd(b,a)),mul(ix(P,a),sd(b,a)))))
        q.F=Fm
        n2=2*N
        i=np.arange(n2);qt=lambda a:scal(a,.25)
        hh=neg(g)   # <Tu,Tw> with T=diag(s,c): (c^2-s^2) sin cos = -g
        def rat(p0,q0,h,sd_,cd_,qe,pref):
            # sup = limit d->0 , inf = value at the full cell
            U=add(p0,div(h,q0));L_=add(p0,div(sub(mul(q0,cd_),qe),sd_));return mul(pref,U)[1],mul(pref,L_)[0]
        om=qt(ix(q.omca,i));sd_,cd_=ix(Sd,i),ix(Cd,i)
        q.m=rat(ix(P,i+1),ix(Q,i+1),ix(hh,i+1),sd_,cd_,ix(Q,i),mul(om,ix(P,i+1)))
        q.mf=rat(ix(P,i),ix(Q,i),neg(ix(hh,i)),sd_,cd_,ix(Q,i+1),mul(om,ix(P,i)))
        def mass(p,qv,h,pref,sdv,cdv):
            # int over the cell of (unit mass end density) * ratio, ratio decreasing in d, C(d)=1-cos(alpha gap) increasing
            tn=div(sdv,cdv);x=np.linspace(0,1,M+1)[None]*(tn[0]*(1-1e-15))[:,None];X=(x.copy(),x.copy());X[0][:,-1]=tn[0];X[1][:,-1]=tn[1]
            r1=inv(sqrt(add(I(1.),mul(X,X))));sx=mul(X,r1);ex=lambda v:(v[0][:,None],v[1][:,None]);p,qv,h,pref=map(ex,(p,qv,h,pref))
            q2=add(sub(mul(mul(qv,qv),mul(r1,r1)),scal(mul(h,mul(sx,r1)),2.)),mul(mul(p,p),mul(sx,sx)));qt_=sqrt(q2);p2=sub(I(1.),q2);pt=sqrt(p2)
            G=add(p,div(sub(scal(mul(h,r1),2.),mul(mul(p,p),sx)),add(mul(qv,r1),qt_)));rho=mul(pref,G)
            sa=div(mul(csx,sx),mul(p,pt));sa2=mul(sa,sa);sa2=(np.maximum(sa2[0],0),sa2[1]);Cc=div(sa2,add(I(1.),sqrt(sub(I(1.),sa2))));dC=sub(ix(Cc,(slice(None),slice(1,None))),ix(Cc,(slice(None),slice(0,-1))));dC=(np.maximum(dC[0],0),dC[1])
            tot=ix(Cc,(slice(None),-1));hi=isum(mul(ix(rho,(slice(None),slice(0,-1))),dC),1);lo=isum(mul(ix(rho,(slice(None),slice(1,None))),dC),1)
            return div(lo,tot)[0],div(hi,tot)[1]
        q.mu=mass(ix(P,i+1),ix(Q,i+1),ix(hh,i+1),mul(om,ix(P,i+1)),sd_,cd_);q.muf=mass(ix(P,i),ix(Q,i),neg(ix(hh,i)),mul(om,ix(P,i)),sd_,cd_)
        # s side: dual norm vh(b)=PQ-g=|T^2 b|
        vh=sub(mul(P,Q),g);bx=sub(mul(P,co),mul(Q,si));by=add(mul(P,si),mul(Q,co));s4,c4=mul(s2,s2),mul(c2,c2);dv=mul(sub(c4,s4),mul(bx,by))  # <T^2 b,T^2 Jb>
        omb=qt(ix(q.omcb,np.arange(4*N)));sb=mul(ix(q.tb,np.arange(4*N)),I(np.ones(4*N)));tb2=mul(sb,sb);sbn=div(scal(sb,2.),add(I(1.),tb2));cbn=div(sub(I(1.),tb2),add(I(1.),tb2))
        F0=Fm(i,i);q.n=(mul(ix(omb,i),sub(F0,div(ix(dv,i),ix(vh,i))))[1],mul(ix(omb,i),add(F0,div(sub(mul(ix(vh,i),ix(cbn,i)),ix(vh,i+1)),ix(sbn,i))))[0])
        # far: s in cell j=i+N, t from s-90 to th_{i+1}
        j=i+N;F1=neg(Fm(i+1,j+1));nfU=mul(ix(omb,j),add(F1,div(ix(dv,j+1),ix(vh,j+1))))[1];nfL=mul(ix(omb,j),add(F1,div(sub(mul(ix(vh,j+1),ix(cbn,j)),ix(vh,j)),ix(sbn,j))))[0]
        q.nf=(np.roll(nfU,N),np.roll(nfL,N))
        # sign of K on the triangles: tan(dth_i) < P/Q at the smallest value in the cell
        Pmin=np.minimum(P[0][i],P[0][i+1]);Qmax=np.maximum(Q[1][i],Q[1][i+1]);assert np.all(up(sd_[1]*Qmax)<dn(cd_[0]*Pmin)),'triangle sign'
        # blocks k[i,d+N-1? ] : kb[i,d,e,f] for s cell i+d, d=-(N-1)..N-1 stored at d+N
        ii=np.arange(n2)[:,None,None,None];dd=np.arange(-N,N)[None,:,None,None];e=np.arange(2)[None,None,:,None];f=np.arange(2)[None,None,None]
        jj=(ii+dd)%n4;K=ix(q.Kh,(ii+e,jj+f));q.kb=qt(mul(mul(ix(q.ta,ii+0*dd+0*e+0*f),ix(q.tb,jj+0*e+0*f)),K))
        q.kap=isum(isum(ix(q.kb,(slice(None),slice(N+1,None))),3),1)
        J=np.arange(n2)[:,None];D=np.arange(1,N)[None];z=isum(ix(q.kb,((J-D)%n2,D+N)),2) if False else isum((q.kb[0][(J-D)%n2,D+N],q.kb[1][(J-D)%n2,D+N]),2)
        q.lam=isum(z,1)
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
    def Bp(q,Q):
        """enclosure of the p x q part on B' : [i,D,e,f]"""
        N=q.N;n2=2*N;fac=cat(Q.mu,Q.muf);r=isum(mul(I(q.R2),(fac[0][None],fac[1][None])),1) if False else matvec(q.R2,fac)
        r=add(r,I(q.R0));r=(r[0].reshape(n2,N,2,2),r[1].reshape(n2,N,2,2))
        r=add(r,mul(I(q.T[1][:,:,None,:]),(Q.kap[0][:,None,:,None],Q.kap[1][:,None,:,None])))
        # s in a far pair: n'=n+lam q ; index by j=i+D
        i=np.arange(n2)[:,None];D=np.arange(N)[None];j=(i+D)%n2;S=q.S[1][j,D]   # [i,D,e]
        lam=(Q.lam[0][j],Q.lam[1][j]);return add(r,mul(I(S[:,:,:,None]),(lam[0][:,:,None,:],lam[1][:,:,None,:])))
    def B(q,Q):
        """upper bound on B: [i,D,e,f], s=i-D"""
        N=q.N;n2=2*N;fac=cat(Q.mu,Q.muf);r=add(matvec(q.B2,fac),I(q.B0))[1].reshape(n2,N,2,2).copy()
        for nf,(b,e) in enumerate(((Q.m,0),(Q.mf,1))):
            r[:,:,e,:]=up(r[:,:,e,:]+up(up(q.BTp[nf]*b[0][:,None,None])-dn(q.BTm[nf]*b[1][:,None,None])))
        i=np.arange(n2)[:,None];D=np.arange(N)[None];j=(i-D)%n2
        for nf,(b,f) in enumerate(((Q.n,1),(Q.nf,0))):
            r[:,:,:,f]=up(r[:,:,:,f]+up(up(q.BSp[nf][j,D]*b[0][j][:,:,None])-dn(q.BSm[nf][j,D]*b[1][j][:,:,None])))
        return r
def matvec(M,v):
    """enclosure of M v, M exact float matrix, v interval vector"""
    mid=(v[0]+v[1])/2;rad=up(np.maximum(v[1]-mid,mid-v[0]));A=np.abs(M);y=M@mid;e=(M.shape[1]+4)*2.3e-16;r=(A@rad)*(1+4*e)+(A@np.abs(mid))*e*1.01+1e-300;return dn(y-r),up(y+r)
