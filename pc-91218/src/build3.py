"""generic builder. args: dir out maxD Fdegs Pdegs ; degs like 2222,3222 (F: up to S4; P: first digit site 1, rest up to S3)"""
import sys,os;sys.path.insert(0,sys.argv[1]);os.environ['OMP_NUM_THREADS']='1'
from blocks import *
import blocks,time,pickle,multiprocessing as mp
def Pharm(mons,n):
    """list over y of projector removing the adjoint component"""
    I=np.eye(len(mons));out=[]
    for y in range(1,5):
        d=n[y-1]
        if d==0: out.append(I);continue
        K=Kmat(mons,y,d)
        # eigenvalue on component (k,k) of Sym^d x Sym^d*: contraction then loop insertion
        # C C^T type operator: eigenvalue = (d-k)(d+k+2)/d^2
        ev=[(d-k)*(d+k+2)/d**2 for k in range(d+1)]
        P=I
        for k in range(d+1):
            if k!=1: P=P@(K-ev[k]*I)/(ev[1]-ev[k])
        out.append(I-P)
    return out
def perms(kind): return [p for p in itertools.permutations(range(4)) if kind=='F' or p[0]==0]
def degdata(a):
    kind,n,Pt,seed=a
    cf='cache/%s%s_%d.npz'%(kind,''.join(map(str,n)),len(Pt))
    if os.path.exists(cf): z=np.load(cf,allow_pickle=True);return kind,n,z['V'],z['Pinv'],int(z['r']),z['M3'],(z['M4'] if kind=='F' else None)
    r=degdata0(a);np.savez(cf,V=r[2],Pinv=r[3],r=r[4],M3=r[5],M4=0 if r[6] is None else r[6]);return r
def degdata0(a):
    kind,n,Pt,seed=a
    mons=margins((1,)+n);N=len(mons)
    S=max(40,int(N*1.25/18)+25);rng=np.random.default_rng(seed);V=samples(S,rng);A=ri(evmon(mons,V));g=A@A.T;w,Q=np.linalg.eigh(g);k=w>1e-11*w[-1]
    if k.sum()<N: assert 18*S>k.sum()+30
    Pinv=(Q[:,k]/w[k])@(Q[:,k].T@A);h=Pharm(mons,n)
    E=lambda ps:sum(ri(evmon(mons,Pt[:,:,list(p)])) for p in ps)/len(ps)     # n x values: avg monomial at common points
    def herm(X): # values -> hermitian part
        m=X.shape[1]//2;Y=(X[:,:m]+1j*X[:,m:]).reshape(len(X),-1,3,3);Y=(Y+Y.conj().transpose(0,1,3,2))/2;return ri(Y)
    if kind=='F':
        rows3=herm(E(perms('F')))     # S4-averaged function values, but projection of components must be done after averaging
        # component projection commutes with permutation only when all sites are treated alike: do marginal projection per permutation
        M3=0
        for z in range(4):   # z = site of f sitting at position 0
            P=np.eye(N)
            for y in range(4):
                if y!=z: P=P@h[y]
            M3=M3+(sum(ri(evmon(mons,Pt[:,:,list(p)])) for p in perms('F') if p[z]==0).T@P)
        M3=herm((M3/24).T).T;P=h[0]@h[1]@h[2]@h[3];M4=(rows3.T@P)
        return kind,n,V,Pinv,k.sum(),M3,M4
    P=h[1]@h[2]@h[3];M3=herm(E(perms('P'))).T@P
    return kind,n,V,Pinv,k.sum(),M3,None
