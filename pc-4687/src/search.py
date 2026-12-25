"""Floating point search near the extremal shapes (n = 4, 5, 6). Usage: python3 search.py N SEED POLYGONS. Prints improvements only."""
import numpy as np, sys, functools
cr=lambda a,b:a[0]*b[1]-a[1]*b[0]
def setup(P):
    n=len(P);S=[]
    for i in range(n):
        A=P[i];e=P[(i+1)%n]-A
        h=[cr(e,q-A) for q in P]; k=int(np.argmax(h)); e2=-e if (e[1]<0 or (e[1]==0 and e[0]<0)) else e
        S.append((np.arctan2(e2[1],e2[0])%np.pi,e,A,2*h[k],k,i))
    S.sort(key=lambda s:s[0]); return S
def vecs(S):
    n=len(S);V=[]
    for i in range(n):
        s,t=S[i],S[(i+1)%n]; th0=s[0]; w=(t[0]-s[0])%np.pi
        for sg in (1,-1):
            M=np.array([[-s[1][1],s[1][0]],[-t[1][1],t[1][0]]]); v=np.linalg.solve(M,[s[3],sg*t[3]])
            if not (0<(np.arctan2(v[1],v[0])-th0)%np.pi<w): V.append((v,sg)); break
    return V
def run(P,X,start=0):
    S=setup(P);S=S[start:]+S[:start];V=vecs(S);n=len(P);M=[];U=[];x=X.copy()
    H=lambda s,x:(s[1][0]*(x[1]-s[2][1])-s[1][1]*(x[0]-s[2][0]))/s[3]
    u=H(S[0],x);U.append(u)
    for k in range(2*n):
        t=S[(k+1)%n];h=H(t,x);v,sg=V[k%n];m=-np.floor(h)*sg;x=x+np.outer(v,m);M.append(m);U.append(H(t,x))
    return S,V,np.array(M),np.array(U)
def starts(P,start,N,rng,R):
    S=setup(P);S=S[start:]+S[:start];s=S[0];e=s[1];L=np.hypot(*e);d=e/L;nn=np.array([-d[1],d[0]])
    return s[2][:,None]+np.outer(d,rng.uniform(-R,R,N))+np.outer(nn,rng.uniform(0,1,N)*s[3]/L)
def kap(P):
    S=setup(P);n=len(S);out=[]
    return S
if __name__=="__main__":
    n=int(sys.argv[1]);rng=np.random.default_rng(int(sys.argv[2]));best=0
    for it in range(int(sys.argv[3])):
        l=10**rng.uniform(-2.5,-.3,2);e=10**rng.uniform(-3,-.7,6)
        if n==4: l[0]=1-l[0]; P=[(1-l[0],0),(1,0),(0,1),(0,1-l[1])]
        if n==5: P=[(1-l[0],0),(1,0),(1-e[0],1-e[1]),(0,1),(0,1-l[1])]
        if n==6: P=[(1-l[0],0),(1,0),(1-e[0],1-e[1]),(0,1),(0,1-l[1]),(e[2],e[3])]
        P=np.array(P,float)
        c=[cr(P[(i+1)%n]-P[i],P[(i+2)%n]-P[(i+1)%n]) for i in range(n)]
        if min(c)<=0: continue
        S=setup(P)
        # first strip horizontal edge index 0 -> list start
        j=[k for k in range(n) if S[k][5]==0][0]
        X=starts(P,j,400000,rng,60)
        S,V,M,U=run(P,X,j); D=np.abs(M[0]+M[n]);D2=np.abs(np.abs(M[0])-np.abs(M[n]));q=D2.max()
        if q>best: best=q;k=int(np.argmax(D2));print(n,it,q,int((D2==q).sum()),P.tolist(),X[:,k].tolist(),M[:,k].astype(int).tolist(),flush=True)
