"""args: dir out F_maxdeg F_maxE P_maxdeg1 P_maxdeg P_maxE cmax [filter]"""
import sys;sys.path.insert(0,sys.argv[1]);from graph import *
from blocks import stabilizer_irreps
NPT=int(os.environ.get('NPT','90'));Pt=samples(NPT,np.random.default_rng(3));T3ON=int(os.environ.get('T3ON','1'));Vq=samples(80,np.random.default_rng(4))
G_=np.einsum('sai,saj->sij',Pt.conj(),Pt);PW=[np.ones_like(G_)]
for _ in range(9): PW.append(PW[-1]*G_)
def charges(s,cmax,fix):
    out=set()
    for c in itertools.product(range(-cmax,cmax+1),repeat=4):
        if sum(c)==s: out.add((c[0],)+tuple(sorted(c[1:],reverse=True)) if fix else tuple(sorted(c,reverse=True)))
    return sorted(out)
def indep(X,key,tol=1e-8):
    """independent rows, groups of equal key in increasing order, pivoted QR inside a group"""
    import scipy.linalg as sl
    keep=[];Q=np.zeros((X.shape[1],0));X=X/np.linalg.norm(X,axis=1,keepdims=True)
    for kv in sorted(set(key)):
        I=[i for i in range(len(X)) if key[i]==kv];Y=X[I].T
        for _ in range(2): Y=Y-Q@(Q.T@Y)
        if np.linalg.norm(Y,axis=0).max()<tol: continue
        q,r,p=sl.qr(Y,mode='economic',pivoting=True);k=int((abs(np.diag(r))>tol).sum());keep+=[I[j] for j in p[:k]];Q=np.hstack([Q,q[:,:k]])
    return sorted(keep)
def ampblock(a):
    kind,typ,c,md,mE=a;gs=amps(typ,c,md,mE) if typ==1 else amps3(c,md,mE)
    if not gs: return []
    gs.sort(key=str)
    ev=(lambda G,V:aeval(1,G,V)) if typ==1 else aeval3
    X=ev(gs,Vq);kp=indep(X,[(sum(g[1])+(0 if isinstance(g[0],int) else len(g[0][2])-1),) for g in gs]);gs=[gs[i] for i in kp];X=X[kp];n=len(gs);out=[];pin=np.linalg.pinv(X.T)
    act={}
    for d,L in stabilizer_irreps([(x,) for x in c],() if kind=='F' else (0,)):
        P=np.zeros((n,n))
        for s,t in L:
            if s not in act:
                im=[aperm3(g,s) if typ==2 else (1,aperm(g,s)) for g in gs];act[s]=pin@(ev([x[1] for x in im],Vq)*np.array([x[0] for x in im])[:,None]).T
            P+=act[s]*t*d/len(L)
        Y=X.T@P;u,s_,vt=np.linalg.svd(Y,full_matrices=False);r=int((s_>1e-8*max(s_[0],1e-6)).sum())
        if s_[0]<1e-8 or r==0: continue
        out.append(dict(kind=kind,typ=typ,c=c,gs=gs,tau=d,L=L,R=P@(vt[:r].T/s_[:r]),k=r))
    return out
def tabrow(key):   # S3-canonical key -> projected values, S3 average
    d=noadj(noadj(noadj({key:Fr(1)},1),2),3);v=0
    dd={}
    for k,c in d.items():
        for s in S3:
            q=kperm(k,s);dd[q]=dd.get(q,0)+c/6
    m={}
    for k,c in dd.items(): m[k]=m.get(k,0)+c
    d4=noadj({k:c for k,c in d.items()},0)
    return keval(m,Pt,PW),keval_s4(d4)
def keval_s4(d):
    dd={}
    for k,c in d.items():
        for s in S4: q=kperm(k,s);dd[q]=dd.get(q,0)+c/24
    return keval(dd,Pt[:40],[p[:40] for p in PW])
