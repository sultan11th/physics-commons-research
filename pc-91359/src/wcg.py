import numpy as np,sys,itertools,scipy.sparse as sp,time
from scipy.optimize import linprog
sys.path.insert(0,'work')
from walk_lp import SEQ,PARTY,pairinfo
import walk_lp
SEQ['Y']='U'*6;PARTY['Y']='ststst'
np.set_printoptions(linewidth=220,precision=4,suppress=True)
def nodes(phi,N,mix=1.0,X=1.0):
    s=np.sin(phi);x=np.linspace(0,np.pi/2,400001);d=1/(x+X*s)+1/(np.pi/2-x+X*s)+mix;w=np.r_[0,np.cumsum((d[1:]+d[:-1])/2)];w/=w[-1]
    return np.interp(np.arange(N+1)/N,w,x)
class Geo:
    def __init__(g,phi,th):
        c,s=np.cos(phi),np.sin(phi);N=len(th)-1;g.N=N;g.phi=phi;g.th=th
        full=np.concatenate([th[:N]+k*np.pi/2 for k in range(-2,5)]);g.off=2*N  # index 0 -> off
        P=np.hypot(c*np.cos(full),s*np.sin(full));Q=np.hypot(c*np.sin(full),s*np.cos(full))
        a=np.stack([c*np.cos(full),s*np.sin(full)])/P;b=np.stack([P*np.cos(full)-Q*np.sin(full),P*np.sin(full)+Q*np.cos(full)])
        ah=np.stack([-a[1],a[0]]);bh=np.stack([-b[1],b[0]]);g.Kh=c*ah[0][:,None]*bh[0]+s*ah[1][:,None]*bh[1]
        g.ta=np.tan(np.arccos(np.clip((a[:,1:]*a[:,:-1]).sum(0),-1,1))/2);g.tb=np.tan(np.arccos(np.clip((b[:,1:]*b[:,:-1]).sum(0),-1,1))/2)
        g.c,g.s=c,s
    def k(g,i,e,j,f): o=g.off;return .25*g.ta[i+o]*g.tb[j+o]*g.Kh[i+e+o,j+f+o]
    def kblock(g,i,j): return np.array([[g.k(i,e,j,f) for f in (0,1)] for e in (0,1)])
    def dens(g,t,s):
        c,S=g.c,g.s;P=lambda x:np.hypot(c*np.cos(x),S*np.sin(x));Q=lambda x:np.hypot(c*np.sin(x),S*np.cos(x));C=c*c-S*S
        return .25*c*c*S*S/P(t)**3*(1+C*np.sin(2*s)/2/P(s)/Q(s))*(P(s)*np.cos(t-s)+Q(s)*np.sin(t-s))
    def bounds(g):
        # ratios of m, m', n, n' to p0,p1,q1,q0 (sup, inf)
        N=g.N;G=np.polynomial.legendre.leggauss(12);r={k:np.zeros((2,2*N)) for k in ('m','mf','n','nf')}
        c,S=g.c,g.s;th=np.concatenate([g.th[:N]+k*np.pi/2 for k in range(4)]);P=lambda x:np.hypot(c*np.cos(x),S*np.sin(x));Q=lambda x:np.hypot(c*np.sin(x),S*np.cos(x));C=c*c-S*S
        al=lambda x:np.arctan2(S*np.sin(x),c*np.cos(x));be=lambda x:x+np.arctan2(Q(x),P(x))
        for i in range(2*N):
            l,h=th[i],th[i+1];x=l+(h-l)*(np.arange(41)+.5)/41
            da=lambda y:np.angle(np.exp(1j*(al(y))));D=np.angle(np.exp(1j*(al(h)-al(l))));u=np.angle(np.exp(1j*(al(x)-al(l))));al1=c*S/P(x)**2
            p1=np.sin(u)/(1-np.cos(D))*al1;p0=np.sin(D-u)/(1-np.cos(D))*al1
            E=be(h)-be(l);v=be(x)-be(l);bp=1+C*np.sin(2*x)/2/P(x)/Q(x);q1=np.sin(v)/(1-np.cos(E))*bp;q0=np.sin(E-v)/(1-np.cos(E))*bp
            I=lambda f,A,B:((B-A)/2)*sum(w*f((A+B)/2+(B-A)/2*z) for z,w in zip(*G))
            m=I(lambda y:g.dens(x,y),x,h);mf=I(lambda y:-g.dens(x,y),l+np.pi/2,x+np.pi/2);n=I(lambda y:g.dens(y,x),l,x);nf=I(lambda y:-g.dens(y,x+np.pi/2),x,h)
            for k,z,p in (('m',m,p0),('mf',mf,p1),('n',n,q1)): r[k][:,i]=(z/p).max(),(z/p).min()
            be2=be(h+np.pi/2)-be(l+np.pi/2);v=be(x+np.pi/2)-be(l+np.pi/2);xx=x+np.pi/2;bp=1+C*np.sin(2*xx)/2/P(xx)/Q(xx);q0=np.sin(be2-v)/(1-np.cos(be2))*bp
            r['nf'][:,(i+N)%(2*N)]=(nf/q0).max(),(nf/q0).min()
            z,wz=np.polynomial.legendre.leggauss(16);X=(l+h)/2+(h-l)/2*z
            r.setdefault('mu',np.zeros(2*N))[i]=((h-l)/2*wz*I(lambda y:g.dens(X,y),X,h)).sum()
            r.setdefault('muf',np.zeros(2*N))[i]=((h-l)/2*wz*I(lambda y:-g.dens(X,y),l+np.pi/2,X+np.pi/2)).sum()
        return r
