import sys; sys.path.insert(0,sys.argv[1])
import pickle,numpy as np,time
from ipm import *
from multiprocessing import Pool
from scipy.linalg import null_space
bl=pickle.load(open(sys.argv[1]+'/blocks.pkl','rb')); ys,Y=pickle.load(open(sys.argv[1]+'/star.pkl','rb'))
yst=np.array([float(a)+float(b)*42**.5 for a,b in ys]); sc=abs(Y).mean(0); y0=Y.mean(0)/sc; ystar=yst/sc
Cs=[np.array([[[float(x) for x in r] for r in c] for c in b[2]])*sc[:,None,None] for b in bl]; Cs,dg=scale(y0,Cs)
lam=yst[1]; rhs=np.zeros(20); rhs[1]=sc[1]; rhs[0]=-lam*sc[0]
V=[]
for C in Cs:
    w,U=np.linalg.eigh(np.tensordot(ystar,C,1)); V.append(U[:,w<1e-9])
def dual(S):
    rows=[];pos=[]
    for i in S:
        v=V[i]; m=v.shape[1]; K=v.T@Cs[i]@v
        for a in range(m):
            for b in range(a,m): rows.append(K[:,a,b]*(1 if a==b else 2)); pos.append((i,a,b))
    A=np.array(rows).T; sv=np.linalg.svd(A,compute_uv=False); z0,*_=np.linalg.lstsq(A,rhs*1e3,rcond=1e-11); re=abs(A@z0-rhs*1e3).max(); rk=(sv>1e-9*sv[0]).sum()
    if re>1e-7: return None,re,rk,len(pos)
    N=null_space(A,rcond=1e-11); n=N.shape[1]; Ps=[]
    vec=np.vstack([z0,N.T,np.zeros(len(pos))])
    for i in S:
        m=V[i].shape[1]
        if not m: continue
        P=np.zeros((n+2,m,m)); 
        for q,(ii,a,b) in enumerate(pos):
            if ii==i: P[:,a,b]=P[:,b,a]=vec[:,q]
        P[-1]=np.eye(m); Ps.append(P)
    # compactness: trace bound
    B=np.zeros((n+2,1,1)); B[0]=1e6; B[1:,0,0]=[-sum(np.trace(P[k]) for P in Ps) for k in range(1,n+2)]; B[0]-=sum(np.trace(P[0]) for P in Ps); B[-1]=0
    s=max(-np.linalg.eigvalsh(P[0])[0] for P in Ps)+1; y=np.zeros(n+2); y[0]=1;y[-1]=s
    lo=np.zeros((n+2,1,1)); lo[0]=1e3; lo[-1]=1  # s>-1e3
    v,y,X=ipm(y,Ps+[B,lo],np.eye(n+2)[0],np.eye(n+2)[-1],mu=10.,end=1e-6)
    return v,re,rk,len(pos)
if __name__=='__main__':
    print('full',dual(range(len(Cs)))); lowJ=[i for i,b in enumerate(bl) if b[0][0]<=12]; print('J<=12',dual(lowJ))
    with Pool(12) as pool:
        S=[i for i in range(len(Cs)) if V[i].shape[1]]
        while True:
            c=[[s for s in S if s!=i] for i in S]; r=pool.map(dual,c); ok=[((V[i].shape[1]),x[0],i) for i,x in zip(S,r) if x[0] is not None and x[0]<-1e-3]
            if not ok: break
            ok.sort(key=lambda t:(-t[0],t[1])); S.remove(ok[0][2]); print('drop',bl[ok[0][2]][0],'margin',ok[0][1],flush=True)
        print('minimal',[(bl[i][0],V[i].shape[1]) for i in S],dual(S)); pickle.dump(S,open(sys.argv[1]+'/S.pkl','wb'))
