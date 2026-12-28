"""Sum-of-squares bound on the torus with symmetry reduction. F(u) = sum over x,y of (d p-1)^2, |u_k|=1.
basis: monomials u^e, sum e = 0. mode 'full': |e|_1 <= 4. mode 'gauge': degree <= 2 after setting the central phase to 1.
symmetries: charge sum k e_k mod 4, reversal e->rev e, conjugation e->-e.
usage: sos2.py d mode iterations [outfile [wall_seconds]]"""
import sys, itertools, time, numpy as np, scipy.sparse as sp
from math import comb
def kraw(d):
    n=d-1; C=np.zeros((d,d))
    for r in range(d):
        for k in range(d):
            C[r,k]=sum((-1)**i*comb(k,i)*comb(n-k,r-i) for i in range(r+1))*(comb(n,k)/(2.0**n*comb(n,r)))**.5
    return C
def monos(d,mode):
    E=set(); z=[0]*d
    def add(*pm):
        e=z[:]
        for k,s in pm: e[k]+=s
        E.add(tuple(e))
    R=range(d)
    add()
    for a in R:
        for b in R: add((a,1),(b,-1))
    if mode=='full':
        for a in R:
            for b in range(a,d):
                for c in R:
                    for f in range(c,d): add((a,1),(b,1),(c,-1),(f,-1))
    if mode=='gauge':
        m=(d-1)//2
        for a in R:
            for b in R: add((a,1),(b,1),(m,-1),(m,-1)); add((a,-1),(b,-1),(m,1),(m,1))
    return sorted(E)
def setup(d,mode):
    E=np.array(monos(d,mode),dtype=np.int64); k=np.arange(d); ch=(E@k)%4
    base=1<<4
    W=np.array([base**i for i in range(d)],dtype=object) if d>15 else np.array([base**i for i in range(d)],dtype=np.int64)
    enc=lambda e: e@W      # injective for |e_i|<8
    def canon(e): 
        r=e[...,::-1]; return np.minimum(np.minimum(enc(e),enc(-e)),np.minimum(enc(r),enc(-r)))
    ops={'i':lambda e:e,'r':lambda e:e[...,::-1],'n':lambda e:-e,'rn':lambda e:-e[...,::-1]}
    spaces=[(0,['i','r','n','rn'],1),(2,['i','r','n','rn'],1),(1,['i','rn'],2)]
    blocks=[]; ents=[]
    for q,H,mult in spaces:
        Eq=E[ch==q]
        can=np.stack([enc(ops[h](Eq)) for h in H]).min(0)
        rep=Eq[enc(Eq)==can]
        chars=[(1,1,1,1),(1,1,-1,-1),(1,-1,1,-1),(1,-1,-1,1)] if len(H)==4 else [(1,1),(1,-1)]
        fixed=np.stack([(ops[h](rep)==rep).all(1) for h in H])  # |H| x n
        for chi in chars:
            ok=np.ones(len(rep),bool)
            for a,h in enumerate(H):
                if chi[a]==-1: ok&=~fixed[a]
            R=rep[ok]; st=fixed[:,ok].sum(0)
            if len(R)==0: continue
            blocks.append(dict(q=q,H=H,chi=chi,mult=mult,R=R,st=st))
    keys=[]
    for B in blocks:
        R=B['R']; n=len(R); B['keys']=[]
        for h in B['H']:
            hf=ops[h](R)
            B['keys'].append(canon(hf[None,:,:]-R[:,None,:]).ravel())
        keys+=[np.unique(x) for x in B['keys']]
    U=np.unique(np.concatenate(keys)); nc=len(U)
    for B in blocks:
        n=len(B['R']); nrm=1/np.sqrt(np.outer(B['st'],B['st'])).ravel()
        rows=np.concatenate([np.searchsorted(U,x) for x in B['keys']])
        cols=np.tile(np.arange(n*n),len(B['H'])); val=np.concatenate([c*nrm for c in B['chi']])
        T=sp.csr_matrix((val,(rows,cols)),shape=(nc,n*n)); T.sum_duplicates(); T.eliminate_zeros()
        B['T']=T; B['Tt']=T.T.tocsr(); B['n']=n; del B['keys']
    # objective coefficients by class
    C=kraw(d); b=np.zeros(nc)
    prs=[(a,c) for a in range(d) for c in range(d) if a!=c]
    Z=np.zeros((len(prs),d),int)
    for i,(a,c) in enumerate(prs): Z[i,a]+=1; Z[i,c]-=1
    Q=np.array([[C[r,a]*C[r,c] for a,c in prs] for r in range(d)]); G=Q.T@Q
    cq=(Z@k)%4; dif=(cq[None,:]-cq[:,None])%4
    G=G*np.where(dif==0,2.,0.)
    ky=canon(Z[None,:,:]-Z[:,None,:]).ravel(); ii=np.searchsorted(U,ky)
    keep=G.ravel()!=0; b=np.bincount(ii[keep],weights=G.ravel()[keep],minlength=nc)
    zero=int(np.searchsorted(U,0)) if 0 in U else None
    return blocks,b,zero,U,E
