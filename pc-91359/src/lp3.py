import sys;sys.path.insert(0,'work');from wcg import *
class M3:
    def __init__(M,phi,th):
        g=Geo(phi,th);N=g.N;n2=2*N;M.N=N;M.g=g;b=g.bounds();mu,muf=b['mu'],b['muf'];M.mu,M.muf,M.b=mu,muf,b
        k=np.zeros((n2,2*N,2,2))  # k[i,d] block for s cell i+d-N .. d index 0..2N-1 => d-N
        for i in range(n2):
            for d in range(-N+1,N): k[i,d+N]=g.kblock(i,i+d)
        M.kb=k;M.kap=k[:,N+1:].sum((1,3));M.lam=np.zeros((n2,2))
        for j in range(n2):
            for d in range(1,N): M.lam[j]+=k[(j-d)%n2,d+N].sum(0)
        # rows: equality index  E(i,d,x,y) x,y in 0..2 ; ineq I(i,d,x,y) d=1..N-1 (s=i-d)
        M.nB=n2*(N-1)*9;M.nT=2*n2;M.nI=n2*(N-1)*4
        rhs=np.zeros((n2,N-1,3,3));rhs[:,:,:2,:2]=k[:,N+1:];cap=np.stack([k[:,N-d] for d in range(1,N)],1)
        M.rhs=np.r_[rhs.ravel(),np.ones(M.nT)];M.cap=cap.ravel()
        M.Et=np.zeros((n2,4,3));M.Es=np.zeros((n2,4,3))
        for E,kk in ((M.Et,M.kap),(M.Es,M.lam)):
            E[:,0,0]=1;E[:,1,1]=1;E[:,2,2]=1;E[:,3,2]=1;E[:,3,:2]=kk/2;E[:,2,:2]=-kk/2
        def F(q,near,far,ne,fe):
            E=np.zeros((n2,4,2));E[:,0,0]=1;E[:,1,1]=1;E[:,2,ne]=b[near][q];E[:,3,fe]=b[far][q];return E
        M.Ut,M.Lt=F(0,'m','mf',0,1),F(1,'m','mf',0,1);M.Us,M.Ls=F(0,'n','nf',1,0),F(1,'n','nf',1,0)
        M.info={K:pairinfo(K) for K in 'ZYAB'}
        # mirror folding
        i=np.arange(n2)[:,None,None,None];d=np.arange(1,N)[None,:,None,None];x=np.arange(3)[None,None,:,None];y=np.arange(3)[None,None,None];sw=np.array([1,0,2])
        r=((i*(N-1)+d-1)*9+3*x+y);rm=((((-1-i)%n2)*(N-1)+(N-d)-1)*9+3*sw[x]+sw[y]);f=np.minimum(r,rm).ravel()
        ii=np.arange(n2);tri=np.r_[M.nB+ii,M.nB+(-1-ii)%n2]
        sgn=np.r_[np.where((r<=rm).ravel(),1.,-1.),np.ones(2*n2)];f=np.r_[f,tri];M.ue,M.fe=np.unique(f,return_inverse=True)
        x=np.arange(2)[None,None,:,None];y=np.arange(2)[None,None,None]
        # B pair (i, i-d): mirror t cell -1-i, s cell N-1-(i-d): diff t-s = -1-i-N+1+i-d = -N-d = -(N+d) => shift 2N: N-d
        r=((i*(N-1)+d-1)*4+2*x+y);rm=((((-1-i)%n2)*(N-1)+(N-d)-1)*4+2*(1-x)+(1-y));f=np.minimum(r,rm).ravel();M.ui,M.fi=np.unique(f,return_inverse=True)
        M.Fe=sp.csr_matrix((sgn,(M.fe,np.arange(len(M.fe)))));M.Fi=sp.csr_matrix((np.ones(len(M.fi)),(M.fi,np.arange(len(M.fi)))))
    def pairs(M,K,pat,cell,typ):
        W,res=M.info[K];N=M.N;n2=2*N;fac=None
        if pat:
            (a,b),=pat;ta=a if PARTY[K][a]=='t' else b;near=ta==a;i0=(cell[:,ta]+N*W[ta][1])%n2;fac=(M.mu if near else M.muf)[i0]
        for (a,b),(fl,sg) in res.items():
            if pat and set((a,b))==set(pat[0]): yield 'tri',i0,near,None,None,None,fl,sg,None;continue
            i=cell[:,a]+N*W[a][1];j=cell[:,b]+N*W[b][1];d=(j-i)%N
            inv=pat and (a in pat[0] or b in pat[0])
            yield 'full',i%n2,j%n2,d,typ[:,a],typ[:,b],fl,sg,(None if (inv or not pat) else fac)
    def build(M,groups,sel):
        R=[];C=[];V=[];R2=[];C2=[];V2=[];off=0;N=M.N;n2=2*N
        for (K,pat,cell,typ),ix in zip(groups,sel):
            if len(ix)==0: continue
            ce,ty=cell[ix],typ[ix];cols=off+np.arange(len(ix));off+=len(ix)
            for q in M.pairs(K,pat,ce,ty):
                if q[0]=='tri':
                    R.append(M.nB+q[1]+(0 if q[2] else n2));C.append(cols);V.append(np.ones(len(cols)));continue
                _,i,j,d,ta,sb,fl,sg,fac=q;fac=1. if fac is None else fac[:,None,None]
                if fl==0:
                    X=M.Et[i,ta][:,:,None]*M.Es[j,sb][:,None,:]*sg*fac;base=(i*(N-1)+d-1)*9
                    for x in range(3):
                        for y in range(3): R.append(base+3*x+y);C.append(cols);V.append(X[:,x,y])
                else:
                    X=((M.Ut[i,ta][:,:,None]*M.Us[j,sb][:,None,:]) if sg>0 else -(M.Lt[i,ta][:,:,None]*M.Ls[j,sb][:,None,:]))*fac
                    base=(i*(N-1)+N-d-1)*4
                    for x in range(2):
                        for y in range(2): R2.append(base+2*x+y);C2.append(cols);V2.append(X[:,x,y])
        f=lambda R,C,V,n:sp.csc_matrix((np.concatenate(V),(np.concatenate(R),np.concatenate(C))),shape=(n,off))
        return f(R,C,V,M.nB+M.nT),f(R2,C2,V2,M.nI)
    def price(M,groups,yeq,yub):
        N=M.N;n2=2*N;Y=yeq[:M.nB].reshape(n2,N-1,3,3);T=yeq[M.nB:];U=yub.reshape(n2,N-1,2,2)
        I=np.arange(n2)[:,None];Dd=np.arange(1,N)[None];J=(I+Dd)%n2;J2=(I-Dd)%n2
        D1=np.einsum('iax,idxy,idby->idab',M.Et,Y,M.Es[J],optimize=True);Dp=np.einsum('iax,idxy,idby->idab',M.Ut,U,M.Us[J2],optimize=True);Dm=np.einsum('iax,idxy,idby->idab',M.Lt,U,M.Ls[J2],optimize=True);out=[]
        for K,pat,cell,typ in groups:
            v=np.zeros(len(cell))
            for q in M.pairs(K,pat,cell,typ):
                if q[0]=='tri': v+=T[q[1]+(0 if q[2] else n2)];continue
                _,i,j,d,ta,sb,fl,sg,fac=q;z=sg*D1[i,d-1,ta,sb] if fl==0 else (Dp if sg>0 else -Dm)[i,N-d-1,ta,sb]
                v+=z if fac is None else z*fac
            out.append(-v)
        return out