def build(specF,specP,cmax,flt=None,NP=12,verb=True):
    t0=time.time();jobs=[]
    for (typ,s) in [(1,1),(2,-1)]:
        for c in charges(s,cmax,0): jobs+= [('F',typ,c,m,e) for m,e in [specF[typ]]]
        for c in charges(s,cmax,1): jobs+= [('P',typ,c,m,e) for m,e in [specP[typ]]]
    if flt: jobs=[j for j in jobs if flt(j)]
    ctx=mp.get_context('fork')
    with ctx.Pool(NP) as p: R=[x for y in p.imap_unordered(ampblock,jobs,chunksize=1) for x in y]
    keys={};
    def kid(k):
        if k not in keys: keys[k]=len(keys)
        return keys[k]
    cc3=functools.lru_cache(None)(lambda k:canon(k,S3))
    coset=[tuple([z]+[x for x in range(4) if x!=z]) for z in range(4)];coset=[tuple(c.index(i) for i in range(4)) for c in coset]  # site z->0
    done={}
    for r in R:
        kk=(r['kind'],r['typ'],r['c'])
        if kk not in done:
            n=len(r['gs']);terms=[]
            for i,g in enumerate(r['gs']):
                for j,h in enumerate(r['gs']):
                    for co,key in (prod(1,g,h) if r['typ']==1 else prod3(g,h)):
                        if r['kind']=='P': terms.append((i,j,kid(cc3(key)),co))
                        else:
                            for z in coset: terms.append((i,j,kid(cc3(kperm(key,z))),co/4))
            done[kk]=np.array(terms)
        r['terms']=done[kk]
    kl=list(keys)
    if verb: print('blocks',len(R),sum(r['k'] for r in R),'max',max(r['k'] for r in R),'keys',len(kl),'%.0fs'%(time.time()-t0),flush=True)
    with ctx.Pool(NP) as p: tab=p.map(tabrow,kl,chunksize=20)
    T3=np.array([t[0] for t in tab]);T4=np.array([t[1] for t in tab])
    # targets
    eI=(-1,-1,(0,)*16);eQ=(0,0,(0,)*16);vI=tabrow(eI)[1]/81;vQ=tabrow(eQ)[0]/27
    def comp(T,uF):
        N=T/np.linalg.norm(T,axis=1,keepdims=True).clip(1e-9);u,w,vt=np.linalg.svd(N,full_matrices=False);k=w>1e-11*w[0];g=w[~k].max()/w[0] if (~k).any() else 0
        if verb: print('func',k.sum(),'of',T.shape,'gap %.1e %.1e'%(w[k].min()/w[0],g))
        return vt[k].T/w[k]*w[0]     # whitened functionals
    U3=comp(T3,0);usedF=np.unique(np.concatenate([r['terms'][:,2] for r in R if r['kind']=='F']).astype(int));U4=comp(T4[usedF],1)
    T3=T3@U3;T4=T4@U4;b=np.r_[np.zeros(U3.shape[1]),vI@U4];a=np.r_[vQ@U3,np.zeros(U4.shape[1])]
    if verb: print('I resid',0,'Q resid',0,'%.0fs'%(time.time()-t0),flush=True)
    TF=np.hstack([T3,T4]);TP=np.hstack([-T3,np.zeros_like(T4)])
    for r in R:
        n=len(r['gs']);t=r['terms'];W=np.zeros((n*n,TF.shape[1]));np.add.at(W,(t[:,0]*n+t[:,1]).astype(int),(TF if r['kind']=='F' else TP)[t[:,2].astype(int)]*t[:,3:4])
        W=W.reshape(n,n,-1);Q=np.einsum('ik,ijm->kjm',r['R'],W,optimize=True);Q=np.einsum('kjm,jl->mkl',Q,r['R'],optimize=True);r['T']=(Q+Q.transpose(0,2,1))/2;del r['terms']
    if verb: print('built %.0fs'%(time.time()-t0),flush=True)
    return dict(R=R,b=b,a=a)
def solve(D,sel=None,tol=1e-6,itmax=60,verb=True):
    from ipm import prep,ipm
    import threadpoolctl
    t=time.time()
    with threadpoolctl.threadpool_limits(1):
        R,T,b,C,c0,s=prep(D,sel);X,y,Z=ipm(T,b,C,itmax=itmax,tol=tol,verb=False)
    e=-b@y-c0;po=-sum((c*x).sum() for c,x in zip(C,X))-c0
    print('ETA primal %.8f dual %.8f gap to c %.2e'%(po,e,(3+5**.5)/8-e),'blocks',len(R),sum(r['k'] for r in R),'%.0fs'%(time.time()-t),flush=True);return R,X,y,Z,s
if __name__=='__main__':
    a=sys.argv[3:];fd=tuple(map(int,a[0]));sF=(fd,int(a[1]));sP=(tuple(map(int,a[2])),int(a[3]))
    D=build({1:sF,2:sF},{1:sP,2:sP},int(a[4]),NP=int(os.environ.get('NP','12')))
    if sys.argv[2]!='-': pickle.dump(D,open(sys.argv[2],'wb'),protocol=4)
    solve(D)
