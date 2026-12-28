import sys; sys.path.insert(0,'src'); from reduce1 import *
import reduce1
if __name__=='__main__':
    with Pool(12) as p: SS=p.map(smp,range(5000,5072),chunksize=6)
    reduce1.SS=SS; r=pickle.load(open('runs/red_new.pkl','rb'))
    def split2(M,rng):
        mean=M.mean(0); w,v=np.linalg.eigh(mean); print('spectrum gap',[ (w>10.**-k*w[-1]).sum() for k in range(4,16)])
        v=v[:,w>1e-10*w[-1]]; M=np.einsum('ai,nab,bj->nij',v,M,v,optimize=True); n=M.shape[1]
        H=np.tensordot(rng.normal(size=len(M)),M,1); e,z=np.linalg.eigh(H); H2=z.T@np.tensordot(rng.normal(size=len(M)),M,1)@z
        # connected components of the coupling graph between eigenspaces of H
        cl=[]; i=0
        while i<n:
            j=i
            while j<n and e[j]-e[i]<1e-9*np.abs(e).max(): j+=1
            cl.append((i,j)); i=j
        print('n',n,'clusters',np.unique([b-a for a,b in cl],return_counts=True))
        q=len(cl); C=np.array([[np.abs(H2[a:b,c:d]).max() for c,d in cl] for a,b in cl]); C/=C.max(); print('coupling hist',np.histogram(np.log10(C+1e-20),bins=range(-20,2))[0])
        import scipy.sparse.csgraph as g
        nc,lab=g.connected_components(C>1e-9); out=[]
        for k in range(nc):
            I=[cl[x] for x in np.where(lab==k)[0]]; m=I[0][1]-I[0][0]; 
            # aligned copy: start vector z[:,I0], propagate through H2
            a,b=I[0]; cols=[]; y=z[:,a]
            K=z.T@np.tensordot(rng.normal(size=len(M)),M,1)@y
            for (c,d) in I:
                x=K[c:d].copy(); x/=np.linalg.norm(x); cols.append(z[:,c:d]@x)
            out.append((v@np.array(cols).T,m))
        return out
    for k in range(15):
        o=split2(np.array([S[k] for S in SS]),np.random.default_rng(77+k)); print(TYPES[k],[(w.shape[1],m) for w,m in o]); r[k]=o
        # test: off-block residual = for multiplicity>1, W must span an invariant subspace
        M=SS[3][k]; print('  invariance',max(np.linalg.norm(M@w-w@(w.T@M@w))/np.linalg.norm(M) for w,_ in o))
    pickle.dump(r,open('runs/red_new.pkl','wb'))