def solve(d,mode,iters,tol=1e-8,verbose=True,wall=1e9):
    t=time.time(); blocks,b,zero,U,E=setup(d,mode); nc=len(b)
    A=lambda X: sum(B['mult']*(B['T']@x.ravel()) for B,x in zip(blocks,X))
    cnt=sum(B['mult']*np.asarray(B['T'].multiply(B['T']).sum(1)).ravel() for B in blocks)
    mask=np.ones(nc,bool); mask[zero]=False
    I=[np.eye(B['n']) for B in blocks]
    if verbose: print('d',d,mode,'monomials',len(E),'blocks',[B['n'] for B in blocks],'classes',nc,'setup %.0fs'%(time.time()-t),'F mean',b[zero],flush=True)
    X=[0*i for i in I]; S=[i.copy() for i in I]; mu=1.0
    for it in range(1,iters+1):
        y=np.where(mask,(A([i-s for i,s in zip(I,S)])+mu*(b-A(X)))/cnt,0)
        dd=0
        for q,B in enumerate(blocks):
            Aty=(B['Tt']@y).reshape(B['n'],B['n']); V=I[q]-Aty-mu*X[q]
            w,Q=np.linalg.eigh((V+V.T)/2); pos=w>0
            Sn=(Q[:,pos]*w[pos])@Q[:,pos].T
            X[q]=X[q]+1.6*((Sn-V)/mu-X[q]); S[q]=Sn; dd+=B['mult']*np.linalg.norm(I[q]-Aty-Sn)**2
        if it%25==0:
            pr=np.linalg.norm(((b-A(X))*mask)/np.sqrt(cnt)); dr=dd**.5
            nX=1e-9+np.sqrt(sum(np.linalg.norm(x)**2 for x in X)); nS=np.sqrt(sum(np.linalg.norm(x)**2 for x in S))
            if it%100==0:
                if pr/nX>2*dr/nS: mu*=1.4
                elif dr/nS>2*pr/nX: mu/=1.4
            gp=b[zero]-sum(B['mult']*np.trace(x) for B,x in zip(blocks,X)); gd=b[zero]-(b*mask)@y
            if verbose and it%(max(25,iters//200*25))==0: print('  it',it,'gamma %.7f %.7f pr %.1e dr %.1e mu %.2g t %.0f'%(gp,gd,pr,dr,mu,time.time()-t),flush=True)
            if max(pr,dr)<tol or time.time()-t>wall: break
    return gp,gd,pr,dr,X,S,y,blocks,b,zero,U
if __name__=="__main__":
    d=int(sys.argv[1]); r=solve(d,sys.argv[2],int(sys.argv[3]),wall=float(sys.argv[5]) if len(sys.argv)>5 else 1e9)
    print('RESULT d',d,'j',(d-1)/2,sys.argv[2],'gamma %.8f dual %.8f pr %.1e dr %.1e'%r[:4],flush=True)
    if len(sys.argv)>4: np.savez_compressed(sys.argv[4],y=r[6],**{'X%d'%i:x for i,x in enumerate(r[4])})
