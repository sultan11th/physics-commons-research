"""Circuit without M, classical-record auxiliary in the limit of a strong C' (record filter u, du=-u/2 dt+dY).
Unknowns: tau_O(u)=Tr_S(O rho(u)), O=1,x,y,z, expanded in Hermite functions of the stationary Gaussian. C_q=f(u)."""
import numpy as np, sys
def run(eps,zeta,N,shape):
    x=np.linspace(-25,25,40002);wt=np.exp(-x*x/2);wt/=wt.sum()   # even count, no node at 0
    H=np.zeros((N,len(x)));H[0]=1;H[1]=x
    for n in range(1,N-1):H[n+1]=(x*H[n]-np.sqrt(n)*H[n-1])/np.sqrt(n+1)
    f=np.sign(x) if shape==0 else np.tanh(x*shape)
    Fm=(H*wt*f)@H.T                        # matrix of f, test function basis
    n=np.arange(N);D=np.zeros((N,N))       # derivative of test function h_n -> sqrt(n) h_{n-1}
    D[n[1:],n[:-1]]=np.sqrt(n[1:])
    I=np.eye(N);s=np.sqrt(eps);K=np.kron
    # Heisenberg equations for <O h(u)>, order O=(1,x,y,z)
    S=np.zeros((4,4));S[1,1]=S[2,2]=-.5;S[3,3]=-1;S[3,0]=-zeta      # bath
    S[1,1]-=2*eps;S[2,2]-=2*eps;S[3,3]-=4*eps;S[3,0]-=4*eps         # A=x,B=y,Theta=90 deg
    B=np.zeros((4,4));B[1,3]=4*eps;B[3,1]=-4*eps                    # 4 eps b x q
    # noise correlation: E[dY O] part: (-iL)^dag O + O(-iL), -iL=s(A-iB+f)
    A=np.zeros((4,4));A[0,1]=2;A[1,0]=2                             # {O,sigma_x}
    A[1,3]+=2;A[3,1]+=-2                                            # i[sigma_y,O]
    # the classical variable: generator -n/2 on h_n (OU, variance 1)
    G=K(S,I)+K(np.eye(4),np.diag(-n/2))+K(B,Fm)+s*K(A,D)
    G+=2*s*K(np.eye(4),D@Fm)
    v=-G[1:,0];r=np.linalg.solve(G[1:,1:],v);P=(1+r[3*N-1])/2;p=(1-zeta)/2
    return ((p-4*p*eps-P)/(8*p*eps**1.5),)
if __name__=="__main__":
    print("sqrt(2/pi)=",np.sqrt(2/np.pi))
    for z in (1/3,.8):
        for e in (1e-2,1e-3,1e-4,1e-5,1e-6):
            print("zeta %.3f eps %.0e"%(z,e),*("%.5f"%run(e,z,N,sh)[0] for N in (40,80) for sh in (0,1.)))