PAT={'Z':[p for k in range(4) for p in itertools.combinations([(0,1),(1,2),(2,3),(3,4),(4,5)],k) if len(set(sum(p,())))==2*k],'Y':[((0,1),(2,3),(4,5))],'A':[(),((0,1),)],'B':[(),((0,1),)]}
def columns(N,kinds='ZYAB'):
    # yields groups: kind, pattern, arrays: cell[ncol,6], typ[ncol,6] (0,1 = end types, 2 = near pair, 3 = far pair)
    out=[]
    for K in kinds:
        for pat in PAT[K]:
            el=[];used=set(sum(pat,()));j=0
            while j<6:
                if any(j==p[0] for p in pat): el.append((j,j+1));j+=2
                else: el.append((j,));j+=1
            r=len(el);combs=np.array(list(itertools.combinations(range(1,N),r-1)),int).reshape(-1,r-1)
            combs=np.c_[np.zeros(len(combs),int),combs];C=(combs[None]+np.arange(2*N)[:,None,None]).reshape(-1,r)
            singles=[q for q in range(r) if len(el[q])==1];E=np.array(list(itertools.product((0,1),repeat=len(singles))),int).reshape(2**len(singles),len(singles))
            nC,nE=len(C),len(E);cell=np.zeros((nC*nE,6),int);typ=np.zeros((nC*nE,6),int)
            CC=np.repeat(C,nE,0);EE=np.tile(E,(nC,1))
            for q,x in enumerate(el):
                for y in x: cell[:,y]=CC[:,q]
                if len(x)==2: typ[:,list(x)]=2 if PARTY[K][x[0]]=='t' else 3
                else: typ[:,x[0]]=EE[:,singles.index(q)]
            out.append((K,pat,cell,typ))
    return out
