# Compare the exact order-three noise V_3 with the asymptotic lower bound of proof.md on signed families.
import numpy as np, sys
def stats(T, d):
    N=T.shape[0]; p=np.prod(1/np.sqrt(1+T*T),axis=1); M=p.mean(); q=(p*p).mean()
    c=(p@T).sum()/N; V1=((p@T)**2).mean()
    P1=T@T.T; T2=T*T; P2=T2@T2.T; T3=T2*T; P3=T3@T3.T
    V3=(p@((P1**3-3*P1*P2+2*P3)/6)@p)/N
    eps=d**(-5/12); L=np.where(np.abs(T)<=eps,T,0); lar=np.abs(T)>eps
    kap=np.prod(np.where(lar,1/np.sqrt(1+T*T),1),axis=1); a=p/kap; R=(L*L).sum(1)
    y=c/(M*d**.5); s=np.sign(c); y=abs(y); ER=(p*R).mean()/M
    loss=(a*np.sqrt(R)*3*(1-kap)).mean()
    lb=(M**8*y**6/q**3+max(M*M*y*ER-loss,0)**2/q)/6
    D=(L.T*p)@(L*L)
    return dict(V3=V3,lb=lb,u=y*y,ER=ER,M=M,dV1=V1-c*c,D=(D**2).sum()/N,mu=(1-kap).mean())
def graph(N,d,rng):
    A=np.triu(rng.random((N,N))<(d/N)*0.97,1); A=A|A.T
    return A.astype(float)
def fam(name,m,rng):
    N=m**3; d=m*m; t=np.sqrt(0.6/d); A=graph(N,d,rng)
    S=np.ones((N,N))
    if name.startswith('flip'):
        f=float(name[4:]); S=np.where(np.triu(rng.random((N,N))<f,1),-1.,1.); S=np.triu(S,1); S=S+S.T
    T=t*A*S
    if name.startswith('match'):   # perfect matching with a big tangent
        g=float(name[5:]); 
        for i in range(0,N-1,2): T[i,i+1]=T[i+1,i]=g
    if name.startswith('two'):     # signed 4-cycles with large tangents
        g=float(name[3:])
        for i in range(0,N-3,4):
            for x,y,s in((0,1,1),(1,2,1),(2,3,1),(3,0,-1)): T[i+x,i+y]=T[i+y,i+x]=s*g
    if name=='rankone':            # product sign pattern
        h=np.where(rng.random(N)<0.1,-1.,1.); T=t*A*np.outer(h,h)
    if name=='hubs':               # some rows with tiny polarization
        b=np.arange(N)<N//10; T=T.copy(); idx=np.where(b)[0]
        for i in idx[::2]: 
            if i+1<N: T[i,i+1]=T[i+1,i]=1e4
    if name=='cluster':            # dense bipartite blocks with biased signs
        T=np.zeros((N,N)); 
        for s0 in range(0,N-2*d+1,2*d):
            B=t*np.where(rng.random((d,d))<0.2,-1.,1.); T[s0:s0+d,s0+d:s0+2*d]=B; T[s0+d:s0+2*d,s0:s0+d]=B.T
    return T,d
if __name__=='__main__':
    ms=[int(x) for x in sys.argv[1].split(',')]
    for name in ['plain','flip0.02','flip0.1','flip0.3','match0.5','match1','two0.5','two2','rankone','hubs','cluster']:
        for m in ms:
            rng=np.random.default_rng(1); T,d=fam(name,m,rng); s=stats(T,d)
            print(name,m,' '.join(f'{k}={v:.4f}' for k,v in s.items()),flush=True)
