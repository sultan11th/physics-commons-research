# float: remainders with the chirality channel. bond index 0, i (weight b<0), i' (weight -tau*b)
import numpy as np,sys
src=open(sys.argv[1]).read().split("for beta in map")[0]; exec(src)
MM=int(sys.argv[2])
eps=np.zeros((3,3,3))
for i,j,k in((0,1,2),(1,2,0),(2,0,1)): eps[i,j,k]=1;eps[j,i,k]=-1
def tens(eta,z):
    T=np.zeros((7,4,7));T[0,0,0]=1
    for a in(1,2,3): T[0,a,a]=T[a,a,0]=1;T[a,0,a]=eta
    for i in range(3):
        for j in range(3):
            for k in range(3):
                T[1+i,1+k,4+j]=z*eps[i,j,k]      # alpha x g
                T[4+i,1+k,1+j]=z*eps[j,i,k]      # b x beta
    return T
def Dt2(m,b,eta,z,tau):
    T=tens(eta,z);v=T[0];w=np.array([0,b,b,b,-tau*b,-tau*b,-tau*b])
    for i in range(m): v=np.tensordot(v*w,T,axes=(-1,0))
    return v[...,0]
HS=[np.linalg.eigh(H(m)) for m in range(1,MM+1)]
for beta in map(float,sys.argv[3:]):
    A=(3*np.exp(-beta/4)+np.exp(3*beta/4))/4;b=(np.exp(-beta/4)-np.exp(3*beta/4))/4/A
    one=np.array([1.,0,0,0]);D=[one];E=[one]
    for m in range(1,MM+1):
        w,U=HS[m-1];e=pauli((U*np.exp(-beta*w))@U.T,m+1)/A**m
        d=e-np.multiply.outer(E[m-1],one)
        for k in range(1,m): d-=np.multiply.outer(E[m-k-1],D[k])
        E.append(e);D.append(d)
    x2=D[2];print("beta",beta,"c",-b,"M12 %.2e id %.1e etaopt %.3f"%(x2[3,3,0],x2[0,0,0],x2[3,0,3]/b**2),"T word",D[3][1,2,2,1],D[3][1,3,3,1],"T/b^3",D[3][1,2,2,1]/b**3)
    for tau in(1,-1):
      for z2 in(0,.2,.3,1/3,.36,.4):
        eta=x2[3,0,3]/b**2
        if tau==-1 and z2!=.3: continue
        print(tau,"%.3f"%z2,["%.1e"%abs(D[m]-Dt2(m,b,eta,z2**.5,tau)).sum() for m in range(2,MM+1)])
