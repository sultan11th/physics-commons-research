"""independent check: 16-dim Newtonian variational monodromy along the homographic solution against the reduced 8-dim system"""
import sys;sys.path.insert(0,sys.argv[1])
import numpy as np
from scipy.integrate import solve_ivp
from Rq import Rmat
def masses(x,t):
    k=3**.5;r=(1+x*x)**.5;b=k+t*(x+r-k);h=(1+b*b)**.5;d=b-x
    return b,2*b*d*d*(1/8-h**-3)/(1-d**3/r**3),2*x*d*d*(r**-3-1/8)/(1-d**3/h**3)
def full(x,t,e):
    b,m,n=masses(x,t);M=np.array([m,n,1,1.]);q=np.array([[x,0],[b,0],[0,1],[0,-1.]]);q=q-(M[:,None]*q).sum(0)/M.sum()
    acc=lambda q:np.array([sum(M[j]*(q[j]-q[i])/np.linalg.norm(q[j]-q[i])**3 for j in range(4) if j!=i) for i in range(4)])
    a=acc(q);lam=-(a*q).sum()/(q*q).sum();res=abs(a+lam*q).max();q=q*lam**(1/3)      # now acc(q)=-q
    # Kepler ellipse z, semi major axis 1, start at pericentre
    def rhs(s,Y):
        z=Y[:2];w=Y[2:4];U=Y[4:].reshape(16,16);r=np.hypot(*z);Q=np.array([[z[0],-z[1]],[z[1],z[0]]]);P=q@Q.T;G=np.zeros((8,8))
        for i in range(4):
            for j in range(4):
                if i==j:continue
                D=P[j]-P[i];n_=np.linalg.norm(D);B=M[j]*(np.eye(2)/n_**3-3*np.outer(D,D)/n_**5);G[2*i:2*i+2,2*j:2*j+2]+=B;G[2*i:2*i+2,2*i:2*i+2]-=B
        # new time ds=dt/r to handle the pericentre
        return np.concatenate([w,-z/r**3,np.concatenate([U[8:],G@U[:8]]).ravel()])*r
    # with dt=r ds the period in s is 2 pi (eccentric anomaly) for a=1
    s=solve_ivp(rhs,(0,2*np.pi),np.concatenate([[1-e,0,0,((1+e)/(1-e))**.5],np.eye(16).ravel()]),method='DOP853',rtol=1e-12,atol=1e-12);Y=s.y[:,-1]
    return np.linalg.eigvals(Y[4:].reshape(16,16)),res,abs(Y[:4]-[1-e,0,0,((1+e)/(1-e))**.5]).max()
def red(x,t,e):
    R=Rmat(x,t);J=np.kron(np.array([[0,-1.],[1,0]]),np.eye(2))
    f=lambda th,Y:(lambda U:np.concatenate([U[4:],R@U[:4]/(1+e*np.cos(th))-2*J@U[4:]]).ravel())(Y.reshape(8,8))
    s=solve_ivp(f,(0,2*np.pi),np.eye(8).ravel(),method='DOP853',rtol=1e-12,atol=1e-13);return np.linalg.eigvals(s.y[:,-1].reshape(8,8))
if __name__=="__main__":
    rng=np.random.default_rng(5)
    for i in range(6):
        x=rng.uniform(.3,.95);t=rng.uniform(.05,.95);e=rng.uniform(.3,.92) if i else .9;F,res,cl=full(x,t,e);G=red(x,t,e);k=lambda v:v[np.argsort(-abs(v))]
        used=[];er=0
        for g in k(G):j=min((j for j in range(16) if j not in used),key=lambda j:abs(F[j]-g));used.append(j);er=max(er,abs(F[j]-g)/max(abs(g),1e-3*0+1))
        rest=np.delete(F,used);print("x%.3f t%.3f e%.3f"%(x,t,e),"cc res %.0e closure %.0e max|mu| %.6g / %.6g"%(res,cl,abs(F).max(),abs(G).max()),"mismatch %.1e"%er,"others |.|-1 <=%.1e"%abs(abs(rest)-1).max())
