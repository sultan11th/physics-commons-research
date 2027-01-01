"""Independent floating point test. Uses only the masses and Newton's equations (16 dimensional variational system), nothing from the proof.
Prints the largest multiplier modulus for random kites and random e in (7/8,1), inside and outside the exceptional set.
The third family draws shapes inside the exceptional set and e uniformly in (0.8751,0.95).
usage: python3 -I random_test.py SEED COUNT"""
import sys,numpy as np
from scipy.integrate import solve_ivp
def masses(x,t):
    k=3**.5;r=(1+x*x)**.5;b=k+t*(x+r-k);h=(1+b*b)**.5;d=b-x
    return b,2*b*d*d*(1/8-h**-3)/(1-d**3/r**3),2*x*d*d*(r**-3-1/8)/(1-d**3/h**3)
def lead(x,t,e):
    b,m,n=masses(x,t);M=np.array([m,n,1,1.]);q=np.array([[x,0],[b,0],[0,1],[0,-1.]]);q=q-(M[:,None]*q).sum(0)/M.sum()
    a=np.array([sum(M[j]*(q[j]-q[i])/np.linalg.norm(q[j]-q[i])**3 for j in range(4) if j!=i) for i in range(4)]);lam=-(a*q).sum()/(q*q).sum();assert abs(a+lam*q).max()<1e-9*max(1,m,n);q=q*lam**(1/3)
    def rhs(s,Y):
        z=Y[:2];w=Y[2:4];V=Y[4:].reshape(16,16);r=np.hypot(*z);P=q@np.array([[z[0],-z[1]],[z[1],z[0]]]).T;G=np.zeros((8,8))
        for i in range(4):
            for j in range(4):
                if i!=j:D=P[j]-P[i];l=np.linalg.norm(D);B=M[j]*(np.eye(2)/l**3-3*np.outer(D,D)/l**5);G[2*i:2*i+2,2*j:2*j+2]+=B;G[2*i:2*i+2,2*i:2*i+2]-=B
        return np.concatenate([w,-z/r**3,np.concatenate([V[8:],G@V[:8]]).ravel()])*r
    s=solve_ivp(rhs,(0,2*np.pi),np.concatenate([[1-e,0,0,((1+e)/(1-e))**.5],np.eye(16).ravel()]),method='DOP853',rtol=1e-10,atol=1e-10);return abs(np.linalg.eigvals(s.y[4:,-1].reshape(16,16))).max()
def detR(x,t):
    """determinant of the essential stiffness: eigenvalues of I+DF/lam without the four trivial ones 0,1,1,3"""
    b,m,n=masses(x,t);M=np.array([m,n,1,1.]);q=np.array([[x,0],[b,0],[0,1],[0,-1.]]);G=np.zeros((8,8))
    for i in range(4):
        for j in range(4):
            if i!=j:D=q[j]-q[i];l=np.linalg.norm(D);B=M[j]*(np.eye(2)/l**3-3*np.outer(D,D)/l**5);G[2*i:2*i+2,2*j:2*j+2]+=B;G[2*i:2*i+2,2*i:2*i+2]-=B
    lam=.25+m/(1+x*x)**1.5+n/(1+b*b)**1.5;w=list(np.linalg.eigvals(np.eye(8)+G/lam).real)
    for v in (0,1,1,3):w.pop(int(np.argmin([abs(u-v) for u in w])))
    return np.prod(w)
def inside():
    while True:
        x,t=rng.uniform(.41,.77),rng.uniform(.86,.962);l=min(l for a,b,l in ((.25,.45,.07),(.45,.5,.055),(.5,.63,.04),(.63,.7,.055),(.7,1.,.075)) if a<=x<=b)
        if t<1-l and not(.5<=x<=.65625 and t<=.92) and detR(x,t)>=0:return x,t
rng=np.random.default_rng(int(sys.argv[1]));N=int(sys.argv[2])
for name,f in (("all shapes",lambda:(rng.uniform(.02,1.71),rng.uniform(.01,.99))),("box around the exceptional set",lambda:(rng.uniform(.41,.77),rng.uniform(.86,.96))),("inside the exceptional set",inside)):
    r=[]
    for _ in range(N):x,t=f();e=rng.uniform(.8751,.95) if name.startswith("inside") else 1-(1/8)*10**(-rng.uniform(0,2.5));r.append((lead(x,t,e),x,t,e))
    r.sort();print(name,N,"cases, smallest leading modulus %.4g at x=%.4f t=%.4f e=%.6f"%r[0],flush=True)