class Model:
    def __init__(M,g):
        M.g=g;N=g.N;M.N=N;n2=2*N
        M.kap=np.zeros((n2,2));M.lam=np.zeros((n2,2))
        for i in range(n2):
            for d in range(1,N): M.kap[i]+=g.kblock(i,i+d).sum(1)
            for d in range(1,N): M.lam[i]+=g.kblock(i-d,i).sum(0)
        M.bd=g.bounds()
        # rows: Bp: (i,d-1,3,3); near i ; far i ; then ineq (i,d-1,2,2)
        M.nB=n2*(N-1)*9;M.nT=2*n2;M.nI=n2*(N-1)*4
        rhs=np.zeros((n2,N-1,3,3));cap=np.zeros((n2,N-1,2,2))
        for i in range(n2):
            for d in range(1,N): rhs[i,d-1,:2,:2]=g.kblock(i,i+d);cap[i,d-1]=g.kblock(i,i-d)
        b=M.bd;mu,muf=b['mu'],b['muf'];mufs=np.roll(muf,N);M.rhs=np.r_[rhs.ravel(),mu,muf];M.cap=cap;b['m']=b['m']/mu;b['mf']=b['mf']/muf;b['n']=b['n']/mu;b['nf']=b['nf']/mufs
        # expansion matrices for t types 0..3 -> (p0,p1,m), s types
        M.Et=np.zeros((n2,4,3));M.Es=np.zeros((n2,4,3))
        for E,k,m0,m1 in ((M.Et,M.kap,mu,muf),(M.Es,M.lam,mu,mufs)):
            E[:,0,0]=1;E[:,1,1]=1;E[:,2,2]=1;E[:,3,2]=m0/m1;E[:,3,0]=k[:,0]/m1;E[:,3,1]=k[:,1]/m1
        b=M.bd
        def F(q,near,far,ne,fe):
            E=np.zeros((n2,4,2));E[:,0,0]=1;E[:,1,1]=1;E[:,2,ne]=b[near][q];E[:,3,fe]=b[far][q];return E
        M.Ut,M.Lt=F(0,'m','mf',0,1),F(1,'m','mf',0,1);M.Us,M.Ls=F(0,'n','nf',1,0),F(1,'n','nf',1,0)
        M.info={K:pairinfo(K) for K in 'ZYAB'}
    def pairs(M,K,pat,cell,typ):
        W,res=M.info[K];N=M.N;n2=2*N
        for (a,b),(fl,sg) in res.items():
            if any(set((a,b))==set(p) for p in pat):
                yield 'tri',(cell[:,a]+N*W[a][1])%n2,PARTY[K][min(a,b)]=='t',None,None,None,fl,sg;continue
            i=cell[:,a]+N*W[a][1];j=cell[:,b]+N*W[b][1];d=(j-i)%N;i=i%n2;j=j%n2
            yield 'full',i,j,d,typ[:,a],typ[:,b],fl,sg
    def build(M,groups,sel):
        # sel: list of index arrays per group ; returns Aeq, Aub (sparse)
        R=[];C=[];V=[];R2=[];C2=[];V2=[];off=0;N=M.N;n2=2*N
        for (K,pat,cell,typ),ix in zip(groups,sel):
            if len(ix)==0: continue
            ce,ty=cell[ix],typ[ix];cols=off+np.arange(len(ix));off+=len(ix)
            for q in M.pairs(K,pat,ce,ty):
                if q[0]=='tri':
                    _,i,near,_,_,_,fl,sg=q;assert fl==0 and sg==(1 if near else -1),(K,pat,fl,sg,near)
                    R.append(M.nB+i+(0 if near else n2));C.append(cols);V.append(np.ones(len(cols)));continue
                _,i,j,d,ta,sb,fl,sg=q
                if fl==0:
                    X=M.Et[i,ta][:,:,None]*M.Es[j,sb][:,None,:]*sg;base=(i*(N-1)+d-1)*9
                    for x in range(3):
                        for y in range(3): R.append(base+3*x+y);C.append(cols);V.append(X[:,x,y])
                else:
                    X=(M.Ut[i,ta][:,:,None]*M.Us[j,sb][:,None,:]) if sg>0 else -(M.Lt[i,ta][:,:,None]*M.Ls[j,sb][:,None,:])
                    dd=N-d;base=(i*(N-1)+dd-1)*4
                    for x in range(2):
                        for y in range(2): R2.append(base+2*x+y);C2.append(cols);V2.append(X[:,x,y])
        f=lambda R,C,V,n:sp.csc_matrix((np.concatenate(V),(np.concatenate(R),np.concatenate(C))),shape=(n,off))
        A=f(R,C,V,M.nB+M.nT);B=f(R2,C2,V2,M.nI);A.eliminate_zeros();B.eliminate_zeros();return A,B
    def price(M,groups,yeq,yub):
        # returns reduced costs list: c - y'A with c=0
        N=M.N;n2=2*N;Y=yeq[:M.nB].reshape(n2,N-1,3,3);T=yeq[M.nB:];U=yub.reshape(n2,N-1,2,2)
        I=np.arange(n2)[:,None];Dd=np.arange(1,N)[None];J=(I+Dd)%n2
        D1=np.einsum('iax,idxy,idby->idab',M.Et,Y,M.Es[J]);J2=(I-Dd)%n2
        Dp=np.einsum('iax,idxy,idby->idab',M.Ut,U,M.Us[J2]);Dm=np.einsum('iax,idxy,idby->idab',M.Lt,U,M.Ls[J2]);out=[]
        for K,pat,cell,typ in groups:
            v=np.zeros(len(cell))
            for q in M.pairs(K,pat,cell,typ):
                if q[0]=='tri': v+=T[q[1]+(0 if q[2] else n2)];continue
                _,i,j,d,ta,sb,fl,sg=q
                v+= sg*D1[i,d-1,ta,sb] if fl==0 else (Dp if sg>0 else -Dm)[i,N-d-1,ta,sb]
            out.append(-v)
        return out
