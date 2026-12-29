import sys; sys.path.insert(0,sys.argv[1])
from dual import *
def setup(S):
    rows=[];pos=[]
    for i in S:
        v=V[i]; m=v.shape[1]; K=v.T@Cs[i]@v
        for a in range(m):
            for b in range(a,m): rows.append(K[:,a,b]*(1 if a==b else 2)); pos.append((i,a,b))
    return np.array(rows).T,pos
def center(S,end=1e-9):
    """min trace(sum Z) + barrier path: returns Z at given mu; feasibility via big start"""
    A,pos=setup(S); b=rhs*1e3; z0=np.linalg.lstsq(A,b,rcond=1e-11)[0]; re=abs(A@z0-b).max()
    if re>1e-7: return None
    N=null_space(A,rcond=1e-11); n=N.shape[1]; vec=np.vstack([z0,N.T,np.zeros(len(pos))]); Ps=[]; ids=[i for i in S if V[i].shape[1]]
    for i in ids:
        m=V[i].shape[1]; P=np.zeros((n+2,m,m))
        for q,(ii,a,c) in enumerate(pos):
            if ii==i: P[:,a,c]=P[:,c,a]=vec[:,q]
        P[-1]=np.eye(m); Ps.append(P)
    tr=np.array([sum(np.trace(P[k]) for P in Ps) for k in range(n+2)])
    s=max(-np.linalg.eigvalsh(P[0])[0] for P in Ps)+1; y=np.zeros(n+2); y[0]=1; y[-1]=s
    B=np.zeros((n+2,1,1)); B[:,0,0]=-tr; B[0]+=1e5+tr[0]; B[-1]=0
    e0=np.eye(n+2)[0]
    for it in range(40):   # drive s to 0
        lo=np.zeros((n+2,1,1)); lo[0]=1; lo[-1]=1
        v,y,X=ipm(y,Ps+[B,lo],e0,np.eye(n+2)[-1],mu=1.,end=1e-8); break
    if y[-1]>-1e-9: return None
    # recentre with s=0
    P2=[P[:-1] for P in Ps]+[B[:-1]]; y2=y[:-1]
    v,y2,X=ipm(y2,P2,e0[:-1],np.zeros(n+1),mu=1.,end=2*sum(P.shape[1] for P in P2))
    return y[-1],[(i,np.linalg.eigvalsh(np.tensordot(y2,P,1))) for i,P in zip(ids,P2)],n
if __name__=='__main__':
    for S in ([i for i in range(len(Cs))],[i for i,b in enumerate(bl) if b[0][0]<=12],[i for i,b in enumerate(bl) if b[0][0]<=10],[i for i,b in enumerate(bl) if b[0][0]<=8]):
        r=center(S)
        if r is None: print(len(S),'infeasible'); continue
        print('margin',r[0],'free',r[2]); print(' '.join(f'{bl[i][0][0]}{bl[i][0][1]}:'+','.join('%.1e'%x for x in e) for i,e in r[1]))
