# Fit principal Pfaffians Pf(A[S]) = (-1)^{e(G[S])}, A antisymmetric complex 2n x 2n, A_{j,j'}=1.
import numpy as np, sys, itertools
def pf(M):  # batched Pfaffian with pivoting
    M=M.copy(); b,m,_=M.shape; r=np.ones(b,complex); I=np.arange(b)
    for k in range(0,m,2):
        p=k+1+np.argmax(abs(M[:,k,k+1:]),axis=1)
        sw=p!=k+1
        t=M[I,p].copy(); M[I,p]=M[I,k+1]; M[I,k+1]=t
        t=M[I,:,p].copy(); M[I,:,p]=M[I,:,k+1]; M[I,:,k+1]=t
        r*=np.where(sw,-1,1); d=M[:,k,k+1]; r=r*d
        d=np.where(d==0,1e-300,d)
        if k+2<m:
            u=M[:,k,k+2:]/d[:,None]; v=M[:,k+1,k+2:]
            M[:,k+2:,k+2:]-=np.einsum('bi,bj->bij',u,v)-np.einsum('bi,bj->bij',v,u)
    return r
def setup(n,E):
    E={frozenset(e) for e in E}; subs=[]
    for k in range(2,n+1):
        S=list(itertools.combinations(range(n),k))
        t=np.array([(-1.0)**sum(frozenset(p) in E for p in itertools.combinations(s,2)) for s in S])
        subs.append((np.array([[2*j+e for j in s for e in(0,1)] for s in S]),t))
    var=[(a,b) for a in range(2*n) for b in range(a+1,2*n) if a//2!=b//2]
    return subs,var
def fj(x,n,subs,var):
    A=np.zeros((2*n,2*n),complex); va=np.array(var)
    A[va[:,0],va[:,1]]=x; A[va[:,1],va[:,0]]=-x
    for j in range(n): A[2*j,2*j+1]=1; A[2*j+1,2*j]=-1
    F=[];J=[]
    for ix,t in subs:
        M=A[ix[:,:,None],ix[:,None,:]]; p=pf(M); 
        inv=np.linalg.inv(M+1e-14*np.eye(M.shape[1])); G=np.zeros((len(t),2*n,2*n),complex)
        b=np.arange(len(t))[:,None,None]
        G[b,ix[:,:,None],ix[:,None,:]]=-(p[:,None,None]*inv)
        F.append(p-t); J.append(G[:,va[:,0],va[:,1]])
    return np.concatenate(F),np.concatenate(J)
def lm(n,E,rng,it=600):
    subs,var=setup(n,E); x=(rng.normal(size=len(var))+1j*rng.normal(size=len(var)))*rng.choice([.4,.7,1.])
    mu=1.; F,J=fj(x,n,subs,var); c=np.vdot(F,F).real
    for i in range(it):
        H=J.conj().T@J; g=J.conj().T@F
        y=x-np.linalg.solve(H+mu*np.eye(len(x)),g); F2,J2=fj(y,n,subs,var); c2=np.vdot(F2,F2).real
        if c2<c: x,F,J,c=y,F2,J2,c2; mu=max(mu/3,1e-13)
        else: mu=min(mu*4,1e12)
        if c<1e-22: break
    return c,abs(x).max()
W=lambda k:[(i,(i+1)%k) for i in range(k)]+[(k,i) for i in range(k)]
G={'P4':(4,[(0,1),(1,2),(2,3)]),'C5':(5,W(5)[:5]),'W4':(5,W(4)),'C6':(6,W(6)[:6]),'prism':(6,[(0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(0,3),(1,4),(2,5)]),
'W5':(6,W(5)),'BW3':(7,[(i,(i+1)%6) for i in range(6)]+[(6,0),(6,2),(6,4)]),'C7':(7,W(7)[:7]),'W7':(8,W(7))}
if __name__=='__main__':
    name,T,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); rng=np.random.default_rng(seed); n,E=G[name]
    r=[]
    for _ in range(T):
        try: r.append(lm(n,E,rng))
        except Exception as e: pass
    r.sort(); print(name,'n',n,'runs',len(r),'solved',sum(a<1e-18 for a,_ in r),'best (cost,max|x|):',[('%.2e'%a,'%.1e'%b) for a,b in r[:5]])
