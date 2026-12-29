import sys; sys.path.insert(0,sys.argv[1])
import warnings; warnings.filterwarnings('ignore')
from dual2 import *
from star import Q
from fractions import Fraction as Fr
import json
S=[r for r in pickle.load(open(sys.argv[1]+'/shrink.pkl','rb')) if len(r[1])==7 and r[1][0][0]==(2,'D')][0][3]
print([bl[i][0] for i in S])
r42=42**.5
# numeric analytic centre: need Z matrices -> recompute inside
def centerZ(S):
    A,pos=setup(S); b=rhs*1e3; z0=np.linalg.lstsq(A,b,rcond=1e-11)[0]; N=null_space(A,rcond=1e-11); n=N.shape[1]; vec=np.vstack([z0,N.T]); Ps=[]
    for i in S:
        m=V[i].shape[1]; P=np.zeros((n+1,m,m))
        for q,(ii,a,c) in enumerate(pos):
            if ii==i: P[:,a,c]=P[:,c,a]=vec[:,q]
        Ps.append(P)
    P3=[np.concatenate([P,np.eye(P.shape[1])[None]]) for P in Ps]; tr=sum(np.trace(P,axis1=1,axis2=2) for P in P3); B=-tr[:,None,None]; B[0]+=1e5+2*tr[0]*0; B[-1]=0
    lo=np.zeros((n+2,1,1)); lo[0]=1; lo[-1]=1
    y=np.zeros(n+2); y[0]=1; y[-1]=max(-np.linalg.eigvalsh(P[0])[0] for P in Ps)+1
    v,y,X=ipm(y,P3+[B,lo],np.eye(n+2)[0],np.eye(n+2)[-1],end=1e-8)
    P2=Ps+[B[:-1]]; v,y,X=ipm(y[:-1],P2,np.eye(n+1)[0],np.zeros(n+1),end=1e3)
    return [np.tensordot(y,P,1)/1e3 for P in Ps]
Z=centerZ(S)
yq=[Q(a,b) for a,b in ys]
def kern(M):
    m=len(M); R=[r[:] for r in M]; piv=[]; r=0
    for c in range(m):
        q=next((i for i in range(r,m) if R[i][c]),None)
        if q is None: continue
        R[r],R[q]=R[q],R[r]; iv=R[r][c].inv(); R[r]=[x*iv for x in R[r]]
        for i in range(m):
            if i!=r and R[i][c]: f=R[i][c]; R[i]=[x-f*y for x,y in zip(R[i],R[r])]
        piv.append(c); r+=1
    out=[]
    for c in range(m):
        if c in piv: continue
        v=[Q(0)]*m; v[c]=Q(1)
        for i,p in enumerate(piv): v[p]=-R[i][c]
        out.append(v)
    return out
rows=[];num=[];pos=[];VE=[]
for i,Zi in zip(S,Z):
    C=bl[i][2]; m=len(C[0]); M=[[sum((yq[l]*C[l][a][b] for l in range(20)),Q(0)) for b in range(m)] for a in range(m)]
    K=kern(M); assert len(K)==V[i].shape[1]; VE.append(K)
    s=dg[i]; X=s[:,None]*(V[i]@Zi@V[i].T)*s[None]    # unscaled X
    KE=np.array([[float(x) for x in v] for v in K]).T; W=np.linalg.pinv(KE); ZE=W@X@W.T; print(bl[i][0],'ZE diag',['%.1e'%x for x in ZE.diagonal()],'err',abs(KE@ZE@KE.T-X).max()/abs(X).max())
    k=len(K); CK=[[[sum((K[a][p]*C[l][p][q] for p in range(m)),Q(0)) for q in range(m)] for a in range(k)] for l in range(20)]
    for a in range(k):
        for b in range(a,k):
            rows.append([sum((CK[l][a][q]*K[b][q] for q in range(m)),Q(0))*(1 if a==b else 2) for l in range(20)]); num.append(ZE[a,b]); pos.append((len(VE)-1,a,b,(ZE[a,a]*ZE[b,b])**.5))
lamq=yq[1]; target=[-lamq,Q(1)]+[Q(0)]*18
A=[[float(x) for x in r] for r in rows]; A=np.array(A).T; res=A@np.array(num)-np.array([float(t) for t in target]); print('float residual',abs(res).max())
def rnd(x,sz,dig):
    from math import log10,floor
    e=int(floor(log10(sz)))-dig; 
    return Fr(round(x/10.0**e))*Fr(10)**e if e<0 else Fr(round(x/10**e)*10**e)
for dig in (3,4,5,6,8):
    zr=[Q(rnd(x,p[3],dig)) for x,p in zip(num,pos)]
    # weighted least-change correction using pivots: choose pivot vars by scaled QR
    w=np.array([p[3] for p in pos]); from scipy.linalg import qr
    rs=np.linalg.norm(A*w,axis=1); _,_,pp=qr((A*w)/rs[:,None],pivoting=True,mode='economic'); pv=list(pp[:19])
    rhsq=[target[l]-sum((zr[q]*rows[q][l] for q in range(len(rows)) if q not in pv),Q(0)) for l in range(20)]
    M=[[rows[q][l] for q in pv]+[rhsq[l]] for l in range(20)]
    r=0
    for c in range(19):
        q=max((i for i in range(r,20) if M[i][c]),key=lambda i:abs(float(M[i][c]))); M[r],M[q]=M[q],M[r]; iv=M[r][c].inv(); M[r]=[x*iv for x in M[r]]
        for i in range(20):
            if i!=r and M[i][c]: f=M[i][c]; M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        r+=1
    assert not M[19][19], 'inconsistent'
    for i,q in enumerate(pv): zr[q]=M[i][19]
    ok=True;mn=[]
    for bi in range(len(S)):
        k=len(VE[bi]); G=np.zeros((k,k)); d=np.zeros(k)
        for z,p in zip(zr,pos):
            if p[0]==bi: G[p[1],p[2]]=G[p[2],p[1]]=float(z)/p[3]
        mn.append(np.linalg.eigvalsh(G)[0])
    print('digits',dig,'min scaled eig',['%.1e'%x for x in mn],'max len',max(len(str(z)) for z in zr))
    if min(mn)>1e-7: 
        pickle.dump(dict(S=S,keys=[bl[i][0] for i in S],cov=[bl[i][1] for i in S],V=[[[(x.a,x.b) for x in v] for v in K] for K in VE],Z=[(p[:3],z.a,z.b) for p,z in zip(pos,zr)],lam=(lamq.a,lamq.b)),open(sys.argv[1]+'/dualx.pkl','wb')); print('SAVED'); break
