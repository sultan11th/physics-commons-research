import sys,pickle,json,time,numpy as np; sys.path[:0]=['src','.']; import verify as v; from core import rand_proj; from sdp import load; from multiprocessing import Pool; from fractions import Fraction as Fr
import scipy.linalg as sl
BB=18; QE=50; t0=time.time()
MODE=sys.argv[1]
if MODE=='prep': S,_,_=load(); Q=[None]*len(S); c=np.array([0,.4016,.3778,.0556,-.8338]); lam=.0175; g=0
else: c,lam,S,Q,g=pickle.load(open(sys.argv[2],'rb'))
types=[];Bi=[];be=[];Qs=[]
for (k,w),q in zip(S,Q):
    t=v.TYPES[k]; nr=np.sqrt(v.reduce(np.multiply.outer,[np.array([float(u@u) for u in v.HW[j]]) for j in t]).ravel()); B=w/nr[:,None]
    # samples were N/(n n) = B^T N B with N normalised by norm_t: identical convention
    e=int(np.floor(BB-1-np.log2(np.abs(B).max()))); types.append(k); be.append(e); Bi.append(np.rint(B*2.**e).astype(np.int32)); Qs.append(q)
Bf=[b*2.**-e for b,e in zip(Bi,be)]
CC=dict(c=[int(round(x*1e4)) for x in c],lam=int(round(lam*1e4))); cF=[Fr(x,10**4) for x in CC['c']]; lF=Fr(CC['lam'],10**4)
def ev(s):
    V,vv,P,p=rand_proj(np.random.default_rng(s)); P2,p2=v.projector(V,vv); N=v.gram(V,P2); a,b,e=v.project(types,Bf,N,vv,p2); A,K=v.invariants(P2); return a,b,float(v.h_value(A,K,p2,cF,lF)),V,vv
if __name__=='__main__':
    with Pool(12) as p: R=p.map(ev,range(1100),chunksize=8)
    X=np.array([r[0] for r in R]); Y=np.array([r[1] for r in R]); h=np.array([r[2] for r in R]); print('eval',time.time()-t0)
    if MODE=='prep': np.save('runs/Xr.npy',X); print('saved'); sys.exit()
    def pick(M,n):
        G=M@M.T; L,piv,rk,info=sl.lapack.dpstrf(G,lower=1,tol=1e-9*np.trace(G)/len(G)); return piv[:n]-1,rk
    I,rk=pick(X,541); print('even rank',rk,'lmin',np.linalg.eigvalsh(X[I]@X[I].T)[[0,-1]]); J,rk2=pick(Y[I],343); print('odd rank',rk2,'lmin',np.linalg.eigvalsh(Y[I][J]@Y[I][J].T)[[0,-1]])
    X=X[I]; h=h[I]; G=X@X.T; gi=int(np.ceil(g*1e10)); gam=gi/1e10; q=np.concatenate([x.ravel() for x in Qs])
    for _ in range(4):
        r=gam-h-X@q; print('res',np.linalg.norm(r)); q=q+X.T@np.linalg.solve(G,r)
        o=0; Qi=[]
        for b in Bi: n=b.shape[1]; m=q[o:o+n*n].reshape(n,n); o+=n*n; Qi.append(np.rint((m+m.T)/2*2.**QE).astype(np.int64))
        q=np.concatenate([x.ravel()*2.**-QE for x in Qi])
    print('min eig',min(np.linalg.eigvalsh(x*2.**-QE)[0] for x in Qi),'gamma',gam,g)
    V=np.array([R[i][3] for i in I])
    np.savez_compressed('cert.npz',c=CC['c'],lam=CC['lam'],gamma=gi,Vr=V.real.astype(np.int8),Vi=V.imag.astype(np.int8),v=np.array([R[i][4] for i in I],np.int8),odd=J.astype(np.int16),type=np.array(types,np.int8),n=np.array([b.shape[1] for b in Bi],np.int16),bexp=np.array(be,np.int16),qexp=QE,B=np.concatenate([b.ravel() for b in Bi]),Q=np.concatenate([x[np.triu_indices(len(x))] for x in Qi]))
    d=json.load(open('runs/lower.json')); json.dump({'F':'0.658036656','note':'X_k = L_k R_k^+ up to a common factor, entries are [re, im] integers','seeds':[[d['X'][2*k],d['X'][2*k+1]] for k in range(5)]},open('lower_bound.json','w'))
    print('done',time.time()-t0)
