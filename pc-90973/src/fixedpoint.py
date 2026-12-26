# Ascent for the free problem: g <- W/|W|, W = -(U+P), U = double primitive of g, P = best L1 polynomial of degree n.
# Then the dual weight lam=|U+P| is tested: smallest eigenvalues nu_i of lam-form against Q-form on gap space.
import sys, numpy as np
from scipy.optimize import minimize
from scipy.linalg import eigh
def setup(n,M,R):
    N=n+2; th=(np.arange(M)+.5)*np.pi/M; t=(1-np.cos(th))/2; w=np.sin(th)*np.pi/M/2
    k=np.arange(N,R+1); S=np.sin(np.outer(th,k))
    return N,th,t,w,k,S
def U_of(g,N,th,k,S,M):
    v=2/M*(S.T@g)
    s=lambda m:np.sin(np.outer(th,m))/m if np.all(m>0) else None
    qf=lambda m:np.where(m>0,np.sin(np.outer(th,m))/np.where(m>0,m,1),th[:,None])
    q=.25*(qf(k-1)-qf(k+1))@v
    def J(m): return .25*(qf(m-1)-qf(m+1))
    U=.25*(J(k-1)/(k-1)-J(k+1)/(k+1))@v
    return q,U
def solve(n,d,seed,M=None,R=None,it=300):
    N=n+2; M=M or max(1500,40*N); R=R or 12*N+40
    N,th,t,w,k,S=setup(n,M,R)
    rng=np.random.default_rng(seed)
    X=2*t-1; Pm=np.polynomial.legendre.legvander(X,n)*np.sqrt(2*np.arange(n+1)+1)
    v=rng.normal(size=(len(k),d))*np.exp(-(k-N)/3)[:,None]; g=S@v; g/=np.linalg.norm(g,axis=1).max()
    old=0;c=np.zeros((n+1,d))
    for i in range(it):
        q,U=U_of(g,N,th,k,S,M); sc=np.abs(U).max(); Y=-U/sc
        # Newton for min int |Y-P c|
        c=np.linalg.lstsq(Pm*np.sqrt(w)[:,None],Y*np.sqrt(w)[:,None],rcond=None)[0]
        for e in (1e-1,1e-2,1e-3,1e-4,1e-5):
            for _ in range(12):
                r=Y-Pm@c; a=np.sqrt((r**2).sum(1)+e*e); G=-(Pm.T*w)@(r/a[:,None])
                H=np.zeros(((n+1)*d,)*2)
                for p in range(d):
                    for s in range(d):
                        h=((p==s)/a-r[:,p]*r[:,s]/a**3)*w
                        H[p*(n+1):(p+1)*(n+1),s*(n+1):(s+1)*(n+1)]=(Pm.T*h)@Pm
                dl=np.linalg.solve(H+1e-13*np.eye(len(H)),-G.T.ravel()).reshape(d,n+1).T
                f0=(w*a).sum();st=1.
                while st>1e-6 and (w*np.sqrt(((Y-Pm@(c+st*dl))**2).sum(1)+e*e)).sum()>f0: st/=2
                c=c+st*dl
                if np.abs(dl).max()<1e-10: break
        r=Y-Pm@c; g=r/np.sqrt((r**2).sum(1)+1e-10)[:,None]
        q,U=U_of(g,N,th,k,S,M); val=4*(w[:,None]*q**2).sum()
        if abs(val-old)<1e-11*val: break
        old=val
    lam=np.sqrt((r**2).sum(1))*sc
    # eigen test
    A=(S*(lam*w)[:,None]).T@S
    qf=lambda m:np.where(m>0,np.sin(np.outer(th,m))/np.where(m>0,m,1),th[:,None])
    q1=.25*(qf(k-1)-qf(k+1)); Bq=(q1*w[:,None]).T@q1
    nu=eigh(Bq,A+1e-16*np.trace(A)*np.eye(len(k)),eigvals_only=True)[::-1][:5]
    nu=1/nu; L=(w*lam).sum()
    sv=np.linalg.svd(g*np.sqrt(w)[:,None],compute_uv=False)
    return N,val,4*L/nu[0],12*L/nu[:3].sum(),nu,sv,i
if __name__=="__main__":
    for n in map(int,sys.argv[1].split(',')):
        for d in (2,3):
            b=max((solve(n,d,s) for s in range(int(sys.argv[2]))),key=lambda x:x[1])
            N,val,Fd,Sd,nu,sv,i=b
            print(n,d,'F about %.8f dualF %.8f dualS %.8f'%(val,Fd,Sd),'nu',np.round(nu/nu[0],5),'sv',np.round(sv,5),'N(1-S/F) about %.4f'%(N*(1-Sd/val)),'it',i,flush=True)
