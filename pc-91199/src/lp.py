import sys,time,numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
n=int(sys.argv[1]); T0=time.time(); LIM=float(sys.argv[2])
S={'A':(16,1,4),'B':(4,16,1),'C':(1,4,16)}
g=np.linspace(0,3,3*n+1)
def L(a,t): 
    s=S[a]; return np.interp(t,[0,1,2,3],[0,s[0],s[0]+s[1],sum(s)])
P=np.array([(u,v) for u in g for v in g]); N=len(P)
H=int(np.where((P==(3,0)).all(1))[0][0]); D=int(np.where((P==(0,3)).all(1))[0][0])
U={a:np.c_[L(a,P[:,0]),L(a,P[:,1])] for a in S}
I,J=np.triu_indices(N,1)
cols=set()
near=np.abs(P[I]-P[J]).max(1)<=1.01/n
sel=np.where(near|(I==H)|(J==H)|(I==D)|(J==D))[0]
act=[np.array(sel) for a in S]
names=list(S)
Dm=[U[a][I]-U[a][J] for a in names]; sc=[np.abs(d).max(1) for d in Dm]
Dm=[d/s[:,None] for d,s in zip(Dm,sc)]
for it in range(60):
    i=np.concatenate([I[x] for x in act]); j=np.concatenate([J[x] for x in act])
    d=np.concatenate([Dm[k][act[k]] for k in range(3)]); m=len(i); c=np.arange(m)
    # rows: plus-balance p, minus-balance N+p ; H rows special
    A=coo_matrix((np.r_[d[:,0],-d[:,0],d[:,1],-d[:,1]],(np.r_[i,j,N+i,N+j],np.r_[c,c,c,c])),shape=(2*N,m)).tocsr()
    obj=-A[H].toarray()[0]
    keep=[r for r in range(2*N) if r not in(H,D,N+D)]
    b=np.zeros(2*N); b[N+H]=-1
    r=linprog(obj,A_eq=A[keep],b_eq=b[keep],bounds=(0,None),method='highs-ipm' if m>3000 else 'highs')
    if r.status: print(r.message); break
    y=np.zeros(2*N); y[keep]=r.eqlin.marginals; y[H]=1
    F,G=y[:N],y[N:]
    add=0; worst=0
    for k in range(3):
        v=Dm[k][:,0]*(F[I]-F[J])+Dm[k][:,1]*(G[I]-G[J]); worst=max(worst,v.max())
        bad=np.where(v>1e-7)[0]; bad=bad[np.argsort(-v[bad])[:4000]]
        act[k]=np.union1d(act[k],bad); add+=len(bad)
    print(n,it,m,-r.fun,'viol',worst,add,round(time.time()-T0),flush=True)
    if add==0 or worst<1e-6 or time.time()-T0>LIM: break
x=r.x; mat=np.concatenate([[k]*len(act[k]) for k in range(3)])
o=np.argsort(-x)
thr=np.zeros(N); 
for e in np.where(x>1e-7)[0]: thr[i[e]]+=x[e]; thr[j[e]]+=x[e]
np.savez(f'runs/lp{n}.npz',x=x,i=i,j=j,mat=mat,P=P,F=F,G=G)
print('nodes',(thr>1e-6).sum(),'edges',(x>1e-7).sum())
for e in o[:45]:
    if x[e]>1e-6:
        p,q=i[e],j[e]
        print(names[mat[e]],np.round(P[p],3),np.round(P[q],3),'%.4f'%x[e],'dZ',np.round([F[p]-F[q],G[p]-G[q]],4),'cur',np.round(x[e]*d[e],4))