def norms(M,groups):
    N=M.N;n2=2*N;se=1/np.abs(M.rhs[:M.nB].reshape(n2,N-1,9)).max(2);sb=1/M.cap.reshape(n2,N-1,4).min(2);out=[]
    mm=np.ones((n2,4));mm[:,2]=M.mu;mm[:,3]=M.muf;mn=np.ones((n2,4));mn[:,2]=M.mu;mn[:,3]=np.roll(M.muf,N)
    for K,pat,cell,typ in groups:
        v=np.full(len(cell),1. if pat else 0.)
        for q in M.pairs(K,pat,cell,typ):
            if q[0]=='tri': continue
            _,i,j,d,ta,sb_,fl,sg,fac=q;z=(se[i,d-1] if fl==0 else sb[i,N-d-1])*mm[i,ta]*mn[j,sb_]
            if fac is not None: z=z*fac
            v+=z if (fl==0 or sg>0) else .3*z
        out.append(v)
    return out
def groups3(N): return [x for x in columns(N,'ZYA') if len(x[1])<=1]
def cg3(phi,N,tmax=50,mix=1.0,th=None,start=6000,nadd=4000,seed=0,big=3.,verbose=1,lamstop=.7,init=None,crit=1e-6,base=None,keepc=.6):
    rng=np.random.default_rng(seed);t0=time.time();th=nodes(phi,N,mix) if th is None else th;M=M3(phi,th);gr=groups3(N);sizes=[len(x[2]) for x in gr];tot=sum(sizes)
    z=np.repeat(np.abs(M.rhs[:M.nB].reshape(-1,9)).max(1),9).reshape(-1,3,3);z[:,2,:]=1;z[:,:,2]=1;sc=np.r_[z.ravel(),M.rhs[M.nB:]];ne=len(M.ue);ni=len(M.ui);rs=1/sc[M.ue];ci=1/M.cap[M.ui];shift=np.zeros(ne);bsh=np.zeros(ni)
    if base:
        nr0=norms(M,gr);bsel,bx=base(M,gr,nr0,rng);bA,bB=M.build(gr,bsel);shift=M.Fe@(bA@bx);bsh=M.Fi@(bB@bx);M.base=(bsel,bx)
    be=rs*(M.Fe@M.rhs-shift);cp=ci*(M.Fi@M.cap);cs=np.median(M.cap)
    nr=norms(M,gr);sel=init or [np.sort(rng.choice(n,min(n,150+int(start*n/tot)),replace=False,p=(v**-1.5)/(v**-1.5).sum())) for n,v in zip(sizes,nr)];it=0;pairg=np.array([len(x[1])>0 for x in gr])
    Se=sp.diags(rs)@M.Fe;Si=sp.diags(ci)@M.Fi
    while True:
        A,B=M.build(gr,sel);n=A.shape[1];csv=np.concatenate([1/v[ix] for ix,v in zip(sel,nr)]);S=sp.diags(csv)
        Aeq=sp.hstack([Se@A@S,sp.eye(ne),-sp.eye(ne),sp.csc_matrix((ne,1))]).tocsc();Aub=sp.hstack([Si@B@S,sp.csc_matrix((ni,2*ne)),sp.csc_matrix(-cp[:,None])]).tocsc()
        r=linprog(np.r_[np.zeros(n),np.full(2*ne,big),1.],A_ub=Aub,b_ub=-ci*bsh,A_eq=Aeq,b_eq=be,bounds=[(0,None)]*(n+2*ne+1),method='highs-ipm',options=dict(time_limit=max(5,tmax+15-(time.time()-t0))))
        if r.x is None: print(phi,N,'none',r.message,flush=True);return None
        art=r.x[n:-1].sum();lam=r.x[-1]
        rc=M.price(gr,Se.T@r.eqlin.marginals,Si.T@r.ineqlin.marginals);rc=[x/v for x,v in zip(rc,nr)];mn=min(x.min() for x in rc);neg=sum((x<-crit).sum() for x in rc);it+=1
        if verbose: print('phi',phi,'N',N,'it',it,'n',n,'art',round(art,5),'lam',round(lam,4),'minrc',round(mn,3),'neg',neg,'t',round(time.time()-t0,1),flush=True)
        if (art<1e-7 and lam<lamstop) or mn>-crit or time.time()-t0>tmax: return M,gr,sel,r.x[:n]*csv,art,lam,Se.T@r.eqlin.marginals,Si.T@r.ineqlin.marginals
        x=r.x[:n];p=0;new=[];allrc=np.concatenate(rc);k=min(nadd,neg);thr=np.partition(allrc,k-1)[k-1];pr=min(1,nadd/max(neg,1))
        for q,ix in enumerate(sel):
            xx=x[p:p+len(ix)];p+=len(ix);keep=ix[(xx>1e-10)|(rc[q][ix]<keepc)] if len(ix) else ix
            m=rc[q]<-crit;w=np.clip(rc[q]/mn,0,1);rand=np.nonzero(m&(rng.random(len(m))<pr*w*3))[0]
            new.append(np.union1d(np.union1d(keep,np.nonzero(rc[q]<=thr)[0][:nadd]),rand))
        sel=new
if __name__=='__main__': cg3(float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),mix=float(sys.argv[4]),lamstop=float(sys.argv[5]))
