import sys;sys.path.insert(0,'work');from gen import *
S40=2.0**40
def expand(M,gr,sel,x,N):
    kind=[];pair=[];cell=[];typ=[];w=[]
    for g,ix,p0 in zip(gr,sel,np.r_[0,np.cumsum([len(z) for z in sel])]):
        if len(ix)==0: continue
        K,pat,c,t=g;xx=x[p0:p0+len(ix)];m=xx>0;c,t,xx=c[ix][m],t[ix][m],xx[m]/2;n=len(c);pr=pat[0][0] if pat else -1
        kind.append(np.full(n,KC[K]));pair.append(np.full(n,pr));cell.append(c);typ.append(t);w.append(xx)
        o=[1,0,5,4,3,2] if K=='A' else [5,4,3,2,1,0];c2=-1-c[:,o]+2*N
        if K=='A': c2[:,2:]+=N
        t2=t[:,o];t2=np.where(t2<2,1-t2,t2);c2=c2-(c2[:,:1]//(2*N))*(2*N)
        kind.append(np.full(n,3 if K=='A' else 1));pair.append(np.full(n,-1 if pr<0 else (0 if K=='A' else 4-pr)));cell.append(c2);typ.append(t2);w.append(xx)
    r=[np.concatenate(z) for z in (kind,pair,cell,typ,w)];r[3]=np.where(r[3]<2,r[3],0);return r
def merge(kind,pair,cell,typ,w):
    # canonical zero type on pair jumps, merge duplicates
    typ=typ.copy();p=np.nonzero(pair>=0)[0];typ[p,pair[p]]=0;typ[p,pair[p]+1]=0
    key=np.c_[kind,pair,cell,typ];u,inv_=np.unique(key,axis=0,return_inverse=True);w2=np.bincount(inv_.ravel(),w);return u[:,0],u[:,1],u[:,2:8],u[:,8:14],w2
def integerize(N,kind,pair,cell,typ,w):
    """pair walks -> integer weights (units 2^-40) satisfying the triangle constraints exactly"""
    n=len(kind);n2=2*N;W=np.zeros(n,dtype=object);grp=np.zeros(n,int);rows=[None]*n
    for q in range(n):
        k,p=kind[q],pair[q];ti=si=None;tab=core.TAB[k];first=core.PARTY[k][p]=='t';ta,sb=(p,p+1) if first else (p+1,p);R=[]
        for (a,b,sa,s_b,fl,sg) in tab:
            i=cell[q,a]+N*sa;j=cell[q,b]+N*s_b
            if a==ta and b==sb: grp[q]=i%n2;R.append((('tri',0 if first else 1),1));continue
            if fl!=0: continue
            if a==ta: R.append((('T',(j-i)%N,typ[q,b]),sg))
            elif b==sb: R.append((('S',(j-i)%N,typ[q,a]),sg))
        # s constraint is per s location cell: near s=i, far s=i+N
        rows[q]=R
    # near pairs: s cell i ; far pairs: s cell i+N -> S constraints couple N_i with F_{i-N}
    sg_=np.array([((grp[q]+(0 if core.PARTY[kind[q]][pair[q]]=='t' else N))%n2) for q in range(n)])
    ids={};A=[]
    for q in range(n): A.append({ids.setdefault((r[0],)+((grp[q],) if r[0][0]=='T' else (sg_[q],) if r[0][0]=='S' else (grp[q],)),len(ids)):r[1] for r in rows[q]})
    rhs={v:(2**40 if k[0][0]=='tri' else 0) for k,v in ids.items()}
    order=np.argsort(-w);piv={};basis=[];red={}
    # exact elimination over the integers/fractions, sparse columns: find a basis among the largest weights
    elim=[]  # list of (pivot row, dict column normalised)
    for q in order:
        c={k:Fr(v) for k,v in A[q].items()}
        for r,col in elim:
            if r in c and c[r]!=0:
                f=c[r]
                for k,v in col.items():
                    z=c.get(k,0)-f*v
                    if z==0: c.pop(k,None)
                    else: c[k]=z
        if c:
            r=max(c,key=lambda k:abs(c[k]));f=c[r];elim.append((r,{k:v/f for k,v in c.items()}));basis.append(q)
        if len(basis)==len(ids): break
    nb=np.ones(n,bool);nb[basis]=False
    res={k:Fr(v) for k,v in rhs.items()}
    for q in np.nonzero(nb)[0]:
        W[q]=5040*0+64*int(round(w[q]*2**34))
        for k,v in A[q].items(): res[k]-=v*W[q]
    # solve basis system exactly
    B=[{k:Fr(v) for k,v in A[q].items()} for q in basis];cols=list(range(len(basis)))
    import collections
    rowsm=collections.defaultdict(dict)
    for z,c in enumerate(B):
        for k,v in c.items(): rowsm[k][z]=v
    eq=[(dict(rowsm[k]),res[k]) for k in ids.values()];sol={};done=[]
    active=eq
    for z in cols:
        pv=None
        cand=[e for e in active if z in e[0]]
        if not cand: raise ValueError('rank')
        pv=min(cand,key=lambda e:len(e[0]));active=[e for e in active if e is not pv];f=pv[0][z];pv=({k:v/f for k,v in pv[0].items()},pv[1]/f);done.append((z,pv));new=[]
        for e in active:
            if z in e[0]:
                g=e[0][z];d=dict(e[0])
                for k,v in pv[0].items():
                    y=d.get(k,0)-g*v
                    if y==0: d.pop(k,None)
                    else: d[k]=y
                e=(d,e[1]-g*pv[1])
            new.append(e)
        active=new
    assert all(not e[0] and e[1]==0 for e in active),'inconsistent'
    for z,(c,r) in reversed(done): sol[z]=r-sum(v*sol[k] for k,v in c.items() if k!=z)
    for z,q in enumerate(basis):
        assert sol[z].denominator==1 and sol[z]>=0,(sol[z],w[q]);W[q]=int(sol[z])
    return W
def make(rho,N,tmax=60,eta=.01,nb=2500,lamstop=.7,seed=0,verbose=1,keepc=.6,nadd=8000):
    phi=np.arctan(rho);th=nodes(phi,N,0);o=cg3(phi,N,tmax,th=th,lamstop=lamstop,nadd=nadd,verbose=verbose,seed=seed,base=base_maker(nb,eta),keepc=keepc)
    if o is None: return None
    M,gr,sel,x,art,lam,_,_=o
    if art>1e-6: return None
    x=np.where(x>1e-13,x,0);a=expand(M,gr,sel,x,N);b=expand(M,gr,M.base[0],M.base[1],N)
    al=[np.concatenate([u,v]) for u,v in zip(a,b)];p=al[1]>=0
    P=merge(*[u[p] for u in al]);S=merge(*[u[~p] for u in al]);W=integerize(N,*P);k=np.array([z>0 for z in W]);P=tuple(u[k] for u in P[:4])+(W[k].astype(np.int64),)
    return dict(N=N,rho=rho,tau=np.tan(th[:N]),P=P,S=S,lam=lam)
class Check:
    def __init__(q,ce):
        q.ce=ce;N=ce['N'];P,S=ce['P'],ce['S'];q.f1=core.Flat(N,*P[:4],P[4].astype(float));assert q.f1.exact_ok(S40),'integer constraints'
        q.f1=core.Flat(N,*P[:4],P[4]/S40);q.f2=core.Flat(N,*S[:4],S[4]);n=len(S[4]);q.N=N
        # contribution matrices of the single walks: rows B' and B
        n2=2*N;kind,pair,cell,typ,wt=S;R=[];C=[];V=[];R2=[];C2=[];V2=[]
        for k in range(4):
            sel=np.nonzero(kind==k)[0]
            for (a,b,sa,sb,fl,sg) in core.TAB[k]:
                i=cell[sel,a]+N*sa;j=cell[sel,b]+N*sb;d=(j-i)%N;D=d if fl==0 else N-d;r=((i%n2)*N+D)*4+2*typ[sel,a]+typ[sel,b]
                (R if fl==0 else R2).append(r);(C if fl==0 else C2).append(sel);(V if fl==0 else V2).append(np.full(len(sel),float(sg)))
        nr=n2*N*4;q.A=np.zeros((nr,n));np.add.at(q.A,(np.concatenate(R),np.concatenate(C)),np.concatenate(V));q.B=np.zeros((nr,n));np.add.at(q.B,(np.concatenate(R2),np.concatenate(C2)),np.concatenate(V2))
        q.use=np.nonzero(q.A.any(1))[0];D=wt**2;A=q.A[q.use];sc=1/np.sqrt((A**2@D));G=(A*D)@A.T;G=G*sc[:,None]*sc[None];lamv,U=np.linalg.eigh(G);k=lamv>1e-9*lamv[-1];q.rank=k.sum();q.gap=(lamv[k].min(),abs(lamv[~k]).max() if (~k).any() else 0)
        q.C=(D[:,None]*A.T)*sc[None]@(U[:,k]/lamv[k])@U[:,k].T*sc[None]
    def test(q,ra,rb):
        N=q.N;Q=core.Quant(q.ce['tau'],ra,rb);n2=2*N;i=np.arange(n2)[:,None];D=np.arange(N)[None]
        k=(Q.kb[0][:,N:],Q.kb[1][:,N:]);r=core.sub(core.sub(k,q.f1.Bp(Q)),core.I(q.f2.R0.reshape(n2,N,2,2)));r=(r[0].copy(),r[1].copy());r[0][:,0]=0;r[1][:,0]=0
        rr=(r[0].ravel()[q.use],r[1].ravel()[q.use]);c=core.matvec(q.C,rr);mid=(rr[0]+rr[1])/2;ac=np.abs(q.A[q.use]@(q.C@mid)-mid).max()/np.abs(mid).max()
        y=c[0]+q.ce['S'][4];neg_=(c[0]/q.ce['S'][4]).min();y=(q.ce['S'][4]+c[0],q.ce['S'][4]+c[1])
        b=q.f1.B(Q).ravel()+core.matvec(q.B,y)[1];cap=np.zeros((n2,N,2,2));cap[:,1:]=Q.kb[0][:,N-np.arange(1,N)];cap=cap.ravel();m=np.repeat((np.tile(np.arange(N),n2)>0),4)
        return neg_,(b[m]/cap[m]).max(),ac,(rr[1]-rr[0]).max()/cap[m].mean(),np.abs(mid).max()/cap[m].mean()
if __name__=='__main__':
    import time
    rho,N,eta,nb=float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]);t=time.time();ce=make(rho,N,60,eta,nb,verbose=0)
    if ce is None: print('no cert',rho,N);sys.exit()
    print('rho',rho,'N',N,'lam',ce['lam'],'pairs',len(ce['P'][4]),'single',len(ce['S'][4]),'t',round(time.time()-t,1));q=Check(ce);print('rank',q.rank,'of',len(q.use),'expected',8*N*(N-1)-8*N+1,'gap',q.gap,'t',round(time.time()-t,1))
    for f in (0,1e-3,3e-3,1e-2,2e-2,-1e-2): t=time.time();print(f,[float('%.3g'%z) for z in q.test(rho*(1+f),rho*(1+f))],'width',[float('%.3g'%z) for z in q.test(rho*(1+f),rho*(1+f+2e-4))],round(time.time()-t,2))
