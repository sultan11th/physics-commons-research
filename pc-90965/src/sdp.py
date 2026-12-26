# STEP 1 (search, not part of the proof). truncated Lagrangian dual with kappa = M*sin(th)*sum_k p_k cos(2k th), nonneg on a grid, 2pi^2 kappa<=(1-delta)alpha
import sys,time
import numpy as np
b=.5; pi=np.pi
def run(M,K,J,D,delta,tmax=1e7,JF=12,cap=10/9,x0=None):
    n=2*np.arange(K+1)+1; m=K+1; B=np.ones(m);B[0]=4.; e0=np.eye(m)[0]
    xg,w=np.polynomial.legendre.leggauss(3*K+D+60); tt=(xg+1)*pi/4; ww=w*pi/4
    S=np.sin(np.outer(tt,n))*B; C=np.cos(np.outer(tt,n))*B; dt=2*b*np.sin(tt)*ww
    Q=(S*dt[:,None]).T@S/pi**2
    A=[-np.outer(e0,e0), Q-cap*np.outer(e0,e0)]
    kk=np.arange(D+1); nd=(kk+.5)/(D+1)*pi/2; V=np.linalg.inv(np.cos(2*np.outer(nd,kk)))
    for k in range(D+1):
        h=np.sin(tt)*(np.cos(2*np.outer(tt,kk))@V[:,k])*dt*M
        s=(S*h[:,None]).sum(0)/M
        A.append(-(C*h[:,None]).T@C-(S*h[:,None]).T@S+(np.outer(e0,s)+np.outer(s,e0))/2/pi)
    th=(np.arange(J)+.5)/J*pi/2; Sg=np.sin(np.outer(th,n))*B
    for i in range(J): A.append(-(np.outer(e0,Sg[i])+np.outer(Sg[i],e0))/2)
    A=np.array(A); A0=(np.outer(e0,B)+np.outer(B,e0))/2; N=len(A); p=D+1
    JP=JF*D+8; tp=(np.arange(JP)+.5)/JP*pi/2; P=np.cos(2*np.outer(tp,np.arange(p)))@V
    G=np.zeros((1+2*JP+J,N)); G[0,1]=1; G[1:1+JP,2:2+p]=P
    G[1+JP:1+2*JP,1]=(1-delta)/(2*pi**2*M); G[1+JP:1+2*JP,2:2+p]=-P*np.sin(tp)[:,None]
    G[1+2*JP:,2+p:]=np.eye(J)
    x=np.zeros(N); x[1]=50; x[2:2+p]=1e-3; x[2+p:]=1e-3/J; x[0]=-1e4
    X=lambda x:A0+np.tensordot(x,A,1)
    Af=A.reshape(N,-1)
    def f(x,t):
        s=G@x
        if (s<=0).any(): return np.inf
        try:L=np.linalg.cholesky(X(x))
        except np.linalg.LinAlgError:return np.inf
        return -t*x[0]-2*np.log(np.diag(L)).sum()-np.log(s).sum()
    while not np.isfinite(f(x,1)): x[1]*=2;x[0]*=2
    t=1e-3
    while t<tmax:
        for it in range(400):
            Li=np.linalg.inv(np.linalg.cholesky(X(x))); W=(Li@A@Li.T).reshape(N,-1)
            s=G@x; g=-np.einsum('kii->k',W.reshape(N,m,m))-G.T@(1/s); g[0]-=t
            H=W@W.T+(G.T/s**2)@G; sc=1/np.sqrt(np.diag(H))
            d=-sc*np.linalg.solve(H*np.outer(sc,sc)+1e-14*np.eye(N),sc*g); dec=-g@d
            if dec<(1e-5 if t*5>=tmax else .3):break
            st=1.;f0=f(x,t)
            while f(x+st*d,t)>f0-.1*st*dec and st>1e-12: st*=.5
            if st<=1e-12:break
            x=x+st*d
        t*=5
    return dict(M=M,tau=x[0],alpha=x[1],p=M*V@x[2:2+p],lower=M*x[0]/2)