def solve(phi,N,maxit=40,kinds='ZYAB',th=None,verbose=1,seed=0,nadd=3000):
    rng=np.random.default_rng(seed);g=Geo(phi,nodes(phi,N) if th is None else th);M=Model(g);gr=columns(N,kinds)
    kmin=min(M.cap.min(),1);
    sizes=[len(x[2]) for x in gr];tot=sum(sizes)
    sel=[np.sort(rng.choice(n,min(n,max(200,int(6000*n/tot)+200)),replace=False)) for n in sizes]
    t0=time.time();ne=M.nB+M.nT;capv=M.cap.ravel();R=1-None if False else None
    scale=np.r_[np.repeat(np.maximum(np.abs(M.rhs[:M.nB].reshape(-1,9)).max(1),1e-300),9),np.ones(M.nT)]
    for it in range(maxit):
        A,B=M.build(gr,sel);n=A.shape[1]
        big=30.
        S=sp.diags(np.ones(ne));Aeq=sp.hstack([A,S,-S,sp.csc_matrix((ne,1))]).tocsc();Aub=sp.hstack([B,sp.csc_matrix((M.nI,2*ne)),sp.csc_matrix(-capv[:,None])]).tocsc()
        cost=np.r_[np.zeros(n),np.full(2*ne,big),1.]
        # triangle artificial cost scaled by triangle mass is ignored
        r=linprog(cost,A_ub=Aub,b_ub=np.zeros(M.nI),A_eq=Aeq,b_eq=M.rhs,bounds=[(0,None)]*(n+2*ne)+[(0,None)],method='highs-ipm' if n>4000 else 'highs')
        if r.x is None: print('fail',r.message);return
        art=r.x[n:n+2*ne].sum();lam=r.x[-1]
        rc=M.price(gr,r.eqlin.marginals,r.ineqlin.marginals);mn=min(x.min() for x in rc)
        if verbose: print(f'it {it} n {n} obj {r.fun:.5f} art {art:.2e} lam {lam:.4f} minrc {mn:.2e} t {time.time()-t0:.1f}',flush=True)
        if mn>-1e-7: break
        # keep columns with small reduced cost, add most negative
        allrc=np.concatenate(rc);k=min(nadd,(allrc<-1e-8).sum());thr=np.partition(allrc,k-1)[k-1]
        x=r.x[:n];p=0;new=[]
        for q,ix in enumerate(sel):
            xx=x[p:p+len(ix)];p+=len(ix);keep=ix[(xx>1e-12)|(rc[q][ix]<.02)] if len(ix) else ix
            new.append(np.union1d(keep,np.nonzero(rc[q]<=thr)[0]))
        sel=new
    return M,gr,sel,r,art,lam
if __name__=='__main__':
    solve(float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else 40)
