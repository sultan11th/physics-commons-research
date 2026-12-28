"""Level-2 sum-of-squares bound for F(u) = sum over x and y of (d p - 1)^2 on the torus |u_k| = 1, d = 2j+1.
Largest gamma with F - gamma = v^* G v modulo |u_k|=1, v = (1, u_k conj(u_l)), G PSD, block diagonal in (k-l) mod 4.
Solver: alternating directions for the semidefinite pair, the constraint matrix has orthogonal rows.
usage: sos.py d iterations [outfile]"""
import sys, numpy as np, time
from math import comb
def kraw(d):
    n=d-1
    C=np.zeros((d,d))
    for r in range(d):
        for k in range(d):
            K=sum((-1)**i*comb(k,i)*comb(n-k,r-i) for i in range(0,r+1))
            C[r,k]=K*(comb(n,k)/(2.0**n*comb(n,r)))**.5
    return C
def build(d,merge=True):
    C=kraw(d); basis=[[] for _ in range(4)]
    basis[0].append((0,0))
    for k in range(d):
        for l in range(d):
            if k!=l: basis[(k-l)%4].append((k,l))
    cls={}; blocks=[]; Fm={}
    def key(a,b):
        # monomial conj(v_a) v_b, v_(k,l) = u_k conj(u_l)
        e=[0]*d
        if a!=(0,0): e[a[0]]-=1; e[a[1]]+=1
        if b!=(0,0): e[b[0]]+=1; e[b[1]]-=1
        c=[tuple(e)]
        if merge:
            r=e[::-1]; c+= [tuple(-x for x in e),tuple(r),tuple(-x for x in r)]
        return min(c)
    idx=[];G0=[]
    for q in range(4):
        B=basis[q]; n=len(B); I=np.zeros((n,n),int)
        Q=np.array([[C[r,k]*C[r,l] if (k,l)!=(0,0) else 0. for (k,l) in B] for r in range(d)])
        G0.append(2*Q.T@Q)
        for i in range(n):
            for j in range(n): I[i,j]=cls.setdefault(key(B[i],B[j]),len(cls))
        idx.append(I)
    return basis,idx,G0,len(cls),cls
def solve(d,iters,merge=True,verbose=True,tol=1e-9):
    basis,idx,G0,nc,cls=build(d,merge)
    zero=cls[tuple([0]*d)]
    flat=[I.ravel() for I in idx]
    cnt=sum(np.bincount(f,minlength=nc) for f in flat).astype(float)
    A=lambda X: sum(np.bincount(f,weights=x.ravel(),minlength=nc) for f,x in zip(flat,X))
    b=A(G0)            # class 0 free: total diagonal = b0 - gamma
    mask=np.ones(nc,bool); mask[zero]=False
    n=[len(B) for B in basis]
    X=[g.copy() for g in G0]; S=[np.eye(k) for k in n]; I=[np.eye(k) for k in n]; mu=1.0
    t=time.time()
    for it in range(1,iters+1):
        # dual slack S = I - A^T y >= 0
        rhs=A([i-s for i,s in zip(I,S)])+mu*(b-A(X))
        y=np.where(mask,rhs/cnt,0)
        pd=0;nx=0;dd=0
        for q in range(4):
            Aty=y[idx[q]]; V=I[q]-Aty-mu*X[q]
            w,U=np.linalg.eigh((V+V.T)/2)
            pos=w>0
            Sn=(U[:,pos]*w[pos])@U[:,pos].T
            Xn=(Sn-V)/mu
            X[q]=X[q]+1.6*(Xn-X[q]); S[q]=Sn
            dd+=np.linalg.norm(I[q]-Aty-Sn)**2
        res=(b-A(X))*mask; pr=np.linalg.norm(res/np.sqrt(cnt)); dr=dd**.5
        if it%50==0:
            if pr<dr/5: mu*=1.3 if False else 1/1.0
        if it%100==0:
            # balance
            nX=np.sqrt(sum(np.linalg.norm(x)**2 for x in X)); nS=np.sqrt(sum(np.linalg.norm(x)**2 for x in S))
            if pr/nX>3*dr/nS: mu*=1.5
            elif dr/nS>3*pr/nX: mu/=1.5
        gp=b[zero]-sum(np.trace(x) for x in X); gd=b[zero]-(b*mask)@y
        if verbose and it%(max(1,iters//6))==0: print('  it',it,'gamma primal %.8f dual %.8f pr %.1e dr %.1e mu %.2g t %.0f'%(gp,gd,pr,dr,mu,time.time()-t),flush=True)
        if max(pr,dr)<tol: break
    return gp,gd,pr,dr,X,basis,idx,b,zero,cnt,S,cls
if __name__=="__main__":
    d=int(sys.argv[1]); r=solve(d,int(sys.argv[2]))
    print('d',d,'j',(d-1)/2,'blocks',[len(B) for B in r[5]],'classes',len(r[7]),'GAMMA %.8f %.8f pr %.1e dr %.1e'%r[:4],flush=True)
    if len(sys.argv)>3: np.savez_compressed(sys.argv[3],*r[4])
