import numpy as np,time
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
S={'A':(16,1,4),'B':(4,16,1),'C':(1,4,16)}; names='ABC'
def L(a,t): s=S[a]; return np.interp(t,[0,1,2,3],[0,s[0],s[0]+s[1],sum(s)])
class Net:
    def __init__(s,P):
        P=np.array(sorted(set(map(tuple,np.round(np.vstack([P,[(3,0),(0,3)]]),12))))); s.P=P; s.N=N=len(P)
        s.H=s.idx((3,0)); s.D=s.idx((0,3))
        s.I,s.J=np.triu_indices(N,1); s.Dm=[]
        for a in names:
            U=np.c_[L(a,P[:,0]),L(a,P[:,1])]; d=U[s.I]-U[s.J]; s.Dm.append(d/np.abs(d).max(1)[:,None])
        dist=np.abs(P[s.I]-P[s.J]).max(1); T=(s.I==s.H)|(s.J==s.H)|(s.I==s.D)|(s.J==s.D)
        s.act=[np.where(T|(dist<=np.sort(dist)[min(6*N,len(dist)-1)]))[0] for _ in names]
    def idx(s,p): return int(np.where(np.abs(s.P-np.array(p)).max(1)<1e-9)[0][0])
    def solve(s,merge=(),lim=50,tol=1e-6):
        """max I+ with I-=1. merge: list of index lists that share one potential (free exchange of current)"""
        t0=time.time(); N=s.N; rep=np.arange(N)
        for m in merge: rep[list(m)]=m[0]
        while 1:
            i=np.concatenate([s.I[x] for x in s.act]); j=np.concatenate([s.J[x] for x in s.act])
            d=np.concatenate([s.Dm[k][s.act[k]] for k in range(3)]); m=len(i); c=np.arange(m); ri,rj=rep[i],rep[j]
            A=coo_matrix((np.r_[d[:,0],-d[:,0],d[:,1],-d[:,1]],(np.r_[ri,rj,N+ri,N+rj],np.r_[c,c,c,c])),shape=(2*N,m)).tocsr()
            keep=[r for r in range(2*N) if r not in(s.H,s.D,N+s.D) and rep[r%N]==r%N]
            b=np.zeros(2*N); b[N+s.H]=-1
            r=linprog(-A[s.H].toarray()[0],A_eq=A[keep],b_eq=b[keep],bounds=(0,None),method='highs')
            if r.status: return None,r.message,None
            y=np.zeros(2*N); y[keep]=r.eqlin.marginals; y[s.H]=1
            F,G=y[:N][rep],y[N:][rep]; worst=0
            for k in range(3):
                v=s.Dm[k][:,0]*(F[s.I]-F[s.J])+s.Dm[k][:,1]*(G[s.I]-G[s.J]); worst=max(worst,v.max())
                bad=np.where(v>tol/10)[0]; s.act[k]=np.union1d(s.act[k],bad[np.argsort(-v[bad])[:1500]])
            if worst<tol or time.time()-t0>lim: break
        s.net=(r.x,i,j,np.concatenate([[k]*0 for k in range(3)]))
        return -r.fun,worst,(F,G)
def grid(n): return np.round(np.linspace(0,3,3*n+1),12)
def lines(n):
    g=grid(n)[1:-1]; return [(u,v) for u in g for v in g if u in(1,2) or v in(1,2)]
def cell(n,a,b): g=grid(n)[1:-1]; return [(u,v) for u in g for v in g if a<=u<=a+1 and b<=v<=b+1]