def work(arg):
    kind,ty=arg;ch=[p-q for p,q in ty]
    if FAM and (sum(ch) not in (1,-1) or max(map(abs,ch))>FAM): return []
    fixed=() if kind=='F' else (0,);n=tuple(p+q for p,q in ty);V,M=DD[kind,n]
    res,dims=sector(ty,V,maxD);out_=[]
    for w,D,H,vals in res:
        if FAM and (sum(ch),D,int(w[0]-w[1])) not in ((1,1,0),(-1,3,0)): continue
        for d,L in stabilizer_irreps(ty,fixed):
            P=sum(t_*(H.T@siteperm(H,dims,s)) for s,t_ in L)*d/len(L);P=(P+P.T)/2;e,Q=np.linalg.eigh(P);R=Q[:,e>.5];k=R.shape[1]
            if k==0: continue
            A=np.einsum('mk,mdsc->kdsc',R,vals,optimize=True);T=np.empty((M.shape[0],k,k));B=A.transpose(0,2,3,1)
            for i in range(k):
                f=np.einsum('scm,lsem->lsce',B[i],B.conj(),optimize=True).reshape(k,-1);T[:,i,:]=M@np.concatenate([f.real,f.imag],1).T
            T=(T+T.transpose(0,2,1))/2
            out_.append(dict(kind=kind,n=n,ty=ty,lam=tuple(int(x) for x in w),D=D,tau=d,L=L,HR=sp.csr_matrix(np.where(abs(H@R)>1e-13,H@R,0)),T=T,k=k))
    return out_
FAM=int(os.environ.get('FAM','0'))
def types(n,fixfirst):
    s=set()
    for ty in itertools.product(*[[(p,d-p) for p in range(d+1)] for d in n]):
        so=lambda x:tuple(sorted(x,key=lambda t:(t[0]+t[1],t)));s.add((ty[0],)+so(ty[1:]) if fixfirst else so(ty))
    return sorted(s)
if __name__=='__main__':
    t=time.time();out=sys.argv[2];maxD=int(sys.argv[3]);dg=lambda s:[tuple(map(int,x)) for x in s.split(',')]
    Fd,Pd=dg(sys.argv[4]),dg(sys.argv[5]);rng=np.random.default_rng(77);Pt=samples(int(sys.argv[6]),rng);os.makedirs('cache',exist_ok=True)
    ctx=mp.get_context('fork')
    import threadpoolctl,zlib
    with threadpoolctl.threadpool_limits(int(os.environ.get('NP','12'))): dd=[degdata(('F',n,Pt,zlib.crc32(repr(n).encode()))) for n in Fd]+[degdata(('P',n,Pt,7+zlib.crc32(repr(n).encode()))) for n in Pd]
    print('degdata',[(x[0],x[1],x[3].shape,int(x[4])) for x in dd],'%.0fs'%(time.time()-t),flush=True)
    def span(Ms):
        G=0;Y=np.hstack([M@np.random.default_rng(1).normal(size=(M.shape[1],min(M.shape[1],900)))/np.linalg.norm(M,2) for M in Ms])
        u,s,_=np.linalg.svd(Y,full_matrices=False);r=(s>1e-8*s[0]).sum();print('func space',r,'of',len(s),'gap',s[r-1]/s[0],s[r]/s[0] if r<len(s) else 0);return u[:,:r].T
    C3=span([x[5] for x in dd]);C4=span([x[6] for x in dd if x[0]=='F'])
    # targets
    vI=np.broadcast_to(np.eye(3)/81,(len(Pt),3,3)).astype(complex);vQ=np.einsum('sa,sb->sab',Pt[:,:,0],Pt[:,:,0].conj())/27
    b=np.concatenate([np.zeros(len(C3)),C4@ri(vI[None])[0]]);a=np.concatenate([C3@ri(vQ[None])[0],np.zeros(len(C4))])
    DD={}
    for kind,n,V,Pinv,_,M3,M4 in dd:
        DD[kind,n]=(V,np.vstack([C3@M3,C4@M4])@Pinv if kind=='F' else np.vstack([-C3@M3,np.zeros((len(C4),M3.shape[1]))])@Pinv)
    del dd
    jobs=[('F',ty) for n in Fd for ty in types(n,0)]+[('P',ty) for n in Pd for ty in types(n,1)]
    jobs.sort(key=lambda j:-np.prod([math.comb(p+2,2)*math.comb(q+2,2) for p,q in j[1]]))
    with ctx.Pool(int(os.environ.get("NP","12"))) as p: R=[x for y in p.imap_unordered(work,jobs,chunksize=1) for x in y]
    print('blocks',len(R),sum(r['k'] for r in R),'max',sorted(r['k'] for r in R)[-6:],'%.0fs'%(time.time()-t));pickle.dump(dict(R=R,b=b,a=a),open(out,'wb'),protocol=4)
